# Repository Engineering Standards | Design specification

**Status** · Approved design for version 1.0 of `repository-engineering-standards`. Implementation, installation and qualification are separate. Follow the [implementation checklist](repository-engineering-standards-checklist.md) for delivery status. This document governs the proposed skill. It does not change the host repository’s development policy.

Use the skill to establish or improve engineering controls in new, established and transitioning repositories. Preserve supported behavior, local edits, trust boundaries and delivery authority. A repository may use local, hosted, hybrid, custom or no CI/CD. **Never require a local CI/CD setup.** A missing independent gate is a reportable gap. Assessment and planning remain useful without Git, hooks, a remote provider or a particular runtime.

The seven phases contain 8 + 10 + 12 + 14 + 12 + 12 + 12 = **80 approved decisions**. Keep the IDs stable when wording changes. The checklist maps each decision to delivery evidence. Examples illustrate the contract. They do not create universal thresholds or tool requirements.

## Phase 1. Repository discovery

Produce a Repository Discovery Report and a compact inventory. Establish what exists before recommending changes.

- **P1-01** Use evidence-based adaptive discovery. Start with applicable instructions, component roots and manifests. Trace actual build, validation and import paths. Investigate contradictions until the requested decision is supported. Report skipped areas.
- **P1-02** Use deterministic collection for manifests, lockfiles, hooks, configs and language indicators. Use engineering judgment for architecture, maturity, custom workflows and conflicting evidence. Distinguish declared, resolved, pinned, CI and locally verified versions.
- **P1-03** Support greenfield, early, established, legacy, transitioning and mixed conditions. Record unknown maturity when necessary. Age alone does not establish quality.
- **P1-04** Identify the repository and each independently managed component, consumer, platform, package boundary and applicable policy. Preserve different adoption paths in a monorepo.
- **P1-05** Discovery is read-only. Inspect scripts as data. Do not execute project code, install packages, change indexes, read secret values, start services, update hooks or write reports without applicable authority. Avoid traversing linked external trees, dependencies and build outputs by default. Check project-specific exceptions.
- **P1-06** Use GitNexus when available, current and relevant. Corroborate with source, manifests and documented contracts. Record observed and intended architecture separately. Missing graph edges cannot establish absence of use.
- **P1-07** Report scope, revision, change state, instructions, technologies, dependencies, commands, controls, tests, architecture, constraints, gaps and next profiles. Attach evidence and confidence to claims. Distinguish active, configured, declared, unverified, conflicting, potentially obsolete and verified retired technologies. Discovery never authorizes removal.
- **P1-08** Keep results in memory by default. Persist only authorized, non-sensitive evidence. Reuse after checking the relevant source, policy, tools and environment. Uncertainty blocks only dependent decisions.

## Phase 2. Engineering standards and rule selection

Produce a Repository Engineering Standards Proposal for each applicable component.

- **P2-01** Apply common engineering principles through stack-specific rules. Preserve established controls that work. Evaluate native capabilities before suggesting a migration or dependency.
- **P2-02** Evaluate all twelve categories below. Explain inapplicable categories and distinguish unavailable evidence from missing controls.
- **P2-03** Aim for strict supported checking, zero unresolved actionable warnings and no new unapproved debt. Preserve stricter existing requirements. Adapt adoption to risk and maturity.
- **P2-04** Define rules in a machine-readable form with a stable ID, category, scope, versions, risk, approved alternative, enforcing tool, entry point, evidence, baseline treatment and exception policy. A rule needs a legitimate path to compliance.
- **P2-05** Track severity (critical, high, medium, low, informational), enforcement (block, warn, report, advisory, disabled) and adoption (immediate, new violations, changed scope, progressive, evaluation, inapplicable) independently. A severe risk can have an unreliable detector.
- **P2-06** Compose language, framework, platform and capability profiles. Resolve overlaps once. Preserve applicable authority and report conflicting requirements before dependent implementation.
- **P2-07** Prefer prevention through design, then compiler checks, native lint rules, behavioral verification, justified custom controls and documented review. Keep one authoritative implementation for each check.
- **P2-08** Calibrate complexity using control flow, nesting, length, parameters, dependencies and change risk together. Treat size thresholds as review signals. Reject refactors that merely move complexity.
- **P2-09** Consult version-relevant official guidance, release notes, existing policy and appropriate specialist resources. Use Modern Web Guidance for web decisions where applicable. Document unsupported cases and uncertainty.
- **P2-10** Propose what to preserve, extend, consolidate, investigate or introduce. Explain adoption cost, dependencies, expected changes and proof. Planning does not modify the repository.

