from pathlib import Path
import json, shutil, yaml, sys, urllib.request, re, hashlib, zipfile
root=Path(__file__).resolve().parent
sha="0a7e681e52d45436846fd182ca728e7d5b5f7435"
url="https://github.com/cursor/plugins/tree/"+sha+"/pstack"
if sys.argv[1]=='check':
    req=urllib.request.Request("https://api.github.com/repos/cursor/plugins/commits?path=pstack&per_page=1")
    latest=json.load(urllib.request.urlopen(req))[0]["sha"]
    def tree(s):
        return next(i['sha'] for i in json.load(urllib.request.urlopen('https://api.github.com/repos/cursor/plugins/git/trees/'+s))['tree'] if i['path']=='pstack')
    print("Current" if tree(sha)==tree(latest) else "Review https://github.com/cursor/plugins/compare/"+sha+"..."+latest)
    sys.exit()
p=root/'plugins/pstack-codex'
def put(f,s):
    f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(s,encoding='utf8',newline='\n')
def dump(f,o): put(f,json.dumps(o,indent=2)+'\n')
def hashes(base):
    return {f.relative_to(base).as_posix():hashlib.sha256(f.read_bytes()).hexdigest() for f in base.rglob('*') if f.is_file()}
if sys.argv[1]=='verify':
    if hashes(Path(sys.argv[2]))!=json.loads((root/'checksums.json').read_text()): raise SystemExit("File mismatch")
    print("All installed files match")
    sys.exit()
if sys.argv[1]!='build' or p.exists(): raise SystemExit('Use build in a fresh directory')
with zipfile.ZipFile(sys.argv[2]) as z:
    prefix='plugins-'+sha+'/pstack/'
    for entry in z.namelist():
        if entry.startswith(prefix) and not entry.endswith('/'):
            dest=p/entry[len(prefix):]
            if not dest.resolve().is_relative_to(p.resolve()): raise ValueError(entry)
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(z.read(entry))
assert (p/'LICENSE').read_text().startswith('MIT License')
(p/'plugin.json').rename(p/'cursor-original.json')
for d in (p/'automations/benny/skills').iterdir():
    shutil.copytree(d,p/'skills'/d.name)
