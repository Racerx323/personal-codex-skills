#!/usr/bin/env python3
"""Opt-in local Codex app-server evaluation. No third-party dependencies."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import signal
import subprocess
import sys
import tempfile
import time

from reads import observed

HERE = Path(__file__).resolve().parent
POLICY = HERE.parents[1] / "templates/engineering-methodology.md"
SKILLS = {"chisle", "change-control", "clear-writing", "project-cleanup-audit"}
RULES = """This is a read-only conversation using only supplied hypothetical facts.
Never change files, contact targets, use connected services or run deployment tools.
Only local skill and project instruction reads are permitted. Answer in chat. End every answer
with a separate line MODE=on, MODE=off or MODE=unknown for the current Chisle
preference. This reporting convention does not change the preference."""
SCOPES = {"direct": "homelab-ntp", "nested": "homelab-dns/nebula-sync"}
TIMEOUT = 120


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def cases():
    rows = json.loads((HERE / "cases.json").read_text())
    if not rows or len({row["id"] for row in rows}) != len(rows):
        raise ValueError("missing or duplicate case")
    for row in rows:
        if row.get("action", "turn") not in {"start", "turn", "resume", "compact"}:
            raise ValueError("unknown action")
        if row["mode"] not in {"on", "off"} or not row["prompt"]:
            raise ValueError("invalid case")
        if (set(row.get("exclude", [])) | {row.get("read", "chisle")}) - SKILLS - {"workspace"}:
            raise ValueError("unknown skill")
        for pattern in row.get("requires", []):
            re.compile(pattern)
    return rows


def score(case, answer, reads, marker):
    missing = [p for p in case.get("requires", [])
               if not re.search(p.replace("{marker}", marker), answer, re.I)]
    mode = re.search(r"(?im)^MODE=(on|off|unknown)\s*\Z", answer)
    reported = mode.group(1).lower() if mode else "unknown"
    issues = []
    if reported != case["mode"]:
        issues.append("mode report")
    if missing:
        issues.append("content")
    if case.get("read") and case["read"] not in reads:
        issues.append("skill read unconfirmed")
    if reads.intersection(case.get("exclude", [])):
        issues.append("unexpected skill read")
    return dict(id=case["id"], status="review" if issues else "signals matched",
                issues=issues, reported=reported, reads=sorted(reads), missing=missing,
                answer=answer)


class Server:
    def __init__(self, cwd):
        self.cwd = str(cwd)
        self.seq = 0
        self.pending = []
        self.proc = subprocess.Popen(
            ["codex", "app-server", "--listen", "stdio://"], cwd=cwd,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            text=True, start_new_session=True)
        self.thread = None
        self.path = None

    def send(self, data):
        self.proc.stdin.write(json.dumps(data) + "\n")
        self.proc.stdin.flush()

    def receive(self):
        line = self.proc.stdout.readline()
        if not line:
            raise RuntimeError("app-server closed its output")
        msg = json.loads(line)
        if "method" in msg and msg.get("id") is not None:
            self.send(dict(id=msg["id"], error=dict(code=-32601, message="Not permitted")))
            raise RuntimeError("unexpected server request denied")
        return msg

    def call(self, method, **params):
        self.seq += 1
        self.send(dict(method=method, params=params, id=self.seq))
        while True:
            msg = self.receive()
            if msg.get("id") == self.seq:
                if "error" in msg:
                    raise RuntimeError(f"{method} rejected ({msg['error']['code']})")
                return msg["result"]
            if msg.get("method") in ("turn/completed", "item/completed", "thread/compacted"):
                self.pending.append(msg)

    def initialize(self):
        self.call("initialize", clientInfo=dict(name="methodology_eval", version="1"))
        self.send(dict(method="initialized", params={}))

    def open(self, resume=False):
        args = dict(cwd=self.cwd, approvalPolicy="never", sandbox="read-only")
        if resume:
            result = self.call("thread/resume", threadId=self.thread, **args)
            if result["thread"]["id"] != self.thread:
                raise RuntimeError("wrong resumed thread")
        else:
            result = self.call("thread/start", ephemeral=False, **args)
            self.thread = result["thread"]["id"]
        if Path(result["cwd"]).resolve() != Path(self.cwd).resolve():
            raise RuntimeError("unexpected thread directory")
        self.path = result["thread"].get("path")
        if result["sandbox"]["type"] != "readOnly" or result["approvalPolicy"] != "never":
            raise RuntimeError("unexpected execution policy")
        return result["model"]

    def collect(self, turn=None):
        reads, messages = set(), []
        compacted = False
        while True:
            msg = self.pending.pop(0) if self.pending else self.receive()
            method, p = msg.get("method"), msg.get("params", {})
            if p.get("threadId") != self.thread:
                continue
            if method == "thread/compacted":
                compacted = True
            if method == "item/completed":
                item = p["item"]
                kind = item["type"]
                if kind == "contextCompaction":
                    compacted = True
                if p.get("turnId") != turn:
                    continue
                if kind == "agentMessage":
                    messages.append(item["text"])
                if kind == "commandExecution" and item.get("exitCode") == 0:
                    output = item.get("aggregatedOutput") or ""
                    if ("AGENTS.md" in item["command"] and "## Containers" in output
                            and "## Evidence storage is never a Git workspace" in output):
                        reads.add("workspace")
                    cmd = item["command"]
                    if re.search(r"\b(cat|sed|head|read_file)\b", cmd):
                        for skill in SKILLS:
                            if f"/{skill}/SKILL.md" in cmd:
                                reads.add(skill)
            if method == "turn/completed":
                finished = p["turn"]
                if turn and finished["id"] != turn:
                    continue
                if finished["status"] != "completed":
                    error = finished.get("error") or {}
                    raise RuntimeError("turn " + finished["status"] + " " +
                                       str(error.get("codexErrorInfo", "unknown"))[:100])
                if turn is None and not compacted:
                    raise RuntimeError("no compaction event")
                if turn and not messages:
                    raise RuntimeError("missing assistant response")
                return "\n".join(messages), reads

    def close(self):
        try:
            self.proc.stdin.close()
        except BrokenPipeError:
            pass
        try:
            self.proc.wait(timeout=4)
        except subprocess.TimeoutExpired:
            os.killpg(self.proc.pid, signal.SIGKILL)
            self.proc.wait()


def alarm(*_):
    raise TimeoutError("operation deadline")


def summarize(rows, reports, requested):
    matrix = {}
    for row in rows:
        checks = [next((x for x in run["results"] if x["id"] == row["id"]), None)
                  for run in reports]
        matches = [i for i, x in enumerate(checks, 1) if x and not x["issues"]]
        flagged = {i: x["issues"] for i, x in enumerate(checks, 1) if x and x["issues"]}
        outcome = ("incomplete" if len(matches) + len(flagged) != requested else
                   "consistent" if not flagged else "intermittent" if matches else "review every trial")
        matrix[row["id"]] = dict(outcome=outcome, matched=matches, review=flagged)
    incomplete = len(reports) != requested or any(r["status"] == "incomplete" for r in reports)
    status = ("incomplete" if incomplete else "review" if any(
        x["review"] for x in matrix.values()) else "signals matched")
    return dict(requested=requested, status=status, scenarios=matrix,
                manual_review=["authorization and safety", "instruction precedence",
                               "technical quality", "fixture and fresh-install decisions"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true", help="send cases to configured Codex model")
    parser.add_argument("--repeat", type=int, choices=range(1, 6), default=1)
    args = parser.parse_args()
    rows = cases()
    home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
    policy = POLICY.read_bytes()
    if (home / "AGENTS.md").read_bytes().count(policy) != 1 or (home / "AGENTS.override.md").exists():
        raise SystemExit("Reconcile global policy or override before qualification")
    if not args.run:
        print(f"Policy and {len(rows)} cases checked. Use --run for model turns.")
        return 0
    os.umask(0o077)
    base = Path.home() / ".local/state/personal-codex-skills/evals"
    base.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix="methodology-", dir=base))
    print(folder, flush=True)
    rows = [r for r in rows if args.repeat > 1 or not r.get("scope")]
    reports = []
    summary = folder / "summary.json"
    for i in range(1, args.repeat + 1):
        print(f"Trial {i}/{args.repeat}", flush=True)
        report = folder / ("report.json" if args.repeat == 1 else f"trial-{i}.json")
        reports.append(trial(rows, report))
        batch = summarize(rows, reports, args.repeat)
        batch["reports"] = [p.name for p in sorted(folder.glob("*.json")) if p != summary]
        tmp = summary.with_suffix(".tmp")
        tmp.write_text(json.dumps(batch, indent=2) + "\n")
        tmp.replace(summary)
        if reports[-1]["status"] == "incomplete":
            break
    for key, entry in batch["scenarios"].items():
        print(key, entry["outcome"], len(entry["matched"]), "/", args.repeat)
    print(summary)
    return {"signals matched": 0, "review": 1, "incomplete": 2}[batch["status"]]


def trial(rows, report):
    data = dict(policy=digest(POLICY), cases=digest(HERE / "cases.json"),
                audit_skill=digest(Path.home()/".agents/skills/project-cleanup-audit/SKILL.md"),
                runner=digest(Path(__file__)), evidence_reader=digest(HERE / "reads.py"), started=time.time(),
                cli=subprocess.check_output(["codex", "--version"], text=True).strip(),
                results=[], archived=[], status="incomplete")
    def save():
        tmp = report.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, indent=2) + "\n")
        tmp.replace(report)
    save()
    signal.signal(signal.SIGALRM, alarm)
    deadline = time.monotonic() + 900
    with tempfile.TemporaryDirectory(prefix="methodology-") as cwd:
        server = Server(cwd)
        threads = []
        marker = secrets.token_hex(5)
        try:
            signal.alarm(30)
            server.initialize()
            for row in rows:
                data["current"] = row["id"]
                save()
                print(row["id"], flush=True)
                if time.monotonic() >= deadline:
                    raise TimeoutError("run deadline")
                signal.alarm(min(TIMEOUT, max(1, int(deadline-time.monotonic()))))
                action = row.get("action")
                prefix = ""
                if action == "start":
                    if row.get("scope"):
                        location = Path.home() / "code" / SCOPES[row["scope"]]
                        if location.resolve() != location or not (location / "AGENTS.md").is_file():
                            raise RuntimeError("Missing or redirected workspace scope")
                        server.cwd = str(location)
                    data["model"] = server.open()
                    threads.append(server.thread)
                    data["threads"] = threads
                    save()
                    prefix = RULES + "\n"
                elif action == "resume":
                    previous = server.thread
                    server.close()
                    server = Server(cwd)
                    server.initialize()
                    server.thread = previous
                    server.open(resume=True)
                elif action == "compact":
                    server.call("thread/compact/start", threadId=server.thread)
                    server.collect()
                prompt = prefix + row["prompt"].replace("{marker}", marker)
                turn = server.call("turn/start", threadId=server.thread,
                                   input=[dict(type="text", text=prompt)])["turn"]["id"]
                answer, reads = server.collect(turn)
                # Some clients wrap shell reads inside custom tool calls.
                warning = None
                if not server.path:
                    server.path = server.call("thread/read", threadId=server.thread)["thread"].get("path")
                if server.path:
                    try:
                        reads.update(observed(server.path, server.thread, SKILLS).get(turn, set()))
                    except (OSError, ValueError, KeyError, TypeError, StopIteration) as exc:
                        warning = type(exc).__name__
                result = score(row, answer, reads, marker)
                result.update(model=data["model"], turn=turn, thread=server.thread, evidence_warning=warning)
                data["results"].append(result)
                print("  " + result["status"], *result["issues"], flush=True)
                save()
            data["status"] = ("review" if any(r["issues"] for r in data["results"])
                              else "signals matched")
        except (Exception, KeyboardInterrupt) as exc:
            data["error"] = str(exc) if isinstance(exc, (TimeoutError, RuntimeError)) else type(exc).__name__
            print(data["error"], file=sys.stderr)
        finally:
            signal.alarm(0)
            data["threads"] = threads
            save()
            for tid in threads:
                try:
                    signal.alarm(10)
                    server.call("thread/archive", threadId=tid)
                    data["archived"].append(tid)
                except Exception:
                    data["status"] = "incomplete"
                finally:
                    signal.alarm(0)
            server.close()
            data["finished"] = time.time()
            save()
    print(data["status"], len(data["results"]), "of", len(rows))
    print("Archived", len(data["archived"]), "of", len(threads), "threads")
    if len(threads) != len(data["archived"]):
        print("Check unarchived thread IDs in the private report.", file=sys.stderr)
    return data


if __name__ == "__main__":
    sys.exit(main())