| Category | What to evaluate |
| --- | --- |
| ES-01 Language and compiler | Strictness, nullability, contracts, conversion safety and target compatibility |
| ES-02 Formatting | One formatter per source type, encoding, significant whitespace and scoped adoption |
| ES-03 Static analysis | Correctness, async failures, unsafe patterns and diagnostic suppression |
| ES-04 Architecture and dependencies | Direction, cycles, public interfaces, lockfiles, provenance, licenses and provider boundaries |
| ES-05 Maintainability | Responsibilities, cognitive and cyclomatic complexity, coupling and readability |
| ES-06 Dead code and duplication | Verify dynamic consumers, external APIs and shared reasons to change before consolidation |
| ES-07 Framework practices | Lifecycle, state ownership, native capabilities, accessibility and platform conventions |
| ES-08 Performance and resources | Comparable workloads, latency, allocations, cleanup and bounded operations |
| ES-09 Security and privacy | Trust boundaries, access checks, secret handling and sensitive output |
| ES-10 Behavioral verification | Critical journeys, failures, isolation, meaningful coverage and missing cases |
| ES-11 Automated enforcement | Hook activation, CI coverage, reproducibility and bypass resistance |
| ES-12 Governance | Authority, instructions, exception records and retirement conditions |

## Phase 3. Existing repositories and debt reduction

Produce a Progressive Engineering Adoption Plan. Separate establishing history from changing it.

- **P3-01** Adopt a reviewed quality ratchet. Prevent new and reintroduced violations immediately within approved scope. Fixing one finding never buys permission for a different one.
- **P3-02** Separate control configuration, individual historical violations and measurements. Record the trusted revision, scope, policy, tool versions and comparable workload conditions.
- **P3-03** Prefer reliable tool fingerprints. Otherwise combine rule, component, relative path, symbol, normalized construct and structural context. Preserve occurrence counts and match one-to-one. Use line numbers for navigation. Verify moves, reject copies and review ambiguity.
- **P3-04** Classify findings as immediate remediation, eligible history, investigate, false positive, inapplicable, approved exception or external blocker. Existing mandatory privacy, security, data and release protections remain binding.
- **P3-05** Review consequential or ambiguous cases individually. Group homogeneous findings by cause and scope while retaining identities. Sample for calibration. Sampling cannot certify every consequential finding.
- **P3-06** Protect policy, baselines, exclusions, thresholds, scripts and test selection. Separate inspect, compare, adopt, retire, reconcile and verify operations. Never regenerate history to pass. Compare against the trusted integration base and preserve independently retired entries across merges.
- **P3-07** Apply current standards to new and rewritten logic. Prevent worsening in existing code. Preserve verified moves and track unrelated historical issues separately. Avoid forcing whole-file cleanup for a small edit.
- **P3-08** Limit automation to authorized, low-risk, verifiable changes. Check side effects even for mechanical fixes. Plan behavioral, architectural and consequential changes according to impact and authority.
- **P3-09** Prioritize severity, reach, frequency, regression risk, operating cost, remediation effort and confidence. Use P0 for urgent harm through P4 for advisory findings. Report risk independently of volume.
- **P3-10** Prefer portable, versioned repository-local records and readable summaries using existing conventions. Exclude source secrets, private content, machine paths and transient logs. Keep sensitive evidence in approved custody.
- **P3-11** Reduce debt through related work and dedicated remediation. Retire verified fixes. Avoid quotas and unrelated rewrites. Compare tool upgrades on identical source to separate new defects from newly detected history.
- **P3-12** Exercise additions, copies, moves, retired findings, policy weakening, merged improvements and measurement regressions. Compare deterministic findings exactly and use measured tolerances for variable metrics.

**Worked comparison.** With 1,000 reviewed findings, correcting 25 and adding 20 leaves 975 historical and 20 new. Reject the change despite the lower total. If a tool update exposes an old violation on unchanged source, review its disposition separately before changing the baseline.

