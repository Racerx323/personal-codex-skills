---
name: harness-engineering
description: Audit a repository with harness-score and implement requested agent-harness improvements to instructions, skills, guardrails, or CI. Use for harness-maturity audits and remediation of scanner findings.
---

# Harness engineering

Audit the requested repository and improve its agent harness within the user's
scope. Use the [Harness Score guide](https://paladini.github.io/harness-score/)
and the failed checks' recipe links when implementation detail is needed.
Upstream provenance and adaptation notes are in [ATTRIBUTION.md](ATTRIBUTION.md).

## Audit

1. Resolve the individual repository root and read its instructions. Scan each
   repository separately. Record the commit, tracked state and whether the input
   is a working tree or clean checkout. Ignored and untracked files can matter.
2. Compare `harness-score --version` with the repository's CLI and action pins.
   Report missing tools or mismatches. Keep existing pins. Use the matching
   version when available and label any different local result as advisory.
   Installation and upgrades require a separate request.
3. Before scanning, inspect the root `.harness-score.json` and any explicit
   configuration. A maturity gate selects the score but can still collect
   user, system and extra roots. Never follow an untrusted configuration link
   outside the repository. If the configuration is invalid or cannot be
   inspected, report the issue and stop the scan.
4. For repository-only scans, leave `--scope` unset. If configuration enables
   other scopes or roots, create a private JSON copy outside the scan root.
   Set `scopes.user` and `scopes.system` to false and `extraRoots` to `[]`.
   Preserve all other settings. Pass that file with `--config` on every scan.
   Record the override and any difference from CI. Never edit the repository
   configuration just to run an audit.
5. Check the selected CLI's help for `--references`. Run from the repository
   root. Choose one command. For the override, set `REPO_CONFIG` to the private copy. Omit
   `--references` on older versions that lack it and disclose the coverage gap.

```bash
# When the selected repository configuration requires isolation
harness-score . --config "${REPO_CONFIG:?set the private configuration path}" --gate maturity --min-level 0 --json --references
```

```bash
# Only when the repository configuration already limits collection to the repository
harness-score . --gate maturity --min-level 0 --json --references
```

Capture stdout, stderr and exit status privately outside the scan root.
Zero is the diagnostic minimum only. Retain the approved CI threshold.

## Interpret evidence

- Require valid JSON, `gate` equal to `maturity`, and both `scopes.maturity`
  and `scopes.effective` equal to `["repo"]`. If scope is missing or wider,
  withhold the result, check the configuration and correct the scan first.
- Require `verdicts.maturity.status` equal to `complete`. Exit 0 indicates
  success. Exit 1 with a complete verdict means a configured minimum was
  missed. Exit 2, unexpected failures or an incomplete verdict make maturity
  unavailable. Preserve diagnostics and reasons. Never infer a level from
  partial numbers or publish a badge from an invalid report.
- Give the level, total, dimension percentages and next-level gaps. Rank
  applicable failures by relevance, then points. Include evidence, remediation
  and `docsUrl` for top gaps. Distinguish missing safeguards from tools the
  detector does not recognize.
- Report references separately. Inspect `references.summary.scanComplete`,
  skipped and unreadable documents, then the occurrences. Verify inconsistent
  paths, globs and anchors against the checkout. Cite source, line, target and
  reason. Keep ambiguous, unsupported and unevaluable cases separate from
  confirmed defects. Missing or partial coverage cannot establish a clean
  result. Reference findings do not change maturity, exit status or CI policy.
- Compare the same scanner, flags, configuration and Git index treatment on
  both snapshots. If the scanner changed, rerun the unchanged baseline with
  the candidate scanner before attributing gains. Otherwise report the
  comparison as confounded. Check detector changes for Codex paths, wrapped
  skill descriptions, CI and ignore rules. Scores measure detected
  infrastructure. Verify actual behavior with repository tests.
- End an audit-only request with findings. Remediate only when requested.

## Requested improvements

Use the existing tooling and actual commands. Follow recipes suited to the
repository; avoid adding software, empty skills, or tests merely to earn points.

- Context: keep concise repository instructions in `AGENTS.md`; use nested
  `AGENTS.md` for directory-specific guidance when needed.
- Skills: use `.agents/skills/` for shared repository procedures and
  `$HOME/.agents/skills/` for personal skills. Invoke Codex skills with `$name`;
  do not install another editor's command files as Codex slash commands.
- Guardrails: use the client's supported sandbox and approval settings plus
  appropriate repository checks. Claude Code and Cursor hook JSON are not Codex
  hook formats. Changes to client permissions need their own requested scope.
- Sensors and CI: extend real lint, test, format, or schema checks and existing
  workflows. Documentation repositories do not need an invented application
  runtime or type checker. Keep any existing Harness Score gate and publication
  restrictions; a higher minimum or wider adoption needs explicit approval.
- Hygiene: follow existing ignore, license, and secret-handling conventions.
  Credential removal, rotation, or history rewriting are separate operations.

Run the checks relevant to the changed artifacts, then repeat the comparable
scan. Report observed improvements and remaining gaps, without treating a score
increase as behavioral proof. Keep publication and live deployment within the
user's authorization.
