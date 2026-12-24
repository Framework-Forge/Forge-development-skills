# Cliente — apresentação e sessão

[Voltar ao mapa](../09-mapa-de-fontes.md)

### kernel/client/access_core.lua

29 linhas na edição de referência.

O módulo importa `kernel.client.access_runtime`, `kernel.client.menu.whitelist`, `kernel.client.menu.afk`.

### kernel/client/access_runtime.lua

529 linhas na edição de referência.

O arquivo declara `QBCore:Client:OnPlayerLoaded`, `QBCore:Client:OnPlayerUnload`, `qbx_core:client:playerLoggedOut`, `forge-core:session:changed`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `listen(name,handler,network)` | — |
| 8 | `network(name,handler)` | — |
| 9 | `describeCallback(name,handler)` | — |
| 10 | `describeThread(handler)` | — |
| 52 | `t(key, params)` | — |
| 56 | `notify(data)` | — |
| 67 | `awaitServer(callbackName, ...)` | — |
| 75 | `fetchWhitelistConfig()` | — |
| 82 | `isPlayerLoggedIn()` | — |
| 86 | `isCharacterCreationActive()` | — |
| 96 | `alertDialog(data)` | — |
| 102 | `inputDialog(title, rows)` | — |
| 108 | `coords3(coords)` | — |
| 113 | `heading(coords)` | — |
| 118 | `teleport(coords)` | — |
| 129 | `clearExamTarget()` | — |
| 137 | `clearExamBlip()` | — |
| 145 | `interactionMode(config)` | — |
| 155 | `setupExamBlip(config)` | — |
| 172 | `setupExamTarget(config)` | — |
| 190 | `canInteract()` | — |
| 193 | `onSelect()` | — |
| 201 | `shuffle(list)` | — |
| 216 | `isInsideZone(config)` | — |
| 227 | `drawText3d(coords, text)` | — |
| 238 | `submitPreExam(config)` | — |
| 270 | `askQuestion(question)` | — |
| 280 | `finishWhitelist()` | — |
| 285 | `stopWhitelist()` | — |
| 292 | `beginExam()` | — |
| 357 | `startWhitelist(config, forceTeleport)` | — |
| 409 | `checkWhitelist()` | — |

### kernel/client/assembly_core.lua

84 linhas na edição de referência.

O módulo importa `kernel.shared.functions`, `kernel.helpers`, `kernel.client.session_core`, `kernel.client.legacy_core`, `kernel.client.runtime_core`, `kernel.client.character_core`, `kernel.client.inventory.consumption_core`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `copy(value)` | — |
| 30 | `own(target,key,value)` | — |
| 47 | `stage(name,value)` | — |
| 60 | `collect(owner,module)` | — |
| 74 | `api.IsCanonical()` | — |

### kernel/client/automedic/automedic_core.lua

58 linhas na edição de referência.

O módulo importa `kernel.client.automedic.runtime`, `kernel.client.automedic.hospital`, `kernel.client.menu.automedic`, `kernel.client.forge_session`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 17 | `getAuthenticated()` | — |
| 22 | `statusHandler(name)` | — |
| 27 | `GetPlayerData()` | — |
| 30 | `IsAuthenticated()` | — |
| 31 | `IsPlayerDead()` | — |
| 49 | `api.Initialize()` | — |

### kernel/client/automedic/hospital.lua

156 linhas na edição de referência.

O arquivo declara `forge-core:session:changed`, `onResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `listen(name,handler,network)` | — |
| 6 | `network(name,handler)` | — |
| 7 | `thread(handler)` | — |
| 8 | `describeExport(name,handler)` | — |
| 11 | `describeKeybind(data)` | — |
| 39 | `t(key)` | — |
| 40 | `requestAnimation(dict)` | — |
| 46 | `current(generation)` | — |
| 49 | `Hospital.isRecovering()` | — |
| 50 | `Hospital.clear(release)` | — |
| 65 | `Hospital.recover(payload, applyHealth)` | — |
| 113 | `Hospital.leave()` | — |
| 145 | `api.Initialize()` | — |

### kernel/client/automedic/runtime.lua

818 linhas na edição de referência.

O arquivo declara `useBandage`, `qbx_core:client:onSetMetaData`, `QBCore:Player:SetPlayerData`, `hospital:client:Revive`, `playerSpawned`, `onResourceStop`, `forge-core:session:changed`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `listen(name,handler,network)` | — |
| 6 | `network(name,handler)` | — |
| 7 | `thread(handler)` | — |
| 8 | `describeExport(name,handler)` | — |
| 119 | `awaitServer(name, ...)` | — |
| 126 | `notify(description, kind)` | — |
| 137 | `isNativeDead()` | — |
| 142 | `isDead()` | — |
| 150 | `hasBleeding(value)` | — |
| 159 | `classify(info)` | — |
| 176 | `cleanupNpc()` | — |
| 199 | `formatTime(seconds)` | — |
| 204 | `currentTime()` | — |
| 208 | `hideStatus()` | — |
| 216 | `showStatus(text, icon)` | — |
| 229 | `requestModel(model)` | — |
| 237 | `requestAnimation(dict, timeoutMs)` | — |
| 244 | `findSpawn(origin)` | — |
| 258 | `cancelTreatment(reason)` | — |
| 264 | `hospitalFallback(reason)` | — |
| 286 | `getTreatmentPosition(medic, playerPed)` | — |
| 304 | `preparePatientForTreatment(playerPed)` | — |
| 334 | `playCrowdControlGesture(medic, playerPed)` | — |
| 355 | `alignMedicForTreatment(medic, playerPed)` | — |
| 384 | `performTreatment()` | — |
| 459 | `dispatchMedic()` | — |
| 540 | `refreshStatus()` | — |
| 591 | `resetDeathState()` | — |
| 600 | `markRevived()` | — |
| 606 | `reportDeath()` | — |
| 627 | `playWakeupAnimation(ped)` | — |
| 678 | `applyReviveHealth(ped)` | — |

### kernel/client/billboards.lua

410 linhas na edição de referência.

O arquivo declara `onResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `describeThread(fn)` | — |
| 7 | `subscribe(key,fn)` | — |
| 8 | `listen(name,fn)` | — |
| 39 | `t(key, params)` | — |
| 43 | `vec3(value)` | — |
| 49 | `serialVector(value)` | — |
| 58 | `boolValue(value, fallback)` | — |
| 66 | `textureNames(id)` | — |
| 70 | `normalFromVertices(topLeft, topRight, bottomLeft)` | — |
| 85 | `offsetVertices(vertices, offset)` | — |
| 95 | `destroyDui(id)` | — |
| 103 | `ensureDui(billboard)` | — |
| 136 | `drawBillboard(billboard)` | — |
| 167 | `applyPayload(payload)` | — |
| 194 | `Billboards.applyPayload(payload)` | — |
| 198 | `Billboards.setBillboardEnabled(id, enabled)` | — |
| 212 | `setText(text)` | — |
| 218 | `hideText()` | — |
| 222 | `raycastPoint(label, previous)` | — |
| 269 | `Billboards.captureVertices()` | — |
| 302 | `tuneText(offset)` | — |
| 308 | `Billboards.fineTuneOffset(billboard)` | — |

### kernel/client/billboards_core.lua

23 linhas na edição de referência.

O módulo importa `kernel.client.billboards`, `kernel.client.menu.billboards`.

### kernel/client/bridge_cache.lua

130 linhas na edição de referência.

O arquivo declara `PublishClientContext`, `RefreshClientContext`, `qbx_core:client:statusChanged`, `onClientResourceStart`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name, handler, network)` | — |
| 9 | `describeExport(name, handler)` | — |
| 10 | `thread(handler)` | — |
| 11 | `callback(name, handler)` | — |
| 12 | `network(name, handler)` | — |
| 33 | `Producer.context(values, reason)` | — |
| 39 | `Producer.refreshContext(reason)` | — |
| 52 | `Producer.player(data, reason)` | — |
| 82 | `Producer.status(status, changes)` | — |
| 97 | `Producer.session(isLoaded, ending)` | — |
| 121 | `api.Initialize()` | — |

### kernel/client/callback_registration.lua

24 linhas na edição de referência.

O módulo importa `kernel.shared.callback_registration`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `resolve(path)` | — |
| 18 | `canonical()` | — |

### kernel/client/character.lua

539 linhas na edição de referência.

O arquivo declara `qbx_core:client:spawnNoApartments`, `qbx_core:client:playerLoggedOut`, `onResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `api.Initialize()` | — |
| 24 | `listen(name, handler, networked)` | — |
| 27 | `network(name, handler)` | — |
| 28 | `thread(handler)` | — |
| 47 | `characterDialog(slotSettings)` | — |
| 120 | `checkStrings(dialog, input)` | — |
| 137 | `capString(str)` | — |
| 143 | `openFirstCharacterAppearance()` | — |
| 152 | `spawnDefault()` | — |
| 180 | `spawnLastLocation()` | — |
| 214 | `createCharacter(cid, slotSettings)` | — |
| 279 | `chooseCharacter()` | — |
| 378 | `onSelect()` | — |
| 406 | `onSelect()` | — |
| 431 | `onSelect()` | — |
| 516 | `api.Initialize()` | — |
| 528 | `api.GetFallbackLocation()` | — |

### kernel/client/character_core.lua

37 linhas na edição de referência.

O módulo importa `kernel.client.character`, `kernel.client.character_renderer_core`, `kernel.data.nationalities`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 21 | `fallbackLocation()` | — |
| 22 | `getPreviewPedData(citizenId)` | — |

### kernel/client/character_renderer.lua

352 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 15 | `configuredPreviewLocations(payload)` | — |
| 122 | `clearConfiguredPreviews()` | — |
| 131 | `previewCameraTargetPosition(location)` | — |
| 138 | `previewCameraPosition(location)` | — |
| 150 | `configuredOverview()` | — |
| 161 | `transitionPreviewCamera(location)` | — |
| 185 | `showConfiguredOverview()` | — |
| 190 | `setupPreviewCam(location)` | — |
| 218 | `destroyPreviewCam()` | — |
| 235 | `randomPed()` | — |
| 245 | `previewPed(citizenId)` | — |
| 260 | `playSlotPreviewAnimation(ped, location)` | — |
| 271 | `createSlotPreviewPed(character, location)` | — |
| 306 | `buildConfiguredPreviews(charactersBySlot, amount, locations)` | — |
| 327 | `focusConfiguredPreview(slot)` | — |
| 349 | `IsConfigured()` | — |

### kernel/client/character_renderer_core.lua

17 linhas na edição de referência.

O módulo importa `kernel.client.character_renderer`.

### kernel/client/configuration_context.lua

120 linhas na edição de referência.

O módulo importa `kernel.config.client`, `kernel.client.media_context`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `copy(t)` | — |
| 12 | `current()` | — |
| 28 | `ref(owner,key)` | — |
| 34 | `p.createMedia(bindings)` | — |
| 35 | `m.isCurrent()` | — |
| 38 | `media.Progress()` | — |
| 44 | `finish(...)` | — |
| 49 | `cleanup(fn,...)` | — |
| 53 | `guard(fn)` | — |
| 56 | `properties(value,seen)` | — |
| 62 | `s.events.listen(name,fn)` | — |
| 71 | `v.Bind(lease,fn)` | — |
| 74 | `pub.publishExport(name,fn)` | — |
| 80 | `s.input.addBag(key,filter,fn)` | — |
| 88 | `run(fn,target)` | — |
| 94 | `api.Install()` | — |
| 99 | `api.Start()` | — |
| 103 | `api.Stop()` | — |
| 108 | `api.Poll()` | — |
| 114 | `api.IsCurrent()` | — |
| 115 | `api.GetPhase()` | — |
| 116 | `api.Progress()` | — |

### kernel/client/delivery_context.lua

