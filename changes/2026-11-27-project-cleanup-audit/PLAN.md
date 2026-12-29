# Project cleanup audit deployment

Start from personal-codex-skills 51542a1 and homelab-docs cef9d35. The personal
destination was absent. Scope covers the skill, local installation, operator
documentation and read-only qualification.

| Criterion | Acceptance |
| --- | --- |
| AC-001 | Validate the bundle and its documentation in both repositories. |
| AC-002 | Exercise Nautobot and a different project with custom storage. Record decisions, gaps and side effects. |
| AC-003 | Verify the installed file set and hashes, then check fresh Ubuntu CLI discovery. |

If installation fails, inspect the destination against the manifest. Retire
only the newly installed bundle after confirming its identity.

## AC-004 Service simplification

Review Caddy first, refine the skill on concrete gaps, then assess Nautobot
and NTPsec. Compare maintenance burdens with minimum service needs. Retain
inventory, storage, dependency and recovery coverage. No service edits.
