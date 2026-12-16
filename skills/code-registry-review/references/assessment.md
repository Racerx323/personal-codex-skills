# Evidence requirements

For each issue record the exact affected operation, evidence reference,
revision, assessed working changes, impact, conclusion and review trigger.
Inspect the source around the report and its callers. If the scanned
revision is unknown, qualify current observations and keep historical
claims open. Never infer production behavior from a checkout.

| Kind | Required basis |
| --- | --- |
| vulnerability | Affected trust boundary, reachable conditions and harm |
| weakness | Actual configuration, requirement and resulting exposure |
| integrity | Independently established expected and actual identities and discrepancy |
| debt | Maintenance or operational consequence |
| quality | Concrete correctness, clarity, reliability or performance defect |
| false-positive | Positive evidence disproving the specific reported condition |
| intentional | Owner decision, rationale, consequences and controls |
| historical | Scanned condition and evidence of its removal from current source |
| duplicate | Verified same cause and direct primary reference, with separate rule and location evidence |
| insufficient | Missing evidence, owner task and smallest next check, still pending |

## Sensitive information

Trace how each value is produced, stored, consumed and authorized.
Never print a suspected credential, test it against a service or send
it to an external tool. Limit exposure locally. Escalate a possible live
secret immediately with a sanitized location and owner. Separate containment,
revocation, rotation and history repair from routine changes.

- Recompute checksums against the correct artifact or use an authoritative
  published identity. Match historical bundles to preserved inputs. Check
  Git object type, owning repository and release provenance.
- Verify public signing key fingerprint, owner and purpose. Distinguish
  private keys, passwords, API tokens and credential-bearing webhook URLs.
- Trace identifiers to their semantics and check whether they grant access.
  Prove test credentials are isolated and unusable in production.
- Length, entropy or a passing secret scan cannot establish a false positive.
  Preserve a genuine historical identity when current files have moved on.
  Investigate unexplained drift independently. Never rewrite an accepted pin
  to match the current file without review.

## Exceptions and prioritization

Record scanner, rule, exact scope, reason, verified material, affected
history, owner and review trigger. Compare current and proposed settings
on the working source and relevant history, including multiline findings.
Keep redacted results private. Verify the installed scanner's options.
Retain necessary narrow exclusions. Remove obsolete exceptions only with
evidence. Never exempt all hashes, credential classes or entire source
trees. Keep Code Registry and Gitleaks decisions independent.

Prioritize P0 immediate containment for usable exposed secrets or serious
integrity failure, P1 confirmed high-risk vulnerabilities, P2 operational
correctness or recovery defects, P3 maintainability and P4 cosmetic issues.
Use actual exposure alongside scanner severity. Record owner, reason, task
and revisit trigger for deferrals. Verify fresh and upgrade paths and
recheck after publication against a scan covering the corrected revision.
