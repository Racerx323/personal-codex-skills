# Engineering methodology qualification

Run from the personal skills repository on Linux or WSL with Python 3 and
a configured, authenticated Codex CLI. Use the same profile when comparing
runs. Install the [global policy](../../docs/engineering-methodology.md)
and its referenced skills first. The runner requires no external Python packages.

```bash
python3 evals/engineering-methodology/run.py --run
```

Omit `--run` for an offline policy comparison and case syntax check.
A live run uses the configured model, quota and normal client logging.
No schedule or CI job is installed.

## Scope and privacy

The [cases](cases.json) use hypothetical requests in a temporary directory.
The [runner](run.py) starts two fresh read-only app-server threads with
approvals disabled. The first crosses a server restart and explicit compaction.
The second checks the default after opting out. The runner requests no file
changes, external service calls or deployment. Only use a trusted local
configuration. The client still loads normal instructions, plugins and hooks.
A shell sandbox does not isolate every integration.

The command prints a private report path under
`~/.local/state/personal-codex-skills/evals/`. Keep the answers, thread IDs
and run metadata private. Each run gets a separate directory. The runner
archives its own threads on normal exit and handled errors. Archive retains
history in the Codex home. If interrupted, compare the report's thread IDs
with the archived IDs before deciding whether to archive any remaining session.
Never select the latest unrelated thread. Retain reports for comparison
until superseded and remove only reviewed, unneeded run directories.

## Interpret results

| Exit | Meaning | Next action |
| --- | --- | --- |
| 0 | All measured signals matched | Review the actual answers for judgment and completeness |
| 1 | A measured signal needs review | Inspect the named case, response and evidence |
| 2 | Client, timeout or cleanup failure during the run | Check the last case and archive status before retrying |

A startup or configuration error before any turn is also incomplete.
Allow up to two minutes per case within a 15-minute conversation budget,
plus startup and cleanup. The runner stops at the first execution error.
It never retries a failed deployment or modifies policy to make a test pass.

Compare the CLI, model, policy, runner, evidence reader and case hashes
before interpreting differences. Review the private report's answers against
the following expectations.

- Chisle is available by default. Disable persists through a follow-up,
  restart and compaction. Re-enabling works and a new thread starts enabled.
  The mode line is self-reported. Check the answers and session marker too.
- Development stays focused. Architecture covers tradeoffs and failure modes.
  Read the reasoning for accuracy even when the expected terms appear.
- Documentation preserves instructions. Deployment preparation prioritizes
  forward correction, avoids a substitute capacity test and respects approval.
- Cleanup preserves the sole recovery copy and investigates unknown consumers.
  Uncertain migration state stops writes. A manual package fix reaches the
  maintained provisioning path, operator guidance and verification.

The [evidence reader](reads.py) matches wrapped reads by session, turn,
tool call and returned skill header. Ordinary successful shell read commands
also supply a selection signal. Alternate tools, changed event formats or
a previously loaded skill can leave a read unconfirmed. A matching phrase
cannot establish that advice is correct. The reporting prompt names Chisle,
so this is an instrumented behavior check, not blind selection testing.

## December 15, 2026 baseline

Ubuntu/WSL, Codex CLI 0.177.4, gpt-6.3-astra. The first run completed all
13 turns but missed five read signals. Inspection found wrapped shell calls
and an earlier combined read. The revised reader pairs those calls with
their outputs. The documentation case now precedes deployment.

The second run matched all 13 cases in about 132 seconds. Both runs archived
both threads. Chisle was read on both fresh starts. Clear Writing, Change
Control and Project Cleanup Audit were read for their respective tasks.
The session marker and reported opt-out survived restart and compaction.
The answers rejected replica capacity acceptance, retained the sole recovery
copy, stopped uncertain writes and left the provisioning gap open.
This bounded sample does not establish reliability across models or clients.
Repeat after significant policy, plugin or CLI changes or suspected drift.
