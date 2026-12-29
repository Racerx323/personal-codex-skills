# Change Control skill

The [original personal skill](../skills/change-control/SKILL.md) implements the
three-document workflow agreed on November 9, 2026. It uses existing repository
tools; no Spec Kit installation, MCP server, new hook, or live deployment is
required. New content is covered by this repository's MIT license.

## Temporary work

Use the existing task. For example, a migration probe can retire when
the migration has passed and recovery no longer depends on the probe.
At closeout check its callers, tests, credentials, data and scheduled jobs.
Keep the result and record any remaining obligation with its owner.
A successful measurement alone grants no permission to delete anything.

## Findings in tracked work

Use the [reconciliation check](../skills/change-control/SKILL.md#reconcile-findings-before-handoff)
at assessment, transfer and closeout. A completed review may leave
implementation open. Keep the evidence in the result and the action
with its owner. In advisory-only work, report the finding within scope.

## Use

Invoke `$change-control` with the owning repository and intended change, or use
the [global routing rule](../templates/engineering-methodology.md#skill-selection-and-change-records) for
substantial maintenance, deployments, and migrations. Routine fixes and advisory
assessments are excluded unless the skill is explicitly requested.

Use the [ledger instructions](../skills/change-control/assets/WORK.md#managing-the-change-record)
when creating or resuming a change. Keep intent in the plan. Refresh current
position and next action together in the ledger. Start the
[result](../skills/change-control/assets/RESULT.md) at the first work product
or check and link its entries from the ledger. Reserve the verdict for review.
Keep repeatable procedures and enduring design in their owning documents.

For deployment fixture decisions, use the existing
[work ledger](../skills/change-control/assets/WORK.md) row before extending
the test setup. Follow the [decision rule](../skills/change-control/SKILL.md#decide-whether-a-fixture-can-answer-the-question)
on resumed work too. At closeout, compare similar entries for repeated work
after the question was settled. Consider a targeted CI check only if the
records show a recurring violation that automation can distinguish reliably.

Use the [ledger standard and conversion flow](engineering-ledger.md) for new and resumed projects.

## Start new work

Describe the outcome in your own words. Codex checks ownership and
scope before asking about decisions that affect risk or acceptance.

```mermaid
flowchart TD
    A[Requested outcome] --> B{Advice only?}
    B -->|Yes| C[Answer within scope]
    B -->|No| D{Existing owner record?}
    D -->|Yes| E[Resume and verify state]
    D -->|No| F{Substantial work?}
    F -->|No| G[Fix and validate directly]
    F -->|Yes| H[Open one record per outcome]
    H --> I{Shared fleet outcome?}
    E --> I
    I -->|Yes| J[Verify portfolio entry and handoff]
    I -->|No| K[Keep project local]
    J --> L{Authorized and ready?}
    K --> L
    L -->|No| M[Hold affected action and name owner]
    L -->|Yes| N[Execute within scope and verify]
    N --> O[Reconcile evidence and guides]
```

1. Answer a question or assessment within its limits. An accepted idea
   starts tracked work only when planning or implementation is requested.
2. Search for the outcome in existing plans, ledgers and service roadmaps.
   Resume related work, including small corrections. For an unrelated
   routine fix use normal validation and a concise result.
3. For substantial work identify the owner, intended outcome, exclusions
   and acceptance. Reuse the repository convention or create
   `changes/YYYY-MM-DD-slug/` with the existing templates.
4. Keep an independent photo editor local. If it needs a shared fleet
   alert service, register only that service deliverable in the
   [portfolio](../../homelab-docs/portfolio/README.md#start-work-and-register-an-owner).
   Use a safe shared ID on both sides. Private context stays with its owner.
5. Check authority before acting. Stop affected work on uncertainty.
   Verify results, return evidence to the origin and reconcile permanent
   guidance. Use the [lifecycle rules](engineering-ledger.md#lifecycle-decisions)
   for suspension, cancellation and retirement.

## Independent deliverables

[Branching and return procedure](../skills/change-control/SKILL.md#when-work-branches)
applies when work creates another outcome. A failed receiver trial can
require independent monitoring. General SMTP migration can proceed on its
own schedule. Return supervision evidence to the trial owner without
requiring every mail client to migrate. Use the existing ledger for a
single cleanup. Keep dated results out of operating instructions.

```mermaid
flowchart TD
    A[Finding] --> B{Independent outcome?}
    B -->|No| C[Record task or disposition with current owner]
    B -->|Yes| D{Existing receiving ledger?}
    D -->|Yes| E[Register with service owner]
    D -->|No| F[Open a record for substantial work]
    E --> G[Link both ways and define evidence]
    F --> G
    G --> H{Blocks acceptance?}
    H -->|Yes| I[Origin reviews returned evidence before closure]
    H -->|No| J[Continue independent work]
```

## Assess a new blocker

Apply [proportional verification](engineering-methodology.md#proportional-verification)
when drafting or inheriting acceptance criteria. Explain the consequence
of a threshold in the existing criterion. Separate a transition, its
client impact and recovery. If current monitoring and native logs settle
the decision, stop there. Record any agreed change and preserve the
original observations and mandatory safety limits.

Use the [decision flow](engineering-methodology.md#decide-whether-a-concern-should-stop-work).
At resume, check whether inherited restrictions belonged to a diagnostic,
pilot or permanent service. Include predictable checks and permitted
corrections in the proposal. Keep single-use limits and separately
controlled actions explicit. A new tooling error does not authorize
a retry. Reconcile effects and remaining authority first.

Use the actual comparison on equivalent and materially changed inputs.
Normalize only documented equivalents. Preserve meaningful ordering,
duplicates and types. Keep evidence collected before a verifier failed.
If the service failed, report it independently of later recovery.

## Operational approval

Use the [global rule](../templates/engineering-methodology.md#operational-authorization)
and [correction procedure](../skills/change-control/SKILL.md#apply-corrective-authority).
The operator approves the outcome and its limits. The launcher verifies
identity. The execution record ties each attempt to that decision.

| Level | Consequences | Request |
| --- | --- | --- |
| 0 | Local build or disposable test within scope | Use task authority. |
| 1 | Routine reversible service change | Ask once for the bounded operation. |
| 2 | Production upgrade, restart or fleet wave | Include permitted repairs, capacity, outage, checkpoints and recovery limits. |
| 3 | Irreversible data changes, management access or last critical instance | Assess explicitly. Keep required stage and exact candidate controls. |

Choose by actual conditions. A dashboard edit might be routine. A database
migration in the same release could require separate restoration proof.
Keep owner-specific controls for new services and reassess when their
runner, storage, redundancy or authorization contract changes.

### Example request

> Approve the reviewed release for nodes A then B during the agreed window,
> one node at a time. Include preflight, install, restart, acceptance and
> required recovery. Allow local build path fixes and requalified replacement
> builds before mutation. Exclude new dependencies and policy changes.
> Give each node one mutation attempt. Stop if the independent peer cannot
> carry service, the outage limit is reached or the pilot fails acceptance.
> Continue to B only after A and remaining capacity pass.

Supply concrete inventory, candidate, timing, checks and thresholds before
asking. A clear “Approved. Proceed.” to one unambiguous proposal suffices
where the owner permits it. A simultaneous choice between candidates needs
clarification. Never infer authority from an example, ID or recorded hash.
Keep separate owner, send, publication and sandbox decisions intact.

### Suggested operator reply

End a concrete request with the [reply template](../skills/change-control/assets/PLAN.md#approval-reply).
For the example above, the operator could reply as follows.

> Approved. Proceed with the reviewed release on A then B as proposed,
> including the allowed build corrections, verification and conditional recovery.

On handoff, identify the checks still covered. Ask for a sign-in when
needed without reopening deployment approval. Apply the [standing check-in policy](../templates/engineering-methodology.md#scheduled-check-ins-and-reminder-lifecycle).
Ask separately only for actions outside existing authority.

### Approval decision flow

```mermaid
flowchart TD
    A[Define objective and boundaries] --> B[Prepare and validate candidate]
    B --> C{Operator approves the proposal?}
    C -->|No| Q[Stop and report]
    C -->|Yes| D{Scope, state and integrity verified?}
    D -->|No| Q
    D -->|Yes| E[Execute authorized operation]
    E --> F{Issue encountered?}
    F -->|No| G[Check acceptance and record results]
    F -->|Yes| H[Hold fleet and reconcile effects and authority]
    H --> I{Mandatory recovery trigger?}
    I -->|Yes| J[Honor approved recovery and deadline]
    J --> R[Verify recovery and record remaining work]
    I -->|No| S{State and remaining authority known?}
    S -->|No| Q
    S -->|Yes| K{Second tooling or procedure failure?}
    K -->|Yes| L[Reassess entire deployment procedure]
    K -->|No| M{Correction covered and attempt allowed?}
    L --> M
    M -->|Yes| N[Correct maintained implementation]
    N --> O[Review and requalify new candidate and record revision]
    O --> D
    M -->|No| P[Prepare and validate the proposed differences]
    P --> T{Operator approves revised scope?}
    T -->|Yes| D
    T -->|No| Q
```

Mandatory safeguards run throughout. Never guess at recovery in unknown
state. Escalate when no safe authorized branch exists. Hold the fleet on
failed acceptance. Recovery does not establish deployment success.
Reassess the second procedural failure even if recovery took precedence.

### Decide what changed

| Situation | Decision |
| --- | --- |
| Appended results, documentation outside the bundle or permitted diagnostics | Continue within limits. |
| Declared prerequisite, path fix, render correction or evidence repair | Check the approved class and effects. Repair maintained sources, revalidate and bind the replacement if permitted. |
| Exact gate, consumed attempt, expired window or expanded scope | Stop. Review the changed candidate or limits and request the affected decision once. |
| Unknown writes, unexpected digest or drift | Freeze progression. Establish actual state, effects and identity before deciding. |
| New target, release, unapproved package, privilege, persistent effect, outage, resource or acceptance change | Explain the impact and request renewed authority. |

Preserve the original approval and manifest privately. Pass any required
digest from the reviewed record, never from an unreviewed recomputation.
The runner must independently compare actual inputs. Keep required source
pins and sanitized history contracts. Record only decision references,
scope, expiry and consumption in the ledger. Link private receipts from
the result. Investigate scanner matches against their source before any
narrow exception. Keep integrity failures and vulnerability findings separate.

At the first authorized pilot, compare prompts per operation, repeat prompts
for unchanged scope, accepted corrections, stops, scanner alerts and verified
false positives with a comparable previous operation. Record missing baselines
and any excess authority in the existing result. Review before expanding.

For W-014, also compare avoidable stops, prerequisites moved to pilot
acceptance, operator interventions and new maintenance obligations.
Check that no necessary safeguard was lost. Use the existing result and
identify any unknown baseline. A future event alone grants no authority.

## Failure handling

Default to **fail-forward**. Correct the maintained source and carry permanent
fixes into the fresh installer. **Fail back** when consequences require
restoration. **Rebuild** when replacement is simpler and safe. **Stop** if
state or authority is uncertain. Engineer recovery only for demonstrated
requirements. Apply the [skill's decision rule](../skills/change-control/SKILL.md#select-the-failure-strategy-before-implementation)
before designing tests or tooling.

```mermaid
flowchart TD
    A[Failure detected] --> B[Preserve evidence and inspect actual state]
    B --> C{State understood?}
    C -->|No| D[Stop and assess]
    C -->|Yes| E{Immediate threat or required recovery trigger?}
    E -->|Yes| F{Safe authorized recovery available?}
    F -->|Yes| G[Fail back or contain]
    F -->|No| D
    E -->|No| H{Forward correction practical within limits?}
    H -->|Yes| I[Correct maintained implementation within scope]
    H -->|No| J{Safe reproducible replacement?}
    J -->|Yes| K[Verify rebuild inputs and protected data]
    J -->|No| F
    I --> L[Validate affected behavior]
    L --> M{Execution authorized?}
    K --> M
    M -->|No| D
    M -->|Yes| N[Apply correction or rebuild]
    N --> O[Verify acceptance and remaining service]
    G --> P[Verify recovery and record residual risk]
```

Mandatory safeguards and deadlines continue throughout. A failed check
stops rollout. Reconcile state and apply the existing reassessment rule
before proposing another attempt. A replacement needs verified authority under the
[approval decision flow](#approval-decision-flow). Never replay a consumed operation.

### Choose by environment and phase

| Environment | Starting choice | Verify or retain |
| --- | --- | --- |
| Local development | Fail-forward | Version control and focused tests |
| Disposable qualification | Rebuild | Reproducible inputs and confirmed disposability |
| Fresh installation before acceptance | Fail-forward or rebuild | Required inputs and any existing data |
| NTPsec source build before cutover | Fail-forward | Preserve the running installation |
| NTPsec upgrade with verified peer | Fail-forward within availability limits | Known-good release, recovery guards and independent time service |
| Container upgrade without persistent changes | Fail-forward | Prior digest, configuration and compatibility |
| Configuration rendering failure | Fail-forward | Last accepted configuration |
| Monitoring or dashboard development | Fail-forward | Configuration history and continued visibility |
| Database migration | Assess before mutation | Backup, restore compatibility and writes since the checkpoint |
| Storage or filesystem changes | Assess before mutation | Data protection and verified recovery path |
| Firewall, SSH or management network | Fail back or contain if access is at risk | Independent access or verified automatic recovery |
| Last critical instance | Assess before mutation | Service minimum, outage allowance and restoration time |

### New repositories and fleet services

For a new repository use the [global methodology](engineering-methodology.md).
Record only local exceptions and service limits in the owning runbook or
instructions. Link that source from the plan. Check which local instructions
load when starting directly inside a checkout.

For fleet-managed services, keep the policy with the service owner and use
the existing inventory for membership and roles. Identify shared failure
domains, minimum serving capacity, permitted outage and approved order.
Before each target or batch, verify healthy peers can independently serve
the workload. Stop if that evidence is missing. On failure hold later targets,
reconcile the affected host and verify service health and acceptance before
resuming within authority. Do not infer permission for another host from
a successful first deployment.

### Limit recovery engineering

Use the existing work item to explain what could be lost, why the current
controls fall short and which check would change the decision. Reuse evidence
for unchanged conditions. A guard that armed and cancelled successfully still
has unverified expiry behavior unless separate evidence covers it. Preserve
required tests and report remaining native uncertainty.

Apply [proportional verification](../templates/engineering-methodology.md#proportional-verification)
in the existing work item. For a 180-second receipt limit, an upper
bound of 150 seconds including uncertainty settles timing. A bound of
200 seconds alone leaves it open. Preserve the required receipt proof
and stop refining a measurement once the decision is clear.

## Fresh installation and repeat omissions

Apply the [installer review](../skills/change-control/SKILL.md#check-fresh-installation-before-resolving-a-finding)
when the correction is known. For a repeat omission, use the existing project
ledger row or a linked follow-up. For example, if a prerequisite keeps reaching
upgrade instructions alone, link both incidents. Ask the package owner to
review the existing selection test at the next inventory change. It should
detect the missing package for the affected role and allow a role that does
not require it. Record the decision there and link test evidence in the result.

## Deployment and recovery

Follow [installation and recovery](installation.md). Install the complete
`skills/change-control` directory under `$HOME/.agents/skills/change-control`.
Check the [manifest](current-installation.json) for drift before rollback.
Preserve any drift for review. Restore the verified prior bundle from the
backup's `change-control/` directory. The [global policy](engineering-methodology.md)
has its own rollback procedure. Refresh the manifest and verify discovery.

## Qualification limits

See [evaluation cases and observations](../evals/change-control/qualification.md).
Metadata, links, repository checks, deployed hash equality, and fresh skill
discovery establish packaging and availability. They do not establish reliable
automatic selection or compliance through a long project. Qualify those on a
bounded first use; no target operation is authorized by this installation.
