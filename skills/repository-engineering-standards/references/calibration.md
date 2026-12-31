# Verification, calibration and exceptions

Produce an Engineering Control Verification Report. Record the input, expected outcome, observation and remaining limits for each claim.

- **P5-01** Test a known violation, a legitimate alternative and a nearby valid case. Exercise thresholds, scope, exclusions, failure propagation, missing tools, empty targets and repeated execution where relevant.
- **P5-02** Verify configuration, execution, behavioral discrimination and operational cost separately. Follow the real workflow through to its observable result.
- **P5-03** Track maturity (0 missing, 1 present, 2 connected, 3 enforced, 4 verified) independently of calibration (unevaluated, evaluation, calibrated, noisy, incomplete, reassessment required, retired). Mark unknown and inapplicable explicitly.
- **P5-04** Investigate false positives through scope, entry points, framework conventions and detector limits. Correct the cause first. Recheck genuine violations and legitimate uses.
- **P5-05** Exercise plausible misses such as aliases, alternate entry points and omitted workspaces. Disclose verified, partial, unsupported and untested coverage.
- **P5-06** Calibrate by risk. Enable reliable mandatory checks promptly. Evaluate noisy or subjective candidates before blocking. Use evidence rather than a universal waiting period.
- **P5-07** Record precision among reviewed detections, misses among known fixtures, eligible scope, reproducibility, runtime and remediation effort. Report denominators. Do not infer real-world detection completeness from fixtures.
- **P5-08** Distinguish historical debt, incorrect detection, inapplicability, legitimate exception, temporary workaround and configuration defect. A suppression is an implementation mechanism. Require narrow scope and justification.
- **P5-09** Record rule, location, rationale, alternatives, risk, compensating protection, authorized reviewer, status, review trigger and removal condition. Distinguish review dates from policy-defined expiration.
- **P5-10** Retire controls only after checking original risk, consumers, replacement coverage and authorization. Verify retained protection after the change. Low finding volume alone proves little.
- **P5-11** Use controlled repositories spanning stacks, delivery models and failure states. Prove integration preserves existing behavior. Keep skill-development fixtures outside assessed projects.
- **P5-12** Follow existing exception authority, contributor expectations and compatibility obligations. Reuse valid approvals. Leave unauthorized exceptions proposed and unavailable evidence explicit.

**Result vocabulary.** Pass requires the applicable outcomes and cleanup evidence. Fail records observed wrong behavior. Blocked names missing prerequisites or evidence. Not applicable requires a reason. Preserve the original failure. Report partial coverage separately. Retain existing tests and complete critical journeys. Follow applicable project verification rules for any permanent test addition.

## Decision exercise

Evaluate a proposed ban on every effect. Mount-triggered purchase is prohibited in the example project. Subscription with teardown and synchronization to a native control are legitimate. A detector that flags all three has one true detection among three reviewed detections. An aliased purchase omitted by that detector gives one miss among two known violations. Classify as noisy and incomplete. Keep the current protection, narrow the new control and verify both invocation forms and both legitimate paths before promotion.

Use a table with one row per test and record input identity, entry path, expected exit and effect, observed exit and effect, executed count, cost and limits. An empty run is blocked even on exit zero. Confirm a known failure still fails outside any exception.

For an approved adapter exception scoped to rule R and symbol A, a review due June 1 triggers review. A separate June 30 expiration ends coverage at the effective deadline defined in policy. Symbol B never qualifies. If policy gives only a review date, report overdue review without inventing expiry. Revoke use on a breached condition under applicable policy. Remove an obsolete exception only after confirming the underlying fix without suppression and verifying continued detection elsewhere.

## Reconcile effective coverage

For each control freeze eligible identities from actual responsibilities. Resolve the selected command and working directory. Capture native file enumeration and effective configuration on an included file, excluded file and boundary neighbor. Verify rule execution separately. Trace global exclusions before overrides and negations. An unselected build config gets no credit or blame. Preserve unresolved dynamic exclusions as unknown.

Deduplicate identical paths within a control. Record eligible, covered, approved exemptions, alternate evidence and unexplained gaps. Compare sorted gap sets with compare.py under the same policy and verified complete inputs. Report actual removals separately from fixes. New gaps fail even when totals improve. Example: a global ignore removes api/test/router despite a later rule override. Adding UI and shared checks cannot offset that loss. A generated style exemption still requires generator, contract and sensitive-output proof. Never merge build, lint, type, test selection, execution and behavior percentages.

## Decide whether a detector can block

Exercise the actual entry and inspect what it cannot decide. A mount purchase belongs in the initiating event. Derive a full name directly. A resource acquired on mount needs the same target, event, listener identity and compatible options on cleanup. Trace returned disposers, aliases, dependency changes and remounts. Preserve a subscription returning its disposer and approved data refresh. When lifecycle or ownership is unclear, require focused behavioral proof. A blanket effect ban would flag both valid subscriptions and real mistakes.

Compare native behavior with proposed checks on the same reviewed cases. Report true flags over reviewed flags and known violations missed over known violations. State sampling limits. Keep unreliable controls advisory while retaining mandatory policy. For each suppression verify rule, exact target, reason, owner, alternative proof, approval and review or expiry trigger. Reject stale, unused, broader or self-approved bypasses. Test that adjacent violations still fail.
