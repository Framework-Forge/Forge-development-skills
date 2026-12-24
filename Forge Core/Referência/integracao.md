# Composição, PR Bridge e compatibilidade

[Voltar ao mapa](../09-mapa-de-fontes.md)

### kernel/compat/qb/binding_context.lua

106 linhas na edição de referência.

O módulo importa `kernel.compat.qb.export_registration`, `kernel.compat.qb.event_registration`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 15 | `disabled.Install()` | — |
| 16 | `disabled.Close()` | — |
| 18 | `disabled.Progress()` | — |
| 19 | `disabled.IsCurrent()` | — |
| 20 | `disabled.Describe()` | — |
| 27 | `current()` | — |
| 42 | `ingress(fn)` | — |
| 49 | `eventPorts.listen(name,fn)` | — |
| 50 | `publicPorts.publishExport(name,fn)` | — |
| 57 | `progress()` | — |
| 63 | `cleanup()` | — |
| 71 | `api.Install()` | — |
| 99 | `api.Close()` | — |
| 101 | `api.Poll()` | — |
| 102 | `api.IsCurrent()` | — |
| 103 | `api.Progress()` | — |
| 104 | `api.Describe()` | — |

### kernel/compat/qb/client_drawtext.lua

81 linhas na edição de referência.

O arquivo declara `qb-core:client:DrawText`, `qb-core:client:ChangeText`, `qb-core:client:HideText`, `qb-core:client:KeyPressed`, `DrawText`, `ChangeText`, `HideText`, `KeyPressed`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name,fn)` | — |
| 7 | `createExport(name,fn)` | — |
| 16 | `hideText()` | — |
| 23 | `drawText(text, position)` | — |
| 33 | `changeText(text, position)` | — |
| 42 | `keyPressed()` | — |

### kernel/compat/qb/client_events.lua

34 linhas na edição de referência.

O arquivo declara `QBCore:Command:CallCommand`, `QBCore:Client:VehicleInfo`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name,fn)` | — |

### kernel/compat/qb/client_functions.lua

935 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 14 | `functions.GetPlayerData(cb)` | — |
| 20 | `functions.GetCoords(entity)` | — |
| 26 | `functions.HasItem(items, amount)` | — |
| 43 | `functions.DrawText(x, y, width, height, scale, r, g, b, a, text)` | — |
| 56 | `functions.DrawText3D(x, y, z, text)` | — |
| 70 | `functions.PlayAnim(animDict, animName, upperbodyOnly, duration)` | — |
| 93 | `functions.Progressbar(_, label, duration, useWhileDead, canCancel, disableControls, animation, prop, propTwo, onFinish, onCancel)` | — |
| 152 | `getEntities(pool, ignoreList)` | — |
| 171 | `functions.GetVehicles()` | — |
| 176 | `functions.GetObjects()` | — |
| 184 | `functions.GetPeds(ignoreList)` | — |
| 192 | `getClosestEntity(entities, coords)` | — |
| 210 | `functions.GetClosestPed(coords, ignoreList)` | Use GetClosestPlayer if wanting to ignore non-player peds |
| 218 | `functions.GetClosestPlayer(coords)` | — |
| 226 | `functions.GetPlayersFromCoords(coords, radius)` | — |
| 239 | `functions.GetClosestVehicle(coords)` | — |
| 244 | `functions.GetClosestObject(coords)` | — |
| 249 | `functions.GetClosestBone(entity, list)` | — |
| 272 | `functions.GetBoneDistance(entity, boneType, bone)` | — |
| 280 | `functions.AttachProp(ped, model, boneId, x, y, z, xR, yR, zR, vertex)` | — |
| 298 | `functions.SpawnVehicle(model, cb, coords, isnetworked, teleportInto)` | — |
| 323 | `functions.GetPlate(vehicle)` | — |
| 329 | `functions.GetVehicleLabel(vehicle)` | — |
| 335 | `functions.SpawnClear(coords, radius)` | — |
| 351 | `functions.GetVehicleProperties(vehicle)` | — |
| 399 | `functions.SetVehicleProperties(vehicle, props)` | — |
| 803 | `functions.StartParticleAtCoord(dict, ptName, looped, coords, rot, scale, alpha, color, duration)` | — |
| 831 | `functions.StartParticleOnEntity(dict, ptName, looped, entity, bone, offset, rot, scale, alpha, color, evolution, duration)` | — |
| 879 | `functions.GetCardinalDirection(entity)` | — |
| 888 | `functions.GetCurrentTime()` | — |
| 908 | `functions.GetGroundZCoord(coords)` | — |
| 929 | `functions.Notify(text, notifyType, duration, subTitle, notifyPosition, notifyStyle, notifyIcon, notifyIconColor)` | — |

### kernel/compat/qb/client_main.lua

135 linhas na edição de referência.

O módulo importa `kernel.compat.qb.shared`, `kernel.compat.qb.client_functions`, `kernel.compat.qb.client_drawtext`, `kernel.compat.qb.client_events`.

O arquivo declara `QBCore:Client:TriggerClientCallback`, `QBCore:Client:TriggerCallback`, `GetCoreObject`, `qbx_core:client:onJobUpdate`, `qbx_core:client:onGangUpdate`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `current()` | — |
| 15 | `invoke(fn,...)` | — |
| 24 | `createExport(name,fn)` | — |
| 28 | `network(name,fn)` | — |
| 30 | `scheduler.createThread(fn)` | — |
| 45 | `api.IsCurrent()` | — |
| 46 | `api.Close()` | — |
| 47 | `api.Progress()` | — |
| 96 | `qbCoreCompat.Functions.CreateClientCallback(name, cb)` | — |
| 101 | `qbCoreCompat.Functions.TriggerClientCallback(name, cb, ...)` | — |
| 108 | `qbCoreCompat.Functions.TriggerCallback(name, cb, ...)` | — |
| 115 | `qbCoreCompat.Debug(_, obj)` | — |

### kernel/compat/qb/event_registration.lua

75 linhas na edição de referência.

O módulo importa `kernel.shared.event_registration`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 17 | `current()` | — |
| 28 | `invoke(fn,...)` | — |
| 43 | `eventPorts.markNetwork(name)` | — |
| 48 | `api.Describe()` | — |
| 53 | `api.Install()` | — |
| 65 | `api.Dispose()` | — |
| 72 | `api.IsCurrent()` | — |
| 73 | `api.Progress()` | — |

### kernel/compat/qb/export_registration.lua

94 linhas na edição de referência.

O módulo importa `kernel.shared.event_registration`, `kernel.shared.public_registration`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 13 | `current()` | — |
| 24 | `invoke(fn,...)` | — |
| 35 | `handler(setCB)` | — |
| 39 | `handler(...)` | — |
| 43 | `eventPorts.listen(name,handler)` | — |
| 50 | `cleanup()` | — |
| 56 | `api.Describe()` | — |
| 57 | `api.Install()` | — |
| 85 | `api.Dispose()` | — |
| 91 | `api.Progress()` | — |
| 92 | `api.IsCurrent()` | — |

### kernel/compat/qb/server_commands.lua

39 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `commands.Add(name, help, arguments, argsrequired, callback, permission)` | — |
| 36 | `commands.Refresh(_)` | — |

### kernel/compat/qb/server_events.lua

54 linhas na edição de referência.

O arquivo declara `baseevents:enteringVehicle`, `baseevents:enteredVehicle`, `baseevents:enteringAborted`, `baseevents:leftVehicle`, `QBCore:DebugSomething`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `listen(name,fn)` | — |

### kernel/compat/qb/server_functions.lua

700 linhas na edição de referência.

