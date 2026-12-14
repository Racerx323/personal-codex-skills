# Exact task contracts and worked syntax

Read the sections relevant to the requested strict output or DSL construct.
Do not treat example topology as user-provided infrastructure.

## Commands and snippets

- Put the requested command or snippet first. Respect code-only requests.
  Use the project launcher and keep examples inside their required block.
- For one validation command across several edits, repeat `--file` for
  each DSL file. Configuration JSON does not raise the DSL file count.
  Check project diagnostics separately. A zero-match success is inconclusive.
- For a relationship extension, preserve the original direction, kind and
  title. Put step-specific properties on the requested hop. Use a separate
  return step per response and a dynamic target for step navigation.
- In a Markdown description, use an absolute project FQN for an element and
  `view:` for a view. Preserve escaping inside tables. See [links](model.md#markdown-links).
- For a proposed deletion, show the [preview](diffs.md#preview-first) before
  any authorized change. Never report a preview as an applied edit.

## Styling scope

Top-level DSL constructs in 1.61.1 include `import`, `specification`,
`model`, `deployment`, `views`, `global` and `diff`. Define kinds in
`specification` and put view-specific style rules inside views. For a
project theme or default routing, use [configuration](configuration.md).
