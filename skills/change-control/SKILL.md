---
name: change-control
description: Maintain a plan, work ledger, and result for substantial projects, maintenance, new deployments, and version migrations, including resumed work. Use for engineering portfolio reviews and reconciliation. Exclude other standalone routine fixes and assessments unless explicitly invoked.
---

# Change control

Keep project state in a small change record so findings survive chat and session
handoffs. Use existing repository tools and execution procedures. This skill
adds no deployment authority, mandatory approval stages, or external services.

## Start or resume

1. Read applicable repository instructions and find the existing change record.
   Read its plan and work ledger before continuing; check a result if one exists.
   Verify changing facts against current evidence rather than treating old notes
   as current target state.
   A small task within an active change still uses that change's ledger.
2. For a new substantial change, use `changes/<date>-<slug>/` in the owning
   repository unless it already has a change-record location. For work spanning
   repositories, select one owning record per deliverable and link contributors.
3. Reuse equivalent existing documents by recording their role-to-path mapping
   at the top of the work ledger. Do not create parallel plans, issue trackers,
   or handoff documents, or reorganize historical records without scope to do so.
4. Only when records are missing, use the [plan](assets/PLAN.md),
   [work ledger](assets/WORK.md) and [result](assets/RESULT.md) templates.
   Start results with the first check, even a failure. Reserve the verdict
   for acceptance review. Keep advisory work within read-only limits.

Use the existing task to distinguish ongoing service behavior from temporary
commissioning, migration or experiments. Give temporary work an end condition.
Tie tests to supported behavior. On completion check recovery, consumers,
data, reminders and retention. Retire authorized temporary work, preserve
historical proof and assign any remaining duty. No per-file register.
Keep changing facts at one owner. Link handoffs and update affected decisions
without copying the owner's status history.

### Classify and reconcile

Choose by outcome and existing ownership. Keep advisory findings in the
response or existing record within authority. Start a substantial project
when implementation or tracked planning is requested. Keep independent
personal records local. For fleet work check the portfolio, register the
owning ledger and verify discovery. Link only shared outcomes in mixed work.
Reuse equivalent service roadmaps. Avoid publishing private project details.

On suspension use deferred with a named owner, reason, resume trigger
and next check. Keep active blockers visible. On cancellation record the
decision and unmet criteria. Transfer outstanding duties with explicit
receipt or leave them open. Retire only after dependencies, recovery
copies, reminders, documentation and residual duties are reconciled.
Use resolved for administrative closure only when no obligations remain.
State the actual verdict separately. Never infer deletion or live authority.
Before resuming verify current evidence, dependencies and authority.

## Resume legacy ledgers

Use the versioned Portfolio section in [WORK](assets/WORK.md) for new work.
On first authorized resume of an active legacy ledger, reconcile the latest
evidence, tasks, approvals, anchors and handoffs before adding the summary
in place. Preserve historical IDs, failures and deadlines. Compare the
obligation list before and after. Never refresh expired authority. Flag
uncertainty and identify the owner. Leave archives and read-only reviews
unchanged. Refresh summary and next action together. Check portfolio
reports against the owning record. Show complex human decisions visually
with a text equivalent. Keep machine input typed and separate from prose.

## When work branches

On discovery or resume, follow the local project index where available.
Trace the originating requirement, current owner, governing procedure and
latest evidence before proposing action. Check earlier amendments against
the current decision. Preserve uncertainty when records disagree.

Keep tasks with one outcome together across repositories. Split substantial
work that can be delivered and accepted independently, especially with a
different owner, release window or authority. Reuse an existing service
ledger for small follow-ups. Avoid a project per issue. Reassess when
support work overtakes the original objective.

Create the receiving entry first. Link both ways using project path and
stable ID. Record the owner, original scope, blocking or independent
relationship, return evidence and trigger. Preserve prior IDs, failed
results and holds. Replace duplicate task status with a pointer. Verify
the receiver before retiring local tracking. If transfer is incomplete,
keep the original obligation open. A handoff never closes acceptance.

