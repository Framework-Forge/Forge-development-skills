"""Regression checks for the bilingual offline index. Does not need access to a server."""
from pathlib import Path
from collections import Counter
import re
import shutil
import subprocess
import sys
import tempfile

root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'scripts'))
sys.path.insert(0,str(root))
from resource_scan import inspect
from service_lookup import lookup
import forge

ref=root/'references'
def read(p):return p.read_text(encoding='utf8')
def matches(symbol,key,kind):return [x['evidence'] for x in lookup(symbol,key,kind)]
names=[l.split(' | ')[1] for l in read(ref/'inventory.md').splitlines() if l.startswith('| [')]
assert len(names)==len(set(names))==66
assert set(names)=={f.stem for f in (ref/'services').glob('*.md')}
index=read(ref/'services.md')
observed=Counter()
for name in names:
    p=ref/'services'/(name+'.md')
    text=read(p)
    assert '**PT**' in text and '**EN**' in text
    row=next(line for line in index.splitlines() if '(services/'+p.name+')' in line)
    expected=list(map(int,row.split(' | ')[2:-1]))+[int(row.split(' | ')[-1].strip(' |'))]
    actual=Counter()
    section=None
    for line in text.splitlines():
        if line.startswith('## PR Bridge'):section='adapter'
        if line.startswith('## Uso no recurso'):section='usage'
        if line.startswith('### '):section=line.split()[1]
        if re.match(r'^\| [CS?]{1,2} \|',line):
            assert line.count('|')==(6 if section=='adapter' else 5),line
            actual[section]+=1
            if section=='adapter':
                status=line.split(' | ')[3]
                observed[status]+=1
                if status=='INTERNAL':assert 'pr_lib.' not in line
                if status=='PAIR':assert 'pr_lib.' in line and '(?)' not in line,line
    assert [actual[k] for k in ('export','callback','net','handler','NUI','adapter')]==expected,name
assert observed=={'PAIR':196,'INTERNAL':6,'SIDE?':2,'GAP':2},observed
assert 'GAP' in matches('AppearanceInkStorage','forge-appearance','adapter')[0]
slots=matches('GetSlotIdsWithItem','ox_inventory','adapter')
assert len(slots)==2 and 'GAP' in slots[0] and 'PAIR' in slots[1]
assert not matches('pr_lib.mileage','pr_mileage','adapter')
assert 'HasVehicleAccess' in matches('HaveTemporaryKey','pr_carkeys','adapter')[-1]
assert matches('pr_lib.fuel.GetFuel','forge-garage','usage')
assert matches('GetFuel','cdn-fuel','adapter') and matches('IsOwner','forge-housing','adapter')
assert matches('getActivePhoneContext','forge-npwd','export')
assert matches('forge-dk:server:issue','forge-dk','callback')
assert matches('GetShellModel','forge-shellcreator','export')
assert matches('compatInvokeNui','forge-npwd-shop','export')
assert matches('prison.getStatus','xt-prison','adapter')
assert 'INTERNAL' in matches('prison.getStatus','xt-prison','adapter')[0]
hist=read(ref/'pr-functions.md')
entries=[l.split(' | ')[1] for l in hist.splitlines() if re.match(r'^\| (shared|client|server)',l)]
assert len(entries)==1342 and len(set(entries))==1249 and hist.count('\n## ')==89
anchors=[a.lower().replace('.','') for a in re.findall(r'^## (.+)$',hist,re.M)]
assert set(anchors)==set(re.findall(r'\]\(#([^)]+)\)',hist))
readme=read(root/'README.md')
for section in ['Comandos','Commands']:
    table=readme.split('## '+section+'\n')[1].split('\n## ')[0]
    for target,(pt,en,*_) in forge.ROUTES.items():
        row=next(l for l in table.splitlines() if '(references/'+target+'.md)' in l)
        assert '`/'+pt+'`' in row and '`/'+en+'`' in row and row.count('|')==4
print('PASS 66 guides, status, PR index, both language tables')

with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)
    (path/'fxmanifest.lua').write_text("""client_scripts({'cl.lua', 'adapter.js'})
server_scripts { 'sv.lua' }
server_exports { 'ViaManifest' }
-- export 'ignored'
""",encoding='utf8')
    (path/'cl.lua').write_text("""-- exports('notHere', foo)
--[[RegisterNetEvent('ignore')]]
RegisterNUICallback('ready',function(data, cb) end)
AppearanceCompat.export('read', function(ped) end)
""",encoding='utf8')
    (path/'sv.lua').write_text("""pr_lib.addExports({
    Demo=function(x) return x end,
})
local prefix='server:'
pr_lib.callback.register(prefix .. 'load', function(src) end)
RegisterNetEvent(event, callback)
""",encoding='utf8')
    (path/'adapter.js').write_text("global.exports('game', (a) => a)",encoding='utf8')
    (path/'node_modules').mkdir()
    (path/'node_modules/other.lua').write_text("exports('skip', cb)",encoding='utf8')
    rows=inspect(path)['rows']
    assert {r[2] for r in rows}=={'ViaManifest','ready','read','Demo','server:load','*','game'},rows
    assert ('export','C','read','(ped)','cl.lua',4) in rows
    assert any(r[:4]==('callback','S','server:load','(src)') for r in rows)
    print('PASS manifest, Lua helpers, JS, dynamic labels, ignored paths')
    if shutil.which('lua'):
        snippets=re.findall('```lua\\n(.*?)```',read(ref/'integration.md'),re.S)
        assert len(snippets)==2
        run='\n'.join(snippets)+"""
assert(select(2,readFuel(1))=='fuel_unavailable')
assert(select(2,activeDevice(9))=='phone_unavailable')
function DoesEntityExist(id) return id==3 end
function GetEntityType(id) return 2 end
pr_lib={fuel={GetResourceName=function() return 'cdn-fuel' end,GetFuel=function() return 0 end},
    phone={GetActiveContext=function(src) return {ownerIdentifier='user',deviceId=25} end}}
assert(readFuel(3)==0 and select(2,readFuel(4))=='missing_vehicle')
local owner,id=activeDevice(9)
assert(owner=='user' and id==25)
pr_lib.phone.GetActiveContext=function() return {} end
assert(select(2,activeDevice(9))=='no_active_device')
"""
        subprocess.run(['lua','-'],input=run,encoding='utf8',check=True)
        print('PASS Lua examples, missing provider, zero fuel, invalid entity and missing owner')
