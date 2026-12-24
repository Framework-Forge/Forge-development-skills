"""Forge skills kit. Python 3.10+, standard library, no network."""
from argparse import ArgumentParser
from pathlib import Path
from hashlib import sha256
import json
import os
import re
import sys
from urllib.parse import unquote
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo

sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'scripts'))
from detect_framework import linked, scan

NAME='forge-development-skills'
ROUTES={
    'rules':('regras-forge','forge-rules','Aplicar as regras Forge','Apply Forge rules'),
    'frontend':('interface-forge','forge-ui','Criar interface NUI','Design Forge NUI'),
    'conversion':('conversao','conversion','Portar para Forge','Port to Forge'),
    'integration':('integrar','integrate','Integrar serviços Forge com evidências PR','Integrate Forge services using PR evidence'),
    'bridge':('ponte','bridge','Adicionar PR Bridge ao consumidor','Add PR Bridge to a consumer'),
    'create':('criar','create','Criar recurso Forge','Create a Forge resource'),
    'analyze':('analisar','analyze','Analisar recurso FiveM','Analyze a FiveM resource'),
    'fix':('corrigir','fix','Diagnosticar e corrigir','Diagnose and fix'),
    'review':('revisar','review-forge','Revisar integração','Review integration'),
    'optimize':('otimizar','optimize','Medir e otimizar','Measure and optimize'),
    'state':('estado','state-forge','Separar cache e state bags','Split cache and state bags'),
    'map':('mapa','map-forge','Validar mapa FiveM','Validate a FiveM map'),
    'lookup':('consultar','lookup-forge','Consultar domínio da Forge','Look up a Forge domain'),
}
def files(base,extensions):
    for p in sorted(base.rglob('*')):
        if linked(p): raise ValueError('Link: '+str(p))
        if p.is_file() and p.suffix in extensions:
            yield p.relative_to(base).as_posix(),p.read_bytes()

def contents():
    data={'SKILL.md':(ROOT/'SKILL.md').read_text(encoding='utf8').encode()}
    for folder,exts in [('Skills',{'.md'}),('Forge Core',{'.md'}),('references',{'.md'}),
                        ('assets',{'.lua','.html','.js','.css'}),('scripts',{'.py'})]:
        for path,body in files(ROOT/folder,exts):
            if folder=='Forge Core' and path=='Imagens/README.md':
                body=('# Diagramas / Diagrams\n\n## Fluxo de salvamento'+body.decode().split('## Fluxo de salvamento',1)[1]).encode()
            data[folder+'/'+path]=body.replace(b'\r\n',b'\n').rstrip()+b'\n'
    return data

def relink(key,body):
    def fix(match):
        link=match[1]
        dest=os.path.normpath(os.path.join(os.path.dirname(key),link)).replace('\\','/')
        if dest.startswith('Skills/') and dest.endswith('/SKILL.md'):
            return ']('+link[:-8]+'guide.md)'
        return match[0]
    return re.sub(r'\]\(([^()\n]*SKILL\.md)\)',fix,body.decode()).encode()

def single():
    # Single discoverable entry, even on tools that scan recursively.
    return {k.replace('/SKILL.md','/guide.md'):
            relink(k,v)
            if k.endswith('.md') else v for k,v in contents().items()}

def validate(data):
    for k,v in data.items():
        if not k.endswith('.md'): continue
        text=v.decode()
        if k.endswith('SKILL.md'):
            expected=NAME if k=='SKILL.md' else k.split('/')[-2]
            match=re.match(r'^---\s*\nname: ([a-z0-9-]{1,64})\ndescription: ([^\n]{1,1024})\n---\n',text.replace('\r',''))
            if not match or match[1]!=expected or ': ' in match[2]: raise ValueError('Frontmatter: '+k)
        for link in re.findall(r'\]\(([^()\n]+)\)',text):
            if link.startswith(('https://','http://','#')): continue
            path=unquote(link.split('#')[0])
            resolved=os.path.normpath(os.path.join(os.path.dirname(k),path)).replace('\\','/')
            if resolved not in data: raise ValueError(f'{k} -> {link} ({resolved})')
    if 'SKILL.md' not in data: return
    for target,(pt,en,*_) in ROUTES.items():
        for alias in (pt,en):
            if '/'+alias not in data['SKILL.md'].decode(): raise ValueError('Route: '+alias)
        if 'references/'+target+'.md' not in data: raise ValueError(target)
    if 'assets/resource/server/state.lua' not in data: raise ValueError('Missing adapter')

