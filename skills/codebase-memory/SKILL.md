---
name: codebase-memory
description: Query Codebase Memory MCP for unresolved structural questions about symbols, callers, dependencies, architecture, and change impact. Follow repository discovery order; use direct reads for literal searches and coverage gaps.
---

# Codebase Memory

Use the standalone CBM server already configured in Codex. Follow repository
instructions: vexp provides initial orientation when needed; CBM resolves
remaining structural questions; Serena provides targeted symbol reads and edits.
Do not repeat discovery that another tool has answered.

Select the entry from `list_projects` whose canonical `root_path` matches the
repository. Pass its returned project name to subsequent calls. For cross-repo
work, query each relevant project; the parent workspace is not a substitute.

Check the connected server's tool list and argument schemas before assuming
a capability is missing. Use the names exposed by the client. Check
`index_status` for the selected root, readiness, generation and watch state.
Reuse that evidence until the source, project, session or generation changes.

With CBM 0.13.0, an active MCP session can register its own root and other
roots it successfully indexes when `watcher_enabled` and `auto_watch` are on.
Querying a graph alone does not register it. Check `watch.watched`, strategy
and last scan or the reported reason. A pending watch has yet to scan.
Verify current source before relying on freshness. Index only authorized
roots with `persistence: false` unless repository artifacts were requested.
For read-only work, use current source when a graph is stale or missing.

Choose the smallest query that answers the question:

- `search_graph`: locate symbols by name or qualified name. Use `query` for
  BM25 text search or `semantic_query` for individual keywords, one per array
  element. Choose one per call. Unknown tokens can suppress useful matches.
- `trace_path`: inspect callers, callees, and relevant relationships; select the
  direction and depth needed for the task.
- `get_code_snippet` or `get_file_outline`: inspect a bounded source unit.
- `get_architecture`: inspect broader relationships when needed.
- `compare_graphs`: compare indexed snapshots by `base_project` and
  `target_project`. Verify both roots and generations. Check scan limits,
  totals and truncation before describing additions or removals as complete.
- `detect_changes`: map a local diff to indexed symbols and possible impact.
- `get_graph_schema` and `query_graph`: resolve questions requiring graph schema
  or relationships that the dedicated tools do not express.

For unused-code candidates, check inbound `CALLS` and `CALL_REFERENCE` edges
separately for functions and methods. In `query_graph`, use one edge type per
`NOT EXISTS` clause. A zero-degree filter finds isolated symbols and misses
uncalled functions with outgoing calls. Check entry points, callbacks, dynamic
dispatch and current source before recommending removal.

After identifying evidence paths, batch them in `check_index_coverage`; include
relevant scopes for negative or exhaustive claims. Follow result pagination.
No recorded gap does not prove completeness. Read current source for partial,
excluded, missing, or stale coverage. An empty graph does not prove absence or
dead code. Current source takes precedence over either index.

Keep graph work in the current agent unless delegation is authorized. If work is
delegated, pass the exact project, generation, scope, qualified symbols, paths,
coverage gaps, and unresolved questions. Do not assume a child has MCP access.

CBM processing and graph storage are local, but MCP processes have their own
permissions. Indexing, ADR writes, trace ingestion, and project deletion are
mutations; apply the user's task scope. Preserve required repository tests and
vexp completion checks.

Installation, updating, rollback, and Headroom ownership are documented in
`/home/aaron/code/homelab-docs/docs/codebase-memory-installation-and-lifecycle.md`.
See [attribution](ATTRIBUTION.md) for pinned upstream provenance and the local
adaptation boundary.
