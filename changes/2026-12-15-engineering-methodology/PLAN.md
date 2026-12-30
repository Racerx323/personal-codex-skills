# Global engineering methodology

Move shared engineering guidance from the parent workspace to one maintained
template and one delimited personal installation. Keep Chisle and operational
tooling scoped to the workspace. Preserve repository exceptions and earlier
unpublished edits. No publication, live operations or client reconfiguration.

- AC-001. Verify both backups and preserve bytes outside the migrated sections.
- AC-002. Reconcile current routing and recovery instructions and validate links.
- AC-003. Inspect fresh prompt inputs and skills across six starting contexts.
  Distinguish instruction presence from behavioral evaluation.

Stop on drift. Restore the workspace sections first and remove only this
installation's block after comparison with the private rollback copies.

## Approved scope update

AC-004 supersedes the initial workspace-only Chisle choice. Move activation
and precedence to the global source, preserve opt-outs and verify six fresh
contexts. Leave the managed plugin and operational instructions intact.

## Repeatable evaluation

AC-005. Provide an opt-in bounded CLI run with predefined prompts, private
results, independent conversations and explicit limits on behavioral claims.
Stop on client failure. No production contact, CI or application edits.

## Instruction hierarchy reconciliation

AC-006. Preserve repository safeguards and managed integrations while replacing
stale boilerplate. Require workspace discovery for direct starts and verify
the policy and actual reads. AC-007. Add a private structural audit, test
failure reporting and reconcile both snapshots. Use existing approvals.
No publication. Recover the prior policy and DNS placeholder from the
verified private backup if needed.

## Repeatability and semantic review

AC-008. Review instruction conflicts against operational evidence. Verify
the installed audit skill and preserve the prior bundle for recovery.
AC-009. Run three independent qualifications, retain individual signals and
compare outcomes. Check direct and nested workspace reads separately from
discovery. Stop on execution or cleanup failure. No target access or publication.

## AC-014 Long-running operation supervision