O arquivo declara `AddItem`, `UpdateItem`, `AddItems`, `RemoveItem`, `AddJob`, `AddJobs`, `UpdateJob`, `AddGang`, `UpdateGang`, `AddGangs`, `RemoveJob`, `RemoveGang`, `SetMethod`, `SetField`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 16 | `functions.GetCoords(entity)` | — |
| 25 | `functions.GetPlayers()` | — |
| 37 | `functions.SpawnVehicle(source, model, coords, warp)` | — |
| 55 | `functions.CreateVehicle(source, model, _, coords, warp)` | — |
| 71 | `functions.UseItem(source, item)` | — |
| 77 | `functions.Kick(source, reason, setKickReason, deferrals)` | — |
| 108 | `functions.IsLicenseInUse(license)` | — |
| 125 | `functions.HasItem(source, items, amount)` | — |
| 144 | `AddItem(itemName, item)` | — |
| 168 | `UpdateItem(itemName, item)` | — |
| 187 | `AddItems(items)` | — |
| 224 | `RemoveItem(itemName)` | — |
| 250 | `addJob(jobName, job)` | — |
| 263 | `functions.AddJob(jobName, job)` | — |
| 274 | `addJobs(jobs)` | — |
| 289 | `functions.AddJobs(jobs)` | — |
| 300 | `updateJob(jobName, job)` | — |
| 313 | `functions.UpdateJob(jobName, job)` | — |
| 324 | `addGang(gangName, gang)` | — |
| 337 | `functions.AddGang(gangName, gang)` | — |
| 348 | `updateGang(gangName, gang)` | — |
| 361 | `functions.UpdateGang(gangName, gang)` | — |
| 372 | `addGangs(gangs)` | — |
| 387 | `functions.AddGangs(gangs)` | — |
| 392 | `functions.RemoveJob(jobName)` | — |
| 397 | `functions.RemoveGang(gangName)` | — |
| 402 | `checkExistingMethod(method, methodName)` | — |
| 427 | `functions.AddPlayerMethod(ids, methodName, handler)` | — |
| 461 | `functions.AddPlayerField(ids, fieldName, data)` | — |
| 489 | `SetMethod(methodName, handler)` | — |
| 510 | `SetField(fieldName, data)` | — |
| 527 | `functions.GetSource(identifier)` | — |
| 533 | `functions.GetPlayer(source)` | — |
| 539 | `functions.GetPlayerByCitizenId(citizenid)` | — |
| 545 | `functions.GetOfflinePlayerByCitizenId(citizenid)` | — |
| 551 | `functions.GetPlayerByPhone(number)` | — |
| 558 | `functions.GetQBPlayers()` | Will return an array of QB Player class instances unlike the ports.native.GetPlayers() wrapper which only returns IDs |
| 571 | `functions.GetDutyCount(job)` | Gets a list of all on duty players of a specified job and the number |
| 579 | `functions.GetPlayersOnDuty(job)` | Gets a list of all on duty players of a specified job and the number |
| 587 | `functions.GetBucketObjects()` | — |
| 595 | `functions.SetPlayerBucket(source, bucket)` | — |
| 603 | `functions.SetEntityBucket(entity, bucket)` | — |
| 610 | `functions.GetPlayersInBucket(bucket)` | — |
| 617 | `functions.GetEntitiesInBucket(bucket)` | — |
| 624 | `functions.CreateUseableItem(item, data)` | — |
| 630 | `functions.CanUseItem(item)` | — |
| 637 | `functions.IsWhitelisted(source)` | — |
| 643 | `functions.AddPermission(source, permission)` | — |
| 649 | `functions.RemovePermission(source, permission)` | — |
| 657 | `functions.HasPermission(source, permission)` | — |
| 663 | `functions.GetPermission(source)` | — |
| 670 | `functions.IsOptin(source)` | — |
| 676 | `functions.ToggleOptin(source)` | Opt in or out of admin reports |
| 684 | `functions.IsPlayerBanned(source)` | — |
| 689 | `functions.Notify(source, text, notifyType, duration, subTitle, notifyPosition, notifyStyle, notifyIcon, notifyIconColor)` | — |
| 695 | `functions.GetCoreVersion(InvokingResource)` | — |

### kernel/compat/qb/server_main.lua

155 linhas na edição de referência.

O módulo importa `kernel.compat.qb.shared`, `kernel.compat.qb.server_player`, `kernel.compat.qb.server_functions`, `kernel.compat.qb.server_commands`, `kernel.compat.qb.server_events`.

O arquivo declara `QBCore:Server:TriggerClientCallback`, `QBCore:Server:TriggerCallback`, `QBCore:CallCommand`, `qbx_core:server:onJobUpdate`, `qbx_core:server:onGangUpdate`, `GetCoreObject`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `current()` | — |
| 15 | `invoke(fn,...)` | — |
| 25 | `createExport(name,fn)` | — |
| 29 | `resourceExport(name,fn)` | — |
| 33 | `descriptor(name,fn,network,sourceFirst)` | — |
| 36 | `network(name,fn)` | — |
| 37 | `listen(name,fn)` | — |
| 38 | `api.IsCurrent()` | — |
| 39 | `api.Close()` | — |
| 40 | `api.Progress()` | — |
| 104 | `qbCoreCompat.Functions.TriggerClientCallback(name, source, cb, ...)` | — |
| 111 | `qbCoreCompat.Functions.CreateCallback(name, cb)` | — |
| 116 | `qbCoreCompat.Functions.TriggerCallback(name, source, cb, ...)` | — |
| 151 | `api.InitializeLegacyItems()` | — |

### kernel/compat/qb/server_player.lua

130 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `decorate(player)` | — |
| 8 | `player.Functions.GetCardSlot()` | — |
| 13 | `player.Functions.AddField()` | — |
| 18 | `player.Functions.AddMethod()` | — |
| 29 | `playerObj.SaveInventory(source)` | — |
| 35 | `playerObj.SaveOfflineInventory(playerData)` | — |
| 42 | `playerObj.GetTotalWeight(items)` | — |
| 50 | `playerObj.GetSlotsByItem(items, itemName)` | — |
| 58 | `playerObj.GetFirstSlotByItem(items, itemName)` | — |
| 66 | `playerObj.Login(source, citizenid, newData)` | — |
| 72 | `playerObj.GetOfflinePlayer(citizenid)` | — |
| 77 | `playerObj.CheckPlayerData()` | — |
| 83 | `playerObj.Logout(source)` | On player logout |
| 93 | `playerObj.CreatePlayer(playerData, Offline)` | Create a new character Don't touch any of this unless you know what you are doing Will cause major issues! |
| 99 | `playerObj.Save(source)` | Save player info to database (make sure citizenid is the primary key in your database) |
| 104 | `playerObj.SaveOffline(playerData)` | — |
| 111 | `playerObj.ForceDeleteCharacter(citizenid)` | — |
| 118 | `playerObj.GenerateUniqueIdentifier(type)` | Generate unique values for player identifiers |
| 125 | `playerObj.CreateCitizenId()` | — |

### kernel/compat/qb/shared.lua

95 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `rejectLegacyItemsAccess()` | — |
| 43 | `qbShared.RandomStr(length)` | — |
| 52 | `qbShared.RandomInt(length)` | — |
| 60 | `qbShared.SplitStr(str, delimiter)` | — |
| 67 | `qbShared.Trim(str)` | — |
| 73 | `qbShared.FirstToUpper(str)` | — |

### kernel/compat/qbx/call_origin.lua

21 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `valid()` | — |
| 7 | `api.GetInvokingResource()` | — |
| 11 | `api.Run(origin,fn,...)` | — |
| 17 | `api.Close()` | — |
| 18 | `api.Progress()` | — |
| 19 | `api.IsCurrent()` | — |

### kernel/compat/qbx/consumer_entry.lua

56 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `valid()` | — |
| 10 | `check()` | — |
| 11 | `tracked(fn,...)` | — |
| 15 | `api.Close()` | — |
| 27 | `api.Start()` | — |
| 43 | `api.ExecuteEntry(name)` | — |
| 50 | `api.Progress()` | — |

### kernel/compat/qbx/delivery_package.lua

72 linhas na edição de referência.

O módulo importa `kernel.imports.consumer_delivery`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 14 | `valid()` | — |
| 15 | `check()` | — |
| 16 | `tracked(fn,...)` | — |
| 20 | `readOwned(path)` | — |
| 24 | `closeChild(child)` | — |
| 25 | `api.Prepare()` | — |
| 35 | `api.AttachRelay(input)` | — |
| 45 | `api.AttachConsumer(id,input)` | — |
| 55 | `api.Close()` | — |
| 60 | `api.Progress()` | — |
| 66 | `api.Describe()` | — |

### kernel/compat/qbx/export_catalog.lua

176 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 137 | `resolve(path)` | — |
| 140 | `ref(path)` | — |
| 157 | `canonical()` | — |
| 165 | `api.Describe()` | — |
| 168 | `api.Resolve(name)` | — |
| 173 | `api.IsCurrent()` | — |
| 174 | `api.Close()` | — |

### kernel/compat/qbx/export_gateway.lua

34 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `valid()` | — |
| 9 | `check()` | — |
| 14 | `api.Open()` | — |
| 19 | `api.Describe()` | — |
| 23 | `api.Call(epoch,name,caller,...)` | — |
| 30 | `api.Close()` | — |
| 31 | `api.IsCurrent()` | — |
| 32 | `api.Progress()` | — |

### kernel/compat/qbx/export_relay.lua

52 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `valid()` | — |
| 10 | `tracked(fn,...)` | — |
| 14 | `api.Prepare()` | — |
| 27 | `api.Install()` | — |
| 35 | `forward(...)` | — |
| 48 | `api.Close()` | — |
| 49 | `api.Progress()` | — |
| 50 | `api.Describe()` | — |

### kernel/compat/qbx/gateway_binding.lua

47 linhas na edição de referência.

O módulo importa `kernel.shared.public_registration`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `valid()` | — |
| 13 | `check()` | — |
| 17 | `call(fn,...)` | — |
| 27 | `api.Install()` | — |
| 37 | `api.Close()` | — |
| 41 | `api.Progress()` | — |
| 45 | `api.Describe()` | — |

### kernel/compat/qbx/origin_bindings.lua

14 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 2 | `copy(value)` | — |

### kernel/compat/qbx/pr_native_api.lua

55 linhas na edição de referência.

O módulo importa `kernel.shared.public_registration`, `kernel.server.framework_backend`, `kernel.compat.qbx.export_catalog`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `valid()` | — |
| 18 | `entered(fn,...)` | — |
| 22 | `check(mode)` | — |
| 28 | `api.Describe()` | — |
| 32 | `api.Call(epoch,group,name,...)` | — |
| 42 | `api.Install()` | — |
| 48 | `api.Close()` | — |
| 52 | `api.Progress()` | — |

### kernel/compat/qbx/qb_gateway.lua

37 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `valid()` | — |
| 17 | `check()` | — |
| 21 | `api.Describe()` | — |
| 25 | `api.Call(epoch,name,caller,...)` | — |
| 34 | `api.Close()` | — |
| 35 | `api.Progress()` | — |

