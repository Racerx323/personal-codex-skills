# Work ledger: Book-to-Skill

## Current position

2026-12-29 review. Personal installation accepted. The tool remains in active use. The installation receipt is the baseline for maintenance. See the [plan](PLAN.md) and [result](RESULT.md).

- Status: Standalone reader installed and verified.
- Last updated: December 14, 2026.
- Next action: Recheck the adapter if the project wrapper changes.
- Canonical plan: `PLAN.md`.
- Canonical result: `RESULT.md` at closeout.
- Source: official pinned checkout in `/tmp/book-to-skill-upstream-20261117`.
- Owning repository: personal-codex-skills; toolstack update in homelab-docs.

## Tasks and findings

| ID | Task or finding | Acceptance | State | Closure requirement | Evidence or disposition |
| --- | --- | --- | --- | --- | --- |
| W-001 | Review upstream and adapt Codex instructions and document reading | AC-001 | Resolved | Complete bundled-code review and maintainable entrypoint | Official HEAD matches the approved immutable commit |
| W-002 | Qualify extraction, validation, scanning and conversion boundaries | AC-002, AC-003 | Resolved | Retained synthetic results with stated limits | Pending |
| W-003 | Install, verify hashes and discovery, protect other skills | AC-004 | Resolved | Rollback rehearsal and fresh CLI discovery | Both repositories initially clean |
| W-004 | Update durable documentation and run repository checks | AC-005 | Resolved | Toolstack, provenance, manifests and qualification agree | Pending |
| W-005 | Upstream extractor can install packages and bypass mandatory MarkItDown | AC-001, AC-002 | Resolved | Installed entrypoint enforces reader and disables dependency installation | Review call boundaries before choosing the adapter |
| W-006 | EPUB fallback silently skips unreadable referenced chapter members | AC-002 | Resolved | Reject incomplete EPUB extraction and retain a failing-source case | Found during parser review; do not accept a partial book as complete |
| W-008 | Restore PDF book-type selection and text/technical parser chains; retain explicit MarkItDown | AC-001, AC-002 | Resolved | Selection required before automatic PDF extraction; ordered fallback and explicit-reader tests pass | Interactive and noninteractive selection, short-circuiting, technical fallback, and real MarkItDown pass |
| W-009 | Provide early scan detection and user-run OCR guidance | AC-002 | Resolved | Bound probe to first pages; stop before full extraction when empty, without running OCR | Real image-only PDF stops in pypdf/PDFMiner environments; unavailable probes report unknown |
| W-010 | Verify EPUB preferred EbookLib/BeautifulSoup and stdlib fallback | AC-002 | Resolved | Preferred and fallback paths tested; preserve reading order and incomplete-source protections | Real preferred reader in disposable environment; actual stdlib fallback in normal/managed environments |
| W-011 | Reconcile documentation, manifests, rollback, and installed revision | AC-004, AC-005 | Resolved | Current instructions, tests, source/deployed hashes and discovery agree | 26 deployed hashes match; rollback passed; 104 other files unchanged; fresh discovery has one enabled entry in both contexts |

## Dispositions

- W-001: Resolved. Scoped Codex instructions and complete bundled Python inventory
  are recorded in `evals/book-to-skill/source-review.json`; MIT provenance is retained.
- W-002: Resolved within the agreed local qualification scope. Thirteen synthetic
  runtime tests passed; seven conversion/routing cases received author instruction
  walkthroughs. Independent model behavior and routing remain explicitly unqualified
  in `evals/book-to-skill/qualification.md`.
- W-003: Resolved. All 26 installed files match source; absent-baseline rollback
  rehearsal passed; 104 existing files are unchanged. Fresh CLI 0.169.0 discovery
  found one enabled entry without load errors from both requested contexts.
- W-004: Resolved. Toolstack, catalog,
  provenance, maintenance, current manifest/baseline, and qualification are updated.
  Repository checks and introduced-content secret scan passed. Parent-workspace
  vexp verification is unavailable because that directory is not a Git repository;
  direct repository validation supplies the completion evidence.
- W-005: Resolved. Dispatch enforces MarkItDown, dependency installation is disabled,
  source changes are rejected, and incomplete batches return failure.
- W-006: Resolved. The EPUB fallback rejects unreadable referenced members;
  `test_missing_epub_chapter_refuses_partial_book` passes.

The first sandboxed app-server attempt failed with a read-only filesystem startup
error. Metadata-only execution outside the sandbox succeeded before and after
installation. No conversion-model request ran and no external content was posted.

## Execution record

