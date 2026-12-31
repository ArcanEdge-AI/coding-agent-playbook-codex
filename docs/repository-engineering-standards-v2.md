# Repository Engineering Standards v2.0 | Design specification

**Status** · Approved design. The 80 original decisions and 126 subsequent recommendations are approved inputs. The synthesis, delivery sequence and verification cases are approved. Follow the checklist for implementation evidence. Distribution and target adoption remain separate.

[Implementation checklist](repository-engineering-standards-v2-checklist.md) · [Decision crosswalk](#decision-crosswalk) · [Original specification](repository-engineering-standards.md) · [Prior evaluation](repository-engineering-standards-evaluation.md)

## Outcome and boundaries

A maintainer should be able to answer four questions from one scoped assessment. What changed? Which protections apply? Which results are trustworthy for this candidate? What remains before the requested decision? Lead with the highest consequential gap and the smallest next action. Stop when the evidence answers the question.

Retain the seven original phases, all twelve ES categories, the six modes and all original decision IDs. The original specification remains normative for detail. The crosswalk below records how each later recommendation refines those requirements. A refinement adds a case, constraint or proof obligation to its assigned capability. It never silently withdraws a safeguard. Escalate genuine policy conflicts before dependent work. Keep the original checklist and historical evidence intact.

Use one skill named `repository-engineering-standards`. Keep its display name, activation boundaries, short entry point and progressive references. Prefer roughly 800–1,500 words at entry and measure routine context cost. Load only the relevant profiles. No new CI server, universal command language, mandatory hook product, paid service, persistent agent, global policy change or general rewrite. The project retains local, hosted, hybrid, custom, hook-only or absent CI. No Git, no remote or a forbidden hook limits particular claims only.

| Mode | Start and deliver |
| --- | --- |
| Assess | Read-only inventory, controls, evidence, confidence, contradictions and unexamined scope |
| Plan | Read-only options, priorities, adoption cost, proof, migration and rollback |
| Implement | Only authorized controls, scoped verification and recovery instructions |
| Verify | Name the exact claim and target. Inspect first. Execute only understood, authorized actions |
| Maintain | Read-only comparison, evolution, exceptions, duplication and decisions |
| Remediate | Correct authorized findings, verify consumers and report retired and remaining debt |

Routine feature work, isolated reviews and running existing checks keep their existing routes. Never treat approval of this design as authority to change another repository. Keep installation, publication, service access, spending, data operations and release separately scoped.

## Starting point and delivery gaps

Baseline `30df7f7baf9d584da8260e80c7673d69afcc13f2` includes the [current skill](../skills/repository-engineering-standards/SKILL.md), seven references, display metadata and three helpers. Earlier evidence applies only to the behavior it exercised.

| Existing surface | Preserve | V2 work or proof still required |
| --- | --- | --- |
| [Inventory](../skills/repository-engineering-standards/scripts/inventory.py) | Metadata-only discovery and explicit gaps | Component ownership, roles, source states and input provenance |
| [Static audit](../skills/repository-engineering-standards/scripts/audit.py) | Eight signals, default and explicit routes, skip and limitation reporting | Trace effective consumers, implicit inputs, actual file coverage, settings and selection drift |
| [Comparison](../skills/repository-engineering-standards/scripts/compare.py) | Normalized one-to-one debt comparison, moves and retired identities | Establish comparability, expose scope and policy changes, distinguish tool drift and verify real entry points |
| [CLI regression cases](../tests/repository_engineering_standards_e2e.py) and original evaluation | Existing fixtures, metadata fallback and failure cases | Cross-stack evidence, candidate identity, lifecycle and false-pass cases in the checklist |
| Existing project commands, hooks and CI | Native enforcement, ownership and trust boundaries | Map overlap and missing guarantees. Prove equivalent protection before changing an entry point |

The static audit reports `lint_variants`, `rule_enforcement`, `staged_protection`, `untracked_inputs`, `broad_exclusions`, `environment_relaxation`, `acceptance_drift` and `unreferenced_controls`. Retain these names and schema 1 contracts. An empty signal list or a zero collector exit code establishes no acceptance result. Version incompatible records independently, support old reads and migrate persistent data only with approval, preserved originals and tested rollback.

## Evidence and trust model

1. Resolve the requested decision, applicable instructions, target, component roots, consumer boundaries, maturity, permitted reads, delivery model and trusted policy. Separate declared, pinned, resolved, CI and observed tool versions.
2. Begin with metadata. With source-read authority, inspect declarations and scripts as data. Respect Git bans and linked boundaries. Never read secret values, execute repository code, change the index, install packages, activate hooks, start services or write reports during discovery. A metadata-only request stops before source inspection.
3. Trace evidence from caller through wrappers, working directory, settings, selectors and native tools to the files, behavior and exit status they govern. Include policy pins, setup, documentation and approved external callers. An index is supplementary. Use GitNexus where current and relevant. Where unavailable, corroborate via source, manifests and native evidence. Preserve conflicts and omissions.
4. Distinguish direct observation, static inference and unknown. Use high confidence for corroborated execution on the relevant candidate, medium for matching declarations and low for a lone hint. State the evidence and the smallest proof needed. Mark unsupported profiles explicitly.
5. Before any authorized executable proof, inspect transitive effects, isolate inputs, constrain permissions, resources and costs, and define success, cleanup and stop conditions. No unapproved external calls or paid fallback. Preserve failures and evidence custody. Keep transient findings in memory unless persistence is authorized or required.

### Minimum logical records

Use existing native representations where sufficient. These are interoperability requirements for reported evidence, with no prescribed database or required target files. Keep unknown values explicit and give reasons for absence. Never serialize raw private content, credentials, local machine paths or unrestricted logs.

| Record | Required information |
| --- | --- |
| Snapshot | Schema, component, platform, source kind, revision or content identity, target/base/tree as applicable, scope, trusted policy, toolchain, environment profile, completeness and gaps |
| Control | Stable ID, ES category, semantic version, purpose, role, supported versions, owner, inputs, consumers, command, dependencies, risk, adoption, enforcement, maturity, calibration, lifecycle, alternatives, baseline and exception policy |
| Observation | Control, snapshot, occurrence identity, expected and observed behavior, reachable entry, confidence, safe evidence reference, limitations, impact and next proof |
| Exception | Narrow control and location, reason, alternatives, affected risk, compensation, authority, status, review trigger, expiry if mandated and removal condition |
| Validation plan | Operation, candidate, trusted base, selected and omitted checks with reasons, prerequisites, applicable platforms, side effects, limits, owner, acceptance and reuse conditions |
| Result | Check and plan identities, actual inputs, invocation and tool identities, timing, expected and observed tests, outcome, new or reused evidence and its origin, cleanup, failure category, freshness and next action |

Machine-readable output must distinguish absent, empty, unknown and inapplicable. Reject malformed identities, conflicting duplicates, missing required results and incompatible versions for acceptance. Report unaffected facts. Preserve original evidence when a derived verdict changes.

## Consolidated operating rules

### 1. Discovery, completeness and impact

Compare only requested states. When relevant separate trusted integration base, current commit, effective Git index, working copy and proposed merge. Name the revision and differences. Without Git use immutable file inventories and disclose unavailable history. Existing untracked work alone is no defect. Distinguish a local reference, an omitted staged dependency and a demonstrated clean-build failure. A committed snapshot with zero untracked files cannot prove completeness.

Trace tracked, ignored and untracked paths without collecting private contents. Resolve imports, aliases, package exports, workspaces, routes discovered by convention, links, fixtures, test registration, assets, case sensitivity, generated clients, migrations and configuration keys. Verify manifest and lock agreement, tool versions, installation behavior, generated artifact provenance and source ownership. Classify inputs as committed, restored, reproducibly generated, securely provisioned, temporary or unresolved. Verify both generated output drift and regeneration as appropriate.

For applicable production targets require evidence of source completeness, environment restoration, clean build and required behavior. Assess byte-identical artifacts separately where justified. Verify fresh and supported upgrade paths on isolated synthetic databases. Include permissions, integrity, rollback and application consumers. Never infer authority over live data. Compare required test identities and assertions, including hidden skips, substitutions, duplicates and empty selections. Report unknowns for unsupported platforms.

### 2. Rules and responsibility

Apply ES-01 through ES-12 from the original specification per component. Use observed responsibilities to select client, server, mobile, integration, test, development script, validation automation, operational script, configuration, database, infrastructure, documentation, asset and generated profiles. A directory name is a hint. Classify mixed repositories independently and reconcile shared contracts. Prefer eliminating misuse architecturally, then compiler or native controls, maintained tools, scoped custom detection and justified manual review.

| Evidence of stack | Prioritize | Distinguishing proof |
| --- | --- | --- |
| JS/TS, React, Node.js, Fastify, web | Compiler projects, effective lint rules, boundaries, accessibility and framework discovery | Real API route inside a test-named folder, approved client data refresh, correct resource cleanup |
| Dart, Flutter and mobile hosts | Analyzer, package resolution, native build and asset tooling | Named routes, platform links, case-sensitive assets, installed journey separate from widget tests |
| Python, backend, scripts and desktop | Native package, typing, lint, test and packaging contracts | Import alias, operational script failure propagation, platform-specific packaging |
| SQL, infrastructure, identity, data and AI | Migration history, schemas, policy, isolation and provider boundaries | Fresh and upgrade states, synthetic accounts and safe simulated provider calls kept distinct from live qualification |
| Other or emerging stacks | Existing native contracts and version-specific primary guidance | Explicit unsupported cases and manual proof without imposing the helper runtime |

Use Modern Web Guidance for applicable web decisions alongside official framework documentation. Recheck versions when behavior matters. Consult optional specialists only for real gaps. Reuse local CI preflight for integration, code quality for scoped analysis and legacy retirement for uncertain consumers. No recursive routing or mandatory external account.

Map standard, changed, staged, full and explicit fix operations onto one authoritative implementation per technology. Retain public interfaces with supported callers. No automatic semantic fixes. Apply strict new-work rules and calibrated actionable warnings consistently. Reserve experimental diagnostics for an explicit advisory channel. Classify logging by responsibility and protect private output everywhere.

For React evaluate immutability, memoization, stable components, synchronous state updates, dependency correctness, semantic interaction, approved data access and lifecycle cleanup. Compare native and custom coverage. A name match cannot prove data access or disposal. Distinguish intentional external synchronization from derived state. Check resource and handler identity. Never insert an empty dependency array blindly.

### 3. Coverage, baselines and exceptions

Record verified, configured, partial, exempt, missing or unknown per applicable control and file group. Report the eligible population, distinct covered paths, newly lost and gained identities, exemptions and unexplained gaps. Evaluate global ignores before later overrides, negations, inherited configs, script flags and actual native file lists. Keep packaging, linting, type checks, test discovery, execution, behavioral coverage and line coverage separate. An independent check earns credit only for equivalent behavior and scope.

Aim to classify all relevant first-party files. Every applicable role needs an identified protection or explicit gap. Review targeted exclusions, stale rules, unused suppressions and controls with zero eligible files. Require justified alternatives for generated or external files. Exclude no application entry point solely because of its path. Reject unapproved coverage loss even when totals improve.

Keep severity, enforcement, adoption, maturity, calibration and lifecycle separate. Use the original P2 and P5 scales. Test a failing example, a valid alternative and a near miss before blocking on a new detector. Record precision among reviewed cases and missed known violations with denominators. Protect existing mandatory requirements throughout calibration.

Fresh projects start at zero unresolved actionable findings. Established projects use reviewed individual history. Compare fingerprints one-to-one across moves, copies, fixes, recurrence and concurrent retirements. Line numbers aid navigation. A lower count never pays for a new violation. Apply current standards to rewritten logic, preserve unrelated history and distinguish tool discoveries from new defects on identical source. Keep existing safety obligations binding. Inspect, compare, adopt, retire and reconcile separately. No automatic baseline expansion, silent suppression or blanket exception. Prefer a lightweight registry for custom policy and exceptions over duplicating upstream defaults.

### 4. Commit and delivery integrity

Preserve installed hooks, order and existing authorized formatting. Prefer native options or compatible Lefthook for new installations after evaluating project constraints. Never replace a working manager solely for uniformity. Validate by default. Require explicit scope for edits, automatic staging or setup. Confirm agent ownership before staging. Prefer simple conventional messages where useful. Require a message hook only for a demonstrated consumer.

Read the effective index, including initial commits and partial changes. Use safe path handling for spaces, Unicode, renames and deletions. Check exact bytes for syntax, secrets, formatting, policy changes and confirmed missing dependencies. Use coherent staged context or require a later independent check for cross-file proof. Leave unrelated work intact through interruption. Check every outgoing ref and applicable range, including new branches, rewrites and deletion handling. Recheck the candidate independently of hooks. Installation requires explicit trust, a health check, repeatability and reversible restoration of prior behavior.

### 5. Validation, environment and performance

Map existing commands into an explainable plan. Preserve project-native interfaces. Support discovery, readiness, planning, execution, status, explanation, authorized retry, baseline, audit and release verification. Early feedback, commit, push, candidate, merge, deployment, environment verification and publication remain distinct. Never infer the next authorization from a pass.

Resolve applicable checks from the trusted base and proposed delta. Include policy, custom tooling, test discovery, shared contracts, dependencies and platforms. Compare the effect of changed selectors with the trusted path. Expand uncertain scope and report cycles or unresolved prerequisites. Recheck source, target, merge parents and resulting tree before acceptance. A moved target requires replanning.

Use existing runners. Run cheap prerequisites first. A failed dependency blocks descendants. Independent useful work can proceed within authority and capacity. Assign one owner per execution. Respect active locks, isolation, allowed workers, time, memory, CPU, disk, cleanup reserve, network, evidence and fee limits. Never interrupt another task, invoke a paid fallback or weaken the requirements to recover.

| Check state | Meaning for acceptance |
| --- | --- |
| PLANNED, READY, RUNNING | Pending, with prerequisites and owner |
| PASSED | All expected outcomes, required assertions and cleanup verified |
| FAILED | Observed wrong result, including a required cleanup failure |
| BLOCKED | Prerequisite, authority, tool or required evidence unavailable |
| INCOMPLETE, CANCELLED | No acceptance credit. Preserve partial evidence and the reason |
| STALE | Inputs or freshness changed. Replan affected checks |
| NOT_APPLICABLE | Exclude only with a recorded policy and scope reason |

Reused is provenance, never an outcome. Reuse requires compatible source and transitive inputs, command, tests, trusted rules, exclusions, baseline, toolchain, environment, fixtures, target, artifact and freshness. Never bypass mandated fresh runs. A clean run bypasses incremental analysis caches. Missing, substituted, skipped or unexpected required cases, suppressed failures and empty required scopes prevent acceptance. Report actual deployment and publication separately.

Keep policy invariant for equivalent inputs. Trace inherited and explicit settings through wrappers to resolved rules and exit behavior without disclosing sensitive values. Vary resources, diagnostics, caches and appropriate scope. Verify alternative checks before accepting any conditional suppression. Measure cold and warm time, peak aggregate memory, workers, coverage, findings and repeated work on comparable inputs. Treat performance targets as measured objectives. Optimize duplicate work, project boundaries, caching, partitioning and capacity before changing tools. A faster result with missing protection fails equivalence.

Distinguish source, test, infrastructure, configuration, dependency, resource, external, authority and unknown failures. Preserve the first outcome. Require a plausible recovery, applicable retry budget and safe side effects. Stop unchanged attempts on deterministic or unexplained repeated failure. Reassess recurring failures at their source. Keep product outcomes fixed while tracking verification blockers separately.

### 6. Maintenance and retirement

Generate a control inventory from evidence. Follow direct and transitive consumers, manually supported paths, implicit discovery, integrity hashes, fixtures, approved external callers and historical purpose. Distinguish duplicated declarations, implementations and executions from independent verification. Compare detection, licensing, support, security, cost, portability and operational burden before recommending a replacement.

Record lifecycle as proposed, evaluating, advisory, enforced, specialized, deprecated, superseded or retired. Recommend preserve, improve, consolidate, replace, deprecate, retire or investigate with evidence. Missing callers alone warrant investigation. A verified replacement must preserve unique behavior, negative cases and supported platforms. Migrate known consumers, pins, documentation and tests. Keep compatibility only for a demonstrated obligation. Verify the public path and rollback. Removal requires authority. Data, recovery records and historical evidence have independent retention decisions.

Assign each workaround a reason, affected versions and removal condition. Keep investigation artifacts separate from permanent tooling. Derive reports from existing controls and keep policy, implementation, product outcomes, operational history and release authority distinct. Trigger scoped reassessment on upgrades, incidents or drift. No implicit schedule. Report critical gaps, changed coverage, debt movement, false positives, repeated work and unknowns before optional scores.

## Decision crosswalk

Each F identifier follows the approved recommendation order within its finding. The P column links the closest original requirements. The final column gives one primary delivery step. Cross-cutting proof may be reused by later steps. The [checklist](repository-engineering-standards-v2-checklist.md) assigns each P decision independently, including original obligations with no new recommendation. The two views describe the same work.

### F1. Lint architecture (12)

| ID | Approved intent | Original anchors | Step |
| --- | --- | --- | --- |
| F1-01 | Keep one authoritative configuration per applicable technology and inherit shared rules. | P2-01 P4-02 | 04 |
| F1-02 | Expose a common validation interface through existing project commands. | P4-03 | 12 |
| F1-03 | Map lint, changed, staged, full and explicit fix operations to the same policy. | P4-03 | 04 |
| F1-04 | Migrate supported callers before retiring redundant commands. | P5-10 | 13 |
| F1-05 | Replace arbitrary warning budgets with enforceable findings. | P2-03 | 09 |
| F1-06 | Use verified individual baselines for existing debt and reject new debt. | P3-01 P3-03 | 09 |
| F1-07 | Start fresh repositories at zero unresolved actionable errors and warnings. | P2-03 | 09 |
| F1-08 | Organize rules by responsibility under authoritative entry points. | P2-06 | 04 |
| F1-09 | Detect unnecessary React effects where React applies. | P2-07 P7-06 | 08 |
| F1-10 | Optimize resources without reducing correctness or accessibility. | P4-12 | 11 |
| F1-11 | Integrate existing local CI where present and preserve the delivery model. | P4-09 | 12 |
| F1-12 | Demonstrate rejection of violations and acceptance of legitimate neighbors. | P5-01 | 08 |

### F2. Rule enforcement (14)

| ID | Approved intent | Original anchors | Step |
| --- | --- | --- | --- |
| F2-01 | Reject new confirmed unapproved violations. | P3-01 | 09 |
| F2-02 | Enforce zero unresolved actionable warnings for new repositories. | P2-03 | 09 |
| F2-03 | Preserve individually verified history in established repositories. | P3-02 P3-03 | 09 |
| F2-04 | Classify risk independently from detector reliability. | P2-05 P5-03 | 08 |
| F2-05 | Promote reliable React correctness checks to blocking enforcement. | P5-06 | 08 |
| F2-06 | Detect derived-state synchronization and unnecessary effects. | P2-07 | 08 |
| F2-07 | Enforce data-access boundaries and reject unauthorized direct requests. | P2-06 | 08 |
| F2-08 | Compare upstream and custom detection before consolidating overlaps. | P5-10 | 08 |
| F2-09 | Verify resource identity and cleanup where reliable. | P5-05 | 08 |
| F2-10 | Distinguish intentional every-render effects and prohibit blind dependency fixes. | P5-04 | 08 |
| F2-11 | Record custom rules, overrides, exceptions and migration decisions compactly. | P2-04 P5-09 | 08 |
| F2-12 | Reject unnecessary and unjustified suppressions. | P5-08 | 08 |
| F2-13 | Protect gates from unauthorized weakening by people and agents. | P3-06 | 09 |
| F2-14 | Require behavioral proof before making custom rules mandatory. | P5-01 P5-06 | 08 |

### F3. Hooks and commit integrity (16)

| ID | Approved intent | Original anchors | Step |
| --- | --- | --- | --- |
| F3-01 | Layer editor, commit, push, candidate and release protections. | P4-01 | 12 |
| F3-02 | Preserve functioning managers and prefer compatible Lefthook for new setups after evaluation. | P4-04 | 10 |
| F3-03 | Preserve the order and behavior of existing workstation hooks. | P4-04 | 10 |
| F3-04 | Require lightweight pre-commit checks where supported and adopted. | P4-05 | 10 |
| F3-05 | Validate exact staged bytes including partial staging. | P4-07 | 10 |
| F3-06 | Preserve unrelated index and working changes on success, failure and interruption. | P4-06 | 10 |
| F3-07 | Block confirmed missing staged dependencies. | P4-07 P4-08 | 05 |
| F3-08 | Protect credentials, private material and sensitive artifacts with redacted findings. | P1-05 P4-10 | 10 |
| F3-09 | Default to check-only hooks and explicit fixes and staging. | P4-06 | 10 |
| F3-10 | Verify ownership and intended commit scope before agents stage work. | P4-10 | 10 |
| F3-11 | Prefer lightweight Conventional Commits where compatible and mandate only for demonstrated value. | P4-05 | 10 |
| F3-12 | Check actual outgoing revisions and affected components. | P4-05 | 10 |
| F3-13 | Prohibit unauthorized bypasses and retain independent acceptance. | P4-09 P4-14 | 12 |
| F3-14 | Provide explicit reversible installation and activation diagnostics. | P4-13 P4-14 | 10 |
| F3-15 | Prove hook behavior through real isolated Git operations. | P4-14 | 10 |
| F3-16 | Reuse existing checks across layers and avoid duplicate infrastructure. | P4-02 | 12 |

### F4. Completeness and reproducibility (16)

| ID | Approved intent | Original anchors | Step |
| --- | --- | --- | --- |
| F4-01 | Reconstruct each accepted candidate from committed source and declared inputs. | P4-09 | 06 |
| F4-02 | Assess source, dependencies, configuration, assets, validation and build completeness. | P1-04 | 05 |
| F4-03 | Classify inputs by purpose, ownership and storage requirements. | P1-07 | 05 |
| F4-04 | Resolve missing dependencies across tracked, staged, untracked and ignored states. | P4-07 P4-08 | 05 |
| F4-05 | Include implicit routes, application links and framework conventions. | P5-05 | 05 |
| F4-06 | Isolate reconstruction from developer files and undeclared outputs. | P5-11 | 06 |
| F4-07 | Verify applicable manifests and lockfiles together. | P1-02 | 06 |
| F4-08 | Declare reproducible toolchains and inspect readiness without repair. | P4-13 | 06 |
| F4-09 | Classify generated artifacts individually and verify regeneration or drift. | P1-02 | 06 |
| F4-10 | Define configuration contracts and provision secrets separately. | P1-05 | 06 |
| F4-11 | Verify fresh and upgraded schemas, compatibility and integrity in isolation. | P5-11 | 06 |
| F4-12 | Check assets, resources, capitalization and required variants. | P5-05 | 05 |
| F4-13 | Verify expected test identities, discovery, fixtures and execution. | P5-01 | 06 |
| F4-14 | Require source, environment, build and behavior reproducibility where applicable and evaluate binary equivalence separately. | P5-02 | 06 |
| F4-15 | Scale validation to risk and reuse only compatible evidence. | P4-12 | 12 |
| F4-16 | Compare snapshots, identify implicit dependencies and route optional authorized build proof. | P7-07 | 05 |

### F5. Exclusions and coverage (16)

| ID | Approved intent | Original anchors | Step |
| --- | --- | --- | --- |
| F5-01 | Assign every relevant first-party file a validation path. | P2-02 | 07 |
| F5-02 | Classify by structure, framework role and actual consumers. | P1-04 | 04 |
| F5-03 | Detect application entry points hidden by generic ignores. | P4-11 | 07 |
| F5-04 | Compose responsibility-specific profiles with common correctness requirements. | P2-06 | 04 |
| F5-05 | Distinguish packaging exclusions from engineering coverage. | P4-11 | 07 |
| F5-06 | Define appropriate standards for tests and fixtures. | P7-05 | 04 |
| F5-07 | Differentiate development, validation and operational automation. | P7-05 | 04 |
| F5-08 | Validate configuration and detect policy regressions. | P4-11 | 07 |
| F5-09 | Include native mobile, database and infrastructure validation. | P7-06 | 04 |
| F5-10 | Preserve justified third-party and generated exclusions with alternative checks. | P1-05 | 07 |
| F5-11 | Record significant exclusions and temporary exceptions. | P5-09 | 08 |
| F5-12 | Detect unreachable overrides, contradictions, stale exclusions and empty selections. | P5-05 | 07 |
| F5-13 | Separate engineering control coverage from execution and behavioral coverage. | P5-07 | 07 |
| F5-14 | Reject unapproved reductions in effective coverage. | P4-11 | 07 |
| F5-15 | Roll out coverage progressively while protecting new work immediately. | P3-07 | 09 |
| F5-16 | Compare effective coverage and responsibility across revisions. | P7-07 | 07 |

### F6. Environment and performance (16)

| ID | Approved intent | Original anchors | Step |
| --- | --- | --- | --- |
| F6-01 | Separate engineering policy from execution strategy. | P4-02 | 11 |
| F6-02 | Preserve equivalent mandatory protection across comparable targets. | P4-09 | 11 |
| F6-03 | Prevent environment settings from silently disabling mandatory controls. | P4-11 | 11 |
| F6-04 | Set severity by responsibility where appropriate. | P2-06 | 04 |
| F6-05 | Enforce privacy-safe logging across environments. | P2-02 | 04 |
| F6-06 | Preserve React dependencies and accessibility checks regardless of project size. | P2-03 | 08 |
| F6-07 | Measure performance and resource baselines before tuning. | P4-12 | 11 |
| F6-08 | Remove duplicate work and inefficient configuration before changing requirements. | P6-08 | 11 |
| F6-09 | Validate caches and define invalidation triggers. | P4-12 | 11 |
| F6-10 | Partition affected work without losing complete acceptance. | P4-08 | 11 |
| F6-11 | Adapt workers, concurrency and memory to verified host and container capacity. | P4-12 | 11 |
| F6-12 | Support interactive, staged, affected, complete and clean execution profiles. | P4-03 | 11 |
| F6-13 | Detect conditional bypasses and verify compensating controls. | P4-11 | 11 |
| F6-14 | Track sustained performance drift on comparable workloads. | P6-05 | 14 |
| F6-15 | Classify failures and stop repeated recovery without evidence. | P6-07 | 12 |
| F6-16 | Trace settings, profile costs and compare equivalent coverage. | P7-07 | 11 |

### F7. Validation orchestration (18)

| ID | Approved intent | Original anchors | Step |
| --- | --- | --- | --- |
| F7-01 | Define one authoritative validation contract with prerequisites. | P4-02 | 12 |
| F7-02 | Reuse the same check implementation across applicable paths. | P4-02 | 12 |
| F7-03 | Map plan, execute, status and explain operations consistently. | P4-03 | 12 |
| F7-04 | Distinguish feedback, commit, push, candidate and release gates. | P4-01 | 12 |
| F7-05 | Stop dependent work on failed prerequisites while allowing useful independent work. | P4-08 | 12 |
| F7-06 | Combine changes, native resolution, contracts and current GitNexus evidence. | P1-06 P4-08 | 05 |
| F7-07 | Include engineering configuration and tools in impact analysis. | P4-11 | 12 |
| F7-08 | Verify exact source, target, merge candidate and trusted policy. | P4-09 | 12 |
| F7-09 | Require compatible inputs, environments, requirements and freshness for reuse. | P4-12 | 12 |
| F7-10 | Define machine-readable lifecycle states and results. | P5-02 | 12 |
| F7-11 | Deny acceptance for missing, skipped, empty, incomplete or mistargeted checks. | P5-01 | 12 |
| F7-12 | Classify failures and bound recovery and retries by evidence. | P6-07 | 12 |
| F7-13 | Reuse approved resource, time, cost and cleanup limits. | P4-12 | 12 |
| F7-14 | Derive routine evidence automatically and minimize manual packets. | P3-10 | 12 |
| F7-15 | Establish ownership, avoid overlapping runs and bound concurrency. | P4-12 | 12 |
| F7-16 | Preserve delivery model, authority, spending and release gates. | P4-09 P6-12 | 12 |
| F7-17 | Keep approved product outcomes separate from technical repairs and diagnostics. | P6-12 | 14 |
| F7-18 | Assess orchestration, consistency, reuse and delivery integrity through existing tools. | P7-07 | 12 |

### F8. Maintenance and retirement (18)

| ID | Approved intent | Original anchors | Step |
| --- | --- | --- | --- |
| F8-01 | Inventory significant controls with evidence. | P1-07 | 03 |
| F8-02 | Track proposed, evaluating, advisory, enforced, specialized, deprecated, superseded and retired controls. | P6-05 | 13 |
| F8-03 | Treat missing callers as grounds to investigate. | P5-10 | 03 |
| F8-04 | Trace direct, indirect, manual, implicit and external consumers. | P1-06 | 03 |
| F8-05 | Include integrity policies, fixtures and security dependencies. | P5-05 | 03 |
| F8-06 | Separate duplicate declarations, implementations, execution and independent assurance. | P6-08 | 13 |
| F8-07 | Consolidate equivalent controls while preserving unique protection. | P5-10 | 13 |
| F8-08 | Prefer architecture, compiler and maintained native controls. | P2-07 | 04 |
| F8-09 | Require specific added value for custom tooling. | P2-07 | 08 |
| F8-10 | Use evidence-based retirement and the retirement specialist where applicable. | P5-10 | 13 |
| F8-11 | Keep data, recovery and historical evidence under separate retention authority. | P3-10 | 13 |
| F8-12 | Record workaround purpose, supported conditions and removal criteria. | P5-09 | 13 |
| F8-13 | Assess necessity, compatibility, maintenance, security, licensing, cost and performance of tool dependencies. | P6-08 | 13 |
| F8-14 | Separate temporary agent artifacts from permanent infrastructure. | P6-10 | 13 |
| F8-15 | Assign documentation authority and detect stale instructions. | P6-05 | 14 |
| F8-16 | Prefer event-driven maintenance with optional reviews and no implicit schedules. | P6-01 | 14 |
| F8-17 | Report actionable health indicators with blockers prominent. | P6-09 | 14 |
| F8-18 | Assess lifecycles, redundancy, maintenance and safe retirement. | P6-08 | 13 |
