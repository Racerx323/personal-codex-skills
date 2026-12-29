# Current installation and qualification

December 29, 2026. The [cleanup skill](project-cleanup-audit.md) and
[global methodology](engineering-methodology.md) passed discovery in
Skills, Caddy, Nautobot and NTP. See the [current manifest](current-installation.json)
for individual bundle dates. The October observations below are historical.

Observation date: October 4, 2026. The
[development toolstack](../../homelab-docs/docs/development-tool-stack.md)
defines intended installed versions. This baseline replaces superseded audit,
installation and qualification snapshots.

## Deployed personal bundles

[The installation manifest](current-installation.json) verifies every file in
Clear Writing, LikeC4 DSL and Playwright CLI against `$HOME/.agents/skills`.
All 40 source files match their deployed copies. No bundle was installed or
changed during this documentation cleanup. Upstream commits and license hashes
remain in [the provenance record](upstreams.md).

[Fresh skill discovery](../evals/current/discovery.json) returned 13 Ubuntu
entries and 12 native Windows entries without load errors on Codex 0.160.0.
The inventories differ by client. These results establish discovery, not
behavioral quality, plugin installation or model-request routing.

## December 14 Harness Engineering refresh

The [personal adaptation](../skills/harness-engineering/SKILL.md) now uses
v1.12.5 for provenance. The [qualification record](../evals/harness-engineering/qualification.json)
covers scope isolation, reference classifications and complete versus
incomplete results. Fresh Codex CLI discovery found one enabled skill in
both the workspace and the owning repository. Native Windows and IDE
discovery remain untested. Existing repository workflow pins are unchanged.

## November 3 Clear Writing update

Installed Clear Writing from commit `75b81f09e32c2e139a0f0c5a2f58e5ad9ff47524`.
All ten deployed files match the reviewed source. The prior eight-file bundle
matched its manifest; its private backup and file rollback rehearsal were verified.

Fresh discovery on Codex CLI 0.166.0 found the skill enabled with no load errors.
Four fresh read-only sessions used the configured `gpt-6.1-sol` model without
naming the skill in their requests. Detection loaded the installed entrypoint;
short editing and drafting requests answered without a visible skill read. The
code-only request did not load it. Automatic selection was inconsistent in these
samples. See [routing evidence](../evals/clear-writing/routing.json).

A subsequent scoped rule in the workspace `AGENTS.md` requires Clear Writing for
requested prose work, including short requests, and excludes code-only work and
ordinary conversation. Three fresh trials for each of the same four scenarios
loaded the installed skill for all nine prose requests and left it unloaded for
all three code-only requests. See the
[retest evidence](../evals/clear-writing/routing-with-rule.json), including the
exact rule and workspace instruction hashes. These finite results support the
rule for the tested CLI scenarios; they do not guarantee future selection.

These observations qualify Ubuntu/WSL CLI discovery and the tested requests.
IDE and native Windows routing remain untested. No managed system-skill file
changed during discovery or these sessions; installed Clear Writing hashes
remained unchanged. Other personal bundles were not replaced or requalified.

## November 4 Codebase Memory source capture

Captured the existing standalone adaptation under
`skills/codebase-memory`, with the pinned upstream MIT notice and attribution.
All three files match the deployed bundle under
`$HOME/.agents/skills/codebase-memory`. Its preparation base revision and exact
deployed content hashes are in the
[deployment manifest](current-installation.json).

The previous one-file installation was verified and backed up outside discovery.
A baseline → candidate → baseline file/hash rehearsal passed before replacement.
Fresh Ubuntu/WSL Codex app-server discovery verified the enabled skill and no load
errors. This packaging change adds notices and an attribution link; it does not
change the native server installation or claim model-routing qualification.

The [skill guide](codebase-memory.md) links source provenance, installation,
evaluation cases, and update boundaries to the separate homelab lifecycle guide.
[Qualification](../evals/codebase-memory/qualification.json) separates author
instruction review from prior actual native MCP and watcher checks. Independent
model behavior and automatic skill routing have not been evaluated for CBM.
Other skills' earlier observations remain unchanged.

## November 9 Change Control addition

Installed the original personal `change-control` bundle under
`$HOME/.agents/skills/change-control`. All four files match the maintained source:
the entrypoint and three document templates. The deployment manifest records
the preparation base commit and uncommitted source state. The new installation
was rehearsed back to its absent baseline outside discovery.