### kernel/compat/qbx/qb_relay.lua

39 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `valid()` | — |
| 8 | `tracked(fn,...)` | — |
| 12 | `api.Prepare()` | — |
| 21 | `api.Install()` | — |
| 36 | `api.Close()` | — |
| 37 | `api.Progress()` | — |

### kernel/compat/qbx/shim_runtime.lua

38 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `valid()` | — |
| 9 | `tracked(fn,...)` | — |
| 16 | `api.Close()` | — |
| 21 | `api.Progress()` | — |
| 25 | `api.Start()` | — |

### kernel/entry/activation_actions.lua

49 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 15 | `api.Close()` | — |
| 24 | `api.Advance(nextStage)` | — |
| 39 | `api.Run()` | — |
| 43 | `api.Progress()` | — |

### kernel/entry/activation_actions_v2.lua

52 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 15 | `api.Close()` | — |
| 24 | `api.Advance(nextStage)` | — |
| 42 | `api.Run()` | — |
| 46 | `api.Progress()` | — |

### kernel/entry/activation_assembly.lua

24 linhas na edição de referência.

O módulo importa `kernel.entry.activation_barrier`, `kernel.entry.activation_readiness`, `kernel.entry.activation_consumers`, `kernel.entry.activation_publication`, `kernel.entry.owned_activation_plan_v2`.

### kernel/entry/activation_assembly_v2.lua

24 linhas na edição de referência.

O módulo importa `kernel.entry.activation_barrier`, `kernel.entry.activation_readiness_v2`, `kernel.entry.activation_consumers`, `kernel.entry.activation_publication_v2`, `kernel.entry.owned_activation_plan_v3`.

### kernel/entry/activation_barrier.lua

74 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 19 | `valid()` | — |
| 20 | `api.ConsumerState(epoch,name,state)` | — |
| 27 | `api.CanServe()` | — |
| 28 | `api.IsConsumerAllowed(name,mode)` | — |
| 33 | `api.IsIngressOpen()` | — |
| 34 | `api.Advance(stage)` | — |
| 49 | `api.WrapIngress(fn)` | — |
| 57 | `api.Close()` | — |
| 67 | `api.Progress()` | — |

### kernel/entry/activation_compatibility.lua

74 linhas na edição de referência.

O módulo importa `kernel.entry.server_compatibility_factory`, `kernel.entry.client_compatibility_factory`, `kernel.compat.qb.binding_context`, `kernel.compat.qbx.export_catalog`, `kernel.compat.qbx.export_gateway`, `kernel.compat.qbx.qb_gateway`, `kernel.compat.qbx.gateway_binding`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `copy(t)` | — |
| 17 | `current()` | — |
| 18 | `own(c)` | — |
| 19 | `structural()` | — |
| 23 | `guarded(fn)` | — |
| 25 | `public.publishExport(name,fn)` | — |
| 27 | `events.listen(name,fn,...)` | — |
| 28 | `api.Close()` | — |
| 33 | `api.Progress()` | — |
| 38 | `api.IsCurrent()` | — |
| 39 | `api.IsReady()` | — |
| 56 | `Progress()` | — |
| 64 | `api.Install()` | — |

### kernel/entry/activation_consumers.lua

66 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 14 | `valid()` | — |
| 15 | `descriptor(e)` | — |
| 21 | `work(fn)` | — |
| 25 | `api.Prepare()` | — |
| 33 | `api.Describe(name)` | — |
| 36 | `api.IsPrepared()` | — |
| 41 | `api.IsAttached()` | — |
| 47 | `api.Attach()` | — |
| 55 | `api.Close()` | — |
| 60 | `api.Progress()` | — |

### kernel/entry/activation_driver.lua

50 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `progress()` | — |
| 9 | `api.Stop()` | — |
| 15 | `api.Poll()` | — |
| 23 | `onError(err)` | — |
| 25 | `api.Run()` | — |
| 44 | `api.Progress()` | — |

### kernel/entry/activation_driver_binding.lua

15 linhas na edição de referência.

O módulo importa `kernel.entry.activation_driver`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `candidate.Progress()` | — |

### kernel/entry/activation_origin.lua

29 linhas na edição de referência.

O módulo importa `kernel.compat.qbx.call_origin`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `copy(t)` | — |
| 7 | `isCurrent()` | — |
| 9 | `api.Bind(options)` | — |
| 21 | `api.Owns(options)` | — |
| 25 | `api.IsCurrent()` | — |
| 26 | `api.Close()` | — |
| 27 | `api.Progress()` | — |

### kernel/entry/activation_publication.lua

72 linhas na edição de referência.

O módulo importa `kernel.compat.qbx.pr_native_api`, `kernel.entry.consumer_admission_binding`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `current()` | — |
| 10 | `track(fn,...)` | — |
| 14 | `own(child)` | — |
| 18 | `api.Prepare(candidate)` | — |
| 41 | `api.ObservePrepared()` | — |
| 46 | `api.Install()` | — |
| 55 | `api.IsInstalled()` | — |
| 59 | `api.CompatibilityReady()` | — |
| 60 | `api.Close()` | — |
| 66 | `api.Progress()` | — |

### kernel/entry/activation_publication_v2.lua

72 linhas na edição de referência.

O módulo importa `kernel.compat.qbx.pr_native_api`, `kernel.entry.consumer_admission_binding`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `current()` | — |
| 10 | `track(fn,...)` | — |
| 14 | `own(child)` | — |
| 18 | `api.Prepare(candidate)` | — |
| 41 | `api.ObservePrepared()` | — |
| 46 | `api.Install()` | — |
| 55 | `api.IsInstalled()` | — |
| 59 | `api.CompatibilityReady()` | — |
| 60 | `api.Close()` | — |
| 66 | `api.Progress()` | — |

### kernel/entry/activation_readiness.lua

50 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `identities()` | — |
| 18 | `probe(fn)` | — |
| 39 | `api.Arm(c)` | — |
| 47 | `api.Close()` | — |
| 48 | `api.Progress()` | — |

### kernel/entry/activation_readiness_v2.lua

59 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `identities()` | — |
| 18 | `probe(fn)` | — |
| 43 | `api.PreStart()` | — |
| 48 | `api.Arm(c)` | — |
| 56 | `api.Close()` | — |
| 57 | `api.Progress()` | — |

### kernel/entry/boot_candidate_entry.lua

74 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `module(path)` | — |
| 7 | `env.require(name)` | — |
| 16 | `physicalCurrent()` | — |
| 23 | `createRaw(options)` | — |
| 40 | `input.loadPR(path)` | — |
| 50 | `getRaw()` | — |
| 52 | `input.createCompatibility(graph,which,entry)` | — |
| 55 | `aliasAvailable(name)` | — |

### kernel/entry/boot_input_contract.lua

41 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `api.Describe(side)` | — |
| 10 | `api.Inspect(options,side,info)` | — |
| 13 | `issue(path,reason,source)` | — |
| 16 | `fn(t,key,path)` | — |
| 26 | `visit(value,path)` | — |

### kernel/entry/boot_preparation.lua

56 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `refusal(reason,detail)` | — |
| 6 | `snapshot(value)` | — |
| 7 | `api.Inspect()` | — |
| 19 | `api.Stop()` | — |
| 26 | `api.Poll()` | — |
| 30 | `api.Prepare()` | — |
| 37 | `beforeClose()` | — |
| 45 | `run(name,expected,nextPhase,approval)` | — |
| 52 | `api.Install()` | — |
| 53 | `api.Start()` | — |
| 54 | `api.Progress()` | — |

### kernel/entry/boot_runtime_entry.lua

41 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `loadPR(path)` | — |
| 6 | `module(path)` | — |
| 9 | `env.require(name)` | — |
| 35 | `publishState(s)` | — |

### kernel/entry/bootstrap_context.lua

70 linhas na edição de referência.

O módulo importa `kernel.entry.native_registration`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `canonical()` | — |
| 14 | `current()` | — |
| 16 | `attempt(fn)` | — |
| 19 | `finish()` | — |
| 24 | `api.Stop()` | — |
| 34 | `api.Poll()` | — |
| 45 | `operation(method,expected,working,nextPhase,...)` | — |
| 60 | `api.Prepare(...)` | — |
| 61 | `api.Install()` | — |
| 62 | `api.Start()` | — |
| 63 | `api.IsCurrent()` | — |
| 64 | `api.Progress()` | — |

### kernel/entry/bootstrap_ingress_ports.lua

10 linhas na edição de referência.

O módulo importa `kernel.entry.ingress_ports`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `native.native.publishExport(name,fn)` | — |

### kernel/entry/client_bootstrap.lua

16 linhas na edição de referência.

O módulo importa `kernel.entry.bootstrap_context`, `kernel.client.locale_context`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `copy(t)` | — |
| 5 | `bind(input,n)` | — |

### kernel/entry/client_central_bundle.lua

17 linhas na edição de referência.

### kernel/entry/client_compatibility_factory.lua

29 linhas na edição de referência.

O módulo importa `kernel.client.qb_compat_backend`, `kernel.compat.qb.client_main`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `current()` | — |
| 16 | `api.Close()` | — |
| 21 | `api.IsCurrent()` | — |
| 22 | `api.Progress()` | — |

### kernel/entry/client_context_control.lua

15 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `current()` | — |
| 9 | `isReady()` | — |

