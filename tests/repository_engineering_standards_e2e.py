"""Exercise the published audit CLI on a new disposable repository."""
import json
import os
from pathlib import Path
import subprocess
import sys

helper = Path(__file__).resolve().parents[1] / "skills/repository-engineering-standards/scripts/audit.py"
root = Path(sys.argv[1]).resolve()
root.mkdir()
env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")


def put(path, value):
    p = root / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(value, encoding="utf8")


def git(*args):
    subprocess.run(["git", *args], cwd=root, env=env, check=True, capture_output=True)


def snapshot():
    return {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}


def audit(*args):
    before = snapshot()
    output = subprocess.check_output([sys.executable, "-I", "-B", helper, root, *args], env=env)
    assert snapshot() == before
    assert b"PRIVATE_MARKER" not in output
    return json.loads(output)


assert audit()["checks"]["staged_protection"]["status"] == "unknown"
git("init", "-q")
git("config", "core.autocrlf", "false")
put("package.json", json.dumps({"scripts": {
    "lint": "eslint src --max-warnings 50", "lint:check": "eslint .",
    "lint:strict": "eslint . --max-warnings=0", "validate": "npm run lint:check",
    "validate:full": "npm run lint:strict", "check:release": "npm run validate",
    "check:manual": "eslint .", "lint:unused": "eslint .", "test": "echo PRIVATE_MARKER"}}))
put("README.md", "Use " + chr(96) + "check:manual" + chr(96))
put(".github/workflows/test.yml", "run: npm run check:release")
put("eslint.config.mjs", """const fast = process.env.FAST === '1';
export default [{ ignores: ['**/*.test.ts', 'build/**'] },
{rules: { 'no-debugger': 'warn',
...(fast && {
'no-console': 'off',
})}}];
throw Error('PRIVATE_MARKER')
""")
put("tsconfig.json", '{\n // comment\n "compilerOptions":{"paths":{"@/*":["src/*"]}}}')
put("src/test file.test.ts", "import x from '@/missing';")
put("mobile/pubspec.yaml", "name: example")
put("mobile/lib/use.dart", "import 'package:example/helper.dart';")
put("src/live.cjs", "require('./café.cjs')")
put("tools/Makefile", "lint:\n\truff check src\nverify: lint\nlint-all:\n\truff check .\n")
git("add", ".")
put("src/missing.ts", "export default 1")
put("src/café.cjs", "module.exports=1")
put("mobile/lib/helper.dart", "void helper() {}")
put("migrations/001.sql", "select 1")
put(".env", "PRIVATE_MARKER")
put("src/live.cjs", "require('./café.cjs')\n// PRIVATE_MARKER")
bad = audit()
assert audit() == bad
c = bad["components"][0]["checks"]
assert len(c["lint_variants"]) >= 3
assert c["rule_enforcement"][0]["rule"] == "no-debugger"
assert bad["checks"]["staged_protection"]["status"] == "missing"
deps = bad["checks"]["untracked_inputs"]
assert len(deps["references"]) == 3 and deps["review"] == ["migrations/001.sql"]
assert [e["matchingFiles"] for e in c["broad_exclusions"]] == [1]
assert c["environment_relaxation"][0]["variables"] == ["FAST"]
assert c["acceptance_drift"] and bad["components"][1]["checks"]["lint_variants"]
assert "lint:unused" in c["unreferenced_controls"]
assert "check:release" not in c["unreferenced_controls"]
assert "check:manual" in bad["components"][0]["documentedOnly"]
assert not audit("--entry", "validate:full")["components"][0]["checks"]["rule_enforcement"]
git("config", "core.hooksPath", ".hooks")
put(".hooks/pre-commit", "#!/bin/sh\nnpm exec lint-staged\n")
(root / ".hooks/pre-commit").chmod(0o755)
git("add", "src", "mobile", "migrations")
put("package.json", json.dumps({"scripts": {"lint": "eslint . --max-warnings 0",
                                            "validate": "npm run lint"}}))
put("eslint.config.mjs", "export default [{ ignores: ['build/**'] }];")
ok = audit()
assert ok["checks"]["staged_protection"]["status"] == "staged signal"
assert not any(ok["checks"]["untracked_inputs"].values())
assert not any(ok["components"][0]["checks"].values())
print("All eight checks, explicit entry, Makefile, non-Git, repeatability and unchanged fixtures passed.")

put("package.json", json.dumps({"scripts": {
    "lint": "eslint .", "validate": "npm run lint -- --max-warnings 0",
    "ci": "npm run lint"}}))
put("eslint.config.mjs", "export default [{rules: {'no-alert': 'warn'}}]")
assert not audit("--entry", "validate")["components"][0]["checks"]["rule_enforcement"]
assert audit("--entry", "ci")["components"][0]["checks"]["rule_enforcement"]
assert audit()["components"][0]["checks"]["rule_enforcement"]
print("Forwarded and conflicting warning budgets passed.")

put("package.json", json.dumps({"scripts": {
    "validate": 'eslint "src/**/*.ts" --max-warnings 0 && eslint "tests/**/*.ts" || true',
    "lint": "eslint 'tests/**/*.ts'",
    "lint:strict": "eslint . --max-warnings 0 || true",
    "lint:normal": "eslint . --max-warnings 0",
    "lint:pair": "eslint src && eslint tests",
    "ci": "npm run lint:pair -- --max-warnings 0",
}}))
put("eslint.config.mjs", """export default [{settings: {flag: 0}, rules: {
  "no-debugger": 0, "no-alert": [1], "eqeqeq": 2
}}, {rules: {"x": process.env.FAST ? "off" : "error"}}]""")
component = audit("--entry", "validate")["components"][0]
checks = component["checks"]
selected = list(component["lintOnPath"].values())
assert [s["scope"] for s in selected] == [["src/**/*.ts"], ["tests/**/*.ts"]]
assert [s["maxWarnings"] for s in selected] == [0, -1]
assert all(s.get("failureSuppressed") for s in selected)
assert any(s["script"] == "lint" and s["scope"] == ["tests/**/*.ts"] for s in checks["lint_variants"])
assert [row["rule"] for row in component["disabledCandidates"]] == ["no-debugger"]
assert [row["rule"] for row in checks["rule_enforcement"]] == ["no-alert"]
assert [row["rule"] for row in checks["environment_relaxation"]] == ["x"]
pair = audit("--entry", "ci")["components"][0]["lintOnPath"]
assert {tuple(v["scope"]): v["maxWarnings"] for v in pair.values()} == {("src",): -1, ("tests",): 0}
for entry in ("lint:strict", "lint:normal"):
    rows = audit("--entry", entry)["components"][0]["checks"]
    suppressed = entry == "lint:strict"
    assert any(row.get("failureSuppressed") for row in rows["acceptance_drift"]) == suppressed
    assert bool(rows["rule_enforcement"]) == suppressed
print("Quoted scopes, chained lint, swallowed failures and rule severity attribution passed.")