109 linhas na edição de referência.

O módulo importa `kernel.client.configuration_context`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `copy(t)` | — |
| 8 | `current()` | — |
| 23 | `ref(owner,key)` | — |
| 31 | `m.createMedia(bindings)` | — |
| 32 | `b.isCurrent()` | — |
| 36 | `p.createConfiguration(bindings)` | — |
| 39 | `scope.Progress()` | — |
| 44 | `finish(...)` | — |
| 47 | `cleanup(fn,...)` | — |
| 51 | `guard(fn)` | — |
| 52 | `properties(value,seen)` | — |
| 58 | `s.events.listen(name,fn)` | — |
| 66 | `v.Bind(lease,fn)` | — |
| 69 | `pub.publishExport(name,fn)` | — |
| 79 | `run(fn,target)` | — |
| 85 | `api.Install()` | — |
| 89 | `api.Start()` | — |
| 93 | `api.Stop()` | — |
| 98 | `api.Poll()` | — |
| 104 | `api.IsCurrent()` | — |
| 105 | `api.Progress()` | — |

### kernel/client/density.lua

123 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `describeThread(handler)` | — |
| 22 | `currentSettings()` | — |
| 28 | `densityValue(settings, key)` | — |
| 35 | `applyDispatch(settings)` | — |
| 43 | `applyBudgets(settings)` | — |
| 50 | `applyGeneratorAreas(settings)` | — |
| 70 | `applyBlacklist(settings)` | — |
| 89 | `applyLongIntervalSettings(settings)` | — |

### kernel/client/discord.lua

47 linhas na edição de referência.

O arquivo declara `qbx_core:client:globalState:PlayerCount`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `listen(name, handler, network)` | — |
| 12 | `network(name, handler)` | — |
| 13 | `callback(name, handler)` | — |
| 14 | `thread(handler)` | — |
| 15 | `describeExport(name, handler)` | — |
| 20 | `api.Initialize()` | — |
| 32 | `api.Initialize()` | — |

### kernel/client/domain_assembly.lua

108 linhas na edição de referência.

O módulo importa `kernel.client.job.job_core`, `kernel.client.job.zones_core`, `kernel.client.menu.administration_core`, `kernel.client.menu.work_core`, `kernel.client.menu.multijob_core`, `kernel.client.menu.staff_core`, `kernel.client.skill.skill_core`, `kernel.client.menu.skills_core`, `kernel.client.automedic.automedic_core`, `kernel.client.access_core`, `kernel.client.menu.server_settings_core`, `kernel.client.world_core`, `kernel.client.menu.vehicles_core`, `kernel.client.vinewood_core`, `kernel.client.objects_core`, `kernel.client.npcs_core`, `kernel.client.spotlights_core`, `kernel.client.billboards_core`, `kernel.client.stores_core`, `kernel.client.farms_core`, `kernel.client.starterpack_core`, `kernel.client.menu.player_admin_core`, `kernel.client.menu.character_admin_core`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 32 | `copy(t)` | — |
| 52 | `canonical()` | — |
| 63 | `parent(...)` | — |
| 68 | `bind(name,ctor,direct)` | — |
| 93 | `collect(owner,list)` | — |

### kernel/client/event_registration.lua

26 linhas na edição de referência.

O módulo importa `kernel.shared.event_registration`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `resolve(path)` | — |
| 7 | `include(path)` | — |
| 20 | `canonical()` | — |

### kernel/client/events.lua

309 linhas na edição de referência.

O arquivo declara `QBCore:Client:OnPlayerLoaded`, `QBCore:Player:SetPlayerData`, `qbx_core:client:globalState:PVPEnabled`, `qbx_core:client:globalState:MaxPlayers`, `QBCore:Command:TeleportToPlayer`, `QBCore:Command:TeleportToCoords`, `QBCore:Command:GoToMarker`, `qbx_core:client:getVehiclesInRadius`, `QBCore:Notify`, `qbx_core:client:me`, `QBCore:Client:OnSharedUpdate`, `QBCore:Client:OnSharedRemove`, `QBCore:Client:OnSharedUpdateMultiple`, `qbx_core:client:setVehicleProperties`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `listen(name, handler, network)` | — |
| 12 | `network(name, handler)` | — |
| 13 | `callback(name, handler)` | — |
| 14 | `thread(handler)` | — |
| 15 | `describeExport(name, handler)` | — |
| 21 | `entityState(key, handler)` | — |
| 24 | `applyPvp(enabled)` | — |

### kernel/client/farms.lua

492 linhas na edição de referência.

O arquivo declara `QBCore:Client:OnJobUpdate`, `QBCore:Client:OnGangUpdate`, `onResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `describeThread(fn)` | — |
| 6 | `listen(name,handler,net)` | — |
| 7 | `network(name,handler)` | — |
| 8 | `subscribe(key,handler)` | — |
| 46 | `t(key, params)` | — |
| 50 | `notify(data)` | — |
| 60 | `coordsVector(coords)` | — |
| 69 | `clearZones()` | — |
| 78 | `clearBlips()` | — |
| 85 | `clearRouteZones()` | — |
| 94 | `getPlayerData()` | — |
| 102 | `gradeLevel(group)` | — |
| 108 | `canAccess(farm)` | — |
| 117 | `itemLabel(itemName)` | — |
| 125 | `findFarm(farmId)` | — |
| 132 | `findItem(farm, itemId)` | — |
| 138 | `createRouteBlip(coords, label)` | — |
| 151 | `pickNextPoint()` | — |
| 186 | `stopFarm()` | — |
| 198 | `animationConfig(animation)` | — |
| 220 | `doFarmProgress(duration, label, animation)` | — |
| 263 | `routeLimitReached(active)` | — |
| 268 | `canUsePoint(pointIndex)` | — |
| 275 | `collectPoint(pointIndex)` | — |
| 335 | `addPointTargets(farm, item)` | — |
| 350 | `canInteract()` | — |
| 353 | `onSelect()` | — |
| 364 | `startFarm(farm, item)` | — |
| 386 | `openFarmMenu(farm)` | — |
| 396 | `onSelect()` | — |
| 420 | `addStartZone(farm)` | — |
| 438 | `onSelect()` | — |
| 448 | `Farms.refresh(payload)` | — |

### kernel/client/farms_core.lua

30 linhas na edição de referência.

O módulo importa `kernel.client.farms`, `kernel.client.menu.farms`.

### kernel/client/forge_session.lua

66 linhas na edição de referência.

O arquivo declara `pr_bridge:client:OnPlayerLoaded`, `pr_bridge:client:OnPlayerUnloaded`, `qbx_core:client:cacheChanged`, `pr_bridge:client:OnInventoryChanged`, `QBCore:Client:OnJobUpdate`, `QBCore:Client:OnGangUpdate`, `QBCore:Client:SetDuty`, `onResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name,handler,network)` | — |
| 7 | `network(name,handler)` | — |
| 8 | `copy(value)` | — |
| 12 | `playerData(src)` | — |
| 15 | `Session.isLoaded(src)` | — |
| 19 | `Session.character(src)` | — |
| 23 | `Session.refresh()` | — |
| 37 | `Session.group(kind)` | — |
| 46 | `deferRefresh()` | — |
| 59 | `api.Initialize()` | — |

### kernel/client/functions.lua

78 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 19 | `Notify(text, notifyType, duration, subTitle, notifyPosition, notifyStyle, notifyIcon, notifyIconColor)` | — |
| 48 | `GetPlayerData()` | — |
| 56 | `HasPrimaryGroup(filter)` | — |
| 64 | `HasGroup(filter)` | — |
| 71 | `GetGroups()` | — |

### kernel/client/groups.lua

60 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `GetJobs()` | — |
| 17 | `GetGangs()` | — |
| 25 | `GetJob(name)` | — |
| 33 | `GetGang(name)` | — |
| 48 | `api.Initialize()` | — |

### kernel/client/initialization_sequence.lua

37 linhas na edição de referência.

O módulo importa `kernel.shared.initialization_sequence`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `resolve(path)` | — |
| 9 | `remember(path)` | — |
| 26 | `canonical()` | — |
| 31 | `preflight()` | — |

### kernel/client/inventory/consumables.lua

358 linhas na edição de referência.

O arquivo declara `forge-core:client:inventory:useInteraction`, `onResourceStop`, `forge-core:client:inventory:applyInteractionEffects`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name, handler)` | — |
| 7 | `network(name, handler)` | — |
| 8 | `callback(name, handler)` | — |
| 9 | `thread(handler)` | — |
| 10 | `keybind(data)` | — |
| 49 | `normalizeProps(props)` | — |
| 64 | `resolveInteraction(interaction)` | — |
| 81 | `removePersistentProps(props)` | — |
| 92 | `stopPersistentInteraction()` | — |
| 104 | `playPersistentAnimation(state)` | — |
| 123 | `createPersistentProps(ped, props)` | — |
| 164 | `togglePersistentInteraction(itemName, interaction)` | — |
| 232 | `onPressed()` | — |
| 262 | `clamp(value, minimum, maximum)` | — |
| 266 | `stopEffectVisuals()` | — |
| 272 | `startSpecialEffect(effect, durationMs, strength)` | — |

### kernel/client/inventory/consumption_core.lua

17 linhas na edição de referência.

O módulo importa `kernel.client.inventory.consumables`.

### kernel/client/job/bootstrap.lua

35 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `thread(handler)` | — |
| 8 | `debug(level, message)` | — |

### kernel/client/job/business.lua

485 linhas na edição de referência.

O arquivo declara `QBCore:Player:SetPlayerData`, `QBCore:Client:OnJobUpdate`, `QBCore:Client:OnGangUpdate`, `esx:setJob`, `onResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `listen(name,handler,remote)` | — |
| 9 | `network(name,handler)` | — |
| 18 | `boolValue(value)` | — |
| 25 | `t(key, params)` | — |
| 29 | `normalizeId(value)` | — |
| 36 | `coordsVector(coords)` | — |
| 43 | `getPlayerData()` | — |
| 52 | `playerGroup(data, groupType)` | — |
| 56 | `gradeLevel(group)` | — |
| 62 | `accessSignature()` | — |
| 69 | `canUseGroup(groupType, groupName, minGrade)` | — |
| 78 | `notify(data)` | — |
| 89 | `awaitServer(callbackName, ...)` | — |
| 94 | `showContext(context)` | — |
| 101 | `inputDialog(title, rows, options)` | — |
| 106 | `clearZones()` | — |
| 116 | `addZone(data)` | — |
| 130 | `shopId(groupType, groupName, stationId, point)` | — |
| 136 | `openShopSupply(groupType, group, station, shop)` | — |
| 189 | `lockpickDifficulty(config)` | — |
| 196 | `runLockpick(config)` | — |
| 203 | `openRegister(groupType, group, station, register)` | — |
| 222 | `onSelect()` | — |
| 236 | `onSelect()` | — |
| 254 | `onSelect()` | — |
| 278 | `openApplication(groupType, group, station, application)` | — |
| 309 | `openBoss(groupType, group)` | — |
| 318 | `addPointZone(groupType, group, station, key, point, icon, labelKey, handler, publicAllowed, gradeField)` | — |
| 335 | `canInteract()` | — |
| 338 | `onSelect()` | — |
| 346 | `buildStation(groupType, group, station)` | — |
| 359 | `canInteract()` | — |
| 362 | `onSelect()` | — |
| 385 | `onSelect()` | — |
| 408 | `canInteract()` | — |
| 411 | `onSelect()` | — |
| 433 | `buildForGroup(groupType, group)` | — |
| 439 | `Business.refresh(payload)` | — |
| 450 | `Business.refreshCurrent(accessOnly)` | — |

### kernel/client/job/job_core.lua

22 linhas na edição de referência.

O módulo importa `kernel.client.job.state`, `kernel.client.job.main`, `kernel.client.job.bootstrap`.

### kernel/client/job/main.lua

16 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `callback(name,handler)` | — |

### kernel/client/job/points.lua

315 linhas na edição de referência.

O arquivo declara `QBCore:Player:SetPlayerData`, `QBCore:Client:OnJobUpdate`, `QBCore:Client:OnGangUpdate`, `esx:setJob`, `forge-core:client:jobPoints:refresh`, `onResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `listen(name,handler,remote)` | — |
| 9 | `network(name,handler)` | — |
| 18 | `normalizeId(value)` | — |
| 25 | `coordsVector(coords)` | — |
| 32 | `getPlayerData()` | — |
| 55 | `playerGroup(data, groupType)` | — |
| 59 | `gradeLevel(group)` | — |
| 68 | `accessSignature()` | — |
| 75 | `canUseGroup(groupType, groupName, minGrade)` | — |
| 84 | `notify(data)` | — |
| 95 | `awaitServer(callbackName, ...)` | — |
| 103 | `inputDialog(title, rows, options)` | — |
| 108 | `clearZones()` | — |
| 121 | `addZone(data)` | — |
| 137 | `pointTitle(group, point)` | — |
| 143 | `openStash(groupType, group, point)` | — |
| 170 | `toggleDuty(group, point)` | — |
| 186 | `buildForGroup(groupType, group)` | — |
| 212 | `canInteract()` | — |
| 215 | `onSelect()` | — |
| 237 | `canInteract()` | — |
| 240 | `onSelect()` | — |
| 252 | `Points.refresh(payload)` | — |
| 271 | `Points.refreshCurrent(accessOnly)` | — |

