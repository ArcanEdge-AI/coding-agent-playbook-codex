"""Inspect one optional plugin in the active Codex profile without installing it."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

from skill_visibility import registered, visible

ROUTES = {
    "humanizer@humanizer": ("humanizer", "blader/humanizer"),
    "taste-skill@taste-skill": ("design-taste-frontend", "Leonxlnx/taste-skill"),
    "impeccable@openai-curated-remote": ("impeccable", None),
}


def inspect(selector, cwd=None):
    name, repo = ROUTES[selector]
    expected = selector.split("@")[0] + ":" + name
    cwd = cwd or Path.cwd()

    def read(*args):
        return json.loads(
            subprocess.check_output(["codex", *args], cwd=cwd, stderr=subprocess.DEVNULL, timeout=60)
        )

    matches = [
        p
        for p in read("plugin", "list", "--json")["installed"]
        if p["pluginId"] == selector and p["installed"] and p["enabled"]
    ]
    if len(matches) != 1:
        raise ValueError("Expected exactly one enabled installation of " + selector)
    plugin = matches[0]
    if (
        repo
        and plugin["marketplaceSource"]["source"]
        != "https://github.com/" + repo + ".git"
    ):
        raise ValueError("Review marketplace source before use")
    print(selector, plugin["version"], "enabled")
    rows = registered(["codex", "app-server", "--listen", "stdio://"], cwd, str(cwd))
    active = [
        (s["name"], Path(s["path"]).resolve())
        for s in rows
        if s["enabled"] and s["name"].split(":")[-1] == name
    ]
    if name == "design-taste-frontend" and any(
        row["enabled"]
        and row["name"].split(":")[-1]
        in ("taste-new-website", "taste-redesign-website")
        for row in rows
    ):
        raise ValueError("Local Taste orchestration is still active")
    if len(active) != 1 or active[0][0] != expected:
        raise ValueError("Missing or overlapping skill providers for " + name)
    if active[0] not in visible(read("debug", "prompt-input")):
        raise ValueError("Could not confirm model visibility for " + expected)
    print(expected, "registered and visible")
    return active[0][1], plugin["version"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("selector", choices=ROUTES)
    try:
        inspect(parser.parse_args().selector)
    except (ValueError, OSError, KeyError, subprocess.SubprocessError) as exc:
        sys.exit(f"Unverified: {exc}")
