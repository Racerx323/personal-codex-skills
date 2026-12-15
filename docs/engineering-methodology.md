# Personal engineering methodology

The [maintained template](../templates/engineering-methodology.md) is the
single source for personal engineering defaults. Deploy its contents once
in the active Codex home. Keep the rest of the workstation file private.

## Ownership

| Location | Responsibility |
| --- | --- |
| Global `~/.codex/AGENTS.md` | Chisle, skill selection, failure handling, reassessment, reproducibility, evidence and fixture limits |
| Workspace `~/code/AGENTS.md` | Discovery order, tooling, trusted destinations, bundle provenance, host continuity and private storage |
| Repository and service instructions | Mandatory checks, local exceptions, availability, data integrity, recovery and rollout requirements |

These are ownership boundaries. A direct checkout start can skip the parent
workspace. Check the active rules before operations. Start from the workspace
or read its applicable instructions explicitly when its tooling or storage
rules matter. Keep deployment exceptions with the service owner. For example,
a forward fix cannot delay an NTP guard or bypass a database checkpoint.

Install [personal skills](installation.md) separately. The global rule selects
Clear Writing for prose and Change Control for substantial or resumed changes.
The [change guide](change-control.md) owns the decision flow. Use the
[cleanup audit](project-cleanup-audit.md) for independent reviews.
Do not copy policy into individual skill bundles or each new repository.

## Chisle across projects

The [global default](../templates/engineering-methodology.md#chisle-default)
applies to development and troubleshooting in every session that loads the
policy. Use `normal mode`, `stop chisle` or `/chisle off` to opt out for the
session. Specialized workflows retain their full depth. Check the current
catalog for the managed plugin separately from the instruction block.

For rollback of the Chisle move, restore the prior global block and the
workspace Chisle section from the same private backup under
`20261215-chisle-*`. Preserve later unrelated edits and check discovery.

## Install or update

1. Resolve the intended client's Codex home and inspect the active instructions,
   including overrides. Reconcile any unexpected override before changing files.
   Compare the installed block with the last verified source. Preserve drift.
2. Back up the affected files in an owner-private directory outside discovery
   roots and verify the copies byte for byte. Keep the path private.
3. Review the template diff. On first installation append the full template
   on a separate line. For updates replace only the inclusive
   `user:engineering-methodology:start` through `user:engineering-methodology:end`
   comment pair. Stop on duplicate or incomplete markers. Preserve file mode,
   surrounding bytes and managed sections. Use an atomic same-directory write.
4. Compare the installed block with the template and unrelated bytes with
   the backup. Remove migrated workspace duplicates only after verification.
   Leave project requirements and instruction size settings intact.
5. From each intended starting directory run `codex debug prompt-input` in
   a new process. Inspect locally for one complete template and the expected
   project headings. Never publish raw prompt data. Check enabled skills and
   errors with fresh app-server `skills/list` using the same working directories.
   Repeat after client, profile, instruction or project-root changes.
6. Walk through a routine fix, deployment, failed cutover and missing installer
   prerequisite. Check the resulting decisions against the
   [migration results](../changes/2026-12-15-engineering-methodology/RESULT.md).
   Discovery alone cannot guarantee model decisions.

## Run the behavioral evaluation

From the root of this repository, run the following command when the policy,
Chisle or Codex changes materially, or when behavior appears to drift.

```bash
python3 evals/engineering-methodology/run.py --run
```

Omit `--run` to check the installed policy and case definitions offline.
The live command uses your configured model and consumes usage. See the
[operator notes and baseline](../evals/engineering-methodology/qualification.md)
for what the checks establish, where answers are stored and how to interpret
a review or incomplete run.

## Reconcile private copies

After any change to installed global or workspace instructions, run
`codex-config compare` and review the local differences privately.
Reconcile methodology changes in the maintained template first. Preserve
integration-owned updates. Run `codex-config capture` and `codex-config verify`
to refresh the private snapshots. Follow the private configuration repository's
README for restore and verification. Keep full workstation files out of this
repository. Review and publish each repository separately when authorized.

## Recovery

For the original migration, recover the moved workspace sections from
`workspace.md` before removing the global block. For a later update restore
only the previous verified block from `global.md`. Compare unrelated content
against the backup and preserve subsequent changes. Verify fresh discovery
again. The original private backup is under the personal skills backup root
in the directory beginning `20261215-methodology-`.
