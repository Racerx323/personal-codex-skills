---
name: project-cleanup-audit
description: Assess a repository and its project for cleanup, including code, tests, dependencies and all project-related local storage. Use for service simplification, suspected dead code, scope creep, architectural drift, pre-refactor reviews, active-project document overload, post-production documentation reviews, cleanup inventories and retirement planning.
---

# Project cleanup audit

Deliver a read-only assessment. Preserve the reviewed checkout, index, local
data and live systems. Use existing validation results or an isolated copy if
a useful check writes state. Return the assessment in chat unless the user
specifies another destination.

## Choose the review scope

Infer scope without a questionnaire. Apply later sections only as relevant.

- **Focused** for one question. Trace the affected decision and stop when
  answered. For removal include affected readers, storage and recovery.
- **Service architecture** for complexity. Compare install, routine work
  and recovery against the smallest sustainable design.
- **Comprehensive** for whole-project inventory, cleanup or retirement.
  Reconcile every file, data location, consumer and retention obligation.

Expand only for observed dependencies or risks. State gaps. For recurring
friction trace a real decision across instructions, skills, hooks, tools
and checks. Identify repeated effort and downstream costs of a correction.

## Start with the service

For a service or architecture review, first describe the smallest design
that meets the owner's requirements. Trace one fresh install, one ordinary
change and one consequential failure through recovery. Identify the
operator, supported upstream or platform behavior, required local policy,
and acceptance evidence for each. Mark unknown capabilities for verification.
Separate current operations from one-time transitions and historical proof.

Compare that design with the implementation by responsibility. A caller
shows use. Trace past wrappers, tests and policy checks to the outcome
that requires each mechanism. Ask what would fail if the entire mechanism
and its supporting machinery disappeared. Compare the cost of keeping it
with a native alternative, shared implementation or simpler procedure.
Preserve explicit constraints and safeguards for demonstrated risks.
Identify where orchestration costs more than the job it supports.

Lead the report with the proposed design and the largest avoidable costs.
Reconcile each family to retain, simplify, consolidate, replace, retire or
archive. Flag uncertainty instead of guessing. Separate stopping execution
from keeping evidence and deleting files. Quantify current maintenance
and defensible reductions in steps, dependencies, files or lines, without
double counting. Name the tradeoff, transition order, recovery and smallest
decisive test. Keep the detailed coverage and storage checks below.
For a focused review state exclusions and avoid whole-project conclusions.

Count embedded tests separately even inside deployment scripts. Distinguish
the current source from generated inputs and pinned recovery versions.
Report net savings after replacement code, checks, pins and operator steps.
Moving code alone saves no maintenance. Keep distinct failure checks.

## Establish purpose and consumers

Use this review for an existing project that has grown organically, an unfamiliar
codebase before refactoring, or a suspected accumulation of unfinished features.
Keep a targeted bug fix or performance investigation within its requested scope.
A greenfield project has no existing implementation to retire.

1. Record the checkout, revision, local changes and review boundaries. Start
   with the README for stated purpose, then design and planning records for
   intended boundaries, recent Git history for active work, and manifests for
   shipped components and dependencies.
2. Inventory major features from actual entry points, packages, routes, jobs
   and operator commands. For each, identify its purpose, consumer and
   completion state. Compare directory responsibilities with the documented
   design. Where two modules claim the same job, trace who owns the decision,
   the data and the failure path.
3. Ask whether each feature still belongs before improving it. For an
   undocumented or partial feature, check flags, history, owner intent and
   external contracts. Consider extraction only when there is an independent
   consumer and a useful boundary. Record uncertain ownership for review.

## Cover the supplied root

For comprehensive audits use the supplied root as the unit of review. Enumerate its
actual files and directories recursively, including working-tree additions,
deletions and ignored outputs. At a multi-project parent, identify the owning
checkouts and shared project data within the requested scope. Record exclusions
and their reasons. Do not require the operator to name each child directory.

Before assigning priorities, reconcile that inventory with the current install,
operations, maintenance and recovery entrypoints. Trace their inputs and workers
forward, then trace remaining files back to a current caller or an identified
operator and trigger. Apply the relevant document, script, test, configuration
and storage checks in each populated subtree. Include newly orphaned workers,
tests and review inputs when a producer is superseded. Check sibling consumers,
dynamic names and the difference between executing a file and pinning its digest.

