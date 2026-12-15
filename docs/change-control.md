# Change Control skill

The [original personal skill](../skills/change-control/SKILL.md) implements the
three-document workflow agreed on November 9, 2026. It uses existing repository
tools; no Spec Kit installation, MCP server, new hook, or live deployment is
required. New content is covered by this repository's MIT license.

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
before proposing another attempt. A changed approved artifact needs a newly
authorized candidate. Never replay a consumed operation.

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
