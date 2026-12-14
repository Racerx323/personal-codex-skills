# Codebase Memory 0.13.0 skill update

## Objective and scope

Align the personal skill, workspace instructions and sibling homelab-docs
guide with the installed standalone release. Leave binaries, client settings,
existing indexes and publication alone.

## Baseline and approach

Start at `9eca948d332fd81a5d7626c7f93aa39652f1470a` with the 0.12.1 adaptation.
Check the tagged sources and local tools, qualify another root from a parent
session, then follow [installation and recovery](../../docs/installation.md).

## Acceptance criteria

- AC-001. Verify source hashes and license. Review all five changes against
  [cases](../../evals/codebase-memory/cases.json) and run repository checks.
- AC-002. Verify watch registration, rename and restoration in an isolated
  Git repository with the native server. Confirm cleanup.
- AC-003. Verify backup, file rollback rehearsal, installed hashes and fresh
  CLI discovery for the personal bundle.

## Execution boundary and recovery

The user authorized this local update and deployment. Stop on drift or failed
qualification. Restore only this verified bundle if deployment fails. Keep
the historical watch evidence separate from the new release contract.
