# Existing repositories and debt reduction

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

## Compare reviewed inputs

Use native evidence first. Otherwise pipe a single JSON object into `python -I -B scripts/compare.py` from this package. The helper reads stdin and writes results only. Each string is a stable finding key including path and context. Repeated strings represent indistinguishable occurrences. Investigate ambiguous identity manually. Use verified one-to-one whole-key moves only. Supply independently reconciled retired occurrences from both branches against their common ancestor, deduplicating shared retirement events by ID. Never trust the candidate to supply the base.

```json
{"schema":1,"trusted":"scope-rule-tool-coverage-v1","candidate":"scope-rule-tool-coverage-v1","complete":true,"before":["a","b"],"after":["a","c"],"retired":["d"],"moves":{},"measure":[100,104,5]}
```

The two signatures must independently cover policy, tools, rule semantics, test selection, inputs and workload conditions. Set complete only after proving actual coverage. Optional measure gives prior value, new value and approved absolute tolerance for a lower-is-better metric in identical units. Exit 2 requires investigation, 1 flags regression and 0 records a comparable delta only. Verify absent occurrences before retiring them. Persist nothing automatically. Without Python cancel matching occurrences by hand, classify remaining items against retirement history, then compare measured drift.

## Compare a policy change safely

Freeze trusted rules, severity, scope, required test identities, toolchain and reviewed baseline independently of candidate edits. Review exemptions and policy deltas against that authority. Use the same source with both toolchains to isolate discoveries. Then compare old and proposed source under one trusted policy. Missing coverage or a changed signature blocks direct comparison. Never seed history from candidate output.

Pass verified moves only. Treat extra occurrences as copies. Union concurrent retirements by stable identity against the common ancestor, reconcile collisions and rerun against the actual integration tree. Keep unaffected history unchanged. A clean start has no allowed debt. Rewrites meet current rules. Require separate review for any expansion.
