"""Read-only FiveM declaration inventory. Never executes scripts from the inspected tree."""
import bisect
import fnmatch
import os
from pathlib import Path
import re
from detect_framework import linked

# Only publish literal identifiers, parameter names and relative source coordinates.
NAME = r'[A-Za-z0-9_.:/@+ -]{1,144}'
STR = re.compile(r"""['"]("""+NAME+r""")['"]""")
SCOPE = re.compile(r"""(?m)^\s*(client_scripts?|server_scripts?|shared_scripts?|server_exports?|exports?|dependency|dependencies|provide)\s*\(?\s*(\{[^}]*\}|["'][^'"]+["'])""")
CALL = re.compile(r"""(?<![\w.:])(?P<fn>(?:global\.)?exports|global\.ForgeAppearanceCompat\.registerExport|pr_lib\.[aA]ddExports?|AppearanceCompat\.(?:export|net|callback)|RegisterNetEvent|RegisterServerEvent|AddEventHandler|RegisterNUICallback|RegisterNuiCallback|RegisterNuiCallbackType|RegisterNUICallbackType|RegisterCallback|(?:[\w.]+\.)?(?:callback\.register|RegisterServerCallback|RegisterClientCallback|CreateCallback|RegisterCallback)|onNet|on)\s*\(\s*""")
LUA = re.compile(r"""--\[(=*)\[.*?\]\1\]|--[^\n]*|'(?:\\.|[^'\\])*'|"(?:\\.|[^"\\])*"|\[(=*)\[.*?\]\2\]""", re.S)
SYMBOL = r'[A-Za-z_][A-Za-z0-9_.:]*'
DEF = re.compile(r'(?m)^\s*(?:local\s+)?(?:function\s+('+SYMBOL+r')|('+SYMBOL+r')\s*=\s*function)\s*\(([^()]*)\)')
SKIP = {'node_modules','vendor','tests','test','examples','example','cache','backup','stream','docs','__pycache__','locales','translations','readme - install instructions'}
def clean(src):
    def mask(m):
        s=m[0]
        if s.startswith(('--','[')):
            return re.sub(r'[^\n]', ' ', s)
        return s
    return LUA.sub(mask,src)

def manifest(text):
    src=clean(text)
    patterns=[]
    exports=[]
    deps=[]
    for m in SCOPE.finditer(src):
        tag=m[1]
        for item in re.finditer(r"""['"]([^'"\n]+)['"]""",m[2]):
            key=item[1]
            side={'s':'S','c':'C'}.get(tag[0],'?') if not tag.startswith('shared') else 'CS'
            if 'export' in tag and re.fullmatch(NAME,key):
                exports.append(('S' if tag.startswith('server') else 'C',key,src.count('\n',0,m.start(2)+item.start())+1))
            elif 'script' in tag and not key.startswith('@'):
                patterns.append((side,key.replace('\\','/').removeprefix('./')))
            elif tag.startswith('depend') and re.fullmatch(NAME,key):
                deps.append(key)
            elif key.startswith('@') and re.fullmatch(NAME,key):
                deps.append(key[1:].split('/')[0])
    return patterns,exports,sorted(set(deps))

def match_side(path,patterns):
    matches=set()
    for side,pattern in patterns:
        if fnmatch.fnmatchcase(path,pattern) or ('**/' in pattern and fnmatch.fnmatchcase(path,pattern.replace('**/',''))):
            matches.update(side)
    if matches: return ''.join(sorted(matches))
    # Loaded modules often have no manifest directive. Mark inferences explicitly.
    for side,hint in [('S','server'),('C','client')]:
        if re.search(r'(?:^|[./_-])'+hint+r'(?:[./_-]|$)',path.lower()):
            return side+'?'
    return '?'

def params(s):
    names=[x.strip() for x in s.split(',')]
    if len(names)>30 or any(not re.fullmatch(r'[\w.]*',x) for x in names):
        return '(?)'
    return '('+', '.join(names)+')'

