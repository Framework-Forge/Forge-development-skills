"""Offline smoke tests. Only write into a new temporary directory."""
import json
import os
from pathlib import Path
import sys
import tempfile
import subprocess
import hashlib
from zipfile import ZipFile
import shutil
sys.dont_write_bytecode=True
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
import forge

def run(*args,cwd=root,fail=False):
    r=subprocess.run([sys.executable,'-B','forge.py',*args],cwd=cwd,text=True,encoding='utf8',
                     capture_output=True,env={**os.environ,'PYTHONUTF8':'1'})
    assert bool(r.returncode)==fail,(args,r.stdout,r.stderr)
    return r.stdout+r.stderr

def digest(p):
    return {f.relative_to(p):hashlib.sha256(f.read_bytes()).hexdigest() for f in p.rglob('*') if f.is_file()}

def check(project):
    a=project/'.agents/skills'
    assert (a/forge.NAME/'references/state.md').exists()
    for alias in ['conversao','conversion','criar','create']:
        assert (project/'.claude/skills'/alias/'SKILL.md').exists()
        assert (a/alias/'SKILL.md').exists()
        assert (project/'.github/skills'/alias/'SKILL.md').exists()
    commands=list((project/'.gemini/commands').glob('*.toml'))
    assert len(commands)==len(forge.ROUTES)*2
    for c in commands:
        text=c.read_text(encoding='utf8')
        assert '{{args}}' in text
        if sys.version_info>=(3,11):
            import tomllib
            assert '{{args}}' in tomllib.loads(text)['prompt']
    if 'quick_validate' in sys.modules:
        for path in project.rglob('SKILL.md'):
            ok,msg=quick_validate.validate_skill(path.parent)
            assert ok,(path,msg)

if '--official' in sys.argv:
    import quick_validate
    for file in [root/'SKILL.md',*(root/'Skills').rglob('SKILL.md')]:
        ok,msg=quick_validate.validate_skill(file.parent)
        assert ok,(file,msg)
run('validate')
with tempfile.TemporaryDirectory() as tmp:
    d=Path(tmp)
    work=d/'[teste] da instalação'
    work.mkdir()
    run('install','all',work,'--dry-run')
    assert not list(work.iterdir())
    run('install','all',work)
    check(work)
    before=digest(work)
    assert 'files changed: 0' in run('install','all',work)
    assert digest(work)==before
    alias=work/'.agents/skills/conversion/SKILL.md'
    alias.write_text('customized',encoding='utf8')
    before=digest(work)
    assert 'Conflict' in run('install','all',work,'--update',fail=True)
    assert digest(work)==before
    print('PASS all, aliases, dry run, idempotence, conflict, receipts, TOML',flush=True)
    for tool,base in [('portable','skills'),('codex','.agents/skills'),('vscode','.github/skills'),('gemini','.agents/skills'),('claude','.claude/skills')]:
        folder=d/tool
        folder.mkdir()
        run('install',tool,folder,'--no-aliases')
        skill=folder/base/forge.NAME
        assert [p for p in folder.rglob('SKILL.md')]==[skill/'SKILL.md']
        assert (skill/'assets/resource/server/state.lua').is_file()
    print('PASS portable, codex, gemini, claude')
    cfg=work/'AGENTS.md'
    original='Configuração existente\r\nNão apagar'.encode()
    cfg.write_bytes(original)
    run('rules','on',work,'--dry-run')
    assert cfg.read_bytes()==original and not (work/'CLAUDE.md').exists()
    run('rules','on',work)
    assert (work/'.github/copilot-instructions.md').is_file()
    assert run('rules','status',work).count(' on')==4
    before=digest(work)
    run('rules','on',work)
    assert before==digest(work)
    gem=work/'GEMINI.md'
    saved=gem.read_bytes()
    gem.write_bytes(saved.replace(b'Forge Framework',b'Custom'))
    assert 'Local edits' in run('rules','off',work,fail=True)
    assert digest(work)[Path('AGENTS.md')]==before[Path('AGENTS.md')]
    gem.write_bytes(saved)
    run('rules','off',work)
    assert cfg.read_bytes()==original
    run('rules','on',work,'--tool','claude')
    assert run('rules','status',work).count(' on')==1
    ui=d/'painel'
    run('new',ui,'--ui')
    assert len(digest(ui))==8
    assert "ui_page 'web/index.html'" in (ui/'fxmanifest.lua').read_text()
    assert (ui/'web/app.js').exists()
    print('PASS project rules, user edits, reversible block, per-tool scope, UI scaffold')
    item=d/'test_resource'
    run('new',item)
    assert len(digest(item))==4
    before=digest(item)
    run('new',item,fail=True)
    assert before==digest(item)
    report=json.loads(run('scan',item))
    assert report['candidates']==[]
    assert 'PR-vehicle' in report['counts'] and 'provider' in report['counts']
    f=item/'legacy.lua'
    f.write_text("local player = ESX.GetPlayerFromId(source)", encoding='utf8')
    assert json.loads(run('scan',item))['candidates']==['ESX']
    f.write_text("--[=[\nESX\n]=]\n-- @pr_bridge/init.lua\nlocal a=exports['qb-core']:GetCoreObject()\nlocal b=exports.qbx_core:GetPlayer(4)\n",encoding='utf8')
    (item/'node_modules').mkdir()
    (item/'node_modules/fake.lua').write_text('ESX')
    before=digest(item)
    report=json.loads(run('scan',item))
    assert report['status']=='mixed' and set(report['candidates'])=={'QB','QBX'}
    assert any(e['file']=='legacy.lua' and e['line']==5 for e in report['evidence'])
    assert digest(item)==before
    print('PASS read-only scan, ignored files, ambiguity, source lines, no overwrite')
    if '--dist' in sys.argv:
        for name in ('forge-kit',forge.NAME):
            with ZipFile(root/'dist'/(name+'.zip')) as z: z.extractall(d/'release')
        extracted=d/'release'/'forge-kit'
        run('validate',cwd=extracted)
        fresh=d/'fresh'
        fresh.mkdir()
        run('install','all',fresh,cwd=extracted)
        check(fresh)
        assert digest(fresh/'.agents/skills'/forge.NAME)==digest(d/'release'/forge.NAME)
        # Simulate an update with a changed guide and unchanged installed copy.
        doc=extracted/'references/fix.md'
        doc.write_text(doc.read_text(encoding='utf8')+'\nRevised\n',encoding='utf8',newline='\n')
        assert 'Conflict' in run('install','all',fresh,cwd=extracted,fail=True)
        run('install','all',fresh,'--update',cwd=extracted)
        assert (fresh/'.agents/skills'/forge.NAME/'references/fix.md').read_bytes()==doc.read_bytes()
        print('PASS extracted packages, parity, update')
if shutil.which('luac') and shutil.which('lua'):
    for file in root.glob('assets/**/*.lua'):
        subprocess.run(['luac','-p',file],check=True)
    for case in ('state','panel'):
        subprocess.run(['lua','tests/'+case+'.lua'],cwd=root,check=True)
else:
    print('SKIP Lua tests: install Lua 5.4 and luac')
if '--official' in sys.argv: print('PASS official quick_validate on source and installed skills')
