-- Run only with an explicitly supplied, trusted PR Bridge checkout.
-- Load adapter files as text. Never start Cfx, load providers or connect to a database.
local root=assert(arg[1],"expected pr_bridge path")
local function noOp() end
local function context(side)
    local calls, listeners = {}, {}
    local env={
        assert=assert, error=error, ipairs=ipairs, pairs=pairs, type=type, tostring=tostring,
        tonumber=tonumber, next=next, select=select, pcall=pcall, setmetatable=setmetatable,
        string=string, table=table, math=math, print=noOp, Debug=noOp, Lang={t=noOp},
        ActiveBridges={inventory='ox',inventories='ox',weather='renewed',vehicle_key='pr_carkeys',
            database='oxmysql',fuel='cdn',banking='renewed'},
        PRCore={context=side=='C' and 'client' or 'server'},
        GetResourceState=function() return 'started' end, GetConvar=function(_,v) return v end,
        AddEventHandler=function(n,f) listeners[n]=f;return n end, RemoveEventHandler=noOp,
        DoesEntityExist=function(id) return id~=0 end,
        GetCurrentResourceName=function() return 'sample_consumer' end,
        IsDuplicityVersion=function() return side=='S' end
    }
    env._ENV=env
    env.exports=setmetatable({}, {__index=function(_,resource)
        return setmetatable({}, {__index=function(_,method)
            return function(...)
                calls[#calls+1]={resource,method,table.pack(...)}
                if method=='getActivePhoneContext' then return {ownerIdentifier='owner',deviceId=44} end
                if method=='getAccountMoney' or method=='GetFuel' then return 37 end
                if resource=='oxmysql' then
                    local cb=select(select('#',...),...)
                    if type(cb)=='function' then cb({}) end
                end
                return {sentinel=42},'second'
            end
        end})
    end})
    local function load(path)
        assert(path:match('^bridge/[%w_/]+$'),path)
        return assert(loadfile(root..'/'..path..'.lua','t',env))()
    end
    env.PRCore.load=function(path) return load((path:gsub('^@pr_bridge/',''))) end
    local function check(resource,field,api,key,method,...)
        local before=#calls
        local ok,a,b=pcall(assert(api[key],key),...)
        assert(ok,key..' '..tostring(a))
        local hit
        for i=before+1,#calls do
            if calls[i][1]==resource and calls[i][2]==method then hit=calls[i] end
        end
        assert(hit,field..'.'..key..' expected '..method)
        print(table.concat({side,resource,field..'.'..key,method},'\t'))
        return a,b,hit[3]
    end
    return env,load,check,calls,listeners
end

for _,side in ipairs({'C','S'}) do
    local env,load,check,calls,listeners=context(side)
    for _,domain in ipairs({'housing','appearance'}) do
        local contracts=load('bridge/'..domain..'/contracts')
        local api=load('bridge/'..domain..'/api')
        if domain=='appearance' then contracts={['forge-appearance']=contracts} end
        for provider,contract in pairs(contracts) do
            local realtor=provider=='forge-realtor'
            local field=realtor and 'housing.realtor' or domain
            local facade=realtor and api.realtor or api
            local names=contract[env.PRCore.context]
            for _,key in ipairs(names) do
                local value,reason,args=check(provider,field,facade,key,key,1,nil,3)
                assert(value.sentinel==42 and reason=='second')
                assert(args.n==4 and args[2]==1 and args[3]==nil and args[4]==3)
            end
            local onStop=domain=='housing' and 'onResourceStop' or (side=='S' and 'onServerResourceStop' or 'onClientResourceStop')
            local onStart=side=='S' and 'onServerResourceStart' or 'onClientResourceStart'
            listeners[onStop](provider)
            local before=#calls
            local value,reason=facade[names[1]]()
            assert(not value and reason==domain..'_provider_unavailable' and before==#calls)
            listeners[onStart](provider)
            assert(facade.getProvider()==provider)
        end
    end
    local keys=load('bridge/vehicle_key/pr_carkeys/'..env.PRCore.context)
    local keyMap=side=='C' and {HaveTemporaryKey='HaveTempKey',HavePermanentKey='HavePermanentKey'} or
        {GiveTempKeys='GiveTempKey',RemoveTempKeys='RemoveTempKey',GiveKeyItem='CreateTempKeyItem',
        RemoveKeyItem='RemoveTempKeyItem',HaveTemporaryKey='HasVehicleAccess',HavePermanentKey='HasVehicleAccess'}
    for key,method in pairs(keyMap) do
        local _,_,args=check('pr_carkeys','vehicleKey',keys,key,method,side=='C' and 'TEST' or 8,'TEST',9)
        assert(args[2]==(side=='C' and 'TEST' or 8))
    end
    local inv=load('bridge/inventories/ox/'..env.PRCore.context)
    for key,fn in pairs(inv) do
        if type(fn)=='function' and key~='RegisterShop' and key~='RegisterHook' and key~='RegisterUsableItem' then
            local info=debug.getinfo(fn,'S')
            local file=assert(io.open(info.source:sub(2),'r'))
            local methods={}
            local n=0
            for line in file:lines() do
                n=n+1
                if n>=info.linedefined and n<=info.lastlinedefined then
                    local target=line:match('ox_inventory:(%w+)%(')
                    if target then methods[target]=true end
                end
            end
            file:close()
            for method in pairs(methods) do
                check('ox_inventory','inventory',inv,key,method,2,'water',1,{},2,noOp)
            end
        end
    end
    if side=='S' then
        check('ox_inventory','inventory',inv,'RegisterUsableItem','registerHook','water',noOp,{})
        check('ox_inventory','inventory',inv,'RegisterShop','RegisterShop','example',{items={}})
        check('ox_inventory','inventory',inv,'RegisterHook','registerHook','swapItems',noOp,{})
    end
    local weather=load('bridge/weather/renewed/'..env.PRCore.context)
    local paths=side=='C' and {'GetSnapshot','GetCurrentRegion','GetRegionFromCoords','GetRegionalWeather','ToggleSync'} or
        {'GetSnapshot','GetWeatherList','GetWeeklyForecast','GetRegionalWeather'}
    for _,name in ipairs(paths) do
        check('Renewed-Weathersync','weather',weather,name,
            side=='C' and name=='GetRegionalWeather' and 'GetCurrentRegionWeather' or name,1)
    end
    env.GetResourceState=function() return 'stopped' end
    local ok,why=weather.GetSnapshot()
    assert(not ok and why=='weather_resource_stopped')
end

local client,loadC,probeC,calls=context('C')
local fuel=loadC('bridge/fuel/cdn/client')
assert(fuel.GetFuel(0)==0 and #calls==0)
assert(probeC('cdn-fuel','fuel',fuel,'GetFuel','GetFuel',22)==37)
probeC('cdn-fuel','fuel',fuel,'SetFuel','SetFuel',22,64)
local garage=loadC('bridge/garages/client')({})
probeC('forge-garage','garage',garage,'createPropertyGarage','createPropertyGarage',{},noOp)
probeC('forge-garage','garage',garage,'commitPropertyGarageDraft','commitPropertyGarageDraft',{draft={provider='forge-garage'}})
assert(not loadC('bridge/vehicle_key/pr_carkeys/client').GiveTempKeys('TEST'))
local game=loadC('bridge/minigames/glitch/client')
probeC('glitch-minigames','minigame',game,'Start','StartBarHitGame',{game='BarHit'})
assert(game.Start({game='unknown_mode'})==false)
local emote=loadC('bridge/emotes/client')
probeC('scully_emotemenu','internal.emotes',emote,'play','playEmoteByCommand','sample')
local server,loadS,probeS=context('S')
local prison=loadS('bridge/prison/server')
for name,method in pairs({getStatus='GetPrisonStatus',jail='JailPlayer',release='ReleasePlayer'}) do
    probeS('xt-prison','internal.prison',prison,name,method,7,12)
end
local locks=loadS('bridge/doorlock/server')
probeS('ox_doorlock','internal.doorlock',locks,'getByName','getDoorFromName','sample')
probeS('ox_doorlock','internal.doorlock',locks,'catalog','getAllDoors')
local phone=loadS('bridge/phones/default/server')
assert(probeS('forge-npwd','phone',phone,'GetActiveOwnerIdentifier','getActivePhoneContext',8)=='owner')
assert(probeS('forge-npwd','phone',phone,'GetActiveDeviceId','getActivePhoneContext',8)==44)
assert(probeS('forge-npwd','phone',phone,'GetActiveContext','getActivePhoneContext',8).deviceId==44)
assert(not phone.GetActiveContext(0))
local bank=loadS('bridge/banking/renewed/server')
for _,scope in ipairs({'Player','Job'}) do
    for op,target in pairs({Get='getAccountMoney',Add='addAccountMoney',Remove='removeAccountMoney'}) do
        local result=probeS('Renewed-Banking','banking',bank,op..scope..'AccountBalance',target,'example',10,'test')
        if op=='Get' then assert(result==37) end
    end
end
local db=loadS('bridge/database/oxmysql/server')
for _,method in ipairs({'query','execute','insert','scalar','prepare','rawExecute','transaction'}) do
    probeS('oxmysql','database',db,method,method,method=='transaction' and {} or 'example',{},noOp)
end
assert(loadS('bridge/fuel/cdn/server').GetFuel==nil)
assert(loadS('bridge/garages/server')({}).registerProperty({})==false)
server.GetResourceState=function() return 'stopped' end
assert(phone.GetActiveContext(8)==nil)

assert(select(2,prison.getStatus(7))=='prison_unavailable')
assert(select(2,locks.catalog())=='provider_unavailable')
client.GetResourceState=function() return 'stopped' end
assert(emote.play('sample')==false)