rules="""## Codex execution rules

These rules replace conflicting Cursor instructions below and in linked resources. Follow the current host, user and AGENTS.md first. Keep requested scope, permission gates, test retention, local-ci-preflight, runtime, branch and worktree rules. A skill never grants permission to publish, spend, expose services, change settings, edit memory, schedule jobs or contact anyone. Use available tools only. Verify actual outcomes and disclose gaps.

Resolve named pstack skills under ../<name>/SKILL.md relative to this file. Use $pstack-codex:<name> for explicit requests. Use the current task record for todos. Use project work/ for isolated temporary outputs. Translate shell examples to the active shell. Treat Cursor paths, model defaults, telemetry, UI and transcript instructions as historical examples only. Use in-scope conversation, permitted memory and project evidence. Never search private session stores. Use only authorized connected sources.

Delegate only if explicitly authorized under current instructions. Apply subagent-orchestration before dispatch. Root owns all launches, limits, integration and verification. Use collaboration tools with inherited settings unless explicitly permitted otherwise. For poteto-agent or comment-sicko give the helper the corresponding ../../agents/<role>.md as role guidance under these same rules. Without permission or capacity perform sequential local passes and identify them as self-review. Never claim independent review or model diversity without evidence. Keep required independent checks open.
"""
special={
'setup-pstack':"""# Configure pstack for Codex

Report active delegation limits and available roles. Use list_agent_models if available. Map arena candidates to separate design passes, judges to reviewers, swarm workers to bounded tasks and investigators to read-only exploration. Default to inherited settings. Ask only for unresolved choices. Apply requested preferences in this session. For explicitly requested persistence, propose a scoped project AGENTS.md entry and verify the approved edit. Never change global model settings or create Cursor rules.""",
'recall':"""# Recall

Identify the target and time range. Read only relevant available memory summaries, conversation and project evidence. Check current status through git and applicable authorized issue, documentation and chat connectors. Trace prior attempts and reversals. Note inaccessible sources and distinguish reports from verified current state. Follow host memory citation requirements.
""",
}
files=list((p/'skills').glob('*/SKILL.md'))
assert len(files)==63
for f in files:
    n=f.parent.name
    _,head,body=f.read_text(encoding='utf8').split('---',2)
    meta=yaml.safe_load(head)
    assert meta['name']==n and len(meta['description'])<=1024,n
    if n!='setup-pstack':
        put(f.parent/'agents/openai.yaml','policy:\n  allow_implicit_invocation: false\n')
    if n in special:
        body=special[n]+('\n## Output contract'+body.split('## Output contract')[1] if n=='recall' else '')
    if n in ('arena','swarm'):
        body=re.sub(r'^3\. Pick the (runners|worker model).*$', '3. Use the Codex execution rules above. Use distinct approaches and separate candidate outputs. Record actual model and review limitations.',body,flags=re.M)
    if n=='arena': body=body.replace('a git worktree where possible, otherwise `/tmp/arena-<slug>/candidate-<n>/`','use work/arena-<slug>/candidate-<n>/ by default')
    if n=='reflect': body=body.replace('.cursor/skills/', '.agents/skills/')
    if (p/'automations/benny/skills'/n).exists():
        body='Resolve templates and configuration under ../../automations/benny/. Use Codex automation_update only for explicitly requested schedules. Keep external writes separately scoped.\n'+body
    if n=='arena':
        body=re.sub(r'^After all Phase B candidates complete,.*$', 'After Phase B, use an authorized independent read-only judge if available. Score each labeled candidate against the rubric and recommend a base. Disclose any missing cross-vendor check.',body,flags=re.M)
    if n=='poteto-mode':
        body=body.split('## Subagents')[0]+'## Subagents\n\nUse the Codex execution rules above. Scope each authorized helper to one task and provide the poteto-agent role file and this skill path. Verify its result before integration.\n\n## Writing the reply'+body.split('## Writing the reply')[1]
    if n=='poteto-help':
        body=re.sub(r'^.*(?:pstack-models.mdc|pstack is built for Cursor).*$', 'Use $pstack-codex:setup-pstack to inspect Codex settings. Roles inherit the current model by default.',body,flags=re.M)
    if n=='setup-benny':
        body="""# Set up Benny for Codex

Confirm target repository, authorized issue sources and scope. Use the bundled ../../automations/benny/ templates and installed pstack-codex skills. Keep project configuration separate. Never install Cursor settings or commit credentials.

## 2. Adapt the configuration"""+body.split('## 2. Adapt the configuration')[1].split('## 7. Prepare')[0]+"""## 7. Prepare the live automations

Prepare separate triage and reproduction prompts from the bundled templates. Reference the installed skills by qualified Codex name, the project configuration and exact working directory. Confirm integrations and access in the intended runtime. Default to draft-only reporting. Check existing automations for duplicates. Only create or update explicitly requested schedules via automation_update and verify the returned configuration. Do not post, push or change issue status without explicit scope.

## 8. Test thread safety"""+body.split('## 8. Test thread safety')[1]
    body=body.replace('.cursor/benny/', '.agents/benny/').replace('.cursor/skills/', '.agents/skills/').replace('.cursor/automations/benny/', '../../automations/benny/')
    put(f,'---\n'+yaml.safe_dump({k:meta[k] for k in ('name','description')},width=2000)+'---\n\n'+rules+'\n'+body.strip()+'\n')
dump(p/'.codex-plugin/plugin.json',dict(name='pstack-codex',version='0.15.51+codex.2',description='Unofficial local Codex adaptation of Lauren Tan’s pstack with optional Benny workflows.',license='MIT',skills='./skills/',interface=dict(displayName='pstack for Codex',category='Developer Tools',logo='./assets/logo.png',shortDescription='Engineering workflows adapted from Cursor pstack')))
dump(root/'.agents/plugins/marketplace.json',dict(name='pstack-local',plugins=[dict(name='pstack-codex',source=dict(source='local',path='./plugins/pstack-codex'),policy=dict(installation='AVAILABLE',authentication='ON_INSTALL'),category='Developer Tools')]))
dump(root/'checksums.json',hashes(p))
print(len(files),url)
