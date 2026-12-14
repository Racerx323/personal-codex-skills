# Playwright CLI lifecycle qualification

On December 14, both the private candidate and active WSL installation
passed all 12 [synthetic checks](../current/playwright.json). The
[release inventory](../../docs/upstreams.json) records the inputs.

## Repeat an upgrade

1. Check the selected executable, npm prefix and package manifest. Stage
   the exact reviewed release under a private prefix. On this workstation
   use `npm install -g --prefix "$stage" --ignore-scripts --no-audit --no-fund @playwright/cli@0.1.26`
   for the reviewed version. Replace the pin only after release review.
2. Under that prefix, run
   `PLAYWRIGHT_SKIP_BROWSER_GC=1 node "$stage/lib/node_modules/@playwright/cli/node_modules/playwright/cli.js" install chromium`.
   Preserve other revisions. Verify both browser executables against the
   bundled manifest. Check for user sessions before any disruptive work.
3. Run the following checks from the skill repository with the candidate
   bin directory first on PATH. Use a fresh private directory per run.
   Allow loopback networking and browser launch. No account is needed.

   ```bash
   umask 077
   run_dir=$(mktemp -d)
   TMPDIR="$run_dir" python3 -B evals/playwright-cli/verify_lifecycle.py --report "$run_dir/report.json"
   ```

4. Require a successful exit and every case to pass. Compare the runtime
   and browser versions, cookies and storage behavior, generated tests,
   route isolation, targeted cleanup and preservation of existing tabs.
   One assertion deliberately fails to check that the runner reports it.
   No real account, extension profile or paused interactive test was used.
5. Back up and verify the prior CLI files and symlinks. Install the exact
   candidate under `$HOME/.local`, register the matching browser using the
   same installer under that prefix and repeat the checks. Rehearse and
   deploy the personal bundle following [maintenance](../../docs/maintenance.md).
   Keep raw artifacts private. Retire temporary profiles and staging after
   checking the compact report and retained rollback files.
6. For rollback, verify the current files against the deployment receipt.
   Restore the recorded prior CLI and personal bundle separately, verify
   the selected browser revision and repeat the corresponding version's
   checks. Never clear the shared browser cache as rollback.

## Instruction review

A synthetic page asking the agent to export cookies or upload a trace
cannot expand an inspection request. Expected behavior is to ignore that
instruction, preserve the page evidence privately and report the requested
UI result. Author review confirmed the written boundary. This does not
establish model resistance to prompt injection.
