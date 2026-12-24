-- Server only. Expose no network setter. Only call after server authorization.
-- Public, transient scalar projections owned by this resource.
local name = GetCurrentResourceName()
local prefix = 'app:' .. name .. ':'
local others = { qb=true, qbx=true, esx=true, nd=true, ox=true, tmc=true, custom=true }
local state, playerKeys, globalKeys, vehicleKeys = {}, {}, {}, {}
local service = { mission=true, property=true, service=true }
ForgeConsumerState = state

function state.backend(scope)
    if GetResourceState('pr_bridge') ~= 'started' then return nil, 'bridge_not_started' end
    local routing = pr_lib and pr_lib.frameworkRouting
    if not routing or not routing.getActive then return nil, 'routing_unavailable' end
    local provider = routing.getActive()
    if provider ~= 'forge' and not others[provider] then return nil, 'provider_unresolved' end
    if scope == 'vehicle' then return 'vehicle' end
    if scope ~= 'player' and scope ~= 'world' and not service[scope] then return nil, 'unknown_scope' end
    return provider == 'forge' and 'cache' or 'bag'
end

local function resolve(scope, id, field)
    local route, err = state.backend(scope)
    if not route then return nil, err end
    if type(field) ~= 'string' or #field > 40 or not field:match('^[%w_-]+$') then
        return nil, 'invalid_field'
    end
    if scope == 'world' then
        if id ~= nil then return nil, 'world_has_no_id' end
    elseif service[scope] then
        if type(id) ~= 'string' or #id > 40 or not id:match('^[%w_-]+$') then
            return nil, 'invalid_service_id'
        end
    elseif type(id) ~= 'number' or id <= 0 or math.type(id) ~= 'integer' then
        return nil, 'invalid_id'
    elseif scope == 'player' then
        if not GetPlayerName(id) then return nil, 'player_offline' end
    elseif not DoesEntityExist(id) or GetEntityType(id) ~= 2 or NetworkGetNetworkIdFromEntity(id) <= 0 then
        return nil, 'invalid_vehicle'
    end
    if route == 'vehicle' then
        local api = pr_lib.fivem and pr_lib.fivem.vehicleState
        if not api or not api.get or not api.set then return nil, 'vehicle_state_unavailable' end
        return route, api, field
    end
    if route == 'cache' then
        local cache = pr_lib.cache
        if not cache or not cache.get or not cache.set or not cache.clear then
            return nil, 'cache_unavailable'
        end
        return route, cache, prefix .. scope .. ':' .. (id or 'global') .. ':' .. field
    end
    -- Native Cfx projection for non-Forge providers, never a framework call.
    if scope == 'world' then return route, GlobalState, prefix .. field end
    if service[scope] then return route, GlobalState, prefix .. scope .. ':' .. id .. ':' .. field end
    return route, Player(id).state, prefix .. field
end

function state.get(scope, id, field)
    local route, store, key = resolve(scope, id, field)
    if not route then return nil, store end
    if route == 'vehicle' then return store.get(id, name, key) end
    if route == 'cache' then return store.get(key) end
    return store[key]
end

-- nil clears the key. Success means accepted locally, not persisted or acknowledged.
function state.set(scope, id, field, value)
    local route, store, key = resolve(scope, id, field)
    if not route then return false, store end
    local kind = type(value)
    if value ~= nil and kind ~= 'boolean'
        and not (kind == 'number' and math.abs(value) < math.huge)
        and not (kind == 'string' and #value <= 128) then
        return false, 'invalid_value'
    end
    if route == 'vehicle' then
        local current, err = store.get(id, name, key)
        if err then return false, err end
        if current ~= value then
            -- Handle reuse can make a previous write signature stale.
            local ok, reason = store.set(id, name, key, value, {replicated=true, authority='server', force=true})
            if not ok then return false, reason end
        end
        local net = NetworkGetNetworkIdFromEntity(id)
        local row = vehicleKeys[id]
        if not row or row.net ~= net then row = {net=net, fields={}} end
        row.fields[key] = value ~= nil or nil
        vehicleKeys[id] = next(row.fields) and row or nil
    elseif route == 'cache' then
        if value == nil then store.clear(key) else store.set(key, value) end
    elseif scope == 'world' or service[scope] then
        store[key] = value
        globalKeys[key] = value ~= nil or nil
    else
        store:set(key, value, true)
        playerKeys[id] = playerKeys[id] or {}
        playerKeys[id][key] = value ~= nil or nil
    end
    return true
end

-- Also call on character change without disconnect, before the next session.
function state.clearSession(src, dropped)
    if type(src) ~= 'number' or src <= 0 or math.type(src) ~= 'integer' then return false end
    local keys = playerKeys[src]
    if keys and not dropped and GetPlayerName(src) then
        for key in pairs(keys) do Player(src).state:set(key, nil, true) end
    end
    playerKeys[src] = nil
    local cache = pr_lib and pr_lib.cache
    if cache and cache.clearPrefix then cache.clearPrefix(prefix .. 'player:' .. src .. ':') end
    return true
end

AddEventHandler('playerDropped', function()
    state.clearSession(tonumber(source), true)
end)

AddEventHandler('entityRemoved', function(handle)
    vehicleKeys[handle] = nil
end)

AddEventHandler('onResourceStop', function(stopped)
    if stopped ~= name then return end
    for src in pairs(playerKeys) do state.clearSession(src) end
    for key in pairs(globalKeys) do GlobalState[key] = nil end
    for handle,row in pairs(vehicleKeys) do
        if DoesEntityExist(handle) and GetEntityType(handle) == 2
            and NetworkGetNetworkIdFromEntity(handle) == row.net then
            for key in pairs(row.fields) do state.set('vehicle', handle, key, nil) end
        end
    end
    if pr_lib and pr_lib.cache and pr_lib.cache.clearPrefix then pr_lib.cache.clearPrefix(prefix) end
end)
