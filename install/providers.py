"""Acquire publisher plugins and migrate only verified managed copies."""

import json
import shutil
import subprocess
from pathlib import Path
from tempfile import mkdtemp

from check_marketplace import ROUTES
from skill_visibility import registered

PLUGINS = ("taste-skill@taste-skill", "humanizer@humanizer")
TASTE = {"design-taste-frontend", "taste-new-website", "taste-redesign-website"}
LOCAL = TASTE | {"humanizer"}


def cli(cwd, *args):
    result = subprocess.run(
        ["codex", "plugin", *args],
        cwd=cwd,
        capture_output=True,
        encoding="utf-8",
        timeout=300,
        check=False,
    )
    if result.returncode:
        raise ValueError(
            f"Codex plugin {' '.join(args)} failed. Check CLI configuration and publisher access."
        )
    return result.stdout


def validate_manifest(folder, selector):
    name = selector.split("@")[0]
    repo = ROUTES[selector][1]
    meta = json.loads((folder / ".codex-plugin/plugin.json").read_text(encoding="utf8"))
    if (
        meta["name"] != name
        or meta["repository"] != "https://github.com/" + repo
        or meta["author"]["name"].lower() != repo.split("/")[0].lower()
    ):
        raise ValueError(f"Unexpected publisher metadata for {selector}")
    return meta["version"]


def marketplace(cwd, selector):
    name = selector.split("@")[0]
    repo = ROUTES[selector][1]
    entries = json.loads(cli(cwd, "marketplace", "list", "--json"))["marketplaces"]
    matches = [m for m in entries if m["name"] == name]
    if not matches:
        return False
    url = f"https://github.com/{repo}.git"
    if len(matches) != 1 or matches[0]["marketplaceSource"]["source"] != url:
        raise ValueError(f"Unexpected marketplace source for {name}")
    root = Path(matches[0]["root"])
    manifest = json.loads(
        (root / ".agents/plugins/marketplace.json").read_text(encoding="utf8")
    )
    sources = [p["source"] for p in manifest["plugins"] if p["name"] == name]
    source = (
        {"source": "url", "url": url, "ref": "main"}
        if name == "taste-skill"
        else {"source": "local", "path": "./"}
    )
    if manifest["name"] != name or sources != [source]:
        raise ValueError(f"Unexpected package binding for {name}")
    validate_manifest(root, selector)
    return True


def check_local(installer, previous):
    retire = []
    roots = {installer.user_skills_home}
    if installer.migrate_legacy_skills:
        roots.add(installer.legacy_user_skills_home)
    for root in roots:
        for name in sorted(LOCAL):
            folder = root / name
            if folder.is_symlink() or (folder.exists() and not folder.is_dir()):
                raise ValueError(f"Preserve and review nonstandard skill path {folder}")
            if not folder.exists():
                continue
            for path in folder.rglob("*"):
                if path.is_symlink():
                    raise ValueError(f"Review linked skill resource {path}")
                if path.is_dir():
                    continue
                entry = previous.get(("skills", path.relative_to(root).as_posix()))
                if (
                    not entry
                    or not path.is_file()
                    or installer.sha256(path) != entry.digest
                ):
                    raise ValueError(
                        f"Customized or unmanaged skill preserved at {path}. Review before migration."
                    )
            retire.append(folder)
    return retire