### kernel/client/job/state.lua

81 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `network(name,handler)` | — |
| 15 | `debug(level, message)` | — |
| 27 | `State.set(payload, canManage)` | — |
| 62 | `State.request()` | — |
| 71 | `State.getGroups(groupType)` | — |

### kernel/client/job/zones_core.lua

30 linhas na edição de referência.

O módulo importa `kernel.client.job.points`, `kernel.client.job.business`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 13 | `access.GetJobInfo()` | — |

### kernel/client/legacy_core.lua

32 linhas na edição de referência.

O módulo importa `kernel.modules.utils`, `kernel.client.functions`, `kernel.client.groups`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 18 | `api.Initialize()` | — |

### kernel/client/locale_context.lua

134 linhas na edição de referência.

O módulo importa `kernel.client.runtime_import_context`.

O arquivo declara `ox_lib:setLocale`, `getLocale`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `copy(t)` | — |
| 9 | `canonical()` | — |
| 13 | `current()` | — |
| 19 | `ref(owner,key)` | — |
| 22 | `retire()` | — |
| 27 | `close()` | — |
| 28 | `finish(...)` | — |
| 33 | `cleanup(fn,...)` | — |
| 37 | `guard(fn)` | — |
| 38 | `properties(value,seen)` | — |
| 43 | `public(value)` | — |
| 45 | `out.publishExport(name,fn)` | — |
| 52 | `compose()` | — |
| 56 | `own(holder,key,pending)` | — |
| 66 | `shutdown.events.listen(name,fn)` | — |
| 76 | `api.Prepare(key)` | — |
| 92 | `api.Install()` | — |
| 107 | `api.Start()` | — |
| 114 | `api.Stop()` | — |
| 120 | `api.Poll()` | — |
| 127 | `api.IsCurrent()` | — |
| 128 | `api.Progress()` | — |

### kernel/client/loops.lua

35 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `listen(name, handler, network)` | — |
| 12 | `network(name, handler)` | — |
| 13 | `callback(name, handler)` | — |
| 14 | `thread(handler)` | — |
| 15 | `describeExport(name, handler)` | — |

### kernel/client/main.lua

130 linhas na edição de referência.

O arquivo declara `qbx_core:client:setVehicleCatalog`, `QBCore:Client:OnPlayerLoaded`, `GetVehiclesByName`, `GetVehiclesByHash`, `GetVehiclesByCategory`, `GetWeapons`, `GetLocations`, `qbx_core:client:setHealth`, `qbx_core:client:getVehicleClasses`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `listen(name, handler, network)` | — |
| 12 | `network(name, handler)` | — |
| 13 | `callback(name, handler)` | — |
| 14 | `thread(handler)` | — |
| 15 | `describeExport(name, handler)` | — |
| 19 | `registerVehicleLabels()` | — |
| 31 | `setVehicleCatalog(vehicles)` | — |
| 39 | `requestVehicleCatalog()` | — |
| 52 | `GetVehiclesByName(key)` | — |
| 62 | `GetVehiclesByHash(key)` | — |
| 71 | `GetVehiclesByCategory()` | — |
| 80 | `GetWeapons(key)` | — |
| 90 | `GetLocations()` | — |
| 106 | `api.Initialize()` | — |

### kernel/client/media_context.lua

95 linhas na edição de referência.

O módulo importa `kernel.client.worker_context`, `kernel.client.shutdown_sequence`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `copy(t)` | — |
| 9 | `current()` | — |
| 24 | `finish(...)` | — |
| 30 | `cleanup(fn,...)` | — |
| 45 | `guard(fn)` | — |
| 48 | `properties(v,seen)` | — |
| 53 | `s.events.listen(name,fn)` | — |
| 60 | `pub.publishExport(name,fn)` | — |
| 70 | `api.Install()` | — |
| 76 | `api.Start()` | — |
| 82 | `api.Stop()` | — |
| 87 | `api.Poll()` | — |
| 92 | `api.GetPhase()` | — |
| 93 | `api.Progress()` | — |

### kernel/client/menu/administration_core.lua

29 linhas na edição de referência.

O módulo importa `kernel.client.menu.shared`, `kernel.client.menu.inventory`, `kernel.client.menu.weapons`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 18 | `ready()` | — |

### kernel/client/menu/afk.lua

57 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `Menu.openAfkSettingsEditor(settings)` | — |

### kernel/client/menu/automedic.lua

257 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `listen(name,handler,network)` | — |
| 6 | `network(name,handler)` | — |
| 7 | `thread(handler)` | — |
| 8 | `describeExport(name,handler)` | — |
| 16 | `t(key, params)` | — |
| 18 | `currentPosition()` | — |
| 24 | `disabledIconColor(enabled)` | — |
| 29 | `fetchSettings()` | — |
| 38 | `saveSettings(settings)` | — |
| 51 | `Menu.openAutoMedicMenu()` | — |
| 64 | `onSelect()` | — |
| 70 | `onSelect()` | — |
| 80 | `onSelect()` | — |
| 89 | `onSelect()` | — |
| 102 | `onSelect()` | — |
| 117 | `onSelect()` | — |
| 130 | `onSelect()` | — |
| 144 | `onSelect()` | — |
| 154 | `onSelect()` | — |
| 164 | `onSelect()` | — |
| 174 | `saveBed(bed)` | — |
| 183 | `placeBed(existing)` | — |
| 219 | `Menu.openAutoMedicBeds()` | — |
| 230 | `onSelect()` | — |

### kernel/client/menu/billboards.lua

468 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `boolOptions()` | — |
| 19 | `boolValue(value, fallback)` | — |
| 27 | `boolDefault(value)` | — |
| 31 | `vectorPayload(coords)` | — |
| 40 | `billboardPayload(billboard, overrides)` | — |
| 68 | `applyBillboardsPayload(payload)` | — |
| 75 | `fetchPayload()` | — |
| 89 | `groupBillboards(payload, groupId)` | — |
| 103 | `formatCoords(coords)` | — |
| 108 | `createGroup()` | — |
| 124 | `renameGroup(group)` | — |
| 140 | `deleteGroup(group)` | — |
| 163 | `editBillboardData(billboard)` | — |
| 193 | `createBillboard(group)` | — |
| 233 | `recaptureBillboard(billboard)` | — |
| 252 | `fineTuneBillboard(billboard)` | — |
| 271 | `deleteBillboard(billboard)` | — |
| 294 | `Menu.openBillboardsMenu()` | — |
| 318 | `onSelect()` | — |
| 332 | `Menu.openBillboardsGroup(groupId, groupName)` | — |
| 346 | `onSelect()` | — |
| 353 | `onSelect()` | — |
| 362 | `onSelect()` | — |
| 384 | `onSelect()` | — |
| 398 | `Menu.openBillboardActions(billboardId)` | — |
| 418 | `onSelect()` | — |
| 426 | `onSelect()` | — |
| 434 | `onSelect()` | — |
| 442 | `onSelect()` | — |
| 460 | `onSelect()` | — |

### kernel/client/menu/business_admin.lua

697 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `listen(name,handler)` | — |
| 8 | `callback(name,handler)` | — |
| 9 | `describeExport(name,handler)` | — |
| 22 | `normalizeId(value)` | — |
| 34 | `plainCoords(coords)` | — |
| 44 | `coordsText(coords)` | — |
| 57 | `captureRaycastPoint(title)` | — |
| 91 | `Menu.openBossPanel(groupType, group)` | — |
| 99 | `onSelect()` | — |
| 106 | `onSelect()` | — |
| 113 | `Menu.openBossEmployees(groupType, group)` | — |
| 124 | `onSelect()` | — |
| 141 | `onSelect()` | — |
| 155 | `Menu.openBossEmployeeActions(groupType, group, employee)` | — |
| 164 | `onSelect()` | — |
| 177 | `onSelect()` | — |
| 193 | `upsertStationPoint(group, stationId, key, point)` | — |
| 222 | `removeStationPoint(group, stationId, key, pointId)` | — |
| 244 | `stationSaveAndBack(groupType, updated, station, key)` | — |
| 260 | `Menu.openStationBusinessList(groupType, group, station, key)` | — |
| 266 | `onSelect()` | — |
| 281 | `onSelect()` | — |
| 295 | `Menu.openStationBusinessPointDetails(groupType, group, station, key, point)` | — |
| 301 | `onSelect()` | — |
| 308 | `onSelect()` | — |
| 318 | `onSelect()` | — |
| 333 | `onSelect()` | — |
| 342 | `onSelect()` | — |
| 349 | `onSelect()` | — |
| 359 | `onSelect()` | — |
| 383 | `Menu.openStationBusinessPointEditor(groupType, group, station, key, point)` | — |
| 485 | `Menu.openStationShopItems(groupType, group, station, shop)` | — |
| 490 | `onSelect()` | — |
| 507 | `onSelect()` | — |
| 521 | `Menu.openStationShopItemEditor(groupType, group, station, shop, item, itemIndex)` | — |
| 546 | `Menu.openStationApplicationQuestions(groupType, group, station, application)` | — |
| 551 | `onSelect()` | — |
| 562 | `onSelect()` | — |
| 576 | `Menu.openStationQuestionEditor(groupType, group, station, application, question, questionIndex)` | — |
| 603 | `Menu.openStationCandidates(groupType, group, station, application)` | — |
| 621 | `onSelect()` | — |
| 637 | `Menu.openStationCandidateActions(groupType, group, station, application, candidate)` | — |
| 646 | `onSelect()` | — |
| 654 | `onSelect()` | — |
| 663 | `Menu.openBossApplications(groupType, group)` | — |
| 679 | `onSelect()` | — |

### kernel/client/menu/central.lua

695 linhas na edição de referência.

