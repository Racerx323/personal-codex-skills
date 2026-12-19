# Project cleanup audit

Invoke `$project-cleanup-audit` with a repository and the scope you want
reviewed. For example, ask “Assess this project's backup tooling for cleanup,
including every local storage location its capture and restore paths use.”
For a whole-project assessment, give the repository root and any known sibling
consumers. The report links each proposed action to a storage location,
evidence, consumers and a check that would settle remaining uncertainty. Supply the parent once. The reviewer inventories its subtrees and follows install, maintenance, operations and recovery callers across directory boundaries. Each file needs a disposition or a documented exclusion.

## Instruction review

Apply the [semantic review](../skills/project-cleanup-audit/SKILL.md#review-instruction-meaning-and-operational-justification)
during relevant cleanup audits, onboarding, significant methodology or service
architecture changes, recovery redesign and recurring conflicts. Use a scoped
review when only one policy decision is in question. Start with structural
discovery evidence where available.

For example, ask which response governs if forward repair would exceed an
approved restoration deadline. Cite both rules, the observed conditions and
the authority for the applicable action. Preserve the guard while investigating
uncertainty. A review can recommend an edit without authorizing implementation.

During [test review](../skills/project-cleanup-audit/SKILL.md#review-tests-ci-and-configuration),
apply [proportional verification](../templates/engineering-methodology.md#proportional-verification).
For example, compare a proposed timestamp collector with existing
unit journals. If both establish the same decision, identify the added
maintenance cost. Preserve independent alert delivery and receipt checks
because a journal alone cannot prove either.

Apply the [decision flow](engineering-methodology.md#decide-whether-a-concern-should-stop-work)
to inherited blockers. Compare the original objective, fleet practice and
actual exposure. Check for a test-only restriction in a production guide,
a later observation blocking entry, or another service built to repeat a
native check. Record the smallest safe correction and who verifies it.
Leave mandatory recovery, authorization and evidence retention intact.

Check [lifecycle decisions](engineering-ledger.md#lifecycle-decisions)
against open duties and receipt retrieval. Check mixed projects for
unintended portfolio exposure and missing shared handoffs.

## Review examples

For an active project with accumulated work product, ask:

> Use $project-cleanup-audit on homelab-ntp/ntpsec/docs. For each document or
> mixed-purpose section, identify what still supports active work, what belongs in architecture, operations or
> maintenance, what evidence or open work needs retaining, and what project
> work product can retire. Name the destination and inbound links to preserve.

For a [fresh installation review](../skills/project-cleanup-audit/SKILL.md#check-that-accepted-fixes-survive-a-fresh-installation),
identify the accepted corrections and the repositories in scope. Ask for
each correction's maintained implementation, operator instructions and
remaining verification gaps. The reviewer reports findings without changing
the ledger or exercising a live installer.

For a [recovery review](../skills/project-cleanup-audit/SKILL.md#review-recovery-cost-and-coverage),
compare guards with the [failure strategy](change-control.md#failure-handling).
The [NTPsec audit prompt](../templates/ntpsec-reproducibility-audit.md)
combines installation and recovery questions in a bounded read-only review.

For a completed project, request a post-production closeout and identify its
promotion record. The reviewer can then reconcile acceptance criteria and decide
which work products have served their purpose.

The skill follows configured paths beyond the checkout. It distinguishes
documented target paths from local observations and records gaps when storage
is inaccessible or ownership remains unknown. It returns the audit in chat.
A request to apply selected findings is a separate operation.

The [source bundle](../skills/project-cleanup-audit/SKILL.md) is locally authored.
The supplied cleaning-up-codebases outline informed its purpose and review
questions. The [Nautobot example](../skills/project-cleanup-audit/references/nautobot.md)
records why conditional tests and historical evidence warranted retention.
Use the [installation procedure](installation.md) to deploy or compare the
complete bundle under `$HOME/.agents/skills/project-cleanup-audit`.

The [qualification record](../evals/project-cleanup-audit/qualification.md)
describes two read-only evaluations and their limits.

For related projects, [trace obligations](../skills/project-cleanup-audit/SKILL.md#trace-cross-project-obligations)
before recommending consolidation or retirement. Check dated actions against
evidence and distinguish missed work from an outdated summary.
