"""Managed project instructions. Never edits game scripts."""
import os
from pathlib import Path
import re
import tempfile
from hashlib import sha256
from detect_framework import linked

FILES={'codex':'AGENTS.md','claude':'CLAUDE.md','gemini':'GEMINI.md','vscode':'.github/copilot-instructions.md'}
START='<!-- forge-development-skills:begin '
END='<!-- forge-development-skills:end -->'

def content():
    return (Path(__file__).resolve().parents[1]/'references'/'policy.md').read_text(encoding='utf-8').strip()

def transform(text,mode):
    tail='\r\n' if '\r\n' in text else '\n'
    body=content().replace('\n',tail)
    prefix=''
    clean=text
    status='off'
    if START in text or END in text:
        if text.count(START)!=1 or text.count(END)!=1:
            raise ValueError('Incomplete or duplicate Forge markers')
        left,right=text.split(START)
        match=re.match(r'([0-9a-f]{64}) ([01]) -->(\r?\n)(.*?)\3'+re.escape(END),right,re.S)
        if not match: raise ValueError('Damaged Forge markers')
        digest,pad,newline,old=match.groups()
        if digest!=sha256(old.replace('\r\n','\n').encode()).hexdigest():
            raise ValueError('Local edits in managed Forge block. Move them outside before updating.')
        if pad=='1' and left.endswith(newline): left=left[:-len(newline)]
        suffix=right[match.end():].removeprefix(newline)
        if left and suffix and not left.endswith('\n'): left+=newline
        clean=left+suffix
        status='on' if old.replace('\r\n','\n')==content() else 'outdated'
    if mode=='status' or (mode=='on' and status=='on'): return status,text
    if mode=='off': return 'off',clean
    if clean and clean!='\ufeff' and not clean.endswith('\n'): prefix=tail
    digest=sha256(content().encode()).hexdigest()
    block=f'{START}{digest} {int(bool(prefix))} -->{tail}{body}{tail}{END}{tail}'
    return 'on',clean+prefix+block

def apply(root,mode,tool,dry=False):
    if not root.is_dir(): raise ValueError('Expected existing project directory')
    root=root.resolve()
    if root==root.parent or root==Path.home().resolve():
        raise ValueError('Choose the project directory, not the entire machine or user profile')
    pending=[]
    for name,rel in FILES.items():
        if tool not in (name,'all'): continue
        p=root/rel
        for path in (p.parent,p):
            if path.is_symlink() or (path.exists() and linked(path)): raise ValueError('Link: '+str(path))
        data=p.read_bytes() if p.exists() else b''
        try:
            state,text=transform(data.decode('utf8'),mode)
        except ValueError as exc:
            raise ValueError(f'{rel}: {exc}') from exc
        new=text.encode('utf8')
        if data!=new: pending.append((p,data,new))
        print(rel,state,'*' if data!=new else '')
    if dry or mode=='status': return
    for p,old,new in pending:
        p.parent.mkdir(exist_ok=True)
        if not p.exists():
            with p.open('xb') as f: f.write(new)
            continue
        if p.read_bytes()!=old: raise ValueError('Concurrent edit: '+str(p))
        with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as f:
            f.write(new)
        os.chmod(f.name,p.stat().st_mode)
        os.replace(f.name,p)
