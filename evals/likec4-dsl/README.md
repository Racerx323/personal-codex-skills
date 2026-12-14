# LikeC4 DSL qualification

On December 14, 2026, the WSL CLI and [reviewed skill](../../skills/likec4-dsl/ATTRIBUTION.md)
used LikeC4 1.61.1. The [source inventory](../../docs/upstreams.json) pins
the release inputs.

## Evaluation coverage

The [public prompts](evals-public.json) and [grading criteria](grading-spec.json)
pair IDs 0 through 39. Case 14 includes the top-level diff construct.
Case 25 retains the local rule. Two DSL edits and one configuration file
can yield two filtered files even with three file flags. Inspect project
diagnostics separately. Case 39 covers element titles, view links, escaped
labels in Markdown tables and unresolved-target warnings. Use project
launchers and pins when applying historical command examples.

These are author-reviewed criteria. The 40 prompts have no new independent
model scores. The following checks exercise the CLI on temporary projects.

## Repeat the checks

Run from the repository root with the selected CLI on PATH. Keep raw
reports outside discovery and the repository.

```bash
likec4 --version
out=$(mktemp -d)
python3 -B evals/likec4-dsl/verify_cli.py --output "$out/parser.json"
python3 -B evals/likec4-dsl/verify_semantics.py --output "$out/semantics.json"
```

Check each process exit and each case before updating the compact results.
Remove the private temporary directory after review. The
[32 parser checks](../current/likec4-parser.json) include valid and rejected
forms, warning-sensitive links and filter coverage. The
[14 semantic checks](../current/likec4-semantics.json) include computed
membership, relationship selection, deployment instances, three read-only
change previews and the warning threshold. Source files remained unchanged
during previews. The related-child view retained the parent container and
excluded the unrelated sibling. The direct-child view included both children.

The workstation project passed validation and formatting for 16 files.
No browser export, visual layout comparison, mutating diff operation,
hosted CI execution or native Windows discovery was tested in this refresh.
