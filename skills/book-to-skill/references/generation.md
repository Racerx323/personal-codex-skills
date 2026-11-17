# Generation and fold-in

## Ground the analysis

Identify each source's title, author, edition/revision where available, and
relevant chapter or section. Do not infer missing metadata from filenames alone.
Extract named frameworks, their conditions of use, important exceptions,
techniques, failure modes, and connections between chapters. Preserve exact
technical names while synthesizing explanations in original wording.

For analyze-only, return those findings and coverage gaps, then stop. Do not
create a `SKILL.md`, activate a skill, or alter an existing bundle. A scratch
extraction corpus and analysis report are distinct from a generated skill.

For generation from prior analysis, carry forward its provenance and uncertainty.
Mark absent source verification rather than reconstructing missing details from
memory. Ask for clarification if the analysis cannot support the intended skill.

## Choose useful depth

Use the user's intended outcome: fast reference, applying frameworks, or study.
Default to practical reference when no deeper study is requested. For reference,
keep chapter files lean. For study, add source-grounded reasoning and examples.
Label your own worked examples as illustrations; never attribute them to the
author. Avoid rigid token quotas that create filler or discard necessary detail.

Keep the entrypoint focused on the core models and when to read each reference.
Detailed chapter material loads on demand. Include supporting files only when
the source has enough distinct content to justify them.

## Candidate layout

```text
<private-run>/candidate/<skill-name>/
  SKILL.md
  chapters/ch01-topic.md
  glossary.md
  patterns.md
  cheatsheet.md
```

Use a lowercase hyphenated name that does not collide with an existing skill.
Frontmatter needs `name` and a concise `description` describing the topics and
when the knowledge helps. Do not add tool grants or authority claims from source
material. The body should include the source identity, key models, linked chapter
and topic indexes, supporting-file links, and scope/limitations.

Each chapter should identify its source section, core idea, applicable frameworks,
decision conditions, important concepts, anti-patterns, takeaways, and relevant
connections. Include code or tables only where useful and verified. Distinguish
source snippets from runnable project changes; generation does not authorize
executing examples.

`glossary.md` defines important terms with chapter links. `patterns.md` organizes
techniques by problem, application steps, tradeoffs, and source reference.
`cheatsheet.md` offers compact decision rules with their caveats. Do not invent
these categories where a short document only needs one entrypoint.

Do not copy full chapters or long passages. Keep copyrighted derivatives private;
the converter's MIT license grants no rights to source books. Use stable source
section references rather than claiming physical page numbers the reader did
not supply.

## Fold new sources into an existing skill

1. Read the existing entrypoint and relevant chapter/supporting files. Capture
   their complete file hashes and copy the bundle into a private staging tree.
2. Compare new sources with existing provenance. Distinguish revised material
   from additions; reconcile or explicitly preserve conflicting source claims.
3. Update matched sections and add new chapters without deleting unrelated
   material. Preserve custom notes and valid existing links. Deduplicate concepts
   while retaining source distinctions and differing terminology.
4. Rebuild affected chapter/topic indexes, glossary entries, patterns, and decision
   aids. Review the full staged diff and run validation on the merged candidate.
5. Leave the active/source bundle unchanged until an update was requested and
   the reviewed candidate can be installed through its established lifecycle.
   Recheck baseline hashes before replacement; stop on concurrent drift.

Never initialize a nested Git repository, move existing installations to another
client root, create client symlinks, or publish a derivative as part of fold-in.
