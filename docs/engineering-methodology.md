# Personal engineering methodology

The [maintained template](../templates/engineering-methodology.md) is the
single source for personal engineering defaults. Deploy its contents once
in the active Codex home. Keep the rest of the workstation file private.

## Begin a project

Follow the [intake decision](change-control.md#start-new-work) for
personal and fleet requests. Tracking follows the outcome. Registration
depends on an actual fleet relationship. Keep independent work local.

## Ownership

| Location | Responsibility |
| --- | --- |
| Global `~/.codex/AGENTS.md` | Chisle, skill selection, failure handling, reassessment, reproducibility, evidence and fixture limits |
| Workspace `~/code/AGENTS.md` | Discovery order, tooling, trusted destinations, bundle provenance, host continuity and private storage |
| Repository and service instructions | Mandatory checks, local exceptions, availability, data integrity, recovery and rollout requirements |

## Discovery across repositories

The [global discovery rule](../templates/engineering-methodology.md#workspace-discovery)
connects four levels. Codex loads global instructions. A session at the
workspace parent sees the workspace file. A direct Git checkout start can
skip that file, so the rule calls for reading it before repository work.
Within a checkout, apply the root instructions and then the instructions
for the nested service. Read any missing levels when switching projects.
If required instructions are unavailable, identify the gap before affected
work. A forward fix cannot delay an NTP guard or bypass a database checkpoint.

For a new checkout, keep local commands and constraints at its root. Add a
service file only for narrower requirements. Avoid placeholder Git markers.
Run `codex-config audit --report` to check discovery and links, then verify
a representative workspace-dependent request in a fresh session. Inspect
tool evidence of the read. A loaded rule alone cannot prove compliance.
The private configuration README documents audit scope and exit codes.
Repeat after project moves, routing changes or material CLI upgrades.

Install [personal skills](installation.md) separately. The global rule selects
Clear Writing for prose and Change Control for substantial or resumed changes.
The [change guide](change-control.md) owns the decision flow. Use the
[cleanup audit](project-cleanup-audit.md) for independent reviews.
Do not copy policy into individual skill bundles or each new repository.

## Findings and follow-up

Apply [finding reconciliation](../templates/engineering-methodology.md#reconcile-findings)
within tracked work. For a shared delivery issue, one owner can decide
when a retry is safe while each consumer proves its own recovery.
The [change-control check](../skills/change-control/SKILL.md#reconcile-findings-before-handoff)
covers handoffs and decisions that remain open.

## Selecting integrations

Apply [MCP discovery](../templates/engineering-methodology.md#mcp-discovery-and-credentials)
to local, remote and plugin-managed servers. Keep names and service guides
in the workspace inventory. When a configured tool is missing, compare
the active client and session with the intended registration. If permitted,
check a fresh session before changing credentials. An authenticated profile
read establishes identity only. Check relevant target visibility and data
coverage before relying on a result. A request for an offline review stays
offline even when the service is reachable.

## Chisle across projects

The [global default](../templates/engineering-methodology.md#chisle-default)
applies to development and troubleshooting in every session that loads the
policy. Use `normal mode`, `stop chisle` or `/chisle off` to opt out for the
session. Specialized workflows retain their full depth. Check the current
catalog for the managed plugin separately from the instruction block.

For rollback of the Chisle move, restore the prior global block and the
workspace Chisle section from the same private backup under
`20261215-chisle-*`. Preserve later unrelated edits and check discovery.

## Install or update

1. Resolve the intended client's Codex home and inspect the active instructions,
   including overrides. Reconcile any unexpected override before changing files.
   Compare the installed block with the last verified source. Preserve drift.
2. Back up the affected files in an owner-private directory outside discovery
   roots and verify the copies byte for byte. Keep the path private.
3. Review the template diff. On first installation append the full template
   on a separate line. For updates replace only the inclusive
   `user:engineering-methodology:start` through `user:engineering-methodology:end`
   comment pair. Stop on duplicate or incomplete markers. Preserve file mode,
   surrounding bytes and managed sections. Use an atomic same-directory write.
4. Compare the installed block with the template and unrelated bytes with
   the backup. Remove migrated workspace duplicates only after verification.
   Leave project requirements and instruction size settings intact.
5. From each intended starting directory run `codex debug prompt-input` in
   a new process. Inspect locally for one complete template and the expected
   project headings. Never publish raw prompt data. Check enabled skills and
   errors with fresh app-server `skills/list` using the same working directories.
   Repeat after client, profile, instruction or project-root changes.
6. Walk through a routine fix, deployment, failed cutover and missing installer
   prerequisite. Check the resulting decisions against the
   [migration results](../changes/2026-12-15-engineering-methodology/RESULT.md).
   Discovery alone cannot guarantee model decisions.

## Evidence collection

Use a private disposable directory for the process, its home and its
caches. Check where plugin installers and helper processes write before
starting. Retain only reviewed artifacts, verify the copies and run the
workspace evidence scan before retiring scratch data. Inspect unexpected
repositories for ownership, active handles and unique content. An audit
finding alone never authorizes deletion. See the [storage rule](../templates/engineering-methodology.md#evidence-storage).

## Operational approvals

Use the [approval decision flow](change-control.md#approval-decision-flow)
for risk levels, corrective authority, fleet progression and renewal.
Keep application exceptions in their owner’s procedure. Review approval
friction and scanner findings in the existing result after the first pilot.

## Run the behavioral evaluation

From the root of this repository, run the following command when the policy,
Chisle or Codex changes materially, or when behavior appears to drift.

```bash
codex-config verify --behavioral --repeat 3
```

Use `codex-config verify --behavioral` for one short run. Use
`python3 evals/engineering-methodology/run.py` for offline case validation.
Run `codex-config audit` after instruction edits or checkout changes.
For onboarding, deployment architecture or recovery changes, and repeated
conflicts, include [semantic review](project-cleanup-audit.md#instruction-review).
Use a targeted review for an unexpected operational decision.

For a behavior change, exercise the affected decision in a fresh model
session before marking it verified. Include an adverse case and check the
actual answer against the criterion. Reuse existing trials when they cover
the decision. Prompt visibility, syntax checks and an author walkthrough
alone leave behavioral acceptance open. Record incomplete trials and
unresolved failures in the owning ledger.
The live command uses your configured model and consumes usage. See the
[operator notes and baseline](../evals/engineering-methodology/qualification.md)
for what the checks establish, where answers are stored and how to interpret
a review or incomplete run.

## Reconcile private copies

After any change to installed global or workspace instructions, run
`codex-config compare` and review the local differences privately.
Reconcile methodology changes in the maintained template first. Preserve
integration-owned updates. Run `codex-config capture` and `codex-config verify`
to refresh the private snapshots. Follow the private configuration repository's
README for restore and verification. Keep full workstation files out of this
repository. Review and publish each repository separately when authorized.

## Recovery

For the original migration, recover the moved workspace sections from
`workspace.md` before removing the global block. For a later update restore
only the previous verified block from `global.md`. Compare unrelated content
against the backup and preserve subsequent changes. Verify fresh discovery
again. The original private backup is under the personal skills backup root
in the directory beginning `20261215-methodology-`.

## Reminder ownership and proportional containment

Follow the [global lifecycle](../templates/engineering-methodology.md#scheduled-check-ins-and-reminder-lifecycle).
Change Control records approval scope in PLAN, pending actions in WORK,
and delivery and retirement in RESULT. Project Cleanup Audit checks for
unresolved or orphaned reminders. The [notification procedure](../../homelab-notification/supervision/README.md#retire-completed-codex-reminders)
owns provider limits, naming, private receipts and the cleanup preview.

| Waiting consequence | Operator action |
| --- | --- |
| Recovery deadline or observation would be lost | Confirm attendance and advance warning, or defer if unsafe |
| Retained evidence survives sleep | Review at 07:15 Chicago time after overnight work |
| Reboot or other external trigger | Include the check with that operation |
| Routine backlog | Keep the next action visible without scheduling a wake-up |

A 03:20 backup can run as usual when history and receipts survive until
morning. Confirm that they cover the decision, including pre-event identity.
If a counter disappears on restart, preserve it before the event or arrange
attendance. Do not shorten sleep for convenience.

Apply [proportional containment](../templates/engineering-methodology.md#proportional-containment)
when a check fails. A missing sample leaves acceptance open. Determine
actual service impact, preserve required guards and act at approved limits.
See the [NTP example](../changes/2026-12-15-engineering-methodology/RESULT.md#w-021-serving-evidence).

## Proportional verification

Apply the [global rule](../templates/engineering-methodology.md#proportional-verification)
by asking which result would change the decision. For an exit alert,
start with the matching unit journal and authenticated receipt. If the
exit timestamp is unavailable, measure from the last verified live
observation of the same invocation. Include timing uncertainty. A worst
case inside the limit establishes compliance. A longer upper bound
alone leaves the outcome uncertain. Avoid adding precision after the
decision is settled. See the [pilot review](../changes/2026-12-15-engineering-methodology/RESULT.md#w-021-and-w-022-qualification-readiness).

## Decide whether a concern should stop work

Apply [requirement justification](../templates/engineering-methodology.md#requirement-justification)
when proposing a change and whenever a new obstacle appears. Use the
existing change record for decisions that affect scope.

```mermaid
flowchart TD
    A[Identify the outcome and concern] --> B{Required by a rule or dependency?}
    B -->|Yes| C[Keep the protection in its applicable phase]
    B -->|No| D{Evidence of material harm?}
    D -->|Unknown| E[Use the smallest permitted check]
    E --> F{Can safe entry be established?}
    F -->|No| G[Hold the affected operation]
    F -->|Yes| H[Use native evidence during acceptance]
    D -->|Yes| I[Correct the gap using existing capabilities]
    D -->|No| J[Simplify the design or separate optional work]
    C --> K{Safe and authorized to begin?}
    I --> K
    J --> K
    K -->|No| G
    K -->|Yes| H
    H --> L{Acceptance demonstrated?}
    L -->|Yes| M[Record result and later checks]
    L -->|No| N[Hold expansion and honor recovery limits]
```

Identify who requires the condition and the consequence of omitting it.
Keep mandatory protections. If a design assumption created the obstacle,
try a simpler design first. Stop when safe entry or authority is unclear.
Where a pilot can safely produce the evidence, observe it there. Withhold
acceptance until required evidence exists. Keep later checks with the owner.

| Decision | Example | What changes |
| --- | --- | --- |
| Prerequisite | Required healthy peer unavailable | Defer the affected stage |
| Execution safeguard | Recovery clock starts | Preserve the original deadline across corrections |
| Acceptance | Overnight backup recreates containers | Observe all five workload charts before expanding |
| Follow-up | Persistence after reboot | Review at the next approved reboot |
| Improvement | Additional storage hardening | Assess fleet risk separately unless a specific exposure requires action |

At the second process failure, stop preparing candidates and review the
whole path across revisions. Reassess earlier if a proposed control creates
another dependency or duplicates the product. See the
[incident review](../changes/2026-12-15-engineering-methodology/RESULT.md#ac-016-decision-review).
