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
