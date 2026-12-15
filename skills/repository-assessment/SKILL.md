---
name: repository-assessment
description: Assess how reliably agents can change and verify a repository using Lauren Tan’s trust pyramid. Use for explicit requests to evaluate agent autonomy, recurring corrections, enforcement gaps or verification infrastructure. Skip routine edits, individual diff reviews, general debt audits and release sign-off.
---

# Repository assessment

For an assessment, follow the [full audit](audit.md) in descending order from architecture to human review. Stay read-only and report in chat unless authorized otherwise.

## Authorized setup

For missing dependency or suppression checks, use `scripts/bootstrap.py` from this skill. It detects the stack, installs portable controls, creates or extends the public command and verifies positive and negative cases through it. The command below is sufficient for standard Python layouts. Use this entry point for supported layouts. Direct controls.py installation is reserved for custom integrations.

1. Inspect relevant application sources and checks together. Reuse existing controls. Implement the requested behavior before setup. The tool runs prerequisites before writing.
2. From the project root run the following once. Substitute the actual skill folder, public Python filename, core directory name, prohibited import segment and existing check.

```sh
python3 -B "$SKILL/scripts/bootstrap.py" apply --entry validate.py --core pricing --deny storage --gate "python3 -B checks.py" --run
```

For an existing imports-only entry omit --gate to preserve its checks. Use --adopt for individually reviewed old violations. Never pass the entry as a gate. For preview use plan without --run. Only execute trusted local checks safe to repeat on source copies. For web, Go, ambiguous layouts or custom commands see [options](controls.md).

3. Require “Verification complete” from the tool for setup. On failure repair and rerun the same apply --run command. A passing public command alone leaves setup unproven. Verify the application behavior separately. Investigate failures or missing evidence. For later edits run the existing public command directly. Only after removing a recorded violation, retire it with `python3 -B .quality/check.py ratchet` and recheck. Report evidence and gaps.
