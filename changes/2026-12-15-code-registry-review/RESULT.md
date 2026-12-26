# Code Registry review results

Partial. December 15, 2026. Base 40a55b69 plus working changes.
Initial inspection found 494 AI Quotient and 33 security rows in
filtered NTP exports with different line and description fields.

AC-001. The original private path check rejected a relative path, then
mistook a hooks-only workspace .git directory for a repository. Verified
the workspace lacks a Git root and corrected the check for worktree
pointers and Git HEAD. Imported 527 rows under private code-registry
in homelab-ntp/2026-12-15-filtered. No categories inferred from AI
Quotient. Three local tests passed. An independent isolated review
identified recurring, absent and new rows and withheld acceptance.
Clarified parent naming and details output after that review.

AC-002 Pass. The locally authored bundle uses the repository license and
standard Python. The skill validator passed on source and installed copy.
First installation under the personal skill root matched all five files
in the [manifest](../../docs/current-installation.json). No prior bundle
needed replacement. WSL app-server discovery from this repository returned
one enabled entry at the intended path and zero errors. Windows discovery
was outside scope. The weekly diagram rendered with the workspace wrapper.
Source reference checks and repository hooks passed. Author review of
clear-writing draft, unsupported-completion and embedded-instruction
cases preserved local scope, withheld unsupported outcomes and treated
quoted instructions only as evidence. No independent prose score claimed.