def declarations(src,js=False):
    """Return line, class, identifier or unresolved marker, parameter hints."""
    if not js:
        src=clean(src)
    constants=dict(re.findall(r"""(?m)^\s*local\s+(\w+)\s*=\s*['"]([\w:._-]+)['"]\s*$""",src))
    if constants:
        def join(m):
            if m[1] not in constants: return m[0]
            return '"'+constants[m[1]]+m[2]+'"'
        src=re.sub(r"""\b(\w+)[ \t]*\.\.[ \t]*['"]([\w:._-]+)['"]""",join,src)
    pattern=CALL
    if js:
        aliases=set(re.findall(r'\b(\w+)\s*=\s*global\.exports(?=\s*[,;])',src))
        if aliases:
            pattern=re.compile(CALL.pattern.replace('(?P<fn>', '(?P<fn>'+'|'.join(sorted(aliases))+'|'))
    starts=[m.start() for m in re.finditer('\n',src)]
    defs={(m[1] or m[2]):params(m[3]) for m in DEF.finditer(src)}
    if 'local classic = createAdmin(classicUI)' in src and 'return { open = openAdmin,' in src and 'openAdmin' in defs:
        defs['classic.open']=defs['openAdmin']
    if js and 'for (const key in MySQL)' in src and 'global.exports(key, exp)' in src:
        for decl in re.finditer(r'(?m)^MySQL\.(\w+) = (?:(?:async )?\(|MySQL\.\w+;)',src):
            for suffix in ('','_async','Sync'):
                yield bisect.bisect_left(starts,decl.start())+1,'export',decl[1]+suffix,'(?)'
    if not js:
        for helper in re.finditer(r'(?m)^(?:local )?function (register\w+|GarageAdmin\.callback)\((name|route),',src):
            section=src[helper.end():].split('\nend',1)[0]
            binding=re.search(r"""callback\.register\((?:['"]([\w:-]+)['"]\s*\.\.\s*)?"""+helper[2]+r'\s*,',section)
            if not binding:continue
            prefix=binding[1] or ''
            for decl in re.finditer(r"""(?m)^[ \t]*"""+re.escape(helper[1])+r"""\(\s*['"]([\w:.-]+)['"]\s*,""",src):
                yield bisect.bisect_left(starts,decl.start())+1,'callback',prefix+decl[1],'(?)'
    if not js and 'local function register(name,' in src:
        prefix=re.search(r"""callback\.register\(\s*['"]([\w:-]+)['"]\s*\.\.\s*name""",src)
        stem=prefix[1] if prefix else constants.get('prefix') if re.search(r'callback\.register\(prefix\s*\.\.\s*name',src) else None
        if stem:
            for decl in re.finditer(r"""(?m)^register\(['"]([\w]+)['"]""",src):
                yield bisect.bisect_left(starts,decl.start())+1,'callback',stem+decl[1],'(?)'
    for m in pattern.finditer(src):
        fn=m['fn']
        if js and fn in aliases: fn='exports'
        if not js and fn in ('onNet','on'): continue
        if not js and fn=='RegisterCallback' and 'function RegisterCallback' in src: continue
        if not js and src[max(0,m.start()-9):m.start()].strip().endswith('function'): continue
        if js and fn=='on' and m.start()>0 and src[m.start()-1] in '.$': continue
        if 'export' in fn.lower(): kind='export'
        elif 'nui' in fn.lower(): kind='NUI'
        elif 'callback' in fn.lower(): kind='callback'
        elif fn in ('AddEventHandler','on'): kind='handler'
        else: kind='net'
        name=STR.match(src,m.end())
        line=bisect.bisect_left(starts,m.start())+1
        if not name or not re.match(r'\s*[,)]',src[name.end():name.end()+120]):
            if kind=='export' and fn.lower().endswith('addexports') and src[m.end():m.end()+1]=='{':
                block=re.match(r'(?s)\{(.*?)\n[ \t]*\}\s*\)',src[m.end():])
                if block:
                    fields=list(re.finditer(r'(?m)^([ \t]+)(\w+)\s*=\s*(?:function\s*\(([^()]*)\)|([\w.]+)\s*[,}]?\s*$)',block[1]))
                    margin=min((len(it[1]) for it in fields),default=0)
                    for it in fields:
                        if len(it[1])==margin:
                            yield line+block[1].count('\n',0,it.start()),kind,it[2],params(it[3]) if it[3]!=None else defs.get(it[4],'(?)')
            yield line,kind,'*',''
            continue
        tail=src[name.end():name.end()+450]
        p=re.match(r'\s*,\s*(?:async\s+)?(?:function\s*)?\(([^()]*)\)',tail)
        ref=re.match(r'\s*,\s*('+SYMBOL+r')\s*[,)]',tail)
        args=params(p[1]) if p else defs.get(ref[1],'(?)') if ref else '(?)'
        one=re.match(r'\s*,\s*(?:async\s+)?(\w+)\s*=>',tail)
        if js and one: args=params(one[1])
        yield line,kind,name[1],args