### kernel/entry/client_domain_bundle.lua

20 linhas na edição de referência.

### kernel/entry/client_engine_schema.lua

327 linhas na edição de referência.

### kernel/entry/client_owned_entry.lua

50 linhas na edição de referência.

O módulo importa `kernel.entry.supported_foundation_entry`, `kernel.entry.client_provider_bundle`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `p.profile.loadPR(path,env)` | — |
| 14 | `p.buildProviders(f,services,support)` | — |
| 16 | `f.Close()` | — |
| 32 | `api.Prepare(...)` | — |
| 36 | `api.Stop()` | — |
| 37 | `api.Poll()` | — |
| 38 | `api.Install()` | — |
| 45 | `api.Start()` | — |
| 46 | `api.IsCurrent()` | — |
| 47 | `api.Progress()` | — |

### kernel/entry/client_owned_entry_v2.lua

57 linhas na edição de referência.

O módulo importa `kernel.entry.supported_foundation_entry`, `kernel.entry.client_provider_bundle`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `p.profile.loadPR(path,env)` | — |
| 14 | `p.buildProviders(f,services,support)` | — |
| 16 | `f.Close()` | — |
| 32 | `api.Prepare(...)` | — |
| 36 | `api.Stop()` | — |
| 37 | `api.Poll()` | — |
| 45 | `api.Install()` | — |
| 52 | `api.Start()` | — |
| 53 | `api.IsCurrent()` | — |
| 54 | `api.Progress()` | — |

### kernel/entry/client_owned_entry_v3.lua

57 linhas na edição de referência.

O módulo importa `kernel.entry.supported_foundation_entry`, `kernel.entry.client_provider_bundle`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `p.profile.loadPR(path,env)` | — |
| 14 | `p.buildProviders(f,services,support)` | — |
| 16 | `f.Close()` | — |
| 32 | `api.Prepare(...)` | — |
| 36 | `api.Stop()` | — |
| 37 | `api.Poll()` | — |
| 45 | `api.Install()` | — |
| 52 | `api.Start()` | — |
| 53 | `api.IsCurrent()` | — |
| 54 | `api.Progress()` | — |

### kernel/entry/client_pr_ports.lua

17 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 2 | `copy(t)` | — |

### kernel/entry/client_provider_bundle.lua

43 linhas na edição de referência.

O módulo importa `kernel.entry.client_central_bundle`, `kernel.entry.client_domain_bundle`, `kernel.entry.client_context_control`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `current()` | — |
| 9 | `own(name,scope)` | — |
| 10 | `api.Close()` | — |
| 31 | `domains.domains.World.native.TriggerClientEvent()` | — |
| 36 | `api.IsCurrent()` | — |
| 37 | `api.Progress()` | — |

### kernel/entry/client_supported_entry.lua

38 linhas na edição de referência.

O módulo importa `kernel.entry.supported_foundation_entry`, `kernel.entry.client_provider_bundle`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `p.buildProviders(f,services,support)` | — |
| 10 | `f.Close()` | — |
| 20 | `api.Prepare(...)` | — |
| 24 | `api.Install()` | — |
| 31 | `api.Start()` | — |
| 32 | `api.Stop()` | — |
| 33 | `api.Poll()` | — |
| 34 | `api.IsCurrent()` | — |
| 35 | `api.Progress()` | — |

### kernel/entry/compatibility_library.lua

17 linhas na edição de referência.

### kernel/entry/compatibility_library_contract.lua

10 linhas na edição de referência.

### kernel/entry/compatibility_library_v2.lua

18 linhas na edição de referência.

### kernel/entry/compatibility_library_v3.lua

21 linhas na edição de referência.

O módulo importa `kernel.entry.compatibility_library_contract`.

### kernel/entry/compatibility_physical_ports.lua

34 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 13 | `current()` | — |

### kernel/entry/compatibility_physical_ports_v2.lua

36 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 13 | `current()` | — |

### kernel/entry/compatibility_physical_ports_v3.lua

37 linhas na edição de referência.

O módulo importa `kernel.entry.compatibility_library`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 14 | `current()` | — |

### kernel/entry/compatibility_physical_ports_v4.lua

37 linhas na edição de referência.

O módulo importa `kernel.entry.compatibility_library_v2`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 14 | `current()` | — |

### kernel/entry/compatibility_physical_ports_v5.lua

37 linhas na edição de referência.

O módulo importa `kernel.entry.compatibility_library_v3`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 14 | `current()` | — |

### kernel/entry/consumer_admission_binding.lua

21 linhas na edição de referência.

O módulo importa `kernel.shared.public_registration`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `valid()` | — |
| 7 | `handler(...)` | — |
| 12 | `api.Install()` | — |
| 18 | `api.Close()` | — |
| 19 | `api.Progress()` | — |

### kernel/entry/coordinated_boot_preparation.lua

53 linhas na edição de referência.

O módulo importa `kernel.entry.owned_boot_preparation`, `kernel.entry.activation_actions`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `candidate.ClosePreparedCore()` | — |
| 8 | `candidate.Activate()` | — |
| 36 | `candidate.Start()` | — |
| 41 | `candidate.Stop()` | — |
| 47 | `candidate.Poll()` | — |

### kernel/entry/coordinated_boot_preparation_v2.lua

59 linhas na edição de referência.

O módulo importa `kernel.entry.owned_boot_preparation`, `kernel.entry.activation_actions`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `candidate.ClosePreparedCore()` | — |
| 8 | `candidate.Activate()` | — |
| 36 | `candidate.Start()` | — |
| 41 | `candidate.Stop()` | — |
| 48 | `candidate.Poll()` | — |

### kernel/entry/coordinated_boot_preparation_v3.lua

59 linhas na edição de referência.

O módulo importa `kernel.entry.owned_boot_preparation_v2`, `kernel.entry.activation_actions`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `candidate.ClosePreparedCore()` | — |
| 8 | `candidate.Activate()` | — |
| 36 | `candidate.Start()` | — |
| 41 | `candidate.Stop()` | — |
| 48 | `candidate.Poll()` | — |

### kernel/entry/coordinated_boot_preparation_v4.lua

60 linhas na edição de referência.

O módulo importa `kernel.entry.owned_boot_preparation_v2`, `kernel.entry.activation_actions`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `candidate.ClosePreparedCore()` | — |
| 8 | `candidate.Activate()` | — |
| 36 | `candidate.Start()` | — |
| 41 | `candidate.Stop()` | — |
| 48 | `candidate.Poll()` | — |

### kernel/entry/coordinated_boot_preparation_v5.lua

69 linhas na edição de referência.

O módulo importa `kernel.entry.owned_boot_preparation_v2`, `kernel.entry.activation_actions_v2`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `candidate.ClosePreparedCore()` | — |
| 8 | `candidate.Activate()` | — |
| 36 | `candidate.StartPreparedCore()` | — |
| 44 | `candidate.Start()` | — |
| 50 | `candidate.Stop()` | — |
| 57 | `candidate.Poll()` | — |

### kernel/entry/coordinated_boot_preparation_v6.lua

69 linhas na edição de referência.

O módulo importa `kernel.entry.owned_boot_preparation_v3`, `kernel.entry.activation_actions_v2`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `candidate.ClosePreparedCore()` | — |
| 8 | `candidate.Activate()` | — |
| 36 | `candidate.StartPreparedCore()` | — |
| 44 | `candidate.Start()` | — |
| 50 | `candidate.Stop()` | — |
| 57 | `candidate.Poll()` | — |

### kernel/entry/coordinated_boot_preparation_v7.lua

69 linhas na edição de referência.

O módulo importa `kernel.entry.owned_boot_preparation_v5`, `kernel.entry.activation_actions_v2`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `candidate.ClosePreparedCore()` | — |
| 8 | `candidate.Activate()` | — |
| 36 | `candidate.StartPreparedCore()` | — |
| 44 | `candidate.Start()` | — |
| 50 | `candidate.Stop()` | — |
| 57 | `candidate.Poll()` | — |

### kernel/entry/coordinated_boot_preparation_v8.lua

69 linhas na edição de referência.

O módulo importa `kernel.entry.owned_boot_preparation_v6`, `kernel.entry.activation_actions_v2`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `candidate.ClosePreparedCore()` | — |
| 8 | `candidate.Activate()` | — |
| 36 | `candidate.StartPreparedCore()` | — |
| 44 | `candidate.Start()` | — |
| 50 | `candidate.Stop()` | — |
| 57 | `candidate.Poll()` | — |

### kernel/entry/core_bootstrap_entry.lua

4 linhas na edição de referência.

### kernel/entry/domain_context_ports.lua

38 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 2 | `copy(t)` | — |
| 3 | `branch(root,path)` | — |
| 5 | `api.Server(input,configuration,persistence)` | — |
| 30 | `api.Client(input,configuration)` | — |

### kernel/entry/domain_native_profile.lua

51 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `current()` | — |
| 7 | `finish()` | — |
| 12 | `api.Stop()` | — |
| 16 | `api.Poll()` | — |
| 34 | `run(name,expected,nextPhase,...)` | — |
| 45 | `api.Prepare(...)` | — |
| 46 | `api.Install()` | — |
| 47 | `api.Start()` | — |
| 48 | `api.IsCurrent()` | — |
| 49 | `api.Progress()` | — |

### kernel/entry/engine_context_ports.lua

