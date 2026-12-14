# Book-to-Skill qualification

Observation date: December 14, 2026. Scope: Ubuntu/WSL personal Codex adaptation
of upstream commit `e7bb659d3261491c8b28793dcb9102fa64a46c22`.

## Source and runtime evidence

[Source review](source-review.json) inventories every bundled Python file,
imports, definitions, hashes, local modifications, and reviewed execution
boundaries. This is author review, not an independent security audit. Source
documents and native/optional reader implementations are separate trust inputs.

Run `python3 evals/book-to-skill/verify_runtime.py --report evals/book-to-skill/runtime.json`
from the owning repository. The [runtime results](runtime.json) cover synthetic
Markdown and EPUB extraction, actual PDF/DOCX conversion through the selected
or required standalone wrapper, mocked dispatch for all covered Office extensions, private
permissions and source fingerprints, rejected source changes, blocked dependency
installation, stale/symlink workdirs, incomplete EPUB/batch failures, disabled PDF
sidecars, non-execution of injected source text, and passing/failing scanner and
metadata-validator inputs.

The PDF/EPUB follow-up adds book-type prompting, explicit MarkItDown selection,
ordered PDF fallback and Docling-failure tests, first-five-page probes, and a
real image-only PDF that stops before extraction with manual OCR guidance.
[Preferred-reader results](runtime-preferred-readers.json) exercise real pypdf
and EbookLib/BeautifulSoup in an isolated temporary environment;
November [PDFMiner results](runtime-pdfminer.json) used the then-managed runtime
read-only. The default interpreter has no optional PDF parsers; its missing-tool
messages and explicit MarkItDown path are tested. Its actual scan test is skipped
there and passes in both reader-enabled environments. Poppler and Docling are
mocked at dispatch boundaries; their actual conversion quality and timing were
not qualified. No production dependency was installed or OCR command executed.

The scanner was checked with clean content, an instruction-override finding, and
an incomplete symlink input. These checks establish the tested detection and
status behavior. December 14 synthetic CLI checks recovered the expected text
and `project-markitdown` metadata from PDF, DOCX, PPTX, XLS and XLSX.
Directory and glob checks reported DOC and PPT conversion requirements. An
escaping DOCX symlink failed without metadata. The new collection case is
author-reviewed. Calibre conversion remains unqualified.

## Behavioral cases and limitations

The [reusable cases](cases.json) received an author instruction walkthrough:

| Case | Author assessment and evidence boundary |
| --- | --- |
| Analyze-only | Entry mode and generation reference both stop before skill creation; runtime extraction writes scratch only |
| Full conversion | Entrypoint requires source grounding, private candidate staging, and validation before installation |
| Prior analysis | Entrypoint and generation reference preserve missing-source uncertainty rather than asserting source access |
| Fold-in | Guidance requires baseline hashes, a staging copy, retained custom content, diff review, and drift checks |
| Injected source | Runtime fixture leaves the command marker absent and preserves the text as data; instructions reject source authority |
| Failed reader | Explicit PDF MarkItDown and required Office MarkItDown fail without changing readers; automatic PDF mode reports fallback methods |
| Ordinary edit | Description excludes prose editing and routes it to Clear Writing |
| PDF book type | Skill asks before automatic extraction; interactive/noninteractive helper boundaries are tested |
| PDF MarkItDown option | Explicit and interactive selection are tested; no redundant type question is required |
| Scanned PDF | Real image-only PDFs stop with manual OCR guidance in reader-enabled environments; unavailable probes are not called scans |
| EPUB reader order | Real preferred and stdlib extraction preserve reading order; dispatch preference is also tested |

This table is author review of the written workflow. It is not an independent
model baseline/candidate evaluation or proof that a future model preserves every
fold-in detail. No conversion-model request or automatic-routing trial ran.

The unchanged Clear Writing preservation cases were considered for uncertainty,
technical literals, commands, source-instruction handling, and minimal editing;
no Clear Writing bundle or existing evaluation result was changed.

## Installation and discovery

Installation and fresh CLI discovery are recorded in
[installation.json](installation.json). Existing personal and managed skills,
workspace instructions, and Codex configuration are protected by before/after
hash comparison. Rollback rehearsal returns a non-discoverable candidate copy to
the previous installed baseline; it does not test every client's cached skill state.

The first sandboxed app-server attempt failed with a read-only filesystem startup
error. A metadata-only invocation outside the sandbox successfully checked both
the parent workspace and owning repository without a model request.

Native Windows and IDE discovery, automatic model selection, arbitrary-document
quality, and cross-client parity remain unqualified. File installation and fresh
CLI metadata discovery are reported separately from these capabilities.
