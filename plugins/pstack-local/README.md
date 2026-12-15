# pstack for Codex

**Lauren Tan created [pstack for Cursor](https://github.com/cursor/plugins/tree/main/pstack).** This package is an unofficial Codex port of her work. ArcanEdge AI maintains the adaptation independently. It is not an official Codex release from Lauren Tan or Cursor.

| Component | Source |
| --- | --- |
| Original plugin | [pstack 0.15.51 at the pinned Cursor revision](https://github.com/cursor/plugins/tree/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack) |
| Copyright and license | [Copyright 2026 Lauren Tan, MIT](plugins/pstack-codex/LICENSE) |
| Local adaptation | `pstack-codex@pstack-local`, version `0.15.51+codex.2` |

## Use the port

Follow the [playbook installation instructions](../../INSTALL.md#optional-pstack-port). In a fresh session request `$pstack-codex:poteto-help` or `$pstack-codex:architect`. The port registers 60 core workflows and three Benny workflows. Only `setup-pstack` allows implicit invocation. The other 62 workflows require explicit selection. This keeps their descriptions out of the automatic catalog.

The original README, Cursor metadata and automation templates provide upstream context. Each adapted skill starts with Codex execution rules. Host instructions and approval boundaries still apply. Agent files supply guidance only. Installing this plugin neither delegates tasks nor schedules Benny. Cursor model routing and private transcript access are excluded.

## Maintain the port

1. In this directory run `python port.py check` to compare the pinned upstream tree with Cursor's latest pstack change. The maintainer script needs Python 3.11+ and PyYAML. Installation requires neither PyYAML nor an upstream checkout.
2. Review the upstream diff. Copy `port.py` into an empty staging directory and update the pinned SHA, version and any translations there. Use the upstream version plus an increasing `+codex.N` suffix for revisions of the same upstream version.
3. Download the matching repository archive from GitHub codeload for that SHA. In staging run `python port.py build <archive>`, then `python port.py verify plugins/pstack-codex`. Review additions, removals, licenses, invocation policies, automation behavior and Codex permission boundaries.
4. Bring the reviewed package, marketplace definition, generator and checksums back together. Update the attribution and version above. Exercise a clean install and an upgrade in a disposable Codex home. Never overwrite a released version with different bytes.
