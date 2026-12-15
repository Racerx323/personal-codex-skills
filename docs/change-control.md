# Change Control skill

The [original personal skill](../skills/change-control/SKILL.md) implements the
three-document workflow agreed on November 9, 2026. It uses existing repository
tools; no Spec Kit installation, MCP server, new hook, or live deployment is
required. New content is covered by this repository's MIT license.

## Use

Invoke `$change-control` with the owning repository and intended change, or use
the [workspace routing rule](../templates/change-control-routing.md) for
substantial maintenance, deployments, and migrations. Routine fixes and advisory
assessments are excluded unless the skill is explicitly requested.

The skill owns three roles: plan, work ledger, and result. It reuses equivalent
existing documents. Operations documents retain repeatable procedures, and
architecture documents retain enduring design. Findings and permanent-document
updates are tracked in the ledger; the change record links their owning sources.

For deployment fixture decisions, use the existing
[work ledger](../skills/change-control/assets/WORK.md) row before extending
the test setup. Follow the [decision rule](../skills/change-control/SKILL.md#decide-whether-a-fixture-can-answer-the-question)
on resumed work too. At closeout, compare similar entries for repeated work
after the question was settled. Consider a targeted CI check only if the
records show a recurring violation that automation can distinguish reliably.

## Deployment and recovery

Follow [installation and recovery](installation.md). Install the complete
`skills/change-control` directory under `$HOME/.agents/skills/change-control`.
Check the [manifest](current-installation.json) for drift before rollback.
Preserve any drift for review. Restore the verified prior bundle from the
backup's `change-control/` directory. Compare the backed-up `AGENTS.md` with
the workspace copy and revert only the fixture guidance from this update.
Refresh the manifest and verify discovery.

## Qualification limits

See [evaluation cases and observations](../evals/change-control/qualification.md).
Metadata, links, repository checks, deployed hash equality, and fresh skill
discovery establish packaging and availability. They do not establish reliable
automatic selection or compliance through a long project. Qualify those on a
bounded first use; no target operation is authorized by this installation.