def extra_patterns(root,patterns):
    # Follow the customized ox loader only if its branching and requires agree.
    src=root/'init.lua'
    if root.name!='ox_inventory' or not src.is_file() or linked(src): return
    text=clean(src.read_text(encoding='utf-8-sig'))
    if not re.search(r"if pr_lib.context == 'server' then\s+shared.ready = false\s+return require 'server'\s+end\s+.*require 'client'",text,re.S):
        raise ValueError('Review ox_inventory/init.lua')
    for side,entry in [('S','server.lua'),('C','client.lua')]:
        patterns.append((side,entry))
        if linked(root/entry):raise ValueError(entry)
        data=clean((root/entry).read_text(encoding='utf-8-sig'))
        for module in re.findall(r"""require\s*\(?\s*['"](modules\.[\w.]+)['"]""",data):
            patterns.append((side,module.replace('.','/')+'.lua'))

def inspect(root):
    patterns,manifest_exports,deps=manifest((root/'fxmanifest.lua').read_text(encoding='utf-8-sig'))
    extra_patterns(root,patterns)
    rows=[('export',side,key,'(?)','fxmanifest.lua',ln) for side,key,ln in manifest_exports]
    if root.name.startswith('forge-npwd-') and '@forge-npwd/compat/app.lua' in (root/'fxmanifest.lua').read_text(encoding='utf-8-sig'):
        app=root.parent/'forge-npwd'/'compat'/'app.lua'
        if linked(app) or linked(app.parent) or linked(app.parent.parent):raise ValueError(app)
        for ln,kind,name,args in declarations(app.read_text(encoding='utf-8-sig')):
            if kind=='export' and name!='*':rows.append((kind,'C',name,args,'@forge-npwd/compat/app.lua',ln))
    weather={}
    if root.name=='Renewed-Weathersync':
        cfg=root/'shared'/'init.lua'
        if linked(cfg) or linked(cfg.parent):raise ValueError(cfg)
        weather=dict(re.findall(r"""(\w+)\s*=\s*['"](Renewed-Weathersync:server:[\w:]+)['"]""",clean(cfg.read_text(encoding='utf-8-sig'))))
    calls={}
    files=0
    signatures={}
    for base,dirs,items in os.walk(root):
        dirs[:]=sorted(d for d in dirs if d.lower() not in SKIP and not d.startswith(('[','.')) and not linked(Path(base)/d))
        for item in sorted(items):
            file=Path(base)/item
            js=file.suffix=='.js'
            if file.suffix not in ('.lua','.js') or item=='fxmanifest.lua' or linked(file): continue
            path=file.relative_to(root).as_posix()
            side=match_side(path,patterns)
            if js and '?' in side: continue
            if not re.fullmatch(r'[\w ./@+-]+',path): continue
            files+=1
            src=file.read_text(encoding='utf-8-sig',errors='replace')
            if not js:
                if weather:
                    src=re.sub(r'RW\.Callbacks\.(\w+)',lambda m:repr(weather[m[1]]) if m[1] in weather else m[0],src)
                if re.search(r'local\s+resourceName\s*=\s*GetCurrentResourceName\(\)',src):
                    src=re.sub(r"""resourceName[ \t]*\.\.[ \t]*['"](:[\w:.-]+)['"]""",lambda m:repr(root.name+m[1]),src)
                for m in DEF.finditer(src):
                    signatures.setdefault((m[1] or m[2]),set()).add(params(m[3]))
                body=clean(src)
                for number,line in enumerate(body.splitlines(),1):
                    for match in re.finditer(r'(?<![\w.])pr_lib((?:\.[A-Za-z_]\w*){1,6})\s*\(',line):
                        if line[:match.start()].rstrip().endswith('function'):continue
                        symbol=match[1][1:]
                        calls.setdefault((side,symbol),(path,number))
            for ln,kind,name,args in declarations(src,js):
                rows.append((kind,side,name,args,path,ln))
    for i,(kind,side,name,args,path,ln) in enumerate(rows):
        if path=='fxmanifest.lua' and len(signatures.get(name,()))==1:
            rows[i]=(kind,side,name,next(iter(signatures[name])),path,ln)
    return dict(files=files,deps=deps,rows=sorted(set(rows)),
                calls=sorted((side,key,*loc) for (side,key),loc in calls.items()))