O arquivo declara `forge-core:client:openAdminMenu`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `listen(name,handler)` | — |
| 8 | `callback(name,handler)` | — |
| 9 | `describeExport(name,handler)` | — |
| 10 | `t(key, params)` | — |
| 14 | `debug(level, message)` | — |
| 26 | `notify(data)` | — |
| 37 | `showContext(context)` | — |
| 52 | `inputDialog(title, rows, options)` | — |
| 65 | `alertDialog(data)` | — |
| 70 | `awaitServer(callbackName, ...)` | — |
| 78 | `notifyFailure(localeKey, error)` | — |
| 86 | `openGarageAdminMenu()` | — |
| 108 | `openRentalAdminMenu()` | — |
| 126 | `openDocumentsAdminMenu()` | — |
| 141 | `openInterfaceAdminMenu()` | — |
| 155 | `openLoadscreenAdminMenu()` | — |
| 169 | `openPauseAdminMenu()` | — |
| 183 | `openSynSitAdminMenu()` | — |
| 200 | `groupTitle(group)` | — |
| 208 | `listGrades(grades)` | — |
| 230 | `nextGradeLevel(grades)` | — |
| 243 | `boolLabel(value)` | — |
| 247 | `boolValue(value)` | — |
| 254 | `boolDefault(value)` | — |
| 258 | `boolOptions()` | — |
| 265 | `accountOptions()` | — |
| 273 | `accountLabel(account)` | — |
| 279 | `buildJobTypeOptions()` | — |
| 292 | `skillCalculationOptions()` | — |
| 299 | `calculationLabel(value)` | — |
| 307 | `fetchSkillsPayload()` | — |
| 317 | `countLinkedReputations(payload, skillName)` | — |
| 329 | `skillSelectOptions(payload)` | — |
| 342 | `levelCount(item)` | — |
| 346 | `saveSkillDefinition(kind, item)` | — |
| 357 | `staffRoleOptions()` | — |
| 370 | `nearbyServerIds(radius)` | — |
| 391 | `fetchPlayerSkillsPayload()` | — |
| 405 | `levelProgress(level)` | — |
| 420 | `levelXpText(entry)` | — |
| 435 | `playerSkillDescription(entry)` | — |
| 442 | `linkedPlayerReputations(payload, skillName)` | — |
| 454 | `jobTypeDefault(value)` | — |
| 458 | `gradeTitle(level, grade)` | — |
| 462 | `gradeDescription(groupType, grade)` | — |
| 478 | `saveGroup(group, failureLocale)` | — |
| 488 | `buildGrades(groupType, count)` | — |
| 574 | `Menu.openMain()` | — |
| 588 | `onSelect()` | — |
| 596 | `onSelect()` | — |
| 604 | `onSelect()` | — |
| 612 | `onSelect()` | — |
| 621 | `onSelect()` | — |
| 630 | `onSelect()` | — |
| 638 | `onSelect()` | — |
| 675 | `onSelect()` | — |
| 681 | `onSelect()` | — |

### kernel/client/menu/character_admin_core.lua

20 linhas na edição de referência.

O módulo importa `kernel.client.menu.vip`, `kernel.client.menu.character_slots`.

### kernel/client/menu/character_slots.lua

219 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `boolOptions()` | — |
| 12 | `isTrue(value)` | — |
| 16 | `Menu.openCharacterSlotSettings(parent)` | — |
| 61 | `previewAnimationLabel(settings, animationId)` | — |
| 68 | `positionCharacterPreview(parent, index)` | — |
| 100 | `Menu.openCharacterPreviewSettings(parent)` | — |
| 108 | `onSelect()` | — |
| 119 | `onSelect()` | — |
| 127 | `onSelect()` | — |
| 131 | `onSelect()` | — |
| 160 | `Menu.openCharacterCreationSettings(parent)` | — |
| 170 | `onSelect()` | — |
| 176 | `onSelect()` | — |
| 182 | `Menu.openPlayerCharacterSlots(target)` | — |
| 199 | `onSelect()` | — |
| 208 | `onSelect()` | — |

### kernel/client/menu/creator.lua

30 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `listen(name,handler)` | — |
| 8 | `callback(name,handler)` | — |
| 9 | `describeExport(name,handler)` | — |
| 12 | `Creator.openJob()` | — |
| 18 | `Creator.openGang()` | — |

### kernel/client/menu/density.lua

197 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 16 | `fetchDensitySettings()` | — |
| 26 | `saveDensitySettings(settings, reopen)` | — |
| 46 | `densityText(settings, key)` | — |
| 51 | `Menu.openDensityMenu()` | — |
| 67 | `onSelect()` | — |
| 79 | `onSelect()` | — |
| 90 | `onSelect()` | — |
| 101 | `onSelect()` | — |
| 111 | `Menu.openDensityGeneralEditor(settings)` | — |
| 132 | `Menu.openDensityValuesEditor(settings)` | — |
| 159 | `Menu.openDensityPopulationEditor(settings)` | — |
| 178 | `Menu.openDensityBlacklistEditor(settings)` | — |

### kernel/client/menu/farms.lua

1050 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 23 | `playerCoords()` | — |
| 32 | `normalizePoint(coords)` | — |
| 42 | `showDevLaserText()` | — |
| 48 | `hideDevLaserText()` | — |
| 52 | `capturePointWithDevLaser(onCapture, onCancel)` | — |
| 67 | `onStop()` | — |
| 110 | `playerHeading()` | — |
| 114 | `teleport(coords)` | — |
| 119 | `fetchPayload()` | — |
| 132 | `refreshClient(payload)` | — |
| 138 | `saveFarm(farm, back)` | — |
| 156 | `findFarm(farmId)` | — |
| 164 | `findItem(farm, itemId)` | — |
| 170 | `farmDescription(farm)` | — |
| 178 | `animationOptions()` | — |
| 189 | `fetchGroups(groupType)` | — |
| 198 | `fetchItems()` | — |
| 207 | `itemOptions(includeNone)` | — |
| 226 | `vehicleOptions(includeNone)` | — |
| 252 | `Menu.openFarmsMenu()` | — |
| 263 | `onSelect()` | — |
| 271 | `onSelect()` | — |
| 282 | `onSelect()` | — |
| 296 | `Menu.openFarmSettings(settings)` | — |
| 318 | `Menu.openFarmCreate()` | — |
| 345 | `Menu.openFarmAdmin(farmId)` | — |
| 358 | `onSelect()` | — |
| 366 | `onSelect()` | — |
| 372 | `onSelect()` | — |
| 378 | `onSelect()` | — |
| 384 | `onSelect()` | — |
| 390 | `Menu.openFarmEdit(farmId)` | — |
| 407 | `Menu.openFarmAccessMenu(farmId)` | — |
| 420 | `onSelect()` | — |
| 432 | `onSelect()` | — |
| 440 | `onSelect()` | — |
| 448 | `Menu.openFarmGroupList(farmId, groupType)` | — |
| 458 | `onSelect()` | — |
| 480 | `Menu.openFarmGroupGrade(farmId, groupType, group)` | — |
| 497 | `Menu.openFarmEntranceMenu(farmId)` | — |
| 510 | `onSelect()` | — |
| 516 | `onSelect()` | — |
| 522 | `onSelect()` | — |
| 527 | `onSelect()` | — |
| 536 | `Menu.openFarmTargetEdit(farmId)` | — |
| 551 | `Menu.markFarmStart(farmId)` | — |
| 562 | `Menu.markFarmStartWithDevLaser(farmId)` | — |
| 577 | `Menu.deleteFarm(farmId)` | — |
| 595 | `Menu.openFarmItems(farmId)` | — |
| 603 | `onSelect()` | — |
| 612 | `onSelect()` | — |
| 624 | `Menu.openFarmItemCreateSelect(farmId)` | — |
| 633 | `onSelect()` | — |
| 655 | `Menu.openFarmItemCreateDetails(farmId, itemName, itemLabel)` | — |
| 690 | `Menu.openFarmItemMenu(farmId, itemId)` | — |
| 712 | `Menu.openFarmItemEdit(farmId, itemId)` | — |
| 757 | `Menu.openFarmItemRequired(farmId, itemId)` | — |
| 778 | `Menu.openFarmItemLimits(farmId, itemId)` | — |
| 812 | `Menu.openFarmItemAnimation(farmId, itemId)` | — |
| 838 | `Menu.openFarmItemPoints(farmId, itemId)` | — |
| 849 | `onSelect()` | — |
| 858 | `onSelect()` | — |
| 872 | `Menu.openFarmPointCaptureMenu(farmId, itemId)` | — |
| 887 | `onSelect()` | — |
| 897 | `onSelect()` | — |
| 911 | `Menu.openFarmPointMenu(farmId, itemId, pointIndex)` | — |
| 928 | `onSelect()` | — |
| 934 | `onSelect()` | — |
| 943 | `Menu.openFarmPointReplaceMenu(farmId, itemId, pointIndex)` | — |
| 957 | `onSelect()` | — |
| 965 | `onSelect()` | — |
| 978 | `Menu.openFarmItemExtras(farmId, itemId)` | — |
| 993 | `onSelect()` | — |
| 1005 | `Menu.openFarmExtraEdit(farmId, itemId, extraIndex)` | — |
| 1032 | `Menu.deleteFarmItem(farmId, itemId)` | — |

### kernel/client/menu/inventory.lua

673 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 18 | `encodeBlock(value)` | — |
| 25 | `decodeBlock(value, failureToken)` | — |
| 41 | `ensureOption(options, value, label)` | — |
| 51 | `fetchQbxGroups()` | — |
| 78 | `addGroupOptions(options, groups)` | — |
| 102 | `accessEntry(access, groupType)` | — |
| 126 | `accessGroupOptions(groupType, currentValue)` | — |
| 142 | `fetchInventoryPayload()` | — |
| 157 | `runInventoryAction(callbackName, failureLocale, ...)` | — |
| 173 | `giveEntryToSelf(kind, entry)` | — |
| 197 | `statusLabel(entry)` | — |
| 201 | `parsePaste(kind)` | — |
| 222 | `Menu.openInventoryMenu()` | — |
| 236 | `onSelect()` | — |
| 245 | `onSelect()` | — |
| 254 | `onSelect()` | — |
| 263 | `onSelect()` | — |
| 271 | `callbacksForKind(kind)` | — |
| 281 | `saveParsedEntries(kind, parsed)` | — |
| 305 | `listForKind(payload, kind)` | — |
| 311 | `inventoryEntryImage(entry)` | — |
| 334 | `Menu.openInventoryEntries(kind)` | — |
| 345 | `onSelect()` | — |
| 353 | `onSelect()` | — |
| 381 | `onSelect()` | — |
| 395 | `Menu.openInventoryEntryDetails(kind, entry)` | — |
| 416 | `onSelect()` | — |
| 427 | `onSelect()` | — |
| 436 | `onSelect()` | — |
| 450 | `onSelect()` | — |
| 460 | `onSelect()` | — |
| 484 | `effectRange(effects, key)` | — |
| 490 | `Menu.openInventoryInteractionEditor(entry)` | — |
| 566 | `Menu.openInventoryEntryEditor(kind, entry)` | — |

### kernel/client/menu/jobs.lua

