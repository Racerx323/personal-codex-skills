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

Use the [capacity review](#capacity-reduction-review) for the current
position. The [manual sync schedule](#manual-sync-schedule) is historical. There is no documented exclusion capability in the available
evidence. Do not rely on filters to meet the deadline.

### Earlier estimates before publication

The figures below predate the [published NTP cleanup](#published-ntp-cleanup). Retain recovery and migration inputs. No provider exclusion credit is established. Use the [measured volume](#december-28-follow-up).

[Original record](https://github.com/Racerx323/personal-codex-skills/blob/aeb7681c43c27d4174012c554b2827ecc44b72b5/changes/2026-12-15-code-registry-review/RESULT.md#L304-L330)

### NTP without PDFs

[Original record](https://github.com/Racerx323/personal-codex-skills/blob/aeb7681c43c27d4174012c554b2827ecc44b72b5/changes/2026-12-15-code-registry-review/RESULT.md#L331-L368)

### December 25 removal assessment

[Original record](https://github.com/Racerx323/personal-codex-skills/blob/aeb7681c43c27d4174012c554b2827ecc44b72b5/changes/2026-12-15-code-registry-review/RESULT.md#L369-L397)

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

The December 25 attempts were blocked. The December 26 times have
passed. Check current eligibility using the [weekly guide](../../docs/code-registry-review.md#manual-sync).
[Original schedule and validation](https://github.com/Racerx323/personal-codex-skills/blob/aeb7681c43c27d4174012c554b2827ecc44b72b5/changes/2026-12-15-code-registry-review/RESULT.md#manual-sync-schedule).

## December 25 published delta

The [December 28 account measurement](#december-28-follow-up) supersedes both projections. The blocked sync attempts did not establish a new update time.

[Original record](https://github.com/Racerx323/personal-codex-skills/blob/aeb7681c43c27d4174012c554b2827ecc44b72b5/changes/2026-12-15-code-registry-review/RESULT.md#L478-L495)

## December 25 late review

[Original record](https://github.com/Racerx323/personal-codex-skills/blob/aeb7681c43c27d4174012c554b2827ecc44b72b5/changes/2026-12-15-code-registry-review/RESULT.md#L496-L508)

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

## December 28 review handoff

At 16:59 CST local origin/main references for Server Configs (e43d647)
and Skills (aeb7681) descended from the [December 26 revisions](#december-26-publication).
These local references establish neither current remote tips nor provider
analysis. No completed review or billing receipt was recorded. The 07:15
review remains overdue. [W-013 and W-005](WORK.md#next-action) retain the
account and scan checks. No provider operation was performed.

## December 28 follow-up

W-013 failed the strict 300,000 limit. Aaron's volume screen matches
each of the ten active Home Lab vaults. Source 316,612 plus 39,363 blank
lines gives 355,975. A reduction of 55,976 is necessary to reach 299,999.
All ten subscriptions showed active at inspection. December 29 continuity
remains unknown. No manual sync, account change or rescan.

W-005 partial. All ten versions were ready. Compared the first returned
history commit to the full GitHub main ref. Eight matched. Docs main
was d90580b and Skills main aeb7681. History alone does not establish
scan revision. Endpoint totals cannot substitute for three complete
category exports. Do not add overlapping counts or infer a clean scan
from zero. W-005 retains occurrence review. W-013 retains continuity.

| Vault | Version | History | Volume | Code smells | Security endpoint |
| --- | --- | --- | ---: | ---: | ---: |
| frame-and-sample | 1.1.9 | 06c5ab2 | 2245 | 0 | 0 |
| homelab-dns | 1.1.9 | 8e04716 | 14027 | 50 | 0 |
| homelab-docs | 1.1.6 | 9deec0b | 10065 | 0 | 0 |
| homelab-monitoring-observability | 1.1.6 | e601f93 | 50827 | 299 | 28 |
| homelab-network | 1.1.5 | 4ae745d | 17749 | 180 | 7 |
| homelab-notification | 1.2.0 | 571ab89 | 17679 | 63 | 4 |
| homelab-ntp | 1.1.6 | ac3ecb9 | 59998 | 461 | 0 |
| homelab-scripts | 1.1.5 | ae97cb3 | 5228 | 1 | 0 |
| homelab-server-configs | 1.1.7 | e43d647 | 153767 | 1358 | 0 |
| personal-codex-skills | 1.1.4 | 103bda8 | 24390 | 302 | 6 |

## Capacity reduction review

December 28, W-013. [Account volume](#december-28-follow-up) remains
355,975. Keep all ten active. No sync or provider change. The required
reduction is 55,976. Even source alone exceeds the limit by 16,612.

Compared the nine engineering trees at the returned history tips.
Outside .github, skills, templates and files named AGENTS.md, LICENSE.md
or SKILL.md, 366 Markdown files contain 76,239 physical lines. Files
without fenced blocks account for 28,562. Even full credit for that
subset leaves 27,414 more to remove. Fence detection is only a screening
measure. Preserve runbooks, examples, machine inputs and scan coverage.

Indexed 55 historical sections across Monitoring, Notification, Docs
and Skills against published main commits. Verified original headings,
nonoverlapping source ranges and byte identity before replacement.
The Skills main revision already adds 835 net lines beyond the history
tip. No projected credit. Server Configs fell only 189 lines from
153,956 at the earlier refresh to 153,767 now. Preserve accepted
migration manifests, deployment scripts, tests and recovery inputs.

Aaron clarified that remaining over the limit on December 29 freezes
the account, blocking dashboard access and further updates. The exact
cutoff time is unknown. Verify any reduction in the account before the
freeze. No provider exclusion or post-freeze update path is established.

Caddy/tests contains 11,593 physical lines. Even full hypothetical
credit leaves 44,383 lines still to reduce. Preserve the checks. Review
overlap under [Caddy W-005](../../../homelab-server-configs/changes/2026-12-19-caddy-workflow-modernization/WORK.md)
against the failure cases each protects before consolidating.

## December 28 refresh window

W-013 remains P0. The [Monday copy](../../docs/code-registry-review.md#weekly-cycle)
was expected at 07:00 Central. The next is January 4. The 07:15 review
does not establish completion. Aaron confirmed all ten manual syncs
are available. Each vault's 24-hour cooldown starts with its manual
sync. The weekly copy leaves availability unchanged.
The freeze hour and processing time remain unknown.
Aaron kept the inquiry as a draft. No send, sync or publication.

Server Configs retired three superseded Nautobot launchers and playbooks.
The baseline retains rollback. Host-storage owns transport. The 23
contract checks, baseline self-test, network handoff test and Caddy
documentation checks passed. Network retains the consumed route result
and links to the operation. NTP shares inspection verification and
execution across two runners. All 187 inspection tests passed. Existing
sealed inputs stay unchanged. Future inspections require fresh source
binding. Monitoring retains the Parent timing miss and recovery. Notification
retired the completed W-015 prompt. Skills now includes both timings.

## Server Configs lifecycle review

December 28, W-013. Server Configs is 21,253 physical lines smaller
than e43d647, including earlier work. No credit has been measured.
Preserve the ten available syncs for authorized publication. Check each
completed revision and the account total. The December 29 risk remains.

| Owner | Decision and remaining check |
| --- | --- |
| Nautobot | [Roadmap](../../../homelab-server-configs/Nautobot/docs/ROADMAP.md#operational-follow-ups) tracks migration, storage and schema consolidation. Keep fresh installation, capture, restore and independent workload gates. Verify native module labels before the next continuation. |
| Caddy and Keepalived | [W-016](../../../homelab-server-configs/changes/2026-12-19-caddy-workflow-modernization/RESULT.md#december-28-ownership-and-artifact-review) shares ownership measurement. Keep VRRP policy with Keepalived and paired installation proof with W-017. |
| Backblaze and Restic | Retired consumed bootstrap and key paths. Six provider checks passed. Preserve accepted identity, protected rotation, canary and full restore as separate decisions. [Terminal index](../../../homelab-server-configs/backblaze-b2/HISTORY.md). |
| Watchdog and Foundation | [J2 exception](../../../homelab-server-configs/watchdog/HISTORY.md) supersedes old panic requests. Keep readiness, one-use recovery, card restoration, package and commissioning checks separate. |
| Webmin and Apache | Retain direct HTTPS, proxy recovery, renewal and key permissions. Webmin W-015 still requires routed denial, trust and recovery. No release of the .51 hold. |
| msmtp and Needrestart | Keep protected transport selection separate from package reporting and restart policy. Test each caller before consolidating routes. |
| smartmontools, host-storage and inventory | Inventory selects the transport profile. Keep drive monitoring separate from boot and recovery changes. Do not infer other hosts from the pilot. |
| Repository tests and history | Keep shared shell and Ansible checks, active decisions, incident findings and recovery records. Use published history for superseded handoffs. No private evidence or tags retired. |

## December 30 continuity check

W-013. The Home Lab listing returned ten ready vaults, all last updated
December 28. This confirms read access only. The [last volume check](#december-28-follow-up)
still exceeds the limit. No dashboard or provider evidence establishes
current charges, update eligibility or recovery terms. No sync or rescan.

## December 29 continuity check

W-013, 11:06 CST. Code Registry MCP listed Home Lab and all ten vaults.
Each was ready with the same version as the [December 28 comparison](#december-28-follow-up).
The last measured total was 355,975, requiring 55,976 fewer charged lines.
The listing establishes read access only. Dashboard availability, permission
to update, the cutoff and any reduction remain unverified. No send, sync,
rescan, publication or change to the account.

## December 29 Webmin transport review

W-009. The [fleet decision](../../../homelab-server-configs/Webmin/docs/WEBMIN_ARCHITECTURE.md#approved-replacement-ntp-host-exception)
superseded the LAN HTTP exception. [Webmin W-015](../../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#december-25-first-webmin-wildcard-installations)
verified both NTP sign-ins and dual-stack transport on all six installations.
The maintained architecture already requires HTTPS through renewal.
Keep .51 read-only pending routed IPv4 denial. W-005 still needs current
scan evidence. This review closes only the transport exception.

## December 29 individual reconciliation

W-003 through W-005. All ten vaults listed ready. The NTP 1.1.6 and
Server Configs 1.1.7 security endpoints returned zero rows. Their
code smell totals were 461 and 1,358 respectively. The first history
entry in each differed from checkout HEAD. The comparisons below use
the first five returned quality rows per vault and exact matched values.
History is corroboration only. Do not infer clean security scans.

| File and reported lines | Review |
| --- | --- |
| NTP installation-assets.json 20, 522 | Package record digest and asset SHA-256 respectively. Both match the declared integrity fields. |
| NTP accepted-source-release.json 572 | Release SHA-256 matches. No credential in this occurrence. |
| NTP test_nts_transport_inspection.py 146 | Rejected address input in a negative unit test. No production debug action. |
| NTP foundation-resolution-policy.json 8 | HTTP security repository URI confirmed. resolve-trixie-packages.py checks signed InRelease and index checksums. Keep transport review open separately from authenticity. |
| Nautobot authentication-trial-postgresql-result.json 58 | Recorded probe artifact digest. |
| Nautobot administrator-bootstrap.schema.json 246 | Pinned PostgreSQL image ID in a constant. |
| Nautobot migration-continuation-inputs.json 1226, 1259, 1358 | All three are SHA-256 fields in the returned history revision. Identical references now occur at 2106, 2117 and 2150 respectively. Preserve each occurrence. |

Eight integrity identifiers and one negative test require no secret
rotation or suppression on this evidence. W-003 retains the transport
question. W-005 requires complete category exports and exact scan identity.
No waiver, sync, rescan or fresh-install change.

## December 29 metadata trust review

W-003 and W-005. The provider returned comparison reports for NTP 1.1.6
and Server Configs 1.1.7. These establish completion only. Exact scan
revisions and full category exports remain outstanding.

The [resolver](../../../homelab-ntp/ntpsec/scripts/resolve-trixie-packages.py)
uses an isolated authenticated APT refresh, rejects insecure sources,
checks release identity and expiry when supplied, checks indexes against
signed size and digest and requires a trusted package origin. All 19
[resolver tests](../../../homelab-ntp/ntpsec/tests/test_resolve_trixie_packages.py)
passed. The HTTP source finding is literal. Signature checks do not provide
transport privacy or availability. Preserve the reviewed image source
contract. At the next image review compare native HTTPS source availability
and signed resolution before proposing migration. No blanket exception,
accepted-risk decision or scanner closure.