On resume, handoff and closure, reconcile changed dependencies in both
directions. The receiver links evidence. The origin checks it against the
original criterion and records acceptance or the remaining gap. Preserve
separate approvals. Continue independent authorized work. Keep one next
action per project. Separate standing limits from tasks. Give future checks
and cleanup their own owner, trigger, authority and closure evidence.

Link each fact to one authority. At a change in prerequisites, behavior,
ownership, acceptance, security, recovery or retirement, review the affected
installer, operations, examples and dependent links. Mark superseded advice
at the point of use. Leave historical evidence intact. Update discovery
links when a project opens, moves or closes. Do not duplicate status there.

## Give each artifact one job

- `PLAN.md` owns the intended outcome, scope, baseline, approach, acceptance
  criteria, recovery, and execution boundaries. Give acceptance criteria stable
  IDs such as `AC-001`, with a measurable outcome and verification method.
  Link executable procedures and exact artifacts rather than copying them.
- `WORK.md` owns current status, the next action, every task and actionable
  finding, and their disposition. Keep one ledger, including decisions that
  explain why an item was resolved or deferred. It is not a command diary.
- `RESULT.md` owns work products, evidence references, observations, failures,
  recovery and acceptance. Update it as work happens. Link artifacts in place
  and identify the tested revision, scope and date. Reference the entry from
  the ledger by criterion or attempt ID. Never claim target acceptance from
  local qualification. Keep remaining tasks in the ledger.
- Existing operations documentation owns repeatable operating procedures;
  architecture documentation owns the enduring design. The change record owns
  this transition. Link these sources rather than duplicating their content.
  Track needed permanent-document updates in the ledger and reconcile them at
  closeout; update existing documents instead of creating replacements.
- Keep raw logs, sensitive receipts, and private evidence in the approved private
  store. Link evidence with its provenance and tested revision; publish only
  sanitized material within the user's publication scope.

## Temporary worktrees

Prefer the primary checkout. Use a linked worktree only when isolation is
necessary. Before creation record why, who owns it, the paths and support
files, the retirement trigger and how to exclude the checkout from automatic
editor discovery. Follow workspace placement and Source Control rules.

At handoff and closeout, including admission stops, compare the ledger,
Git registrations and disk. Verify integration or recoverable preservation
of local changes, index state and support files. Retire inactive worktrees
through Git within authority and check the primary checkout, registrations,
disk and editor exclusions afterward. Record specific blockers and owners
for anything retained. An open project alone does not justify retention.

## Keep the ledger current

Use stable `W-001` IDs. Every actionable issue found in chat, tools, review, or
execution enters the ledger when discovered, before proceeding with dependent
work. Record its acceptance/scope link and a concrete closure condition. Use
only these item states:

| State | Required meaning |
| --- | --- |
| Open | Work remains; closure condition is recorded. |
| In progress | Work has started; the next action is known. |
| Blocked | The blocker and action needed to unblock it are recorded. |
| Resolved | Evidence or a reasoned decision satisfies the closure condition. |
| Deferred | Reason, responsible owner, and durable follow-up destination are recorded. |

Preserve each item's original issue and ID; append its disposition. Do not erase
the link to a failed observation when a later check passes. Reuse an item when the same owner and evidence can close it.
Split independently acceptable outcomes. A decision that changes acceptance or authorized scope requires
the user's agreement; routine implementation decisions do not.

On resume, reconcile **Current position** and **Next action** against the
latest tasks, approvals and results before continuing. In the same update as
a finding, validation, state change or approval, replace both summaries.
Timestamp the current status, active item and blocker. Give one next step
with its ID, owner and prerequisite. If blocked, identify who can unblock it.

Before pausing, switching projects, handing off or closing, check both
sections against the latest entries. Replace completed or superseded steps.
When finished, write `None` and link the completion decision. Keep one
handoff in the ledger. In editable records, consolidate duplicate observations
in the result and leave links. Preserve approved and historical records.

