-- Exercise installed PR registration/transport code with synthetic handlers only.
-- Input: tab-separated kind, side, name. No network, resource startup, SQL or provider code.
local root=assert(arg[1])
local function newEnv(server)
    local handlers,network,nui,exposed={},{},{},{}
    local env={
        assert=assert,pcall=pcall,type=type,tostring=tostring,tonumber=tonumber,select=select,
        string=string,math=math,table=table,pairs=pairs,ipairs=ipairs,print=function() end,
        GetCurrentResourceName=function() return 'test_consumer' end,
        GetGameTimer=function() return 1 end,SetTimeout=function() end,
        AddEventHandler=function(name,fn) handlers[name]=fn;return name end,
        RemoveEventHandler=function(name) handlers[name]=nil end,
        RegisterNetEvent=function(name,fn) if fn then network[name]=fn end end,
        RegisterNUICallback=function(name,fn) nui[name]=fn end,
        exports=function(name,fn) exposed[name]=fn end,
        public={},PRCore={},source=server and 17 or 65535
    }
    local function module(path)
        assert(path:match('^bridge/[%w_/]+$'))
        return assert(loadfile(root..'/'..path..'.lua','t',env))()
    end
    env.PRCore.load=function(path) return module((path:gsub('^@pr_bridge/',''))) end
    local f=assert(io.open(root..'/init.lua','r'))
    local src=f:read('a');f:close()
    local chunk=assert(src:match('(local registeredExports = {}.-public.AddExports = public.addExports)'))
    assert(load(chunk,'@init.lua:addExports','t',env))()
    env.callback=module('bridge/callback/'..(server and 'server' or 'client'))
    env.nui=module('bridge/fivem/nui/client')
    env.msgpack={pack_args=function(...) return table.pack(...) end}
    env.send=module('bridge/triggerClientEvent/server')
    env.handlers,env.network,env.exposed,env.ui=handlers,network,exposed,nui
    return env
end

local client,server=newEnv(false),newEnv(true)
local response='pr_bridge:callback:response'
local target
server.TriggerClientEvent=function(name,id,...)
    assert(id==17)
    if name==response then client.network[name](...) else assert(name==target);client.handlers[name](...) end
end
client.TriggerServerEvent=function(name,...)
    if name==response then server.network[name](...) else assert(name==target);server.handlers[name](...) end
end
local function payload(...)
    local a=table.pack(...)
    assert(a.n==3 and a[1]==17 and not a[2] and a[3]=='probe')
    return 23,nil,42
end
local function test(kind,side,name)
    local env=side=='S' and server or client
    if kind=='export' then
        env.exposed[name]=nil
        assert(env.public.addExports(name,payload))
        assert(env.exposed[name](17,nil,'probe')==23)
        assert(not env.public.addExports(name,function() end))
    elseif kind=='callback' then
        target=name
        local function handle(...)
            if side=='S' then
                assert(select(1,...)==17)
                return payload(select(2,...))
            end
            return payload(...)
        end
        env.callback.register(name,handle)
        local seen=0
        local function reply(...)
            local a=table.pack(...)
            assert(a.n==3 and a[1]==23 and a[2]==nil and a[3]==42)
            seen=seen+1
        end
        if side=='S' then client.callback.trigger(name,reply,17,nil,'probe')
        else server.callback.triggerClient(17,name,reply,17,nil,'probe') end
        assert(seen==1)
    elseif kind=='NUI' then
        client.nui.register(name,function(data,reply) reply(data);reply({}) end)
        local seen=0
        client.ui[name]({id=12},function(a) assert(a.id==12);seen=seen+1 end)
        assert(seen==1)
    elseif kind=='net' and side=='C' then
        local seen=0
        server.TriggerClientEventInternal=function(event,id,data)
            assert(event==name and id=='17')
            assert(payload(table.unpack(data,1,data.n))==23)
            seen=seen+1
        end
        server.send(name,17,17,nil,'probe')
        assert(seen==1)
    else error('unsupported') end
end

local seen,counts={},{}
for line in io.lines() do
    local kind,side,name=line:match('^(%w+)\t([CS])\t([^\r\n]+)')
    assert(kind and name)
    if not seen[line] then
        test(kind,side,name)
        seen[line]=true
        counts[kind]=(counts[kind] or 0)+1
    end
end
for _,kind in ipairs({'export','callback','net','NUI'}) do
    assert(counts[kind] and counts[kind]>0)
    print(kind,counts[kind])
end