- Authorized scope: user message “Please implement the plan.”
- Candidate: reviewed working-tree adaptation of the pinned source; complete hashes
  are in `evals/book-to-skill/installation.json` and `docs/current-installation.json`.
- Operation state: local installation completed once; publication excluded.
- Receipts: `evals/book-to-skill/installation.json`, `runtime.json`, and
  `qualification.md`; private source/rollback records are outside discovery.

## Publication follow-up

The user's subsequent “commit and push” request authorizes publishing the reviewed
skill and toolstack changes. Both origins resolve to the user's verified
`Racerx323` account: public `personal-codex-skills` and `homelab-docs`, each on
`main`. Repository metadata was checked before publication. Keep raw private
receipts and source documents outside commits. Verify both pushed main refs
against local HEAD and confirm clean worktrees; Git history supplies the exact
publication commit identities.

The first staged whitespace check found inherited trailing spaces in
`book_to_skill/utils.py` and extra EOF blank lines in the EPUB parser and metadata
validator. The earlier unstaged check did not include these new files. W-007:
normalize only those three files, refresh source/deployed manifests after checking
the prior installed hashes, rerun the 13 runtime tests, and require the staged
whitespace check to pass before publication. No semantic change is intended.

W-007: Resolved. The 13 runtime tests passed again, deployed hashes match the
normalized source, and the staged whitespace check passed. The original deployed
manifest is retained privately alongside the updated receipt.

## PDF/EPUB revision receipt

The subsequent user instructions authorize a new local revision: PDF book-type
selection, explicit MarkItDown, bounded scan detection/manual OCR guidance, and
EPUB reader preference. The workspace reader rule is overridden for this skill's
PDF path only; Office remains unchanged. No shared AGENTS.md file was edited.

The current suite has 29 tests. All 29 pass in the isolated pypdf/EbookLib/
BeautifulSoup environment and the existing PDFMiner environment. The normal
interpreter passes 28 with one explicit scan test skipped because no first-page
reader is installed there; missing-reader hints and explicit MarkItDown pass.
Poppler and Docling selection/fallback are mocked; their actual output and speed
are unqualified. OCR is never executed. Test-only packages do not provision the
normal interpreter. The 11 written conversion cases received author walkthroughs,
without independent model-routing evaluation.

Baseline → candidate → baseline hash rehearsal passed outside discovery before
replacement. Eight bundle files changed; all 26 deployed files match current
source, and 104 unrelated existing files are unchanged. Private backup and exact
hashes are linked in `evals/book-to-skill/installation.json`. Fresh CLI discovery
finds one enabled skill without errors in both contexts. The user subsequently
confirmed publication with “is the updated skill installed? if so, commit and
push.” All 26 installed hashes were rechecked against source before publication.
Both verified origins remain public repositories under `Racerx323` on `main`.
The corresponding Git commits and remote main refs supply publication receipts;
raw private evidence and temporary test environments remain excluded.

## December 14 standalone reader

W-012 In progress (AC-002). The removed shim broke Office and explicit
PDF extraction. Changing to each document’s parent would defeat the
standalone wrapper's directory check. Require successful extraction of
in-project files, rejection of escaping links and clear DOC/PPT conversion
guidance before installation.

W-013 In progress (AC-004/005). Verify source and installed manifests,
backup, recovery, discovery and documentation. Preserve unrelated work.

W-012 Resolved. All five synthetic formats produced the expected text
and reader label. The default interpreter passed 29 checks with one
image-only PDF skip. All 30 passed with isolated optional readers.
Directory and glob requests reported both legacy extensions. A symlink
outside the project failed without metadata. No OCR or dependency changes
to the normal interpreter were needed.

W-013 Resolved. Both prior manifests matched before replacement.
Rehearsed replacement and recovery outside discovery. Verified all 26
deployed files and 112 protected files. The installed helper passed
the five conversions and fresh CLI discovery in both directories.
The author-reviewed Clear Writing runbook case passed its literal checks
after restoring a missing article in the backup prerequisite. Skill
metadata, local links, repository hooks and scoped inventory checks passed.
vexp could not verify the non-Git workspace parent. No model request ran.

## Next action

W-014. On reader or adapter changes, the Skills maintainer must repeat the five synthetic format checks and verify private input handling. Compare source and installed manifests, recovery copy and fresh discovery before accepting a replacement.

## Portfolio

```json
{
  "schema": 1,
  "owner": "personal-codex-skills",
  "project": "book-to-skill",
  "status": "in-progress",
  "last_reconciled": "2026-12-29",
  "next_action": "W-014",
  "blocked_by": [],
  "decisions": [],
  "reviews": []
}
```
