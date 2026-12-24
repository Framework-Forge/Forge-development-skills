local name = GetCurrentResourceName()
local visible, generation, pending = false, 0, false
local function close()
    if not visible then return end
    visible, pending, generation = false, false, generation + 1
    SetNuiFocus(false, false)
    SendNUIMessage({action='forge:close'})
end

local function refresh()
    if not visible or pending then return end
    pending = true
    local session = generation
    SendNUIMessage({action='forge:loading'})
    CreateThread(function()
        local ok, result = pcall(pr_lib.callback.await, name .. ':status', 5000)
        if not visible or generation ~= session then return end
        pending = false
        local success = ok and type(result) == 'table' and result.ok == true
        SendNUIMessage({action='forge:status', ok=success, ready=success and result.ready == true})
    end)
end

RegisterCommand(name .. '_ui', function()
    if visible then close() return end
    visible, generation = true, generation + 1
    SetNuiFocus(true, true)
    SendNUIMessage({action='forge:open', resource=name})
    refresh()
end, false)
RegisterNUICallback('close', function(_, reply)
    close()
    reply({ok=true})
end)
RegisterNUICallback('refresh', function(_, reply)
    reply({ok=visible})
    refresh()
end)
AddEventHandler('onClientResourceStop', function(stopped)
    if stopped == name then close() end
end)
