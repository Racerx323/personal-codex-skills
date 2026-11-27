# Personal Codex Skills

Maintained personal skills for Codex, with source provenance and behavioral
checks. This repository uses the documentation, governance, templates, and
validation layout of `frame-and-sample`, adapted for skills.

## Skills

| Skill | Purpose | Installation |
| --- | --- | --- |
| [clear-writing](skills/clear-writing/SKILL.md) | Draft, edit, or detect formulaic prose while preserving meaning and voice | Personal standalone skill |
| [likec4-dsl](skills/likec4-dsl/SKILL.md) | Architecture DSL and verified CLI workflows | Personal standalone skill |
| [playwright-cli](skills/playwright-cli/SKILL.md) | Scoped browser inspection and testing | Personal standalone skill |
| [harness-engineering](skills/harness-engineering/SKILL.md) | Harness Score audits and requested Codex harness improvements | Personal standalone adaptation |
| [codebase-memory](skills/codebase-memory/SKILL.md) | Structural graph queries, coverage checks, and repository-scoped freshness | Personal standalone adaptation |
| [change-control](skills/change-control/SKILL.md) | Substantial maintenance, deployment, and migration records with a persistent work ledger | Personal standalone skill |
| [book-to-skill](skills/book-to-skill/SKILL.md) | Distill books and documents into source-grounded reference skills | Personal standalone adaptation |
| [project-cleanup-audit](docs/project-cleanup-audit.md) | Assess cleanup candidates, dependencies and project-related local storage | Personal standalone skill |

`clear-writing` combines selected guidance from Stop Slop and No AI Slop.
It replaces the personal `stop-slop` installation. Taste Skill is excluded.

## Repository layout

- `skills/`: deployable skill bundles, including attribution and notices.
- `evals/`: behavioral cases and observed results.
- `docs/`: provenance, installation, maintenance, and audit records.
- `templates/`: a reusable evaluation report format.
- `.github/`: contribution, review, and validation configuration.

## Use and maintenance

Invoke `$clear-writing` explicitly or let Codex select it for prose work.
Use a detection-only request when you want findings without a rewrite.

Read [installation and recovery](docs/installation.md),
[maintenance](docs/maintenance.md), [upstream provenance](docs/upstreams.md), and
[evaluation cases](evals/clear-writing/cases.json) before changing an installation.
Only the reviewed skill directory is deployed; repository governance and evals
are not copied into the active skill folder.

See [Codebase Memory skill maintenance](docs/codebase-memory.md) for its source,
deployment, evaluation, and update boundaries. The linked homelab guide owns
the native server's workstation installation and lifecycle.

Use `$change-control` for substantial maintenance, a new deployment, or a version
migration. Its three templates separate the plan, work ledger, and observed
result. See [deployment and qualification](docs/change-control.md).

Use `$book-to-skill` for document analysis, conversion, or reviewed fold-in.
It stages private candidates, selects PDF readers by book type or an explicit
MarkItDown choice, and reuses required Headroom MarkItDown for Office input.
See [maintenance and overlap](docs/book-to-skill.md).

## License

New repository content is [MIT licensed](LICENSE.md). Clear Writing, LikeC4, and Codebase Memory
retain MIT upstream notices, as does Book-to-Skill. The derived Playwright bundle retains its Apache-2.0
license. See the ATTRIBUTION.md and license file within each skill.
