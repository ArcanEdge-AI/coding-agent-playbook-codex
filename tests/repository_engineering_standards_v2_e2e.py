"""Exercise shipped commands using private, synthetic inputs."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

scripts = Path(__file__).resolve().parents[1] / "skills/repository-engineering-standards/scripts"
work = Path(tempfile.mkdtemp(prefix="standards-v2-"))
print(work, flush=True)


def cli(name, *args, code=0):
    result = subprocess.run([sys.executable, "-I", "-B", scripts / (name + ".py"), *args],
                            capture_output=True)
    assert result.returncode == code, result.stderr
    return json.loads(result.stdout)


def put(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf8", newline="")


project = work / "project"
project.mkdir()
assert cli("inventory", project)["state"] == "empty"
put(project / ".env.js", "private-value")
assert cli("inventory", project)["state"] == "unknown"
put(project / "package.json", '{"scripts":{"prepare":"echo fired > trap"}}')
put(project / "app/pubspec.yaml", "name: app")
before = {p: p.read_bytes() for p in project.rglob("*") if p.is_file()}
report = cli("inventory", project)
assert report["state"] == "mixed" and report["ignored"] == "unknown"
assert report["indicators"] == report["manifests"] == ["app/pubspec.yaml", "package.json"]
assert report["errors"] == report["skipped"] == []
assert before == {p: p.read_bytes() for p in project.rglob("*") if p.is_file()}
assert cli("inventory", work / "missing", code=2)["state"] == "incomplete"
link = work / "link"
if os.name == "nt":
    import _winapi
    _winapi.CreateJunction(str(project), str(link))
else:
    link.symlink_to(project, target_is_directory=True)
assert cli("inventory", link, code=0 if os.name == "nt" else 2)["state"] == "incomplete"
assert not cli("inventory", link / "app", code=2)["indicators"]

put(project / "package.json", json.dumps({"scripts": {
    "validate": "npm run lint", "lint": "eslint .", "lint:old": "eslint .",
    "lint:manual": "eslint .", "check:opaque": "sh $TASK"}}))
put(project / "eslint.config.js", "export default []")
put(project / "policy.json", json.dumps({"eslint.config.js": "f" * 64}))
put(project / "README.md", "Use npm run lint:manual")
entry = cli("audit", project)["components"][0]
assert entry["documentedOnly"] == ["lint:manual"]
assert entry["checks"]["unreferenced_controls"] == ["check:opaque", "lint:old"]
assert entry["consumers"]["calls"]["validate"] == ["lint"]
assert entry["consumers"]["implicitCandidates"] == ["eslint.config.js"]
assert entry["consumers"]["pinCandidates"] == [{"source": "policy.json", "target": "eslint.config.js"}]
opaque = cli("audit", project, "--entry", "check:opaque")
assert any("terminal control" in item for item in opaque["limitations"])
assert "lint" not in opaque["components"][0]["reachableScripts"]


git_env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
git_env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")


def git(root, *args, success=True):
    proc = subprocess.run(["git", *args], env=git_env, cwd=root, capture_output=True)
    assert (proc.returncode == 0) == success, proc.stderr
    return proc.stdout


repo = work / "source"
repo.mkdir()
git(repo, "init", "--template=", "-b", "main")
git(repo, "config", "user.email", "test@example.invalid")
git(repo, "config", "user.name", "Fixture")
put(repo / "main.ts", "export {}")
put(repo / "Icon.svg", "<svg/>")
put(repo / ".gitignore", "generated.ts\n")
git(repo, "add", ".")
git(repo, "commit", "-m", "base")
put(repo / "main.ts", "import './helper'")
put(repo / "helper.ts", "export {}")
put(repo / "generated.ts", "export {}")
git(repo, "add", "main.ts")
index = repo / ".git/index"
original = index.read_bytes()
missing = cli("inputs", repo, "helper.ts", "routes/fallback.ts", "icon.svg", "generated.ts", code=1)
assert missing["required"] == {"helper.ts": "missing", "routes/fallback.ts": "missing",
                               "icon.svg": "case-mismatch", "generated.ts": "missing"}
assert index.read_bytes() == original
git(repo, "add", "helper.ts")
assert cli("inputs", repo, "helper.ts", "--base", "HEAD")["changed"] == ["helper.ts"]
assert not cli("inputs", repo, "main.ts", "--candidate", "HEAD", "--base", "HEAD")["changed"]

def compare(old, new, code, **overrides):
    record = dict(schema=1, trusted="rules-v1", candidate="rules-v1", complete=True,
                  before=old, after=new, moves={}, retired=[])
    record.update(overrides)
    proc = subprocess.run([sys.executable, "-I", "-B", scripts / "compare.py"],
                          input=json.dumps(record).encode(), capture_output=True)
    assert proc.returncode == code, proc.stdout
    return json.loads(proc.stdout)


eligible = {"api/test/router", "ui", "shared", "generated"}
exempt = {"generated"}
effective = set(["ui", "shared", "ui"])
old_gaps = eligible - exempt - {"api/test/router"}
new_gaps = eligible - exempt - effective
loss = compare(sorted(old_gaps), sorted(new_gaps), 1)
assert loss["new"] == ["api/test/router"] and loss["absent"] == ["shared", "ui"]

assert compare(["a", "keep"], ["b", "keep"], 1)["new"] == ["b"]
assert compare(["a"], ["b"], 0, moves={"a": "b"})["new"] == []
assert compare(["a"], ["a", "a"], 1)["new"] == ["a"]
assert compare([], ["a", "b"], 1, retired=["a", "b"])["returned"] == ["a", "b"]
assert compare([], [], 0)["absent"] == []
assert compare(["a"], ["a"], 2, candidate="new-tool")["blocked"]
assert compare([], [], 2, complete=False)["blocked"]

hooks = repo / "handlers"
hooks.mkdir()
remote = work / "local.git"
remote.mkdir()
git(remote, "init", "--bare", "--template=")
for _ in range(2):
    git(repo, "config", "core.hooksPath", str(hooks))
    put(hooks / "pre-commit", "#!/bin/sh\nexec sh handlers/check --cached\n")
    put(hooks / "check", """#!/bin/sh
