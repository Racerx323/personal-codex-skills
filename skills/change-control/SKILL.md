---
name: change-control
description: Maintain a plan, work ledger, and result for substantial maintenance, new deployments, and version migrations, including resumed work. Exclude standalone routine fixes, assessments, and review-only requests unless explicitly invoked.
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
   repositories, select one owning record and link the other repositories.
3. Reuse equivalent existing documents by recording their role-to-path mapping
   at the top of the work ledger. Do not create parallel plans, issue trackers,
   or handoff documents, or reorganize historical records without scope to do so.
4. Copy the [plan](assets/PLAN.md) and [work ledger](assets/WORK.md) templates.
   Fill them with observed facts and explicit unknowns. Use the
   [result](assets/RESULT.md) template only at closeout. An advisory request can
   describe this structure without writing it; respect read-only boundaries.

Do not make the user choose routine filenames or implementation details. Ask
only when missing information changes the objective, acceptance, or authority.

## Give each artifact one job

- `PLAN.md` owns the intended outcome, scope, baseline, approach, acceptance
  criteria, recovery, and execution boundaries. Give acceptance criteria stable
  IDs such as `AC-001`, with a measurable outcome and verification method.
  Link executable procedures and exact artifacts rather than copying them.
- `WORK.md` owns current status, the next action, every task and actionable
  finding, and their disposition. Keep one ledger, including decisions that
  explain why an item was resolved or deferred. It is not a command diary.
- `RESULT.md` owns observed outcomes against the plan, the executed revision or
  bundle, recovery results, limitations, and follow-up. Never turn local
  qualification into a claim of deployment or target acceptance.
- Existing operations documentation owns repeatable operating procedures;
  architecture documentation owns the enduring design. The change record owns
  this transition. Link these sources rather than duplicating their content.
  Track needed permanent-document updates in the ledger and reconcile them at
  closeout; update existing documents instead of creating replacements.
- Keep raw logs, sensitive receipts, and private evidence in the approved private
  store. Link evidence with its provenance and tested revision; publish only
  sanitized material within the user's publication scope.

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
a failed observation when a later check passes. Split newly discovered work
into new rows. A decision that changes acceptance or authorized scope requires
the user's agreement; routine implementation decisions do not.

Update the ledger after meaningful findings or validation, and before pausing,
switching projects, or handing off. Keep status and next action at the top.
Write any required handoff summary there rather than creating another document.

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

Execute through the repository's existing playbook or procedure. Do not add a
custom transaction framework or a separate approval for each internal check.
Stop for material departures from the approved operation. Plan changes affecting
approved artifacts, scope, acceptance, or recovery require review of the affected
authority; ordinary implementation notes belong in the ledger. Preserve failed
attempts and verify current state before deciding on a retry. Never replay a
consumed operation merely to get a clean result.

## Close with evidence

Before claiming completion, reconcile every acceptance criterion and ledger
item with the latest user corrections, review findings, and test results. A
successful closeout requires all required acceptance criteria to pass
and every item to be Resolved or explicitly Deferred. A deferral cannot silently
waive required acceptance: record any user-agreed scope change in the plan.
Do not move unresolved work into an untracked final-chat caveat.

Write `RESULT.md` with an honest verdict: Accepted, Partial, Failed, or Rolled
back. Report each criterion as Pass, Fail, Not tested, or Not applicable with a
reason and evidence. Failed or partial attempts can be documented without
claiming project completion; keep their remaining work and next action in the
ledger. Carry forward follow-ups before closing the record, reconcile permanent
operations and architecture updates, and preserve the evidence needed to resume.
