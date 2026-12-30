# Codebase Memory work ledger

## Current position

2026-12-29 review. Personal installation accepted. The tool remains in active use. The installation receipt is the baseline for maintenance. See the [plan](PLAN.md) and [result](RESULT.md).

Accepted. No further local deployment work remains.

## Tasks and findings

- W-001 (AC-001, In progress). Replace outdated watcher guidance across the
  skill, workspace and lifecycle guide. Add query selection, callback checks,
  snapshot comparison and schema discovery. Verify pinned source and cases.
- W-002 (AC-002, In progress). The prior parent-session check failed on 0.12.1.
  With watching enabled, can a successful explicit index register another
  Git root and track a rename and restoration? Require observed watch and
  symbol results before deploying. Use a private temporary cache and root.
- W-003 (AC-003, Open). Verify the existing manifest, backup and rehearsal,
  then install and verify file identity and discovery.

## Execution record

The user accepted the five-part audit recommendation on December 14.
The approved target is the standalone personal skill only.

W-002 observation. The first isolated index succeeded. Immediate status reported
`watched=false` and `not_session_project`. The client closed normally before
editing. Inspect registration timing and session requirements before retesting.

The fixture used HOME itself as the working directory. The release requires
a session project and root for background eligibility (application.c lines
2625–2680). Use a distinct workspace beneath HOME as on this workstation,
retain the non-Git parent, and inspect daemon watch events and status.

W-002 Resolved. The separate workspace registered the explicitly indexed Git
target, progressed from pending to git and recorded a scan. The graph reflected
the rename after 4.1 s and restoration after 6.1 s with no manual refresh.
Both temporary roots were removed. The first observation rules out assuming
registration from success alone. It does not isolate a universal cause.

W-001 Resolved. The immutable release archive matched the three recorded
candidate hashes. Reviewed all 13 cases against the source and the connected
tool schemas. Metadata, relative links and both repositories' applicable
pre-commit checks passed. Fresh CLI discovery found one enabled entry.

W-003 In progress. Deploy the reviewed file hashes after comparison with
the original manifest and private file rollback rehearsal.

W-003 Resolved. Backup verification and rollback rehearsal passed before
replacement. Both changed files were installed. All three deployed hashes
match the candidate. Fresh CLI discovery reported one enabled entry and
zero load errors. See [result](RESULT.md).

## Next action

W-004. On server or watcher changes, the Skills maintainer must verify canonical project coverage, registration and a completed watch scan against a changed source. Compare source and installed manifests, recovery copy and fresh discovery before accepting a replacement.

## Portfolio

```json
{
  "schema": 1,
  "owner": "personal-codex-skills",
  "project": "codebase-memory",
  "status": "in-progress",
  "last_reconciled": "2026-12-29",
  "next_action": "W-004",
  "blocked_by": [],
  "decisions": [],
  "reviews": []
}
```
