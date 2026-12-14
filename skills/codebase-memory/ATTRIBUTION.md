# Attribution

This personal Codex adaptation derives its graph-query, coverage, evidence, and
handoff guidance from DeusData's
[codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp), MIT licensed,
at immutable commit `297cc707df4ec53f54e3abfe4e73713f545602a4` (v0.13.0).

The [upstream skill source](https://github.com/DeusData/codebase-memory-mcp/blob/297cc707df4ec53f54e3abfe4e73713f545602a4/src/cli/cli.c)
is embedded as `skill_content`; it is not
a standalone `SKILL.md` bundle at this revision. The original copyright and
permission notice is preserved byte-for-byte in [LICENSE.txt](LICENSE.txt).

The adaptation keeps the workspace's vexp → Codebase Memory → Serena discovery
order, selects graphs by canonical repository root, and retains coverage,
pagination, source-fallback, and authorization boundaries. It omits fixed tool
counts, token-saving claims, unconditional session-start graph queries, automatic
delegation, and installation of upstream hooks or agent profiles.

The adaptation draws on the release's semantic search, caller analysis, tool
discovery and snapshot comparison guidance. Its [watch settings](https://github.com/DeusData/codebase-memory-mcp/blob/297cc707df4ec53f54e3abfe4e73713f545602a4/docs/CONFIGURATION.md#L92-L125)
allow explicit index targets to register with an active session. Verify each
target's reported state and reassess these rules on server upgrades.

The skill is maintained locally and deployed as one personal bundle under
`~/.agents/skills/codebase-memory`. This bundle does not contain or install the
native CBM executable. Source hashes and review boundaries are recorded in the
repository's provenance and qualification records.
