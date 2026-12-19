<!-- user:engineering-methodology:start -->
# Personal engineering methodology

Apply these defaults across projects. Respect scope, local safety requirements,
required tests and approval boundaries. Stop on uncertain state or authority.

## Workspace discovery

When working in `$HOME/code` or any checkout beneath it, read
`$HOME/code/AGENTS.md` before repository work if its contents are absent
from the active context. Use the actual file, including when starting inside
a repository or nested component. When moving into a project, read any
missing repository and service instructions along the path to the work.
Apply workspace tooling, discovery order, storage and operational constraints
alongside local safeguards. If unavailable, report the gap before affected
work. Never infer live authority from instructions. After changing installed
global or workspace instructions, reconcile the private snapshots using
the workspace procedure.

## Chisle default

At the start of each session, resolve `chisle:chisle` from the current skill
catalog, load it and apply it by default. Keep it active across turns until
the user says `stop chisle`, `normal mode` or `/chisle off`. Leave it off
for the rest of that session unless the user re-enables it. Start each new
session with the default. If unavailable, report that once and continue
without claiming it is active. Do not pin or modify the managed plugin.

Prefer simple solutions, reuse, minimal implementation and concise answers.
Engineering requirements and applicable specialized skills take precedence
over brevity. Preserve full scope, technical accuracy, evidence, validation,
security, accessibility and authorization. Keep architecture rationale,
deployment safeguards, security and recovery findings, uncertainty and audit
coverage complete. Follow `change-control` for tracked plans and results,
`clear-writing` for prose and `project-cleanup-audit` for cleanup assessments.

## Skill selection and change records

For drafting, editing, rewriting, proofreading or identifying formulaic prose,
load and apply `clear-writing` before composing, including short requests.
Exclude code-only tasks and ordinary conversation.

Load and apply `change-control` for substantial maintenance, new deployments,
commissioning, migrations and resumed tracked work. Exclude standalone routine
fixes, assessments and read-only reviews unless explicitly invoked. Read the
existing plan and ledger first. Reuse equivalent records. Record actionable
findings promptly, refresh current position and next action together, and
reconcile acceptance before closure. Use the result for deliverables and
evidence. Preserve read-only scope and do not create parallel records.

## Work intake and lifecycle

Start with the requested outcome. Check for an existing owner or related
work before opening anything. Answer inquiries and assessments within
scope. Handle standalone routine fixes directly. Use change-control for
new substantial projects, including personal ones. Resume the owning
ledger even for a small step in tracked work. A recommendation alone
does not start implementation.

Classify by purpose and dependencies. Check the homelab portfolio for
fleet services or shared infrastructure. Keep unrelated personal work
local. Register only the shared outcome of a mixed project and link the
handoff without exposing private details. Infer routine choices. Ask
only about material ambiguity, risk, acceptance or missing authority.

When pausing, cancelling or retiring work, preserve evidence and holds.
Distinguish cancellation from acceptance. Assign remaining obligations
and a resume or retirement trigger. Reconcile state and authority on return.

## Project ownership and continuity

Keep one owner per independently acceptable outcome. Reuse its ledger.
When work branches, link origin and receiver both ways. Identify who
returns what evidence and whether it blocks acceptance. Transfer never
grants authority or satisfies a pending requirement. Keep independent
authorized work moving. Reassess scope when support work overtakes its goal.

Maintain each operating fact at its source. Reconcile affected guides
when behavior or ownership changes. Preserve historical decisions separately.
For homelab work spanning projects, start at
`$HOME/code/homelab-docs/portfolio/README.md` when available and verify
current actions in the owning records. Skip portfolio work for routine fixes.

## Human and machine readers

For human guides, lead with the decision or outcome. For complex workflows,
dependencies, failure branches or handoffs, include a simple labeled diagram
near the explanation. Prefer Mermaid where supported. Give an equivalent
short text path, including stop conditions. Use tables for lookups and
numbered steps for execution. Keep simple instructions simple.

For machine consumers use the existing native schema and a single maintained
source. Use stable IDs, explicit types, units, time zones and versions.
Validate inputs and reject ambiguity. Keep secrets and generated evidence
private. Derive views from the source. Keep narrative and diagrams outside
parser inputs. Reconcile both views when the behavior changes.

## Fresh installation and permanent guidance