42 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 2 | `copy(t)` | — |
| 3 | `branch(root,path)` | — |
| 4 | `views(engine,schema)` | — |
| 7 | `native(source,where)` | — |
| 16 | `parts(source,where)` | — |
| 25 | `api.Server(input,engine,schema)` | — |
| 33 | `api.Client(input,engine,schema)` | — |

### kernel/entry/engine_native_profile.lua

48 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `current()` | — |
| 7 | `finish()` | — |
| 11 | `api.Stop()` | — |
| 15 | `api.Poll()` | — |
| 31 | `run(name,expected,nextPhase,...)` | — |
| 42 | `api.Prepare(...)` | — |
| 43 | `api.Install()` | — |
| 44 | `api.Start()` | — |
| 45 | `api.IsCurrent()` | — |
| 46 | `api.Progress()` | — |

### kernel/entry/foundation_boot_input_contract.lua

74 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `api.Inspect(options,side,info)` | — |
| 5 | `issue(path,reason,source)` | — |
| 8 | `at(path)` | — |
| 58 | `visit(value,path)` | — |

### kernel/entry/foundation_boot_preparation.lua

10 linhas na edição de referência.

O módulo importa `kernel.entry.boot_preparation`, `kernel.entry.foundation_boot_input_contract`, `kernel.entry.server_supported_entry`, `kernel.entry.client_supported_entry`.

### kernel/entry/ingress_ports.lua

28 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `copy(t)` | — |
| 5 | `props(value,seen)` | — |
| 13 | `n.AddEventHandler(name,fn)` | — |
| 14 | `n.RegisterCommand(name,fn,restricted)` | — |
| 15 | `n.publishExport(name,fn)` | — |
| 25 | `scoped.Bind(lease,fn)` | — |

### kernel/entry/keybind_context_ports.lua

15 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `copy(t)` | — |
| 9 | `library(old)` | — |

### kernel/entry/keybind_native_profile.lua

54 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `current()` | — |
| 11 | `finish()` | — |
| 13 | `api.Stop()` | — |
| 15 | `api.Poll()` | — |
| 27 | `isCleanupCurrent()` | — |
| 36 | `run(name,expected,nextPhase,...)` | — |
| 48 | `api.Prepare(...)` | — |
| 49 | `api.Install()` | — |
| 50 | `api.Start()` | — |
| 51 | `api.IsCurrent()` | — |
| 52 | `api.Progress()` | — |

### kernel/entry/native_boot_foundation.lua

114 linhas na edição de referência.

O módulo importa `kernel.entry.native_import_cache`, `kernel.entry.native_registration_input`, `kernel.entry.native_seed`, `kernel.entry.native_factory_registry`, `kernel.entry.native_server_base`, `kernel.entry.native_client_base`, `kernel.entry.native_locale_ports`, `kernel.entry.native_engine_inputs`, `kernel.entry.native_context_factories`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 17 | `current()` | — |
| 21 | `own(name,scope)` | — |
| 22 | `removeConvars()` | — |
| 33 | `api.Close()` | — |
| 45 | `api.Poll()` | — |
| 46 | `api.IsCurrent()` | — |
| 47 | `api.Progress()` | — |
| 61 | `environment.AddConvarChangeListener(pattern,callback)` | — |
| 79 | `api.Locale(...)` | — |
| 90 | `api.BindBootstrap(value)` | — |
| 96 | `api.OpenObservers()` | — |

### kernel/entry/native_bootstrap_builder.lua

27 linhas na edição de referência.

O módulo importa `kernel.entry.native_client_context_tree`, `kernel.entry.native_server_context_tree`, `kernel.entry.native_client_central_ports`, `kernel.entry.native_server_central_ports`, `kernel.entry.native_domain_ports`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `copy(t)` | — |

### kernel/entry/native_client_base.lua

20 linhas na edição de referência.

O módulo importa `kernel.shared.main`, `kernel.shared.weapons`, `kernel.shared.locations`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `clone(value)` | — |
| 13 | `live()` | — |
| 17 | `api.IsCurrent()` | — |
| 18 | `api.Close()` | — |

### kernel/entry/native_client_central_ports.lua

27 linhas na edição de referência.

O módulo importa `kernel.shared.jobs`, `kernel.shared.gangs`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `clone(value)` | — |
| 7 | `need(name,kind)` | — |
| 20 | `awaitGroups()` | — |

### kernel/entry/native_client_context_tree.lua

27 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `tablePort(name)` | — |

### kernel/entry/native_client_profile.lua

8 linhas na edição de referência.

O módulo importa `kernel.entry.client_pr_ports`, `kernel.entry.native_profile`.

### kernel/entry/native_context_factories.lua

35 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 13 | `live()` | — |
| 14 | `api.Get(name)` | — |
| 23 | `p.isCurrent()` | — |
| 28 | `api.Describe()` | — |
| 32 | `api.Close()` | — |
| 33 | `api.IsCurrent()` | — |

### kernel/entry/native_context_ports.lua

65 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 2 | `copy(t)` | — |
| 3 | `branch(root,path)` | — |
| 4 | `databaseLibrary(source,db)` | — |
| 10 | `dbFunctions(scope)` | — |
| 20 | `uiLibrary(source,ui)` | — |
| 27 | `api.Server(input,configuration,database)` | — |
| 49 | `api.Client(input,configuration,ui)` | — |

### kernel/entry/native_context_support.lua

93 linhas na edição de referência.

O módulo importa `kernel.entry.native_graph_library`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `copy(t)` | — |
| 9 | `current()` | — |
| 14 | `own(name,scope)` | — |
| 16 | `api.Close()` | — |
| 27 | `factory(name)` | — |
| 34 | `load(path,target)` | — |
| 47 | `api.Open()` | — |
| 53 | `api.Context(control)` | — |
| 57 | `out.isCurrent()` | — |
| 75 | `selected()` | — |
| 79 | `api.MakeLibrary(callback,extensions,fields,required)` | — |
| 85 | `api.IsCurrent()` | — |
| 86 | `api.Progress()` | — |

### kernel/entry/native_context_support_v2.lua

93 linhas na edição de referência.

O módulo importa `kernel.entry.native_graph_library`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `copy(t)` | — |
| 9 | `current()` | — |
| 14 | `own(name,scope)` | — |
| 16 | `api.Close()` | — |
| 27 | `factory(name)` | — |
| 34 | `load(path,target)` | — |
| 47 | `api.Open()` | — |
| 53 | `api.Context(control)` | — |
| 57 | `out.isCurrent()` | — |
| 75 | `selected()` | — |
| 79 | `api.MakeLibrary(callback,extensions,fields,required)` | — |
| 85 | `api.IsCurrent()` | — |
| 86 | `api.Progress()` | — |

### kernel/entry/native_domain_configuration.lua

27 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `valid()` | — |
| 9 | `make(name,...)` | — |

### kernel/entry/native_domain_ports.lua

28 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `copy(t)` | — |

### kernel/entry/native_engine_inputs.lua

27 linhas na edição de referência.

O módulo importa `kernel.entry.server_engine_schema`, `kernel.entry.client_engine_schema`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `api.Select(names)` | — |
| 19 | `api.Describe()` | — |
| 23 | `api.IsCurrent()` | — |
| 24 | `api.Close()` | — |
| 25 | `api.Progress()` | — |

### kernel/entry/native_factory_registry.lua

40 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `valid()` | — |
| 9 | `canonical(name)` | — |
| 15 | `api.Require(name)` | — |
| 36 | `api.IsCurrent()` | — |
| 37 | `api.Close()` | — |
| 38 | `api.Progress()` | — |

### kernel/entry/native_foundation_entry.lua

59 linhas na edição de referência.

O módulo importa `kernel.entry.native_boot_foundation`, `kernel.entry.native_bootstrap_builder`, `kernel.entry.native_foundation_profile`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `current()` | — |
| 11 | `finish()` | — |
| 16 | `api.Stop()` | — |
| 20 | `api.Poll()` | — |
| 25 | `api.Prepare(...)` | — |
| 46 | `run(name,expected,target)` | — |
| 54 | `api.Install()` | — |
| 55 | `api.Start()` | — |
| 56 | `api.IsCurrent()` | — |
| 57 | `api.Progress()` | — |

### kernel/entry/native_foundation_profile.lua

59 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `current()` | — |
| 10 | `finish()` | — |
| 14 | `api.Stop()` | — |
| 18 | `api.Poll()` | — |
| 29 | `p.bootstrap.isCurrent()` | — |
| 39 | `run(name,expected,target,...)` | — |
| 53 | `api.Prepare(...)` | — |
| 54 | `api.Install()` | — |
| 55 | `api.Start()` | — |
| 56 | `api.IsCurrent()` | — |
| 57 | `api.Progress()` | — |

### kernel/entry/native_graph_library.lua

38 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `live()` | — |
| 8 | `guarded(value,seen)` | — |
| 35 | `api.IsCurrent()` | — |
| 36 | `api.Close()` | — |

### kernel/entry/native_graph_ports.lua

32 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 2 | `copy(t)` | — |
| 3 | `branch(root,path)` | — |
| 8 | `api.Server(input,platform)` | — |
| 16 | `api.Client(input,platform,utilities)` | — |
| 21 | `library(source)` | — |
| 31 | `api.DescribeClientNatives()` | — |

### kernel/entry/native_import_cache.lua

