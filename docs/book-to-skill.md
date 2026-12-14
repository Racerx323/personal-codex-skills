# Book-to-Skill maintenance

The [personal bundle](../skills/book-to-skill/SKILL.md) adapts
[virgiliojr94/book-to-skill](https://github.com/virgiliojr94/book-to-skill) at commit
`e7bb659d3261491c8b28793dcb9102fa64a46c22`. It distills local documents into
source-grounded knowledge skills. The upstream MIT notice travels with the
converter; it grants no rights to books or other supplied documents.

## Duplication and overlap

| Existing capability | Overlap | Ownership boundary |
| --- | --- | --- |
| Clear Writing | Original wording, clarity, factual preservation | Edits prose; Book-to-Skill distills source structure and chapter references |
| Managed skill-creator | Entrypoint shape, metadata, progressive disclosure | General skill authoring and packaging remain managed; the converter specializes in source-backed knowledge |
| Change Control | Work records and authorization boundaries | Substantial changes use their existing ledger; a conversion is not a deployment workflow |
| Harness Engineering | Skill quality as part of agent tooling | Audits repository harnesses; does not extract book knowledge |
| Codebase Memory | On-demand retrieval of structured information | Queries live source graphs; book derivatives are snapshots with source references |
| LikeC4 DSL and Playwright CLI | General use of reusable reference files | Domain workflows have no document-distillation duplication |
| Standalone MarkItDown | Document-to-text extraction | Existing reader is reused for covered formats, not installed again |

Keep one maintained converter. Do not install upstream's entrypoint beside this
adaptation, replace managed `skill-creator`, or generate another writing skill
as an update mechanism for Clear Writing. A source book overlapping an existing
knowledge skill should be evaluated for a reviewed fold-in, not automatically
installed under a competing name.

## Use

```text
$book-to-skill analyze /absolute/path/book.epub without generating a skill
$book-to-skill convert /absolute/path/docs into a practical reference skill; stage it for review
$book-to-skill generate a skill from this analysis and preserve its source uncertainty
$book-to-skill fold /absolute/path/new-notes.md into /absolute/path/existing-skill; stage the merged candidate
```

The helper is an extractor; the agent performs analysis and generation. No
standalone pip CLI is installed. Automatic PDF extraction asks technical versus
text-heavy: technical uses Docling first; text-heavy uses pdftotext, pypdf, then
pdfminer.six. Run from the owning project. DOCX, PPTX, XLS, XLSX and
explicitly selected MarkItDown PDFs use the
[guarded launcher](../../homelab-docs/docs/standalone-addons.md#local-document-conversion).
Request DOCX or PPTX for legacy DOC or PPT. Recheck supported formats and
the directory boundary whenever the launcher changes. EPUB prefers EbookLib plus
BeautifulSoup, then the standard-library fallback. HTML, RTF, and text retain upstream extraction support;
missing optional packages use available fallbacks. MOBI/AZW requires separately
installed Calibre. See [extraction guidance](../skills/book-to-skill/references/extraction.md).

Default output is private staging outside discovery. Analyze-only writes no
skill. Updates stage a copy and preserve the existing bundle. Activation needs
an installation request; publication, commits, pushes, and sends remain separate.
Keep private book derivatives out of this repository.

## Local adaptation and review

The scoped entrypoint moves mode-specific guidance into references and removes
other-client setup and publishing prompts. Executable changes disable dependency
installation and PDF sidecars, enforce MarkItDown for Office, avoid eager package imports,
use private random work directories, refuse stale work directories, reject
source changes during extraction, fail partial batches, and reject unreadable
EPUB chapter members. The optional PDF Inspector integration is omitted.

The package retains upstream parsing and heading heuristics to avoid maintaining
a second extractor. The user-requested PDF follow-up restores the technical/text
parser chains, offers explicit MarkItDown, and probes the first five pages when
available before full extraction. Empty sampled pages stop with the separate
`ocrmypdf input.pdf output.pdf` option; unknown inspection is reported honestly.
Office dispatch still uses MarkItDown. The generated-skill scanner is advisory
and has bounded coverage, documented in
[validation guidance](../skills/book-to-skill/references/validation.md).

Review covered the bundled Python module/import inventory, process and filesystem
boundaries, parser selection, optional-dependency behavior, and generated-skill
scanner/validator. This is source review and local qualification, not an exhaustive
security audit of native readers, third-party libraries, or model behavior.

## Updates, installation, and recovery

Follow [maintenance](maintenance.md) and [installation/recovery](installation.md).
Review an immutable official revision, compare local changes before updating,
retain notices, and rerun [runtime checks](../evals/book-to-skill/verify_runtime.py)
plus the [behavioral cases](../evals/book-to-skill/cases.json).

Install only `skills/book-to-skill/` under `$HOME/.agents/skills/book-to-skill`.
Verify complete file hashes and fresh client discovery. If the destination is
new, rehearse return to its absent baseline outside discovery. For rollback,
verify the installed tree still matches its manifest before archiving/removing
this task's bundle. Do not remove a concurrently modified installation.

The [qualification](../evals/book-to-skill/qualification.md),
[installation manifest](current-installation.json), and
[change record](../changes/2026-11-17-book-to-skill/WORK.md) distinguish source checks,
installation, client discovery, and unqualified model routing.

## Reader recovery

Check `scripts/extract.py --check` in the installed bundle. If the launcher
is missing, follow [standalone recovery](../../homelab-docs/docs/standalone-addons.md#local-document-conversion)
and test a known project file. The November bundle depends on a removed
Headroom shim. Restoring that bundle alone leaves Office and explicit
MarkItDown PDF extraction unavailable.
