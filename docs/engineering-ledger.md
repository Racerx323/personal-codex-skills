# Engineering ledger standard

Read the project objective first. The summary answers who acts next,
what blocks progress and which evidence is missing. The task ledger
owns individual outcomes and acceptance. Keep deployment manifests in
their original formats. A project summary grants no operational authority.

Follow the [finding reconciliation check](../skills/change-control/SKILL.md#reconcile-findings-before-handoff)
before leaving a tracked assessment. Verify the underlying actions even
when the project summary passes validation.

## Resume a change

```mermaid
flowchart TD
    A[Open the owning record] --> B{Versioned summary present?}
    B -->|Yes| C[Compare it with decisions and evidence]
    B -->|No| D{Active work and editing authorized?}
    D -->|No| E[Report legacy format and preserve history]
    D -->|Yes| F[Map existing tasks and unresolved checks]
    F --> C
    C --> G{Evidence supports a decision?}
    G -->|No| H[Record the gap and who can resolve it]
    G -->|Yes| I[Refresh summary and affected guidance]
    H --> J[Check links and run portfolio audit]
    I --> J
```

On first authorized resume, use the [WORK template](../skills/change-control/assets/WORK.md).
Preserve the project path, headings used by inbound links, original IDs,
dated decisions, prior failures, evidence, approvals and unresolved work.
Map equivalents in place. Reconcile later dispositions before interpreting
early open rows. Split independent outcomes using the [handoff procedure](change-control.md#independent-deliverables).
Keep the old observation date if evidence was not refreshed. Record today's
review date separately. An expired approval stays expired. If status is
uncertain record a blocker with the evidence needed to settle it.
Check the before and after obligation list and links. Leave completed
archives alone. For read-only sessions report the conversion needed.

## Lifecycle decisions

Use the existing schema. Status describes remaining work. State the
outcome separately in the result and current position.

| Event | Ledger action | Condition for the next step |
| --- | --- | --- |
| Suspend | Use deferred with a reason, owner and review trigger in Next action | Reconcile evidence, holds, dependencies and fresh authority before resume |
| Block | Use blocked if no work can advance, otherwise list partial blockers | Identify the evidence or decision that removes each blocker |
| Cancel | Record who cancelled, why and which criteria remain unmet | Keep duties open until completed or accepted by the receiving owner |
| Retire | Confirm consumers, successor, rollback needs, reminders and documentation | Preserve required records and obtain authority before any removal |
| Close | Use resolved only after duties and handoffs are settled | Set next action to null and start the prose step with None. Record accepted, cancelled or retired explicitly |

### Evidence custody

At collection, bind the private receipt to the task, revision, time,
owner and purpose. Keep a safe reference and retention trigger in the
result. Check retrieval and relevance on handoff and before retirement.
After relocation verify the replacement against the original by content
and update references. Preserve history and the last required copy.
When unavailable, record where the owner checked, what remains provable,
the next check and closure condition. Never assume destruction, silently
recreate evidence or replay a consumed operation.

## Machine contract

Use one fenced JSON object immediately under `## Portfolio` in WORK.md.
Use the template fields exactly. No credentials, free-form commands,
authorization tokens or private evidence paths. One line of JSON is fine.
The project ID is stable within the owner repository. Date fields are
calendar dates in the operator's local zone. Use YYYY-MM-DD. For exact
times include the time and zone in the task. A date alone schedules nothing.

- `schema` is the integer 1. `project` and `owner` are lowercase slugs.
  The owner is the checkout name. Qualify each ID with this owner.
- `status` is open, in-progress, blocked, deferred or resolved.
  Project status describes the overall outcome. Individual task states
  stay in the ledger. A project can progress while one task waits.
- `last_reconciled` records the review date. `next_action` is a local task
  ID, or null only for a resolved project. The Next action section gives
  the step and prerequisite. Current position gives context.
- `blocked_by` and `decisions` are lists of short descriptions with task IDs
  and responsible parties. Include partial blockers even during other work.
  `reviews` lists outstanding checks. Keep the original `task` and
  `due` date even if the next review is later. Attach reboot or release
  checks to the event until a date exists. Use an empty list at closeout.
- Keep acceptance conditions in the task table or linked plan. Keep
  standing restrictions visible. Update summary and tasks together on
  decisions, handoffs and closeout. Never infer a pass from empty lists.

Use the [portfolio](../../homelab-docs/portfolio/README.md) for local
reporting. The reader rejects unsupported versions and malformed entries.
Review historical records manually if they have no summary.

## Timed reviews

The reader still accepts date-only entries and flags them for classification.
For a timed review add all fields shown in the [Netdata ledger](../../homelab-monitoring-observability/changes/2026-12-14-netdata/WORK.md#portfolio).
The native NTP and Nautobot records use the same array under a single
`## Portfolio reviews` JSON fence. Do not duplicate their schedules
in a second ledger.

| Field | Meaning |
| --- | --- |
| `task`, `due` | Existing action ID and original due date in YYYY-MM-DD |
| `kind` | `review` for retained evidence, `intervention` or `observation` when attendance is essential |
| `resume` | Operator time including offset, such as `2026-12-20T07:15-06:00` |
| `deadline` | Last safe minute in the same format, or null for unknown review retention |
| `owner`, `step`, `evidence` | Responder, next action and retained source |
| `reminder` | `verified`, `manual`, `missing` or `failed`. Record shared reminders in the step |

Use Chicago offsets for the date. Document the trigger, earliest review,
expiry basis, continuing authority and missed-check action in the ledger.
Keep reminder IDs private. Reconcile on resume, cancellation and closure.
