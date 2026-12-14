# Change plan: Book-to-Skill

## Objective and scope

Maintain a reviewed Codex adaptation of `virgiliojr94/book-to-skill`, install it
in Ubuntu/WSL under `$HOME/.agents/skills/book-to-skill`, and document its role
in the homelab development toolstack. The user approved this plan and requested
implementation on November 17, 2026. No commits, pushes, publication, native
Windows installation, or changes to existing skills are included.

Follow-up authority: on November 17 the user requested “commit and push” for
the resulting changes in personal-codex-skills and homelab-docs. This extends
the initial publication boundary to those reviewed changes and verified origin
repositories; private evidence and generated book content remain excluded.

## Baseline and approach

Both affected repositories started clean. Six maintained personal skills cover
writing, LikeC4, browser testing, harness audits, source graphs, and change
records; none distills documents into reference skills. Managed `skill-creator`
overlaps on packaging, and Clear Writing overlaps on prose quality.

Use official upstream commit `e7bb659d3261491c8b28793dcb9102fa64a46c22`.
Review its executable support, retain MIT notices and provenance, and adapt the
entrypoint for Codex, mandatory MarkItDown reading, private staging, protected
updates, and the existing personal-skill lifecycle. Optional dependencies are
reported rather than installed. Reuse existing manifests and documentation.

## Acceptance criteria

### PDF/EPUB follow-up

The user subsequently requested PDF selection by book type: text-heavy uses
pdftotext, then pypdf, then pdfminer.six; technical uses Docling first. The user
also requested an early scanned-PDF stop with an optional separately run
`ocrmypdf input.pdf output.pdf` step, and EPUB preference for EbookLib plus
BeautifulSoup before the standard-library fallback. A further annotation keeps
MarkItDown available as an explicit PDF choice. This task-specific instruction
supersedes the workspace MarkItDown-only rule for this skill's PDF extraction;
Office documents retain the required reader. No automatic package installation,
OCR execution, or publication of this new revision is authorized.

The skill asks technical versus text-heavy before automatic PDF extraction unless
the user already supplied that choice. The noninteractive helper must require
that choice rather than silently assume text; an explicit MarkItDown choice is
sufficient without a redundant book-type question. Validate fallback order,
MarkItDown selection, missing-tool hints, early scan detection, Office reader
preservation, and EPUB preference/fallback before updating the installed bundle.

Publication extension: after the update was installed and verified, the user
requested “is the updated skill installed? if so, commit and push.” This
authorizes publication of the PDF/EPUB revision and corresponding toolstack
documentation to the same verified origin repositories. Private evidence and
temporary test environments remain excluded.

| ID | Required outcome | Verification |
| --- | --- | --- |
| AC-001 | Self-contained, attributed adaptation with scoped routing and four conversion modes | Source review, metadata and link checks |
| AC-002 | Extraction and generated-skill validation work with safe failure behavior | Synthetic Markdown, EPUB, MarkItDown, validation and scan cases |
| AC-003 | Analyze-only, fold-in and untrusted-document boundaries are represented and evaluated | Explicit behavioral cases; distinguish model evidence from author review |
| AC-004 | Reviewed bundle installed once; unrelated configuration and skills preserved | Complete file hashes, absent-baseline rollback rehearsal, fresh CLI discovery |
| AC-005 | Toolstack, maintenance and qualification records reflect observed results | Repository checks, secret scan, vexp completion check or documented fallback |

## Recovery and stop conditions

Stop on source provenance mismatch, unknown destination content, failed required
checks, or unexpected changes to protected existing files. Rehearse candidate
copy and return to the absent baseline outside discovery. Remove a newly
installed bundle only after confirming its complete hash map still matches the
deployment manifest. Preserve private evidence outside discovery. File rollback
does not establish client-cache recovery.

## Execution boundary

The user's implementation request authorizes local repository work and the
reviewed WSL skill installation. Filesystem escalation remains subject to
automatic review. Generated book content stays private; conversion does not
authorize publication. No infrastructure target is contacted.

## December 14 reader migration

The user authorized replacing the removed Headroom shim and redeploying
the personal skill. Preserve PDF selection and enforce the launcher's
working-directory boundary. Qualify five formats, reject legacy DOC/PPT,
and check mixed collections for omissions (AC-002). Update the operating
guide and evaluations, verify the previous installation, rehearse recovery
outside discovery and verify the deployed copy and discovery (AC-004/005).