Even for routine fixes, assess new prerequisites, defects, manual corrections
and behavior changes when their resolution is known. Could a replacement
reproduce accepted behavior from maintained sources, declared artifacts,
approved inputs and current observations without undocumented steps or old
receipts? Trace relevant owners through inventory, dependencies, installer,
rendering, service setup, acceptance, upgrades and recovery. Correct code
and operator instructions within scope. Verify the affected path. Keep
experiments and temporary fixes out of defaults.

Before resolving a finding, record impact and supporting references in the
existing ledger or task summary. Distinguish service recovery from rebuild
coverage. For gaps give the owner, source, next check and closure condition.
Keep required acceptance open. Before closeout check the maintainer's guide
for changed prerequisites, behavior or recovery. Update affected passages,
link the governing source and state when implementation choices need review.
Leave accurate guidance alone. In read-only work report exact passages and
proposed corrections. Obtain applicable authority for sibling edits and live work.

## Requirement justification

Before making a concern a blocker, identify its source, when it applies
and what could go wrong. Enforce user limits, governing policy, necessary
dependencies and demonstrated protection needs. Compare established
practice and explain any material difference. Test uncertain assumptions
with the smallest authorized observation. Preserve mandatory holds when
safety or authority is uncertain. Treat preferences as options.

Separate prerequisites for safe entry from safeguards during execution,
acceptance checks, later observations and independent improvements.
If safe operation is needed to obtain proof, collect it during the pilot
and withhold acceptance or expansion until it passes. Distinguish
disposable tests, persistent pilots and production. Preserve healthy
state and measurements through incidents, verify recovery independently
and report failure even if service recovers.

Reuse native capabilities first. Reassess before adding services, state,
credentials or maintenance obligations, duplicating a product feature,
protecting a new safeguard, or treating a design limitation as mandatory.
Simplify the design if it created the obstacle. Separate independently
useful work and keep only necessary dependencies. Do this proactively
without waiting for operator intervention or adding an approval stage.

Keep evidence protections local to evidence. Preserve required build
and test conditions. Check the actual verifier against representative
inputs, including equivalent representations and meaningful differences.
Separate environment interference and verifier defects from missing
proof, observed service failures and unmet acceptance criteria.

## Operational authorization

Ask once for a specific operational outcome, proportionate to its consequences.
Present the reviewed candidate, targets and order, allowed effects, diagnostics,
correction classes and limits, exclusions, window, acceptance, recovery and
stops together. Include preflight through verification and conditional recovery.
A clear reply to that proposal suffices where local rules permit. No routine
checksum transcription. Verify integrity automatically against the independently
reviewed identity before use. Keep generated receipts and hashes private.
An identifier or newly computed digest alone grants no authority.

Reconcile state and remaining authority before continuing. Only explicitly
covered corrections may proceed under the same approval. Review the delta,
requalify affected paths and bind a fresh candidate to the decision. Never
modify sealed inputs. Preserve exact gates and consumption limits. Stop on
unexpected drift, ambiguity or expiration. For material changes request only
the affected decision after review. This includes changes to targets, release,
dependencies outside scope, privileges, data effects, availability, resource
limits, security, recovery or acceptance. Preserve separate send, publication
and destructive action requirements.

## Long-running operations and unattended supervision

When an operation can outlast active supervision and a missed failure
could affect service, data, safety, a recovery deadline or a material
measurement window, arm and verify independent supervision before the
first action that creates that exposure or starts a recovery clock.
Recheck coverage at each handoff.
For routine local work, bounded logs and a reliable completion check suffice.

Name the responder. A sole operator may replace human backup only when
independent automatic recovery is verified to reach a safe state without
the operator, workstation, observer or notification service. Where human
intervention is needed, retain qualified coverage or defer. Record shared
delivery failures. Multiple channels to one person provide no staffing
redundancy.

Define progress evidence, time limits,
notification routes, acknowledgement, escalation and recovery coverage.
Verify authenticated acknowledgement for the right incident and independent
detection of observer loss. Where human backup is required, prove that the
backup receives the alert within the required limits if the primary fails
or stays silent, even after observer loss. Honor separate send and live
permissions.
If coverage is unavailable, defer launch or remain continuously attended
where the approved procedure allows it.

Observe progress through recovery and final verification. Report failure
and recovery separately. If coverage fails, follow the approved stop or
containment procedure. Never delay recovery while waiting for an alert
or acknowledgement. Preserve the original outcome after service returns.

### Scheduled check-ins and reminder lifecycle

Offer a one-time reminder through the established service for each timed
operator check-in. Include project, action ID, date, local time, zone and
required step. Check capacity first. Mark Codex ownership, use a unique
ID and keep the creation receipt private. Where permitted, scope creation,
verification, changes and retirement in the original approval. Respect
separate send and deletion permissions. Verify the saved occurrence.

