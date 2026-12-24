# Code Registry review

## Current position

December 24. The Monday copy requires human review. The December 28 check-in is verified. No intervention window applies.

December 22. [W-005 comparison](RESULT.md#december-21-copy-review) found incomplete occurrence coverage and conflicting synchronization metadata. The read-only MCP connection works.

2026-12-15 23:04 UTC. [W-012 qualified locally](RESULT.md#ntp-foundation-package-retrieval). W-003 has 288 pending NTP entries. W-004 remains in progress.

## Next action

W-011. NTP reviewer to locate the original historical artifacts and metadata for the 173 evidence gaps. Record any unavailable inputs against the assessed revision.

## Tasks and findings

| ID | Criterion | State | Disposition |
| --- | --- | --- | --- |
| W-001 | AC-001 | Resolved | Verify intake against both NTP schemas. One snapshot cannot exercise recurrence, malformed input or duplicate rejection. Use small local records for those contracts and stop at deterministic checks. |
| W-002 | AC-002 | Resolved | Updated fresh installation and guide. Five files matched and fresh discovery passed. |
| W-003 | AC-003 | In progress | Code Quality matches the prior AI export. Initial 483 pending reduced to 288. Verify scope and finish the outstanding assessments. Reconcile every entry and link existing remediation. |
| W-004 | AC-003 | In progress | Second intake complete. Trace watchdog loading and module pins. Reconcile 1149 pending entries and verify scope. |
| W-005 | AC-003 | Blocked | December 21 comparison retained. Verify analyzed commits and reconcile 17 missing quality IDs from the versioned Server Configs export. Recheck on evidence arrival or December 28. See [MCP setup](../../../homelab-docs/docs/code-registry-mcp.md). |
| W-006 | AC-001 | Resolved | Technical debt has component rows without line or ID. Preserve raw paths and distinguish derived identities. Add one component test for this distinct contract and check all five real rows. |
| W-007 | AC-003 | Resolved | OWASP Top 10 selection excluded the unclassified clockmaker error. [Replacement matches all 33 original reports](RESULT.md#corrected-security-export). |
| W-008 | AC-003 | Resolved | [Caddy W-030](../../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/RESULT.md#revision-3-live-results) and [Nautobot weekly W-015](../../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#december-22-weekly-acceptance) use authenticated HTTPS. Independent recurring protection remains W-031. No rescan inferred. |
| W-009 | AC-003 | Open | Webmin owner to revisit the documented LAN HTTP exception and record explicit risk disposition or verified encrypted replacement. Preserve current boundaries. |
| W-010 | AC-003 | Resolved | NTP maintainer corrected all three input boundaries locally. Existing tests missed post-check replacement. Focused checks now cover verified execution, drift and the historical recovery launcher as evidence only. Before use, rebuild and approve a fresh bundle. Publication and rescan remain pending. |
| W-011 | AC-003 | Open | NTP owner to locate the historical installed tree, build logs and original package metadata or document gaps against the exact recorded revision. Do not substitute current hosts for past artifacts. |
| W-012 | AC-003 | Resolved | Replaced two missing mirror URLs with dated Debian snapshot URLs. All 56 foundation packages passed fresh retrieval, verification and identity checks. Require fresh signed resolution against the new manifest before installation. |

## Standing limits

Preserve the plan’s acceptance and recovery requirements. No operational
authority carries forward from a dated record.

## Portfolio

```json
{
  "schema": 1,
  "project": "code-registry-review",
  "owner": "personal-codex-skills",
  "status": "in-progress",
  "last_reconciled": "2026-12-22",
  "next_action": "W-011",
  "blocked_by": [
    "W-011 original historical evidence missing",
    "W-005 analyzed revisions and 17 Server Configs quality occurrences unverified"
  ],
  "decisions": [],
  "reviews": [
    {
      "task": "W-005",
      "due": "2026-12-28",
      "resume": "2026-12-28T07:15-06:00",
      "reminder": "verified",
      "kind": "review",
      "owner": "Code Registry reviewer",
      "step": "Recheck the outstanding December 21 gaps and next Monday copy. Compare all categories separately. No console required.",
      "evidence": "Completed provider scan and three category exports. Check on receipt if delayed.",
      "deadline": null
    }
  ]
}
```
