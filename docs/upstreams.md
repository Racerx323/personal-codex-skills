# Source provenance and updates

[upstreams.json](upstreams.json) records immutable upstream commits and SHA-256
hashes of the source files used by the maintained bundles. These provenance pins
identify derived content and license obligations; they are not tool upgrade pins.

The merged skill uses Stop Slop's pattern catalog and No AI Slop's minimal-edit,
voice-preservation, detection, and evaluation guidance. The
[portability test](../skills/clear-writing/references/patterns.md#portability-test)
adapts [No AI Slop](https://github.com/petergyang/no-ai-slop/blob/000650b156983f5159695b441477f4e63b25dc85/skills/no-ai-slop/SKILL.md#L36)
by asking what readers would lose if a generic sentence were cut. It protects
useful standard wording and requires support for any added detail.
Clear Writing intentionally drops
blanket grammatical bans, arbitrary quality scores, mandatory change summaries,
and instructions that might flatten uncertainty or technical precision.

Unslop contributes stance preservation, contextual hedge and boilerplate editing,
sample-based voice guidance, editing scope, and blinded comparison methodology at
commit `eaa3b92e0b54a29076df23ff6d846c5f81bed7b9`. Its MIT notice travels with
Clear Writing. The adaptation excludes blanket bans, artificial rhythm targets,
detector optimization, persistent activation, and upstream executable helpers.
See the [evaluation protocol](../evals/clear-writing/README.md) for preservation
checks and the distinction between author self-review and independent judgments.

The repository layout follows `frame-and-sample`: root instructions and README,
`docs/`, `templates/`, `.github/` governance, local pre-commit tools, and the shared
baseline workflow. Domain-specific folders and prose were not copied. The user
selected MIT for new content; upstream MIT notices remain in the skill bundle.

## Harness Engineering

The personal `harness-engineering` bundle adapts paladini/harness-score's MIT
audit command and Claude Code skill at immutable v1.12.5 commit
`36ba47d7b06bf9e6c0bb2b03ddaf7a53201d4ea8`. It retains audit-before-remediation
and the recipe families, replaces editor-specific paths and hooks with Codex
guidance, uses the installed version matched to repository pins, and rejects
incomplete results. It preserves existing gate and publication policies.

The [1.12.5 configuration resolver](https://github.com/paladini/harness-score/blob/36ba47d7b06bf9e6c0bb2b03ddaf7a53201d4ea8/packages/cli/src/config.ts)
and [reference specification](https://github.com/paladini/harness-score/blob/36ba47d7b06bf9e6c0bb2b03ddaf7a53201d4ea8/packages/cli/REFERENCE-CHECK.md)
inform the local scope and reporting rules. During upgrades, rerun
`python3 evals/harness-engineering/verify.py` with the reviewed scanner
after checking its version and fixture expectations against the release.
Keep adoption decisions in the [onboarding prompt](harness-engineering-repo-onboard-prompt.md).

There is no upstream Codex bundle at the reviewed revision. Do not replace this
adaptation with the Claude Code or Cursor skill verbatim. See its
[attribution](../skills/harness-engineering/ATTRIBUTION.md) for the source paths.

## Codebase Memory

The personal `codebase-memory` skill adapts DeusData/codebase-memory-mcp's embedded
`skill_content` in `src/cli/cli.c` at v0.13.0 commit
`297cc707df4ec53f54e3abfe4e73713f545602a4`. The MIT notice is preserved in the
bundle. The local adaptation retains workspace discovery order and authorization
boundaries. It covers semantic search, callbacks, graph comparisons, tool
discovery and per-target verification of watch registration.

See its [attribution](../skills/codebase-memory/ATTRIBUTION.md) and
[maintenance guide](codebase-memory.md). The provenance pin identifies reviewed
skill content; the separate native CBM installation has its own lifecycle.

## Book-to-Skill

The personal converter adapts `virgiliojr94/book-to-skill` at immutable commit
`e7bb659d3261491c8b28793dcb9102fa64a46c22`, retaining its MIT notice and
bundled Python support. See [maintenance and overlap](book-to-skill.md) for the
Codex-specific instructions, reader enforcement, execution boundaries, and
qualification limits. It does not replace managed `skill-creator` or Clear Writing.

## Update procedure

1. Resolve the candidate upstream revision to a full commit ID.
2. Compare it with the recorded commit and review changed instructions and notices.
3. Adopt only changes supported by this skill's scope; do not concatenate entrypoints.
4. Update source hashes and attribution, then run static checks and behavioral cases.
5. Record actual results and preserve the prior installed tree before replacement.

Keep one deployed writing skill. Do not install the upstream skills alongside
Clear Writing as an update mechanism. Taste Skill is excluded by user decision.

## LikeC4 and Playwright maintenance sources

LikeC4's upstream source is `likec4/likec4`, directory `skills/likec4-dsl`.
The homelab LikeC4 installation guide documents the Vercel Skills CLI command
using `https://likec4.dev/`; the installer's lock points to that site's well-known
skill tarball. The GitHub repository is the source, the tarball is the delivery
method, and `vercel-labs/skills` supplies the installer;
the original immutable revision was not recorded. Compared against
`likec4/likec4@2339a2bdf00ab0054ad3c9ac22cc4d09236cd21b`. Its MIT notice is
preserved in the bundle. The [1.61.1 release](https://github.com/likec4/likec4/tree/2339a2bdf00ab0054ad3c9ac22cc4d09236cd21b/skills/likec4-dsl)
supplies all 40 public cases. The [qualification notes](../evals/likec4-dsl/README.md)
explain the local grading differences. Source digests in
[upstreams.json](upstreams.json) cover the released files before adaptation.

The original Playwright CLI skill revision is unknown. The December 14
comparison uses [Microsoft v0.1.26](https://github.com/microsoft/playwright-cli/tree/9d4d8e9a9070b2cb3438e64477b2f2674f52bce0/skills/playwright-cli).
The npm package matched the recorded upstream inputs. The local Apache-2.0
license differs only in line endings. The adaptation preserves private
sessions, evidence and user-defined expectations. The upstream PR attachment
guide was reviewed and excluded. See [qualification](../evals/playwright-cli/README.md).

Comparison commits are not claims about the original installed revisions.
Adaptations shorten entrypoints, move catalogs to references, correct verified
DSL/CLI errors, remove unsafe cleanup/storage suggestions and preserve test
assertions. Imported Markdown formatting was normalized to repository checks.
