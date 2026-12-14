"""Run with Python 3 and the reviewed harness-score binary. Uses only temporary inputs."""

import json
import os
from pathlib import Path
import subprocess
import tempfile


def qualify(tmp):
    repo = tmp / "repo"
    home = tmp / "home"
    extra = tmp / "extra"
    for path in (repo, home, extra):
        path.mkdir()
    env = {"HOME": str(home), "XDG_CONFIG_HOME": str(home), "PATH": os.environ["PATH"]}
    cli = ["harness-score"]
    version = subprocess.check_output(cli + ["--version"], text=True, env=env).strip()
    assert version == "1.12.5", version
    guide = repo / "AGENTS.md"
    guide.write_text("# Guide\n[missing](missing.md) [present](AGENTS.md)\n\n`src/missing.py`\n")
    config = repo / ".harness-score.json"
    settings = {"scopes": {"user": True}, "extraRoots": [{"id": "sample", "path": str(extra)}],
                "gate": "effective"}
    config.write_text(json.dumps(settings))
    override = tmp / "repo-only.json"
    override.write_text(json.dumps({**settings, "scopes": {"user": False, "system": False},
                                    "extraRoots": []}))
    results = {}

    def scan(name, *, isolated=True, references=True, minimum=0):
        args = cli + [".", "--json", "--gate", "maturity", "--min-level", str(minimum)]
        if isolated:
            args += ["--config", str(override)]
        if references:
            args.append("--references")
        proc = subprocess.run(args, cwd=repo, env=env, capture_output=True, text=True, timeout=20)
        report = json.loads(proc.stdout)
        verdict = report["verdicts"]["maturity"]
        result = {"exit": proc.returncode, "minimum": minimum, "status": verdict["status"],
                  "effective": report["scopes"]["effective"]}
        results[name] = result
        if references:
            result["references"] = report["references"]["summary"]["byState"]
        assert report["gate"] == "maturity" and report["scopes"]["maturity"] == ["repo"]
        if isolated:
            assert result["effective"] == ["repo"], result
        return report, result

    _, expanded = scan("configuration_expansion", isolated=False)
    assert expanded["effective"] == ["repo", "user", "sample"], expanded
    baseline, plain = scan("repository_only", references=False)
    report, checked = scan("reference_integrity")
    assert checked["status"] == "complete" and plain["exit"] == checked["exit"] == 0
    assert report["score"] == baseline["score"] and report["level"] == baseline["level"]
    assert report["references"]["summary"]["scanComplete"]
    assert all(checked["references"][key] == 1 for key in ("consistent", "inconsistent", "ambiguous"))
    _, below = scan("below_threshold", minimum=4)
    assert below["exit"] == 1 and below["status"] == "complete", below
    guide.rename(home / "external.md")
    guide.symlink_to(home / "external.md")
    partial, incomplete = scan("incomplete")
    assert incomplete["exit"] == 2 and incomplete["status"] == "incomplete", incomplete
    assert partial["verdicts"]["maturity"]["reasons"]
    assert json.loads(config.read_text()) == settings
    return results


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        print(json.dumps(qualify(Path(directory)), indent=2))