45 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `live()` | — |
| 9 | `sample()` | — |
| 31 | `read(fn,...)` | — |
| 38 | `__index(_,key)` | — |
| 39 | `__newindex()` | — |
| 40 | `api.Refresh()` | — |
| 41 | `api.IsCurrent()` | — |
| 42 | `api.Close()` | — |
| 43 | `api.Progress()` | — |

### kernel/entry/native_locale_ports.lua

41 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `live()` | — |
| 7 | `guard(fn)` | — |
| 13 | `key()` | — |
| 37 | `api.IsCurrent()` | — |
| 38 | `api.Close()` | — |
| 39 | `api.Progress()` | — |

### kernel/entry/native_profile.lua

77 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `current()` | — |
| 10 | `attempt(fn)` | — |
| 11 | `finish()` | — |
| 21 | `api.Stop()` | — |
| 30 | `api.Poll()` | — |
| 45 | `remove(...)` | — |
| 55 | `operate(name,expected,nextPhase,...)` | — |
| 70 | `api.Prepare(...)` | — |
| 71 | `api.Install()` | — |
| 72 | `api.Start()` | — |
| 73 | `api.IsCurrent()` | — |
| 74 | `api.Progress()` | — |

### kernel/entry/native_registration.lua

110 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 16 | `valid()` | — |
| 17 | `active()` | — |
| 18 | `invoke(fn,...)` | — |
| 22 | `dispatch(fn,...)` | — |
| 29 | `guard(fn)` | — |
| 30 | `properties(value,seen)` | — |
| 35 | `retire(token)` | — |
| 43 | `complete()` | — |
| 50 | `api.Open()` | — |
| 58 | `api.Close()` | — |
| 62 | `api.Poll()` | — |
| 63 | `api.Progress()` | — |
| 70 | `key(kind,name)` | — |
| 71 | `free(kind,name)` | — |
| 75 | `publish(kind,name,fn,perform,...)` | — |
| 82 | `source()` | — |
| 83 | `markNetwork(name)` | — |
| 84 | `listen(name,fn)` | — |
| 98 | `remove(token)` | — |
| 104 | `publishExport(name,fn)` | — |
| 105 | `nativeCommand(name,fn,restricted)` | — |
| 106 | `prCommand(name,options,fn)` | — |
| 107 | `oxCommand(name,options,fn)` | — |

### kernel/entry/native_registration_input.lua

43 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `live()` | — |
| 8 | `guard(fn)` | — |
| 23 | `bound()` | — |
| 26 | `listen(...)` | — |
| 27 | `remove(...)` | — |
| 28 | `markNetwork(...)` | — |
| 29 | `source()` | — |
| 30 | `api.Bind(value)` | — |
| 36 | `api.IsBound()` | — |
| 37 | `api.IsCurrent()` | — |
| 38 | `api.Close()` | — |

### kernel/entry/native_seed.lua

38 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `current()` | — |
| 9 | `api.Close()` | — |
| 16 | `api.Progress()` | — |
| 31 | `api.Prepare()` | — |
| 36 | `api.IsCurrent()` | — |

### kernel/entry/native_server_base.lua

32 linhas na edição de referência.

O módulo importa `kernel.init`, `kernel.shared.jobs`, `kernel.shared.gangs`, `kernel.shared.weapons`, `kernel.shared.locations`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `clone(value)` | — |
| 16 | `live()` | — |
| 17 | `guard(fn)` | — |
| 29 | `api.IsCurrent()` | — |
| 30 | `api.Close()` | — |

### kernel/entry/native_server_central_ports.lua

31 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `copy(t)` | — |

### kernel/entry/native_server_context_tree.lua

28 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `t(name)` | — |

### kernel/entry/origin_bound_entry.lua

22 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `entry.Stop()` | — |
| 11 | `entry.Poll()` | — |
| 17 | `entry.IsCurrent()` | — |
| 18 | `entry.Progress()` | — |

### kernel/entry/owned_activation_plan.lua

44 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `bind(c)` | — |
| 11 | `structural(c)` | — |
| 34 | `close()` | — |
| 36 | `close()` | — |
| 38 | `close()` | — |
| 40 | `close()` | — |
| 42 | `close()` | — |

### kernel/entry/owned_activation_plan_v2.lua

49 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `bind(c)` | — |
| 11 | `structural(c)` | — |
| 39 | `close()` | — |
| 41 | `close()` | — |
| 43 | `close()` | — |
| 45 | `close()` | — |
| 47 | `close()` | — |

### kernel/entry/owned_activation_plan_v3.lua

52 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `bind(c)` | — |
| 11 | `structural(c)` | — |
| 39 | `close()` | — |
| 41 | `close()` | — |
| 43 | `close()` | — |
| 45 | `close()` | — |
| 50 | `close()` | — |

### kernel/entry/owned_boot_input_contract.lua

62 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `api.Inspect(options,side,info)` | — |
| 5 | `issue(path,reason,source)` | — |
| 8 | `at(path)` | — |
| 46 | `visit(value,path)` | — |

### kernel/entry/owned_boot_input_contract_v2.lua

69 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `api.Inspect(options,side,info)` | — |
| 5 | `issue(path,reason,source)` | — |
| 8 | `at(path)` | — |
| 53 | `visit(value,path)` | — |

### kernel/entry/owned_boot_preparation.lua

20 linhas na edição de referência.

O módulo importa `kernel.entry.boot_preparation`, `kernel.entry.owned_boot_input_contract`, `kernel.entry.server_supported_entry`, `kernel.entry.client_owned_entry`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `createRaw(options)` | — |
| 11 | `createEntry(r,options)` | — |
| 15 | `prepared()` | — |
| 16 | `api.GetPreparedEntry()` | — |
| 17 | `api.GetPreparedRaw()` | — |
| 18 | `api.GetPreparedBarrier()` | — |

### kernel/entry/owned_boot_preparation_v2.lua

20 linhas na edição de referência.

O módulo importa `kernel.entry.boot_preparation`, `kernel.entry.owned_boot_input_contract`, `kernel.entry.server_supported_entry`, `kernel.entry.client_owned_entry_v2`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `createRaw(options)` | — |
| 11 | `createEntry(r,options)` | — |
| 15 | `prepared()` | — |
| 16 | `api.GetPreparedEntry()` | — |
| 17 | `api.GetPreparedRaw()` | — |
| 18 | `api.GetPreparedBarrier()` | — |

### kernel/entry/owned_boot_preparation_v3.lua

38 linhas na edição de referência.

O módulo importa `kernel.entry.boot_preparation`, `kernel.entry.owned_boot_input_contract`, `kernel.entry.server_supported_entry`, `kernel.entry.client_owned_entry_v2`, `kernel.entry.origin_bound_entry`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `createRaw(options)` | — |
| 13 | `createEntry(r,options)` | — |
| 20 | `api.Stop()` | — |
| 22 | `api.Progress()` | — |
| 27 | `api.Poll()` | — |
| 33 | `prepared()` | — |
| 34 | `api.GetPreparedEntry()` | — |
| 35 | `api.GetPreparedRaw()` | — |
| 36 | `api.GetPreparedBarrier()` | — |

### kernel/entry/owned_boot_preparation_v4.lua

38 linhas na edição de referência.

O módulo importa `kernel.entry.boot_preparation`, `kernel.entry.owned_boot_input_contract`, `kernel.entry.server_supported_entry`, `kernel.entry.client_owned_entry_v3`, `kernel.entry.origin_bound_entry`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `createRaw(options)` | — |
| 13 | `createEntry(r,options)` | — |
| 20 | `api.Stop()` | — |
| 22 | `api.Progress()` | — |
| 27 | `api.Poll()` | — |
| 33 | `prepared()` | — |
| 34 | `api.GetPreparedEntry()` | — |
| 35 | `api.GetPreparedRaw()` | — |
| 36 | `api.GetPreparedBarrier()` | — |

### kernel/entry/owned_boot_preparation_v5.lua

38 linhas na edição de referência.

O módulo importa `kernel.entry.boot_preparation`, `kernel.entry.owned_boot_input_contract`, `kernel.entry.server_supported_entry_v2`, `kernel.entry.client_owned_entry_v3`, `kernel.entry.origin_bound_entry`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `createRaw(options)` | — |
| 13 | `createEntry(r,options)` | — |
| 20 | `api.Stop()` | — |
| 22 | `api.Progress()` | — |
| 27 | `api.Poll()` | — |
| 33 | `prepared()` | — |
| 34 | `api.GetPreparedEntry()` | — |
| 35 | `api.GetPreparedRaw()` | — |
| 36 | `api.GetPreparedBarrier()` | — |

### kernel/entry/owned_boot_preparation_v6.lua

39 linhas na edição de referência.

O módulo importa `kernel.entry.boot_preparation`, `kernel.entry.owned_boot_input_contract_v2`, `kernel.entry.server_supported_entry_v2`, `kernel.entry.client_owned_entry_v3`, `kernel.entry.origin_bound_entry`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `createRaw(options)` | — |
| 13 | `createEntry(r,options)` | — |
| 20 | `api.Stop()` | — |
| 22 | `api.Progress()` | — |
| 27 | `api.Poll()` | — |
| 33 | `prepared()` | — |
| 35 | `api.GetPreparedEntry()` | — |
| 36 | `api.GetPreparedRaw()` | — |
| 37 | `api.GetPreparedBarrier()` | — |

