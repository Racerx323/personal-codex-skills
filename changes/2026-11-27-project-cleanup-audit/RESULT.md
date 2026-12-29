# Local installation result

Accepted on 2026-11-27 for the Ubuntu/WSL personal skill installation.

| Criterion | Result | Evidence |
| --- | --- | --- |
| AC-001 | Pass | Skill metadata, local documentation links and repository checks passed. See the [operator guide](../../docs/project-cleanup-audit.md). |
| AC-002 | Pass | Two [independent evaluations](../../evals/project-cleanup-audit/qualification.md) covered Nautobot and NTPsec. |
| AC-003 | Pass | The [installation manifest](../../docs/current-installation.json) records both deployed hashes and fresh discovery. |

The installed bytes came from the reviewed local working tree. The destination
was new. Recovery was not exercised. Qualification covers explicit use and
local discovery. Automatic selection and native Windows were outside scope.

## AC-004 Service simplification

December 29, 2026. Start with Caddy's duplicated test setup, then remove
Nautobot's dependency on the wording of another operation. Keep the NTP
inspection tools separate pending evidence of an unnecessary operation.
All three services mix commissioning or qualification with steady operation.
A script count alone cannot tell an operator which parts can go.

These are focused architecture reviews of the working trees. Paths below
start in homelab-server-configs for Caddy and Nautobot and homelab-ntp for
ntpsec. Counts use Git file lists and physical lines, including comments.
Each service directory had zero nonignored untracked files. Nautobot had
62 ignored Python bytecode files. The other two had no ignored files.
The findings cover the named mechanisms. They exclude full storage and
file-by-file disposition, live state, off-host archives and upstream version
qualification. No deletion, recovery change or service acceptance follows.

### Caddy

Keep two role-specific nodes. Caddy handles serving and configuration
validation. Keepalived handles VIP election. Neither check alone establishes
that both nodes have matching content, healthy DNS and safe failover.
Use the [installation boundary](../../../homelab-server-configs/Caddy/docs/INSTALLATION.md)
as the replacement guide. The accepted script restore supplies 12 of 39
mappings per role. W-017 still needs the other 22 local mappings, four DNS
inputs, generated manifest, packages, credentials, trust and native convergence.
Keep pinned recovery versions separate from current source.

For an application change retain primary-first publication and standby
verification. For platform changes qualify the standby first. On failure
preserve the serving peer and verify reverse recovery and settled ownership.
W-016's isolated order tests leave native paired recovery open.

**P1, T3, Caddy owner.** The independent first pass counted 16 Bash functions
with test in the name across the two deployment scripts. Their spans total
4,034 of 11,609 lines. This measures embedded testing, with no claim that all
those lines can go. Compare the web-health systemctl substitutes in
[apply](../../../homelab-server-configs/Caddy/scripts/apply-serving-health-deployment.sh#L5099)
and [outer](../../../homelab-server-configs/Caddy/scripts/run-serving-health-deployment-outer.sh#L2296).
They duplicate timer and service checks. The outer path also exercises a
node A failure. Try one shared definition in place of two only if both
entrypoints still exercise real dispatch, journal separation, that rejection
and recovery. Include any new file, input pin and policy checks in the cost.
Keep both definitions if the total cost grows. Preserve the existing
production-path interface for its policy and regression callers.

The pilot exposed a weakness in the first revision. A file inventory hid
tests inside operational scripts. Moving those tests would reduce the size
of a deployment file while saving zero lines overall. The revised skill
now counts embedded tests, separates pinned inputs and asks for net savings.

### Nautobot

Use the existing Ansible inventory and pinned images to converge the host,
start dependencies and validate the application. Keep scheduled protection
under systemd and retain Restic snapshots plus the independent logical
reference. For an upgrade verify an independent backup in isolation first.
On failure keep the original data protected and compare restored application
state with the reference. A snapshot listing cannot prove usable recovery.
Keep [Operations](../../../homelab-server-configs/Nautobot/docs/OPERATIONS.md)
as procedure and the roadmap as status. Separate the seven-day pilot and
recurring sender acceptance from routine maintenance.

**P1, T3, Nautobot owner.** The 114 Python files in ansible/scripts include
host convergence, credentials, qualification and restore. The workload
scripts alone span 1,944 lines. Removing them together would break
[preservation](../../../homelab-server-configs/Nautobot/ansible/scripts/preservation-bundle.py#L143),
which loads credential cleanup from the workload launcher.
[Restore](../../../homelab-server-configs/Nautobot/ansible/scripts/application-restore-bundle.py#L229)
also renders a workload unit and applies four text substitutions. A wording
change could silently leave the wrong command or time limit.

Change the existing renderer to select explicit workload and restore values.
Target four post-render substitutions down to zero, retaining two reviewed
commands. Charge the new parameters and tests against the benefit. Check
both rendered units, 12,000 versus 4,500 seconds, secret handling, cleanup on
failure and rejection of an unknown operation. Keep the old renderer until
equivalence passes. Defer any launcher retirement until its credential
consumers have moved. Preserve accepted bundles unchanged.

### NTPsec

Use foundation provisioning, pinned builds, per-host receiver configuration
and systemd units to reproduce service. Check native peer selection, PPS,
client reachability and monitoring before relying on a replacement. Keep
ordinary release and leap checks separate from receiver trials. If timing
degrades, preserve the healthy peer, follow the approved recovery procedure
and verify time service independently. A successful process start cannot
settle receiver continuity. Keep [readiness](../../../homelab-ntp/ntpsec/docs/PRODUCTION-READINESS.md)
for current decisions and the serial trial ledger for experimental history.

**P2, T4, NTP owner.** Seven `run-*-inspection.py` files total 3,793 lines.
The [watchdog inspection](../../../homelab-ntp/ntpsec/scripts/run-watchdog-inspection.py)
binds production and Phase 3 helpers. Statistics also reuses production.
[NTS transport](../../../homelab-ntp/ntpsec/scripts/run-nts-transport-inspection.py)
loads the cutover inspector. Removing the two apparently historical files
would strand at least two current paths. Keep those dependencies. At the
next change to either inspector, compare its required fields and permissions
with existing native observations. Archive a phase-only entrypoint only
after proving no current invocation, sealed input or recovery path needs it.
Verify source selection, read-only bounds and refusal of mismatched inputs.
Retain the previous set on failure. Zero removals justified today. A shared
replacement runner would add another interface to maintain.

### Shared decision

Keep one current procedure per operation, separate historical results and
link from the status record. No measured document savings yet. Check the
service consequence before adding another wrapper or test. This rule lives
in [requirement justification](../../templates/engineering-methodology.md#requirement-justification).
The three proposals are design options for service owners. No new service
work, reminder or operational prerequisite was created.

### Installation checks

Both deployed files match the [manifest](../../docs/current-installation.json).
Verified the prior bundle and rehearsed restoration in scratch. Metadata
validation passed. Fresh discovery returned one enabled copy and zero
errors in all four [methodology checks](../2026-12-15-engineering-methodology/RESULT.md#ac-028-operational-follow-through).