A verified private backup preserves the workspace `AGENTS.md` before the scoped
routing addition. All 51 protected existing personal-skill and Codex configuration
files were unchanged after installation and discovery. Fresh Codex CLI 0.167.0
app-server discovery found one enabled Change Control entry without load errors
from both the workspace and personal-skills repository. No model request ran.

See [installation results](../evals/change-control/installation.json) and
[qualification limits](../evals/change-control/qualification.md). Automatic
selection, long-project behavior, and IDE/native Windows discovery remain
unqualified. Existing skills' earlier observations remain unchanged.

## November 17 Book-to-Skill addition

Installed the reviewed personal Codex adaptation of
`virgiliojr94/book-to-skill@e7bb659d3261491c8b28793dcb9102fa64a46c22`
under `$HOME/.agents/skills/book-to-skill`. All 26 deployed files matched the
maintained working-tree source. A non-discoverable candidate copy was verified
and returned to its absent baseline; 104 protected existing personal/system
skill and configuration files remained unchanged.

Fresh Codex CLI 0.169.0 app-server discovery found one enabled entry with no load
errors from both the development workspace and owning repository. No model
request ran. Thirteen synthetic runtime tests passed, including actual PDF and
DOCX conversion through the required Headroom MarkItDown reader, EPUB ordering,
rejected incomplete extraction, source hashes, and scanner/validator failures.

See [maintenance and overlap](book-to-skill.md),
[installation](../evals/book-to-skill/installation.json), and
[qualification limits](../evals/book-to-skill/qualification.md). Conversion-mode
guidance received author review; independent model comparisons, automatic routing,
IDE/native Windows discovery, and actual Calibre conversion remain unqualified.
These observations do not revise the older inventories above.

### Book-to-Skill PDF/EPUB follow-up

The user subsequently restored PDF book-type selection and requested MarkItDown
as an additional PDF option. Automatic extraction now asks technical/text-heavy
unless supplied: Docling first for technical PDFs, or pdftotext → pypdf →
pdfminer.six for prose. Office still requires MarkItDown. EPUB prefers EbookLib
with BeautifulSoup, then stdlib. Scanned-PDF preflight samples up to five pages
when a text probe is available, stops on empty samples, and offers separately run
`ocrmypdf input.pdf output.pdf` without executing OCR.

The latest [qualification](../evals/book-to-skill/qualification.md) separates real
pypdf, PDFMiner, EbookLib/BeautifulSoup, and MarkItDown checks from mocked
Poppler/Docling dispatch. Temporary test dependencies do not provision the normal
skill interpreter. [Installation](../evals/book-to-skill/installation.json)
records the replacement bundle, backup/rollback rehearsal, and current hashes.

## December 14 Clear Writing update