1067 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `listen(name,handler)` | — |
| 8 | `callback(name,handler)` | — |
| 9 | `describeExport(name,handler)` | — |
| 38 | `listPoints(group)` | — |
| 52 | `countPoints(group)` | — |
| 56 | `normalizePointId(value)` | — |
| 68 | `plainCoords(coords)` | — |
| 78 | `coordsText(coords)` | — |
| 91 | `captureRaycastPoint(title)` | — |
| 130 | `Menu.openJobsMenu()` | — |
| 143 | `onSelect()` | — |
| 151 | `onSelect()` | — |
| 162 | `onSelect()` | — |
| 174 | `onSelect()` | — |
| 182 | `onSelect()` | — |
| 190 | `Menu.openGroupList(groupType)` | — |
| 198 | `onSelect()` | — |
| 210 | `onSelect()` | — |
| 224 | `Menu.openPaymentSettings()` | — |
| 241 | `onSelect()` | — |
| 249 | `onSelect()` | — |
| 294 | `onSelect()` | — |
| 303 | `Menu.openPaymentEditor(settings)` | — |
| 390 | `Menu.openGroupCreator(groupType)` | — |
| 456 | `Menu.openGroupDetails(groupType, group)` | — |
| 465 | `onSelect()` | — |
| 473 | `onSelect()` | — |
| 481 | `onSelect()` | — |
| 489 | `onSelect()` | — |
| 513 | `Menu.openGroupEditor(groupType, group)` | — |
| 568 | `Menu.openGroupPointList(groupType, group)` | — |
| 575 | `onSelect()` | — |
| 596 | `onSelect()` | — |
| 611 | `Menu.openGroupPointDetails(groupType, group, point)` | — |
| 619 | `onSelect()` | — |
| 630 | `onSelect()` | — |
| 644 | `onSelect()` | — |
| 654 | `onSelect()` | — |
| 673 | `onSelect()` | — |
| 683 | `onSelect()` | — |
| 706 | `onSelect()` | — |
| 719 | `Menu.openGroupPointEditor(groupType, group, point, isNew)` | — |
| 774 | `Menu.openGroupStashEditor(groupType, group, point)` | — |
| 824 | `Menu.openGroupDutyEditor(groupType, group, point)` | — |
| 862 | `Menu.removeGroupPoint(groupType, group, point)` | — |
| 889 | `Menu.openGradeList(groupType, group)` | — |
| 895 | `onSelect()` | — |
| 907 | `onSelect()` | — |
| 921 | `Menu.openGradeDetails(groupType, group, level, gradeKey, grade)` | — |
| 931 | `onSelect()` | — |
| 939 | `onSelect()` | — |
| 947 | `Menu.openGradeEditor(groupType, group, level, gradeKey, isNew)` | — |
| 1032 | `Menu.removeGrade(groupType, group, gradeKey)` | — |

### kernel/client/menu/mei.lua

165 linhas na edição de referência.

O arquivo declara `OpenMeiCreator`, `OpenMEICreator`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `listen(name,handler)` | — |
| 8 | `callback(name,handler)` | — |
| 9 | `describeExport(name,handler)` | — |
| 24 | `Menu.openMeiSettingsEditor(settings)` | — |
| 92 | `Menu.openMeiCreator()` | — |

### kernel/client/menu/multijob.lua

381 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 16 | `fetchPlayerJobs()` | — |
| 29 | `fetchSettings()` | — |
| 45 | `blockedText(settings)` | — |
| 53 | `Menu.openMultiJobMenu(parent)` | — |
| 86 | `onSelect()` | — |
| 102 | `Menu.openMultiJobDetails(job, settings, parent)` | — |
| 110 | `onSelect()` | — |
| 133 | `onSelect()` | — |
| 170 | `Menu.openMultiJobAdminMenu()` | — |
| 186 | `onSelect()` | — |
| 195 | `onSelect()` | — |
| 203 | `onSelect()` | — |
| 211 | `onSelect()` | — |
| 219 | `onSelect()` | — |
| 227 | `Menu.openMultiJobSettingsEditor(settings)` | — |
| 289 | `Menu.openMultiJobAdminAdd()` | — |
| 309 | `Menu.openMultiJobAdminRemove()` | — |
| 328 | `Menu.openMultiJobAdminView()` | — |

### kernel/client/menu/multijob_core.lua

21 linhas na edição de referência.

O módulo importa `kernel.client.menu.multijob`.

### kernel/client/menu/npcs.lua

835 linhas na edição de referência.

O arquivo declara `pr`, `native`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `describeCommand(transport,name,a,b)` | — |
| 19 | `notify(description, notifyType)` | — |
| 30 | `fetchPayload()` | — |
| 44 | `pedImage(model)` | — |
| 50 | `ensureOption(options, value, label)` | — |
| 61 | `fetchQbxGroups()` | — |
| 88 | `addGroupOptions(options, groups)` | — |
| 112 | `accessGroupOptions(groupType, currentValue)` | — |
| 124 | `createGroup()` | — |
| 156 | `renameGroup(group)` | — |
| 190 | `deleteGroup(group)` | — |
| 217 | `findPedModels(search)` | — |
| 239 | `choosePedModel(group, search, page)` | — |
| 257 | `onSelect()` | — |
| 279 | `onSelect()` | — |
| 296 | `onSelect()` | — |
| 338 | `onSelect()` | — |
| 352 | `createNpc(group)` | — |
| 356 | `deleteNpc(npc)` | — |
| 383 | `editBasic(npc)` | — |
| 428 | `editInteraction(npc)` | — |
| 521 | `editAnimation(npc)` | — |
| 612 | `Menu.openNpcsMenu()` | — |
| 628 | `onSelect()` | — |
| 645 | `onSelect()` | — |
| 659 | `Menu.openNpcsGroup(groupId, groupName)` | — |
| 682 | `onSelect()` | — |
| 690 | `onSelect()` | — |
| 700 | `onSelect()` | — |
| 720 | `onSelect()` | — |
| 730 | `onBack()` | — |
| 735 | `onExit()` | — |
| 744 | `Menu.openNpcActions(npcId)` | — |
| 758 | `onBack()` | — |
| 761 | `onExit()` | — |
| 769 | `onSelect()` | — |
| 778 | `onSelect()` | — |
| 787 | `onSelect()` | — |
| 796 | `onSelect()` | — |
| 804 | `onSelect()` | — |
| 814 | `onSelect()` | — |

### kernel/client/menu/objects.lua

420 linhas na edição de referência.

O arquivo declara `pr`, `native`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `describeCommand(transport,name,a,b)` | — |
| 18 | `notify(description, notifyType)` | — |
| 29 | `fetchPayload()` | — |
| 44 | `getObjectImage(object, payload)` | — |
| 58 | `objectDescription(object)` | — |
| 67 | `createScene()` | — |
| 91 | `renameScene(scene)` | — |
| 116 | `deleteScene(scene)` | — |
| 143 | `createObject(scene)` | — |
| 176 | `duplicateObject(object)` | — |
| 189 | `deleteObject(object)` | — |
| 216 | `Menu.openObjectsMenu()` | — |
| 232 | `onSelect()` | — |
| 251 | `onSelect()` | — |
| 265 | `Menu.openObjectsScene(sceneId, sceneName)` | — |
| 288 | `onSelect()` | — |
| 296 | `onSelect()` | — |
| 306 | `onSelect()` | — |
| 325 | `onSelect()` | — |
| 335 | `onBack()` | — |
| 340 | `onExit()` | — |
| 349 | `Menu.openObjectActions(objectId)` | — |
| 363 | `onBack()` | — |
| 366 | `onExit()` | — |
| 373 | `onSelect()` | — |
| 381 | `onSelect()` | — |
| 389 | `onSelect()` | — |
| 399 | `onSelect()` | — |

### kernel/client/menu/player.lua

115 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `displayScalar(value)` | — |
| 21 | `fetchPlayerInfo()` | — |
| 31 | `Menu.openPlayerMenu()` | — |
| 43 | `onSelect()` | — |
| 89 | `onSelect()` | — |
| 98 | `onSelect()` | — |

### kernel/client/menu/player_admin_core.lua

24 linhas na edição de referência.

O módulo importa `kernel.client.menu.player`, `kernel.client.menu.players`, `kernel.client.menu.prison`.

### kernel/client/menu/players.lua

121 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `fetch(callback,...)` | — |
| 7 | `details(target)` | — |
| 8 | `money(data)` | — |
| 9 | `giveCatalog()` | — |
| 15 | `Menu.openPlayerGiveAdmin(target)` | — |
| 31 | `Menu.openPlayersManagement()` | — |
| 41 | `Menu.openManagedPlayer(target)` | — |
| 64 | `Menu.openPlayerWhitelistAdmin(target)` | — |
| 71 | `jobByName(list,name)` | — |
| 72 | `Menu.openPlayerJobsAdmin(target)` | — |
| 82 | `staffRoleOptions()` | — |
| 87 | `Menu.openPlayerStaffAdmin(target)` | — |
| 96 | `forgeStaffSelection(raw)` | — |
| 106 | `Menu.openPlayerStaffAdmin(target)` | — |

### kernel/client/menu/prison.lua

47 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `Shared.prisonDescription(status)` | — |
| 18 | `action(callback, target, sentence)` | — |
| 25 | `Menu.setPlayerPrison(target)` | — |
| 41 | `Menu.releasePlayerPrison(target)` | — |

### kernel/client/menu/server_settings.lua

617 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 21 | `openResourcePanel(resource, key)` | — |
| 30 | `databaseBackupModeLabel(mode)` | — |
| 36 | `createDatabaseBackup(mode)` | — |
| 76 | `fetchAfkSettings()` | — |
| 90 | `fetchPasswordSettings()` | — |
| 109 | `Menu.openServerSettingsMenu()` | — |
| 136 | `onSelect()` | — |
| 147 | `onSelect()` | — |
| 155 | `onSelect()` | — |
| 163 | `onSelect()` | — |
| 171 | `onSelect()` | — |
| 179 | `onSelect()` | — |
| 187 | `onSelect()` | — |
| 195 | `onSelect()` | — |
| 203 | `onSelect()` | — |
| 211 | `onSelect()` | — |
| 219 | `onSelect()` | — |
| 227 | `onSelect()` | — |
| 235 | `onSelect()` | — |
| 243 | `onSelect()` | — |
| 270 | `onSelect()` | — |
| 297 | `onSelect()` | — |
| 323 | `onSelect()` | — |
| 328 | `onSelect()` | — |
| 334 | `onSelect()` | — |
| 361 | `onSelect()` | — |
| 388 | `onSelect()` | — |
| 415 | `onSelect()` | — |
| 442 | `onSelect()` | — |
| 450 | `onSelect()` | — |
| 458 | `onSelect()` | — |
| 466 | `Menu.openDatabaseBackupMenu()` | — |
| 481 | `onSelect()` | — |
| 490 | `onSelect()` | — |
| 499 | `onSelect()` | — |
| 536 | `Menu.openPasswordSettingsEditor(settings)` | — |

### kernel/client/menu/server_settings_core.lua

21 linhas na edição de referência.

O módulo importa `kernel.client.menu.server_settings`.

### kernel/client/menu/shared.lua

87 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `t(key, params)` | — |
| 8 | `notify(data)` | — |
| 19 | `showContext(context)` | — |
| 34 | `inputDialog(title, rows, options)` | — |
| 47 | `alertDialog(data)` | — |
| 52 | `awaitServer(callbackName, ...)` | — |
| 60 | `notifyFailure(localeKey, error)` | — |
| 67 | `boolValue(value)` | — |
| 74 | `boolDefault(value)` | — |
| 78 | `boolOptions()` | — |

### kernel/client/menu/skills.lua

710 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `describeCallback(name,fn)` | — |
| 7 | `describeCommand(name,options,handler)` | — |
| 8 | `describeNativeCommand(name,handler,restricted)` | — |
| 23 | `fetchPlayerSkillsPayload()` | — |
| 34 | `Menu.openSkillsMenu()` | — |
| 46 | `onSelect()` | — |
| 54 | `onSelect()` | — |
| 62 | `Menu.openPlayerSkillsMenu(parentMenu)` | — |
| 76 | `onSelect()` | — |
| 100 | `Menu.openPlayerReputationsMenu(parentSkill)` | — |
| 140 | `Menu.openPlayerSkillDetails(payload, skill)` | — |
| 159 | `onSelect()` | — |
| 173 | `Menu.openSkillList()` | — |
| 179 | `onSelect()` | — |
| 194 | `onSelect()` | — |
| 208 | `Menu.openSkillDetails(skill)` | — |
| 217 | `onSelect()` | — |
| 224 | `onSelect()` | — |
| 232 | `onSelect()` | — |
| 240 | `onSelect()` | — |
| 265 | `addIntegrationRows(rows, definition)` | — |
| 284 | `readIntegrationRows(updated, result, offset)` | — |
| 297 | `Menu.openSkillEditor(skill, isNew)` | — |
| 378 | `Menu.openReputationList(skillName)` | — |
| 384 | `onSelect()` | — |
| 399 | `onSelect()` | — |
| 414 | `Menu.openReputationDetails(reputation, parentSkill)` | — |
| 423 | `onSelect()` | — |
| 431 | `onSelect()` | — |
| 439 | `onSelect()` | — |
| 463 | `Menu.openReputationEditor(reputation, isNew, parentSkill)` | — |
| 551 | `Menu.openSkillLevelList(kind, item, parentSkill)` | — |
| 558 | `onSelect()` | — |
| 581 | `onSelect()` | — |
| 595 | `Menu.openSkillLevelDetails(kind, item, index, level, parentSkill)` | — |
| 604 | `onSelect()` | — |
| 612 | `onSelect()` | — |
| 627 | `Menu.openSkillLevelEditor(kind, item, index, level, isNew, parentSkill)` | — |
| 685 | `registerClientCommand(commandName, properties, callback)` | — |

