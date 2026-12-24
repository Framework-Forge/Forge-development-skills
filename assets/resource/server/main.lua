local route = GetCurrentResourceName() .. ':status'
-- Read-only probe. Never accept a target player or arbitrary field from NUI.
pr_lib.callback.register(route, function(src)
    local value, err = ForgeConsumerState.get('player', src, 'ready')
    if err then return {ok=false, reason=err} end
    return {ok=true, ready=value == true}
end)
