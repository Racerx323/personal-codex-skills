# Harness Engineering repository onboarding prompt

Use `$harness-engineering` to onboard or reconcile the following repository.

```bash
TARGET_REPO=/home/aaron/code/REPO_NAME
```

## Scope

Complete local implementation and validation. Edit the target repository and its coverage entry and adoption notes in `/home/aaron/code/homelab-docs/docs/development-tool-stack.md`. Read-only GitHub inspection is authorized. Committing, pushing, opening or merging PRs, changing repository settings, triggering remote workflows, contacting homelab hosts, deploying services, and sending source or diffs for external review require separate authorization. Preserve unrelated work, credentials, client permissions, and existing validation and deployment controls.

## References under `/home/aaron/code`

- Original template: `frame-and-sample/.github/workflows/harness-score.yml`, `frame-and-sample/tests/harness-score-workflow.test.cjs`, and the Harness Score section of `frame-and-sample/AGENTS.md`.
- Qualified publication safeguards: `homelab-ntp/.github/workflows/harness-score.yml` and `homelab-ntp/.github/tests/harness-score-workflow.test.cjs`. Use these together when adapting the publisher and its tests.
- Shared workflow policy: `homelab-docs/docs/github-actions-governance.md`.
- Audit and interpretation: `/home/aaron/.agents/skills/harness-engineering/SKILL.md`.

## 1. Establish the target and select the release

Read applicable workspace and repository instructions. Verify the absolute Git root, branch, working-tree and index state, remote owner and repository, GitHub visibility, and actual default branch. Inspect the displayed README, agent instructions, existing workflows, hooks, tests, threshold, and any badges branch. Check both references at their current revisions, identify uncommitted differences, and record the exact content used.

Preserve existing CLI and action pins unless a release change was explicitly requested. Compare the installed CLI with both target and template pins. For new adoption, verify the selected CLI release, matching upstream action commit, supported inputs and reviewed runtime. If the matching scanner is missing, label any other local scan advisory. Continue independent checks. Installing or upgrading workstation tools requires separate authorization.

## 2. Compare reproducible inputs

Capture the baseline from a clean checkout of the selected target commit with a real Git index. Some hygiene checks inspect tracked files. Keep this disposable checkout outside evidence storage. Before either scan, inspect the selected configuration for user and system scopes and extra roots. Apply the skill's private configuration override if needed. Verify both reported scope lists contain only `repo`. Review any difference from CI before relying on a comparison. Run the skill's repository-only maturity scan from the checkout root with user and system scopes disabled. Keep reports, diagnostics, command status, and input identities in owner-private storage outside the scan root.

For the candidate, use the same checkout, scanner, flags, and index semantics. Overlay only the intended target files, including intended additions and deletions, and reflect their proposed tracked state in the disposable index. Record the base SHA and overlay. Include any later user-approved input in the final comparison. If its score contribution is unclear, compare once with and without that input. Exclude unrelated working-tree changes and workstation files.

Use the same CLI release for both inputs. When changing releases, scan the unchanged baseline with both versions to isolate detector changes. Report reference findings separately when `--references` is available. Verify broken targets and disclose ambiguous or skipped references. Keep the existing gate and badge independent of these findings.

Interpret complete reports using the skill. Preserve the exit status, explicit maturity verdict, and diagnostic reasons for unavailable results. For disputed checks, identify the check ID, evidence the installed detector accepts, and what this checkout supplies. The badge measures a fresh checkout. Personal skills and editor preferences can explain workstation behavior. Add shared skills or formatter settings only when the owner wants contributors to use them. Keep broader remediation in the handoff.

## 3. Reconcile the integration

Reuse existing files, tests, and badge placement. A target that already satisfies the contract can finish with validation alone. Make the smallest changes needed.

- Scan pull requests, pushes to the verified default branch, and manual dispatches. Pin external actions to full commit SHAs. Keep scan permissions read-only, PR comments disabled, and the gate repository-only. Use the reference timeouts and artifact retention. For new adoption use `min-level: 0`. Preserve an existing approved threshold.
- Produce the job summary. Before uploading, require a valid JSON report with an explicit complete maturity verdict for the maturity gate, plus nonempty Markdown and SVG files. Upload all three from the scan job. Propagate integrity failures even when the minimum level is zero.
- Confine write access to a separate publisher that depends on scan success. Restrict it to the verified repository and trusted default-branch pushes or manual dispatches. Consume only this run's artifacts. Keep repository code out of privileged checkout and execution.
- Adapt the qualified publisher and its safeguard tests. Validate the SVG as well-formed XML with an SVG document root. Only a missing badge branch permits bootstrap with a parentless commit. A failed lookup of the commit behind an existing ref must stop publication. Preserve unrelated branch contents, update only the badge, serialize writes, recheck for superseded runs, skip unchanged content, and use non-force updates.
- Adapt all repository names, branch literals, test paths, guards, API refs, and URLs. In the README GitHub displays, link the maturity badge to the workflow and verify relative links. Explain the last published level, current workflow status, and image availability before first publication. For private repositories verify access with the intended visibility and keep artifacts private.
- Add concise AGENTS.md guidance for `$harness-engineering`, read-only audits, the actual safeguard test command, and the scan and publication policy. Keep version pins in the workflow and install details in the shared inventory. Date the target's inventory update and distinguish local qualification from observed live results.

## 4. Validate and hand off

Run the adapted publication safeguard tests against the actual workflow, including malformed XML, a wrong document root, and API failures at both branch and commit lookup. Retain the qualified reference's event, permission, bootstrap, update, unchanged-badge, supersession, and incomplete-report coverage. Run applicable workflow, YAML, Markdown, syntax, whitespace, hook, secret, and governance checks. Follow workspace execution rules. Run the required completion helper once on the final tested state and identify its scope or limitation. Finish the comparable candidate scan.

Report the target identity, reviewed reference revisions, pins, intended files, preserved changes, local checks and limitations. For complete, comparable scans give baseline and candidate levels, totals, dimension changes, and remaining gaps. Identify what still needs live qualification. Keep the changes local pending explicit publication authority.

For later publication, identify the exact files in each repository. After authorization, use each repository's branch and PR process. Verify CI on the final PR head, including the skipped PR publisher, and after an authorized merge verify CI on the exact merged default-branch commit. Confirm the trusted run updates the badge or correctly skips an identical badge. In either case compare the hosted SVG with that run's artifact, verify the rendered README image and workflow link, and record observed revisions and run links in the shared qualification notes.
