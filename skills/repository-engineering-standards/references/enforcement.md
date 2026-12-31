# Automated enforcement, hooks and CI/CD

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

## Trace the effective path

Read the scoped hooksPath, default hook directory, manager wrapper, enable flags, permissions and client environment. Inspect handlers before execution. Map each responsibility to one existing command. Record doctor rows as requirement, observation, affected scope, pass or gap and remedy. Confirm setup twice in isolation. Compare handler count and content after each run. Never change global Git settings.

For partial staging list index changes against HEAD or the empty tree using NUL-delimited paths. Use index objects directly for file checks. Check removals and both sides of a rename. Avoid shell splitting. Validate a trusted snapshot of the index for cross-file checks. Compare before and after index entries, worktree bytes and untracked sentinels.

For pre-push read every supplied local ref, local object, remote ref and remote object. An all-zero local object denotes deletion. Review deletion policy without checking out a missing object. For updates inspect the remote-to-local range. For new branches use a proven base or cover all reachable outgoing history. Union affected consumers across updates. Missing objects require broader validation or a blocked result. Never assume the current checkout is being pushed.

At acceptance, independently resolve trusted policy, source, target and resulting tree. Reject stale receipts, incomplete tests and ignored nonzero exits. In isolation demonstrate a bypass and catch that same tree independently. Local-only keeps its trusted command. Hosted keeps provider checks pending real evidence. Hybrid combines required receipts. Hook-only and absent CI retain a documented gap until an independent candidate result exists. Non-Git uses immutable input identities and the native entry point.

Report reproduction, candidate identity, cold and warm times, platforms and limits. Repeat only invalidated work. A policy change must still reject a previously blocked fixture under the new path or carry explicit authority for the reduced protection.