Only `references/patterns.md` changed in the installed bundle. The
[portability test](../skills/clear-writing/references/patterns.md#portability-test)
helps distinguish generic claims from useful standard language. The
[evaluation record](../evals/clear-writing/README.md#december-14-portability-check)
covers the new clean detection case and two existing cases.

The prior ten files matched the manifest and their private backup. The file
rollback rehearsal passed. The first installation check counted a staging
file inside the destination and stopped before replacement. After staging
outside discovery and rechecking both copies, the reference was replaced
atomically. All ten installed hashes match the reviewed source.

Fresh Ubuntu/WSL Codex CLI 0.177.4 discovery found one enabled Clear Writing
entry and no load errors before and after installation. The November routing
results remain historical. IDE and native Windows discovery were not tested.

## December 14 Codebase Memory update

The personal skill now follows 0.13.0. The [change result](../changes/2026-12-14-codebase-memory/RESULT.md)
links the [qualification record](../evals/codebase-memory/qualification.json)
to the [installed hashes and backup](current-installation.json). The isolated
parent session tracked a child repository through a rename and restoration.
Check each actual project's watch state separately. Fresh CLI discovery found
one enabled entry without load errors.

## Version-qualified runtime checks

| Component | Current version | Evidence |
| --- | --- | --- |
| LikeC4 CLI | 1.61.1 (December 14), CI pin 1.59.1 | Repository validation passed for 16 model files; current parser and computed-membership fixtures are retained separately |
| Playwright CLI | 0.1.26 with Playwright/Core 1.66.0-alpha-2026-12-10 | All 12 [lifecycle checks](../evals/playwright-cli/README.md) passed with Chromium 1259 / 160.0.8195.19 |
| Mermaid CLI | 12.0.0; Puppeteer 25.12.0 | Default validation and SVG, PNG and PDF exports passed using chrome-headless-shell 154.0.8037.57 |

The [LikeC4 review](../evals/likec4-dsl/README.md) records 40 public cases,
32 parser checks and 14 semantic checks. See the [runtime qualification](../evals/current/tool-qualification.json),
[LikeC4 parser cases](../evals/current/likec4-parser.json),
[computed semantics](../evals/current/likec4-semantics.json), and
[Playwright results](../evals/current/playwright.json). The Playwright report
binds results to the current harness hash. Its synthetic external browser uses
`--password-store=basic` with a disposable profile, avoiding a desktop-keyring
setup prompt; it does not qualify real credential storage.

## Reusable evaluations and retained issues

Keep [Clear Writing cases](../evals/clear-writing/cases.json), LikeC4 parser and
semantic scripts, and the Playwright lifecycle harness. The Clear Writing cases
include missing completion status, supported by
[one inconsistent behavioral finding](https://github.com/Racerx323/personal-codex-skills/blob/20d6a401f91268aadda93b6dd0a3a206fe94e428/evals/issues/clear-writing/unsupported-completion.json).
It does not establish a deterministic skill defect.

Historical evidence remains for that behavioral issue and
[the plugin-creator cache conflict](plugin-creator-cache-refresh.md).
The former LikeC4 recursive-selector contradiction is corrected in the current
references and covered by computed-membership tests; its old finding is removed.
Current source hashes and private rollback metadata are maintained separately
from obsolete installation reports.

## Project cleanup audit

The local Ubuntu installation matched the two files in the reviewed source
bundle. Fresh CLI discovery listed the personal skill once, enabled, with
zero load errors. See the [operator guide](project-cleanup-audit.md) and
[qualification cases](../evals/project-cleanup-audit/qualification.md).

## December 14 Book-to-Skill reader migration

The standalone [project wrapper](book-to-skill.md) replaces the November
Headroom reader. Run from the owning project. DOCX, PPTX, XLS and XLSX
require the wrapper. PDF users can select it explicitly. Legacy DOC and
PPT require converted copies. See the [runtime checks](../evals/book-to-skill/qualification.md)
and [installation manifest](../evals/book-to-skill/installation.json).

## December 15 Change Control update

The [current manifest](current-installation.json) supersedes the November 9
hashes for Change Control. All four installed files matched source. Fresh
Codex app-server discovery found one enabled entry and no load errors in
the workspace and skill repository. See the [review](../evals/change-control/qualification.md#deployment-fixture-review).

The subsequent [handoff update](../evals/change-control/qualification.md#handoff-and-evidence-review)
replaced all four files after a verified backup. The manifest now identifies
that installation. Workspace routing stayed unchanged.

## December 15 fresh installation review

The [manifest](current-installation.json) records verified backups and matching
source and installed hashes for Change Control and Project Cleanup Audit.
Fresh Codex discovery in the workspace and skill repository found one enabled
entry per skill with no load errors. The workspace rule covers routine fixes
as well as tracked work. No live deployment was part of qualification.

## December 15 failure handling update

Both personal skills matched their maintained sources after installation.
The manifest records the verified pre-update backup. Fresh workspace and
repository discovery each found both skills enabled without load errors.
The [decision guide](change-control.md#failure-handling) covers new projects
and fleet services. Deployment behavior remains untested.

## December 15 global methodology

The [global installation](engineering-methodology.md) supersedes earlier
workspace routing observations for Clear Writing and Change Control.
Historical skill snapshots retain their original hashes. See the
[discovery results](../changes/2026-12-15-engineering-methodology/RESULT.md).

## December 15 semantic instruction review

The installed cleanup skill matched both maintained files after a verified
backup. See the [observed precedence decisions](../evals/project-cleanup-audit/qualification.md#semantic-precedence).

## December 15 Code Registry review

The first WSL installation matched all five maintained files. Fresh
Codex discovery from the skill repository returned one enabled entry
without load errors. See the [guide](code-registry-review.md) and
[qualification limits](../changes/2026-12-15-code-registry-review/RESULT.md).

The component intake update retained the previous verified bundle outside
discovery. The installed utility processed both pilot vaults. See the
[categorized intake](../changes/2026-12-15-code-registry-review/RESULT.md#categorized-intake).

## December 16 supervision update

The [manifest](current-installation.json) records the verified Change Control
backup and four matching installed files. Fresh workspace and repository
discovery found one enabled entry and no load errors. See the
[qualification record](../changes/2026-12-15-engineering-methodology/RESULT.md#ac-014-installation-and-handoff).

## December 16 proportional verification

Change Control and Project Cleanup Audit use the
[global rule](../templates/engineering-methodology.md#proportional-verification).
The [manifest](current-installation.json) records verified backups and
matching local bundles. See [qualification](../changes/2026-12-15-engineering-methodology/RESULT.md#proportional-verification-skill-update)
for discovery and review limits.

## December 19 project ownership

The change-control and project-cleanup-audit bundles match the installed
copies. Backups were verified before installation. See the [focused
assessment](../evals/engineering-methodology/qualification.md#independent-deliverables).
Earlier installation snapshots describe their respective revisions.

## December 19 ledger and reader guidance

Verified private backups, installed policy and skill bundles, workspace
verification instructions and recovery snapshots. See the [focused trials](../evals/engineering-methodology/qualification.md#ledger-and-visual-guidance).

## December 19 decision guidance

The [current installation](current-installation.json) includes the AC-016
change-control and cleanup audit bundles. The global template and workspace
guidance match private recovery snapshots. All 19 discovery contexts passed.
See [incident decisions](../evals/engineering-methodology/qualification.md#incident-decisions)
for the independent trial, scoring correction and limits.

## December 19 intake and lifecycle

The [installed bundles](current-installation.json) include project intake,
custody and retirement. Private backups and recovery snapshots were verified.
All 19 instruction contexts passed. See [work intake](../evals/engineering-methodology/qualification.md#work-intake)
for scope and the scoring correction.

## December 19 approval replies

The [installed Change Control bundle](current-installation.json) and
global instructions include approval wording and timed handoffs.
[W-036](../changes/2026-12-15-engineering-methodology/RESULT.md#ac-017-approval-replies)
verified discovery in Skills and Monitoring.

## December 19 timed handoffs

[W-037](../changes/2026-12-15-engineering-methodology/RESULT.md#ac-018-timed-handoffs)
updates the global policy, change-control templates and cleanup review.
Standing authority applies only to eligible engineering reminders.

## December 20 finding reconciliation

[W-047](../changes/2026-12-15-engineering-methodology/RESULT.md#w-047-qualification)
installed the global reconciliation rule and updated the Change Control
bundle. Use the [owner review](change-control.md#findings-in-tracked-work)
alongside the existing portfolio reader.

## December 21 proportional acceptance

[W-050](../changes/2026-12-15-engineering-methodology/RESULT.md#ac-024-proportional-acceptance)
updated the global rule, Change Control skill and plan template. Use the
[current manifest](current-installation.json) for installed identities.

## December 25 Code Registry manual sync

The installed skill matches the [review guide](code-registry-review.md#manual-sync).
All five files and the rollback copy verified. Fresh Codex discovery
returned one enabled entry with no load errors.

The December 25 provider notices clarified when the clock starts.
The corrected skill and its rollback copy passed five-file verification.

## December 28 Performance Review installation

The [first installation](performance-review.md) matched both source files.
Fresh local Codex 0.180.0 discovery returned one enabled entry and zero load
errors in the workspace and the private project. The [author review](../evals/performance-review/review.md)
covers goal creation, progress, annual attribution and advancement questions.
Automatic selection and independent model behavior remain untested.

## December 28 career guidance update

The three-file [career update](../changes/2026-12-28-performance-review/RESULT.md)
replaced the first installation. Fresh Codex 0.180.0 discovery found the
revised description and one enabled entry without load errors in both
workspace and project. Selection policy remains implicit. The independent
[synthetic assessment](../evals/performance-review/career.md) used explicit
invocation. Automatic routing remains untested.

## December 28 editorial update

Performance Review now calls for Clear Writing during drafting and editing.
The [editorial evaluation](../evals/performance-review/editorial.md) exercised
a constrained goal and separate advancement judgment. Fresh local discovery
found both skills enabled once per tested directory with no load errors.

## December 28 employee feedback update

The four-file bundle supports giving, requesting and interpreting feedback.
[Independent cases](../evals/performance-review/feedback.md) used explicit
invocation. Local Codex 0.180.0 discovery verified the new description
and one enabled entry per skill in the workspace and private project.

## December 28 framework update

The [cross-mode test](../evals/performance-review/framework.md) covers
behavior evidence across feedback, goals and promotion. Local discovery
confirmed the enabled entry in both directories. Automatic routing untested.

## December 28 continuous feedback

[Installation and validation](../changes/2026-12-28-performance-review/RESULT.md#continuous-feedback)
cover role-specific interviews, shared credit, recognition, review and
follow-up. The four-file skill uses local project form checks where supplied.