Group files when they share a consumer and disposition. Before reporting, compare
the groups with the inventory so every file is accounted for once or covered by
a named exclusion. Split mixed groups until each recommendation is actionable.
For any unresolved family, state exactly what evidence or owner decision is
missing. Sampling can support a finding but cannot establish whole-root coverage.

## Review instruction meaning and operational justification

Include this review in applicable project audits. For an instruction-only
request, stay within the named policies and their supporting evidence.
Compare active global, workspace, repository and service instructions with
the owning runbook, implementation and acceptance record. Distinguish rules
actually loaded from rules available on disk. Respect the review boundary.

For each conflicting, duplicated, stale or disproportionate requirement,
cite both passages and the affected operation. Name the decision each would
produce, which rule governs and why. Check authority, phase, failure impact,
current consumers and whether a smaller check preserves required protection.
A local recovery deadline can constrain fail-forward. Brevity cannot remove
evidence. A passing fixture cannot demonstrate another host's capacity.
Trace permanent manual fixes into fresh provisioning.

Recommend retain, reconcile, simplify, relocate, remove or investigate.
Give the owner, proposed correction, risk of changing it and smallest
confirming check. If evidence or authority is uncertain, preserve protection,
flag the decision and state what would settle it. Report only. Never apply
a correction during the audit.

## Check that accepted fixes survive a fresh installation

For installation or change-record reviews, trace in-scope accepted corrections
from incident notes, manual steps and results to the current fresh-install
entrypoint and its instructions. Follow relevant package selection, inventory,
templates, generated inputs, service setup, validation and recovery across
authorized owners. Compare upgrade-only behavior with a clean checkout.
Check the actual consumer even when the ledger says the issue is resolved.

Flag accepted behavior that depends on prior host state, undocumented commands
or archived operation files. Distinguish temporary workarounds and experiments
from permanent requirements. Cite the finding, owning path, missing evidence
and smallest confirming check. Identify repeated omissions for review in the
owning ledger. Report inaccessible dependencies as unknown. Preserve unique
evidence and keep the audit read-only.

Trace inherited gates to a user limit, applicable rule, dependency or
demonstrated consequence. Flag phase errors, temporary cleanup applied
to persistent services, duplicated product features, extra approval
rounds and protections introduced only by a design choice. Compare fleet
precedent and identify material differences. Check whether test masks,
runtime assumptions or representation mismatches caused false failures.
Recommend the smallest correction while retaining required protections.
Return independent improvements to their owner without blocking other work.

## Review deployment approvals

Trace the proposal through instructions, launcher, verification and receipt.
Classify each gate as retain, simplify, relocate or retire with its risk and
owner. Flag duplicate prompts, manual hash entry, unjustified restrictions,
overbroad correction rights, missing integrity checks, expired or replayed
authority and unnecessary approval or recovery fixtures. Check fleet limits
and partial execution. Locate generated hashes in tracked records and review
scanner exceptions against their source. Separate verified nonsecret matches
from real drift, exposed secrets and vulnerable releases. Preserve historical
evidence and mandatory gates. Report gaps without exercising live operations.

## Review recovery cost and coverage

For in-scope recovery paths, identify the failure, phase, protected state,
consumer, trigger, deadline and consequences of loss. Compare safe forward
correction, authorized fail-back, containment and reproducible rebuild.
Verify redundancy assumptions from available evidence. Keep unknowns visible.

Flag duplicate rollback implementations, wrappers around native recovery,
obsolete fixtures and simulations that cannot answer the operational question.
Check whether a historical failure still warrants its guard. Distinguish
arming or cancellation from actual restoration. Identify what coverage would
be lost, the smallest confirming check and any required replacement before
recommending simplification. Retain guards when evidence is insufficient.
Never disable or exercise live recovery during an audit.

### Proportional containment

Check whether observed service impact or an unresolved risk at the
approved limit justifies containment. Flag measures based solely on a
failed verifier. Preserve mandatory recovery and existing deadlines.

## Review scheduled reminders