### kernel/client/menu/skills_core.lua

20 linhas na edição de referência.

O módulo importa `kernel.client.menu.skills`.

### kernel/client/menu/spotlights.lua

419 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `boolOptions()` | — |
| 19 | `boolValue(value, fallback)` | — |
| 27 | `boolDefault(value)` | — |
| 31 | `rgbString(color)` | — |
| 35 | `colorFromRgb(value)` | — |
| 39 | `vectorPayload(coords)` | — |
| 48 | `lightPayload(light, overrides)` | — |
| 76 | `applySpotlightsPayload(payload)` | — |
| 83 | `formatCoords(coords)` | — |
| 88 | `fetchPayload()` | — |
| 102 | `groupLights(payload, groupId)` | — |
| 116 | `createGroup()` | — |
| 131 | `renameGroup(group)` | — |
| 146 | `deleteGroup(group)` | — |
| 168 | `createLight(group)` | — |
| 188 | `editLightData(light)` | — |
| 220 | `fineTuneLight(light)` | — |
| 237 | `deleteLight(light)` | — |
| 259 | `Menu.openSpotlightsMenu()` | — |
| 283 | `onSelect()` | — |
| 298 | `Menu.openSpotlightsGroup(groupId, groupName)` | — |
| 312 | `onSelect()` | — |
| 319 | `onSelect()` | — |
| 328 | `onSelect()` | — |
| 349 | `onSelect()` | — |
| 363 | `Menu.openSpotlightActions(lightId)` | — |
| 383 | `onSelect()` | — |
| 391 | `onSelect()` | — |
| 399 | `onSelect()` | — |
| 411 | `onSelect()` | — |

### kernel/client/menu/staff.lua

305 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `describeCallback(name,handler)` | — |
| 19 | `permissionCatalog()` | — |
| 25 | `selectedMap(values)` | — |
| 35 | `permissionRows(catalog, selected, rows)` | — |
| 49 | `collectPermissions(catalog, result, offset)` | — |
| 57 | `Menu.openStaffMenu()` | — |
| 67 | `onSelect()` | — |
| 75 | `onSelect()` | — |
| 83 | `onSelect()` | — |
| 91 | `Menu.openStaffAddById(staffData)` | — |
| 141 | `Menu.openStaffNearbyList()` | — |
| 160 | `onSelect()` | — |
| 182 | `Menu.openStaffList()` | — |
| 201 | `onSelect()` | — |
| 227 | `Menu.openStaffDetails(member)` | — |
| 237 | `onSelect()` | — |
| 246 | `onSelect()` | — |
| 270 | `Menu.openStaffChangeRole(member)` | — |

### kernel/client/menu/staff_core.lua

19 linhas na edição de referência.

O módulo importa `kernel.client.menu.staff`.

### kernel/client/menu/starterpack.lua

973 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 17 | `fetchPayload()` | — |
| 32 | `notifySuccess(key, data)` | — |
| 40 | `coordsNow()` | — |
| 49 | `headingNow()` | — |
| 53 | `pointFromPlacement(placement)` | — |
| 67 | `notifyStarterpack(key, notifyType, data)` | — |
| 75 | `countEnabledItems(items)` | — |
| 83 | `Menu.openStarterpackMenu()` | — |
| 102 | `onSelect()` | — |
| 113 | `onSelect()` | — |
| 124 | `onSelect()` | — |
| 134 | `onSelect()` | — |
| 142 | `Menu.openStarterpackSettings(settings)` | — |
| 184 | `Menu.openStarterpackItems()` | — |
| 193 | `onSelect()` | — |
| 208 | `onSelect()` | — |
| 222 | `Menu.openStarterpackItem(item)` | — |
| 234 | `onSelect()` | — |
| 243 | `onSelect()` | — |
| 253 | `Menu.openStarterpackItemEditor(item)` | — |
| 322 | `Menu.openStarterpackActions()` | — |
| 332 | `onSelect()` | — |
| 342 | `onSelect()` | — |
| 359 | `onSelect()` | — |
| 376 | `Menu.openStarterpackPrologue()` | — |
| 390 | `onSelect()` | — |
| 398 | `onSelect()` | — |
| 406 | `onSelect()` | — |
| 414 | `onSelect()` | — |
| 430 | `onSelect()` | — |
| 444 | `Menu.placeStarterpackVehicle(prologue)` | — |
| 484 | `Menu.placeStarterpackLamar(prologue)` | — |
| 522 | `Menu.openStarterpackPrologueSettings(prologue)` | — |
| 575 | `Menu.openStarterpackStopEditor(stop)` | — |
| 612 | `Menu.openStarterpackStop(stop)` | — |
| 626 | `onSelect()` | — |
| 634 | `onSelect()` | — |
| 650 | `onSelect()` | — |
| 660 | `onSelect()` | — |
| 671 | `onSelect()` | — |
| 680 | `onSelect()` | — |
| 691 | `Menu.openStarterpackStopRewards(stop)` | — |
| 700 | `onSelect()` | — |
| 717 | `onSelect()` | — |
| 731 | `Menu.openStarterpackReward(stop, rewardIndex)` | — |
| 748 | `onSelect()` | — |
| 757 | `onSelect()` | — |
| 768 | `Menu.openStarterpackRewardEditor(stop, rewardIndex)` | — |
| 844 | `Menu.openStarterpackStopDialogs(stop)` | — |
| 853 | `onSelect()` | — |
| 867 | `onSelect()` | — |
| 881 | `Menu.openStarterpackDialog(stop, dialogIndex)` | — |
| 898 | `onSelect()` | — |
| 907 | `onSelect()` | — |
| 920 | `Menu.openStarterpackDialogEditor(stop, dialogIndex)` | — |

### kernel/client/menu/stores.lua

956 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 25 | `notify(data)` | — |
| 33 | `fetchPayload()` | — |
| 46 | `fetchStore(storeId)` | — |
| 56 | `storeItemOptions()` | — |
| 76 | `playerCoords()` | — |
| 85 | `heading()` | — |
| 89 | `normalizePoint(coords)` | — |
| 98 | `capturePointWithDevLaser(onCapture, onCancel)` | — |
| 112 | `onStop()` | — |
| 145 | `teleportToStore(store)` | — |
| 152 | `stockOf(store, itemName)` | — |
| 156 | `storeDescription(store)` | — |
| 164 | `blacklistToText(blacklist)` | — |
| 174 | `Menu.openStoresAdminMenu()` | — |
| 187 | `onSelect()` | — |
| 195 | `onSelect()` | — |
| 203 | `onSelect()` | — |
| 214 | `onSelect()` | — |
| 228 | `Menu.openStoresSettings(settings)` | — |
| 275 | `Menu.openStoresBlacklist(settings)` | — |
| 304 | `Menu.openStoreCreate()` | — |
| 330 | `Menu.openStorePoints(storeId, ownerMode)` | — |
| 349 | `onSelect()` | — |
| 366 | `onSelect()` | — |
| 400 | `Menu.openStoreAdmin(storeId)` | — |
| 414 | `onSelect()` | — |
| 422 | `onSelect()` | — |
| 429 | `onSelect()` | — |
| 438 | `onSelect()` | — |
| 445 | `onSelect()` | — |
| 453 | `onSelect()` | — |
| 471 | `Menu.openStoreEdit(store)` | — |
| 494 | `Menu.openStoreProducts(storeId)` | — |
| 504 | `onSelect()` | — |
| 523 | `onSelect()` | — |
| 537 | `Menu.openStoreProductActions(storeId, item)` | — |
| 548 | `onSelect()` | — |
| 556 | `onSelect()` | — |
| 566 | `Menu.openStoreProductEditor(storeId, item)` | — |
| 592 | `Menu.openStoreInventory(storeId)` | — |
| 608 | `Menu.openStorefront(storeId)` | — |
| 625 | `onSelect()` | — |
| 636 | `onSelect()` | — |
| 646 | `onSelect()` | — |
| 666 | `Menu.openStoreBuyStore(storeId)` | — |
| 696 | `Menu.openStoreBuyItem(storeId, item)` | — |
| 716 | `Menu.openStoreOwnerMenu(storeId)` | — |
| 726 | `onSelect()` | — |
| 738 | `onSelect()` | — |
| 747 | `onSelect()` | — |
| 758 | `onSelect()` | — |
| 767 | `onSelect()` | — |
| 776 | `onSelect()` | — |
| 785 | `onSelect()` | — |
| 793 | `onSelect()` | — |
| 812 | `Menu.openStoreOwnerEdit(store)` | — |
| 829 | `Menu.openStoreOwnerSettings(store)` | — |
| 848 | `Menu.openStoreTransfer(storeId)` | — |
| 863 | `Menu.openStoreManagers(storeId)` | — |
| 871 | `onSelect()` | — |
| 883 | `onSelect()` | — |
| 902 | `Menu.openStoreAddManager(storeId)` | — |
| 917 | `Menu.openStoreOwnerStock(storeId)` | — |

### kernel/client/menu/vehicles.lua

494 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `describeCallback(name,handler)` | — |
| 38 | `fetchPayload()` | — |
| 50 | `runAction(callbackName, failureLocale, ...)` | — |
| 61 | `statusLabel(vehicle)` | — |
| 65 | `typeOptions(current)` | — |
| 79 | `classOptions()` | — |
| 101 | `categoryOptions(current)` | — |
| 115 | `formatCurrency(value)` | — |
| 120 | `vehicleMetadata(vehicle)` | — |
| 132 | `categoryContextId(category)` | — |
| 137 | `vehicleTitle(vehicle)` | — |
| 140 | `vehicleOption(vehicle, category)` | — |
| 155 | `onSelect()` | — |
| 159 | `getVehicleSnapshot(vehicle)` | — |
| 193 | `spawnAdminVehicle(vehicle, permanent)` | — |
| 254 | `Menu.openVehiclesMenu()` | — |
| 263 | `onSelect()` | — |
| 269 | `onSelect()` | — |
| 288 | `onSelect()` | — |
| 316 | `onSelect()` | — |
| 328 | `Menu.openVehiclesCategory(category)` | — |
| 356 | `Menu.openVehicleDetails(vehicle, category)` | — |
| 385 | `onSelect()` | — |
| 395 | `onSelect()` | — |
| 409 | `onSelect()` | — |
| 420 | `onSelect()` | — |
| 427 | `onSelect()` | — |
| 446 | `Menu.openVehicleEditor(vehicle, category)` | — |

### kernel/client/menu/vehicles_core.lua

17 linhas na edição de referência.

O módulo importa `kernel.client.menu.vehicles`.

### kernel/client/menu/vinewood.lua

128 linhas na edição de referência.

O arquivo declara `pr`, `native`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `describeCommand(transport,name,a,b)` | — |
| 22 | `fetchSettings()` | — |
| 37 | `Menu.openVinewoodMenu()` | — |
| 54 | `onSelect()` | — |
| 62 | `Menu.openVinewoodEditor(settings)` | — |

