# Global engineering methodology

Move shared engineering guidance from the parent workspace to one maintained
template and one delimited personal installation. Keep Chisle and operational
tooling scoped to the workspace. Preserve repository exceptions and earlier
unpublished edits. No publication, live operations or client reconfiguration.

- AC-001. Verify both backups and preserve bytes outside the migrated sections.
- AC-002. Reconcile current routing and recovery instructions and validate links.
- AC-003. Inspect fresh prompt inputs and skills across six starting contexts.
  Distinguish instruction presence from behavioral evaluation.

Stop on drift. Restore the workspace sections first and remove only this
installation's block after comparison with the private rollback copies.

## Approved scope update

AC-004 supersedes the initial workspace-only Chisle choice. Move activation
and precedence to the global source, preserve opt-outs and verify six fresh
contexts. Leave the managed plugin and operational instructions intact.

## Repeatable evaluation

AC-005. Provide an opt-in bounded CLI run with predefined prompts, private
results, independent conversations and explicit limits on behavioral claims.
Stop on client failure. No production contact, CI or application edits.

## Instruction hierarchy reconciliation

AC-006. Preserve repository safeguards and managed integrations while replacing
stale boilerplate. Require workspace discovery for direct starts and verify
the policy and actual reads. AC-007. Add a private structural audit, test
failure reporting and reconcile both snapshots. Use existing approvals.
No publication. Recover the prior policy and DNS placeholder from the
verified private backup if needed.

## Repeatability and semantic review

AC-008. Review instruction conflicts against operational evidence. Verify
the installed audit skill and preserve the prior bundle for recovery.
AC-009. Run three independent qualifications, retain individual signals and
compare outcomes. Check direct and nested workspace reads separately from
discovery. Stop on execution or cleanup failure. No target access or publication.

## AC-014 Long-running operation supervision