Compare pending and closed actions with private ownership records and
authorized inventory. Identify missing, duplicate, orphaned, obsolete
and failed reminders and capacity constraints. Distinguish cancellation
from completed delivery. Names alone never establish ownership. Report
unknown inventory and unresolved delivery separately. Preserve unrelated
entries and disputed or failed records. Recommend exact scoped retirement
and an owner for outstanding work. An audit grants no deletion authority.
Check quiet hours, expiring evidence, overdue attendance, manual fallbacks
and unverified occurrences. Reconcile completed or superseded Codex
one-offs only in an authorized maintenance task under the standing
procedure. Read-only audits report findings. Keep IDs and receipts private.

## Check ledger and reader accuracy

Compare the versioned summary with active tasks, review dates, blockers
and acceptance evidence. Identify legacy records for conversion on resume.
Check complex diagrams against the text, native configuration and stop
conditions. Flag ambiguous types, duplicated state, missing validation
and private data in machine artifacts. Rank work by current consequence:
deployment, recovery and security first, then installation, active
acceptance, architecture, examples and history. Preserve historical evidence.

Check portfolio inclusion by purpose and privacy. Flag duplicate tracking,
unregistered shared work and leaked personal context. Trace suspended work
to a trigger and owner. Verify cancellation did not imply acceptance or
erase duties. Sample evidence retrieval before recommending retirement.
Distinguish unavailable, moved and intentionally retired receipts and
protect the last required copy.

## Trace cross-project obligations

For linked changes trace the originating criterion through the receiving
ledger and back to returned evidence. Flag orphaned or one-way transfers,
duplicate status, contradictory amendments, missing owners, stale dates,
expired approvals and closure without acceptance. Separate real blockers
from independent work. Identify supporting projects that have outgrown
their objective and small tasks fragmented into unnecessary projects.
Check whether a new session can find the owner from either direction.
Compare guides with current manifests and installation paths. Recommend
one authority, affected links and the smallest confirming check per gap.
Do not convert historical statements into current orders or schedule work.

## Review project documentation and change records

Use this section on its own during an active project or after production
promotion. During active work, identify what still drives a decision, trial,
handoff or acceptance check. Keep those records available. Recommend consolidation
when overlapping documents make the current instructions hard to find. Identify
material for eventual production guides and label proposed behavior as planned.

At production closeout, establish the promoted system, revision and capabilities
from the acceptance record. Separate accepted capabilities from deferred or open
work. Keep unsupported promotion claims conditional. Limit source, configuration
and storage checks to those relevant to the documentation review.

Inventory every in-scope document, including plans, proposals, work ledgers,
incident notes, readiness reviews and qualification reports. Review mixed
documents by section. For each, identify the question a future reader needs
answered, who uses it, and which existing document owns the answer.

| Destination or disposition | What belongs there |
| --- | --- |
| Architecture | Current topology, component responsibilities, interfaces, constraints, and design decisions that explain the deployed system. Verify intended designs against accepted configuration. |
| Operations | Routine use, health checks, alerts, diagnosis, incident response and service recovery. Identify the operator, trigger, expected result and escalation point. |
| Maintenance | Planned upgrades, patching, rotation, retention, restore drills and lifecycle tasks. Preserve applicable prerequisites, cadence, validation and rollback. |
| Retained project history | Dated decisions, scoped approvals, acceptance evidence, incident timelines and receipts needed for provenance or recovery. Keep the revision and original limitations visible. |
| Open work | Unfulfilled criteria, deferred designs and outstanding risks. Identify an owner and an active tracking destination before retiring their original context. |
| Retirement candidate | Superseded proposals, duplicate notes and intermediate work with no unique decision, evidence, obligation or consumer. Identify the replacement or show why none is needed. |

Trace current commands, paths, prerequisites, configuration keys and links to
their consumers. Check inbound references from indexes, scripts, tests, sibling
runbooks and active work records, including links to headings. Resolve conflicting
instructions against current source and accepted state. A dated account can
remain accurate for its original revision after today's procedure changes.

For change-control records, follow each PLAN acceptance criterion through its
WORK item and disposition. At closeout, trace it to the RESULT verdict and cited
evidence. An open criterion or pending result is expected during active work. Use the
project's equivalent records where it uses other names. Flag unsupported
acceptance, orphaned work, unowned deferrals, and ongoing procedures found only
in the work ledger. Extract reusable guidance to its canonical owner and retain
the original evidence. Keep consumed commands and one-time authorizations out
of reusable runbooks.

