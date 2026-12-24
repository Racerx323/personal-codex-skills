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