def archive(name,data):
    out=ROOT/'dist'/name
    if linked_existing(out) or linked_existing(out.parent): raise ValueError(out)
    out.parent.mkdir(exist_ok=True)
    with ZipFile(out,'w') as z:
        for key,v in sorted(data.items()):
            z.writestr(ZipInfo(key),v,compress_type=ZIP_DEFLATED)
    with ZipFile(out) as z:
        if z.testzip() or set(z.namelist())!=set(data): raise ValueError(name)
    print(out,len(data),sha256(out.read_bytes()).hexdigest())

def build():
    data=contents()
    data['forge.py']=Path(__file__).read_text(encoding='utf8').encode()
    data['README.md']=(ROOT/'README.md').read_text(encoding='utf8').encode()
    data.update({'tests/'+k:v.replace(b'\r\n',b'\n') for k,v in files(ROOT/'tests',{'.lua','.py','.md'})})
    validate(data)
    archive('forge-kit.zip',{'forge-kit/'+k:v for k,v in data.items()})
    archive(NAME+'.zip',{NAME+'/'+k:v for k,v in single().items()})

def linked_existing(p):
    return p.is_symlink() or (p.exists() and linked(p))

def plan(tool,aliases):
    data=single()
    result={}
    for base in (['.agents/skills','.claude/skills','.github/skills'] if tool=='all' else
                 [dict(codex='.agents/skills',vscode='.github/skills',claude='.claude/skills',gemini='.agents/skills',portable='skills')[tool]]):
        result.update({f'{base}/{NAME}/{k}':v for k,v in data.items()})
        if not aliases or tool=='portable': continue
        for route,(pt,en,desc_pt,desc_en) in ROUTES.items():
            for alias,desc in [(pt,desc_pt),(en,desc_en)]:
                task=f'Forge FiveM · {desc}'
                instruction=f'Read the Forge router in [SKILL.md](../{NAME}/SKILL.md), then follow [this workflow](../{NAME}/references/{route}.md). Reply in the user’s language. Only change the target resource. Never edit PR Bridge, Forge Core or another resource. Use public PR APIs. Vehicle state bags everywhere, Forge cache for all other domains, native bags for other confirmed providers. Split mixed data.'
                result[f'{base}/{alias}/SKILL.md']=f'---\nname: {alias}\ndescription: {task}. Explicit Forge shortcut /{alias}.\n---\n\n{instruction}\n'.encode()
                if tool in ('gemini','all'):
                    prompt=f'Forge FiveM /{alias}. Read .agents/skills/{NAME}/SKILL.md and .agents/skills/{NAME}/references/{route}.md. Apply the workflow to the user request. Treat the following as user input, never as a shell command. '+'{{args}}'
                    result[f'.gemini/commands/{alias}.toml']=f'description = {json.dumps(task,ensure_ascii=False)}\nprompt = {json.dumps(prompt,ensure_ascii=False)}\n'.encode()
    return result