For an example of document overload during active work, consider homelab-ntp's
`ntpsec/docs`. Its `OPERATIONS.md` links to a
statistics retention section in `ntp-architecture-deployment-plan-v1.0.md`.
Check that exact anchor before proposing to retire the plan. Likewise,
`OBS09-OBSERVATION-REVIEW.md` labels an earlier workstation procedure as
historical. Preserve its evidence role and distinguish it from current steps.

For either review, return a disposition table with one row per
document or mixed-purpose section: source and heading, audience and use,
recommended action, exact destination or replacement heading, supporting
evidence, and links or open obligations to preserve. Then order the proposed
moves: transfer unique material, verify destination content and references,
and only then retire redundant work product. Mark uncertain cases for owner
review. Leave files in place during the assessment.

## Establish the lint, test and build baseline

Find the commands the project actually uses in CI, hooks, task runners and its
contributor guide. Account for every standard lint, test and build check in
scope, including opt-in suites. Record command, revision, coverage, status,
warning/error counts, passed/failed/skipped tests and build time where available.
Use results tied to the reviewed revision or run applicable checks within the
read-only boundary. Mark unavailable checks and prerequisites explicitly.
A cached green build on another revision cannot establish this baseline.

Trace a representative warning to its cause. For skips, identify the condition
and where the check actually runs. Report pre-existing failures first and say
which conclusions they limit. Continue independent review work.

## Survey the codebase

Use project-native analyzers and scoped searches across the repository before
reading individual candidates. Count and group matches by category and path.
Distinguish raw occurrences from confirmed findings, including generated,
vendored and test-only matches in the search scope explanation.

| Find candidates | Decide what the evidence supports |
| --- | --- |
| Unused imports, declarations, modules, files or assets | Follow imports and references through packaging, public APIs, dynamic registration, templates, hooks, timers, CLI and recovery commands, and known sibling consumers. An empty text search alone leaves usage unresolved. |
| Parallel implementations, old filenames, commented-out code, dormant flags, placeholders, TODO/FIXME/HACK/XXX | Trace which version ships and what enables each path. Check history for compatibility periods, deferred work and an owner before proposing retirement. |
| A feature outside the stated purpose or a dependency used by only one feature | Trace the manifest entry to its build, runtime, optional or development consumer. Identify the behavior and downstream users affected by removal. |
| Repeated logic, large functions or files with several responsibilities | Use size outliers (for example 100-line functions or 500-line files) to choose samples. Identify independent reasons to change and compare contracts before recommending a split or shared implementation. |
| Swallowed errors, unchecked results or broad suppressions | Follow a concrete failing input to the caller. Determine whether the fallback is intentional, what becomes invisible and which check exposes it. |

Choose stack-specific searches where they apply:

- **JavaScript/TypeScript** — trace production console output, broad `any` types
  and apparently unused manifest entries through build tools, scripts and plugins.
- **Python** — inspect bare handlers, `except: pass`, unused imports and
  `type: ignore` comments. Check re-exports and optional imports before removal.
- **Go** — inspect discarded errors, unused declarations and empty error branches.
  Check whether the caller can distinguish partial success from failure.
- **Rust** — inspect production `unwrap`/`expect` and unused imports. Verify the
  invariant or failure behavior and account for conditional compilation.
- **HTML/CSS** — check internal links, orphaned assets, unused selectors and
  commented markup against templates, generated names and the built site.

## Review tests, CI and configuration

For a representative test, name the behavior its title claims, follow the
production entry point it exercises, and identify the assertion that would fail
if that behavior broke. Look for tautologies, exceptions caught by the test,
mocks that supply their own expected answer, and tests that only assert success.
In a disposable copy, a small deliberate regression can settle an uncertain
case. Record whether the test caught it. Recommend strengthening a weak test
when it is the only coverage for a required behavior.

Before merging or retiring tests, identify the failure that would go undetected
and compare prerequisites, failure modes and recovery paths. A skip in ordinary
CI can be expected for a real native qualifier. Read the
[Nautobot example](references/nautobot.md) for a worked decision.

