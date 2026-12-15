---
name: local-ci-preflight
description: Set up or run project-specific local validation before pushing code, opening a PR, or dispatching or retrying GitHub Actions. Use for local CI templates, workflow changes, locally reproducible CI failures, and project hooks for recurring tool mistakes. Preserve read-only requests and remote deployment or acceptance gates.
---

# Local CI Preflight

For an ordinary local change under unchanged CI, run the applicable project checks directly. Verify actual behavior and report failures or skipped gates. Preserve required checks, user tests and remote acceptance. For an authorized new code boundary follow repository-assessment setup. The public command must enforce the boundary.

For CI setup, workflow edits, project hooks, diagnosis, push, PR or dispatch, follow the [full preflight](preflight.md) including permissions, templates and remote handoff. Keep audits read-only.
