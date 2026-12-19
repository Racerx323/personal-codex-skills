# Engineering ledger standard

Read the project objective first. The summary answers who acts next,
what blocks progress and which evidence is missing. The task ledger
owns individual outcomes and acceptance. Keep deployment manifests in
their original formats. A project summary grants no operational authority.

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
  `reviews` is a list of objects with `task` and `due` for outstanding dated
  checks. Keep event triggers such as the next approved reboot in the
  owning task and blocking description. Use empty lists when none apply.
- Keep acceptance conditions in the task table or linked plan. Keep
  standing restrictions visible. Update summary and tasks together on
  decisions, handoffs and closeout. Never infer a pass from empty lists.

Use the [portfolio](../../homelab-docs/portfolio/README.md) for local
reporting. The reader rejects unsupported versions and malformed entries.
Review historical records manually if they have no summary.
