# Repository discovery

Produce a Repository Discovery Report and a compact inventory. Establish what exists before recommending changes.

- **P1-01** Use evidence-based adaptive discovery. Start with applicable instructions, component roots and manifests. Trace actual build, validation and import paths. Investigate contradictions until the requested decision is supported. Report skipped areas.
- **P1-02** Use deterministic collection for manifests, lockfiles, hooks, configs and language indicators. Use engineering judgment for architecture, maturity, custom workflows and conflicting evidence. Distinguish declared, resolved, pinned, CI and locally verified versions.
- **P1-03** Support greenfield, early, established, legacy, transitioning and mixed conditions. Record unknown maturity when necessary. Age alone does not establish quality.
- **P1-04** Identify the repository and each independently managed component, consumer, platform, package boundary and applicable policy. Preserve different adoption paths in a monorepo.
- **P1-05** Discovery is read-only. Inspect scripts as data. Do not execute project code, install packages, change indexes, read secret values, start services, update hooks or write reports without applicable authority. Avoid traversing linked external trees, dependencies and build outputs by default. Check project-specific exceptions.
- **P1-06** Use GitNexus when available, current and relevant. Corroborate with source, manifests and documented contracts. Record observed and intended architecture separately. Missing graph edges cannot establish absence of use.
- **P1-07** Report scope, revision, change state, instructions, technologies, dependencies, commands, controls, tests, architecture, constraints, gaps and next profiles. Attach evidence and confidence to claims. Distinguish active, configured, declared, unverified, conflicting, potentially obsolete and verified retired technologies. Discovery never authorizes removal.
- **P1-08** Keep results in memory by default. Persist only authorized, non-sensitive evidence. Reuse after checking the relevant source, policy, tools and environment. Uncertainty blocks only dependent decisions.

## Inventory procedure

Use `python -I -B scripts/inventory.py ROOT` from the skill directory with Python 3.10+ or list the same indicators manually. The helper emits relative candidate paths only. Review sensitive path names locally. Use an explicit ordinary directory. Record errors, pruning and omitted linked paths as coverage gaps. Empty indicators alone cannot prove an empty project.

Inspect safe declarations selectively. Trace one real command through its working directory, tool version, includes, exclusions and downstream consumers. For each index hit confirm the current declaration or call site. Test the opposite explanation for apparent leftovers. In a mixed tree, repeat for each independently managed root and shared contract.

Return a short summary and a compact row per component. Include revision and dirty state if safely available, applicable policy, owner, maturity, technology and version source, actual versus intended dependencies, entry points, tests, control status, constraints, confidence, evidence paths, missing proof and applicable profiles. Assign high confidence to corroborated execution for this candidate, medium to matching declarations and low to a lone hint. Never project confidence from one field to the entire component.

## Automated control checks

For an authorized broad assessment, run `python -I -B scripts/audit.py ROOT` from the installed skill with Python 3.10+. Use an explicit Git root and, if known, `--entry validate` or the actual script or Make target. Preserve the original inventory command for metadata-only requests. Skip the audit when source reads are forbidden. Without Git, the two Git checks return unknown. Respect Git bans by using manual inspection instead.

Interpret schema 1 as screening evidence. The command prints JSON to stdout. Success means collection finished. Empty lists cannot certify a clean project. Check limitations, component roots, reachable scripts, skipped directory names and actual consumers. Report each signal, confidence, expected protection and smallest verification step. Do not export private file names or raw output. The helper does not run target commands, import configuration, install tools, read environment files, refresh an index or change controls.

| Signal | What to verify |
| --- | --- |
| lint_variants | Compare scope, warning budget, quiet mode, environment keys and config across commands. A missing ESLint budget is shown as -1. A fast subset can be intentional. |
| rule_enforcement | Literal warnings may pass the selected ESLint route. Check final per-file overrides and actual exit status. A missing lint path is a separate finding. |
| staged_protection | Resolve Git's pre-commit path. A wrapper or staged signal needs a real partial-staging test before receiving credit. External and linked hooks remain unknown. |
| untracked_inputs | Trace literal imports from indexed paths in the working copy to untracked paths. Review remaining source, route, fixture and SQL candidates separately. These are working-copy references, not a claim about a committed build. |
| broad_exclusions | Counts are per pattern and can overlap. Check negations, active config, generators and alternate coverage before recommending a rule. |
| environment_relaxation | Inspect conditions that lower rule severity and scripts setting those variables. Variable presence does not establish the active value. |
| acceptance_drift | Compare each selected lint command with its alternatives and check separate formatting coverage. Review intended development versus acceptance scope. |
| unreferenced_controls | No observed caller in scanned scripts, hooks or workflow files. Separate documented-only commands. Check external CI, aliases and manual use before considering removal. |

The scanner recognizes package scripts, common npm, pnpm, Yarn and Bun calls, simple Make targets, direct ESLint, Ruff check and Biome commands, and selected workflow references. Without an explicit entry it follows validate, ci, check and verify if present, otherwise recognized workflow calls. Compare separate routes with separate invocations. Check sibling consumers in monorepos manually.

Rule and environment detection targets common ESLint JS and JSON declarations. Exclusion estimates cover ESLint and TypeScript array patterns. Import hints cover relative JS/TS and Dart, simple TypeScript paths, Dart package imports and basic Python imports. The scanner uses textual patterns, skips files over 2 MB and avoids linked trees. Dynamic expressions, comments, inherited configs, generated sources, aliases, framework auto-discovery and external wrappers may cause misses or extra candidates. Use native evidence when authorized. For unsupported stacks apply the same eight questions to native tools and explicitly mark gaps.

## Read the inventory

Preserve indicators, skipped and errors for existing readers. Multiple manifests indicate candidate components. Verify ownership separately. Empty describes observed entries, unknown includes prose or unfamiliar inputs, and incomplete requires gap review. A Git marker says nothing about tracked or ignored status. Record the requested root, allowed reads, denied scopes and current snapshot separately. Never infer acceptance from a successful listing.

## Trace a control

For each component record entry, caller location, arguments, working directory, environment keys only, exit propagation and target. Follow aliases, native defaults, config extends, package lifecycle, plugins, Git activation, documentation, digest consumers and authorized external callers. Compare optional graph revision and dirty paths with current source. Discard stale edges. Preserve unknowns for dynamic dispatch, unsupported formats and inaccessible external policy.

The static audit adds consumers to each component. Calls are candidate edges. Referenced includes hook or workflow text even when inactive. Implicit candidates are top-level ESLint configurations. Pin candidates are filename mentions beside a possible digest in a conventional policy file. Verify the actual resolved file and digest separately. Unreferenced means no recognized incoming reference. Never infer safe removal from this.

## Verify a candidate

For authorized Git reads run `python -I -B scripts/inputs.py ROOT path/to/file other/path --base BASE_SHA` from the skill. Default candidate is the effective index. Use `--candidate SHA` for committed or proposed trees. Supply exact repository-relative paths from the candidate's own imports, aliases, exports, framework routes, fixtures, assets, shared schemas and test registry. Compare with trusted obligations and working inventory. Resolve deleted and renamed targets both ways. Check ignored status separately with Git check-ignore. Never follow links into another owner.

Exit 0 covers only listed regular path presence, 1 indicates a missing, special or case-mismatched input and 2 unavailable evidence. Verify staged blob content separately, including intent-to-add placeholders, attributes and platform resolution. Classify restored, securely provisioned or generated inputs separately and require isolated proof. A generator name alone proves nothing. Without Git compare authorized immutable manifests. Expand unknown dependency paths to all affected consumers.