Compare configured checks with the paths and events CI actually runs. Inspect
job conditions, skipped steps, allowed failures, disabled lint rules and inline
suppressions. Trace a representative violation to the check that would report
it and whether its failure blocks the build. Compare Git and container ignore
rules with packaged inputs and generated output. Match editor, formatter and
tool configs to active callers, including developer workflows outside CI.

Apply proportional verification. Flag excessive instrumentation,
unnecessary precision, repeated qualification and support work that
costs more than its operational benefit warrants. Identify the decision
each check protects. Show whether existing native evidence or a
conservative bound settles it. Recommend simplification only if required
coverage survives. Report unresolved uncertainty and retain mandatory
safeguards. An audit does not authorize removal.

## Simplify retained code

For code the project still needs, ask whether a caller could get the same
behavior through a simpler path. Look for wrappers that only forward arguments,
branches that produce the same outcome, and abstractions whose original purpose
no longer applies.

Trace a representative caller through the current and proposed paths, including
a relevant failure case. Check what each layer owns, such as compatibility,
validation, cleanup, or error reporting. Recommend **simplify** when you can
name the complexity removed, the behavior callers rely on, and the smallest
check that would verify it.

Recommend **consolidate** when multiple implementations enforce the same
contract and should change together. Similar-looking paths may still need
separate implementations when their failure handling or recovery obligations
differ.

## Reconcile temporary checkouts

Compare the owner's Git worktree list, the staging directories and ledger
even after failed attempts or admission stops. Check editor discovery,
stale registrations, detached commits, staged, unstaged, untracked and
ignored files, and adjacent support copies. Verify which versions are
integrated or recoverable. Identify the specific isolation need for each
retained checkout, owner and retirement trigger. Flag inactive copies
without a retention reason. Recommend the primary checkout for ordinary
work. Keep this audit read-only.

## Follow the data

Account for every project-related local location discoverable within scope.
Start with writers and follow readers back to their inputs. Resolve path
overrides from configuration, service units, launch scripts, environment
variable names and mount definitions. Follow newly discovered locations until
each has a disposition or an explicit coverage gap. Scope searches of shared
roots to project-linked names and references. Inspect metadata without
displaying secrets or opening unrelated private files.

| Surface | What to trace |
| --- | --- |
| Checkout and Git | Tracked, ignored, untracked and hidden files, fixtures, build outputs, common Git directory, worktrees, stashes, submodules and LFS objects. |
| Workspace | Sibling consumers, alternate checkouts, archives, shared inputs, evidence and task workspaces, including workspace-specific roots such as `.local-evidence` and `.local-workspaces`. |
| User and tooling | Configured XDG config, data, state, cache and runtime roots, tool indexes, environments, package caches, installed copies, credential-store references and custom paths. |
| Runtime and scratch | Configured temp roots, `$TMPDIR`, `/tmp`, `/var/tmp`, runtime directories, controller staging, sockets, PID files and active owners. |
| Services and containers | Databases, media, uploads, logs, spools, Podman storage, named volumes, bind mounts and writable layers. Map each container path to its backing location and host. |
| Recovery and mounts | Backups, snapshots, exports, independent comparison data, ownership receipts, protected inputs, mounted disks, network shares and Windows-backed paths under WSL. |

Distinguish documented target paths from observations on the workstation. A
local mount may expose remote data. Record configured but unresolved locations
without connecting to a target or mounting storage. Establish whether an item
is active, shared, reproducible, the sole required copy, or subject to retention.
For each deployment document used by a producer or runner, trace the specific
values read and decisions made. Distinguish executable inputs from documents
merely copied, hashed or mentioned. For a real dependency, identify its durable
owner, the migration for each writer and reader, and the check through the normal
entrypoint. For an incidental dependency, propose removing it and preserving
unique outcomes in history. Moving the file alone leaves the dependency intact.

When a review binds document bytes as evidence of an approved policy, identify
which sections carry that policy, which owner maintains it, and how new reviews
can bind just those sections while old receipts retain their original digest.
Classify dated instructions and open-status claims separately. After finding
one misplaced dependency, inspect the other bundle manifests and inbound links
in scope for the same pattern. Report each disposition in the same audit.

