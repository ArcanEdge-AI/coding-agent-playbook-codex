"""Opt-in installation of the reviewed, unofficial Codex port of Lauren Tan's pstack."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory

MARKET = "pstack-local"
PLUGIN = "pstack-codex"
SELECTOR = PLUGIN + "@" + MARKET
PACKAGE = Path("plugins") / PLUGIN
INDEX = Path(".agents/plugins/marketplace.json")
SOURCE = Path(__file__).resolve().parents[1] / "plugins" / MARKET


def require(ok, message):
    if not ok:
        raise ValueError("pstack: " + message)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def version_key(version):
    match = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)\+codex\.(\d+)", version)
    require(match, "unrecognized port version")
    return tuple(map(int, match.groups()))


def hashes(root):
    result = {}
    require(root.is_dir() and not root.is_symlink(), "missing or linked package")
    for path in root.rglob("*"):
        require(not path.is_symlink(), "unexpected link in package")
        if path.is_file():
            result[path.relative_to(root).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def inspect(root):
    index = read(root / INDEX)
    require(index == read(SOURCE / INDEX) and index["name"] == MARKET and
            len(index["plugins"]) == 1 and index["plugins"][0]["name"] == PLUGIN and
            index["plugins"][0]["source"] == {"source": "local", "path": "./plugins/pstack-codex"},
            "unexpected marketplace definition")
    package = root / PACKAGE
    files = read(root / "checksums.json")
    require(hashes(package) == files, "modified or incomplete package at " + str(package))
    manifest = read(package / ".codex-plugin/plugin.json")
    require(manifest["name"] == PLUGIN, "unexpected plugin name")
    version_key(manifest["version"])
    return manifest["version"], files


def unique(rows, key, value):
    matches = [row for row in rows if row.get(key) == value]
    require(len(matches) <= 1, "ambiguous registration for " + value)
    return matches[0] if matches else None


def local_directory(value):
    require(isinstance(value, str) and value, "missing local path")
    path = Path(value)
    require(path.is_absolute() and path.is_dir() and not path.is_symlink()
            and not getattr(path, "is_junction", lambda: False)(), "invalid or linked local directory")
    return path


def configured_source(config):
    if not config.exists():
        return None
    try:
        import tomllib
    except ImportError:
        try:
            import tomli as tomllib
        except ImportError:
            # Older Python can still use explicit CLI metadata.
            return None
    settings = tomllib.loads(config.read_text(encoding="utf-8-sig"))
    markets = settings.get("marketplaces", {})
    require(isinstance(markets, dict), "invalid marketplace configuration")
    return markets.get(MARKET)


def registered_root(entry, config, target):
    configured = configured_source(config)
    if entry is None:
        require(configured is None, "configured marketplace missing from CLI listing")
        return None
    # Codex on Windows can omit marketplaceSource when config uses an
    # extended-length path. Require explicit local provenance in either case.
    claims = []
    if "marketplaceSource" in entry:
        claims.append((entry["marketplaceSource"], "sourceType"))
    if configured is not None:
        claims.append((configured, "source_type"))
    require(claims, "cannot verify local marketplace. Check config.toml and use Python 3.11+ or tomli.")
    for claim, key in claims:
        require(isinstance(claim, dict) and claim.get(key) == "local",
                "marketplace name belongs to another source")
    root = local_directory(entry.get("root"))
    for claim, _ in claims:
        require(root.samefile(local_directory(claim.get("source"))), "conflicting marketplace sources")
    return target if target.exists() and target.samefile(root) else root


def check_plugin_location(row, root):
    source = row.get("source")
    require(isinstance(source, dict) and source.get("source") == "local"
            and (root / PACKAGE).samefile(local_directory(source.get("path"))),
            "plugin source differs from the registered package")
    if "marketplaceSource" in row:
        claim = row["marketplaceSource"]
        require(isinstance(claim, dict) and claim.get("sourceType") == "local"
                and root.samefile(local_directory(claim.get("source"))),
                "conflicting plugin marketplace source")


def install(home, requested, dry_run, keep_config, verify):
    target = home / "playbook-pstack"
    if requested is False or (not requested and not target.exists()):
        return False
    version, files = inspect(SOURCE)
    print(f"pstack {version} - unofficial Codex port of Lauren Tan's original pstack for Cursor")
    if dry_run:
        print(f"[dry-run] Would check {SELECTOR} and synchronize CODEX_HOME/playbook-pstack if eligible.")
        return False
    cli = shutil.which("codex")
    require(cli, "Codex CLI required")
    require(not target.is_symlink() and not getattr(target, "is_junction", lambda: False)(), "refusing a linked destination")
    config = home / "config.toml"
    cache = home / "plugins" / "cache" / MARKET / PLUGIN
    require(cache.resolve() == cache and not config.is_symlink(), "linked cache or config")
    with TemporaryDirectory(dir=home, prefix=".pstack-") as temp:
        work = Path(temp)

        def plugin(*args):
            proc = subprocess.run([cli, "plugin", *args], cwd=work, capture_output=True,
                                  encoding="utf-8", timeout=90)
            require(proc.returncode == 0, "codex plugin " + args[0] + " failed. Check CLI support and configuration.")
            if "--json" in args:
                return json.loads(proc.stdout)

        def installed():
            rows = plugin("list", "--marketplace", MARKET, "--json")["installed"]
            return unique(rows, "pluginId", SELECTOR)

        def registration():
            markets = plugin("marketplace", "list", "--json")["marketplaces"]
            return registered_root(unique(markets, "name", MARKET), config, target)

        previous = registration()
        row = installed() if previous else None
        if row:
            check_plugin_location(row, previous)
        had_cache = cache.exists()
        if not requested and (previous != target or not row):
            print("pstack registration changed or removed. Skipping automatic update.")
            return False
        if cache.exists() and not row and any(cache.iterdir()):
            raise ValueError("pstack: unregistered plugin cache requires manual review")
        if row and not row["enabled"]:
            print("pstack is disabled. Preserving that choice and skipping updates.")
            return False
        if target.exists():
            require(previous in (None, target), "conflicting marketplace roots")
            require({p.name for p in target.iterdir()} == {".agents", "plugins", "checksums.json"},
                    "unrecognized managed directory")
        old = previous or (target if target.exists() else None)
        if old:
            old_version, old_files = inspect(old)
            require(version_key(old_version) <= version_key(version), "refusing a downgrade")
            if old_version == version:
                require(old_files == files, "content changed without a version bump")
            if row:
                require(row["version"] == old_version and hashes(cache / old_version) == old_files,
                        "cache differs from the registered source. Preserve local edits before updating.")
        if previous == target and row and old_version == version:
            print(f"Already current: {SELECTOR}")
            verify(cache / version)
            return True
        require(not keep_config, "registration requires configuration changes. Use --without-pstack to skip.")
        stage = work / "source"
        (stage / INDEX).parent.mkdir(parents=True)
        shutil.copy2(SOURCE / INDEX, stage / INDEX)
        shutil.copy2(SOURCE / "checksums.json", stage)
        shutil.copytree(SOURCE / PACKAGE, stage / PACKAGE)
        require(inspect(stage) == (version, files), "staging verification failed")
        backup = home / ("playbook-backup-" + work.name.lstrip("."))
        backup.mkdir(mode=0o700)
        print("pstack rollback files in CODEX_HOME:", backup.name)
        if config.exists():
            shutil.copy2(config, backup / "config.toml")
        if target.exists():
            target.rename(backup / "source")
        try:
            stage.rename(target)
            if previous != target:
                if previous:
                    print("Moving marketplace registration to the managed source. Original files retained.")
                    plugin("marketplace", "remove", MARKET)
                plugin("marketplace", "add", str(target))
                require(registration() == target, "Codex registered a different marketplace")
            if cache.exists():
                cache.rename(backup / "cache")
            plugin("add", SELECTOR)
            row = installed()
            require(registration() == target and row and row["enabled"] and row["version"] == version,
                    "Codex did not activate the intended version")
            check_plugin_location(row, target)
            require(hashes(cache / version) == files, "installed bytes differ from the bundled port")
            verify(cache / version)
        except BaseException:
            if (backup / "cache").exists():
                if cache.exists():
                    cache.rename(backup / "failed-cache")
                (backup / "cache").rename(cache)
            elif not had_cache and cache.exists():
                cache.rename(backup / "failed-cache")
            if target.exists():
                target.rename(backup / "failed-source")
            if (backup / "source").exists():
                (backup / "source").rename(target)
            if (backup / "config.toml").exists():
                shutil.copy2(backup / "config.toml", config)
            elif config.exists():
                config.rename(backup / "failed-config.toml")
            print("pstack activation failed. Restored previous files.")
            raise
        print(f"Verified {SELECTOR} {version}")
        return True
