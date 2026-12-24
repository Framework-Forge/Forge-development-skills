"""Search the installed guides locally. Results are evidence, not authorization."""
from pathlib import Path
import argparse
import json
from detect_framework import linked

REF=Path(__file__).resolve().parents[1]/'references'

def lookup(query,resource=None,kind=None):
    needle=query.strip().casefold()
    if not needle:raise ValueError('Empty query / Consulta vazia')
    services=REF/'services'
    paths=sorted(services.glob('*.md'))
    if resource:
        paths=[f for f in paths if f.stem.casefold()==resource.casefold()]
        if not paths:raise ValueError('Unknown resource / Recurso desconhecido')
    else:
        paths.extend([REF/'pr-functions.md',REF/'api.md'])
    for file in paths:
        if linked(file) or linked(file.parent): raise ValueError(file)
        section='guide'
        title=''
        for index,line in enumerate(file.read_text(encoding='utf8').splitlines(),1):
            if line.startswith('# '):title=line[2:]
            if line.startswith('## PR Bridge'):section='adapter'
            if line.startswith('## Uso no recurso'):section='usage'
            if line.startswith('### '):section=line[4:].split(' · ')[0].lower()
            if file.parent==REF:section='history' if file.stem=='pr-functions' else 'schema'
            if kind and section!=kind:continue
            if not line.startswith(('| ','# ')) or needle not in line.casefold():continue
            yield {'guide':title,'section':section,'file':file.relative_to(REF.parent).as_posix(),
                   'line':index,'evidence':line}

def options(cli):
    cli.add_argument('query')
    cli.add_argument('--resource')
    cli.add_argument('--kind',choices=['guide','adapter','usage','export','net','handler','callback','nui','history','schema'])
    cli.add_argument('--json',action='store_true')

def display(args):
    hits=list(lookup(args.query,args.resource,args.kind))
    if args.json:print(json.dumps(hits,ensure_ascii=False,indent=2))
    else:
        print('Evidence only / Somente evidência · references/bindings.md')
        for h in hits:print(f"{h['file']}:{h['line']} [{h['section']}] {h['evidence']}")
        print('Results / Resultados',len(hits))

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    options(cli)
    try:display(cli.parse_args())
    except ValueError as e:cli.error(str(e))
