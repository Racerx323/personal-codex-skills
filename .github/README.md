# Personal Codex Skills

This repository contains personal Codex skills, their evaluation cases,
and the records used to review and maintain each installation.

## Skills

| Skill | When to use it |
| --- | --- |
| [book-to-skill](../skills/book-to-skill/SKILL.md) | Turn books or document collections into a reference skill, or add reviewed material to an existing skill. |
| [change-control](../skills/change-control/SKILL.md) | Plan a substantial change, track work as it happens, and record the outcome of a deployment, migration, or maintenance task. |
| [clear-writing](../skills/clear-writing/SKILL.md) | Draft or edit prose while preserving the writer’s meaning and voice, or flag formulaic passages for review. |
| [codebase-memory](../skills/codebase-memory/SKILL.md) | Trace callers and dependencies or investigate repository structure after checking the graph’s coverage and freshness. |
| [harness-engineering](../skills/harness-engineering/SKILL.md) | Audit a repository with Harness Score and implement requested improvements to agent instructions, guardrails, or CI. |
| [likec4-dsl](../skills/likec4-dsl/SKILL.md) | Create, edit, validate, or export LikeC4 architecture models. |
| [performance-review](../skills/performance-review/SKILL.md) | Track goals, write self-reviews, give and request feedback, analyze replies and prepare for advancement. |
| [playwright-cli](../skills/playwright-cli/SKILL.md) | Inspect pages, test browser interactions, or write Playwright tests using a scoped browser session. |
| [project-cleanup-audit](../skills/project-cleanup-audit/SKILL.md) | Identify cleanup candidates across code, tests, dependencies, documentation, and project-related local storage. |

## Use and maintenance

Invoke a skill by name. For example, ask Codex to use `$clear-writing` to flag
formulaic passages if you want findings without a rewrite. Codex can also
select a skill from its description.

Follow the [installation and recovery guide](../docs/installation.md) to install
a reviewed bundle from `skills/<name>/` into `$HOME/.agents/skills/<name>/`.
Each installation is a local copy. For updates, review the
[upstream sources and licenses](../docs/upstreams.md) and run the relevant
[evaluation cases](../evals/) as described in the [maintenance guide](../docs/maintenance.md).

The [documentation index](../docs/README.md) links to skill-specific guides,
including [Codebase Memory maintenance](../docs/codebase-memory.md),
[Change Control deployment and qualification](../docs/change-control.md),
[Book-to-Skill maintenance](../docs/book-to-skill.md), and the
[project cleanup audit guide](../docs/project-cleanup-audit.md).
The [templates](../templates/) include workspace routing instructions and an
evaluation report format.

## License

New repository content uses the [MIT License](../LICENSE.md). Clear Writing,
LikeC4, Codebase Memory, Harness Engineering, and Book-to-Skill retain their
upstream MIT notices. The Playwright CLI bundle retains its upstream Apache-2.0
license. Each derived bundle includes its attribution and license files.
