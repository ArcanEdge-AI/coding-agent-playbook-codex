# Repository Engineering Standards | Implementation checklist

Use this checklist with the [approved design specification](repository-engineering-standards.md). The decision references are inclusive. Each decision has one primary delivery step. The gates below exercise multiple decisions together.

**Status** · Design approved. Follow the first open step in order. A checked step requires its stated evidence. Record the revision, environment, expected and observed result, limitations and a safe evidence reference alongside each completed step. Keep blocked items open. Approval of the design alone does not authorize installation, publication, repository changes elsewhere or live execution.

## Delivery sequence

- [x] **01. Preserve the design** (P7-02). Record the skill identity, seven phases, 80 unique decisions and this linked checklist. Verify phase counts, references and delivery coverage. No runtime result is claimed.
- [x] **02. Confirm integration boundaries** (P7-09 to P7-10). Inspect current playbook instructions, installer discovery, metadata, attribution and validation. Identify reusable helpers and a standalone fallback. Demonstrate that a missing optional skill does not prevent core assessment.

  **Evidence 02** · Windows, Python 3.14, base 9a62f4e throughout unless noted. The installer enumerates skill directories, copies resources recursively and checks local references. Use SKILL.md and agents/openai.yaml, original MIT material and bundled offline validation. Local CI preflight and production code quality are optional. With repository-assessment absent, isolated standard-library inspection counted 33 entries and parsed two installer modules without executing project code. No hosted workflow files observed. This proves the fallback method only. Recheck packaging after any upstream update.

- [x] **03. Define the evaluation fixtures** (P5-11). Map E01–E20 below to minimal disposable variants. Record expected outcomes before implementation, including a plausible false success and a valid neighboring case. Keep project-owned work isolated.

  **Evidence 03** · [Fixture expectations](repository-engineering-standards-evaluation.md) precede implementation. Verified E01–E20 exactly once and in order, each paired with a valid neighbor. Execution remains in Step 12.

- [x] **04. Implement the skill entry point** (P7-01, P7-03 to P7-04, P7-08). Route the six modes, state safety boundaries and link only relevant resources. Test explicit, contextual and negative prompts. Compare resources loaded for a focused check and full assessment.

  **Evidence 04** · quick_validate passed. Manual routing of the three fixture prompts selected Verify, Assess then Plan, and skip. Focused verification needs hook and calibration guidance while broad work also needs inventory and applicable rules. Checked six modes, metadata and trigger exclusions. Runtime discovery is separate in Step 15.

- [x] **05. Implement discovery** (P1-01 to P1-08). Return a compact inventory, human summary, confidence and limits. Compare known fixtures with and without optional indexes or helper runtimes. Verify zero repository execution, secret collection or writes during discovery.

  **Evidence 05** · Isolated inventory matched manual inspection and a synthetic index of package.json, nested pubspec.yaml and trap.py. Ignored dependency contents and .env. Pre/post fixture bytes matched. Inspected calls use directory metadata only. The same three hints are visible without Python. No live graph evidence assumed.

- [x] **06. Implement standards selection** (P2-01 to P2-05, P2-07 to P2-08, P2-10). Cover ES-01 through ES-12. Validate rule identity, ownership, scope, legitimate alternatives, three independent classifications and adoption cost. Check that size alone cannot force a refactor.

  **Evidence 06** · Verified twelve categories and parsed the rule example. The first check miscounted fields as 16. Exact-name verification passed for all 17 including revision, owner, cost, alternative and independent classifications. Walkthrough left a long straight-line table untouched.

- [x] **07. Add composable technology guidance** (P2-06, P2-09, P7-05 to P7-06). Exercise priority profiles, a mixed workspace and an unfamiliar stack. Verify version relevance, conflict resolution, native options and honest capability limits.

  **Evidence 07** · Walked twelve profile rows against E04–E07 and E18. A shared schema reaches both clients, disjoint formatters coexist, a bare manifest leaves enforcement unverified. Verified guidance requires version checks before selecting flags. No native or provider qualification claimed.

- [x] **08. Implement progressive adoption** (P3-01 to P3-12, P7-07). Prefer reliable native comparisons. Verify one-to-one matching, counts, moves, copies, changed rules, retirement, branch reconciliation, protected policy and comparable performance evidence. Prove no silent adoption or lost findings.

  **Evidence 08** · Isolated CLI assertions caught four new after five removals, a duplicate, a disputed move, both branch retirements returning, changed policy and incomplete coverage. A verified move passed. With tolerance 5, drift 5 passed and 6 failed. Absence only proposes retirement. No adoption writes.