### kernel/entry/physical_boot_capture_v2.lua

52 linhas na edição de referência.

O módulo importa `kernel.entry.server_engine_schema`, `kernel.entry.client_engine_schema`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `need(name)` | — |

### kernel/entry/physical_boot_options.lua

42 linhas na edição de referência.

O módulo importa `kernel.entry.server_engine_schema`, `kernel.entry.client_engine_schema`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `need(name)` | — |

### kernel/entry/physical_boot_options_v2.lua

20 linhas na edição de referência.

O módulo importa `kernel.entry.physical_boot_options`.

### kernel/entry/physical_boot_options_v3.lua

20 linhas na edição de referência.

O módulo importa `kernel.entry.physical_boot_options`.

### kernel/entry/physical_boot_options_v4.lua

6 linhas na edição de referência.

O módulo importa `kernel.entry.physical_boot_options_v3`.

### kernel/entry/physical_boot_options_v5.lua

6 linhas na edição de referência.

O módulo importa `kernel.entry.physical_client_capture_v2`.

### kernel/entry/physical_client_capture_v2.lua

20 linhas na edição de referência.

O módulo importa `kernel.entry.physical_boot_capture_v2`.

### kernel/entry/physical_readiness_evidence.lua

40 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `live(g,e,r)` | — |
| 11 | `receipts(e)` | — |

### kernel/entry/progress_context_ports.lua

17 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `copy(t)` | — |
| 8 | `library(old)` | — |

### kernel/entry/progress_fenced_shutdown_profile.lua

58 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `current()` | — |
| 8 | `finish()` | — |
| 13 | `api.Stop()` | — |
| 18 | `api.Poll()` | — |
| 29 | `remove(...)` | — |
| 40 | `run(name,expected,nextPhase,...)` | — |
| 52 | `api.Prepare(...)` | — |
| 53 | `api.Install()` | — |
| 54 | `api.Start()` | — |
| 55 | `api.IsCurrent()` | — |
| 56 | `api.Progress()` | — |

### kernel/entry/progress_native_profile.lua

50 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `current()` | — |
| 8 | `finish()` | — |
| 13 | `api.Stop()` | — |
| 18 | `api.Poll()` | — |
| 28 | `remove(...)` | — |
| 36 | `run(name,expected,nextPhase,...)` | — |
| 44 | `api.Prepare(...)` | — |
| 45 | `api.Install()` | — |
| 46 | `api.Start()` | — |
| 47 | `api.IsCurrent()` | — |
| 48 | `api.Progress()` | — |

### kernel/entry/progress_shutdown_profile.lua

53 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `current()` | — |
| 8 | `finish()` | — |
| 13 | `api.Stop()` | — |
| 18 | `api.Poll()` | — |
| 28 | `remove(...)` | — |
| 39 | `run(name,expected,nextPhase,...)` | — |
| 47 | `api.Prepare(...)` | — |
| 48 | `api.Install()` | — |
| 49 | `api.Start()` | — |
| 50 | `api.IsCurrent()` | — |
| 51 | `api.Progress()` | — |

### kernel/entry/resource_stop_ports.lua

31 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `copy(t)` | — |
| 11 | `native.AddEventHandler(name,handler)` | — |
| 26 | `api.Progress()` | — |

### kernel/entry/server_boot_input_contract.lua

51 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `api.Inspect(options,side,info)` | — |
| 5 | `issue(path,reason,source)` | — |
| 8 | `at(path)` | — |
| 35 | `visit(value,path)` | — |

### kernel/entry/server_boot_preparation.lua

9 linhas na edição de referência.

O módulo importa `kernel.entry.boot_preparation`, `kernel.entry.server_boot_input_contract`, `kernel.entry.server_supported_entry`.

### kernel/entry/server_bootstrap.lua

22 linhas na edição de referência.

O módulo importa `kernel.entry.bootstrap_context`, `kernel.server.runtime_import_context`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `copy(t)` | — |
| 4 | `public(p,n)` | — |
| 8 | `bind(input,n)` | — |

### kernel/entry/server_central_bundle.lua

44 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `localSupport()` | — |
| 9 | `trigger(...)` | — |
| 11 | `part(extra)` | — |
| 28 | `disablePersistence(...)` | — |
| 31 | `chatMessage(target,data)` | — |

### kernel/entry/server_compatibility_factory.lua

29 linhas na edição de referência.

O módulo importa `kernel.server.qb_compat_backend`, `kernel.compat.qb.server_main`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `current()` | — |
| 16 | `api.Close()` | — |
| 21 | `api.IsCurrent()` | — |
| 22 | `api.Progress()` | — |

### kernel/entry/server_context_control.lua

17 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `current()` | — |
| 11 | `isReady()` | — |

### kernel/entry/server_context_control_v2.lua

17 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `current()` | — |
| 11 | `isReady()` | — |

### kernel/entry/server_domain_bundle.lua

31 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `input(extra)` | — |

### kernel/entry/server_engine_schema.lua

101 linhas na edição de referência.

### kernel/entry/server_graph_environment.lua

54 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `current()` | — |
| 8 | `own(s)` | — |
| 9 | `guarded(fn)` | — |
| 10 | `api.Close()` | — |
| 51 | `api.IsCurrent()` | — |
| 52 | `api.Progress()` | — |

### kernel/entry/server_pr_ports.lua

38 linhas na edição de referência.

O módulo importa `kernel.entry.bootstrap_ingress_ports`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 2 | `copy(t)` | — |
| 10 | `adopt(scope)` | — |
| 12 | `view.Open()` | — |
| 16 | `branches.inventoryContext.createInventoryProvider()` | — |
| 17 | `branches.operationsContext.createOperations()` | — |
| 18 | `branches.bankingContext.createBanking()` | — |
| 19 | `branches.vehicleContext.createVehicles()` | — |

### kernel/entry/server_provider_bundle.lua

60 linhas na edição de referência.

O módulo importa `kernel.entry.server_graph_environment`, `kernel.entry.server_central_bundle`, `kernel.entry.server_domain_bundle`, `kernel.entry.server_context_control`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `current()` | — |
| 10 | `own(name,scope)` | — |
| 11 | `api.Close()` | — |
| 27 | `player(src)` | — |
| 53 | `api.IsCurrent()` | — |
| 54 | `api.Progress()` | — |

### kernel/entry/server_provider_bundle_v2.lua

60 linhas na edição de referência.

O módulo importa `kernel.entry.server_graph_environment`, `kernel.entry.server_central_bundle`, `kernel.entry.server_domain_bundle`, `kernel.entry.server_context_control_v2`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `current()` | — |
| 10 | `own(name,scope)` | — |
| 11 | `api.Close()` | — |
| 27 | `player(src)` | — |
| 53 | `api.IsCurrent()` | — |
| 54 | `api.Progress()` | — |

### kernel/entry/server_supported_entry.lua

40 linhas na edição de referência.

O módulo importa `kernel.entry.supported_foundation_entry`, `kernel.entry.server_provider_bundle`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `p.buildProviders(f,services,support)` | — |
| 10 | `f.Close()` | — |
| 20 | `api.Prepare(...)` | — |
| 24 | `api.Install()` | — |
| 33 | `api.Start()` | — |
| 34 | `api.Stop()` | — |
| 35 | `api.Poll()` | — |
| 36 | `api.IsCurrent()` | — |
| 37 | `api.Progress()` | — |

### kernel/entry/server_supported_entry_v2.lua

40 linhas na edição de referência.

O módulo importa `kernel.entry.supported_foundation_entry_v2`, `kernel.entry.server_provider_bundle_v2`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `p.buildProviders(f,services,support)` | — |
| 10 | `f.Close()` | — |
| 20 | `api.Prepare(...)` | — |
| 24 | `api.Install()` | — |
| 33 | `api.Start()` | — |
| 34 | `api.Stop()` | — |
| 35 | `api.Poll()` | — |
| 36 | `api.IsCurrent()` | — |
| 37 | `api.Progress()` | — |

### kernel/entry/supported_foundation_entry.lua

43 linhas na edição de referência.

O módulo importa `kernel.entry.native_foundation_entry`, `kernel.entry.native_context_support`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `copy(t)` | — |
| 8 | `input.buildProviders(foundation,services)` | — |
| 11 | `foundation.Close()` | — |
| 25 | `api.Prepare(...)` | — |
| 30 | `api.Install()` | — |
| 36 | `api.Start()` | — |
| 37 | `api.Stop()` | — |
| 38 | `api.Poll()` | — |
| 39 | `api.IsCurrent()` | — |
| 40 | `api.Progress()` | — |

### kernel/entry/supported_foundation_entry_v2.lua

43 linhas na edição de referência.

O módulo importa `kernel.entry.native_foundation_entry`, `kernel.entry.native_context_support_v2`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `copy(t)` | — |
| 8 | `input.buildProviders(foundation,services)` | — |
| 11 | `foundation.Close()` | — |
| 25 | `api.Prepare(...)` | — |
| 30 | `api.Install()` | — |
| 36 | `api.Start()` | — |
| 37 | `api.Stop()` | — |
| 38 | `api.Poll()` | — |
| 39 | `api.IsCurrent()` | — |
| 40 | `api.Progress()` | — |

### kernel/imports/consumer_context.lua

60 linhas na edição de referência.

