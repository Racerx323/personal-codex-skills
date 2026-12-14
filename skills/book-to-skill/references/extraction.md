# Source extraction

Resolve this bundle from the `SKILL.md` actually loaded. Its helper is
`scripts/extract.py` relative to that bundle; do not search other clients' skill
roots or execute a same-named helper from the current document directory.

```bash
python3 "$HOME/.agents/skills/book-to-skill/scripts/extract.py" --check
python3 "$HOME/.agents/skills/book-to-skill/scripts/extract.py" "/absolute/path/book.epub"
python3 "$HOME/.agents/skills/book-to-skill/scripts/extract.py" "/absolute/path/book.pdf" --mode technical
python3 "$HOME/.agents/skills/book-to-skill/scripts/extract.py" "/absolute/path/book.pdf" --mode text
python3 "$HOME/.agents/skills/book-to-skill/scripts/extract.py" "documents/book.pdf" --pdf-tool markitdown
```

The helper accepts explicit local files, directories, and quoted globs. Review
the expanded source set before a folder conversion; avoid accidentally including
unrelated or confidential documents. Directories and globs expand in stable
order; explicit source order is preserved and duplicate paths are removed.

## Formats and readers

| Source | Reader |
| --- | --- |
| Technical PDF | Docling first; if missing, empty, or failed, warn and use the text chain |
| Text-heavy PDF | pdftotext (Poppler), then pypdf, then pdfminer.six; use the first successful reader |
| PDF with explicit MarkItDown choice | `project-markitdown`; do not silently change the selected reader |
| DOCX, PPTX, XLS, XLSX | Required `project-markitdown` |
| DOC, PPT | Request a DOCX or PPTX copy. Report any omissions in a collection. |
| EPUB | Existing EbookLib/BeautifulSoup, or bundled standard-library ZIP/HTML fallback |
| HTML | Existing trafilatura, BeautifulSoup, or standard-library HTML parser |
| RTF | Existing striprtf, or bundled fallback |
| TXT, Markdown, reStructuredText, AsciiDoc | Bundled text reader |
| MOBI, AZW, AZW3 | Existing Calibre `ebook-convert`; unavailable without it |

For automatic PDF extraction, ask technical versus text-heavy before starting
unless already supplied. Offer MarkItDown as an alternative. The helper requires
`--mode technical|text` for automatic PDFs in noninteractive use; interactive use
asks the same selection and accepts `markitdown`. Explicit `--pdf-tool markitdown`
does not require a second book-type choice. For a collection with different PDF
types, extract each group with its selected mode before synthesizing the sources.

The package checks readers importable by the selected Python interpreter; an
isolated installation elsewhere is not automatically available. `--check` reports
availability and installation hints without installing anything. These are the
upstream provisioning recipes, to use separately in an appropriate environment:

| Reader | Install recipe |
| --- | --- |
| pdftotext | `sudo apt install poppler-utils` |
| pypdf | `pip3 install pypdf` |
| pdfminer.six | `pip3 install pdfminer.six` |
| Docling | `pip3 install docling` |
| EbookLib + BeautifulSoup | `pip3 install ebooklib beautifulsoup4` |

Use the interpreter/environment that owns those packages; prefer an isolated
Python environment to modifying a managed/system installation. Docling is the
layout-aware choice for code, tables, and formulas and exports Markdown with
table structure enabled. Text readers are usually lighter. The upstream speed
labels (including about 1.5 seconds/page for Docling) are illustrative, not a local
benchmark or timing guarantee. A technical fallback is recorded in metadata and
may lose structure; report that limitation before generating a technical skill.

If explicitly selected MarkItDown or the required Office reader fails, report
the error and stop that source. Do not silently switch readers, install packages,
or change reader configuration. Your explicit PDF workflow overrides the
general workspace MarkItDown rule only for this converter's PDF inputs.

## Scanned PDFs and the optional OCR step

Before full PDF extraction, probe up to the first five pages using available
pdftotext, pypdf, or pdfminer.six, in that order. If the sampled pages contain no
extractable text, stop with an explanation before running Docling, the full text
chain, or MarkItDown. Page images may need OCR; genuinely blank front matter can
also produce this result. Review the sampled pages before treating it as a scan.

For a scanned PDF with no text layer, run OCR yourself, then convert its output:

```bash
ocrmypdf input.pdf output.pdf
```

OCR is an optional, separate preparation step: the converter does not install or
execute OCRmyPDF, overwrite the source, or enable Docling's built-in OCR. If no
first-page reader is available or all probes fail, report scan status as unknown
and provide dependency/OCR guidance; do not claim that a scan was detected. The
selected available PDF reader can still run, with the existing empty-text guard.

Run from the owning project. The adapter passes one resolved path to
`~/.local/bin/project-markitdown` and inherits the working directory.
The wrapper rejects escaping symlinks and other paths outside that directory.
Check `extraction_method` for `project-markitdown` after conversion.
Local extraction can still send text to the model provider during analysis.

## Scratch data and failures

The default work directory has a random name and private permissions. The helper
prints its exact `Workdir`, `Text`, and `Meta` paths. Read those paths from this
run rather than guessing a fixed `/tmp` location. An explicit `BOOK_SKILL_WORKDIR`
must be an empty, owner-controlled directory outside discovery. Outputs inherit
private file permissions. Never reuse a nonempty work directory.

Read `metadata.json` for source hashes, reader methods, headings, and estimates.
Verify the source hash again before finalizing provenance if files could have
changed. MarkItDown page counts and omitted-image counts are unknown; a stored
zero is not evidence of zero pages or images. PDF page sidecars are disabled to
keep optional page-sidecar generation outside this adaptation's supported flow.

A failed source makes the batch exit nonzero. A partial corpus and metadata may
still exist for diagnosis; `failed_sources` records the omissions. Do not generate
a skill claiming complete coverage from that corpus. Resolve the failure or get
an explicit narrower source selection, then start a fresh extraction.

## Bounded reading

Inspect metadata and the table of contents before reading the corpus. Use
`rg -n` for headings and framework names, then bounded `sed` reads for the needed
sections. For long books, process chapter-sized slices rather than reloading the
entire text for every output file. Heading detection and token estimates are
heuristics: reconcile detected chapters with the actual content. Missing ToCs,
ambiguous headings, layout loss, and omitted diagrams remain explicit gaps.

Keep this run's extracted text until its source checks and generated candidate
are complete. Clean up only the exact scratch directory created for this run,
after confirming no required candidate or evidence remains there.
