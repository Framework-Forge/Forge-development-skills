-- NUI callback and focus test, no Cfx server.
local requests, hooks, jobs, messages = {}, {}, {}, {}
local focus, open, data
function GetCurrentResourceName() return 'sample' end
function RegisterCommand(k, fn) assert(k=='sample_ui') open=fn end
function RegisterNUICallback(k, fn) requests[k]=fn end
function AddEventHandler(k, fn) hooks[k]=fn end
function SetNuiFocus(a,b) assert(a==b) focus=a end
function SendNUIMessage(m) messages[#messages+1]=m end
function CreateThread(fn) jobs[#jobs+1]=fn end
pr_lib={callback={await=function(route,ms)
    assert(route=='sample:status' and ms==5000)
    return data
end}}
dofile('assets/nui/client/panel.lua')
local replies=0
local function ack(r) assert(r.ok) replies=replies+1 end
open()
assert(focus and #jobs==1)
requests.refresh({},ack)
assert(#jobs==1)
requests.close({},ack)
assert(not focus)
open()
local count=#messages
jobs[1]()
assert(#messages==count)
jobs[2]()
assert(messages[#messages].ok==false)
data={ok=true,ready=true}
requests.refresh({},ack)
jobs[3]()
assert(messages[#messages].ready and replies==3)
hooks.onClientResourceStop('other')
assert(focus)
hooks.onClientResourceStop('sample')
assert(not focus)
print('PASS focus, duplicate click, late response, retry, shutdown')
