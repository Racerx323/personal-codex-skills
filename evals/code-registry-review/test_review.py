"""Offline contracts for intake, cross-scan linkage and evidence accounting."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[2] / "skills/code-registry-review/scripts/code_registry.py"
ROW = dict(issue_id="one", issue_type="warning", file="src/example", line=2,
           message="sensitive-sentinel")
DECISION = dict(kind="false-positive", priority="P4", state="none", evidence="private E1",
                reason="verified public constant", assessed_revision="example",
                trigger="value changes", validation="recomputed", deployment="n/a", rescan="pending")


class Review(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def cli(self, *args, fails=False):
        run = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True, timeout=10)
        self.assertNotIn("sensitive-sentinel", run.stdout + run.stderr)
        self.assertEqual(run.returncode, int(fails), run.stderr)
        return run.stdout

    def ingest(self, name, rows, fails=False):
        src = self.root / "raw.json"
        src.write_text(json.dumps(rows))
        dest = self.root / name
        self.cli("import", dest, f"security={src}", fails=fails)
        return dest

    def test_history(self):
        a = self.ingest("a", [ROW, dict(ROW, issue_id="back")])
        b = self.ingest("b", [ROW, dict(ROW, issue_id="missing")])
        c = self.ingest("c", [dict(ROW, line=3), dict(ROW, issue_id="back")])
        report = json.loads(self.cli("review", c, "--previous", b, "--previous", a))
        self.assertEqual(report["changes"], {"changed": 1, "absent": 1, "returned": 1})
        self.assertEqual(report["pending"], 2)
        self.assertTrue(report["scope_review_required"])
        self.cli("review", a, "--previous", b, fails=True)

    def test_duplicate(self):
        folder = self.ingest("a", [ROW, ROW])
        a, b = [json.loads(line)["ref"] for line in (folder / "findings.jsonl").read_text().splitlines()]
        self.assertNotEqual(a, b)
        decisions = folder / "decisions.jsonl"
        decisions.write_text(json.dumps(dict(DECISION, ref=b, kind="duplicate", primary=a)) + "\n")
        self.cli("review", folder, fails=True)
        with decisions.open("a") as out:
            out.write(json.dumps(dict(DECISION, ref=a)) + "\n")
        result = json.loads(self.cli("review", folder))
        self.assertEqual([result[k] for k in ("imported", "primary", "duplicates", "pending")],
                         [2, 1, 1, 0])
        decisions.write_text(json.dumps(dict(DECISION, ref=a, evidence="")))
        self.cli("review", folder, fails=True)

    def test_component(self):
        source = self.root / "debt.json"
        old, new = self.root / "old", self.root / "new"
        for folder, version in ((old, "1"), (new, "2")):
            source.write_text(json.dumps([dict(vendor="example", component="demo",
                                              current_version=version, example_paths="a, b")]))
            self.cli("import", folder, f"technical-debt={source}")
        row = json.loads((new / "findings.jsonl").read_text())
        self.assertIsNone(row["issue_id"])
        self.assertIsNone(row["start"])
        self.assertEqual(row["examples"], ["a", "b"])
        self.assertEqual(json.loads(self.cli("review", new, "--previous", old))["changes"],
                         {"changed": 1})

    def test_reject(self):
        self.assertFalse(self.ingest("bad", [dict(ROW, line=None)], fails=True).exists())
        path = self.ingest("safe", [ROW])
        self.ingest("safe", [], fails=True)
        (path / "security.json").write_text("[]")
        self.cli("review", path, fails=True)


if __name__ == "__main__":
    unittest.main()
