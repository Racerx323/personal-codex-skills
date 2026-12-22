# Work ledger: CHANGE TITLE

Replace placeholders. Use lowercase project and repository slugs.
Status is open, in-progress, blocked, deferred or resolved. Only resolved
uses a null action. Lists contain blocker and decision descriptions.
Each outstanding dated review uses {"task":"W-001","due":"YYYY-MM-DD"}.
Keep conditional triggers and acceptance in the tasks. Record exact times
with zones. No secrets. Validate on resume and handoff.

## Portfolio

```json
{
  "schema": 1,
  "project": "replace-project",
  "owner": "replace-owner",
  "status": "open",
  "last_reconciled": "YYYY-MM-DD",
  "next_action": "W-001",
  "blocked_by": [],
  "decisions": [],
  "reviews": []
}
```

## Current position

- Status and active task ID:
- Last updated (date, time and zone):
- Blocker or pending decision, if any:

## Next action

- Task ID and one concrete step:
- Owner:
- Event and review window, time zone, evidence and expiry:
- Follow-up class, responder, attendance, resume step and continuing authority:
- Verified reminder or manual fallback, missed-check action and retirement owner:
- Prerequisite or authority needed:

If blocked, name the unblock condition and who can resolve it. When no work
remains, write `None` and link the completion decision.

For deferred work give the owner, reason, trigger and first recheck.
Keep unresolved cleanup and handoffs visible after cancellation.

## Standing limits and handoffs

Keep restrictions here. Put dated reviews and retirement in the task table.
For each transfer link the origin and receiver by project and ID, name the
owner, blocking effect, return trigger and evidence. Update the owner only.
Check incoming results and outgoing obligations when resuming.

## Managing the change record

Use the paths below or substitute the project's equivalent documents.
Keep one owning record per deliverable across repositories.

- `PLAN.md` defines scope, baseline, acceptance criteria and recovery.
  Preserve approved revisions. Keep progress and test results out of the plan.
- `WORK.md` tracks tasks, decisions, authority and attempts. Link to the
  relevant result entry by criterion or attempt ID instead of copying evidence.
- `RESULT.md` collects work products, observations, evidence references and
  recovery outcomes from the first deliverable or check onward. Keep raw
  evidence in approved storage. Leave the verdict pending until assessment.

On resume, compare both sections above with the latest rows and results.
Replace stale text before continuing. Refresh both sections in the same edit
as any change to task state, findings, validation, blockers or authority.
Before pausing, handing off or closing, verify that the next step is still
open and within scope, or explicitly identify the authority it needs.

## Tasks and findings

| ID | Task or finding | Acceptance/scope link | State | Closure requirement | Disposition / result link / follow-up |
| --- | --- | --- | --- | --- | --- |

Use W-001 identifiers and Open, In progress, Blocked, Resolved, or Deferred.
Capture actionable findings when discovered. Resolved needs an evidence link or a
reasoned disposition. Deferred needs a reason, owner, and durable destination.
Keep failed attempt links and item IDs when appending the resolution.
Include required operations/architecture documentation updates here.

Use the same row for impact, priority, owner, next check and blocking
effect. Link all sources for a shared outcome. Give independent closure
conditions separate IDs. Before handoff compare results and corrections
with these rows. Verify both ends of transfers and find the actual fleet
action from the portfolio. Record any unresolved gap in the next step.

For a proposed deployment fixture or extension, use the relevant row above.
Record the question, limits of existing checks, what the fixture can prove,
the result that changes the next action and the stopping point. If only the
target can answer, record the smallest observation needed and its authority.
Link the outcome and note any work beyond the stopping point at review.

For each relevant correction, record [fresh-install impact](../SKILL.md#check-fresh-installation-before-resolving-a-finding)
in the disposition. Use Updated, Already covered, Not applicable or
Outstanding with a reason and result reference. Keep gaps open with an owner
and closure condition even if service recovered. For repeat omissions, link
prior items and record the proposed check, owner and review trigger here.

Before adding rollback code, timers, coordinators, backup tooling, recovery
fixtures or environments, use the relevant row to explain the consequence,
why forward correction and existing safeguards fall short, and which check
will settle the question. Link the result and stop when answered.

For a new blocker, use the existing row to identify its basis, affected
decision and simplest alternative. Recheck remaining authority before
asking again. Route independent improvements to their owner.

When temporary worktrees are used, record the reason, owner, paths,
support files, editor exclusions and retirement trigger. At handoff record
verified preservation and removal, or the concrete reason for retention.

## Execution record

For supervised work, record the coverage decision before first exposure
and again at handoff. Link verification in the result and identify gaps.

- Candidate revision or bundle identity:
- Actual decision reference, approved corrections, expiry and remaining scope:
- State reconciliation, material differences and authority for each revision:
- Private manifest reference and verified candidate linkage:
- Approval scope and reference, if required:
- Operation state (not approved / approved / consumed / not applicable):
- Attempt ID and link to the result entry:

Record actual authorization only. Preserve prior attempt IDs and result links;
a consumed operation is not permission to retry it.
