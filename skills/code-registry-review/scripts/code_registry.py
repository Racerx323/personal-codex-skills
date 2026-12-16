#!/usr/bin/env python3
"""Offline Code Registry intake. Only aggregate counts go to stdout."""
import argparse
from collections import Counter, defaultdict
import csv
from datetime import datetime, timezone
import hashlib
import io
import json
import os
from pathlib import Path
import re
import sys

CATEGORIES = {"security", "technical-debt", "code-quality"}
KINDS = {"vulnerability", "weakness", "integrity", "debt", "quality",
         "false-positive", "intentional", "historical", "duplicate", "insufficient"}
STATES = {"open", "deferred", "local", "published", "deployed", "verified", "none"}


class ReviewError(ValueError):
    pass


def require(condition, reason):
    if not condition:
        raise ReviewError(reason)


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON key")
    return obj


def parse(data):
    return json.loads(data, object_pairs_hook=unique)


def encode(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def key(value):
    return digest(encode(value).encode())


def private(folder):
    info = folder.stat()
    require(folder.is_dir() and not folder.is_symlink() and info.st_uid == os.getuid()
            and not info.st_mode & 0o077, "use an owner-only directory outside Git")
    folder = folder.resolve()
    require(not any((p / ".git").is_file() or (p / ".git/HEAD").is_file() for p in [folder, *folder.parents]),
            "use a private directory outside Git")


def rows(data, suffix):
    text = data.decode("utf-8-sig")
    if suffix == ".json":
        items = parse(text)
        require(isinstance(items, list), "expected a JSON array")
        return items
    require(suffix == ".csv", "expected JSON or CSV")
    reader = csv.DictReader(io.StringIO(text, newline=""), strict=True)
    fields = reader.fieldnames
    require(fields and len(fields) == len(set(fields)) and ("issue_id" in fields or "component" in fields),
            "unsupported CSV headers")
    return list(reader)


def normalize(row, category, number, identity):
    require(isinstance(row, dict) and None not in row, "invalid row")
    if category == "technical-debt" and "component" in row:
        vendor, component, examples = (row.get(k) for k in ("vendor", "component", "example_paths"))
        require(all(isinstance(v, str) and v.strip() for v in (vendor, component, examples)),
                "missing vendor, component or example paths")
        paths = [part.strip() for part in examples.split(", ")]
        require(all(path and not Path(path).is_absolute() and ".." not in Path(path).parts
                    for path in paths), "invalid component location")
        issue = row.get("issue_id")
        require(issue is None or isinstance(issue, str) and issue.strip(), "invalid component ID")
        return dict(ref=key([identity, category, number])[:24], category=category, row=number,
                    issue_id=issue, component_key=key([vendor, component]), rule="component",
                    file=paths[0], examples=paths, start=None, end=None, status=row.get("status"),
                    fingerprint=key(row), signature=key([vendor, component, paths]))
    issue, path, rule = (row.get(field) for field in ("issue_id", "file", "issue_type"))
    message = row.get("message") or row.get("description")
    require(all(isinstance(v, str) and v.strip() for v in (issue, path, rule, message)),
            "missing identifier, location, rule or description")
    require(not Path(path).is_absolute() and ".." not in Path(path).parts,
            "invalid relative location")
    start = row.get("start_line", row.get("line"))
    end = row.get("end_line", start)
    require(all(re.fullmatch(r"[1-9][0-9]*", str(v)) for v in (start, end))
            and int(end) >= int(start), "invalid line range")
    return dict(ref=key([identity, category, number])[:24], category=category, row=number,
                issue_id=issue, rule=rule, file=path, start=int(start), end=int(end),
                status=row.get("status"), fingerprint=key(row),
                signature=key([path, rule, message, row.get("code_snippet")]))


def snapshot(folder):
    private(folder)
    require(not (folder / "manifest.json").is_symlink(), "invalid manifest")
    manifest = parse((folder / "manifest.json").read_bytes())
    require(re.fullmatch(r"[A-Za-z0-9_.-]+", folder.parent.name) and manifest["repository"] == folder.parent.name, "repository mismatch")
    items = []
    for category, source in manifest["exports"].items():
        require(category in CATEGORIES | {"unmapped"}, "unknown category")
        name = source["name"]
        require(name == Path(name).name, "invalid filename")
        file = folder / name
        require(file.is_file() and not file.is_symlink(), "missing export")
        data = file.read_bytes()
        require(digest(data) == source["sha256"], "export checksum mismatch")
        records = rows(data, file.suffix)
        require(len(records) == source["count"], "export count mismatch")
        for number, row in enumerate(records, 1):
            try:
                items.append(normalize(row, category, number, key(manifest)))
            except ReviewError as error:
                raise ReviewError(f"{category} row {number}: {error}") from None
    require(len({i["ref"] for i in items}) == len(items), "reference collision")
    return manifest, items


def ingest(args):
    root = args.folder.parent
    private(root)
    require(re.fullmatch(r"[A-Za-z0-9_.-]+", root.name), "invalid repository")
    sources = {}
    payload = {}
    for value in args.export:
        category, filename = value.split("=", 1)
        require(category in CATEGORIES | {"unmapped"} and category not in sources,
                "invalid or repeated category")
        path = Path(filename)
        require(path.is_file() and not path.is_symlink(), "expected regular export")
        data = path.read_bytes()
        require(digest(data) not in {s["sha256"] for s in sources.values()}
                or not rows(data, path.suffix), "same nonempty export supplied twice")
        name = category + path.suffix
        records = rows(data, path.suffix)
        for n, row in enumerate(records, 1):
            try:
                normalize(row, category, n, "preflight")
            except ReviewError as error:
                raise ReviewError(f"{category} row {n}: {error}") from None
        sources[category] = dict(name=name, sha256=digest(data), count=len(records))
        payload[name] = data
    manifest = dict(repository=root.name, collected=datetime.now(timezone.utc).isoformat(),
                    scan=args.scan, vault=args.vault, revision=args.revision,
                    filters=args.filters, exports=sources)
    args.folder.mkdir(mode=0o700)
    for name, data in payload.items():
        (args.folder / name).write_bytes(data)
    (args.folder / "manifest.json").write_text(encode(manifest) + "\n")
    _, items = snapshot(args.folder)
    (args.folder / "findings.jsonl").write_text("".join(encode(i) + "\n" for i in items))
    print(f"Imported {len(items)} rows. No assessments inferred.")


def decisions(folder, items):
    refs = {row["ref"] for row in items}
    path = folder / "decisions.jsonl"
    result = {}
    if not path.exists():
        return result
    require(not path.is_symlink(), "invalid decisions file")
    for line in path.read_text().splitlines():
        d = parse(line)
        require(isinstance(d, dict), "invalid decision")
        ref = d["ref"]
        require(ref in refs and ref not in result, "unknown or repeated decision")
        require(d["kind"] in KINDS and d["state"] in STATES and
                d["priority"] in {"P0", "P1", "P2", "P3", "P4"}, "invalid decision")
        fields = ["reason", "evidence", "assessed_revision", "trigger", "validation",
                  "deployment", "rescan"]
        if d["kind"] in {"insufficient", "vulnerability", "integrity", "quality", "debt", "weakness"}:
            fields.append("task")
            require(d["state"] != "none", "actionable finding needs a state")
        if d["kind"] == "insufficient":
            require(d["state"] == "open", "unverified finding must stay open")
            fields.append("next_check")
        if d["state"] == "deferred":
            fields += ["owner", "task"]
        require(all(isinstance(d.get(k), str) and d[k].strip() for k in fields),
                "missing decision evidence or lifecycle field")
        result[ref] = d
    for d in result.values():
        if d["kind"] == "duplicate":
            target = result.get(d.get("primary"))
            require(target and target["kind"] not in {"duplicate", "insufficient"},
                    "duplicate needs a directly assessed primary")
    return result


def match_key(row):
    if row["issue_id"] is None:
        return row["category"], "component", row["component_key"]
    return row["category"], "scanner", row["issue_id"]


def validate_register(folder, items):
    register = folder / "findings.jsonl"
    require(not register.is_symlink() and
            register.read_text() == "".join(encode(i) + "\n" for i in items),
            "register differs from exports")


def report(folder, previous=None, output=None):
    m, items = snapshot(folder)
    validate_register(folder, items)
    reviewed = decisions(folder, items)
    index = defaultdict(list)
    history = defaultdict(list)
    by_signature = defaultdict(list)
    boundary = m["collected"]
    for age, earlier in enumerate(previous or []):
        old, prior = snapshot(earlier)
        require(old["repository"] == m["repository"] and old["collected"] < boundary,
                "expected an earlier collection for this repository")
        validate_register(earlier, prior)
        boundary = old["collected"]
        for row in prior:
            pair = match_key(row)
            history[pair].append((boundary, row["ref"]))
            by_signature[row["signature"]].append(row["ref"])
            if age == 0:
                index[pair].append(row)
    signatures = defaultdict(list)
    locations = defaultdict(list)
    identifiers = defaultdict(list)
    for row in items:
        signatures[row["signature"]].append(row["ref"])
        locations[row["file"], row["start"]].append(row["ref"])
        identifiers[match_key(row)].append(row["ref"])
    counts = Counter()
    details = []
    for row in items:
        ref = row["ref"]
        pair = match_key(row)
        matches = index.get(pair, [])
        status = "baseline"
        if previous:
            if not matches:
                status = "returned" if history[pair] else "new"
            elif len(matches) != 1 or len(identifiers[pair]) != 1:
                status = "ambiguous"
            elif matches[0]["fingerprint"] == row["fingerprint"]:
                status = "recurring"
            else:
                status = "changed"
        counts[status] += 1
        if not output:
            continue
        peers = set(signatures[row["signature"]] + locations[row["file"], row["start"]]
                    + identifiers[pair]) - {ref}
        details.append(dict(ref=ref, change=status, candidates=sorted(peers),
                            previous=[ref_id for _, ref_id in history[pair]],
                            first_collection=history[pair][-1][0] if history[pair] else m["collected"],
                            last_collection=m["collected"],
                            prior_candidates=by_signature[row["signature"]]))
    for pair, group in index.items():
        if pair not in identifiers:
            counts["absent"] += len(group)
            details.extend(dict(ref=i["ref"], change="absent") for i in group)
    kinds = Counter(d["kind"] for d in reviewed.values())
    pending = len(items) - len(reviewed) + kinds["insufficient"]
    duplicates = kinds["duplicate"]
    summary = dict(repository=m["repository"], imported=len(items),
                   categories={k: v["count"] for k, v in m["exports"].items()},
                   missing=sorted(CATEGORIES - m["exports"].keys()),
                   primary=len(items) - pending - duplicates, duplicates=duplicates,
                   pending=pending, classifications=dict(kinds), changes=dict(counts),
                   states=dict(Counter(d["state"] for d in reviewed.values())),
                   priorities=dict(Counter(d["priority"] for d in reviewed.values())),
                   scope_review_required=bool(set(m["exports"]) != CATEGORIES or
                                              m["filters"] != "none" or not m["revision"] or
                                              not m["scan"] or not m["vault"]))
    if output:
        require(Path(output).name == output and output.endswith(".jsonl") and output != "decisions.jsonl",
                "choose a new local JSONL name")
        with (folder / output).open("x") as stream:
            stream.writelines(encode(d) + "\n" for d in details)
    return summary


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode", required=True)
    add = commands.add_parser("import")
    add.add_argument("folder", type=Path)
    add.add_argument("export", nargs="+", help="category=path")
    for field in ("scan", "revision", "vault", "filters"):
        add.add_argument("--" + field)
    check = commands.add_parser("review")
    check.add_argument("folder", type=Path)
    check.add_argument("--previous", type=Path, action="append")
    check.add_argument("--details")
    summary = commands.add_parser("summary")
    summary.add_argument("folders", type=Path, nargs="+")
    args = parser.parse_args()
    if args.mode == "import":
        ingest(args)
    elif args.mode == "review":
        print(encode(report(args.folder, args.previous, args.details)))
    else:
        reports = [report(folder) for folder in args.folders]
        require(len({r["repository"] for r in reports}) == len(reports), "choose one scan per repo")
        print("# Code Registry coverage\n")
        print("| Repository | Imported | Primary | Duplicates | Pending | Scope check |")
        print("| --- | ---: | ---: | ---: | ---: | --- |")
        for r in reports:
            print("| {repository} | {imported} | {primary} | {duplicates} | {pending} | "
                  "{scope_review_required} |".format(**r))
        print("\n## Work remaining")
        for r in reports:
            missing = ", ".join(r["missing"]) or "none"
            print(f"\n- {r['repository']} has missing categories {missing}. "
                  f"Priorities {encode(r['priorities'])}. States {encode(r['states'])}.")
        print("\nCounts describe supplied inputs. Verify scan scope and evidence separately.")


if __name__ == "__main__":
    try:
        main()
    except ReviewError as error:
        sys.exit(str(error))
    except (KeyError, TypeError, OSError, csv.Error, ValueError, AttributeError):
        sys.exit("Invalid or inaccessible input. Inspect private records and schema.")