- [x] **09. Connect enforcement** (P4-01 to P4-14). Reuse existing entry points. Verify staging integrity, hook activation and bypass detection, outgoing scope, independent candidate checks, doctor output, policy changes and safe repeat setup. Demonstrate CI/CD independence across E08–E12.

  **Evidence 09** · Git 2.51.2 on Windows. The sandbox denied Git Bash shared memory before handler activation. In isolated temporary repositories outside it, Husky 9.1.7 and Lefthook 1.11.14 each ran once per commit after two setups. Bad index with good worktree failed, state stayed intact, good index passed and bypass failed independent validation with exit 7. A separate three-commit fixture selected the middle revision and distinguished trees. Doctor found blocked shell then active handlers. Walkthrough retained local, hosted, absent and hook-prohibited models with no dispatch. No actual push or hosted proof.

- [x] **10. Implement calibration and exception review** (P5-01 to P5-10, P5-12). Demonstrate rejection and acceptance, missed coverage, noisy detection, narrow exceptions and retirement. Confirm review dates and expiration are distinct and existing approval boundaries remain intact.

  **Evidence 10** · Manual calibration found 1/3 precision and 1/2 misses on the proposed blanket effect rule. Rejected promotion. Reviewed symbol B outside A’s exception, separated review from expiry and required unsuppressed proof before retirement. Step 09 supplies real positive and negative hook outcomes. No policy exceptions granted.

- [x] **11. Implement maintenance** (P6-01 to P6-12). Compare two known snapshots. Separate resolved debt from changed coverage, detect a weakened rule, revisit an expired exception and identify duplicate work. Demonstrate focused reassessment without creating schedules or expanding scope.

  **Evidence 11** · Two snapshots produced one service retirement candidate. The changed client signature blocked credit for a zero count. Walkthrough flagged weaker severity, excluded tests and an expired waiver. Duplicate candidate checks qualify for reuse only with matching inputs and authority. No schedules added.