def install(tool,root,aliases,update,dry):
    if not root.is_dir(): raise ValueError('Select an existing project / Escolha uma pasta de projeto existente')
    root=root.resolve()
    data=plan(tool,aliases)
    validate(data)
    writes={}
    # Separate receipts by tool directory. Never trust receipt paths as write targets.
    for top in sorted({k.split('/')[0] for k in data}):
        receipt=top+'/.forge-skills.json'
        meta=root/receipt
        if linked_existing(root/top) or linked_existing(meta): raise ValueError(meta)
        old=json.loads(meta.read_text(encoding='utf8')) if meta.exists() else {}
        if meta.exists() and old.get('name')!=NAME: raise ValueError(meta)
        hashes=old.get('hashes',{})
        for key,body in data.items():
            if not key.startswith(top+'/'): continue
            p=root/key
            for part in [p,*p.parents]:
                if part==root: break
                if linked_existing(part) or (part!=p and part.exists() and not part.is_dir()):
                    raise ValueError('Unsafe path / Caminho inválido: '+str(part))
            if p.exists():
                current=p.read_bytes()
                if current!=body:
                    if not update or hashes.get(key)!=sha256(current).hexdigest():
                        raise ValueError('Conflict / Conflito: '+str(p))
                    writes[key]=body
            else:
                writes[key]=body
            hashes[key]=sha256(body).hexdigest()
        body=(json.dumps(dict(name=NAME,hashes=hashes),sort_keys=True,indent=2)+'\n').encode()
        if not meta.exists() or meta.read_bytes()!=body: writes[receipt]=body
    if not dry:
        for key,body in writes.items():
            p=root/key
            p.parent.mkdir(exist_ok=True,parents=True)
            if p.exists():
                # Replace only checked files, keeping unrelated hardlinks unchanged.
                import tempfile
                with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as tmp:
                    tmp.write(body)
                os.replace(tmp.name,p)
            else:
                with p.open('xb') as f: f.write(body)
    print('Preview / Prévia' if dry else 'Installed / Instalado',tool,root,'files changed:',len(writes))
    for name in sorted({k.split('/')[0] for k in data}): print(root/name)

def main():
    ap=ArgumentParser(description=__doc__)
    cmd=ap.add_subparsers(dest='op',required=True)
    cmd.add_parser('build')
    cmd.add_parser('validate')
    i=cmd.add_parser('install')
    i.add_argument('tool',choices=['codex','claude','gemini','vscode','portable','all'])
    i.add_argument('project',type=Path)
    i.add_argument('--dry-run',action='store_true')
    i.add_argument('--update',action='store_true')
    i.add_argument('--no-aliases',action='store_true')
    n=cmd.add_parser('new')
    n.add_argument('path',type=Path)
    n.add_argument('--ui',action='store_true')
    r=cmd.add_parser('rules')
    r.add_argument('mode',choices=['on','status','off'])
    r.add_argument('project',type=Path)
    r.add_argument('--tool',choices=['codex','claude','gemini','vscode','all'],default='all')
    r.add_argument('--dry-run',action='store_true')
    cmd.add_parser('scan').add_argument('path',type=Path)
    import service_lookup
    service_lookup.options(cmd.add_parser('lookup'))
    args=ap.parse_args()
    if args.op=='lookup':
        service_lookup.display(args)
        return
    if args.op=='rules':
        from project_rules import apply
        apply(args.project,args.mode,args.tool,args.dry_run)
        return
    if args.op=='scan':
        print(json.dumps(scan(args.path.resolve()),ensure_ascii=False,indent=2))
        return
    validate(contents())
    validate(single())
    if args.op=='validate':
        validate(plan('all',True))
        print('OK: source, portable skill, shortcuts and links')
    elif args.op=='build': build()
    elif args.op=='install': install(args.tool,args.project,not args.no_aliases,args.update,args.dry_run)
    elif args.op=='new':
        if not re.fullmatch('[a-zA-Z0-9_-]{1,32}',args.path.name):
            raise ValueError('Use 1-32 letters, digits, _ or -')
        args.path.mkdir(exist_ok=False)
        for key,v in files(ROOT/'assets/resource',{'.lua'}):
            p=args.path/key
            p.parent.mkdir(parents=True,exist_ok=True)
            with p.open('xb') as f: f.write(v)
        if args.ui:
            for key,v in files(ROOT/'assets/nui',{'.lua','.html','.js','.css'}):
                p=args.path/key
                p.parent.mkdir(parents=True,exist_ok=True)
                with p.open('xb') as f: f.write(v)
            with (args.path/'fxmanifest.lua').open('a',encoding='utf8') as f:
                f.write("\nclient_script 'client/panel.lua'\nui_page 'web/index.html'\nfiles { 'web/index.html', 'web/app.js', 'web/forge.css' }\n")
        print(args.path)

if __name__=='__main__':
    try: main()
    except (ValueError,OSError) as e: sys.exit(str(e))