The methodology owns the [shared requirement](../../templates/engineering-methodology.md#long-running-operations-and-unattended-supervision).
The [change-control skill](../../skills/change-control/SKILL.md#prepare-once-approve-the-operation-execute-and-accept)
places the checks in existing change records. Use the
[NTP W-006 early exit](../../../homelab-ntp/changes/2026-12-13-serial-shm-trial/WORK.md#w-006-early-exit)
as the first acceptance case. Keep controls proportionate to consequences.

1. Verify maintained and installed instructions separately. Check a routine
   local task and an unattended measurement with a recovery deadline.
2. Monitoring owns a dedicated observer outside the worker and workstation
   failure domains. Check operation identity, both invocations, accepted
   receipts and completed segments. Detect loss of the observer independently.
   Reuse existing infrastructure where it meets the required response times.
3. Notification owns secure routing and delivery evidence. Use the
   [agreed handoff](#ac-014-monitoring-and-notification-handoff). Demonstrate receipt by the intended
   person and escalation to the backup when no one acknowledges.
4. NTP owns timestamp continuity, progress signals, independent reversal,
   attendance and final verification. Prove early exit and normal completion
   separately. Link evidence back here before closing AC-014.

Keep numerical targets in the pilot. Measure from the event to recipient
delivery including polling and transport. Rehearse failure and recovery
offline first. Installation, live tests, sending and a new receiver trial
remain outside this transfer.

### AC-014 Monitoring and notification handoff

The operator agreed to this division of responsibility on December 15.
It defines the interface for offline design. Follow the
[NTP pilot limits](../../../homelab-ntp/changes/2026-12-13-serial-shm-trial/WORK.md#proposed-minimum-controls-for-attended-long-runs)
for the first qualification. Arm and verify coverage before any pilot
mutation. Continuous attendance alone cannot waive this pilot requirement.

| Owner | Sends | Checks |
| --- | --- | --- |
| NTP (W-023) | Operation identity, admitted boots and invocations, phase, last accepted receipt, committed segment and UTC progress time. Report worker exit, reversal and final disposition separately. | Verify recovery against the original deadline and complete attended acceptance. Keep a failed measurement failed. |
| Monitoring (W-021) | Open an incident on failure, stale progress or lost coverage. Send Notification the operation and incident IDs, event and detection times in UTC, phase, last progress, severity, deadline and required action. | Own incident state, deduplication and escalation timing. Independently detect observer loss and ensure escalation survives loss of the observer itself. |
| Notification (W-022) | Route to the assigned primary and, on escalation, the backup. Return incident ID, route role, attempt time, transport outcome, recipient evidence and authenticated acknowledgement with actor and UTC time. | Verify identity and incident binding. Keep destinations, credentials and raw receipts private. Report missing evidence as unknown. |

Start the escalation clock at the first critical event, using the first
missed deadline for silence. Preserve that time across retries and restarts.
Escalate immediately on known primary delivery failure or at the pilot
deadline without a matching acknowledgement. A late or duplicate reply
cannot reverse escalation. Acknowledgement assigns attendance. It cannot
close an incident, authorize a change or postpone recovery. Track backup
receipt and unresolved coverage through final disposition.

Before sending, walk through worker exit followed by successful reversal,
monitor loss, stalled progress, observer loss, failed delivery, missing or
wrong acknowledgement, failed recovery and normal completion. Identify
the independent timer and fallback route, responders and how receipt
will be established. Budget polling, transport and clock uncertainty
against each delivery limit. Record an unmet limit if it cannot be proven.
Seek separate approval for exact recipients and content before any send.

## Operational approvals

AC-010. Install a proportional approval policy, both skills and private
snapshots. Verify backups, preserve exact gates and restore changed files
from the verified copies on unintended drift.
AC-011. Review repository controls, scanner exposure and operator guidance.
AC-012. Exercise bounded corrections, material changes and fleet safety in
three CLI trials. Distinguish observed decisions from automated signals.
AC-013. Review authenticated findings when available. Evaluate one separately
authorized deployment before widening adoption. No live action or publication
is authorized by this record.

AC-011 follow-up. Classify each inventoried path and related gates, simplify
redundant operator steps, reconcile fresh setup and verify allowed, rejected,
corrected and recovery paths locally. Preserve sealed artifacts and live limits.

AC-013 W-015 follow-up. Reconcile authenticated findings and NTP exports,
verify full action pins and audit detection, review scanner exceptions and
require verified HTTPS for new weekly Nautobot checker installations.
The operator approved the repository-only reverse proxy contract. Keep
installation blocked pending an approved route. Preserve recurring delivery.
Correct local failures in source. Separate publication, rescan, live rollout
and recovery decisions from local qualification.

### AC-014 implementation scope

The operator subsequently approved W-020 installation and qualification
and W-021 and W-022 repository implementation. Verify locally with W-006
as the first case. Keep live installation of services, recipient tests
and a new trial separate. Preserve previous decisions and consumed inputs.

### Approved single-operator pilot amendment

This supersedes the earlier two-person handoff for qualifying solo runs.
Require verified independent automatic recovery to a safe state before
admission. If recovery requires a person, retain staffed coverage or defer.
Aaron receives the fleet Apprise alert. Preserve the three-minute observer
loss limit and five-minute acknowledgement escalation. Record a shared
outage as lost coverage. Never claim backup receipt from simultaneous
delivery to Aaron. The 60-second backup receipt limit applies when a
separate backup responder is required.

Check offline that a solo run requires recovery evidence, preserves
escalation and accepts only the assigned actor. Verify one-time reminder
timing and identity across projects. Stop before live scheduling.

### W-021 and W-022 offline follow-up

Use the existing receiver tests to distinguish an independent local pass
from a restart, timeout or missing receipt. Keep the original time budget,
client protection and attended acceptance. Exercise only local decisions.
For reminders test whether a successful spent one-off can be distinguished
from pending, failed, changed or unrelated definitions. Stop before host
contact, live inventory, deletion or delivery.
