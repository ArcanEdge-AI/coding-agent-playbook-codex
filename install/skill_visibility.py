"""Check local skill registration separately from the model-visible developer catalog."""
import json
import re
import subprocess
import threading
from pathlib import Path


def registered(command, cwd, project):
    from diagnostics import report_ignored

    request = ("skills/list", {"cwds": [project], "forceReload": True})
    return app_requests(command, cwd, [request], report_ignored)[0]["data"][0]["skills"]


def app_requests(command, cwd, requests, on_warning, expected_home=None):
    """Use one initialized session and consume startup notifications before replies."""
    replies = []
    home = None
    with subprocess.Popen(command, cwd=cwd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, encoding="utf-8") as proc:
        def send(**message):
            proc.stdin.write(json.dumps(message) + "\n")
            proc.stdin.flush()

        timer = threading.Timer(60, proc.kill)
        timer.start()
        try:
            send(id=1, method="initialize", params={"clientInfo": {"name": "playbook_check", "version": "2"}})
            for line in proc.stdout:
                msg = json.loads(line)
                if msg.get("error"):
                    raise ValueError("Codex rejected the app-server request")
                if msg.get("method") == "configWarning":
                    on_warning(home, msg.get("params", {}).get("summary", ""))
                if msg.get("id") != (1 if home is None else len(replies) + 2):
                    continue
                if home is None:
                    home = msg["result"].get("codexHome", "")
                    if expected_home is not None and (not home or not Path(home).samefile(expected_home)):
                        raise ValueError("Unexpected Codex home")
                    send(method="initialized")
                else:
                    replies.append(msg["result"])
                    if len(replies) == len(requests):
                        return replies
                method, params = requests[len(replies)]
                send(id=len(replies) + 2, method=method, params=params)
            raise ValueError("Incomplete Codex app-server response")
        finally:
            timer.cancel()
            proc.stdin.close()
            proc.stdin = None
            try:
                proc.communicate(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()


def visible(items):
    if not isinstance(items, list) or not any(i.get("role") == "developer" for i in items):
        raise ValueError("Unrecognized prompt input")
    pairs = set()
    for item in items:
        if item.get("role") != "developer":
            continue
        for part in item.get("content", []):
            text = part.get("text", "").strip()
            if not text.startswith("<skills_instructions>"):
                continue
            header, sep, catalog = text.partition("### Available skills")
            if not sep:
                raise ValueError("Unsupported skill catalog format")
            roots = dict(re.findall(r"(?m)^- `(r\d+)` = `([^`]+)`", header))
            for line in catalog.split("</skills_instructions>")[0].splitlines():
                short = re.fullmatch(r"- ([\w.:-]+) \[(r\d+)\]", line.strip())
                long = re.fullmatch(r"- ([\w.:-]+): .*?\(file: (.+)\)", line.strip())
                if short:
                    name, alias = short.groups()
                    path = Path(roots[alias]) / name.split(":")[-1] / "SKILL.md"
                elif long:
                    name, raw = long.groups()
                    path = Path(raw)
                    if not path.is_absolute() and path.parts[0] in roots:
                        path = Path(roots[path.parts[0]]).joinpath(*path.parts[1:])
                else:
                    continue
                pairs.add((name, path.resolve()))
    return pairs


def run(command, cwd):
    result = subprocess.run(command, cwd=cwd, capture_output=True, encoding="utf-8", timeout=60)
    if result.returncode:
        raise ValueError("Codex catalog command unavailable or failed. Check CLI version and configuration.")
    return result.stdout


def supports(command, cwd):
    for line in run(command, cwd).splitlines():
        fields = line.split()
        if fields and fields[0] == "compress_skill_paths":
            return fields[-1] in ("true", "false") and not {"removed", "deprecated"}.intersection(fields)
    return False


class CompressionRestoresCatalog(ValueError):
    """The default catalog failed, but the supported compression trial succeeded."""


def check(commands, cwd, project, root, names, strict=False, plugin_root=None):
    expected = {(name, (root / name / "SKILL.md").resolve()) for name in names}
    skills = registered(commands["discover"], cwd, project)
    enabled = {(s["name"], Path(s["path"]).resolve()) for s in skills if s.get("enabled", True)}
    if strict and enabled != expected:
        raise ValueError("Unexpected benchmark skill selection")
    missing = expected - enabled
    if missing:
        raise ValueError("Missing or disabled registrations: " + ", ".join(sorted(n for n, _ in missing)))
    print(f"Registered {len(expected)}/{len(expected)}", flush=True)
    if plugin_root:
        plugin = {("pstack-codex:" + f.parent.name, f.resolve())
                  for f in (plugin_root / "skills").glob("*/SKILL.md")}
        if not plugin or plugin - enabled:
            raise ValueError(f"pstack registration incomplete: {len(plugin & enabled)}/{len(plugin)}")
        print(f"Registered {len(plugin)} pstack skills. Explicit-only skills stay out of the automatic catalog.")
        for pair in plugin:
            policy = pair[1].parent / "agents" / "openai.yaml"
            if not policy.exists() or "allow_implicit_invocation: false" not in policy.read_text(encoding="utf-8"):
                expected.add(pair)
    shown = visible(json.loads(run(commands["prompt"], cwd)))
    if strict and shown - expected:
        raise ValueError("Unexpected local skills in benchmark prompt")
    missing = expected - shown
    print(f"Model-visible {len(expected)-len(missing)}/{len(expected)}", flush=True)
    if missing:
        issue = "Missing from developer catalog: " + ", ".join(sorted(n for n, _ in missing))
        restored = False
        try:
            if supports(commands["features"], cwd):
                retry = visible(json.loads(run(commands["compressed"], cwd)))
                if expected <= retry:
                    restored = True
                else:
                    issue += "\nPath compression did not restore every required skill."
        except (ValueError, OSError, subprocess.SubprocessError, KeyError):
            issue += "\nCompression diagnostic unavailable."
        if restored:
            raise CompressionRestoresCatalog(issue + "\nTemporary path compression restored all required skills.")
        raise ValueError(issue)
    return {"registered": sorted(n for n, _ in expected & enabled),
            "visible": sorted(n for n, _ in expected & shown)}