## Phase 4. Automated enforcement, hooks and CI/CD

Produce an Automated Enforcement Plan. Apply changes only within the requested implementation scope.

- **P4-01** Layer feedback across editors, agent controls, commits, pushes, independent candidate validation and release where supported. Early checks cannot substitute for required acceptance.
- **P4-02** Define each check once with scope, authoritative configuration, invocation, expected outcome, failure policy and reproduction instructions. Reuse existing native commands.
- **P4-03** Map discover, doctor, staged, affected, full, candidate, release, audit and baseline responsibilities onto existing workflows. Names are illustrative. Installation and deployment are separate actions.
- **P4-04** Preserve functioning hook managers. Prefer Lefthook for compatible new installations after evaluating native options, host support, cost and dependencies. Honor restrictions on hooks.
- **P4-05** Prioritize pre-commit for fast staged checks and pre-push for actual outgoing revisions. Add other events only for a demonstrated need. Account for initial commits, new branches, deletions and multiple ref updates.
- **P4-06** Check by default. Offer explicit scoped fixes. Preserve proven authorized auto-format behavior. Never silently restage, stash, suppress or rewrite unrelated work.
- **P4-07** Check staged bytes even for partial staging, renames, spaces and Unicode. Use a consistent project snapshot for context-dependent checks or defer them to a mandatory later gate.
- **P4-08** Combine native dependency information, contracts, Git changes and applicable GitNexus evidence. Broaden checks as confidence falls. Include consumers of shared configuration and contracts. Never treat unknown scope as an empty pass.
- **P4-09** Validate the exact source, base and intended merge tree against trusted policy. Replan if inputs change. Respect local-only, hosted, hybrid, custom, hook-only, no-CI and non-Git environments. Never force provider migration, enable jobs, spend money or deploy by implication.
- **P4-10** Use project instructions, narrow agent hooks for reliable action interception and independent resulting-code checks. Keep rules effective for human contributors and other tools.
- **P4-11** Compare previous and proposed enforcement for lost scope, weakened thresholds, missing tests, ignored failures and new exclusions. Exercise known failure cases against policy changes.
- **P4-12** Measure cold and warm feedback. Reuse verified results only for matching inputs, artifacts, policy, fixtures and targets. Parallelize isolated work, coordinate shared resources and preserve mandatory fresh checks. Treat speed goals as tunable.
- **P4-13** Reuse or provide a doctor check for prerequisites, activation, configuration, scope and platform readiness. Distinguish ordinary development availability from a blocked release target.
- **P4-14** Prove valid and invalid behavior through the actual entry point. Exercise hook bypass in isolation, safe repeat setup, missing prerequisites, subdirectories and supported clients. Retain unrelated edits and hooks.

## Phase 5. Verification, calibration and exceptions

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

**Result vocabulary.** Pass requires the applicable outcomes and cleanup evidence. Fail records observed wrong behavior. Blocked names missing prerequisites or evidence. Not applicable requires a reason. Preserve the original failure. Report partial coverage separately. Retain existing tests and complete critical journeys. Follow the [playbook’s verification rules](../AGENTS.md) for any permanent test addition.

## Phase 6. Ongoing maintenance

Produce an Engineering Standards Maintenance Report with the affected scope, changes since comparable evidence, risk and next actions.

- **P6-01** Reassess on relevant events or explicit requests. Ordinary enforcement runs through existing tools. No permanent service, recurring agent or schedule is required.
- **P6-02** Route technology upgrades, architecture changes, quality drift and incidents to affected controls and consumers. Avoid unrelated audits.
- **P6-03** Version the skill independently of approved repository policies. Propose changes to each under its own authority.
- **P6-04** Check authoritative guidance for supported versions. Classify required, recommended, optional, experimental, deprecated and unsupported practices. Verify native alternatives before replacing dependencies.
- **P6-05** Compare intended and observed controls. Separate approved evolution, improvement, regression, configuration or environment drift, obsolescence and unverified changes.
- **P6-06** Track existing, new, reintroduced, concentrated and aging debt. Reconcile fixes, changed coverage, false positives and retired components separately.
- **P6-07** Investigate recurring mistakes at their source. Prefer an API or architecture that prevents misuse, then targeted checks and regression proof.
- **P6-08** Review support, licensing, necessity, accuracy, installation risk, exceptions, duplicated work and validation latency. Preserve equivalent coverage when consolidating tools.
- **P6-09** Report category health and trends with critical gaps prominent. Optional scores disclose assumptions and weights. Never let a score override a blocker.
- **P6-10** Keep session results transient by default. Reuse repository-owned standards and authorized evidence. Avoid mandatory external accounts or historical databases.
- **P6-11** Compare source, policy, environment, component and tool inputs before incremental reassessment. Broaden only where evidence is stale or scope is uncertain.
- **P6-12** Honor organization, repository and component authority. Scheduling and shared profiles are optional. Separate unrelated findings from the current task.