### kernel/client/menu/vip.lua

26 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `fetchTiers()` | — |
| 5 | `options(tiers)` | — |
| 6 | `boolOptions()` | — |
| 7 | `editTier(tier)` | — |
| 13 | `Menu.openVipClassesMenu(parent)` | — |
| 18 | `Menu.openPlayerVipAdmin(target)` | — |
| 24 | `Menu.openVipMenu()` | — |

### kernel/client/menu/weapons.lua

381 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 14 | `weaponStatus(weapon)` | — |
| 18 | `optionList(items)` | — |
| 31 | `fetchWeaponsPayload()` | — |
| 44 | `runWeaponAction(callbackName, failureLocale, ...)` | — |
| 60 | `giveWeaponToSelf(weapon)` | — |
| 84 | `saveParsedWeapons(parsed)` | — |
| 110 | `Menu.openWeaponsMenu(parentMenu)` | — |
| 119 | `onSelect()` | — |
| 127 | `onSelect()` | — |
| 161 | `onSelect()` | — |
| 184 | `Menu.openWeaponDetails(weapon)` | — |
| 224 | `onSelect()` | — |
| 238 | `onSelect()` | — |
| 246 | `onSelect()` | — |
| 254 | `onSelect()` | — |
| 275 | `Menu.openWeaponEditor(weapon)` | — |

### kernel/client/menu/weather.lua

39 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `Menu.openWeatherTimeMenu()` | — |

### kernel/client/menu/whitelist.lua

912 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 35 | `currentPoint()` | — |
| 47 | `normalizePoint(coords, heading)` | — |
| 58 | `formatCoords(coords)` | — |
| 63 | `teleportToPoint(coords)` | — |
| 81 | `showDevLaserText()` | — |
| 87 | `hideDevLaserText()` | — |
| 93 | `capturePointWithDevLaser(onCapture, onCancel)` | — |
| 109 | `onStop()` | — |
| 152 | `openPointCaptureMethod(title, description, onCapture, onCancel, parentMenu)` | — |
| 163 | `onSelect()` | — |
| 171 | `onSelect()` | — |
| 179 | `markConfigPoint(config, title, description, applyPoint, reopen, parentMenu)` | — |
| 190 | `modeOptions()` | — |
| 198 | `fetchWhitelistConfig()` | — |
| 213 | `saveWhitelistConfig(config, reopen)` | — |
| 233 | `runWhitelistAction(callbackName, failureLocale, ...)` | — |
| 249 | `Menu.openWhitelistMenu()` | — |
| 265 | `onSelect()` | — |
| 274 | `onSelect()` | — |
| 283 | `onSelect()` | — |
| 292 | `onSelect()` | — |
| 300 | `onSelect()` | — |
| 309 | `onSelect()` | — |
| 319 | `Menu.openWhitelistPlayers()` | — |
| 344 | `onSelect()` | — |
| 370 | `Menu.openWhitelistPlayerDetails(player)` | — |
| 380 | `onSelect()` | — |
| 393 | `onSelect()` | — |
| 407 | `onSelect()` | — |
| 425 | `Menu.openWhitelistBanDialog(player)` | — |
| 448 | `Menu.openWhitelistSettingsEditor(config)` | — |
| 482 | `Menu.openWhitelistLocationPoint(config, pointType)` | — |
| 495 | `apply(point)` | — |
| 505 | `apply(point)` | — |
| 515 | `apply(point)` | — |
| 535 | `onSelect()` | — |
| 543 | `onSelect()` | — |
| 552 | `Menu.openWhitelistZoneMenu(config)` | — |
| 571 | `onSelect()` | — |
| 582 | `onSelect()` | — |
| 590 | `onSelect()` | — |
| 599 | `Menu.openWhitelistLocations(config)` | — |
| 613 | `onSelect()` | — |
| 622 | `onSelect()` | — |
| 631 | `onSelect()` | — |
| 640 | `onSelect()` | — |
| 648 | `onSelect()` | — |
| 656 | `Menu.openWhitelistZoneEditor(config)` | — |
| 683 | `Menu.openWhitelistBlipEditor(config)` | — |
| 709 | `Menu.openWhitelistPlayerAction(action)` | — |
| 734 | `Menu.openWhitelistQuestions(config)` | — |
| 742 | `onSelect()` | — |
| 757 | `onSelect()` | — |
| 771 | `Menu.openWhitelistQuestionDetails(config, index)` | — |
| 783 | `onSelect()` | — |
| 792 | `onSelect()` | — |
| 800 | `onSelect()` | — |
| 820 | `Menu.openWhitelistQuestionEditor(config, index)` | — |
| 848 | `Menu.openWhitelistOptions(config, questionIndex)` | — |
| 856 | `onSelect()` | — |
| 868 | `onSelect()` | — |
| 882 | `Menu.openWhitelistOptionEditor(config, questionIndex, optionIndex)` | — |

### kernel/client/menu/work_core.lua

36 linhas na edição de referência.

O módulo importa `kernel.client.menu.central`, `kernel.client.menu.jobs`, `kernel.client.menu.business_admin`, `kernel.client.menu.mei`, `kernel.client.menu.creator`.

### kernel/client/npcs.lua

735 linhas na edição de referência.

O arquivo declara `onResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `describeThread(fn)` | — |
| 9 | `subscribe(key,fn)` | — |
| 10 | `listen(name,fn)` | — |
| 47 | `t(key, params)` | — |
| 51 | `notify(description, notifyType)` | — |
| 62 | `setTargetingDisabled(disabled)` | — |
| 68 | `vec3(value)` | — |
| 74 | `entryHeading(entry)` | — |
| 85 | `serialVector(value)` | — |
| 94 | `placementCoords(value)` | — |
| 99 | `getCurrentJob()` | — |
| 108 | `getCurrentGang()` | — |
| 117 | `canInteract(npc)` | — |
| 140 | `clearTarget(entry)` | — |
| 148 | `deleteEntry(entry)` | — |
| 159 | `deleteAll()` | — |
| 165 | `setPedEditMode(entry, enabled)` | — |
| 181 | `applyStoredHeading(entry)` | — |
| 188 | `applyAnimation(entry)` | — |
| 227 | `parseExportArg(rawArg, entry)` | — |
| 246 | `splitExportArgs(rawArgs, entry)` | — |
| 278 | `runExportAction(action, entry)` | — |
| 300 | `runInteraction(entry)` | — |
| 325 | `addTarget(entry)` | — |
| 340 | `canInteract()` | — |
| 343 | `onSelect()` | — |
| 352 | `configurePed(entity)` | — |
| 361 | `spawnEntry(entry)` | — |
| 389 | `applyPayload(payload)` | — |
| 452 | `currentPayload()` | — |
| 457 | `Npcs.get(npcId)` | — |
| 461 | `Npcs.getByGroup(groupId)` | — |
| 475 | `Npcs.toggleDebug()` | — |
| 488 | `drawDebugLabel(entry, coords, distance)` | — |
| 519 | `Npcs.createPreview(model, groupId, name, description, onCreated)` | — |
| 571 | `Npcs.edit(npcId, onUpdated)` | — |
| 626 | `Npcs.teleportTo(npcId)` | — |
| 635 | `Npcs.setOutline(npcId, enabled)` | — |

### kernel/client/npcs_core.lua

28 linhas na edição de referência.

O módulo importa `kernel.client.npcs`, `kernel.client.menu.npcs`.

### kernel/client/objects.lua

468 linhas na edição de referência.

O arquivo declara `onResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `describeThread(fn)` | — |
| 7 | `subscribe(key,fn)` | — |
| 8 | `listen(name,fn)` | — |
| 53 | `t(key, params)` | — |
| 57 | `notify(description, notifyType)` | — |
| 68 | `vec3(value)` | — |
| 74 | `serialVector(value)` | — |
| 83 | `deleteEntry(entry)` | — |
| 92 | `deleteAll()` | — |
| 98 | `configureSpawned(entity)` | — |
| 105 | `spawnEntry(entry)` | — |
| 128 | `applyPayload(payload)` | — |
| 162 | `currentPayload()` | — |
| 167 | `Objects.getByScene(sceneId)` | — |
| 181 | `Objects.get(objectId)` | — |
| 185 | `Objects.toggleDebug()` | — |
| 200 | `getPropHash(model)` | — |
| 210 | `drawDebugLabel(entry, coords, distance)` | — |
| 244 | `cleanupEditor(entity, deleteEntity)` | — |
| 260 | `startGizmoEditor(entity, title, onDone, deleteOnCancel)` | — |
| 288 | `onFinish(result)` | — |
| 310 | `Objects.createPreview(model, sceneId, onCreated)` | — |
| 352 | `Objects.edit(objectId, onUpdated)` | — |
| 387 | `Objects.teleportTo(objectId)` | — |
| 396 | `Objects.setOutline(objectId, enabled, r, g, b)` | — |

### kernel/client/objects_core.lua

23 linhas na edição de referência.

O módulo importa `kernel.client.objects`, `kernel.client.menu.objects`.

### kernel/client/public_registration.lua

33 linhas na edição de referência.

O módulo importa `kernel.shared.public_registration`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `resolve(path)` | — |
| 7 | `module(path)` | — |
| 27 | `canonical()` | — |

### kernel/client/qb_compat_backend.lua

49 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 24 | `current()` | — |
| 45 | `api.IsCurrent()` | — |
| 46 | `api.Close()` | — |
| 47 | `api.Progress()` | — |

### kernel/client/runtime_core.lua

32 linhas na edição de referência.

O módulo importa `kernel.client.main`, `kernel.client.events`, `kernel.client.loops`, `kernel.client.discord`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 18 | `api.Initialize()` | — |

### kernel/client/runtime_import_context.lua

115 linhas na edição de referência.

O módulo importa `kernel.client.delivery_context`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `copy(t)` | — |
| 8 | `canonical()` | — |
| 13 | `current()` | — |
| 20 | `ref(owner,key)` | — |
| 27 | `ownFactory(holder,key,pending)` | — |
| 32 | `scope.Progress()` | — |
| 40 | `finish(...)` | — |
| 47 | `cleanup(fn,...)` | — |
| 51 | `guard(fn)` | — |
| 52 | `properties(value,seen)` | — |
| 58 | `s.events.listen(name,fn)` | — |
| 66 | `v.Bind(lease,fn)` | — |
| 69 | `pub.publishExport(name,fn)` | — |
| 85 | `run(fn,target)` | — |
| 91 | `api.Install()` | — |
| 95 | `api.Start()` | — |
| 99 | `api.Stop()` | — |
| 104 | `api.Poll()` | — |
| 110 | `api.IsCurrent()` | — |
| 111 | `api.Progress()` | — |

### kernel/client/session.lua

75 linhas na edição de referência.

O arquivo declara `QBCore:Client:OnPlayerLoaded`, `QBCore:Client:OnPlayerUnload`, `IsPlayerLoaded`, `GetCachedState`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name, handler, network)` | — |
| 9 | `describeExport(name, handler)` | — |
| 10 | `thread(handler)` | — |
| 11 | `callback(name, handler)` | — |
| 12 | `network(name, handler)` | — |
| 24 | `refresh(publish)` | — |
| 48 | `Session.snapshot()` | — |
| 53 | `Session.isLoaded()` | — |
| 54 | `Session.isDead()` | — |
| 59 | `Session.refresh()` | — |
| 63 | `Session.setLoaded(loaded)` | — |
| 73 | `api.Initialize()` | — |

### kernel/client/session_core.lua

28 linhas na edição de referência.

O módulo importa `kernel.shared.bridge_cache`, `kernel.client.bridge_cache`, `kernel.client.status`, `kernel.client.session`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 19 | `api.Initialize()` | — |

### kernel/client/shutdown_sequence.lua

108 linhas na edição de referência.

O módulo importa `kernel.shared.shutdown_sequence`, `kernel.client.event_registration`, `kernel.client.callback_registration`, `kernel.client.public_registration`, `kernel.client.state_input_registration`, `kernel.client.subscription_registration`.

O arquivo declara `onResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `copy(t)` | — |
| 17 | `gate(fn)` | — |
| 26 | `resolve(path)` | — |
| 42 | `canonical()` | — |
| 55 | `eventPorts.listen(name,fn)` | — |
| 59 | `eventPorts.remove(token)` | — |
| 66 | `p.Bind(lease,fn)` | — |
| 69 | `properties(value,seen)` | — |
| 76 | `public.publishExport(name,fn)` | — |
| 81 | `public.nativeCommand(name,fn,restricted)` | — |
| 83 | `input.addBag(key,filter,fn)` | — |
| 98 | `setActive(value)` | — |
| 99 | `attach(onOwnStop)` | — |