For qualifying solo operations apply the [approved amendment](#approved-single-operator-pilot-amendment)
to the earlier staffing language below. Follow the [receiving owners](WORK.md#service-handoffs)
for current decisions. Historical execution scopes do not renew authority.

The methodology owns the [shared requirement](../../templates/engineering-methodology.md#long-running-operations-and-unattended-supervision).
The [change-control skill](../../skills/change-control/SKILL.md#prepare-once-approve-the-operation-execute-and-accept)
places the checks in existing change records. Use the
[NTP W-006 early exit](../../../homelab-ntp/changes/2026-12-13-serial-shm-trial/WORK.md#w-006-early-exit)
as the first acceptance case. Keep controls proportionate to consequences.

1. Verify maintained and installed instructions separately. Check a routine
   local task and an unattended measurement with a recovery deadline.
2. Monitoring owns a dedicated observer outside the worker and workstation
   failure domains. Check operation identity, both invocations, accepted
   receipts and completed segments. Detect loss of the observer independently.
   Reuse existing infrastructure where it meets the required response times.
3. Notification owns secure routing and delivery evidence. Use the
   [agreed handoff](#ac-014-monitoring-and-notification-handoff). Demonstrate receipt by the intended
   person and escalation to the backup when no one acknowledges.
4. NTP owns timestamp continuity, progress signals, independent reversal,
   attendance and final verification. Prove early exit and normal completion
   separately. Link evidence back here before closing AC-014.

Keep numerical targets in the pilot. Measure from the event to recipient
delivery including polling and transport. Rehearse failure and recovery
offline first. Installation, live tests, sending and a new receiver trial
remain outside this transfer.

### AC-014 Monitoring and notification handoff

The operator agreed to this division of responsibility on December 15.
It defines the interface for offline design. Follow the
[NTP pilot limits](../../../homelab-ntp/changes/2026-12-13-serial-shm-trial/WORK.md#proposed-minimum-controls-for-attended-long-runs)
for the first qualification. Arm and verify coverage before any pilot
mutation. Continuous attendance alone cannot waive this pilot requirement.

| Owner | Sends | Checks |
| --- | --- | --- |
| NTP (W-023) | Operation identity, admitted boots and invocations, phase, last accepted receipt, committed segment and UTC progress time. Report worker exit, reversal and final disposition separately. | Verify recovery against the original deadline and complete attended acceptance. Keep a failed measurement failed. |
| Monitoring (W-021) | Open an incident on failure, stale progress or lost coverage. Send Notification the operation and incident IDs, event and detection times in UTC, phase, last progress, severity, deadline and required action. | Own incident state, deduplication and escalation timing. Independently detect observer loss and ensure escalation survives loss of the observer itself. |
| Notification (W-022) | Route to the assigned primary and, on escalation, the backup. Return incident ID, route role, attempt time, transport outcome, recipient evidence and authenticated acknowledgement with actor and UTC time. | Verify identity and incident binding. Keep destinations, credentials and raw receipts private. Report missing evidence as unknown. |

Start the escalation clock at the first critical event, using the first
missed deadline for silence. Preserve that time across retries and restarts.
Escalate immediately on known primary delivery failure or at the pilot
deadline without a matching acknowledgement. A late or duplicate reply
cannot reverse escalation. Acknowledgement assigns attendance. It cannot
close an incident, authorize a change or postpone recovery. Track backup
receipt and unresolved coverage through final disposition.

Before sending, walk through worker exit followed by successful reversal,
monitor loss, stalled progress, observer loss, failed delivery, missing or
wrong acknowledgement, failed recovery and normal completion. Identify
the independent timer, any required fallback route, responders and how receipt
will be established. Budget polling, transport and clock uncertainty
against each delivery limit. Record an unmet limit if it cannot be proven.
Use the [operational incident policy](../../../homelab-notification/supervision/README.md#operational-incident-authorization)
only when explicitly authorized for that operation. Seek exact approval
for all other sends, including qualification messages.

## Operational approvals

AC-010. Install a proportional approval policy, both skills and private
snapshots. Verify backups, preserve exact gates and restore changed files
from the verified copies on unintended drift.
AC-011. Review repository controls, scanner exposure and operator guidance.
AC-012. Exercise bounded corrections, material changes and fleet safety in
three CLI trials. Distinguish observed decisions from automated signals.
AC-013. Review authenticated findings when available. Evaluate one separately
authorized deployment before widening adoption. No live action or publication
is authorized by this record.

AC-011 follow-up. Classify each inventoried path and related gates, simplify
redundant operator steps, reconcile fresh setup and verify allowed, rejected,
corrected and recovery paths locally. Preserve sealed artifacts and live limits.

AC-013 W-015 follow-up. Reconcile authenticated findings and NTP exports,
verify full action pins and audit detection, review scanner exceptions and
require verified HTTPS for new weekly Nautobot checker installations.
The operator approved the repository-only reverse proxy contract. Keep
installation blocked pending an approved route. Preserve recurring delivery.
Correct local failures in source. Separate publication, rescan, live rollout
and recovery decisions from local qualification.

### AC-014 implementation scope

The operator subsequently approved W-020 installation and qualification
and W-021 and W-022 repository implementation. Verify locally with W-006
as the first case. Keep live installation of services, recipient tests
and a new trial separate. Preserve previous decisions and consumed inputs.

### Approved single-operator pilot amendment

This supersedes the earlier two-person handoff for qualifying solo runs.
Require verified independent automatic recovery to a safe state before
admission. If recovery requires a person, retain staffed coverage or defer.
Aaron receives the fleet Apprise alert. Preserve the three-minute observer
loss limit and five-minute acknowledgement escalation. Record a shared
outage as lost coverage. Never claim backup receipt from simultaneous
delivery to Aaron. The 60-second backup receipt limit applies when a
separate backup responder is required.

Aaron accepts svmf as a single point of failure for fleet notifications.
The solo pilot requires no additional delivery route. Keep the receipt
and acknowledgement limits. Record outages and missed limits. This
decision does not waive independent detection, autonomous recovery,
attended acceptance or any paired staffing requirements.

Check offline that a solo run requires recovery evidence, preserves
escalation and accepts only the assigned actor. Verify one-time reminder
timing and identity across projects. Stop before live scheduling.

### W-021 and W-022 offline follow-up

Use the existing receiver tests to distinguish an independent local pass
from a restart, timeout or missing receipt. Keep the original time budget,
client protection and attended acceptance. Exercise only local decisions.
For reminders test whether a successful spent one-off can be distinguished
from pending, failed, changed or unrelated definitions. Stop before host
contact, live inventory, deletion or delivery.

### W-021 decision update and reminder ownership

The operator approved proportional containment and mandatory reminder
retirement. Use the existing notification procedure for provider limits
and ownership checks. Review both active and orphaned entries at closeout
within authorized access. No live scheduling or cleanup is included.

For W-021 assess actual service behavior before designing isolation.
Compare receiver failure, reversal, reacquisition and failed measurement
using native status and independent replies. Check PPS and GNSS loss,
authenticated upstream selection and the active supervisor. Preserve
existing guards, the restart deadline, independent coverage and attended
acceptance. Require a demonstrated residual risk for additional controls.

### W-021 independent measurement

Check whether failed host readiness or a failed endpoint suppresses other
observations. Use the existing client and offline tests with retained
reacquisition values. Require a timestamped result per endpoint, unchanged
strict acceptance and no receipt on failure. Stop at the client boundary.
Do not infer target behavior from the offline check.

### W-021 independent coverage

Use the existing observer tests to check whether a delayed final report
can release the hold after observer loss. Preserve the first restart
deadline and require timely attendance, verified local health and fresh
client proof. Check the existing NTP recovery and handoff paths offline.
Reserve paired observations for the next separately approved maintenance
window with qualified independent coverage. No live action is approved.

### W-021 placement and clock review

Check the production inventory for distinct Monitoring hosts. Trace
collection, timer execution and delivery dependencies. Compare the
retained W-006 journal clocks with the recovery records and inspect the
archive for autonomous verification. Stop at missing evidence. Do not
request paired observations until the admission checks pass.

### W-021 Monitoring readiness authorization

Aaron approved one read-only pass on svmf followed by j2-svpi3bmf.
Verify the trusted SSH key and expected hostname before checking for
supervision units. Stop on identity mismatch or missing components.
Exclude .51, paired observations, changes, faults, retries, sends and
deletions. Any further host review requires separate authority.

### W-021 offline collector and timer

Define the Monitoring boundary from authenticated worker and monitor
observations to a previously armed private incident database. Keep the
timer independent of collection. Use existing observer tests to check
a valid round, stale or mismatched evidence and independent expiry.
The existing evaluator tests bypass transport and timer provenance.
Stop at local input and database checks plus unit validation. No SSH,
installation, arming on hosts, live tests or delivery.

### W-021 native boundary

Check the existing activation order and protected records. Require both
current unit identities and a recent independent timer decision before
the first receiver change. Keep the initial receipt lifetime. Trace a
matched receipt, a committed segment and same-boot recovery evidence
through the existing collector and observer tests. Partial segments and
a service restart alone must never certify progress or health. Stop at
the offline boundary. Do not contact hosts or exercise live operations.

### W-021 admission timing review

Trace the 45 seconds from the start of the workstation round. Compare
archived launch and exit evidence with the proposed timer handoff.
Check whether an intervening tick hides an earlier valid tick. Keep
the existing freshness and stop rules. Define the decision issuer,
independent time source requirements and exit record owner. Stop
before network access, deployment or paired observation.

### W-021 timer clock and retained evidence

Aaron approved one read-only clock review on j2-svpi3bmf using its
trusted host key and hostname. Read local synchronization status, source,
uncertainty and existing clock records only. No new NTP queries, .51
access, changes or repeat attempt. Compare the result with maintained
source dependencies and existing publication and verifier records.

### W-021 offline transfer and exit retention

Use the existing protected operation stage, systemd stop hook and
observer tests. Check exact binding, one-use publication and expiry,
successful and failed verifier exits after unload, and clock uncertainty
at the end of the admitted interval. Existing snapshot checks cannot
prove those transitions. Stop at local checks without SSH or host changes.

### W-021 authority and timing inputs

Aaron authorized one additional read-only check of j2-svpi3bmf for
kernel clock error, configured sources and supervision publisher
metadata. Verify host key and hostname. Exclude private keys, the
earlier journal query, new NTP requests, .51, changes and repeats.
Compare the measured values with the full baseline and both admission
limits before deciding whether qualification can be proposed.

### W-021 publisher provisioning

Aaron accepts .51 eligibility as low risk for testing. Keep .50 as the
preferred reference. Preserve independent evidence requirements for
qualification and the hold on paired observations.

Aaron approved a single pass on j2-svpi3bmf only. Verify the pinned SSH
key and hostname, reject conflicts, create a locked system account with
no login or supplementary groups and generate one private W-021 Ed25519
pair locally. Verify metadata and public fingerprint. Preserve partial
state on failure. No export, enrollment, .51 contact, service or clock
change, retry, send or deletion.

### W-021 publisher readback and clock bracket

Aaron approved one read-only SSH session on j2-svpi3bmf. Check the
trusted host identity, publisher account and public fingerprint against
the private provisioning receipt. Bracket one remote timestamp with
workstation time and read cached clock status. Exclude key provisioning,
private key inspection, NTP queries, .50 or .51 access, changes and retries.
Keep qualification and paired observation deferred.

### W-021 full-interval evidence review

Check existing records and documented frequency limits for applicability
to the actual timer and receiver over the 203,880-second baseline bound.
Distinguish observed corrections from guaranteed relative rate. Preserve
the publisher receipt and key. No provisioning, paired observations,
.51 contact, induced faults, retries, sends or deletions.

Aaron approved one host-key-verified read on j2-svpi3bmf for seven
days of local time-service history, existing clock statistics and
kernel frequency limits. Exclude publisher access and new time queries.

### W-021 supervision reassessment

This review supersedes the clock-history work as the next step. Compare
W-006 with AC-014 and the solo pilot limits. Reuse maintained checks.
Suspend clock qualification, custom reporting and recovery development.
Keep prior controls in force pending a reviewed replacement. No live
work, provisioning, fault injection, retry, messaging or deletion.

### W-021 minimum design review

Trace the maintained timer-to-recipient path during observer loss.
Review which worker evidence can trigger an alert without granting
authority and when warnings must start. Offline review only. Preserve
all suspensions, original deadlines, attendance and publisher records.

### W-021 bounded offline implementation

Aaron approved repository changes and offline checks for independent
alert consumption, worker failure evidence and early escalation. Use
existing components and test cases. Check the interrupted handoff and
lost workstation because normal paired reports cannot prove those paths.
Stop at local behavior. Preserve publisher records, the original restart
deadline and attended acceptance. No new tooling, live checks, provisioning,
faults, retries, sends or deletions. Keep W-023 and NTP blocked.

### W-021 and W-022 timing decision

Review pending alert scheduling and exact approval against operator
receipt limits offline. Account for the warning lead before considering
live qualification. Preserve the original deadline, attendance, publisher
records and all existing holds. No operational action is authorized.

### W-021 and W-022 operational alert authorization

Aaron approved including narrowly bounded incident notifications in
future operational approvals. Implement and check the repository path
offline. Require an explicit per-operation grant, approved destinations,
predefined events, bounded content, expiry and one attempt per alert.
Use existing handoff and adapter tests to distinguish allowed alerts
from drift and replay. Preserve separate approval for all other messages.
This policy decision authorizes no operation, live contact or delivery.

### W-021 and W-022 independent dispatch scheduling

Aaron approved establishing independent scheduling and checking remaining
timing requirements. Reuse systemd, the armed database, the existing
consumer and offline handoff cases. Verify the schedule boundary and
receipt deadlines separately. No installation, host checks, live sends,
faults, retries, provisioning, deletions or NTP operation.

### W-021 and W-022 margin review

Compare exit polling, incident reporting and operator receipt against
the approved solo amendment. Separate rehearsal settings from operational
limits. Assess paired escalation only for work needing human recovery.
Review records and source offline. Preserve the original restart deadline,
publisher evidence and attended acceptance. No live action.

Aaron set the worker and workstation monitor exit limit at 180 seconds
from actual exit to confirmed operator receipt. Report immediately on
detection. Apply the [pilot controls](../../../homelab-ntp/changes/2026-12-13-serial-shm-trial/WORK.md#proposed-minimum-controls-for-attended-long-runs).
This decision changes policy only.

### W-021 and W-022 development freeze

Apply proportional verification to remaining work. Freeze supervision
development. Review existing evidence for a bounded, separately approved
qualification. Preserve deadlines, notification targets, attendance,
publisher records and the NTP hold. No new fixtures or operational actions.

### W-021 and W-022 approved readiness check

Aaron approved one read-only pass on svmf and j2-svpi3bmf. Verify trusted
SSH identity and hostname first. Inspect system unit metadata for each
host's assigned role. Stop each host at its first missing prerequisite.
Keep the freeze and all operational holds. No access to .51, publisher
records, credentials or destinations. No activation, installation,
induced fault, retry, message or deletion.

After the initial query ended inconclusively, Aaron separately authorized
one corrected read-only pass on the same hosts with the same stop rules.

### Proportional verification in skills and installation proposal

Update the two existing skills and guides. Keep the rule global. Verify
the prior installations, backups, rollback and deployed copies. Use
existing cases and the W-006 evidence for focused review. Prepare an
installation-only proposal for Monitoring. The approval covers local
skill installation, with no infrastructure access, activation or send.

### W-021 and W-022 approved installation window

Aaron approved the two installation-only stages for this attended
session. Check j2-svpi3bmf first. Stop before writes if an account,
dependency or safety prerequisite is missing. Advance to svmf only
after verified timer-host staging. Preserve the exclusions in the
[proposal](RESULT.md#w-021-and-w-022-installation-proposal).

Aaron extended the current installation pass to create the locked
operation-supervision system account and its private group only where
absent, after other prerequisite checks. No login, home creation, extra
groups, keys, packages or activation. Recheck boot continuity at resume.

### Independent skill checks and activation review

Use separate read-only conversations for the two installed skills.
Review their decisions against the criteria in the qualification record.
Check staged supervision files against retained evidence offline. Preserve
the original restart deadline, attendance, publisher and all live holds.

### W-021 and W-022 route and reply review

Compare maintained transport and responder procedures with the activation
requirements using retained evidence only. Keep all live holds and the
supervision development freeze.

### Shared Apprise endpoint and solo response

Use W-015 for the shared HTTPS endpoint through the existing Caddy
onboarding process. Review the W-022 solo reply requirement separately.
Limit this step to offline intake and assessment. Preserve the current
verifier, supervision freeze and all operational holds.

### W-015 and W-022 approved design decisions

Assess local TLS termination on svmf behind the Caddy pair. Implement
and test the solo authenticated confirmation in maintained source only.
Keep paired verification and prove that a reply cannot clear escalation.
Preserve the freeze outside this change. No live scope or retry.

### W-015 release inputs and W-022 access scope

Reconcile the proposed route with accepted proxy, network and application
records. Separate design choices from runtime checks. Prepare a distinct
read-only check for the operator session. Keep W-021 on hold. No candidate
assembly, host contact, installation, activation or delivery.

### W-015 wildcard renewal

Use the existing Sectigo wildcard for initial sidecar planning. Document
replacement and recovery. Assess ACME eligibility separately. No account
access, key transfer or installation is authorized.

### W-015 readiness and W-025 provider follow-up

Include sender authentication and wildcard custody in the proposed
read-only readiness review. Keep the independent W-022 login review
separate. Aaron owns the optional fleet renewal research in W-025.

### Readiness review boundaries

Review W-015 credential storage, request handling, retry limits and
certificate custody offline. Keep assembly deferred. For W-022 distinguish
operator confirmation of laptop readiness from the separately authorized
attended identity review. Preserve all activation and recovery holds.

### W-015 one-pass authorization

Aaron confirmed private custody and approved one attended, read-only
pass in the [specified order and scope](RESULT.md#w-015-sender-and-wildcard-readiness-scope).
No retries, credential or private key reads, application requests,
assembly, changes, delivery or NTP access. This grant is consumed.

### W-015 Doppler scope

Aaron authorized one read-only check of the fleet public leaf and CA
bundle against retained proxy evidence. Exclude private keys, other
entries, retries, target access, export and deployment.

### W-015 proxy access and retry scope

Resolve the ingress design and narrow retries for the weekly sender
offline. Keep authentication implementation separate from design review.
No candidate assembly, live checks, credential retrieval or sends.

### W-015 offline implementation

Implement the Notification ingress guard, Caddy weekly access policy
and Nautobot sender credential handling in maintained sources only.
Check native parsers and the existing weekly tests. No candidate assembly,
live credentials, remote checks, delivery or installation.

### W-015 installation input confirmation

Reconcile the four target roles with the release sources and previous
receipts. Obtain separate scope for current host observations and public
image metadata. Exclude assembly, credential retrieval and deployment.

### W-015 approved metadata pass

Aaron approved one ordered read-only pass on both proxy nodes, svmf
and the Nautobot host, plus public Docker Hub manifest verification.
No secret contents, retries, image pull, pin approval, application
requests, assembly or deployment. Both scopes are consumed.

### W-015 offline reconciliation

Check the guard and credential finding with retained evidence and
isolated local tools. Aaron approved only the verified Caddy 2.11.4
Linux ARM64/v8 platform pin. Exclude image acquisition, assembly,
deployment and target access.

### W-015 preassembly verification

Check the maintained guard using Debian nftables 1.0.6 in local isolation.
Aaron approved one read-only session on j2-svpi4mf for the loaded weekly
unit's typed credential metadata. Keep only the count and match verdict.
No credential contents, retries, sends, target changes or assembly.

### W-015 review package scope

Aaron approved one private offline assembly and verification of the
sidecar, guard, approved pin, Caddy route and weekly replacement inputs.
Stop on drift. Exclude secrets, new execution code, image acquisition,
target access, deployment, delivery and changes to HTTP consumers.

### W-015 svmf staging review

Define a bounded, inactive stage for the approved image, private TLS
handoff and Notification files. Review only. Execution, secret access
and activation require separate authority.

### W-015 staging command review

Review the native transfer and verification sequence offline. Use
disposable local test material only. No production credential access,
image acquisition, host checks or staging.

### W-015 svmf prerequisite metadata

Aaron approved one read-only session on svmf for acquisition options,
registry source presence, capacity and transfer safeguards. No secret
contents, registry or Doppler contact, acquisition, changes or retries.

### W-015 acquisition boundary

Allow Podman's internal transport retries within one time-bounded
invocation for the approved sidecar digest. Require separate execution
authority. Keep the private key in Doppler.

### W-015 image acquisition authority

Aaron approved the [single-session scope](RESULT.md#w-015-image-acquisition-decision)
on svmf only. Exclude file staging, private transfer and activation.

### W-015 offline transfer review

Review controller metadata and retained target evidence only.
Exclude host contact, Doppler access, transfer and staging.

### W-015 nonsecret staging execution

Aaron explicitly approved execution on svmf of the
[four-file stage](RESULT.md#w-015-transfer-safeguards), including
root-owned creation under `/etc/apprise-sidecar` and read-only
verification. No activation, firewall changes, certificate access
or service changes.

### W-015 renewed execution

Aaron approved execution of the [corrected stage](RESULT.md#w-015-renewed-stage)
on svmf now. One attended 30-minute session. No retry.

### W-015 receiver safeguards

Aaron approved one read-only session on svmf for transfer safeguards,
including a public marker and policy, crash and swap metadata. Exclude
private inputs, file transfers, DNS queries, changes, sends and retries.

### W-015 fleet certificate alignment

Apply the fleet handoff to first installation and renewal. Separate
storage hardening from certificate staging. Require specific transfer
authority and keep DNS verification mandatory before activation.

### W-015 certificate stage execution

Aaron approved the [bounded certificate stage](RESULT.md#w-015-certificate-staging-scope)
and explicitly confirmed no external payload recording. One attended
window on svmf. Only the approved three Doppler entries and private
pair are in scope. Preserve the inactive state.

### W-015 public chain inspection

Aaron authorized one public-only Doppler inspection. Reconcile the
shared procedure with Caddy operations. Exclude key access and staging.

### W-015 renewed certificate staging

Aaron approved one attended 30-minute stage using the corrected
issuer path. Same three entries and inactive destination. No retries,
runtime access, DNS probes, service changes or sends.

### W-015 peer verification

Aaron approved a read-only Mailrise lookup on svmf and review of
runtime access before activation. No permission changes or startup.

### W-015 runtime mapping review

Aaron approved one read-only svmf review of namespace mapping,
identity conflicts and certificate path metadata. No key reads,
permission changes, container launches or activation.

### W-015 isolated runtime validation

Aaron approved one attended 30-minute window on svmf. Recheck conflicts
and staged inputs. Verify UID and GID 65532 without certificates,
then grant mapped group traversal on the two inner directories and
read on the pair. Validate once using isolated disposable containers
with no network, publication or service activation. Retain on success,
restore original metadata on verified failure and stop on uncertainty.
No pulls, sends, firewall changes or retries.

### W-015 offline launch correction

Correct the maintained mounts, review the entire invocation and
update installation guidance. Use only cached local inputs. Exclude
target access, replacement of the staged unit and activation.

### W-015 replacement unit qualification

Aaron approved one attended 30-minute svmf session. Check prior
probe absence and drift. Validate the two isolated mounts before
granting restricted certificate access. Run Caddy validation once.
Replace only the inactive unit on success. Restore root-only modes
on verified pre-replacement failure. Preserve uncertain state.
No activation, network publication, service changes, pulls or retries.

### W-015 offline diagnostic correction

Review the retained failure and correct validation evidence using
local cached Caddy only. No target access or successor execution.

### W-015 isolated diagnostic approval

Aaron approved isolated validation on svmf with the corrected
diagnostics. Check prior cleanup and the pinned image defaults.
Use the previously verified identity and temporary grant only for
the check. Restore root-only metadata after container exit.
No activation, unit replacement, networking, pulls or retries.

### W-015 certificate-free execution

Aaron authorized one pinned SSH session and one isolated version
invocation on svmf. Inspect the executable and process restrictions.
No host mounts, certificates, grants, networking, pulls or retries.

### W-015 ARM64 build authority

Aaron approved one attended 30-minute session on svmf to build once
from the verified cached pin with networking and pulls disabled.
Verify binary identity, capabilities and restricted version execution.
Retain the image and private receipt. Clean up only owned temporary
resources. Stop on drift or failure. No certificate access, service
or unit changes, activation, publication, sends or retries.

### W-015 derived TLS approval

Aaron approved one attended 30-minute session on svmf. Validate
the qualified image with restricted certificate access and no
network. Only after success retain the grant and replace the
inactive unit and runtime image identity together. Restore on
verified failure and stop on uncertainty. No activation, service
or firewall changes, pulls, sends or retries.

### W-015 backend activation review

Review the staged backend, ingress controls, acceptance and recovery
offline. Treat the attended trial as a separate authorization decision.

### W-015 attended trial authority

Aaron approved the [attended backend trial](RESULT.md#w-015-backend-activation-review).
December 16, 2026, 16:33:50 to 17:03:50 Central, reserving the last
ten minutes for shutdown. One temporary activation with non-sending
checks and mandatory retirement. No enablement or edge changes.

### W-015 targeted trial cleanup

Aaron authorized one removal of the journal-matched stopped container
by full ID if still stuck, without volumes. Retire only the verified
trial guard and disabled unit after confirmed absence. No replay.

### W-015 offline trial corrections

Aaron approved offline correction of firewall verification and container
retirement. Use the retained readback and focused tests. Preserve the
consumed trial and require separate approval for further target work.

### W-015 successor review

Review the corrected procedure, input continuity, shutdown reserve and
incomplete removal branch offline. Seek separate execution authority.

### W-015 successor admission

Aaron approved one [attended trial](RESULT.md#w-015-fresh-attended-trial)
on December 16, 2026. Require all four hosts to pass before writes.
No retry. Terminate the attempt on failed admission.

### W-015 independent route review

Aaron authorized one separate read-only session on j2-svpi4mf.
Check local routes and interface ownership only. No trial retry.

### W-015 corrected trial preparation

Prepare the successor offline using per-destination route verification.
Record reviewed inputs and a bounded decision for separate execution.

### W-015 corrected trial admission

Aaron authorized the [corrected trial](RESULT.md#w-015-corrected-trial-proposal)
for one attended 30-minute window with ten minutes reserved for shutdown.
Stop before publication if direct routing cannot be excluded. No retry.

### W-015 boundary review

Aaron approved offline review of the existing network and application
controls. No change to acceptance, firewall policy or live authority.

### W-015 trial boundary approval

Aaron accepted potential bridge TLS reachability for the next attended
trial only, conditional on preserving proxy-only application access.
Keep production gates unchanged. Execution requires separate approval.

### W-015 revised trial execution

Aaron approved one [revised attended trial](RESULT.md#w-015-revised-attended-trial)
with mandatory shutdown, a ten-minute cleanup reserve and no retry.

### W-015 procedure reassessment

Correct the execution path offline after repeated verifier failures.
Check the actual serialization, probe sequence, evidence and retirement
decisions against retained records before seeking new authority. Preserve
all consumed attempts and the trial-only boundary.

### W-015 maintained procedure execution

Aaron approved one 30-minute attended trial under the revised boundary.
Reserve the last ten minutes for cleanup. End after the six checks
or on first failure. No retry or persistent activation.

### W-015 production readiness review

Review bridge isolation and restart persistence offline against the
attended trial. No deployment, new firewall policy or live checks.

### W-015 offline restart correction

Aaron approved the opt-in restart correction and bridge scope review
only. Reuse the existing transaction tests to distinguish application
recovery from sidecar failure. No deployment or firewall changes.

### W-015 bridge metadata review

Aaron authorized one read-only svmf session for local bridge,
membership, listener and forwarding metadata. No client probes or changes.

### W-015 offline bridge correction

Aaron approved the narrow firewall correction and offline validation.
Check direct destinations before translation without changing proxy
publication, unrelated services or target state.

### W-015 combined deployment review

Aaron approved offline review of the guard, unit and updater together.
Prepare one bounded deployment decision. No execution authority.

### W-015 combined deployment execution

Aaron approved the [combined deployment](RESULT.md#w-015-combined-deployment-decision)
once, with one planned interruption and conditional recovery.

### W-015 planned restart comparison

Correct application endpoint comparison for acceptance and recovery
offline. Preserve the recorded automatic restart, failed acceptance
and successful recovery. No host contact or execution approval.

### W-015 successor proposal review

Aaron approved offline review only. Preserve the successful automatic
restart and scope the missing post-restart checks in one attended window.

### W-015 successor execution

Aaron approved one attended [successor deployment](RESULT.md#w-015-successor-deployment-proposal)
including permanent backend activation on acceptance, one planned
Apprise interruption and conditional recovery. No sends or edge release.

### W-024 renewal handoff and W-015 edge review

Aaron approved reconciling the sidecar renewal guide with commissioning
and reviewing edge and sender readiness offline. Reuse retained evidence.
No certificate access, host contact, publication, changes to services or sends.

### W-015 credential provisioning proposal

Aaron approved offline preparation of one proposal covering both edge
verifiers, the weekly sender and read-only W-024 checks. Preserve the
owners’ execution boundaries. No live work or secret handling authorized.

### W-015 offline archive and credential qualification

Reconcile the accepted Netdata archive locally and exercise the proposed
private handoff with disposable inputs. Preserve the terminal definition
until publication is confirmed. Exclude remote contact and production secrets.

### W-015 archive publication and W-024 readback

Aaron approved publication of the existing annotated Netdata tag and
one read-only pass for the credential prerequisites and public TLS
checks in the [proposal](RESULT.md#w-015-credential-provisioning-proposal).
Exclude credential creation, configuration changes, release and delivery.

### W-015 post-archive cleanup and staging preparation

Aaron approved local cleanup after verified tag publication and offline
preparation of both inactive credential stages. Keep W-024 expiry coverage
separate. No production access, execution, release or Git publication.

### W-015 inactive verifier integration

Integrate the approved staging path into the existing Caddy runner
offline. Verify both node transitions and rejections using the existing
host regression. Review shared certificate renewal ownership separately.
No live action, secret access or release.

### W-015 private handoff and W-022 and W-024 evidence

Bind the two verifier inputs and qualify the reviewed candidates offline.
Review retained expiry and login evidence independently. Leave all live
operations, cleanup, publication, reboot and sender replacement outside scope.

### W-015 sender launcher and separate inspections

Bind the sender to Nautobot candidate review and exercise the private
return path offline. Reuse the retained Caddy definition without changing
it. Prepare separate W-024 and W-022 evidence scopes only.

### Offline certificate monitoring and solo attendance

Extend the existing daily Caddy check and failure queue. Preserve
accepted recovery inputs. Adopt the sole administrator model for
attendance. Leave installation, access changes and sends outside scope.

### Offline readiness review

Isolate the Debian namespace failure without relaxing controls.
Compare the staged supervision inventory with maintained source.
Refresh both credential candidates from the inactive checkout and
review preflight order and private handoff. No host operations.

### Credential sequencing and qualification scope

Separate both edge admissions from sender creation and recheck them
before staging. Verify the private pipe handoff offline. Review the
inactive observer candidate and distinguish expiry monitoring from
certificate repair. No live operations.

### Inactive observer replacement and Caddy review

Use the separate attended approval only for W-022 on j2-svpi3bmf.
Verify the replacement and backup without arming. Prepare W-024
rollout limits and review W-015 readiness offline.

### Monitoring preparation and independent attendance

Prepare the exact W-024 file set offline. Limit the separate W-015
read-only pass to both proxies in A then B order and the Nautobot
sender. Check identity, continuity, HA, staging conflicts and recording
without probes or credential access. Prepare W-022 attendance checks
without arming. Keep execution, publication and cutover separate.

### Qualify monitoring and isolate attendance

Extend the neutral Caddy runner for W-024. Test the exact three-file
operation without opening the production stream. Correlate W-015 with
accepted HA evidence and refresh the separate credential review.
Verify W-022 state isolation offline without arming an incident.

### Register the monitoring operation

Reconcile the inactive Caddy checkout against the qualified W-024
package. Register only the monitoring operation. Preserve unrelated
work and verify the resulting definition without live execution.

### Independent readiness reviews

Correlate both proxy loads with native health and scheduled expiry
times. Review the timer host's isolation prerequisites with Aaron on
his independent laptop. Inspect scheduled expiry results separately
after the daily window. No service transitions or live incidents.

## AC-015 Fleet notification migration

This is the originating scope. [Notification](../../../homelab-notification/changes/2026-12-19-fleet-notification-security/WORK.md) owns execution and disposition.

Use the [fleet procedure](../../../homelab-notification/apprise-api/docs/FLEET_SENDERS.md).
Onboard Nautobot weekly first under W-015 and Monitoring second under
W-022. Preserve their existing acceptance requirements. Independent
inventory and design work can proceed in parallel. Treat SMTP compatibility
and direct HTTP migration separately. Keep existing delivery available.

Verify the inventory against maintained sources and authorized usage
evidence. Track each additional consumer independently. Accept migration
on verified delivery and recovery or record an explicit exception with
owner and review trigger. Before restricting either listener, account for
all dependent flows and resolve unknown use. Record separate decisions
for each port. This scope grants no live authority.

## AC-016 Requirement justification and proportionality

Use the December 19 incident review to distinguish mandatory protections
from design choices across the instruction chain. Correct the NTP fixture,
update existing decision points and test both simplification and refusal
to relax a real safeguard. Verify backups, installation, private copies,
discovery and independent decisions. Review active handoffs and return
findings to [portfolio W-011](../../../homelab-docs/changes/2026-12-19-engineering-portfolio/WORK.md).
Use W-014 for field evidence. No operational or publication authority.

## Approval replies

AC-017. Give the operator a ready-to-send reply to a concrete proposal.
Keep separately governed decisions distinct. Verify unchanged scope after
handoff, a material change and a timed check-in. Update the installed
global block, Change Control and private snapshots without changing
unrelated instructions.

## Future evidence and working hours

AC-018. Separate attendance from retained review. Verify scheduling
boundaries, standing authority, discovery and handoff across the owners.
Keep service gates and unrelated approvals intact.

## MCP discovery

AC-019. Use relevant registered integrations within existing authority.
Separate registration, session visibility and authenticated access. Keep
credential procedures with each service. Verify instruction loading,
unchanged registrations and a bounded Netdata read without a send.

## Evidence storage

AC-020. Check temporary worktree placement, ownership and retirement
against the [workspace procedure](../../docs/engineering-methodology.md#temporary-engineering-worktrees).
Verify preservation on relocation and keep evidence outside checkouts.

AC-020. Retire only the verified W-055 temporary plugin clones. Check all
retained evidence by content. Separate executable environments from
receipts and detect Git metadata, including worktree pointers and bare
repositories. Report unreadable paths without relaxing permissions.

## AC-021 Finding reconciliation proposal

W-047. Before closing or handing off tracked work, compare actionable
findings in the assessment, failures, evidence gaps and user corrections
with the owning ledger. Reuse an existing item when it has the same
closure condition. Split independently verifiable outcomes. For each
record the owner, priority, consequence, next check, evidence required
and whether it blocks acceptance. Link transfers both ways. Keep the
origin open until required proof returns. Record the reason for accepted
risk or no further action. A recommendation alone grants no authority.

Proposed qualification for the methodology, change-control skill and
template is a fresh-session review of W-036 through W-039. It must find
the common retry issue once, distinguish both Munin outcomes, retain
the W-040 correction and identify a deliberately omitted action before
closure. Repeat without duplicating work. Check portfolio discovery
and preserve advisory-only and read-only boundaries. When edits are
forbidden, report the proposed owner and unresolved action explicitly.
Registration only. No skill, automation or instruction changes approved.

December 20 scope amendment. Aaron approved W-047 guidance, templates,
installation and qualification across W-036 through W-046. Preserve
unrelated instructions and operational boundaries. Recover only affected
files from verified backups on drift. No service changes or W-040 work.

## AC-022 Required test sends

W-048. Aaron grants standing permission for test sends needed by the
requested engineering work. Verify that an earlier review does not delay
a later delivery test. Check that current no-send limits and separate
personal email approval still apply. Use hypothetical fresh sessions
and preserve unrelated instruction bytes and private recovery copies.

## AC-023 Offline and online transitions

W-049. Verify that a local first step permits necessary in-scope live
inspection without another user decision. Preserve user restrictions,
separate authority for changes and platform review. Exercise both the
Webmin inspection decision and an explicit offline-only refusal.

## AC-024 Proportional acceptance

W-050. Apply the approved criteria to global guidance, Change Control
and its plan template. Check that a transient handoff failure and a
forbidden write receive different dispositions. Verify installation,
discovery and existing safeguards without repeating live operations.

## AC-025 Command exit status

W-058 P1. Distinguish runner, receipt and session failures before the next
consequential launch. Use harmless local commands because the two prior
receipts cannot isolate shell startup or logout. Check successful and failed
exits, delayed completion and failed recording. Stop at a verified invocation
pattern. No service replay or account changes.

## AC-026 Portfolio review repairs

W-059. Compare the fleet summary to owner evidence and reconcile eligible
manual reminders in the same review. Exercise a stale summary with a clean
audit, a verified reminder and an explicit read-only exception. Check the
installed policy, skill and affected portfolio views before closing.

## AC-027 Instruction inheritance

W-060. Keep shared requirements at their owner. Check that routine fixes
proceed within scope and justified recovery deadlines survive local review.
Verify nested discovery and both decisions after installation.

## AC-028 Operational follow-through

W-061. Check that implementation continues through authorized verification.
Exercise routine work, missing approval, an approved change and a recovery
deadline. Verify the installed instructions and reconcile private copies.

## AC-029 Simplify the engineering workflow

Use W-062 through W-067 in the [existing ledger](WORK.md#tasks-and-findings).
Each row names a completion check. Resolve it only with observed results.
Resume the first unfinished independent item. Record limits beside the
result and leave unmet requirements open. W-015 remains independent.
No new scheduler, approval step or tracking system. Preserve service
holds, recovery, evidence, installed tools and publication boundaries.

## AC-030 First failure evidence

Use W-068 to check whether the person on duty can explain a failed command
after cleanup without repeating it. Reuse W-042. Exercise a disposable
failure through the release wrapper and check private readback, recovery
and exit status. Keep routine work direct and recovery immediate.
