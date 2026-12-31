# Code Registry review

## Current position

December 30. [W-013 remains overdue](RESULT.md#december-30-continuity-check).
All ten vaults remain readable. Aaron still needs account and billing
evidence. W-005 awaits complete current exports and revision evidence.

## December 29 position

December 29, 11:06 CST. [W-013 continuity check](RESULT.md#december-29-continuity-check)
remains P0. The pre-cutoff check is overdue. All ten vaults still answer
the listing request at their December 28 versions. Account access and
charged volume need confirmation. W-005 coverage remains incomplete. [Ten individual checks](RESULT.md#december-29-individual-reconciliation) leave one NTP transport question open.

## Earlier review

The [initial handoff](RESULT.md#december-28-review-handoff) preceded the live comparison.

## Previous positions

December 25, 22:51 CST. [Both histories still predate publication](RESULT.md#december-25-late-review).
Recheck provider eligibility December 26 after 13:55 CST.

December 25 evening. [W-013 published comparison](RESULT.md#december-25-published-delta)
found both priority histories unchanged. No provider savings confirmed.

December 25. [Current scan only](RESULT.md#december-25-volume-and-weekly-scope).
The prior exports and MCP results crossed a replacement. Prior counts
are historical and do not measure open work this week.

December 24. The Monday copy requires human review. The December 28 check-in is verified. No intervention window applies.

December 22. [W-005 comparison](RESULT.md#december-21-copy-review) found incomplete occurrence coverage and conflicting synchronization metadata. The read-only MCP connection works.

2026-12-15 23:04 UTC. [W-012 qualified locally](RESULT.md#ntp-foundation-package-retrieval). W-003 has 288 pending NTP entries. W-004 remains in progress.

## Next action

W-013. Aaron should check the dashboard, charged volume and provider
update eligibility now without consuming a sync. If restricted, establish
the provider's recovery terms. Otherwise confirm the cutoff and processing
window before considering a sync. Preserve all ten vaults. W-005 needs
complete category exports and revision evidence.

## Tasks and findings

| ID | Criterion | State | Disposition |
| --- | --- | --- | --- |
| W-001 | AC-001 | Resolved | Verify intake against both NTP schemas. One snapshot cannot exercise recurrence, malformed input or duplicate rejection. Use small local records for those contracts and stop at deterministic checks. |
| W-002 | AC-002 | Resolved | Updated fresh installation and guide. Five files matched and fresh discovery passed. |
| W-003 | AC-003 | In progress | NTP reviewer verified [signed index enforcement](RESULT.md#december-29-metadata-trust-review). Recheck HTTP transport at the next image review. The 288 earlier entries are historical. |
| W-004 | AC-003 | In progress | Server Configs reviewer to examine the current completed version only. The 1,149 earlier entries are historical. |
| W-005 | AC-003 | In progress | Review each replacement independently under the [weekly schedule](../../docs/code-registry-review.md#weekly-cycle). Check version, exact revision and complete coverage before claiming acceptance. |
| W-006 | AC-001 | Resolved | Technical debt has component rows without line or ID. Preserve raw paths and distinguish derived identities. Add one component test for this distinct contract and check all five real rows. |
| W-007 | AC-003 | Resolved | OWASP Top 10 selection excluded the unclassified clockmaker error. [Replacement matches all 33 original reports](RESULT.md#corrected-security-export). |
| W-008 | AC-003 | Resolved | [Caddy W-030](../../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/RESULT.md#revision-3-live-results) and [Nautobot weekly W-015](../../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#december-22-weekly-acceptance) use authenticated HTTPS. Independent recurring protection remains W-031. No rescan inferred. |
| W-009 | AC-003 | Resolved | [HTTPS replacement verified](RESULT.md#december-29-webmin-transport-review). Webmin W-015 retains access acceptance. W-005 retains scan verification. |
| W-010 | AC-003 | Resolved | NTP maintainer corrected all three input boundaries locally. Existing tests missed post-check replacement. Focused checks now cover verified execution, drift and the historical recovery launcher as evidence only. Before use, rebuild and approve a fresh bundle. Publication and rescan remain pending. |
| W-011 | AC-003 | Deferred | The 173 gaps limit historical acceptance. Revisit only for a reproduced current finding or independent recovery obligation. No historical queue. |
| W-012 | AC-003 | Resolved | Replaced two missing mirror URLs with dated Debian snapshot URLs. All 56 foundation packages passed fresh retrieval, verification and identity checks. Require fresh signed resolution against the new manifest before installation. |
| W-013 | AC-004 | Open | P0. Aaron and repository owners to verify the [December 29 capacity risk](RESULT.md#december-25-volume-and-weekly-scope). The pre-December 29 target was below 300,000 charged lines across all ten vaults. [Continuity still unconfirmed](RESULT.md#december-30-continuity-check). No extension, upgrade, pause or assumed exclusions. [December 28 volume failed](RESULT.md#december-28-follow-up). [Confirm continuity and measured reduction](RESULT.md#capacity-reduction-review). |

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
  "last_reconciled": "2026-12-30",
  "next_action": "W-013",
  "blocked_by": [
    "W-005 acceptance needs complete coverage and revision evidence for the current scan"
  ],
  "decisions": [],
  "reviews": []
}
```
