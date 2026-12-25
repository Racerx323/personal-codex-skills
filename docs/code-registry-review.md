# Code Registry review

Use the [review prompt](../templates/code-registry-review.md) with the
[read-only MCP connection](../../homelab-docs/docs/code-registry-mcp.md).
Use the [personal skill](../skills/code-registry-review/SKILL.md) in
baseline mode for each completed replacement. Apply its evidence rules
within that version.

## Manual sync

Code Registry allows one manual sync per repository in any 24 hours.
Batch validated, published changes before using that repository’s slot.
Check the last manual request time and confirm availability in the account.
Neither midnight nor a scan timestamp establishes eligibility. If the
next Monday copy will meet the deadline, use it instead. After completion,
verify the analyzed commit and account usage before counting savings.

## Weekly cycle

| When in America/Chicago | Reviewer action |
| --- | --- |
| Monday 07:15 | Check the copy expected at 07:00. Verify version, branch, completion and analyzed commit per vault. If delayed, check at noon and on completion. |
| On completion | Check urgent security issues across all vaults. Reconcile all three categories, totals, filters and pages. |
| Tuesday through Thursday | Assess each occurrence, starting with NTP and Server Configs. Group duplicate work while preserving coverage. |
| Friday 15:00 | Record aggregate coverage, confirmed owner tasks and incomplete scope. Finish outstanding current review before replacement if possible. |

```mermaid
flowchart TD
    A[Monday copy] --> B{Completed version confirmed?}
    B -->|No| C[Wait for completion]
    C --> B
    B -->|Yes| D[Check current scope and review all categories]
    D --> E{Same version at close?}
    E -->|Yes| F[Record coverage and confirmed owner work]
    E -->|No| G[Mark incomplete and restart with replacement]
```

Check the version before and after collection and on resume. Stop if it
changes. Report any missing revision or category and withhold acceptance.
Use MCP first. Use a matching export only to fill a demonstrated gap.
Never append an earlier week's findings or use an earlier backlog as the
current score. Recheck unresolved engineering work against current source.

Use private disposable scratch for current working rows. Keep only sanitized
coverage and independent remediation tasks at rollover. Preserve separately
governed evidence and existing archives pending authorized retirement.
The schedule describes human review. It does not start an automated job.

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

For a necessary export, set repo and use a fresh private directory for
the current version. Keep the directory only for this review.

```bash
repo=homelab-ntp
root=$(mktemp -d) || exit 1
install -d -m 700 "$root/incoming"
```

Use `<repo>-<category>-<date>-<vault>.json`, for example
`homelab-server-configs-security-2026-12-15-v1.1.4.json`.
Use DATE for the filename date and VAULT for the version including v.
Confirm the scan date separately. Use separate scratch for each vault.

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
python3 "$tool" review "$scan" --details "$root/baseline.jsonl"
```

Verify the counts against each original export and UI total. Complete
[private decisions](../skills/code-registry-review/references/records.md)
and follow the [evidence requirements](../skills/code-registry-review/references/assessment.md).
Check each current occurrence independently. Report missing repositories
or scope separately. Never infer resolution from a missing row.

## Records and recovery

Use the owner's WORK and RESULT for aggregate coverage and confirmed work.
No raw export, credential or generated register belongs in Git. Resume
only with the same verified scan. If it has been replaced, mark the review
incomplete and begin again with current data.

Use the [installation procedure](installation.md) for tool recovery.
Run `python3 -IB evals/code-registry-review/test_review.py` before upgrades.
