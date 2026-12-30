# Harness Engineering ledger

## Current position

2026-12-29 review. Personal installation accepted. The tool remains in active use. The installation receipt is the baseline for maintenance. See the [plan](PLAN.md) and [result](RESULT.md).

## Execution history

Complete. Recheck the fixtures on the next scanner update.

- W-001 In progress (AC-001). Bind the reviewed inputs and separate local
  scanner changes from repository adoption.
- W-002 In progress (AC-002). A maturity gate can still read user settings.
  Require the safe configuration to exclude additional scopes before using
  its report. Check informational findings separately from the gate.
- W-003 Open (AC-003). Verify personal installation, backup and discovery.

W-001 Resolved. Bound seven release inputs at the 1.12.5 tag. The audit
command, skill and license match the prior pins. Updated the roadmap
and scanner references. Reviewed both example workflow pins without edits.

W-002 Resolved. A synthetic home and extra root entered the effective
scope despite a maturity gate. The private override excluded both. The
[fixture report](../../evals/harness-engineering/qualification.json) records
reference classifications, complete threshold failure and incomplete scan.
The same input scored identically with reference checks enabled and disabled.

W-003 In progress. The active installation matches the prior manifest.
Metadata, links, author review of the Clear Writing runbook literals and
tracked repository checks passed. Verify backup, replacement and discovery.

W-003 Resolved. The December 14 request authorized deployment. Verified
the backup, rehearsed file recovery and installed the three reviewed files.
Fresh CLI discovery passed in both contexts. Protected hashes matched.
The [manifest](../../docs/current-installation.json) records the backup and
installation. The tool-stack checks passed. vexp could not verify the
non-Git parent workspace. Repository validation ran directly.

## Next action

W-004. On upstream harness or configuration changes, the Skills maintainer must repeat isolation checks with a synthetic home and extra root, including refusal of unintended settings. Compare source and installed manifests, recovery copy and fresh discovery before accepting a replacement.

## Portfolio

```json
{
  "schema": 1,
  "owner": "personal-codex-skills",
  "project": "harness-engineering",
  "status": "in-progress",
  "last_reconciled": "2026-12-29",
  "next_action": "W-004",
  "blocked_by": [],
  "decisions": [],
  "reviews": []
}
```