### kernel/client/skill/runtime.lua

140 linhas na edição de referência.

O arquivo declara `forge-core:client:skills:sync`, `qbx_core:client:collectStatusExtensions`, `QBCore:Client:OnPlayerUnload`, `QBCore:Client:OnPlayerLoaded`, `updateSkill`, `fetchSkills`, `getCurrentSkill`, `getCurrentLevel`, `getSkillInfo`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name,handler,net)` | — |
| 7 | `network(name,handler)` | — |
| 8 | `thread(fn)` | — |
| 9 | `describeExport(name,fn)` | — |
| 17 | `maximum(name)` | — |
| 19 | `effective(name)` | — |
| 30 | `levelFor(definition, xp)` | — |
| 42 | `payload()` | — |
| 57 | `publish()` | — |
| 62 | `update(name, amount)` | — |

### kernel/client/skill/skill_core.lua

16 linhas na edição de referência.

O módulo importa `kernel.client.skill.runtime`.

### kernel/client/spotlights.lua

421 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `describeThread(fn)` | — |
| 7 | `subscribe(key,fn)` | — |
| 31 | `t(key, params)` | — |
| 35 | `notify(description, notifyType)` | — |
| 46 | `vec3(value)` | — |
| 52 | `serialVector(value)` | — |
| 61 | `colorFromRgb(value)` | — |
| 65 | `rgbString(color)` | — |
| 69 | `boolValue(value, fallback)` | — |
| 77 | `direction(origin, target)` | — |
| 93 | `drawLight(light)` | — |
| 118 | `normalizeCachedLight(light)` | — |
| 136 | `applyPayload(payload)` | — |
| 159 | `Spotlights.applyPayload(payload)` | — |
| 163 | `currentPayload()` | — |
| 168 | `setText(text)` | — |
| 174 | `hideText()` | — |
| 178 | `raycastPoint(label, fromPoint)` | — |
| 227 | `editorText(data)` | — |
| 236 | `fineTune(data)` | — |
| 240 | `held(control, delay, interval)` | — |
| 319 | `Spotlights.createLight(groupId, defaults, onFinish)` | — |
| 364 | `Spotlights.editLight(light, onFinish)` | — |

### kernel/client/spotlights_core.lua

23 linhas na edição de referência.

O módulo importa `kernel.client.spotlights`, `kernel.client.menu.spotlights`.

### kernel/client/starterpack.lua

1239 linhas na edição de referência.

O arquivo declara `forge-core:session:changed`, `onResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name,handler,net)` | — |
| 7 | `network(name,handler)` | — |
| 8 | `subscribe(key,handler)` | — |
| 143 | `t(key, params)` | — |
| 147 | `notify(description, notifyType)` | — |
| 158 | `vec3(value)` | — |
| 164 | `serialVector(value)` | — |
| 173 | `trim(value)` | — |
| 178 | `isZeroCoords(coords)` | — |
| 183 | `headingVector(heading)` | — |
| 188 | `rightVector(heading)` | — |
| 193 | `deleteEntity(entity)` | — |
| 205 | `clearRouteBlip()` | — |
| 213 | `clearTarget()` | — |
| 221 | `cleanupScene(keepVehicles)` | — |
| 254 | `configureLamar(ped)` | — |
| 263 | `unlockSceneVehicle(vehicle)` | — |
| 269 | `configureVehicle(vehicle)` | — |
| 283 | `setVehicleRouteLock(vehicle, locked)` | — |
| 295 | `spawnVehicle(model, coords, heading, generation)` | — |
| 346 | `spawnPed(model, coords, heading)` | — |
| 363 | `addLamarTarget()` | — |
| 375 | `canInteract()` | — |
| 378 | `onSelect()` | — |
| 387 | `currentPrologue(payload)` | — |
| 392 | `createScene(payload, generation)` | — |
| 433 | `ensureScene(payload)` | — |
| 442 | `showSubtitle(text, duration)` | — |
| 451 | `scheduleScenePreparation(delay)` | — |
| 486 | `makeRouteBlip(stop)` | — |
| 509 | `stopTrafficOverride()` | — |
| 517 | `startTrafficOverride()` | — |
| 525 | `stopRouteCamera()` | — |
| 533 | `startRouteCamera()` | — |
| 603 | `playCameraFrames(frames)` | — |
| 664 | `keepPlayerInVehicle(vehicle)` | — |
| 679 | `vehicleHasPlayer(vehicle)` | — |
| 691 | `clearSlowTrafficAhead(routeVehicle)` | — |
| 715 | `startAutopilotTask(ped, vehicle, coords, driveSpeed)` | — |
| 725 | `driveToStop(stop, routeIsCurrent)` | — |
| 804 | `finishRoute()` | — |
| 848 | `configuredStops()` | — |
| 861 | `hasRouteRewards(stops)` | — |
| 871 | `runPrologueRoute(stops)` | — |
| 876 | `routeIsCurrent()` | — |
| 972 | `Starterpack.preparePrologue()` | — |
| 1023 | `Starterpack.startPrologue()` | — |
| 1027 | `openKeyframeHelp(count)` | — |
| 1041 | `closeKeyframeHelp()` | — |
| 1045 | `dirFromRot(rot)` | — |
| 1052 | `normalize(value)` | — |
| 1058 | `editorFrame(camPos, camRot, camFov, duration)` | — |
| 1071 | `editorControlJustPressed(control)` | — |
| 1075 | `Starterpack.openStopKeyframer(stop)` | — |
| 1101 | `Starterpack.editorAddFrame()` | — |

### kernel/client/starterpack_core.lua

26 linhas na edição de referência.

O módulo importa `kernel.client.starterpack`, `kernel.client.menu.starterpack`.

### kernel/client/state_input_registration.lua

66 linhas na edição de referência.

O módulo importa `kernel.shared.state_input_registration`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `resolve(path)` | — |
| 7 | `remember(path)` | — |
| 11 | `copy(value)` | — |
| 15 | `equal(a,b)` | — |
| 20 | `capture(list)` | — |
| 23 | `snapshot(list)` | — |
| 26 | `collect(path,field,entity,target)` | — |
| 46 | `canonical()` | — |
| 55 | `prepare()` | — |

### kernel/client/status.lua

479 linhas na edição de referência.

O arquivo declara `qbx_core:client:setDeathPoseOverride`, `qbx_core:client:statusUpdated`, `qbx_core:client:applyStatusEffects`, `qbx_core:client:setStatus`, `qbx_core:client:addStatus`, `qbx_core:client:refreshNativeStatus`, `forge-hud:client:seatbeltChanged`, `QBCore:Client:OnPlayerLoaded`, `QBCore:Client:OnPlayerUnload`, `onResourceStop`, `qbx_core:client:getStatusSnapshot`, `GetStatus`, `GetStatusSnapshot`, `SetStatus`, `AddStatus`, `AddStatuses`, `FlushStatusSnapshot`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name, handler, network)` | — |
| 9 | `describeExport(name, handler)` | — |
| 10 | `thread(handler)` | — |
| 11 | `callback(name, handler)` | — |
| 12 | `network(name, handler)` | — |
| 82 | `clamp(value)` | — |
| 87 | `normalizeDelta(value)` | — |
| 93 | `healthPercent(ped)` | — |
| 101 | `nativeHealth(ped, percent)` | — |
| 107 | `snapshot()` | — |
| 118 | `persistenceSnapshot(includeCharacterState)` | — |
| 145 | `publish(changes, reason)` | — |
| 170 | `applyNative(key, value)` | — |
| 186 | `restorePersistedDeath()` | — |
| 200 | `shouldKeepPlayerDead()` | — |
| 209 | `disableDeadPlayerControls()` | — |
| 238 | `applyValues(values, mode, shouldApplyNative, reason)` | — |
| 259 | `flush(reason)` | — |
| 346 | `stressAllowed()` | — |
| 455 | `GetStatus(key)` | — |
| 460 | `SetStatus(key, value)` | — |
| 464 | `AddStatus(key, value)` | — |
| 468 | `AddStatuses(values)` | — |

### kernel/client/stores.lua

263 linhas na edição de referência.

O arquivo declara `pr_bridge:client:OnPlayerLoaded`, `onClientResourceStop`, `onClientResourceStart`, `onResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `describeThread(fn)` | — |
| 6 | `listen(name,handler)` | — |
| 7 | `subscribe(key,handler)` | — |
| 32 | `t(key, params)` | — |
| 36 | `notify(data)` | — |
| 47 | `coordsVector(value)` | — |
| 53 | `currentCitizenId()` | — |
| 59 | `hasStoreAccess(store)` | — |
| 72 | `clearZones()` | — |
| 82 | `clearBlips()` | — |
| 90 | `createBlip(store, coords)` | — |
| 107 | `addStoreZone(store, point, pointIndex)` | — |
| 119 | `onSelect()` | — |
| 129 | `openStorefront()` | — |
| 143 | `canInteract()` | — |
| 154 | `canInteract()` | — |
| 177 | `equal(a, b)` | — |
| 187 | `sameZones(previous, nextPayload)` | — |
| 200 | `Stores.refresh(payload)` | — |

### kernel/client/stores_core.lua

32 linhas na edição de referência.

O módulo importa `kernel.client.stores`, `kernel.client.menu.stores`.

### kernel/client/subscription_registration.lua

39 linhas na edição de referência.

O módulo importa `kernel.shared.subscription_registration`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `resolve(path)` | — |
| 7 | `remember(path)` | — |
| 26 | `canonical()` | — |

### kernel/client/vinewood.lua

134 linhas na edição de referência.

O arquivo declara `onResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `describeThread(fn)` | — |
| 7 | `subscribe(key,fn)` | — |
| 8 | `listen(name,fn)` | — |
| 30 | `deleteLetters()` | — |
| 41 | `hexToRgb(color)` | — |
| 47 | `applyTextureColor(color)` | — |
| 63 | `createLetter(modelName, coords, heading)` | — |
| 81 | `applySettings(settings)` | — |
| 109 | `currentSettings()` | — |

### kernel/client/vinewood_core.lua

23 linhas na edição de referência.

O módulo importa `kernel.client.vinewood`, `kernel.client.menu.vinewood`.

### kernel/client/worker_context.lua

124 linhas na edição de referência.

O módulo importa `kernel.client.assembly_core`, `kernel.client.domain_assembly`, `kernel.client.initialization_sequence`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `copy(t)` | — |
| 14 | `resolve(path)` | — |
| 23 | `checkTree(value,nodes)` | — |
| 33 | `canonical()` | — |
| 56 | `collect(path,native)` | — |
| 94 | `api.Start()` | — |
| 115 | `api.Close()` | — |
| 119 | `api.Progress()` | — |
| 120 | `api.Describe()` | — |

### kernel/client/world_core.lua

30 linhas na edição de referência.

O módulo importa `kernel.shared.world_state`, `kernel.client.density`, `kernel.client.menu.density`, `kernel.client.menu.weather`.