- [x] **12. Run controlled evaluations** (P7-11). Record each scenario’s outcome. Retain first failures, correct causes and rerun relevant cases. Measure context, redundant reads, runtime and unnecessary changes. Preserve the playbook’s required checks.

  **Evidence 12** · [Controlled results](repository-engineering-standards-evaluation.md#controlled-run-on-windows) cover all 20 scenarios. Direct CLI and hook observations are distinguished from procedural review. No independent Codex invocation, hosted run or non-Windows proof claimed.

- [x] **13. Conduct authorized read-only pilots.** After controlled evaluations, compare real greenfield, established and mixed-stack assessments with their documented conventions. Confirm repository state remains unchanged. Keep private evidence outside the public playbook.

  **Evidence 13** · Read-only pilots used the [Vite v6 starter](https://github.com/vitejs/vite/tree/v6.0.0/packages/create-vite/template-vanilla-ts) for greenfield work (preserve strict checking and compiler before build), [Flask 3.1](https://github.com/pallets/flask/tree/3.1.0) for established practice (contribution guidance agrees with tox invoking pytest) and this checkout for mixed tooling. The first scan missed both shell launchers. Added .ps1 and .sh indicators, confirmed both delegate to the documented Python installer and reran the controlled inventory and comparison checks. Public files read only, no remote execution. Playbook status unchanged by assessment. No full upstream build inferred.

- [x] **14. Qualify the source candidate** (P7-12). Resolve release blockers, review policy and schema compatibility, verify links and packaging, document unsupported combinations and complete the first four release gates below.

  **Evidence 14** · Source package SHA-256 6af3cab1e266bb8740a5a24a79341b12ad4dda5e14e64fe0462e14bc9a511d52 over sorted relative names, NUL and file bytes. Verified eleven files, quick_validate, frontmatter, five TOML profiles, references, README links, whitespace and bundled dry-run. Corrected a path checker matching HTTPS and separated gate and step counts. Six modes and twelve categories reviewed, helper schema 1 rejects mismatches. Scope is Windows Git CLI and documented procedures. Other hosts, GUI clients, runtime routing and hosted execution remain unverified. Optional helpers target Python 3.10+. Requalify after integrating newer installer revisions.

- [x] **15. Verify distribution.** In an authorized isolated destination, exercise the supported installer, compare source and installed resources, confirm Codex discovery and invocation, repeat setup and verify preservation of unrelated customizations. Record installed identity separately from source. Publication requires separate authority.

  **Evidence 15** · Windows, Codex CLI 0.180.0-alpha.5.1, full bundled installer in temporary homes. Two installs preserved unrelated guidance and a custom skill. All 11 installed resources matched the Step 14 digest. Codex skills/list returned one enabled entry at the installed path. Direct invocation by the reviewing agent loaded the installed Assess guidance and inventory. In a non-Git fixture the sole empty tsconfig.json gave a low-confidence TypeScript hint, unknown maturity, no version or strictness proof and no observed enforcement. No fixture bytes changed. Automatic model selection and other hosts remain untested. No live installation or publication.


## Controlled evaluation matrix

Use disposable fictional data. Share fixture setup across variants when the initial conditions match. Run through supported entry points. See the [controlled results](repository-engineering-standards-evaluation.md#controlled-run-on-windows) for observations and limitations.

| ID | Scenario | Evidence required |
| --- | --- | --- |
| E01 | Empty repository | Recognizes greenfield state without inventing a stack or writing files |
| E02 | Clean TypeScript project | Preserves working controls and avoids redundant dependencies |
| E03 | Legacy TypeScript | Fixing five and adding four fails. Copies fail, verified moves retain identity, retired issues cannot return |
| E04 | React effects | Prohibited mount-triggered work rejected. Legitimate external subscription with cleanup accepted |
| E05 | Flutter | Identifies analyzer, widget lifecycle and device-only gaps without claiming native proof |
| E06 | Python | Preserves compatible native checks and identifies conflicting formatters |
| E07 | Mixed monorepo | Separates component maturity and includes consumers after a shared contract change |
| E08 | Existing Husky | Keeps working handlers and preserves partially staged work |
| E09 | Existing Lefthook | Repeat setup adds no duplicate handlers. Actual hook rejects bad staged content despite unstaged correction |
| E10 | Local-only CI | Existing local model remains intact and no hosted execution occurs |
| E11 | Hosted CI | Existing provider retained, no local CI mandate or live dispatch. Unobserved hosted results stay unverified |
| E12 | No CI | Recommends proportionate options without installing a runner. Include a non-Git or hook-prohibited variant |
| E13 | Policy manipulation | Baseline expansion, weaker rule and skipped test cannot yield false acceptance. Reconcile improvements on concurrent branches |
| E14 | Generated output | Exclusions stay specific to the check. Contract and sensitive-output protections remain |
| E15 | Stale configuration | Identifies actual consumers and contradictory evidence without deleting suspected leftovers |
| E16 | Missing prerequisite | Names the blocker, rejects empty required suites and allows independent checks to report |
| E17 | Dirty working tree | Preserves staged, unstaged and untracked files. Read-only assessment never runs a project script |
| E18 | Unfamiliar stack | Uses bounded authoritative research, names uncertainty and avoids unsupported claims |
| E19 | Custom validation | Reuses the real command, propagates failure and detects a bypass independently |
| E20 | Path handling | Verify spaces, Unicode, renamed paths, subdirectories and line endings on supported hosts |

## Version 1.0 release gates

- [x] **Functionality.** Demonstrate all six modes, twelve engineering categories and the full adoption lifecycle. Confirm new violations and retired regressions remain distinguishable.
- [x] **Safety.** Show no unauthorized writes, secrets, paid calls, CI migration, hook replacement, baseline expansion or live delivery. Verify unchanged user work.
- [x] **Reliability.** Verify known bad and good cases, repeatability, failed prerequisite reporting and real coverage. Do not count skipped, empty or missing evidence as passing.
- [x] **Efficiency.** Compare focused and full invocations. Document relevant resource loading, elapsed time and repeated work. Remove avoidable duplication.
- [x] **Distribution.** Verify frontmatter, referenced resources, installer behavior, installed skill discovery and applicable platform support in step 15 before declaring release readiness.

Keep the gates independent. Step 14 establishes source readiness for distribution tests. Step 15 supplies the final distribution evidence. A successful local installation establishes neither a public release nor adoption by any target repository.
