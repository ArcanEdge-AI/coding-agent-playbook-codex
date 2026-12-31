# Engineering standards and rule selection

Produce a Repository Engineering Standards Proposal for each applicable component.

- **P2-01** Apply common engineering principles through stack-specific rules. Preserve established controls that work. Evaluate native capabilities before suggesting a migration or dependency.
- **P2-02** Evaluate all twelve categories below. Explain inapplicable categories and distinguish unavailable evidence from missing controls.
- **P2-03** Aim for strict supported checking, zero unresolved actionable warnings and no new unapproved debt. Preserve stricter existing requirements. Adapt adoption to risk and maturity.
- **P2-04** Define rules in a machine-readable form with a stable ID, category, scope, versions, risk, approved alternative, enforcing tool, entry point, evidence, baseline treatment and exception policy. A rule needs a legitimate path to compliance.
- **P2-05** Track severity (critical, high, medium, low, informational), enforcement (block, warn, report, advisory, disabled) and adoption (immediate, new violations, changed scope, progressive, evaluation, inapplicable) independently. A severe risk can have an unreliable detector.
- **P2-07** Prefer prevention through design, then compiler checks, native lint rules, behavioral verification, justified custom controls and documented review. Keep one authoritative implementation for each check.
- **P2-08** Calibrate complexity using control flow, nesting, length, parameters, dependencies and change risk together. Treat size thresholds as review signals. Reject refactors that merely move complexity.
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

For each row retain evidence, gaps and the proposed disposition. Give the rule an accountable role, scope and version range. Use a stable ID across upgrades and record semantic revisions separately. A proposal can look like this.

```json
{"id":"ES-03-async-001","revision":1,"category":"ES-03","owner":"service maintainers","scope":"services/orders/src","versions":"TypeScript 5.x with type-aware lint already configured","risk":"lost persistence failures","alternative":"await or return the promise, or handle failure at the boundary","tool":"existing type-aware linter","entry":"project lint task","evidence":"reject ignored save and accept awaited save","baseline":"match pre-existing instances only","exceptions":"reviewed narrow adapter with owner and expiry","severity":"high","enforcement":"warn","adoption":"new violations","cost":"type graph load and review of old findings"}
```

Validate required fields and unique IDs per revision. Check each classification separately. Reject a blocking plan without a reliable negative and positive test. A large straight-line table warrants inspection only. A shorter routine with nested retries and coupled side effects may justify extraction if failure behavior stays intact.
