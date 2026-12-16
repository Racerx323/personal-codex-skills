# Global policy migration

## Current position

December 16 UTC. W-021 identified direct IPv4 and IPv6 exposure on .51.
No automatic isolation on verifier failure is established. W-023 and
the NTP retry remain blocked. W-022 cleanup preview remains offline.

## Next action

W-021. NTP and Network owners to map .51-only dependencies and review
dual-stack isolation with an independent .50 service path. Monitoring
must retain the hold until host verification, independent coverage and
attended acceptance are qualified. Live checks, sends, deletions and
operational changes require separate scope.

## Tasks and findings

| ID | Criterion | State | Disposition |
| --- | --- | --- | --- |
| W-001 | AC-001 | Resolved | Verified installation and backups in [results](RESULT.md#ac-001-installation) |
| W-002 | AC-002 | Resolved | Reconciled routing and corrected heading in [results](RESULT.md#ac-002-ownership) |
| W-003 | AC-003 | Resolved | Parent rule absent in direct start. Verified global discovery in [results](RESULT.md#ac-003-discovery-and-decision-review) |
| W-004 | AC-004 | Resolved | [Global Chisle discovery](RESULT.md#ac-004-global-chisle) |
| W-005 | AC-005 | Resolved | [Measurement correction and baseline](RESULT.md#ac-005-repeatable-cli-evaluation) |
| W-006 | AC-006 | Resolved | [Instruction hierarchy](RESULT.md#ac-006-instruction-hierarchy) |
| W-007 | AC-007 | Resolved | [Structural checks](RESULT.md#ac-007-structural-audit) |
| W-008 | AC-008 | Resolved | [Semantic decisions](RESULT.md#ac-008-semantic-review) |
| W-009 | AC-009 | Resolved | [Trial comparison](RESULT.md#ac-009-trial-comparison) |
| W-010 | AC-010 | Resolved | Compare installed instructions and skills with source and verify snapshots. |
| W-011 | AC-011 | Resolved | Reopened after the initial review missed executable coverage. [Classified all 60 paths and checked the revised approval controls](RESULT.md#w-011-executable-follow-up). |
| W-012 | AC-012 | Resolved | Verify local checks and inspect three independent trials. [Review](RESULT.md#ac-012-qualification). |
| W-013 | AC-013 | Resolved | Check the authenticated report against source and distinguish digest alerts from other findings. [Review](RESULT.md#ac-013-field-evaluation). |
| W-014 | AC-013 | Open | Operator approved the comparison on December 15, 2026. At the next separately approved routine deployment record the [pilot comparison](../../docs/change-control.md#decide-what-changed). Close after the deployment owner links the result comparing prompts, corrections, stops and scanner findings, with any baseline gaps identified. |
| W-015 | AC-013 | Blocked | Workflow and notification owners to review action pins and transport at the next security review. See private review under approval-O4r7vpSw. Close on documented disposition and rescan. [Local corrections and remaining acceptance](RESULT.md#w-015-security-review). Fresh workflows updated. Obtain restricted proxy DNS name, certificate trust and protected backend design. Weekly installation blocked until the route is qualified. Publication, deployment and rescan require separate authority. |
| W-016 | AC-011 | Resolved | Removed manual digest entry in the extensionless NTP launcher. [Offline prompt, worker binding and recovery checks](RESULT.md#w-011-executable-follow-up). |
| W-017 | AC-013 | Resolved | Shared audit missed step references. Detected twelve before pinning and zero after. See [results](RESULT.md#w-015-security-review). |
| W-018 | AC-013 | Open | NTP owner to review the separate plaintext release checker after notification owner supplies a secure route. Close after source, installation, delivery and rescan checks. |
| W-019 | AC-013 | Resolved | Remove only unused exact server exceptions. Removed twelve after default and all-ref history scans. Preserved multiline matches. [Evidence](RESULT.md#w-015-security-review). |
| W-020 | AC-014 | Resolved | [Installation, verified backups, snapshots and three behavioral trials](RESULT.md#ac-014-installation-and-handoff). |
| W-021 | AC-014 | In progress | [Direct client exposure and protection](RESULT.md#w-021-direct-client-protection). Monitoring owns detection, incident state and escalation timing. Verify the [candidate](RESULT.md#ac-014-installation-and-handoff) with an independent collector and scheduler. Demonstrate worker exit, monitor exit, stalled capture and observer loss within the pilot limits. |
| W-022 | AC-014 | In progress | [One-time reminder confirmed](RESULT.md#w-022-live-reminder). Notification to qualify incident-bound acknowledgement and failure escalation separately. Review the [legacy definition](RESULT.md#w-022-reminder-retirement) before any cleanup. The SSH exception expired after this test. |
| W-023 | AC-014 | Blocked | homelab-ntp to qualify [W-006](../../../homelab-ntp/changes/2026-12-13-serial-shm-trial/WORK.md#w-006-early-exit) after W-021 and W-022. Timestamp continuity and first joint timing rehearsal passed offline only. Require observed recovery and final disposition without erasing a failed measurement. Link the pilot result here. |