## Phase 7. Skill architecture and evaluation

Develop the source in this playbook. Keep source, installed copy and controls in a target repository independently verifiable.

- **P7-01** Use one modular skill with progressive disclosure. Keep essential constraints and routing in `SKILL.md`. Load references, profiles, templates and schemas only for demonstrated needs.
- **P7-02** Use `repository-engineering-standards` as the skill name and “Repository Engineering Standards” as its display name. Use valid Codex frontmatter and compatible display metadata.
- **P7-03** Activate for explicit requests and clear repository-wide standards work. Skip ordinary file fixes, feature development, single reviews and routine execution of existing checks.
- **P7-04** Support Assess, Plan, Implement, Verify, Maintain and Remediate. Assess, Plan and Maintain start read-only. Scope all verification side effects and mutations to existing authority.
- **P7-05** Compose profiles by language, framework, platform and capability. Each explains applicability, native controls, relevant version limits, verification and common misclassifications.
- **P7-06** Prioritize TypeScript, JavaScript, Python, Dart, SQL, React, Flutter, Node.js, Fastify, web, mobile, backend, desktop, workspaces, identity, data and AI. Extend by evidence. Research unfamiliar stacks and state capability limits.
- **P7-07** Use small deterministic utilities for repetitive inventory, comparison and evidence validation. Keep interpretation and trade-offs with the agent. Prefer native enforcement. Provide a read-only fallback if helpers are unavailable. Never impose the skill’s runtime on a target project.
- **P7-08** Aim for a short description and roughly 800–1,500 words in the entry point. Group repeated findings, retain inspectable detail, reuse fresh evidence and measure context costs. Stop when the requested evidence is sufficient.
- **P7-09** Keep specialist integrations optional. Consult [local CI preflight](../skills/local-ci-preflight/SKILL.md) for relevant validation integration and [production code quality](../skills/production-code-quality/SKILL.md) for scoped analysis. Evaluate compatible assessment helpers where available. Avoid circular routing, implicit installation and dependence on machine-only skills.
- **P7-10** Use the [playbook installation process](../INSTALL.md) and [contribution guidance](../CONTRIBUTING.md). Verify source, packaging, installation and discovery separately. Keep private paths and live data out of public material.
- **P7-11** Run controlled fixtures before authorized read-only pilots. Measure activation, discovery, implementation, enforcement, safety and efficiency. Report unsupported environments explicitly.
- **P7-12** Bound version 1.0 to the approved lifecycle. Exclude a new CI runner, centralized monitoring, mandatory provider, automatic upgrades and unsolicited rewrites. Version persistent schemas separately. Migrate only with authority, preserved history and verified equivalent protection.

## Working contract

| Mode | Return to the requester |
| --- | --- |
| Assess | Evidence-backed inventory, maturity, conflicts, confidence and unexamined scope |
| Plan | Applicable rules, adoption strategy, enforcement locations, costs and proof requirements |
| Implement | Authorized changes, preserved controls, verification results and remaining gaps |
| Verify | Reproduction steps, expected and observed outcomes, valid alternatives and scope limits |
| Maintain | Comparable changes, drift, exceptions, obsolete controls and prioritized recommendations |
| Remediate | Scoped fixes, retired findings, remaining debt and regression evidence |

Keep ordinary reports in the conversation unless a durable output is requested or required. Preserve revision and scope, use redacted evidence, identify blocked items precisely and separate verified results from proposals. The [implementation checklist](repository-engineering-standards-checklist.md) defines the delivery sequence and evaluation scenarios.