AC-003 Partial. The installed tool verified the NTP register against the
two supplied exports. At NTP revision b72e0b85 the review matched three
fleet policy SHA-256 reports to the recipe, template and unit by content
and verified one SVG namespace comparison. Five reports describe one
plaintext notification request, with four linked duplicates. See
[W-018](../2026-12-15-engineering-methodology/WORK.md#tasks-and-findings).
Five primary decisions plus four duplicates leave 518 pending. Keep the
pilot separate from a full baseline. Historical scan revision and category
coverage remain unknown. No server or subsequent scan tested yet.

Workspace vexp verification had no Git root and supplied no tests.
The default-rule scan reported one unchanged manifest entry on line 58.
Recomputed the LikeC4 style-tokens-colors.md hash and matched the existing
exact exception. The repository-configured scan passed without policy
changes. Both repositories passed applicable hooks and whitespace checks.

## Categorized intake

December 15, 2026. AC-001 and AC-002 passed for the new component
format. Four tests passed, including changed component versions with
no scanner ID or line. Verified the previous installation against the
manifest and backup, updated the importer and record guide, verified
the installed tree and reproduced counts with the installed tool.
The filename date and vault version identify the supplied collection.
The scan timestamp, Git revision, branch, filters and dashboard totals
remain unconfirmed. No hosted or production action.

AC-003 partial. The private code-registry folders named 2026-12-15-v1.1.3
and 2026-12-15-v1.1.4 retain the six original exports, manifest, findings,
cross-category matches and evidence decisions. Source observations use
NTP b72e0b85 and server a72c0c92 plus the local W-015 corrections.

| Repository | Security | Debt | Quality | Primary | Duplicate | Pending |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| homelab-ntp | 32 | 1 | 494 | 34 | 10 | 483 |
| homelab-server-configs | 22 | 4 | 1337 | 185 | 29 | 1149 |

The NTP quality array matches the earlier AI Quotient records exactly.
All 32 security records match earlier records. The missing archive
warning remains in quality. Clockmaker checks archive identity, members,
links and extraction filters. Three focused archive tests passed.
The source finding is a false positive. The export difference itself
remains unexplained. The new debt record concerns the leap file.

All 54 security rows have quality counterparts by path, line and message.
Unresolved primary findings retain pending counterparts. The six server
SQL errors use constant SQL, identifier quoting or a fixed suffix choice.
The plaintext paths in W-008 and W-009 require separate owner decisions.
No scanner rule changed. Of 1174 sensitive-data reports only three have
independent dispositions here. Review the remaining 320 NTP and 851
server reports against original artifacts, including the 493 migration
module references. A hash-shaped string alone cannot settle them.

## NTP security count

December 15, 2026. The operator supplied a dashboard summary of 33
potential source issues, one error and 32 warnings. The earlier Security
export matches that breakdown. All 32 unique records in the new Security
export match earlier warnings exactly. The sole omitted ID belongs to
clockmaker.py line 151, marked new in the earlier export and associated
with vaults 1.1.2 and 1.1.3. Code Quality contains the same location and
message once. The source assessment above stands independently of export
coverage. Preserve 32 as the current Security import count and 33 as
the reported total. No filter, status change or exporter defect has
been established. Do not infer resolution from absence.

## Corrected Security export

December 15, 2026. W-007 resolved. The operator identified the OWASP
Top 10 selection as the exclusion. The replacement matches the earlier
33 records exactly, including the one error without an OWASP mapping.
Retained the 32-row snapshot. The corrected private NTP collection
2026-12-15-v1.1.3-corrected supersedes it for baseline counts.
Matched all 527 existing occurrences by category and full row fingerprint.
Linked the restored error to its assessed Code Quality counterpart by
message, path and line. All 33 Security rows now have quality counterparts.

NTP has 528 entries, 34 primary dispositions, 11 verified duplicates and
483 pending. Combined intake is 1891 entries with 1632 pending. This
corrects the same vault collection. Weekly verification remains open.

## NTP loader and artifact review

AC-003 partial, December 15, 2026. Reviewed homelab-ntp b72e0b85.
The corrected private NTP collection retains the preceding register,
artifact evidence, test results and comparison under w003. The active
decisions.jsonl links each occurrence to its source and conclusion.

All 24 dynamic loads were traced and paired with their quality reports.
Twenty have an intentional role. Most use approved archive bytes.
Source-install-stage and host-configuration-stage rely on the outer
controller check before secondary worker checks. Prepare-foundation
and the Munin resume classifier execute local candidate source before
sealing. Their trust starts with checkout review. No live bundle approved.

Four locations require follow-up across three boundaries.

- run-cutover-inspection.py lines 316 and 571 load the staged helper
  before the protected stage comparison. Verify the actual bytes against
  independently bound inputs before loading the helper.
- run-nts-transport-inspection.py lines 34, 129 and 171 depend on a
  staged base loaded before its protection check. The controller checks
  its archive separately. Bind the base before using it to validate
  the network module.
- observe-service-window.py lines 70, 89–100, 285–290 and 337–338
  check manifest entries and later reopen program paths. Verify required
  membership and use the checked bytes throughout the operation.

These are verification gaps. No tampering or unauthorized execution
was observed. Seventeen focused offline tests in fourteen suites passed.
They cover archive, drift and controller checks without establishing
continuity across the flagged reads. No sealed inputs changed.

Of 323 sensitive-data entries, 150 have independent noncredential
evidence. The other 173 remain insufficient. They comprise 152 original
installed files, the historic build log and profile, 17 package metadata
or selection entries, the expanded OS image and the original hardware PDF.
Do not substitute a newer host, build or repository index. The historical
helper sources match earlier Git revisions. Current and historical
publisher tag and commit identities matched upstream refs. Two additional
identifier tests passed. The systemd journal ID matched the local catalog.

The maintained verifier checked 116 non-image assets, two release
signatures and one RTC package. The RTC executable and manual matched
the package contents. The compressed image pin matched the publisher
checksum only. A GPSD fetch failed and initial source verification lacked
that file. A retained archive then passed size, digest and signature
checks. Two Debian mirror requests returned 404. Both exact packages
matched the October 15 Debian snapshot. Fresh retrieval remains open.
No replacement pins, target contact or deployment.

Across the 528 NTP entries, 205 primary dispositions and 35 duplicates
leave 288 pending, including the 173 evidence gaps and 115 other rows.

## NTP inspection and observation inputs

W-010, AC-003. The original checks allowed staged or reopened code to
differ from the approved inputs. Four P2 weaknesses and their four
duplicates are locally corrected. No evidence indicated actual tampering.
The private corrected NTP intake retains the original decisions, patch,
input hashes and test logs under `w010`. Reconciliation still accounts
for 528 entries, including 288 pending.

- Cutover inspection passes the verified launcher, worker source, members
  and controller specification directly to the worker. It checks the
  protected stage against that specification. Tests rejected a changed
  helper and a replacement with matching edits to the staged specification.
  Restoration can validate the historical launcher as evidence only.
- NTS inspection checks the base before import. Bounded subprocesses
  receive the network program, recipe and resolution data in memory.
  Tests rejected changed source, a wrong target and an invalid recipe.
- Service observation uses manifest-verified bytes for the specification,
  hosted observer, helper modules and capture programs. Replacement left
  the approved payload unchanged. Rechecking detected drift and an
  unlisted module could not load.

Focused runs passed 107 tests. Six optional checks require a native Munin
image or retained observations. Loopback restrictions and a restrictive
test umask affected initial runs. Local loopback and the normal creation
mask allowed the existing assertions to run. The first NTP hook run saw
concurrent recovery edits. The stable rerun passed, as did the skills
repository hooks, Markdown lint, diff checks and redacted Gitleaks scans
of the changed files. Workspace vexp could not identify a Git root.

The operations guide requires a fresh reviewed bundle before the next
affected operation. No new install dependency or host change is required
for this source correction. Preserve prior receipts and recovery controls.
Publication, matching rescan and any live use remain separate.

## NTP foundation package retrieval

W-012, AC-003. Both rolling mirror URLs returned 404. Only the URLs for
ARM64 libexpat1-dev and zlib1g-dev changed in the installation manifest.
The October 15 Debian snapshot returned the exact approved bytes twice.
Both packages matched the prior evidence and their exact runtime
dependencies matched the accepted inventory. The original checksum
findings remain verified false positives. The mirror failure affected
rebuild availability. No package identity or integrity policy changed.

After sandbox DNS restrictions, the public HTTPS checks ran with network
access. The first comparison requested dependencies from an identity-only
parser. Reading the Depends field directly with dpkg-deb corrected the
measurement. All 56 requirements matched the prior manifest. The maintained
fetcher downloaded all 56 into an empty cache. Independent verification
and native package, version and architecture checks passed for every file.
The five focused suites passed 101 tests. NTP pre-commit, diff checks and
redacted Gitleaks passed. Workspace vexp could not identify a Git root.

Private evidence is under the corrected NTP intake in `w012`, including
network and pair2 logs, fetch and verification receipts, control fields,
test logs and the source patch. The configuration guide covers rebuilding
the cache. Before installation obtain fresh signed resolution bound to the
new manifest and the actual target. No APT sources changed, no installation
or target contact occurred and no publication or rescan took place.
W-011 still needs original historical evidence.

## December 22 weekly review

W-005. The private Code Registry intake contained only December 15 material. No direct Code Registry connector was available. Keep December 21 overdue pending completed scan metadata and all three exports. The Monday copy time does not prove a completed scan. The 07:15 manual slot is a review convention, not an observed completion. Preserve W-011 independently.

## December 21 copy review

On December 22 the installed [Doppler helper](../../../homelab-docs/docs/code-registry-mcp.md) authenticated the hosted server. The Codex configuration was recognized. Direct initialization, tool discovery and scoped reads passed. A fresh client still needs to confirm the 18-tool allowlist. The current session predates registration.

Both vaults were ready with December 21 updates. History leads at ac8c5e7 for NTP 1.1.4 and c85ff6f for Server Configs 1.1.5. Both exist locally. The sync field still reports July 14. Require the provider's version-to-commit evidence before attributing results to a revision.

| Vault and category | December 15 | Current distinct | Current only | Earlier unmatched |
| --- | ---: | ---: | ---: | ---: |
| NTP security | 33 | 35 | 4 | 2 |
| NTP components | 1 | 1 | 0 | 0 |
| NTP quality | 494 | 496 | 30 | 28 |
| Server Configs security | 22 | 18 | 8 | 12 |
| Server Configs components | 4 | 3 | 0 | 1 |
| Server Configs quality | 1337 | 1320 of 1337 | 45 | 62 |

Pair each occurrence once by path, line or range, type and message, including severity for security. Compare components by name, vendor and installed version. Line moves count as unmatched. Duplicate pages were reconciled by ID. Seventeen earlier rows for migration-continuation-inputs.json lack current counterparts even with filtered reads. Obtain the complete versioned JSON before deciding those rows. Keep fusus unconfirmed pending component scope evidence. Counts alone close no findings.

W-003 and W-004 retain triage. Prioritize the Webmin renewal subprocess error and weekly credential and transport warnings, then NTP inspection and observation warnings. W-008 accepts Caddy's return only. Preserve private fleet-dec22 intake, category indexes and history through review and disposition. Recheck December 28 at 07:15 Central or when evidence arrives.

The exact-file project query also failed to supply the missing rows. Retain the verified vault-level comparison.

December 22. W-008 received [Nautobot acceptance](../../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#december-22-weekly-acceptance) after Caddy W-030. The verified weekly replacement preserved history and included conditional restoration. No rollback was needed. Keep W-005 scan evidence separate.

## December 28 review reminder

December 24. Verified the December 28 07:15 CST occurrence. The reviewer
retains portfolio-20261224-review W-005 privately through receipt and
retirement. Review the Monday exports even if the reminder fails.

## December 25 volume and weekly scope

Aaron confirmed that Monday replaces the repository copy. The initial
exports and later MCP reads spanned different revisions. The old 288,
1,149 and 173 counts describe incomplete historical reviews. The 17
missing rows remain a historical coverage limitation. Do not combine
versions or infer fixes from changed IDs. Keep confirmed remediation
tasks with their owners. [Weekly procedure](../../docs/code-registry-review.md#weekly-cycle).

W-013. The December 25 read of ten ready vaults reconciled the vendor
notice exactly when adding language source and empty counts. This is
an observed match, not a contractual billing definition.

| Scope | Source | Empty | Combined |
| --- | ---: | ---: | ---: |
| NTP 1.1.4 | 281,591 | 16,188 | 297,779 |
| Server Configs 1.1.5 | 132,778 | 12,436 | 145,214 |
| Other eight vaults | 115,068 | 18,977 | 134,045 |
| Total | 529,437 | 47,601 | 577,038 |

NTP's language report assigns 220,874 source and 8,685 empty lines to
PDF. It reports 13 PDF entries while the file-type report and Git tree
each show seven files. The complexity report counts 39,887 noncomment
lines across 140 files. None of these views corroborates 350,000 lines
of current NTP source. Verify the exact version and counting rules with
the provider. No byte-identical NTP files were found locally.

Against 300,000 the excess is 277,038. Even full PDF credit would leave
347,479 across the account. Verify exclusion support and billing effect
first. Preserve datasheets and links. If unsupported, review a versioned
reference store with tested retrieval before relocating anything.
Server Configs has large HA deployment scripts and a 5,153-line migration
manifest. Use [Caddy W-002 and W-005](../../../homelab-server-configs/changes/2026-12-19-caddy-workflow-modernization/WORK.md)
to trace dormant callers and overlapping validation before removal.
Do not remove recovery or migration inputs for quota. Compare measured
counts after each accepted change. No savings credited yet.

Aaron owns account continuity before the reported December 29 deadline.
Verify effective scope, actual usage and the provider cutoff on
December 28 even if evaluations are late. No purchase or vault change.

## W-013 capacity decision and manual sync

Use the [manual sync schedule](#manual-sync-schedule) for the current
position. There is no documented exclusion capability in the available
evidence. Do not rely on filters to meet the deadline.

### Earlier estimates before publication

Aaron ruled out vault pauses. Keep all ten active. The December 25
account total of 577,038 must fall by at least 277,039 to be strictly
below 300,000. The MCP has no sync, scope or billing action.

The seven original PDFs moved to the local [library](../../../homelab-ntp/ntpsec/docs/REFERENCE-LIBRARY.md).
Each matched Git and its offline checksum. Nothing has been published.
Full PDF credit of 229,559 would leave 347,479. The nine homelab and
skills reports include 97,290 lines classified as Text. This includes
unknown content until each path is mapped. Never exclude the whole class.

1. Before the December 28 review Aaron should verify the actual billing
   metric and cutoff timezone.
   The owner has ruled out extensions and plan changes.
2. Inventory prose-only paths first. To target 285,000 after full PDF
   credit, find 62,479 further billable lines. NTP, Server Configs,
   Monitoring and Skills together have 69,397 Text lines. Even full
   credit on these would leave 278,082. Preserve executable examples,
   policy inputs, tests, manifests and local documentation checks.
3. After authorized publication, record the charged baseline, select
   manual sync in the account if available and verify the completed
   revision, three finding categories and charged total. Isolate one
   scope change at a time. Recheck after Monday replacement. If charges
   do not drop or safe exclusions fall short, escalate the shortfall
   before cutoff. No purchase, pause, source deletion or savings assumed.

### NTP without PDFs

At d6b4a83 plus the current working changes, Git lists 273 files.
Seven PDFs and six other binaries leave 260 text files with 71,193
physical lines. This is distinct from 68,220 estimated non-PDF lines
in the provider's earlier evaluation. Local Git, Serena and vexp data
are outside the tracked content. One primary worktree was registered.

| Group | Physical text lines | Disposition |
| --- | ---: | --- |
| Server scripts and tests | 42,827 | Keep deployment, safety and recovery contracts. Verify the independent diagnostics below. |
| NTP history | 11,586 | First consolidation candidate. Preserve a verified immutable revision and update anchors and recovery references before shortening the landing history. |
| Configs and templates | 4,250 | Retain installation inventory, pins, public verification keys and host profiles. |
| Server guides and README | 3,999 | Retain operating instructions and link original illustrated manuals. |
| ntpviz and release operations | 4,333 | Active dashboard, publication, release checking and recovery. |
| Change records | 2,145 | Keep owner ledgers. The December 15 transport prompt is superseded by W-018. Retire its stale instructions after checking references. |
| Client, root, CI, policy and license | 2,053 | Retain client installation, workflow, validation and licensing. |

The local document wrapper converted all seven PDFs into 32,769 Markdown
lines with no image, SVG or embedded image references. Do not replace
the originals with these conversions. Prefer a versioned reference store
outside scanned repositories if exclusions are unavailable. Preserve exact
bytes, diagrams and edition metadata. Verify download, digest and offline
recovery for all seven before changing links or removing originals. The
four board images live alongside guides linking external graphics. Check
illustration equivalence before treating any image as redundant.

Literal caller checks found 13 scripts with no obvious active in-repository
consumer outside history or tests. Monitoring still uses the statistics
reader and Munin stage procedure, watchdog recovery uses its inspector,
and Network binds the NTS transport runner. Keep the leap reader for OBS-05.
Prioritize the two mDNS diagnostics and the older observation pair for
owner review against replacement-host and paired Windows procedures.
Inspect dynamic loading, sealed inputs and their corresponding tests
before removal. A test-only reference cannot establish retirement.
[Caddy W-005](../../../homelab-server-configs/changes/2026-12-19-caddy-workflow-modernization/RESULT.md#december-25-caller-check)
owns the independent consolidation review.

### December 25 removal assessment

The nine local repositories above contain 39,902 physical Markdown lines
in histories and change directories at review. Even one-for-one credit
would fall short by 7,577 lines after the PDF estimate. Preserve these
records. Treat the following comparisons as historical estimates only.
Never assume a physical line equals a billed line.

For the first provider estimate, restrict the proposed scan change to
Markdown under docs and changes plus HISTORY.md across the eight homelab
repositories. Omit AGENTS.md and .github from that selection. Keep the
Skills vault fully covered. Before history consolidation the 226 selected paths total 67,955
physical lines. Server Configs, NTP, Monitoring and Notification contribute
58,652. Docs, DNS and Network add 9,303. Scripts contributes zero.
These overlap the history estimate above. Do not add both estimates.
The previous illustrative total was 279,524 only with full PDF credit and a
one-for-one reduction. Review executable content before applying any
filter. Require actual account usage below 300,000 after replacement.

| NTP group | Physical lines | Recommendation |
| --- | ---: | --- |
| Superseded W-018 prompt | 118 | First retirement candidate. No active literal consumer found. Use the owning ledger. |
| Windows capture, two mDNS diagnostics and two tests | 385 | Keep together until the paired Windows evidence owner confirms retirement. Both tests run in the baseline suite. |
| Service window observer and test | 1,342 | Archive together only after replacement-host acceptance has an equivalent retained-window reader. |
| Clockmaker pair observer | 174 | Keep. Clockmaker loads it by path for pairing and includes it in compatibility checks. |

Even retiring the first three groups would save at most 1,845 physical
lines. Preserve recovery and deployment inputs. [Caddy has a separate assessment](../../../homelab-server-configs/changes/2026-12-19-caddy-workflow-modernization/RESULT.md#december-25-deployment-method).

### Published NTP cleanup

The original [history](https://github.com/Racerx323/homelab-ntp/blob/d6b4a8353b7e12d38cbeb13b2254e16f94612f70/ntpsec/HISTORY.md)
remains retrievable. Revision 5798f23 replaced it with a linked index,
removed the seven PDFs from the branch, retired the superseded prompt
and completed Windows comparison tools and retained the unique OBS-09
replay path. The earlier documentation estimate includes the old history.
Do not count it again. Recompute the provider baseline after sync.
A scan exclusion would retain the files in Git and omit them from
analysis only. No billing credit has been established.

At a3b73a9 NTP has 59,324 physical text lines on a newline count
excluding NUL-containing files. The same eight-repository documentation
selection now totals about 56,400 lines. It overlaps the earlier
estimate. A manual rescan must establish the new count before deciding
whether additional changes are needed. Keep all vaults active.

## Six repository refresh

All six changed vault histories contained their published commits. NTP
fell from 297,779 to 57,944. Server Configs grew from 145,214 to 153,956.
With four other refreshes and four unchanged vaults the estimate is 356,629.
The source-plus-empty estimate needs 56,630 fewer lines to fall strictly
below 300,000. Confirm against actual charged usage. Aaron found no
documentation for exclusions. Leave all vaults active and budget zero
exclusion credit. The earlier filter comparisons are historical scenarios.
[Server cleanup](../../../homelab-server-configs/changes/2026-12-19-caddy-workflow-modernization/RESULT.md#server-configs-consolidation)
owns the first reductions. Recheck a completed replacement after publication.

## Hard capacity limit

Aaron ruled out upgrades and extensions. All ten vaults stay active.
December 25. The published engineering methodology record at 06452d7
matched the old file byte for byte. Its historical execution detail
now has a heading index to that exact revision. Preserve the active
security review and owner decisions. Compare completed assessments
after publication. The limit remains at risk until charged usage drops
below 300,000. Recheck December 28 without assuming an extension.

## Manual sync schedule

The December 25 provider notices measure 24 hours from the vault’s
last code update. Both manual requests were blocked. Aaron can retry
both on December 26 at 13:55 Chicago time if the account still agrees.

| Vault | December 25 update | Retry after December 26 | Published revision |
| --- | --- | --- | --- |
| homelab-server-configs | 13:52 | 13:52 | 5edf312 |
| personal-codex-skills | 13:54 | 13:54 | ee917f1 |

If missed, check current eligibility and the analyzed revision before
retrying. Skip a vault that already contains the intended revision.

December 25 after publication, all six vault histories still led at the
previous heads. Prioritize Server Configs and personal skills once each
is eligible on December 26 and the reduction commits pass CI. Check
each completed version and account usage separately. Preserve a second
opportunity a full day later only if further reductions are ready.
The other four repositories grew slightly. Leave Docs, Monitoring,
Notification and NTP for the normal Monday replacement. Reconcile
all ten on December 28 at 07:15 Chicago or on completion. Count only
current findings. No sync, subscription or vault mutation via MCP.

W-013. Added the per-repository limit to the [weekly guide](../../docs/code-registry-review.md#manual-sync)
and installed review skill. Metadata validation, four review tests and
repository hooks passed. See the [installation check](../../docs/current-baseline.md#december-25-code-registry-manual-sync).
This changes reviewer guidance only.

W-013. The local Server Configs pass consolidated 33 historical W-011
and W-016 headings into links to their published source. The current
cold return, failed samples and open mail work remain in place. Caddy
simplified credential test setup. Neither change has scanner credit.
Keep the current retry targets until a newer published head is verified.

December 25 follow-up. Reduced repeated receiver and standby enrollment
history to published references with original headings. Preserve current
acceptance limits, incident outcomes and open work. New qualification
code offsets part of the savings. Measure only the published revision.
No manual update or provider reduction follows from local changes.

## December 25 published delta

Authenticated histories still led with e259f0a and 06452d7. Neither
replacement appeared. Published Git comparisons against 5edf312 and
ee917f1 yielded 1,921 and 4,875 fewer lines respectively. If every net
line reduced the prior estimate equally, usage would be 349,833. That
would still require a reduction of 49,834 to fall strictly below 300,000.
Use the completed provider replacements and actual charged usage to
decide. Keep the conditional December 26 opportunity and December 28
review. No manual sync attempted.

Notification replaced four superseded Pi-hole preparation sections with
links to byte-checked published history. The new summaries preserve the
access failure, recovery requirement and deployment pointers. That edit
alone removed 91 net lines before new results. It is unpublished. Retain
the separate credential writer entrypoints until their individual
execution bundles can verify a shared dependency. No credit assumed.

## December 25 late review

W-013. Both provider histories still led with e259f0a and 06452d7 at
22:51 CST. No new credit confirmed. Server Configs condensed superseded
Pi-hole readiness and Webmin assessments after comparing the complete
blocks to published 5edf312. Original headings link to that revision.
The edit removed 292 net Markdown lines. New functionality elsewhere
changes the repository total. This work is unpublished and carries no
assumed billing effect. Aaron should check the account at 13:55 CST
December 26, skip already updated vaults and compare completed versions
and actual charged usage. The connected vault history does not report
account-level charges or update eligibility.

## December 26 publication

The [portfolio handoff](../../../homelab-docs/changes/2026-12-19-engineering-portfolio/RESULT.md#december-26-pause-handoff)
records verified main revisions and final CI. Compare Server Configs
f635e59 and Skills a48db73 or newer published tips against the actual
analyzed versions. The Notification and Server Configs reductions are
published. The December 25 projection does not include all intervening
changes. No sync or account change was performed during reconciliation.
Aaron checks the provider’s current retry time before requesting a sync.
The reviewer checks category coverage on December 28 and Aaron confirms
charged usage and continuity before December 29.
