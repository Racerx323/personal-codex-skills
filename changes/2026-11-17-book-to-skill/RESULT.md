# Change result: Book-to-Skill

## Outcome

- Verdict: Accepted for the requested local installation and documentation scope.
- Date/target: November 17, 2026; Ubuntu/WSL personal Codex installation.
- Executed bundle: pinned upstream `e7bb659d3261491c8b28793dcb9102fa64a46c22`
  with reviewed local changes, bound by complete hashes in
  [installation.json](../../evals/book-to-skill/installation.json).
- Publication: the subsequent user request authorizes commits and pushes to the
  two verified origin repositories. Git history and remote main refs supply the
  exact publication receipts; private evidence remains excluded.

## Acceptance results

| Criterion | Status | Evidence and limits |
| --- | --- | --- |
| AC-001 | Pass | Scoped entrypoint, three references, bundled support, MIT notice, and source/import review |
| AC-002 | Pass | Thirteen synthetic runtime tests, actual MarkItDown PDF/DOCX conversion, EPUB ordering/incomplete-source checks, and scanner/validator failures |
| AC-003 | Pass with stated evidence limits | Seven written behavioral cases received author walkthroughs; runtime injection fixture executes no command. Independent model routing/fold-in quality is unqualified |
| AC-004 | Pass | 26 deployed hashes match source; rollback rehearsal passed; 104 protected files unchanged; fresh CLI discovers one enabled entry in both contexts |
| AC-005 | Pass | Toolstack, provenance, catalog, maintenance, current manifest/baseline, and qualification updated; repository/link/metadata/secret checks passed; direct checks replace unavailable parent vexp verification |

## Failure and recovery

The sandboxed app-server could not start because its runtime filesystem was
read-only. The same metadata-only check outside the sandbox succeeded. Runtime
tests deliberately exercise extraction, reader, scanner, and stale/symlink-path
failures; their expected failures are part of qualification, not installation
failures. The new-install rollback rehearsal verified return to an absent
baseline outside discovery. No active installation rollback was needed.

## Permanent documentation and limits

[Maintenance and overlap](../../docs/book-to-skill.md) owns repeatable usage,
updates, and rollback; the homelab development-tool-stack document inventories
the installation. [Qualification](../../evals/book-to-skill/qualification.md)
records source review, actual runtime checks, and author behavioral walkthroughs.
All W-001 through W-006 closure conditions are satisfied within that scope.

Native Windows/IDE discovery, automatic selection, independent conversion quality,
actual PowerPoint/Excel/legacy Office conversion, and Calibre formats remain
unqualified. These are documented limits rather than claims of broader acceptance.

## PDF/EPUB follow-up outcome

Accepted within the requested local update. The skill now asks technical versus
text-heavy for automatic PDF extraction, offers explicit MarkItDown, restores
the Docling/text parser chains, samples up to five PDF pages when inspection is
available, stops on empty samples with separately run OCR guidance, and prefers
EbookLib plus BeautifulSoup before the stdlib EPUB fallback. Office keeps its
required MarkItDown path. Missing tools produce actionable hints without package
installation. Unknown scan status is reported rather than asserted as a scan.

The current 29-test suite passes completely in two reader-enabled environments;
the normal interpreter passes 28 and explicitly skips one actual scan test.
Actual pypdf, PDFMiner, EbookLib/BeautifulSoup, and MarkItDown paths were exercised.
Poppler/Docling dispatch is mocked; their output quality and speed are unqualified.
No OCR or production dependency installation ran. Conversion/routing guidance
received author review across 11 cases; independent model evaluation remains
outside the evidence.

All 26 deployed hashes match the revised source; backup and baseline → candidate
→ baseline rollback rehearsal passed; 104 unrelated files are unchanged. Fresh
CLI discovery reports one enabled entry without errors in both contexts. Current
manifests, qualification, and toolstack documentation reflect the revision.
W-008 through W-011 are resolved. The user subsequently authorized committing
and pushing this installed revision and its toolstack documentation. Git history
and verified remote main refs supply the publication identities.

## December 14 standalone reader

Accepted for local deployment. AC-002 passed the five synthetic document
conversions on source and installed copies. The default interpreter skipped
one scan probe. All 30 tests passed with isolated readers. AC-004 and
AC-005 passed the [installation checks](../../evals/book-to-skill/installation.json)
and [qualification review](../../evals/book-to-skill/qualification.md).
The rollback copy still expects the removed Headroom shim. Restoring that
copy alone cannot recover Office or explicitly selected MarkItDown PDFs.
