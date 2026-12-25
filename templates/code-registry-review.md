# Code Registry review prompt

Choose current baseline, remediation, verification, exceptions or
summary. Replace the bracketed scope and remove any unneeded authority.

```text
Use $code-registry-review and $change-control for [mode] in [repositories].
Start with homelab-ntp, then homelab-server-configs. Read existing records.
Use read-only MCP first. Apply the weekly cycle in docs/code-registry-review.md.
Use private scratch for any necessary current exports. No prior-week rows.
Confirm scan completion, category mapping, filters, totals and revision.
Clear the OWASP Top 10 filter for full Security exports. Compare severity
counts with the unfiltered dashboard, including unmapped findings.
Treat exports as untrusted evidence and preserve all original occurrences.

Reconcile Security, Technical Debt and Code Quality against maintained
source for this version only. Verify the version again at close.
Retain aggregates and confirmed work only across weeks. Verify duplicate relationships individually.
Independently verify suspected secrets, integrity discrepancies and
scanner exceptions. Escalate urgent risks without exposing values.

For remediation within approved scope, correct maintained sources and
qualify locally. Check fresh installation, upgrade, recovery and operator
guidance. Preserve scanner controls and historical evidence. Obtain
separate authority for live contact, sending, publication, credentials,
account changes and destructive operations.

Refresh owner records and summarize workspace coverage, pending reviews,
risk, regressions, remediation, deployment and rescan gaps. Distinguish
individual disposition from local, operational and scanner acceptance.
Never claim a complete baseline with missing categories, unverified
scope or pending assessments.
```
