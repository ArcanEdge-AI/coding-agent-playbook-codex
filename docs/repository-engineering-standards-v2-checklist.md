# Repository Engineering Standards v2.0 | Implementation checklist

[Design specification](repository-engineering-standards-v2.md) · [Recommendation crosswalk](repository-engineering-standards-v2.md#decision-crosswalk) · [Original 80 decisions](repository-engineering-standards.md) · [Historical checklist](repository-engineering-standards-checklist.md)

**Status** · All 16 steps verified locally. Publication, global installation and target adoption remain separate. Evidence below uses Windows and Python 3.14.5 against the Step 01 base plus cumulative scoped edits unless specified. The original 80 decisions and 126 recommendations each have one primary assignment below. Counts track delivery steps. Historical passes remain historical.

## Operating agreement

Work in order on the first open step. Inspect current behavior first. Preserve an existing capability when it meets the stated proof. Change only demonstrated gaps. Each permanent case must catch a credible wrong outcome existing checks miss. Use the supported entry point and follow the [repository test policy](../AGENTS.md). Use synthetic isolated fixtures outside assessed projects. Never infer live, hosted, destructive, paid, installation or publication authority.

Check a step only after comparing expected and actual behavior, including the valid neighbor and required cleanup. Append one compact evidence line under that step with revision, platform, command or inspection, expected and observed results, limitations and safe receipt reference. Preserve failed attempts. Keep missing required evidence open. Record blockers under their parent step without adding tasks. Reopen only invalidated proof. Scope expansion requires an explicit decision.

## Delivery sequence

- [x] **01. Freeze scope and verify the starting point**

  **Primary decisions** · P7-01 P7-02 P7-03 P7-04 P7-08 P7-12

  Confirm the current source, installer, evaluation cases and local customizations against the design baseline. Record differences before editing. Freeze expected outcomes for the cases below.

  **Pass when** · Review the design and mapping. Confirm all 206 IDs resolve once, the six modes remain available and an ordinary feature request stays outside the skill. Record the exact revision selected for implementation.

  **Evidence 01** · Base `30df7f7baf9d584da8260e80c7673d69afcc13f2`. Only two new design documents. All 12 installed skill files matched normalized source. Static routing retained six modes and excluded ordinary features. Crosswalk check resolved 80 + 126 IDs exactly once. Frozen SHA-256 prefixes for original evaluation, approved design and checklist are `3f3044140d48`, `402bfe7ac1d2` and `320e071208e8`. Installer with Python isolated mode hid sibling imports. Normal bundled offline dry run passed. No live activation claim.

- [x] **02. Define compatible evidence and intake**

  **Primary decisions** · P1-01 P1-02 P1-03 P1-04 P1-05 P1-07 P1-08 P3-10 P7-07

  Extend inventory and discovery only where needed. Distinguish empty, mixed, ignored, unknown and inaccessible inputs. Preserve metadata-only mode and schema 1 readers.

  **Pass when** · Compare empty, nested, non-Git and linked fixtures. A trap script never runs. No secret values, external traversal, writes or index refresh. Old output remains readable and incomplete input cannot yield a clean verdict.

  **Evidence 02** · inventory.py via v2 CLI suite preserved the three original arrays. Empty, unknown, nested manifests, linked and unavailable roots differed. Trap stayed inert and input bytes matched. Ignore status requires separate authorized Git inspection.

- [x] **03. Trace controls and consumers**

  **Primary decisions** · P1-06 P6-05 P7-09 · F8-01 F8-03 F8-04 F8-05

  Resolve default and explicit entries, configuration, wrappers, documentation, native discovery, policy pins and allowed external callers. Keep optional indexes subordinate to current source.

  **Pass when** · An uncalled script, a manual diagnostic, an implicitly loaded config and a hash-pinned config receive different evidence. A stale graph and an opaque wrapper retain unknowns. Verify equivalent results without optional skills.

  **Evidence 03** · v2 CLI suite distinguished reachable, uncalled, manual, implicit and pin candidates plus opaque control. Initial expectation missed the second uncalled script. Explicit entry overrode default reachability without an index. A graph still showing lint there would be stale.

- [x] **04. Map repository responsibilities and standards**

  **Primary decisions** · P2-01 P2-02 P2-06 P2-08 P2-09 P2-10 P7-05 P7-06 · F1-01 F1-03 F1-08 F5-02 F5-04 F5-06 F5-07 F5-09 F6-04 F6-05 F8-08

  Compose only applicable profiles, preserving the twelve original categories. Define canonical rules and equivalent lint modes. Document alternate native tooling and fallback limits.

  **Pass when** · Review a web and mobile workspace, a non-JavaScript service and an unfamiliar component. A directory called test inside an API remains application code. An existing supported tool survives. A formatting-only request does not load all profiles.

  **Evidence 04** · Reviewed synthetic web entry, mobile manifest, Python service and unknown extension with the role table. Retained native analyzer and Ruff. Registered API under test remains production. Formatting stops at the owning formatter. Confirmed twelve categories.

- [x] **05. Compare source states and dependency completeness**

  **Primary decisions** · P4-08 P5-05 · F3-07 F4-02 F4-03 F4-04 F4-05 F4-12 F4-16 F7-06

  Distinguish base, committed, staged and working inputs. Include aliases, ignored inputs, deleted targets, implicit routes, shared contracts, assets and generated files. Expand uncertain impact.

  **Pass when** · An import satisfied only by the working copy fails the staged check. Staging the dependency passes. A missing fallback route and case mismatch are identified. A documented generator needs proof. Identical snapshots report no invented delta.

  **Evidence 05** · v2 CLI suite used real Git. Working-only import failed and passed after staging. Missing route, ignored generated file and case mismatch stayed visible. Index bytes unchanged by inspection. HEAD versus itself had no delta.

- [x] **06. Qualify reconstruction and required behavior**

  **Primary decisions** · P5-11 · F4-01 F4-06 F4-07 F4-08 F4-09 F4-10 F4-11 F4-13 F4-14

  Define authorized clean restoration, configuration and platform checks. Exercise the actual supported commands in isolated fixtures, including migration and test inventory checks where applicable.

  **Pass when** · A missing tool, invalid lock, stale generated file, missing fixture and substituted test ID cannot pass. Show clean restore, build and expected behavior without hidden workspace inputs. Verify fresh and upgrade paths on synthetic data for a claimed database profile.

  **Evidence 06** · Executed six isolated Python reconstruction cases with a SHA-256 file lock, builder.py and check.py. Clean produced fixture.read. Invalid lock, missing fixture/tool, stale output and substituted ID failed the required comparison. SQLite fresh and upgrade preserved expected rows. Synthetic proof only.

- [x] **07. Measure effective coverage**

  **Primary decisions** · P4-11 P5-02 · F5-01 F5-03 F5-05 F5-08 F5-10 F5-12 F5-13 F5-14 F5-16

  Compare intended roles with effective file lists, overrides and reachable gates. Report distinct paths, exclusions, alternate protections and gaps across revisions.

  **Pass when** · A global ignore defeats a later override and is reported. Distinguish an unused build config from an active exclusion. Count overlapping matches once. Verify a justified generated exclusion and fail a new unexplained loss despite an improved percentage.

  **Evidence 07** · v2 suite compared distinct uncovered identities using compare.py. Coverage improved from 1/3 to 2/3 yet router loss failed. Reviewed global ignore before override, unused build config and generated style exemption with required contract check. File lists modeled.

- [x] **08. Calibrate rules and exceptions**

  **Primary decisions** · P2-04 P2-05 P2-07 P5-01 P5-03 P5-04 P5-06 P5-07 P5-08 P5-09 P5-12 · F1-09 F1-12 F2-04 F2-05 F2-06 F2-07 F2-08 F2-09 F2-10 F2-11 F2-12 F2-14 F5-11 F6-06 F8-09

  Separate risk, maturity and reliability. Compare native and custom checks. Define the smallest exception record and suppression policy. Preserve valid behavior and existing authority.

  **Pass when** · Use real entry points for a violation, legitimate alternative and near miss. Check wrong listener identity, valid disposal, derived state, valid subscription and approved data refresh. Reject stale suppressions and unjustified bypasses. Report denominators and gaps.

  **Evidence 08** · Static review of seven JSX examples after audit surfaced opaque validation. Blanket effect ban caught 3/3 known effect violations but only 3/5 flags were valid. Retained matched disposal, subscription returning disposer and user refresh. Rejected expired waiver. No React runtime claim.

- [x] **09. Verify progressive enforcement**

  **Primary decisions** · P2-03 P3-01 P3-02 P3-03 P3-04 P3-05 P3-06 P3-07 P3-08 P3-09 P3-11 P3-12 · F1-05 F1-06 F1-07 F2-01 F2-02 F2-03 F2-13 F5-15

  Preserve the existing comparison helper where sufficient. Prove one-to-one history, trusted policy comparison, retirement and adoption without rebasing debt silently.

  **Pass when** · Replacing an old issue with a new one fails at constant count. Test moves, copies, recurrence, two branches retiring different findings, changed tools on identical source and clean starts. Reject unauthorized expansion. Preserve unrelated history.

  **Evidence 09** · compare.py through v2 suite rejected equal-count swaps, copies, both branch recurrences and changed policy. Clean start, one move and unrelated history passed. Tool-only drift blocked until comparable.

- [x] **10. Verify hooks and commit integrity**

  **Primary decisions** · P4-04 P4-05 P4-06 P4-07 P4-10 P4-13 P4-14 · F3-02 F3-03 F3-04 F3-05 F3-06 F3-08 F3-09 F3-10 F3-11 F3-12 F3-14 F3-15

  Inspect existing activation and hook order. Describe reversible integration. Exercise actual Git in disposable repositories with private synthetic fixtures and a local remote.

  **Pass when** · Check both directions of partial staging, first commit, rename, deletion, spaces, Unicode, subdirectory, missing tools, repeat setup and interruption. Compare index and working bytes. Exercise new branch and multiple outgoing tips. Bypass locally and catch the same defect independently.

  **Evidence 10** · v2 Git suite covered partial staging both ways, repeated setup, Unicode subdirectory, rename, staged removal, missing tool and interruption. Local bare remote rejected two tips including bypass and accepted good new branch. First commit checked separately. Corrected fixture grep flag ordering, early exit and Windows shell signal handling with an explicit interruption exit.

- [x] **11. Compare environments and execution cost**

  **Primary decisions** · P4-12 P6-11 · F1-10 F6-01 F6-02 F6-03 F6-07 F6-08 F6-09 F6-10 F6-11 F6-12 F6-13 F6-16

  Trace reachable settings, budgets, cache inputs and supported targets. Measure representative authorized cases before recommending optimizations.

  **Pass when** · Compare cold and warm runs with changed policy, dependency and worker limits. A disabled rule is reported even when faster. Detect a heap ceiling larger than the container without inventing an outage. Verify equal required findings after tuning and report time and peak memory.

  **Evidence 11** · Initial direct off change escaped static audit. Added disabledCandidates and CLI regression. On 100 TS files first/repeat audit took 136/107 ms with parent peak 20,640/20,624 KiB. Disabled rule detected at 110 ms. Lock change forced fresh comparison. Single-process file fixture with 2/2/1 threads measured 101/67/71 ms and 17,772/17,772/17,752 KiB peak with equal results. No system cache flush.

- [x] **12. Reconcile validation plans and acceptance**

  **Primary decisions** · P4-01 P4-02 P4-03 P4-09 · F1-02 F1-11 F3-01 F3-13 F3-16 F4-15 F6-15 F7-01 F7-02 F7-03 F7-04 F7-05 F7-07 F7-08 F7-09 F7-10 F7-11 F7-12 F7-13 F7-14 F7-15 F7-16 F7-18

  Map existing commands and independent gates to one explainable plan. Demonstrate prerequisite selection, evidence freshness, execution ownership, recovery and separate release decisions.

  **Pass when** · A custom rule selects its consumers. A blocked tool leaves unrelated checks eligible. A moving base, duplicate runner, incomplete cleanup, ignored failure, wrong target and empty suite prevent false acceptance. A matched receipt reuses evidence only under compatible policy.

  **Evidence 12** · Decision walkthrough on the two-tip fixture and public comparison CLI. Consumer and independent checks stayed selected. Blocked prerequisite, active owner, changed base, wrong platform, incomplete cleanup, swallowed exit and empty suite denied acceptance. Matching complete evidence eligible for reuse only. No dispatch.

- [x] **13. Verify consolidation and retirement**

  **Primary decisions** · P5-10 P6-04 P6-08 · F1-04 F8-02 F8-06 F8-07 F8-10 F8-11 F8-12 F8-13 F8-14 F8-18

  Classify overlaps, hidden consumers, dependency costs and temporary workarounds. Demonstrate a bounded migration on a disposable fixture.

  **Pass when** · A pinned config and an independent check survive. Consolidate true duplicates, migrate a supported caller and prove equivalent protection through the public path. Confirm no stale references and preserve historical evidence and user data.

  **Evidence 13** · Isolated before/after check.py forwarded synthetic bad/good cases with exits 7/0 through old and canonical routes. Candidate had no stale caller. Policy pin, independent check, history and data bytes matched.

- [x] **14. Verify maintenance and reporting**

  **Primary decisions** · P6-01 P6-02 P6-03 P6-06 P6-07 P6-09 P6-10 P6-12 · F6-14 F7-17 F8-15 F8-16 F8-17

  Return prioritized decisions, event triggers, changed coverage, debt trends and specific blockers. Keep reports compact and separate technical work from product commitments.

  **Pass when** · An upgrade and recurring failure trigger scoped reassessment. Detect stale documentation. A critical gap remains visible despite a better aggregate. No schedule, new account, extra product task or persistent report appears by default.

  **Evidence 14** · Maintenance walkthrough compared a tool upgrade, recurring hook failure, obsolete command in README and 1/3 to 2/3 coverage. Prioritized lost route over trend. Verified recurrence versus policy mismatch using compare.py. No scheduler or target report created.

- [x] **15. Qualify the assembled skill**

  **Primary decisions** · P7-11

  Run the original evaluation matrix, existing audit CLI tests and the integrated cases above against the exact candidate. Exercise routing, supported platforms, fallback behavior and context cost.

  **Pass when** · Record expected and observed outcomes per case. Require the cross-stack and delivery matrix in the design. Compare identical inputs with the previous release. A blocked required case stays open. Verify any authorized pilot separately from synthetic proof.

  **Evidence 15** · Windows skill digest 9c26733e9d07c956a359957613c110e79ee1c508d47a85d7c7882157c7c6df0c over sorted relative paths and file SHA-256 hex. Original suite 1.97 s at base and 1.83 s on candidate. Same eight signals on identical fixture across default and two explicit entries. v2 passed. Initial raw entry comparison differed on Git line endings. Normalized entry unchanged at 916 words. Seven references total 6,129 words, loaded selectively. See case results below.

- [x] **16. Verify packaging and handoff**

  **Primary decisions** · P7-10

  Review the complete diff and scope. Validate frontmatter, metadata, references, documentation, installer discovery and existing repository checks. Exercise an isolated installation and recovery when authorized.

  **Pass when** · Verify source-to-package parity, discovery, repeat install, preservation of a customized file and rollback. Report source, package, installed copy and target adoption separately. Publish or update a global installation only under separate authority.

  **Evidence 16** · Isolated bundled installer with --without-pstack --verify-skills --keep-config twice. Registered and visible 35/35 both times. Source bytes matched. Unmanaged skill survived. Managed customization was backed up, restored and checked before returning to the verified copy. Reviewed scoped changes, 5 TOML profiles, 101 skill headers and local links. Corrected quoting in the validation command. No global, release or target change.

## Qualification matrix for Step 15

Use the [original E01–E20 cases](repository-engineering-standards-evaluation.md) plus the delivery proofs above. Combine dimensions in a few fixtures. Avoid a Cartesian product. Preserve the original expectations even if implementation choices change. Record modeled, static, executed and externally accepted evidence separately.

| Fixture or surface | Decision to prove | Evidence boundary |
| --- | --- | --- |
| Empty, prose-only, legacy and mixed repositories | Correct activation, proportionate answers, no inferred stack or side effects | Include missing helpers, no Git, no hooks and restricted reads |
| Web and mobile workspace with shared API, tests and SQL | Implicit dependencies, responsibility, changed consumers, operating limits and reproducible restoration | Synthetic data only. No platform claim from a simulated device |
| Independent non-JavaScript stack and desktop or native component | Native tool reuse, legitimate exceptions and no Node requirement | Record exact platform. Unsupported profiles remain unverified |
| Local-only, hosted-only, hybrid, custom and absent CI | Preserve provider and approval model, identify mapping drift and explain gaps | Synthetic workflow data for planning. No hosted dispatch or remote acceptance claim |
| Trusted base, proposed merge and interrupted execution | Reject weaker policy, stale evidence, bypass, drift and duplicate work | Verify the independent check against the same candidate in isolation |
| Before and after skill revision | Compare all eight signals, legitimate neighbors, known misses, side effects, elapsed time and context | Use identical source, scope and tool versions. Separate newly detected history from actual regressions |

After controlled qualification, use an authorized read-only pilot to compare upstream baseline, committed development revision and outstanding working changes, plus staged state if relevant. Use a second distinct stack where authorized. Keep private names and raw findings outside public material. If access is unavailable, report pilot status separately and never substitute synthetic evidence for a requested real pilot.

### Actual results against the original evaluation cases

Expected behavior follows the [E01–E20 matrix](repository-engineering-standards-evaluation.md). Reproduce CLI cases with Python -I -B on [the original suite](../tests/repository_engineering_standards_e2e.py) with a new directory argument and [the v2 suite](../tests/repository_engineering_standards_v2_e2e.py) without arguments. Use an isolated Windows environment with Git and its shell. Retain fixtures for manual review. Additional checks below include direct CLI exercises, local handler setups and manual decisions.

| Case | Observed result and boundary |
| --- | --- |
| E01 | Empty and prose yielded no stack. Cargo manifest became a candidate |
| E02 | TS and package identified. Existing lint retained without execution credit |
| E03 | Five replaced by four yielded four new. Moves passed, extra copy and recurrence failed |
| E04 | Reviewed purchase and valid disposer. Blanket effect rule rejected |
| E05 | Mobile analyzer and manifest discovered. No device credit |
| E06 | Reviewed Ruff and Black conflict on common inputs. Separate targets acceptable |
| E07 | Shared contract change selects web and mobile in walkthrough. Independent prose stays scoped |
| E08 | Husky 9.1.7 rejected bad staged bytes despite good worktree and accepted good after two setups |
| E09 | Lefthook 1.11.14 initially allowed bad commit with binary absent from PATH. Corrected fixture invoked exactly once per attempt and rejected bad, accepted good |
| E10 | Makefile identified. Preserved existing local runner in plan |
| E11 | Workflow discovered. Hosted acceptance withheld. Hybrid walkthrough retained independent requirements |
| E12 | Non-Git root stayed unchanged. Manual check recommended for hook prohibition |
| E13 | Incomplete and changed policy blocked. Both branch retirements flagged. Expansion, reduced severity and skipped tests rejected in review |
| E14 | Build omission visible. Separate generated contract and sensitive-output checks required in review |
| E15 | Implicit and pinned configs retained for review even outside selected path |
| E16 | Missing tool and empty suite blocked in walkthrough while comparison ran |
| E17 | Original suite compared repository bytes. Inventory and input checks preserved synthetic traps and index |
| E18 | Unknown extension received no tool recommendation. Desktop manifest remained a candidate |
| E19 | Hook bypass caught by separate local push check. Synthetic public command preserved exit 7 and 0 |
| E20 | Git accepted nested Unicode and spaces, CRLF input and rename. Logical normalization remains policy-specific |

No hosted dispatch, external acceptance, other operating system or live target pilot is claimed. Synthetic workflow review covers planning only.

## Completion and rollback

A verified source candidate requires Steps 01–15. Distribution readiness additionally requires Step 16. Report exact remaining gates. Global installation, publishing, changing target repositories and releases require separate authority. No checklist item grants it.

If behavior regresses, stop the affected rollout, preserve evidence and return to the last verified package through the approved installer recovery path. Restore only task-owned changes with verified original identity. Preserve customized files, prior schema records, other hooks, active work and user data. Reverify discovery, previous supported inputs and the failing entry point before resuming.
