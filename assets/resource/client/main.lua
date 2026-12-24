local name = GetCurrentResourceName()
RegisterCommand(name .. '_status', function()
    local ok, result = pcall(pr_lib.callback.await, name .. ':status', 5000)
    if not ok or type(result) ~= 'table' or not result.ok then
        print(name, 'status unavailable')
        return
    end
    print(name, 'ready', result.ready)
end, false)