### Reconcile findings before handoff

For each actionable finding, record the owner, priority based on impact,
next check, closure evidence and effect on acceptance in the existing row.
Within approved record work, do this without a separate request. Link a
shared decision once and retain each affected service’s verification duty.
Link transfers in both directions. Keep the originating requirement open
until the receiving owner returns proof or an authorized exception.

Before reporting an assessment complete, switching owners or closing,
read the observations, failures, missing evidence and latest user corrections
against the ledger. Follow each to a task or a reasoned disposition. Check
back from open tasks for stale instructions, conflicting owners and duplicate
closure conditions. Keep IDs and evidence when merging. Correct omissions
before handoff. Never infer acceptance from registration.

For fleet work, follow the portfolio link to the owner and locate the
actual task. Verify registration, status and the applicable next action,
blocker or review using the existing reader. An audit cannot detect an
unrecorded finding. A secondary action need only be reachable in the
ledger. No extra register, reminder or project per observation. If edits
are prohibited, report missing actions and proposed owners without writing.
Preserve all separate implementation, access and send limits.

### Repair the engineering portfolio during review

For a portfolio review, reconcile records by default. Respect an explicit
read-only scope, including audits that prohibit edits. Compare summary
claims with the latest owner result and decision, even when the audit passes.
Fix confirmed discrepancies immediately in the owner, index and affected
handoffs. Preserve history. Link to the owner instead of copying changing
status. Record new findings with an owner and a check for closure.

Run the portfolio audit and inspect next actions, blockers, decisions,
overdue reviews and reminders. Resolve eligible manual gaps through the
existing protected procedure only within standing authority. Verify the
saved occurrence before updating the owner. Keep intentional manual checks
and uncertain records intact. Rerun affected views and report what changed,
verification and unresolved items. Never infer approval to change a service.

### Check fresh installation before resolving a finding

When a fix, manual step or prerequisite emerges, ask whether a clean checkout
with declared artifacts and approved inputs reproduces the accepted behavior.
Follow the actual entrypoint through its owners, including dependencies,
inventory, rendering, service startup, verification and recovery as relevant.
Compare fresh and upgrade paths. Check the operator guide against the code.
Correct both within scope and use the smallest check that exercises the
affected path. A repaired host alone cannot establish fresh installation.

Record one determination per affected path in the existing disposition.
Keep the task state separate. Link evidence in `RESULT.md`.

- **Updated** — identify the maintained correction and its verification.
- **Already covered** — cite the existing implementation and supporting check.
- **Not applicable** — explain why the change is temporary or outside the
  supported installation. Record any removal or adoption condition.
- **Outstanding** — keep an open or blocked item with the owner, missing
  implementation or evidence and closure condition. Link a separate item
  if the operational incident can close independently.

At closeout, reconcile these decisions against the plan. Preserve unknowns
and required acceptance gaps. Never promote an experiment into a default.

When the same omission recurs, link the earlier item in the owning ledger.
Record the invariant, a known failure, a valid counterexample and the nearest
existing test or validation command. Assign an owner and review trigger.
At review, try the smallest deterministic check against both examples.
Record whether to adopt, defer or decline it and why. Prefer a focused
repository test. Suggest shared CI only for a proven shared contract.

### Challenge new requirements

For each acceptance criterion, name the operational outcome and the
consequence of missing it. Before requiring zero loss or zero errors,
identify the source and why even one transient event is unacceptable.
Separate observations during convergence from sustained failure and
verify recovery. Keep mandatory limits and stop conditions. Record
actual failures and obtain agreement before changing approved criteria.
Start with existing monitoring and native diagnostics. Add measurement
only when missing evidence would change the decision.

