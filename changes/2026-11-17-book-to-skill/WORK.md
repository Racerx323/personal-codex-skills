# Work ledger: Book-to-Skill

## Current position

- Status: Installed and qualified within the recorded Ubuntu/WSL scope.
- Last updated: November 17, 2026.
- Next action: Installation complete; the authorized publication follow-up uses
  Git commits and remote main refs as its receipts.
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