echo called >> .git/record
if test "$1" = --cached; then
  git grep -q --cached -e BAD -- '*.ts'
else
  git grep -q -e BAD "$1" -- '*.ts'
fi
case $? in
0) exit 7 ;;
1) exit 0 ;;
*) exit 2 ;;
esac
""")
    put(hooks / "pre-push", """#!/bin/sh
status=0
while read src oid dst old; do
  echo "$dst" >> .git/tips
  sh handlers/check "$oid" || status=7
done
exit "$status"
""")
    for file in hooks.iterdir():
        file.chmod(0o755)
name = "nested space/r\u00e9sum\u00e9.ts"
put(repo / name, "BAD\r\n")
git(repo, "add", name)
put(repo / name, "OK\n")
staged = git(repo, "ls-files", "-s", "-z")
git(repo / "nested space", "commit", "-m", "reject", success=False)
assert git(repo, "ls-files", "-s", "-z") == staged and (repo / name).read_bytes() == b"OK\n"
assert (repo / ".git/record").read_text().splitlines() == ["called"]
git(repo, "commit", "--no-verify", "-m", "bypassed")
git(repo, "branch", "bad")
git(repo, "add", name)
put(repo / name, "BAD")
git(repo, "commit", "-m", "good")
assert (repo / name).read_bytes() == b"BAD"
git(repo, "push", str(remote), "main", "bad", success=False)
assert set((repo / ".git/tips").read_text().splitlines()) == {"refs/heads/main", "refs/heads/bad"}
assert not git(remote, "for-each-ref")
git(repo, "push", str(remote), "main")
assert git(remote, "rev-parse", "main") == git(repo, "rev-parse", "HEAD")
git(repo, "mv", name, "renamed.ts")
git(repo, "commit", "-m", "rename")
git(repo, "update-index", "--force-remove", "renamed.ts")
for failure in ["missing-tool-standards-v2", "trap 'exit 130' INT; kill -INT $$; exit 130"]:
    put(hooks / "pre-commit", "#!/bin/sh\n" + failure + "\n")
    staged = git(repo, "ls-files", "-s", "-z")
    git(repo, "commit", "-m", "stop", success=False)
    assert staged == git(repo, "ls-files", "-s", "-z")
assert (repo / "renamed.ts").read_bytes() == b"BAD"
put(project / "eslint.config.js", 'export default [{rules:{"example":"off"}}]')
assert cli("audit", project)["components"][0]["disabledCandidates"] == [
    {"file": "eslint.config.js", "line": 1, "rule": "example"}]