At planning, resume and each unexpected stop, identify the governing
source, consequence and phase of any proposed blocker. If the design
created the obstacle, reconsider it first. Use the existing row for
material exceptions. Check for duplicate capabilities and recurring
maintenance before expanding scope. Apply the same scrutiny to permanent
infrastructure as to fixtures. Classify what must hold before entry,
during execution, at acceptance or at a later event. Carry forward only
the cleanup and recovery rules for the intended persistence.

Include predictable native diagnostics and bounded fixes in one proposal.
Before asking again, check remaining authority and explain the difference.
Exercise actual comparisons with retained equivalent and changed values.
Separate environmental or verifier errors from service outcomes. Preserve
measurements across incidents and record independent recovery evidence.

### Select the failure strategy before implementation

Default to fail-forward by phase. Preserve evidence and reconcile state first.
Correct maintained sources within scope when data, access, security and service
limits permit. Stop on uncertain state or authority. Honor required fail-back
or containment triggers. Rebuild only when simpler, reproducible and safe for
retained data. Respect existing guards, time limits and reassessment rules.
Only approved branches can change a live target. Never replay a consumed
operation. Verify acceptance after correction and reconcile installer impact.

For fleet operations, use the service owner's inventory and rollout order.
Check shared dependencies, healthy independent capacity and minimum service
before each batch. Halt progression on failure until the affected target and
remaining service meet the approved criteria. A fleet policy grants no host
authority. Record local exceptions in the owning procedure.

Before adding recovery tooling or fixtures, use the relevant ledger row to
identify the failure, consequence, gap in existing protection and smallest
decisive check. Prefer native recovery and verified retained inputs. Reuse
evidence only when the relevant implementation and environment still match.
Keep mandatory tests. Stop simulation at the limit of what it can establish.

When precision affects acceptance, explain in the existing work item
which decision requires it and why. Apply proportional verification.
Accept a conservative bound from native evidence when it settles the decision.
If the bound straddles a limit, keep acceptance open. Pause supporting
work when it overtakes the objective. Reassess its cost and value before
resuming for a demonstrated gap. Keep all required checks and deadlines.

### Decide whether a fixture can answer the question

When proposing a new or expanded deployment fixture, use the relevant
`WORK.md` entry or its equivalent. Before building anything, state the open
question, why existing evidence and native checks fall short, what the
fixture can prove, which result changes the next action and when to stop.

If only the target can answer, stop fixture work. Record the smallest
observation needed and check authority before contact. Preserve required
regression, safety and recovery checks. On review or closeout, note whether
the evidence changed the decision and whether work continued past the stop
condition. Use prior entries to identify repeated unnecessary work.

## Prepare once, approve the operation, execute and accept

Before recommending launch, point to the retained failure from the actual
command path and the result after cleanup. Apply the global failure rules
across trials and revisions. In the existing review, name any substitution
that changes what a pass proves. Keep readiness claims within that evidence.

Apply the engineering methodology's unattended supervision rule. For
covered work, put progress deadlines, observer independence, responders,
escalation and recovery in the plan. Before the first consequential action
or start of a recovery deadline, verify coverage and record the decision
in the ledger. Recheck at handoff. Link the result showing primary receipt,
authenticated acknowledgement bound to the incident and independent detection
of observer loss. Where required, prove timed escalation and backup receipt
on primary failure or silence even if the observer disappears. A successful
send alone proves neither receipt nor acknowledgement. Defer if required
coverage is unproven. Keep operation outcome, recovery and final acceptance
separate in the result. Keep private receipts outside Git.

For solo operations require evidence of independent automatic recovery
without human or messaging dependencies. Keep human backup where needed.

Before launch, classify future checks under the global sleep and reminder
policy. Compare evidence expiry with the next waking review. If a safe
delay is possible, use retained evidence and schedule the operator for
waking hours. Record the actual event separately. For expiring observations
and interventions, document the consequence of delay, lead time, attendance
and verified supervision. Defer unsafe starts. Tie event checks to their
trigger and keep routine work in the backlog.