O módulo importa `kernel.imports.legacy_registry`, `kernel.modules.playerdata`, `kernel.shared.event_registration`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `current()` | — |
| 14 | `check()` | — |
| 15 | `tracked(fn,...)` | — |
| 19 | `importPlayerData()` | — |
| 32 | `listen(...)` | — |
| 33 | `markNetwork(...)` | — |
| 37 | `api.Has(name)` | — |
| 38 | `api.Require(name)` | — |
| 47 | `api.IsCurrent()` | — |
| 48 | `api.Close()` | — |
| 53 | `api.Progress()` | — |

### kernel/imports/consumer_delivery.lua

68 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 17 | `current()` | — |
| 18 | `check()` | — |
| 19 | `tracked(fn,...)` | — |
| 23 | `execute(path)` | — |
| 28 | `requirePrivate(name)` | — |
| 34 | `api.Describe()` | — |
| 39 | `api.Prepare()` | — |
| 52 | `api.Install()` | — |
| 56 | `api.ExecuteEntry(name)` | — |
| 61 | `api.Close()` | — |
| 62 | `api.Progress()` | — |

### kernel/imports/entries/lib.lua

2 linhas na edição de referência.

### kernel/imports/entries/locale.lua

2 linhas na edição de referência.

### kernel/imports/entries/playerdata.lua

2 linhas na edição de referência.

### kernel/imports/entries/utils.lua

2 linhas na edição de referência.

### kernel/imports/legacy_registry.lua

77 linhas na edição de referência.

O módulo importa `kernel.modules.lib`, `kernel.modules.utils`, `kernel.shared.locale`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `copy(t)` | — |
| 14 | `current()` | — |
| 15 | `check()` | — |
| 16 | `guarded(fn)` | — |
| 21 | `wrapTree(value)` | — |
| 27 | `api.OwnField(object,key,value)` | — |
| 31 | `lib()` | — |
| 37 | `utils()` | — |
| 43 | `execute(kind)` | — |
| 61 | `api.Require(name)` | — |
| 67 | `api.Has(name)` | — |
| 68 | `api.IsCurrent()` | — |
| 69 | `api.Close()` | — |
| 75 | `api.Progress()` | — |

### kernel/imports/require_binding.lua

56 linhas na edição de referência.

O módulo importa `kernel.imports.consumer_context`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 14 | `current()` | — |
| 17 | `invoke(module)` | — |
| 22 | `searcher(name)` | — |
| 26 | `api.Describe()` | — |
| 29 | `api.Install()` | — |
| 40 | `api.ExecuteManifest(path)` | — |
| 43 | `api.Close()` | — |
| 48 | `api.Progress()` | — |

### kernel/pr_integration/activation_namespace.lua

46 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `key(kind,name)` | — |
| 7 | `live()` | — |
| 8 | `api.Available(kind,name)` | — |
| 14 | `publish(kind,name,fn,provider,...)` | — |
| 23 | `command(name,properties,fn,provider,...)` | — |
| 37 | `publishExport(name,fn)` | — |
| 38 | `prCommand(name,properties,fn,...)` | — |
| 39 | `oxCommand(name,properties,fn,...)` | — |
| 40 | `api.Close()` | — |
| 41 | `api.Progress()` | — |

### kernel/pr_integration/activation_profile.lua

32 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 23 | `api.Get(name,side)` | — |
| 28 | `api.Consumers(side)` | — |

### kernel/pr_integration/activation_remote_control.lua

62 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `current(cleanup)` | — |
| 11 | `call(op)` | — |
| 15 | `progress()` | — |
| 22 | `describe()` | — |
| 28 | `api.Describe()` | — |
| 29 | `api.Close()` | — |
| 36 | `api.Progress()` | — |
| 41 | `action(name,from,active,to)` | — |
| 59 | `api.Prepare()` | — |
| 60 | `api.Attach()` | — |

### kernel/pr_integration/callback_owner.lua

122 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `valid()` | — |
| 12 | `track(fn,...)` | — |
| 16 | `remove(token)` | — |
| 26 | `env.AddEventHandler(name,fn)` | — |
| 31 | `env.RegisterNetEvent(name,fn)` | — |
| 39 | `scoped.IsReady()` | — |
| 43 | `scoped.CaptureRegister(name,handler)` | — |
| 50 | `scoped.Reserve(name)` | — |
| 53 | `scoped.Bind(lease,fn)` | — |
| 57 | `scoped.Release(lease)` | — |
| 64 | `localPr.load(path)` | — |
| 77 | `publish(target,source)` | — |
| 85 | `api.Open()` | — |
| 105 | `api.Progress()` | — |
| 112 | `api.Close()` | — |

### kernel/pr_integration/consumer_admission_factory.lua

51 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `valid()` | — |
| 12 | `snapshot(name)` | — |
| 19 | `tracked(fn,...)` | — |
| 23 | `api.ObservePrepared()` | — |
| 33 | `api.Handle(epoch,instance,claim)` | — |
| 42 | `api.IsAllowed(caller,mode)` | — |
| 48 | `api.Close()` | — |
| 49 | `api.Progress()` | — |

### kernel/pr_integration/core_activation_runtime.lua

94 linhas na edição de referência.

O arquivo declara `ForgeRuntimeStatus`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `current()` | — |
| 10 | `fail(reason)` | — |
| 25 | `declarations()` | — |
| 40 | `api.Status()` | — |
| 46 | `api.Run()` | — |
| 82 | `api.Close()` | — |
| 91 | `api.Poll()` | — |
| 92 | `api.Progress()` | — |

### kernel/pr_integration/core_bootstrap.lua

23 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `chunk(path)` | — |

### kernel/pr_integration/core_runtime_configuration.lua

113 linhas na edição de referência.

O módulo importa `@pr_bridge/bridge/addCommand/`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `current()` | — |
| 8 | `module(path)` | — |
| 9 | `library()` | — |
| 14 | `commandCurrent()` | — |
| 15 | `command(name,properties,fn)` | — |
| 36 | `env.SetTimeout(delay,callback)` | — |
| 39 | `env.AddEventHandler(event,callback)` | — |
| 50 | `exclusive()` | — |
| 53 | `available(kind,name)` | — |
| 64 | `publishExport(name,fn)` | — |
| 70 | `inventoryProbe()` | — |
| 74 | `rawReady()` | — |
| 91 | `registration.available(kind,name)` | — |
| 98 | `onError(problem)` | — |
| 100 | `api.IsCurrent()` | — |
| 101 | `api.Ready()` | — |
| 102 | `api.Close()` | — |
| 110 | `api.Progress()` | — |

### kernel/pr_integration/core_services_factory.lua

60 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `current()` | — |
| 10 | `module(path)` | — |
| 11 | `adopt(name,child)` | — |
| 20 | `api.Prepare()` | — |
| 39 | `api.Open()` | — |
| 46 | `api.Close()` | — |
| 54 | `api.Progress()` | — |

### kernel/pr_integration/operational_effect_proofs.lua

78 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `module(path)` | — |
| 10 | `remote(resource,method)` | — |
| 14 | `serverCommitted()` | — |
| 21 | `owner(g)` | — |
| 23 | `proofs.decisions(g)` | — |
| 27 | `proofs.environment(g,graph,raw,entry)` | — |
| 35 | `proofs.oxHooks(g,graph,raw)` | — |
| 42 | `proofs.catalogs(g,graph,raw)` | — |
| 65 | `proofs.banking(g,graph,raw)` | — |
| 71 | `proofs.keys(g,graph,raw)` | — |

### kernel/pr_integration/operational_profile.lua

39 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 25 | `profile.Consumers(which)` | — |

### kernel/pr_integration/operational_profile_data.lua

2 linhas na edição de referência.

### kernel/pr_integration/posture_runtime.lua

105 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `copy(value)` | — |
| 14 | `live()` | — |
| 26 | `loadModule(path)` | — |
| 29 | `env.AddEventHandler(name, fn)` | — |
| 35 | `env.RegisterNetEvent(name, fn)` | — |
| 39 | `env.Wait(ms)` | — |
| 44 | `env.CreateThread(fn)` | — |
| 51 | `env.SetTimeout(ms, fn)` | — |
| 52 | `env.exports(name, fn)` | — |
| 55 | `api.Start()` | — |
| 75 | `lib.addKeybind(data)` | — |
| 78 | `data.onPressed(...)` | — |
| 82 | `lib.addCommand(name, options, fn)` | — |
| 94 | `api.Close()` | — |

### kernel/pr_integration/raw_core_factory.lua

81 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `pathOf(path)` | — |
| 28 | `current()` | — |
| 54 | `localPr.load(path,environment,optional)` | — |
| 59 | `api.Prepare()` | — |
| 73 | `api.Close()` | — |
| 79 | `api.Progress()` | — |

### kernel/pr_integration/raw_entry.lua

41 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `current()` | — |
| 8 | `module(path,environment)` | — |
| 14 | `api.Prepare()` | — |
| 23 | `api.Close()` | — |
| 31 | `api.Progress()` | — |

### kernel/pr_integration/visual_config_delivery.lua

72 linhas na edição de referência.

O arquivo declara `pr_bridge:ui:configCommitted`, `pr_bridge:ui:ready`, `onClientResourceStart`, `onClientResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `listen(name, fn, network)` | — |
| 14 | `receive(record)` | — |
| 20 | `request()` | — |
| 33 | `api.Start()` | — |
| 62 | `api.Close()` | — |
