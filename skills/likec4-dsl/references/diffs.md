# Planned model changes and removal

Check the project's `likec4 diff --help` and `likec4 safe-delete --help`
before using these 1.61.1 features. Use the project's launcher. Do not
upgrade an older toolchain or perform a manual bulk deletion as a fallback.

## Define a proposal

A top-level `diff` names a proposed change. The current model stays in place
until application. This example assumes an existing `legacy` element and
a declared `service` kind.

```likec4
diff migration {
  remove { legacy }
  add { replacement = service }
}
```

Use full identifiers for removals. Removing an element affects descendants
and relationships. Match relationship endpoints, direction, kind and title.
In `add`, use model syntax and extend existing elements as needed. Avoid
redeclaring existing elements, extending relationships or removing items
introduced by the same diff. A nested `views` block can propose dynamic
views with new IDs. Application moves these views into the regular model.

Same-named diffs merge across files. Inspect the whole project and the
other pending diffs before changing one. Overlaps can arise when proposals
touch the same objects or depend on each other's additions.

## Preview first

Run only the relevant command from the owning project.

```bash
likec4 diff list
likec4 diff apply migration --dry-run
likec4 diff discard migration --dry-run
likec4 safe-delete legacy --dry-run --json
```

Review the affected files, relationships, scoped views, steps and any
other proposals that may break. Check the working tree before proceeding.
For inspection or planning, stop at the preview.

- Apply merges additions and removals and deletes the proposal. Preserve
  durable rationale in the resulting model before losing diff comments.
- Discard deletes the proposal without merging its changes.
- Safe deletion removes an element and its references. Each of `--orphans`,
  `--scoped-views` and `--dynamic-steps` expands removal. Preview again with
  the exact requested flags. Never add these automatically.

Only remove `--dry-run` when the user requested the corresponding mutation
and its impact is in scope. Drop the preview-only `--json` for deletion.
Use `--accept-overlaps` only with the affected owners' agreement. Apply
and safe deletion can report broken dependent diffs with exit 1. Inspect
actual changes before retrying. Check the final diff and validate the whole
project, including affected views.
