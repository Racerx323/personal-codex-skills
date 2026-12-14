# Attribution

Derived from the official [LikeC4 GitHub skill](https://github.com/likec4/likec4/tree/main/skills/likec4-dsl).
The workstation installation guide documents `npx skills add https://likec4.dev/`
with `--skill likec4-dsl --agent codex --global --yes`. The installer lock records
delivery from `https://likec4.dev/.well-known/agent-skills/likec4-dsl.tar.gz` on
2026-07-20. GitHub is the upstream source; the website archive is the recorded
installation transport. `vercel-labs/skills` is the installer, not the DSL author.
The original download did not record a commit or archive hash; it is not presented
as a verified immutable release.

The December 14 adaptation uses [LikeC4 v1.61.1](https://github.com/likec4/likec4/tree/2339a2bdf00ab0054ad3c9ac22cc4d09236cd21b/skills/likec4-dsl)
at commit `2339a2bdf00ab0054ad3c9ac22cc4d09236cd21b`. LikeC4 is copyright
2023-2026 Denis Davydkov. See the preserved [MIT notice](LICENSE.txt).

The local entrypoint routes tasks to references and preserves project pins,
topology and authorization boundaries. Local checks cover CLI file filtering,
selector membership, relationship matching and change previews. The public
prompts and adapted rubrics are maintained separately from the installed skill.
