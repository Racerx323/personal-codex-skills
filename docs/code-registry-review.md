# Code Registry review

Use the [personal skill](../skills/code-registry-review/SKILL.md) for
the initial baseline and each completed weekly scan. Copy the
[review prompt](../templates/code-registry-review.md) into a fresh session.
Start with homelab-ntp, then homelab-server-configs. Check urgent exposures
as soon as exports arrive. Expand to remaining repositories after those
pilots and verify the first incremental review with a real second scan.

## Weekly cycle

The workspace owner reports that Code Registry copies repositories on
Monday at 7 a.m. local time. Check the completed scan and its revision
before exporting. Collection and review are manual.

```mermaid
flowchart TD
    A[Monday repository copy and scan] --> B[Confirm scan completion]
    B --> C[Import three category exports]
    C --> D[Validate coverage and source revision]
    D --> E[Compare with previous assessment]
    E --> F[New findings]
    E --> G[Changed or recurring findings]
    E --> H[Previously assessed findings]
    E --> I[Missing findings]
    F --> J[Investigate and classify]
    G --> J
    H --> K[Verify previous evidence remains applicable]
    I --> L[Verify resolution or explain disappearance]
    J --> M[Prioritize and remediate]
    K --> M
    L --> M
    M --> N[Validate and record acceptance]
    N --> O[Update repository and workspace summaries]
    O --> A
```

## Collect exports

For the same vault version and branch, export Security, Technical Debt and
Code Quality as JSON. Include all statuses and severities, including
suppressed entries where available. Clear the **OWASP Top 10** filter
for a complete Security export. Selecting every listed category can
exclude findings without an OWASP mapping. Compare severity counts and
the total against the unfiltered dashboard before accepting scope.
Record UI totals, filters, scan date,
repository and revision. Confirm how any alternative product labels map
to these categories. Keep screenshots and original files private. Avoid
copying credentials or source snippets into reports.

From the workspace root prepare the inbox before saving exports.

```bash
repo=homelab-ntp
root="$HOME/code/.local-evidence/code-registry/$repo"
install -d -m 700 "$root" "$root/incoming"
```

Use `<repo>-<category>-<date>-<vault>.json`, for example
`homelab-server-configs-security-2026-12-15-v1.1.4.json`.
Use DATE for the filename date and VAULT for the version including v.
Confirm the scan date separately. Verify a
previous collection was archived before replacing inbox files. For the
second pilot set repo to homelab-server-configs and repeat.

## Import and review

Use the installed copy. Set SCAN, VAULT, REVISION and FILTERS from the
completed scan. Use none for confirmed unfiltered exports. Omit the
corresponding option for unknown metadata. Choose a new folder for
each collection, including corrected exports of the same scan.

```bash
tool="$HOME/.agents/skills/code-registry-review/scripts/code_registry.py"
scan="$root/${DATE:?}-${VAULT:?}"
python3 "$tool" import "$scan" \
  "security=$root/incoming/$repo-security-$DATE-$VAULT.json" \
  "technical-debt=$root/incoming/$repo-technical-debt-$DATE-$VAULT.json" \
  "code-quality=$root/incoming/$repo-code-quality-$DATE-$VAULT.json" \
  --scan "$SCAN" --vault "$VAULT" --revision "${REVISION:?}" --filters "${FILTERS:?}"
python3 "$tool" review "$scan" --details baseline.jsonl
```

Verify the counts against each original export and UI total. Complete
[private decisions](../skills/code-registry-review/references/records.md)
and follow the [evidence requirements](../skills/code-registry-review/references/assessment.md).
For subsequent weeks provide earlier folders in descending order.
Use the actual paths for previous, older, ntp_scan and server_scan.

```bash
python3 "$tool" review "$scan" --previous "$previous" --previous "$older" --details weekly.jsonl
python3 "$tool" review "$scan"
python3 "$tool" summary "$ntp_scan" "$server_scan"
```

Prioritize absent, returned and changed findings for reconciliation
alongside new reports. A match is a review suggestion. The utility cannot
verify scope, source provenance or human conclusions. Recheck every
affected location and the dependencies behind earlier evidence. If one
repository is missing, report the gap separately. Summary includes only
supplied folders. Keep the detailed register private and copy only reviewed
aggregate counts and sanitized conclusions into the owning change record.

## Records and recovery

Reuse the repository's existing change record or create one under its
change-control conventions for the baseline. Keep the plan for acceptance,
WORK for remediation tasks and RESULT for scan summaries and evidence.
Several occurrences may point to one work item. Include unresolved risk,
deferrals, regressions, outstanding deployment and rescan work. Keep the
full workspace comparison in private evidence. Do not create parallel
ledgers or commit raw exports, generated receipts or possible secrets.

Install and recover using [the personal installation procedure](installation.md).
The locally authored bundle uses only Python 3.10+ and its standard library.
Run `python3 -IB evals/code-registry-review/test_review.py` from the skill
repository before upgrading. Retain previous snapshots and compare report
counts after an upgrade. On import failure inspect the private input and
correct the mapping. Use a fresh destination and preserve existing decisions.
Recover only from verified originals and retained decision copies.
