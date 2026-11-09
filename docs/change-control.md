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

## Deployment and recovery

Follow [installation and recovery](installation.md). Deploy only the complete
`skills/change-control` directory to `$HOME/.agents/skills/change-control`.
The [manifest](current-installation.json) binds the installed file hashes and
records the source base commit plus its uncommitted status where applicable.
The workspace routing rule is a separate, backed-up edit to `AGENTS.md`.

This is a new installation. To undo it, first compare installed hashes with the
manifest, preserve any drift for review, and remove only the matching new bundle.
Restore only the added workspace section from its verified backup; preserve
unrelated subsequent edits. Update the manifest and verify fresh discovery.

## Qualification limits

See [evaluation cases and observations](../evals/change-control/qualification.md).
Metadata, links, repository checks, deployed hash equality, and fresh skill
discovery establish packaging and availability. They do not establish reliable
automatic selection or compliance through a long project. Qualify those on a
bounded first use; no target operation is authorized by this installation.
