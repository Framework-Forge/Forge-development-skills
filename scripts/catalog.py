"""Index local public signatures and manifest evidence, without copying scripts or data."""
import argparse
from pathlib import Path
import re
from detect_framework import linked

ROOT=Path(__file__).resolve().parents[1]
def lines(f):
    return f.read_text(encoding='utf-8-sig').splitlines()

def render(resources):
    pr=resources/'[pierre]'/'pr_bridge'
    schema=pr/'bridge/frameworks/forge/consumer_schema.lua'
    inventory=['# Inventário local / Local inventory','',
        'Fonte / Source: '+chr(96)+'resources/'+chr(96)+'. Pastas imediatas com manifesto. Não indica execução, permissão ou disponibilidade. / Direct manifest folders only. Presence does not prove readiness, authorization or runtime availability.',
        '', 'Amostras extraídas de declarações literais dentro de cada manifesto, inclusive condicionais. Verifique o arquivo antes de usar. / Literal samples may be conditional. Verify the manifest.', '',
        '| Grupo / Group | Recurso / Resource | Versão / Version | Linha PR init | Arquivos declarados / Declared files |',
        '|---|---|---|---|---|']
    for group in sorted(resources.iterdir()):
        if linked(group) or not group.is_dir() or group.name.startswith(('.','[clone','[backup')): continue
        for folder in sorted(group.iterdir()):
            if linked(folder) or not folder.is_dir() or folder.name.startswith(('.','[')): continue
            f=folder/'fxmanifest.lua'
            if not f.is_file() or linked(f): continue
            src=lines(f)
            code='\n'.join(x for x in src if not x.strip().startswith('--'))
            version=re.search(r"""(?im)^\s*version\s*\(?\s*['"]([\w.+-]+)""",code)
            boot=next((i for i,l in enumerate(src,1) if '@pr_bridge/init.lua' in l and not l.strip().startswith('--')),'—')
            assets=list(dict.fromkeys(re.findall(r"""['"]([\w*/. -]+\.(?:lua|js|html|ytyp|dll))['"]""",code)))
            selected=[next((a for a in assets if key in a.lower()),None) for key in ['server','client','index.html','ytyp']]
            examples=list(dict.fromkeys(a for a in selected+assets if a))[:4]
            inventory.append('| '+' | '.join([group.name,folder.name,version[1] if version else '—',str(boot),', '.join(examples) or '—'])+' |')
    inventory+=['','Raiz / Root '+chr(96)+'resources/<grupo>/<recurso>/fxmanifest.lua'+chr(96)+'. As instalações em níveis mais profundos exigem inspeção própria. / Inspect nested resources separately.']
    schema_doc=['# PR Bridge · Forge','',
        'Índice do schema / Schema index — '+chr(96)+'bridge/frameworks/forge/consumer_schema.lua'+chr(96)+'.',
        'Use como índice de busca. Confira factory, normalização, admissão, lado, assinatura e resultado antes de invocar. Não chame o destino interno diretamente. / Lookup only. Check factory, normalization, admission, side, signature and result before use. Never call internal targets directly.',
        '', '| Lado / Side | Grupo / Group | Nome / Name | Destino interno / Internal target | Linha / Line |','|---|---|---|---|---|']
    side=family=None
    for i,line in enumerate(lines(schema),1):
        if m:=re.match(r'^    (server|client)=\{',line): side=m[1]
        if m:=re.match(r'^        (framework|normalized)=\{',line): family=m[1]
        if m:=re.match(r'^            \["(\w+)"\]="(\w+)"',line):
            if not side or not family: raise ValueError('schema')
            schema_doc.append(f'| {side} | {family} | {m[1]} | {m[2]} | {i} |')
    if not all(any(f'| {side} | framework | GetPlayerData |' in l for l in schema_doc) for side in ('client','server')):
        raise ValueError('Inspect changes to consumer_schema.lua before rebuilding')
    return {'inventory.md':inventory,'api.md':schema_doc}

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('resources',type=Path)
    ap.add_argument('--check',action='store_true')
    args=ap.parse_args()
    for file,rows in render(args.resources).items():
        out=ROOT/'references'/file
        text='\n'.join(rows)+'\n'
        if args.check:
            if out.read_text(encoding='utf8')!=text: raise SystemExit('Drift / Mudança: '+file)
        else:
            out.parent.mkdir(exist_ok=True,parents=True)
            out.write_text(text,encoding='utf8',newline='\n')
        print(file,sum(1 for l in rows if l.startswith('| '))-1)
