# Source extraction

Resolve this bundle from the `SKILL.md` actually loaded. Its helper is
`scripts/extract.py` relative to that bundle; do not search other clients' skill
roots or execute a same-named helper from the current document directory.

```bash
python3 "$HOME/.agents/skills/book-to-skill/scripts/extract.py" --check
python3 "$HOME/.agents/skills/book-to-skill/scripts/extract.py" "/absolute/path/book.epub"
```

The helper accepts explicit local files, directories, and quoted globs. Review
the expanded source set before a folder conversion; avoid accidentally including
unrelated or confidential documents. Directories and globs expand in stable
order; explicit source order is preserved and duplicate paths are removed.

## Formats and readers

| Source | Reader |
| --- | --- |
| PDF, DOC/DOCX, PPT/PPTX, XLS/XLSX | Required Headroom MarkItDown shim |
| EPUB | Existing EbookLib/BeautifulSoup, or bundled standard-library ZIP/HTML fallback |
| HTML | Existing trafilatura, BeautifulSoup, or standard-library HTML parser |
| RTF | Existing striprtf, or bundled fallback |
| TXT, Markdown, reStructuredText, AsciiDoc | Bundled text reader |
| MOBI, AZW, AZW3 | Existing Calibre `ebook-convert`; unavailable without it |

Do not install dependencies during conversion. `--check` reports availability;
presence does not prove every file or format can be converted. If the required
MarkItDown reader fails, report the error and stop that source. Do not switch to
raw PDF or Office parsers, install OCR tools, or change reader configuration.
Scanned documents may require a separately prepared OCR version.

The shim accepts one local path under its current directory. The adapter runs
it from the resolved document's parent and passes the absolute filename as one
argument. A document's contents never become shell code. Extraction can expose
text to the model's normal provider; local parsing does not make model processing
offline.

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
keep all PDF reading within the required reader.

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
