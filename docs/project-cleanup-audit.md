# Project cleanup audit

Ask the question in ordinary language. The skill [infers the scope](../skills/project-cleanup-audit/SKILL.md#choose-the-review-scope).

| Request | What the review covers |
| --- | --- |
| Why do these two scripts exist? | Trace their callers and the failure each prevents. Stop when the difference is clear. |
| Is maintaining this service too complicated? | Compare installation, everyday changes and recovery with a simpler design. |
| Audit the entire project for cleanup. | Account for every file and project data location, including ignored outputs, sibling consumers and recovery copies. |

For a proposed removal, check every affected reader and recovery dependency.
An unknown consumer keeps that recommendation open. Keep unrelated work moving.

## Service design review

Ask what the operator needs to install, change and recover. Follow
[the service review](../skills/project-cleanup-audit/SKILL.md#start-with-the-service)
before deciding which files to keep. Trace each caller back to a required
outcome. Include embedded tests and recurring operator work in the cost.
Estimate what would remain after replacing the mechanism and account for
lost safeguards. Keep a full audit's inventory and storage coverage.

The [three service reviews](../changes/2026-11-27-project-cleanup-audit/RESULT.md#ac-004-service-simplification)
show when to consolidate setup, simplify a renderer or retain an older
dependency. Assessment ends with recommendations. File removal and service
changes need their own scope.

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
