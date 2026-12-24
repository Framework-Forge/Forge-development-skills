"""Static evidence for one FiveM resource. No execution or modification of input."""
import argparse
import json
import os
from pathlib import Path
import re

SKIP = {'dist','build','node_modules','vendor','cache','__pycache__','stream','[ideias]','backup','[backup]'}
RULES = {
    'PR': r'@pr_bridge/init\.lua|\bpr_lib\b|\bexports(?:\.pr_bridge|\[\s*["\x27]pr_bridge)',
    'Forge': r'(?<![\w-])forge-core\b',
    'QB': r'\bQBCore\b|\bqb-core\b',
    'QBX': r'\bqbx[_-]core\b|\bQBX\s*(?:[.:]|\[|=(?!\s*true\b))',
    'ESX': r'\bes_extended\b|\bESX\s*(?:[.:]|\[|=(?!\s*true\b))',
    'OX': r'\box_(?:lib|inventory|target)\b|\boxmysql\b|\bMySQL\.',
    'player-bag': r'(?<![\w.:])(?:LocalPlayer|Player\s*\([^)]*\))\s*\.state\b',
    'world-bag': r'(?<![\w.:])GlobalState\b',
    'entity-review': r'(?<![\w.:])Entity\s*\([^)]*\)\s*\.state\b|\b(?:SetStateBagValue|AddStateBagChangeHandler)\b',
    'PR-cache': r'\bpr_lib\.(?:cache|Player|GlobalState|Entity|LocalPlayer|Mission|Property)\b',
    'PR-vehicle': r'\bpr_lib\.fivem\.vehicle(?:State|\.state)\b',
    'provider': r'\bpr_lib\.frameworkRouting\b|frameworkRouting[.:]getActive\b',
    'direct-review': r"(?:\bexports\s*(?:\.\s*|\[\s*['\x22])|@)(?:forge-[\w-]+|qbx_core|qb-core|es_extended|ox_\w+|oxmysql)\b",
    'rpc-review': r'\b(?:RegisterNetEvent|RegisterNUICallback|TriggerServerEvent|RegisterServerEvent)\b|\.callback\.register\b',
    'map': r'\b(?:this_is_a_map|DLC_ITYP_REQUEST|RequestIpl)\b'
}
PATTERNS = {k: re.compile(v, re.I) for k,v in RULES.items()}

def linked(path):
    return path.is_symlink() or bool(getattr(path.stat(), 'st_file_attributes', 0) & 0x400)

def sources(root):
    for path, dirs, files in os.walk(root):
        path = Path(path)
        dirs[:] = sorted(d for d in dirs if d.lower() not in SKIP and not d.startswith('.')
                         and not linked(path/d) and not (path/d/'fxmanifest.lua').exists()
                         and not (path/d/'__resource.lua').exists())
        for file in sorted(files):
            p = path / file
            if p.suffix.lower() in {'.lua','.js','.ts','.cs'} and not file.endswith('.min.js') and not linked(p):
                yield p

def scan(root):
    if not any((root/f).is_file() for f in ('fxmanifest.lua','__resource.lua')):
        raise ValueError('Informe a pasta de UM recurso / Select ONE resource folder')
    findings, skipped, counts = [], [], {}
    for path in sources(root):
        file = path.relative_to(root).as_posix()
        if path.stat().st_size > 2_000_000:
            skipped.append(file)
            continue
        try:
            text = path.read_text(encoding='utf-8-sig')
        except UnicodeError:
            skipped.append(file)
            continue
        lua = path.suffix.lower() == '.lua'
        block = r'--\[(=*)\[.*?\]\1\]' if lua else r'/\*.*?\*/'
        text = re.sub(block, lambda m: '\n'*m[0].count('\n'), text, flags=re.S)
        for i,line in enumerate(text.splitlines(),1):
            if line.lstrip().startswith('--' if lua else '//'):
                continue
            for label,pattern in PATTERNS.items():
                if pattern.search(line):
                    counts[label] = counts.get(label,0)+1
                    findings.append(dict(file=file,line=i,tag=label))
    candidates = [k for k in ('Forge','QB','QBX','ESX') if k in counts]
    return dict(resource=root.name, candidates=candidates, counts=counts,
                status='mixed' if len(candidates)>1 else 'candidate' if candidates else 'unknown',
                runtime='pr_lib.frameworkRouting.getActive()', skipped=skipped, evidence=findings)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('resource', type=Path)
    ap.add_argument('--json',action='store_true')
    args=ap.parse_args()
    try:
        data=scan(args.resource.resolve())
    except (ValueError,OSError) as e:
        ap.error(str(e))
    if args.json:
        print(json.dumps(data,ensure_ascii=False,indent=2))
    else:
        print(data['resource'], data['status'], data['candidates'], data['counts'])
        for e in data['evidence']:
            print('{file}:{line} {tag}'.format(**e))
        print('Skipped / Ignorados',data['skipped'])
        print('Confirmar no servidor / Verify at runtime',data['runtime'])

if __name__=='__main__':
    main()
