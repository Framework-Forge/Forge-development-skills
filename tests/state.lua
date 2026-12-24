-- Run from the kit. Pass a trusted local PR path to exercise installed modules.
local pr = arg[1]
local events, players, cars, active, callbacks = {}, {}, {}, {}, {}
local started=true
function GetResourceState(name) assert(name=='pr_bridge') return started and 'started' or 'stopped' end
function GetCurrentResourceName() return 'user_job' end
function GetPlayerName(id) if id==4 or id==7 then return 'demo' end end
function GetEntityType(id) return id==8 and 2 or 1 end
function DoesEntityExist(id) return id==8 or id==9 end
function NetworkGetNetworkIdFromEntity(id) return id==8 and 108 or 0 end
function GetGameTimer() return 5000 end
function IsDuplicityVersion() return true end
function AddEventHandler(k,f) events[k]=f end
local function object(t,id)
    if not t[id] then
        t[id]={state={set=function(self,key,value,repl)
            assert(repl==true)
            self[key]=value
        end}}
    end
    return t[id]
end
function Entity(id) return object(cars,id) end
function Player(id) assert(active.frameworks~='forge','Forge hit a player bag') return object(players,id) end
GlobalState={}
msgpack={pack=function(v) return type(v)..tostring(v) end}
pr_lib={callback={register=function(k,f) callbacks[k]=f end},fivem={}}
local function module(path) return assert(loadfile(pr..'/bridge/'..path..'.lua'))() end
if pr then
    pr_lib.frameworkRouting=module('compat/framework_routing')(active,{})
    local cache=module('cache/shared')(pr_lib,active)
    pr_lib.cache=cache
    module('cache/state')(pr_lib,cache)
    module('cache/central')(cache)
    pr_lib.fivem.vehicleState=module('fivem/vehicleState/shared')
else
    local data={}
    pr_lib.frameworkRouting={getActive=function() return active.frameworks end}
    pr_lib.cache={
        set=function(k,v) data[k]=v end,get=function(k) return data[k] end,
        clear=function(k) data[k]=nil end,
        clearPrefix=function(prefix) for k in pairs(data) do
            if k:sub(1,#prefix)==prefix then data[k]=nil end end end,
    }
    pr_lib.fivem.vehicleState={
        get=function(id,ch,k) return Entity(id).state['pr_bridge:vehicle:'..ch..':'..k] end,
        set=function(id,ch,k,v,opt)
            assert(opt.authority=='server')
            Entity(id).state:set('pr_bridge:vehicle:'..ch..':'..k,v,opt.replicated)
            return true
        end,
    }
end
dofile('assets/resource/server/state.lua')
dofile('assets/resource/server/main.lua')
local s=ForgeConsumerState
local check=callbacks['user_job:status']
assert(check)
for _,id in ipairs({'default','unknown',''}) do
    active.frameworks=id
    assert(not s.set('player',4,'ready',true))
    assert(not s.set('vehicle',8,'lights',false))
end
for _,provider in ipairs({'forge','qb','qbx','esx','nd','ox','tmc','custom'}) do
    active.frameworks=provider
    assert(s.set('player',4,'ready',true))
    assert(s.get('player',4,'ready')==true and check(4).ready and not check(7).ready)
    assert(s.set('world',nil,'open',false))
    assert(s.get('world',nil,'open')==false)
    assert(s.set('vehicle',8,'lights',true))
    assert(s.get('vehicle',8,'lights')==true)
    assert(cars[8].state['pr_bridge:vehicle:user_job:lights']==true)
    if provider=='forge' then
        assert(not next(players) and not next(GlobalState))
        assert(pr_lib.cache.get('app:user_job:player:4:ready')==true)
        assert(pr_lib.cache.get('app:user_job:world:global:open')==false)
    else
        assert(players[4].state['app:user_job:ready']==true)
        assert(GlobalState['app:user_job:open']==false)
        assert(pr_lib.cache.get('app:user_job:player:4:ready')==nil)
    end
    assert(s.set('vehicle',8,'lights',nil))
    assert(s.get('vehicle',8,'lights')==nil)
    assert(s.set('world',nil,'open',nil))
    assert(s.get('world',nil,'open')==nil)
    assert(s.clearSession(4))
    assert(s.get('player',4,'ready')==nil)
    assert(not s.set('player',42,'ready',true))
    assert(not s.set('vehicle',9,'lights',true))
    assert(not s.set('vehicle',108,'lights',true))
    assert(not s.set('mixed',4,'unsafe',true))
    assert(not s.set('world',nil,'unsafe',{}))
    assert(not s.set('world',nil,'nested:key',1))
    assert(not s.set('mission',nil,'step',1))
    for _,domain in ipairs({'mission','property','service'}) do
        assert(s.set(domain,'route_4','step',0))
        assert(s.get(domain,'route_4','step')==0)
        assert(s.get(domain,'route_7','step')==nil)
        local key='app:user_job:'..domain..':route_4:step'
        if provider=='forge' then
            assert(pr_lib.cache.get(key)==0 and GlobalState[key]==nil)
        else
            assert(pr_lib.cache.get(key)==nil and GlobalState[key]==0)
        end
    end
    assert(s.set('world',nil,'open',true))
    assert(s.set('player',7,'ready',true))
    assert(s.set('vehicle',8,'lights',true))
    events.onResourceStop('other')
    assert(s.get('vehicle',8,'lights')==true)
    events.onResourceStop('user_job')
    assert(not next(GlobalState))
    assert(s.get('vehicle',8,'lights')==nil)
    assert(s.get('player',7,'ready')==nil)
    assert(s.get('world',nil,'open')==nil)
    assert(s.get('mission','route_4','step')==nil)
end
active.frameworks='forge'
assert(s.set('player',4,'ready',true))
source='4'
events.playerDropped()
assert(not check(4).ready)
local cache=pr_lib.cache
pr_lib.cache=nil
assert(not s.set('player',4,'ready',true))
assert(not check(4).ok)
pr_lib.cache=cache
started=false
assert(not check(4).ok and not s.set('vehicle',8,'lights',true))
print('PASS routes, mixed fields, refusals, clear, callback, disconnect',pr or 'mock PR')
