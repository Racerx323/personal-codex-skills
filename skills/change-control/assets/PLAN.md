# Change plan: CHANGE TITLE

Keep the agreed intent and verification methods here. Track progress and
authority in `WORK.md`. Record deliverables, observed results and supporting
evidence in `RESULT.md`. Preserve each approved plan revision.

## Objective and scope

- Intended outcome:
- Owning repository and affected components/targets:
- Included changes:
- Explicit exclusions:

Identify any independent deliverables, origin and affected guides. For each dependency give its owner, blocking effect and evidence required for return.

For shared work identify the portfolio entry and return obligation.
Keep personal work local. Reuse an existing owner where possible.

## Baseline and unknowns

| Fact or unknown | Observation/source and date | Consequence or required verification |
| --- | --- | --- |

Link the accepted architecture and existing operating procedures. Distinguish
observed state from proposed state; do not invent topology or versions.

For complex changes diagram the responsibilities, branches and stop conditions. Identify machine inputs, schema owner and validation.

## Approach

Describe the change sequence and prerequisites. Link the implementation,
playbook, configuration, and qualification commands in their normal locations.
Reuse existing tooling. Identify any permanent documentation needing an update;
track the actual work in `WORK.md`.

Separate safe entry and runtime safeguards from pilot acceptance,
later observations and optional work. State intended persistence.
Explain any stricter requirement by source, consequence and phase.

## Acceptance criteria

| ID | Required observed outcome | Verification method and evidence required |
| --- | --- | --- |

Use stable AC-001 identifiers. Include relevant failure, preservation, and
recovery behavior; distinguish local qualification from target acceptance.

When installation is affected, give reproducibility an acceptance ID.
Specify what a replacement host must reproduce from maintained sources and
declared inputs, how to verify it and which claims require target evidence.

## Failure handling and recovery strategy

Choose by phase. A sentence suffices for a simple change.

- Preferred strategy and limits for fail-forward:
- Protected state, service minimum and fleet order where applicable:
- Timed check-ins, capacity, delivery approval and retirement scope if applicable:
- Stop, reassessment, containment and fail-back triggers:
- Existing recovery or safe rebuild procedure and prerequisites:
- Additional recovery work, if needed, and why:
- Verification, authority and evidence limits:

## Execution boundary

Identify solo recovery evidence or required staffing and shared delivery risks.
For work requiring supervision, define the first consequential action,
progress limits, independent observer and timer, responders, fallback route,
receipt and acknowledgement requirements and recovery deadline.

- Work authorized now:
- Concrete live operation requiring approval, if any:
- Consequences and approval level, targets, order and exclusions:
- Allowed corrections, limits, expiry, consumption and renewal triggers:
- Integrity check and owner-specific gates:
- Included preflight, change, acceptance, and recovery:
- Separately governed actions:

Record the exact execution candidate and any actual approval in `WORK.md` when
available. This plan itself does not grant execution authority.