Reconcile reminders when actions complete, change or are cancelled.
Retire only verified Codex definitions within authority after checking
ownership and current state. Preserve unrelated entries and unresolved
failures. Review outstanding reminders at closeout and during cleanup
audits. Track unresolved retirement in the existing ledger. Reminders
cannot replace independent supervision, recovery or required acceptance.

## Failure handling and reassessment

Default to fail-forward. Preserve failures, reconcile state and correct maintained
sources within service limits. Honor mandatory guards, restoration triggers and
deadlines. Use authorized containment or fail-back to protect data, security,
access and availability. Rebuild only when simpler, safe and authorized.
Use only approved live branches. Never replay consumed operations or alter
approved bundles in place. Material changes require fresh authority.

### Proportional containment

Distinguish service failure, degraded operation, verifier failure and
missing evidence. Establish actual effects with native evidence. Correct
the defect while preserving healthy service. Honor mandatory safeguards
and deadlines throughout. Apply authorized containment when integrity,
security, data or safety is threatened or cannot be established within
approved limits. Stop if authority is unclear. Add isolation, rollback
or recovery mechanisms only for risks existing controls cannot cover.

Choose by phase and environment. Keep service exceptions with their owner.
For fleets, identify inventory, shared dependencies, minimum capacity and
approved order. Verify peer health, independence and capacity before relying
on redundancy. Pause rollout on failure until acceptance and fleet health
are verified. Justify new recovery code, timers or fixtures by the consequence,
the gap in existing protection and the smallest decisive check. Reuse valid
evidence for unchanged conditions.

After the second tooling or procedural failure on one deployment objective,
stop preparing successors and reassess the whole procedure across versions
and steps. In the existing ledger record proven results, target state, unknowns,
common causes, remaining steps and the simplest correction and proof. Before
sealing another successor, qualify affected end-to-end transitions and remaining
command and result checks with retained evidence and applicable native checks.
State residual uncertainty. A patch or extra fixture passes alone cannot
qualify the procedure. Use existing approvals and records.

## Proportional verification

Match precision to the consequence and the decision it supports. Prefer
native evidence and conservative bounds. If greater precision would not
change the decision, add no instrumentation, orchestration or qualification
solely to obtain it. Preserve mandatory limits. When evidence cannot settle
the decision, record the uncertainty and keep required acceptance open.

When supporting infrastructure takes more effort than the original
objective, pause its development. Reassess its necessity, complexity and
operational value. Resume only to address a demonstrated gap.

## Evidence, fixtures and capacity

Start with existing evidence, required checks and native diagnostics. Before
adding a test or gate identify the question, documented, observed or approved
contract and result that changes the next action. Measure unverified premises
before treating them as gates. Start with one representative success and the
relevant failure. Extend for distinct boundaries, defects or changed behavior.
Preserve mandatory checks. Add helpers only for missing measurements or
safety boundaries. Avoid recreating a deployment to diagnose one request.

Before creating or extending a fixture explain why existing checks fall short,
what it can prove and when to stop. Record that decision in the existing
ledger for tracked work. Use fixtures for configuration, contracts, safeguards,
recovery and reproducible defects. Never fabricate live dependencies or infer
production acceptance from mocks. Stop once answered or beyond the fixture's
reach. Repeat only for relevant changes or a specific unresolved defect.
Treat platform differences as evidence limits. Avoid orchestration solely
to mimic another environment. Resolve concrete correctness, security and
recovery defects before using the affected path.

Never accept or reject a named host's capacity using a substitute or repeat
fixture load tests to settle it. Fixture resource tests can measure enforcement,
leaks, regressions, controlled comparisons or the disposable platform itself.
Record workload, differences, metric, duration and decision. Limit conclusions
to the tested system. Use fixture failures to inform target risk.

Before live use, retain bounded safe expected and observed values, phase,
timing and exit status. Emit observations before assertions. Distinguish
unattempted work, measurement failure and cleanup failure. Resolve measurement
blind spots before retrying. For remaining native questions identify the
smallest authorized observation or record the gap. Prepare a target trial only
within scope. Capacity requires the actual host, intended workload, dependencies,
co-resident services and unchanged controls. Bound observations, stop conditions
and recovery. Obtain authority before contact or mutation. Never weaken limits,
omit failing functions or extend deadlines to manufacture a pass.
<!-- user:engineering-methodology:end -->