def prepare(installer, previous, cwd, bundled, keep_config=False):
    config = installer.codex_home / "config.toml"
    settings = {}
    if config.exists():
        try:
            import tomllib
        except ImportError:
            try:
                import tomli as tomllib
            except ImportError:
                if not bundled or any(
                    x in config.read_text(encoding="utf8") for x in PLUGINS
                ):
                    raise ValueError(
                        "Use Python 3.11+ or tomli to preserve existing plugin settings"
                    )
                tomllib = None
        if tomllib:
            parsed = tomllib.loads(config.read_text(encoding="utf-8-sig"))
            settings = parsed.get("plugins", {})
            for rule in parsed.get("skills", {}).get("config", []):
                if rule.get("enabled") is False and set(
                    Path(rule.get("path", "")).parts
                ) & (LOCAL | {"taste-skill"}):
                    raise ValueError(
                        "Explicit skill disablement preserved. Review before installing a replacement."
                    )
    for selector in PLUGINS:
        if settings.get(selector, {}).get("enabled") is False:
            raise ValueError(
                f"{selector} explicitly disabled. Preserved. Review before installing overlapping skills."
            )
    overlaps = {
        "taste-skill",
        "humanizer",
        "impeccable",
        "engineering-suite-taste",
        "engineering-suite-redesign",
    }
    if (
        bundled
        and not any(s.split("@")[0] in overlaps for s in settings)
        and not (installer.codex_home / "plugins/cache").exists()
    ):
        return
    if not shutil.which("codex"):
        raise ValueError(
            "Codex CLI required to check publisher plugins. Use --bundled-skills in a separate offline home."
        )
    if installer.dry_run:
        if bundled:
            return
        print(
            "Preview only. Check publisher plugins and migrate unmodified local copies:",
            *PLUGINS,
        )
        check_local(installer, previous)
        return
    installer.codex_home.mkdir(parents=True, exist_ok=True)
    installed = json.loads(cli(cwd, "list", "--json"))["installed"]
    active = set()
    for row in installed:
        selector = row["pluginId"]
        if selector in PLUGINS:
            if not row["enabled"] or not row["installed"]:
                raise ValueError(f"Disabled or incomplete plugin preserved: {selector}")
            if bundled:
                raise ValueError(
                    f"{selector} already active. Use a separate offline home."
                )
            active.add(selector)
        elif row["enabled"] and row["name"] in overlaps:
            raise ValueError(f"Review overlapping plugin {selector} before setup")
    if bundled:
        return
    if keep_config and active != set(PLUGINS):
        raise ValueError(
            "--keep-config prevents publisher registration. Reuse enabled providers or use a separate bundled home."
        )
    retire = check_local(installer, previous)
    skills = registered(["codex", "app-server"], cwd, cwd)
    for row in skills:
        name = row["name"]
        if name.split(":")[-1] in LOCAL:
            if not row.get("enabled", True):
                raise ValueError(f"Disabled skill preserved: {name}")
            if any(name == s.split("@")[0] + ":" + ROUTES[s][0] for s in active):
                continue
            if Path(row["path"]).resolve() not in {
                (f / "SKILL.md").resolve() for f in retire
            }:
                raise ValueError(f"Unmanaged provider preserved: {name}")
    for selector in PLUGINS:
        if not marketplace(cwd, selector):
            if selector in active:
                raise ValueError(f"Missing marketplace for {selector}")
            cli(cwd, "marketplace", "add", ROUTES[selector][1])
            if not marketplace(cwd, selector):
                raise ValueError(f"Cannot confirm marketplace for {selector}")
    moved = []
    added = []
    try:
        if retire:
            backup = Path(
                mkdtemp(prefix="playbook-provider-backup-", dir=installer.codex_home)
            )
            print("Managed standalone backup in CODEX_HOME:", backup.name)
            for folder in retire:
                dest = backup / str(len(moved)) / folder.name
                dest.parent.mkdir()
                folder.rename(dest)
                moved.append((folder, dest))
        for selector in PLUGINS:
            if selector not in active:
                cli(cwd, "add", selector)
                added.append(selector)
        verify(cwd)
    except Exception as original:
        failures = []
        for selector in reversed(added):
            try:
                cli(cwd, "remove", selector)
            except Exception as error:
                failures.append(f"Check plugin {selector} before retrying removal: {error}")
        for folder, dest in moved:
            try:
                if folder.is_symlink() or folder.exists() or folder.parent.resolve() != folder.parent:
                    raise ValueError("destination occupied or redirected")
                dest.rename(folder)
            except Exception as error:
                failures.append(f"Review backup {dest} before restoring to {folder}: {error}")
        if failures:
            raise ValueError(
                f"Provider migration failed: {original}\nRecovery incomplete:\n"
                + "\n".join(failures)
            ) from original
        raise


def verify(cwd):
    from check_marketplace import inspect

    for selector in PLUGINS:
        path, version = inspect(selector, cwd)
        root = path.parents[2]
        if validate_manifest(root, selector) != version:
            raise ValueError(f"Version mismatch for {selector}")
        if selector.startswith("taste-skill"):
            text = path.read_text(encoding="utf8").lower()
            if "redesign" not in text or "build" not in text:
                raise ValueError("Check upstream new-site and redesign coverage")
            for script in ("start.mjs", "shoot.mjs", "gate.mjs"):
                if not (path.parent / "scripts" / script).is_file():
                    raise ValueError(f"Official Taste resource unavailable: {script}")
            print("New site and redesign share taste-skill:design-taste-frontend")
