# Global policy migration

## Current position

[W-024 monitoring](RESULT.md#w-024-attended-deployment) passed on both
proxies. The [archive and reset](RESULT.md#w-024-archive-and-reset) are published. [Scheduled coverage](RESULT.md#w-024-december-18-timer-results) passed.
Reboot persistence remains open.
[W-015 inactive staging](RESULT.md#w-015-attended-credential-staging) passed.
The [archive and reset](RESULT.md#w-015-archive-and-reset) are published. [Paired qualification](RESULT.md#w-015-restricted-finalizer-review) passed offline. [W-015 is published](RESULT.md#w-015-edge-publication-checks) and unexecuted. [CI passed after the scope correction](RESULT.md#w-015-regression-scope).
[W-022 laptop trust](RESULT.md#w-022-laptop-trust-check) stopped before login. Aaron confirmed the [prior destination](RESULT.md#w-022-prior-destination). Identity and idle state remain unverified.
Retain signed replies,
manual renewal and the W-021 hold. W-023 and the NTP retry remain blocked.

## Next action

W-015. Review the attended edge deployment scope and remaining checkout changes before seeking execution authority.
Keep edge publication and sender cutover on hold.
W-022. Seek a fresh attended read-only laptop check using the original personal SSH profile and 10.1.3.75. Verify identity first and report idle units separately before reconsidering isolation.
Do not arm a live incident.
Verify boot persistence
at the next approved reboot. Preserve the empty auth file and outstanding
reminders for separately authorized cleanup. No further live work authorized.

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
| W-015 | AC-013 | Blocked | Workflow and notification owners to review action pins and transport at the next security review. See private review under approval-O4r7vpSw. Close on documented disposition and rescan. [Local corrections and remaining acceptance](RESULT.md#w-015-security-review). Fresh workflows updated. Qualify the [ingress and sender controls](RESULT.md#w-015-guard-and-sender-implementation) before rollout. Require W-024 before closeout. Inactive [credential staging](RESULT.md#w-015-attended-credential-staging) passed. Weekly cutover awaits live route acceptance. Publication, deployment and rescan require separate authority. |
| W-016 | AC-011 | Resolved | Removed manual digest entry in the extensionless NTP launcher. [Offline prompt, worker binding and recovery checks](RESULT.md#w-011-executable-follow-up). |
| W-017 | AC-013 | Resolved | Shared audit missed step references. Detected twelve before pinning and zero after. See [results](RESULT.md#w-015-security-review). |
| W-018 | AC-013 | Open | NTP owner to review the separate plaintext release checker after notification owner supplies a secure route. Close after source, installation, delivery and rescan checks. |
| W-019 | AC-013 | Resolved | Remove only unused exact server exceptions. Removed twelve after default and all-ref history scans. Preserved multiline matches. [Evidence](RESULT.md#w-015-security-review). |
| W-020 | AC-014 | Resolved | [Installation, verified backups, snapshots and three behavioral trials](RESULT.md#ac-014-installation-and-handoff). |
| W-021 | AC-014 | In progress | [Activation review](RESULT.md#w-021-and-w-022-activation-review). Monitoring owns detection, incident state and escalation timing. Verify the [candidate](RESULT.md#ac-014-installation-and-handoff) with an independent collector and scheduler. Demonstrate worker exit, monitor exit, stalled capture and observer loss within the pilot limits. |
| W-022 | AC-014 | In progress | [One-time reminder confirmed](RESULT.md#w-022-live-reminder). [Route and reply decision](RESULT.md#w-021-and-w-022-route-and-reply-decision). Use the [installed observer](RESULT.md#w-022-inactive-replacement) and approved administrator model when qualifying the [solo session](RESULT.md#w-022-solo-session-implementation) and failure escalation separately. Review the [legacy definition](RESULT.md#w-022-reminder-retirement) before any cleanup. The SSH exception expired after this test. |
| W-023 | AC-014 | Blocked | homelab-ntp to qualify [W-006](../../../homelab-ntp/changes/2026-12-13-serial-shm-trial/WORK.md#w-006-early-exit) after W-021 and W-022. Timestamp continuity and first joint timing rehearsal passed offline only. Require observed recovery and final disposition without erasing a failed measurement. Link the pilot result here. |
| W-024 | AC-013 | In progress | [Deployment accepted](RESULT.md#w-024-attended-deployment). [Renewal guide](../../../homelab-notification/apprise-api/docs/CONFIGURATION.md#replace-the-apprise-sidecar-certificate) updated. [Both served chains matched](RESULT.md#w-015-published-archive-and-w-024-public-checks). [Scheduled checks passed](RESULT.md#w-024-december-18-timer-results). Verify persistence at the next approved reboot. |
| W-025 | AC-013 | Open | Aaron to complete the [SSLs.com checklist](../../../homelab-docs/docs/ssls-wildcard-renewal-review.md) before the next reactivation or plan renewal, whichever comes first. Close on a [documented decision](RESULT.md#w-025-provider-review). Keep manual renewal meanwhile. Independent of W-015. |
