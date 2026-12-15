# Codex plugins

## Optional local plugin

Lauren Tan created [pstack for Cursor](https://github.com/cursor/plugins/tree/main/pstack). Our [optional Codex port](pstack-local/README.md) is an unofficial adaptation maintained by ArcanEdge AI. See [installation and updates](../INSTALL.md#optional-pstack-port).

## Companion marketplace plugin

Use the maintained Codex marketplace release of **Intuitive Software Design** alongside this playbook. The Python installer manages the playbook's standalone skills and five agents; the Codex plugin manager manages this companion separately.

| Field | Value |
| --- | --- |
| Name | Intuitive Software Design |
| Publisher | ArcanEdge AI |
| Canonical plugin selector | `intuitive-software-design@openai-curated-remote` |
| Verified marketplace version | 1.5.0 |
| Source | [ArcanEdge-AI/intuitive-software-design](https://github.com/ArcanEdge-AI/intuitive-software-design) |
| License | Apache-2.0; retained by the marketplace package |

The marketplace plugin supplies these nine skills:

- `intuitive-software-design`
- `purpose-first-redesign`
- `user-task-walkthrough`
- `product-mental-model`
- `decision-support-design`
- `multi-role-workflow`
- `connected-experience-design`
- `behavioral-evaluation`
- `journey-analytics`

## Install and verify

In Codex, open the plugin marketplace, find **Intuitive Software Design** by ArcanEdge AI, and install or enable that release. Reuse it when it is already available.

On a Codex CLI version that supports the plugin subcommands, use:

```text
codex plugin list --marketplace openai-curated-remote --json
codex plugin add intuitive-software-design@openai-curated-remote
```

Check the actual installed row's plugin ID, version, installed state, and enabled state. A cached directory alone does not prove installation. A newer marketplace release may supersede the verified version above; do not install an older local snapshot merely to match it. The [official skills and plugins guidance](https://learn.chatgpt.com/docs/skills-and-plugins?surface=cli) describes the supported product surfaces.

Keep the marketplace package as the source of truth. This repository does not vendor another copy of its skills or register a replacement local plugin. Report account, catalog, connection, or host limitations as incomplete companion setup rather than claiming that the Python installer verified them.

## Retire an older local installation

Only when the user authorizes removal of that exact installation, verify the marketplace release is installed and enabled, then use the supported plugin manager. For the older local registration:

```text
codex plugin remove intuitive-software-design@local
```

Verify the exact local entry is gone and the marketplace release remains enabled. Do not remove other variants or unrelated plugins. Preserve customized source before retiring a local cache. Do not remove a local installation automatically just because a marketplace release exists.

## Writing and design providers

Connected installation executes the publisher commands below for missing Taste and Humanizer providers and checks their registrations. Keep enabled installations for reuse. Apply plugin updates through Codex and repeat the visibility checks. The playbook handles Impeccable through its upstream release and engine checksum manifest. Its marketplace entry is an optional alternative for a separate profile.

| Workflow | Source and observed release | What the plugin supplies |
| --- | --- | --- |
| Humanizer | [blader](https://github.com/blader/humanizer), 5.0.0 | `humanizer:humanizer` |
| Design Taste Frontend | [Leonxlnx](https://github.com/Leonxlnx/taste-skill), 2.5.1 | `taste-skill:design-taste-frontend` |
| Taste New Website | [playbook workflow](../skills/taste-new-website/SKILL.md) | Builds use the official frontend skill. The named local workflow is a bundled-only adaptation. |
| Taste Redesign Website | [playbook workflow](../skills/taste-redesign-website/SKILL.md) | Redesigns use the same official skill. The named local workflow is a bundled-only adaptation. |
| Impeccable | [Impeccable](https://impeccable.style), Renaissance Geek Inc, 4.13.8 in the OpenAI catalog | Catalog ID `plugins_6a5028ae047081918e3dfde753112690`, workflow `impeccable`. Runtime parity with the bundled adaptations remains unverified. |

The OpenAI catalog entries `humanizer@openai-curated-remote` (Ronald Ferrari Soares) and the engineering-suite-taste and engineering-suite-redesign listings have different publishers. Similar names do not establish provenance. Intuitive Software Design remains a separately managed companion. The local pstack port has its own installer. FetchUpstream’s pstack-plugin is unrelated.

### Download and verify one provider

Use Codex CLI with plugin support. Inspect `codex plugin marketplace list --json` and `codex plugin list --json` first. Review the source, permissions, version and enabled skills in the intended profile and project. Skip existing registrations and installations. Stop on conflicts or uncertain identity. For manual setup only, run the approved block, from the playbook root in these examples.

```sh
codex plugin marketplace add blader/humanizer
codex plugin add humanizer@humanizer
python3 -B install/check_marketplace.py humanizer@humanizer
```

```sh
codex plugin marketplace add Leonxlnx/taste-skill
codex plugin add taste-skill@taste-skill
python3 -B install/check_marketplace.py taste-skill@taste-skill
```

```sh
codex plugin list --available --marketplace openai-curated-remote --json
codex plugin add impeccable@openai-curated-remote
python3 -B install/check_marketplace.py impeccable@openai-curated-remote
```

The Python 3.10+ check compares the enabled selector, skill registration and fresh rendered prompt. Run it again from the target project with an absolute script path after updates. A failed check means visibility or uniqueness is unverified. Check the publisher manually, especially for remote entries. For a functional check in a new session, explicitly select the skill, try a short rewrite or a disposable page audit and inspect the result. Discovery alone does not demonstrate quality.

If downloads are unavailable, use `python install/install.py --full --bundled-skills --verify-skills` in an authorized standalone profile. This uses the bundled snapshots. Keep local modifications and report unavailable discovery separately. See [installation and updates](../INSTALL.md) for other modes.