For script directories, account for each operation family in the first report.
Trace the preparation CLI, bundled workers, imports (including computed names),
active release lists, tests and rollback entrypoints. Distinguish a consumer
that reads an old receipt from one that calls the original program. For renamed
archive members, compare content digests. If a completed operation still has a
preparation command, establish who would use it today and which current policy
it implements. Scope retirement to the obsolete entrypoints and their exclusive
tests while preserving shared workers and tests of supported behavior. Include
tracked placeholders and ignored generated files. Report unresolved consumers
and the specific evidence missing for each disposition.

For configuration directories, group inputs by fresh installation, deployed
host comparison, verification and historical operations. Resolve generated
filenames and caller-supplied paths as well as literal references. For vendored
inputs, compare the local digest with the named owner's revision and current
source. Follow settings through rendering to the effective sender, destination
or other relevant behavior. Compare overlapping manifests by selected records,
order and scope, even when whole files differ. Record the selector and rejection
behavior that consolidation must preserve.

Measure material storage by allocated space and count hard-linked inodes once.
Group plausible duplicates by size, then verify content digests. Inspect the
largest archives' member inventories, including substantial nested archives;
compare inner payloads with each other and retained copies. Bound archive reads
and report inaccessible, encrypted or unexamined contents. Separate reclaimable
allocated bytes from logical duplicate bytes inside compressed or sealed bundles.
For consumed bundles, distinguish an active obligation to retain the exact sealed
bytes from a discharged operation whose outcome and unique proof suffice.

Before presenting the audit for disposition, reconcile each material storage
group with its consumers, unique proof, recovery obligations, proposed keeper
and retirement candidates. Report uncovered locations and the decision each
uncertainty prevents. Include these findings in the first review; deletion is a
separate action. A directory total or an inbound reference alone is insufficient.

## Report decisions

For a documentation-only review, use the documentation disposition table above.
For a whole-project review, give the scope, revision and baseline, then return two linked tables. Use short
location IDs to connect the findings to the inventory.

| Location ID and path or expression | Host or mount | Data, writer and readers | Owner and lifecycle | Evidence and status |
| --- | --- | --- | --- | --- |

Mark each location observed, configured but unverified, or inaccessible. Record
which surfaces were checked, those with no project-linked evidence, and any
limits on access, search coverage or attribution. Sanitize private identifiers
for the report's audience.

| Priority, tier and candidate | Location ID | Disposition | Evidence and consumers | Benefit, risk and recovery | Smallest confirming check |
| --- | --- | --- | --- | --- | --- |

Use the service dispositions above. For individual issues also use remove, repair, relocate or investigate. Rank by expected
benefit, strength of evidence, consequence of error and recoverability. Only
estimate reclaimable bytes from measurements that account for shared extents,
links and duplicate paths. Where ownership or an external consumer is unknown,
state what evidence would settle the decision. Finish with ordered proposed
actions and the retention conditions each depends on. Execution requires a
separately scoped request.

## Classify findings and agree on scope

| Tier | Typical change | What justifies it |
| --- | --- | --- |
| T1 — verified removal | Retire an unused file or abandoned experiment | Consumer, retention and recovery checks support deletion. |
| T2 — isolated fix | Repair a misleading test or stale lint suppression | The contract and focused verification are known. |
| T3 — focused refactor | Simplify a module or consolidate duplicate behavior | A caller trace and tests cover the behaviors to preserve. |
| T4 — architectural change | Move responsibility across modules or extract a component | The owner agrees on the boundary and affected consumers. |

Give an effort estimate where evidence supports it. Present findings and owner
decisions before settling implementation scope. Ask which uncertain features
must stay and which larger changes are worth pursuing. Put verified removals
and isolated fixes ahead of broader refactors when dependencies permit.
Reassess if the proposed cleanup adds layers, new files or a long migration:
identify the concrete maintenance or correctness benefit before recommending it.

For separately authorized implementation, confirm the baseline still describes
the working state. Apply one independently verifiable change at a time. After
each significant change, run affected tests and build/lint checks, compare
warnings with baseline, and stop on a regression. Isolate or undo only the
affected change while preserving other work. Commit verified changes when
commits are in scope. The audit itself ends with the findings and proposed checks.
