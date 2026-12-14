# Attribution

This personal Codex adaptation derives its audit and remediation workflow from
Fernando Paladini's [harness-score](https://github.com/paladini/harness-score),
MIT licensed, at commit `36ba47d7b06bf9e6c0bb2b03ddaf7a53201d4ea8` (v1.12.5).

Reviewed sources:

- `plugins/claude-code/skills/harness-engineering/SKILL.md`
- `plugins/claude-code/commands/harness-audit.md`
- `PLUGINS-ROADMAP.md`
- `LICENSE`
- `packages/cli/CHANGELOG.md`
- `packages/cli/REFERENCE-CHECK.md`
- `packages/cli/src/config.ts`

The upstream notice is preserved in [LICENSE.txt](LICENSE.txt). This is a
locally maintained adaptation, not an upstream Codex plugin. It combines audit
and requested remediation in one skill, uses Codex instruction and skill paths,
removes Claude Code hook recipes, respects repository version pins and existing
gates, and checks scan completeness before interpreting scores. Upstream updates
are reviewed manually; the installed copy does not follow upstream automatically.

The [release sources](https://github.com/paladini/harness-score/tree/36ba47d7b06bf9e6c0bb2b03ddaf7a53201d4ea8)
inform scope isolation, reference reporting and detector comparisons. This
review baseline does not select the CLI or GitHub Action for a repository.