Use standing authority for eligible one-time Apprise check-ins. Verify
the existing destinations, protected route, capacity, ownership and saved
occurrence. Keep IDs and receipts private. Reconcile changes, delivery,
cancellation and retirement under the service procedure. Preserve failures
and ambiguous records. If unavailable, state the manual handoff and owner.
A reminder cannot resume Codex, authorize work or replace a guard.
Record the resume action and surviving authority in WORK. On return check
for missed deadlines, retrieve retained evidence and record gaps in RESULT.
Never rerun a consumed action to recreate missing evidence.

On failure record service state separately from verifier status and
evidence gaps. Identify the uncovered consequence before adding controls.
Keep independent guards active and act at existing recovery deadlines.

Prepare the implementation and appropriate local qualification before presenting
the concrete execution candidate. The plan must distinguish local checks, target
observation, live mutation, and acceptance, and cover failure and recovery.

Where live approval is required and repository policy permits it, request one
bounded operation containing its
preflight, change, acceptance, and recovery. Record the exact approved artifacts
or revision, scope, approval reference, and consumption state in `WORK.md`.
Never fabricate approval or infer it from a plan, task checkbox, or this skill.
Respect separately governed actions such as publication or sending messages.
Preserve the approved plan revision and bind execution receipts to that revision;
record material revisions in the execution record. Specific repository gates
remain authoritative.

Use the [plan template](assets/PLAN.md#approval-reply) to finish a live
proposal with a reply the operator can send unchanged. Name the action,
target and covered follow-up. State renewal triggers and separate choices
before the reply. Accept equivalent explicit wording. Record the actual
decision separately from the suggestion. On resume report what remains
authorized and ask only for uncovered changes. Identify requests for
attendance or evidence as such. For timed work state who resumes and
whether a reminder or an automatic continuation was actually arranged.

Execute through the repository's existing playbook or procedure. Do not add a
custom transaction framework or a separate approval for each internal check.
Stop for material departures from the approved operation. Plan changes affecting
approved artifacts, scope, acceptance, or recovery require review of the affected
authority; ordinary implementation notes belong in the ledger. Preserve failed
attempts and verify current state before deciding on a retry. Never replay a
consumed operation merely to get a clean result.

### Apply corrective authority

Classify by consequences. Local work uses task authority. For routine live
changes ask once. For controlled changes include limits and recovery triggers.
For irreversible effects or loss of access preserve explicit stage gates.
Present the candidate, targets, exclusions, expiry, attempt limits and allowed
corrections together. A fleet approval must specify inventory, pilot, sequence,
minimum healthy capacity and halt criteria. Respect stricter local boundaries.

Bind the actual reply to the reviewed proposal. Supply required hashes from
that record automatically when allowed. Compare independently before use.
A mismatch stops execution. A planned correction may inherit approval only
if its class and effects were explicitly allowed and authority remains valid.
Review the delta, update maintained sources, revalidate affected paths and
link the new immutable candidate to the decision. After partial execution
establish effects and consumption first. Stop on unknown state. Seek focused
approval once for any material difference, expired scope or exact gate that
requires it. Retain raw identities privately and link sanitized references.

## Close with evidence

Before claiming completion, reconcile every acceptance criterion and ledger
item with the latest user corrections, review findings, and test results. A
successful closeout requires all required acceptance criteria to pass
and every item to be Resolved or explicitly Deferred. A deferral cannot silently
waive required acceptance: record any user-agreed scope change in the plan.
Do not move unresolved work into an untracked final-chat caveat.

Update `RESULT.md` with an honest verdict: Accepted, Partial, Failed, or Rolled
back. Report each criterion as Pass, Fail, Not tested, or Not applicable with a
reason and evidence. Failed or partial attempts can be documented without
claiming project completion; keep their remaining work and next action in the
ledger. Carry forward follow-ups before closing the record, reconcile permanent
operations and architecture updates, and preserve the evidence needed to resume.
