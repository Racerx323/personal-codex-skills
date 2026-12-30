# LikeC4 DSL refresh ledger

## Current position

2026-12-29 review. Personal installation accepted. The tool remains in active use. The installation receipt is the baseline for maintenance. See the [plan](PLAN.md) and [result](RESULT.md).

## Execution history

Complete. Review the fixtures at the next release change.

- W-001 In progress (AC-001). Replace invalid relationship defaults and
  stale references. Keep the local selector corrections and project pins.
- W-002 Open (AC-002). The 1.61.1 baseline passed 22 parser and seven
  semantic checks. Require coverage of changed syntax and confirm previews
  leave source unchanged. Separate author review from live model evaluation.
- W-003 Open (AC-003). Verify recovery, protected inputs, installation and
  fresh discovery. Reconcile inventory and client-specific limits.

W-002 observation. The first expanded selector test omitted the parent
container from its expectation. The computed view included the parent,
the related child and the external source, excluding the unrelated sibling.
The direct child selector included both children. Retain these exact sets.
The same CLI warned on an omitted title even with one typed relationship.

W-001 Resolved. Recorded all 19 released skill inputs and MIT license
at the 1.61.1 commit. Reconciled the references, project pin policy and
task contracts. Fixed a Markdown table alignment failure on the rerun.

W-002 Resolved. All 32 parser and 14 semantic checks passed, including the
revised container expectation, three previews and warning handling. All
40 IDs match. Retained local case 25 after testing configuration handling.
Author-reviewed the Clear Writing runbook literals. No independent model
scores. All 16 project files passed validation and formatting.

W-003 In progress. Both repositories passed scoped documentation checks.
The active 19 files match the prior manifest. Add only the new diff
reference beyond that file set. The user requested this deployment.

W-003 Resolved. Verified rollback outside discovery. The deployed hash
map matches all 20 source files. Protected files matched after fresh
discovery. The [manifest](../../docs/current-installation.json) records
the backup and three CLI checks. vexp could not verify the non-Git
workspace parent. Direct repository checks covered the edited files.

## Next action

W-004. On parser or DSL changes, the Skills maintainer must rerun parser and semantic cases and check discovery in all three contexts. Compare source and installed manifests, recovery copy and fresh discovery before accepting a replacement.

## Portfolio

```json
{
  "schema": 1,
  "owner": "personal-codex-skills",
  "project": "likec4-dsl",
  "status": "in-progress",
  "last_reconciled": "2026-12-29",
  "next_action": "W-004",
  "blocked_by": [],
  "decisions": [],
  "reviews": []
}
```
