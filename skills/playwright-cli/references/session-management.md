# Browser session ownership

Use the installed CLI's command help. These examples target 0.1.26.
Substitute a unique name for `task-id`. Pass it on every command so an
inherited `PLAYWRIGHT_CLI_SESSION` cannot select another task's browser.
Check `playwright-cli list` for collisions. A name alone never proves ownership.

## Launch an isolated session

Start in an owner-private directory with private output configured.
Use a separate ephemeral profile per task. Use `--persistent` or `--profile`
only when the task calls for retained state and the profile is authorized.
Separate sessions do not isolate data on a shared server account.

```bash
playwright-cli -s=task-id open --idle-timeout=600000
playwright-cli -s=task-id goto http://127.0.0.1:8000
playwright-cli -s=task-id snapshot
playwright-cli -s=task-id close
```

Timeouts use milliseconds. Headless sessions default to an hour of inactivity.
Headed and attached sessions have no idle cutoff by default. Set an explicit
timeout where useful. Always clean up after the task, including on failure.

## Attach only when requested

Confirm the intended profile or endpoint. Use `list --all` only when authorized
to inspect the wider browser inventory. It can reveal other workspaces and
profile names. Keep the output private. Select one advertised target.

- `--extension=chrome` requests the default extension profile.
- `--cdp="extension://chrome/Profile 1"` selects a specific extension profile.
- `--cdp=remote-debugging://chrome` can expose the whole browser. Prefer the
  narrowest authorized connection. Do not enable debugging or install an
  extension without authorization.

For a known local endpoint, replace the example address with the confirmed one.

```bash
playwright-cli -s=task-id attach --cdp=http://127.0.0.1:9222 --idle-timeout=600000
playwright-cli -s=task-id tab-list
playwright-cli -s=task-id detach
```

Record existing tabs before acting. Use a task-created tab when possible.
Verify the current tab before closing it. Recheck pre-existing tabs, detach
and leave the external browser running. A timeout on an attachment detaches.
Never clear shared cookies, routes or profile data as cleanup. If a connection
fails, verify ownership and state before reconnecting. Avoid global shutdown.
