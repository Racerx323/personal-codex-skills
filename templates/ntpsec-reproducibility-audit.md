# NTPsec fresh installation and recovery audit

Use $project-cleanup-audit for a bounded, read-only assessment of my NTPsec
deployment. Return the findings in chat.

## Scope and objective

Start with `/home/aaron/code/homelab-ntp` and
`/home/aaron/code/homelab-server-configs`. Follow only relevant dependencies
into sibling repositories to establish ownership and implementation coverage.
Record revisions, local changes, reviewed evidence and exclusions.

Could a replacement server reproduce accepted production configuration and
behavior from a clean checkout, declared release artifacts, approved inventory,
documented prerequisites and current hardware observations? Separately assess
whether each recovery mechanism is proportionate to the failure it addresses.

## Installation review

1. Review deployment history, accepted commissioning records, upgrades, work
   ledgers, results, incident resolutions, retained evidence and open actions.
   Identify corrections, missing prerequisites, manual interventions,
   workarounds and configuration adjustments.
2. Trace each to its maintained implementation and operator instructions.
   Cover Clockmaker (`clockmaker.py`), supporting scripts, fresh and upgrade
   paths, foundation provisioning and Ansible, inventory, schemas, packages,
   build dependencies, GPSD, GNSS initialization, PPS, SHM pairing, NTPsec
   templates and rendering, ownership, modes, filesystem preparation, systemd
   startup and persistence, network and firewall prerequisites, monitoring,
   alerts, acceptance, recovery and rollback.
3. Identify reliance on undocumented steps, previous host state, archived
   scripts or bundles, private evidence, untracked files, workstation setup,
   corrections found only in documents or upgrade-only logic.
4. Separate permanent accepted behavior from temporary diagnostics, experiments,
   host exceptions and unresolved trials. Keep trials out of defaults.

## Recovery review

Apply fail-forward by default where safe. Assess dependency discovery,
compilation, staging, rendering, preflight, cutover, acceptance and loss of
time service or management access separately. Compare forward correction,
fail-back, containment, safe rebuild and stopping for state reconciliation.
Consider data integrity, access, time-service continuity, shared dependencies,
independent peer health and capacity, outage limits and existing authority.
Mark missing evidence explicitly.

Trace guards, timers, rollback journals, retained releases, restore inputs,
orchestration and recovery fixtures to their consumers and failure triggers.
Distinguish arming and cancellation from expiry, restoration and verified
service recovery. Identify duplicated or obsolete work and simulations that
cannot establish native behavior. For each proposed simplification, explain
the protection lost, applicable replacement and smallest sufficient check.
Retain all existing NTPsec guards pending separate review and authorization.
Do not treat a successful upgrade as proof that rollback works or is unnecessary.

## W-014 approval baseline

Check [W-014](../changes/2026-12-15-engineering-methodology/WORK.md#tasks-and-findings).
If the pilot is pending, use the [approval decision flow](../docs/change-control.md#approval-decision-flow)
to review one comparable prior routine NTPsec operation. Identify the operation,
scope and evidence supporting the comparison. Apply the rules in force at the
time when judging compliance.

Return a short baseline table in chat. Count operator prompts, repeat requests
for unchanged scope and manual checksum confirmations separately. Distinguish
automatic integrity checks from operator decisions. Identify covered corrections,
material changes, stops, recovery safeguards, fixture work and scanner findings.
Separate verified false positives from unresolved alerts. Cite sanitized evidence
references. Mark missing measurements unknown. If no comparable operation exists,
explain the gap without expanding the audit.

This audit cannot complete W-014 or authorize deployment. At the next separately
approved routine deployment, the deployment owner should compare like operations,
record results and baseline gaps in that deployment’s result, then link it from
W-014 before closure. If W-014 is already resolved, skip this baseline review.

## Deliverables

Return a findings matrix with ID, priority, original problem and resolution,
supporting evidence, owner and exact path, fresh-install coverage, upgrade
and recovery implications, documentation coverage, smallest correction and
verification, and remaining uncertainty. Classify installer findings as
Updated, Already covered, Not applicable or Outstanding.

Give a separate recovery disposition per mechanism with phase, consequence,
consumer, evidence and recommendation to retain, simplify, consolidate or
investigate. Identify recurring omissions suitable for regression checks and
name the existing suite or command that should own each.

Conclude with a fresh-install readiness verdict, recovery assessment, confirmed
blockers, unverified assumptions, prioritized remediation, ledger entries to
update and new actions to record.

## Limits

Use existing evidence and maintained source only. Distinguish source inspection,
local qualification and actual target verification. Assume nothing about
hardware equivalence, versions, configuration, ownership or completeness.
Do not modify files, ledgers, skills, artifacts or systems. Preserve historical
evidence and consumed bundles. No host contact, deployment, rebuild, guard
changes, recovery exercises, synthetic environments or fixture expansion.
Avoid unrelated cleanup or additional orchestration.
