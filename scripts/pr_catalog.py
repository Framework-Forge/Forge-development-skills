"""Build a factual PR signature index from a local copy of the public data file (no JS evaluation)."""
import argparse
from collections import defaultdict
from pathlib import Path
import json
import re
from detect_framework import linked

ROOT = Path(__file__).resolve().parents[1]
REV = 'e5f602d2b42432666546c49a3eae9aff4db2bf81'
SOURCE = 'https://github.com/PierreMoraes-ofc/portifolio/blob/'+REV+'/src/data/prBridgeApi.generated.js'
DOCS = 'https://github.com/PierreMoraes-ofc/portifolio/tree/'+REV+'/docs/pr-bridge'

def parse(src):
    data=json.JSONDecoder().raw_decode(src.split('export const PR_BRIDGE_API = ',1)[1])[0]
    declared=int(re.search(r'PR_BRIDGE_API_COUNT\s*=\s*(\d+)',src)[1])
    if len(data)!=1342 or declared!=1341 or 'PR_BRIDGE_SOURCE_VERSION = "1.4.8"' not in src:
        raise ValueError('Unexpected release. Review version, counts and mapping before updating.')
    return data

def render(pr,data):
    pr=pr.absolute()
    if linked(pr): raise ValueError(pr)
    # Check exact identifiers in indicated modules. A token alone is never a public contract.
    symbols=defaultdict(set)
    for path in sorted(pr.rglob('*.lua')):
        if linked(path) or any(linked(pr/p) for p in path.relative_to(pr).parents) or not path.is_file(): continue
        rel=path.relative_to(pr).as_posix()
        if not rel.startswith(('bridge/','interface/','modules/','imports/')) and rel!='init.lua':continue
        for n,l in enumerate(path.read_text(encoding='utf8',errors='replace').splitlines(),1):
            for word in re.findall(r'\b[A-Za-z_]\w*\b',l.split('--',1)[0]):
                symbols[word].add(rel)
    groups=defaultdict(list)
    for entry in data:
        module,side,sig=(entry[k] for k in ('module','context','signature'))
        if not re.fullmatch(r'[\w.]+',module) or not re.fullmatch(r'[a-z/]+',side) or any(c in sig for c in '`<>|\n'):
            raise ValueError((module,sig))
        word=re.split('[.:]',sig.partition('(')[0])[-1]
        paths=[f.strip().removeprefix('pr_bridge/') for f in entry['directory'].split(';')]
        hits=sorted(x for x in symbols[word] if any(Path(x).match(p) for p in paths if re.fullmatch(r'[\w*/.-]+',p) and not p.startswith('/')))
        evidence='`'+hits[0]+'`' if hits else '—'
        groups[module].append((sig,side,evidence))
    out=['# PR Bridge · Índice de funções / Function index','',
         '[Catálogo do Pierre](https://pierremoraes-ofc.github.io/portifolio/#docs/pr_bridge) · [Dados públicos / Public data]('+SOURCE+') · [Revisões / Reviews 1.4.16]('+DOCS+') · [Recursos / Resources](services.md) · [Rotas conferidas / Checked routes](bindings.md)','',
         'A versão histórica 1.4.8 anuncia 1.341 funções. O arquivo consultado inclui revisões parciais de 1.4.16 e contém 1.342 registros, 1.249 assinaturas distintas e 89 módulos. Mantemos as variações de contexto. O caminho é uma ocorrência do nome final nos arquivos indicados da instalação 1.4.16. Um traço indica que essa busca não encontrou o nome. Confirme o caminho público, lado, adaptador, permissões e retorno antes de usar. Não acrescente `pr_lib` a nomes internos.','',
         'The historical 1.4.8 catalog advertises 1,341 functions. Its data includes partial 1.4.16 reviews and contains 1,342 rows, 1,249 distinct signatures and 89 modules. Context variants are retained. A path is a token match for the final name in the indicated installed 1.4.16 files. A dash means no such match. Verify the public path, side, adapter, permissions and result before use. Never prefix internal names with `pr_lib`.','']
    group_names=sorted(groups,key=str.lower)
    for k in group_names:
        out.append('- ['+k+'](#'+k.lower().replace('.','')+') · '+str(len(groups[k])))
    for k in group_names:
        out+=['','## '+k,'','| Contexto / Context | Assinatura / Signature | Indício local / Local hint |','|---|---|---|']
        out.extend(f'| {side} | `{sig}` | {hint} |' for sig,side,hint in sorted(groups[k]))
    return '\n'.join(out)+'\n'

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('pr_bridge',type=Path)
    p.add_argument('data',type=Path,help=SOURCE)
    p.add_argument('--check',action='store_true')
    a=p.parse_args()
    text=render(a.pr_bridge,parse(a.data.read_text(encoding='utf-8-sig')))
    target=ROOT/'references/pr-functions.md'
    if a.check:
        if target.read_text(encoding='utf8')!=text:raise SystemExit('PR index changed')
    else:
        target.write_text(text,encoding='utf8',newline='\n')
    print('PR index OK')
