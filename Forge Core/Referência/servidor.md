# Servidor — serviços e armazenamento

[Voltar ao mapa](../09-mapa-de-fontes.md)

### kernel/server/access_core.lua

35 linhas na edição de referência.

O módulo importa `kernel.config.forge_whitelist`, `kernel.config.forge_afk`, `kernel.server.whitelist.service`, `kernel.server.afk.service`, `kernel.server.whitelist.callbacks`, `kernel.server.afk.callbacks`.

### kernel/server/afk/callbacks.lua

20 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `describeCallback(name,handler)` | — |

### kernel/server/afk/service.lua

253 linhas na edição de referência.

O arquivo declara `playerDropped`, `pr_bridge:server:OnPlayerUnloaded`, `pr_bridge:server:OnPlayerLoaded`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `listen(name,handler)` | — |
| 36 | `debug(level, message)` | — |
| 48 | `notify(source, data)` | — |
| 69 | `readJson(path, fallback)` | — |
| 73 | `writeJson(path, data)` | — |
| 77 | `boolValue(value, fallback)` | — |
| 85 | `normalizeSettings(settings)` | — |
| 98 | `canManage(source)` | — |
| 107 | `resetPlayer(source)` | — |
| 113 | `isPlayerLoggedIn(source)` | — |
| 117 | `isSamePosition(left, right)` | — |
| 123 | `formatWarning(seconds)` | — |
| 135 | `processPlayer(source)` | — |
| 184 | `Service.canManage(source)` | — |
| 188 | `Service.getSettings()` | — |
| 192 | `Service.load()` | — |
| 197 | `Service.save(source, settings)` | — |
| 218 | `Service.start()` | — |

### kernel/server/assembly_core.lua

106 linhas na edição de referência.

O módulo importa `kernel.server.character_slots`, `kernel.server.session_core`, `kernel.server.lifecycle_core`, `kernel.server.runtime_core`, `kernel.server.character_core`, `kernel.server.jobs.catalog_core`, `kernel.server.jobs.service_core`, `kernel.server.jobs.payments_core`, `kernel.server.jobs.business_core`, `kernel.server.inventory.inventory_core`, `kernel.server.inventory.consumption_core`, `kernel.server.weapon.weapon_core`, `kernel.server.jobs.transport_core`, `kernel.config.forge_character_slots`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 17 | `copy(value)` | — |
| 44 | `canonical()` | — |
| 49 | `stage(name,value)` | — |
| 57 | `slotPorts.getPlayer(...)` | — |
| 58 | `slotPorts.logout(...)` | — |
| 68 | `previewSource()` | — |
| 75 | `characterPorts.previewsReady()` | — |
| 76 | `characterPorts.getPreviews()` | — |

### kernel/server/automedic/automedic_core.lua

29 linhas na edição de referência.

O módulo importa `kernel.config.forge_automedic`, `kernel.server.automedic.service`, `kernel.server.automedic.callbacks`, `kernel.server.forge_session`.

### kernel/server/automedic/callbacks.lua

46 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `describeCallback(name,handler,options)` | — |

### kernel/server/automedic/service.lua

504 linhas na edição de referência.

O arquivo declara `qbx_core:server:onSetMetaData`, `playerDropped`, `QBCore:Server:OnPlayerUnload`, `pr_bridge:server:OnPlayerUnloaded`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `listen(name,handler,net)` | — |
| 9 | `network(name,handler)` | — |
| 21 | `clone(value)` | — |
| 28 | `boolValue(value, fallback)` | — |
| 35 | `finite(value)` | — |
| 39 | `position(value)` | — |
| 44 | `normalizeBed(bed)` | — |
| 60 | `normalizeSettings(settings)` | — |
| 89 | `readSettings()` | — |
| 95 | `writeSettings(settings)` | — |
| 99 | `canManage(source)` | — |
| 107 | `isPedDead(source)` | — |
| 116 | `isDead(source)` | — |
| 131 | `hasBleeding(value)` | — |
| 140 | `classify(source, requested)` | — |
| 155 | `deathAt(source)` | — |
| 167 | `publicStatus(source)` | — |
| 181 | `clearInventory(source)` | — |
| 191 | `chargeTreatment(source, amount)` | — |
| 214 | `refundTreatment(source, account, amount)` | — |
| 222 | `ensureMinimumReviveNeeds(source)` | — |
| 233 | `revive(source, hospital)` | — |
| 242 | `Service.canManage(source)` | — |
| 246 | `Service.getSettings()` | — |
| 250 | `Service.save(source, settings)` | — |
| 260 | `Service.saveBed(source, bed)` | — |
| 272 | `Service.deleteBed(source, id)` | — |
| 281 | `character(source)` | — |
| 287 | `Service.releaseHospital(source, token)` | — |
| 295 | `nearestBed(source)` | — |
| 316 | `Service.getStatus(source)` | — |
| 320 | `Service.reportDeath(source, info)` | — |
| 348 | `Service.requestTreatment(source, requestedCategory)` | — |
| 379 | `Service.completeTreatment(source, token, hospital)` | — |
| 423 | `Service.recoverHospital(source, token, reason)` | — |
| 440 | `Service.cancelTreatment(source, token)` | — |
| 449 | `Service.start()` | — |
| 488 | `clearCharacter(playerSource)` | — |

### kernel/server/banking_context.lua

66 linhas na edição de referência.

O módulo importa `kernel.server.inventory_operations_context`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `copy(t)` | — |
| 8 | `current()` | — |
| 25 | `library(lib)` | — |
| 38 | `lifecycle.events.listen(name,fn)` | — |
| 44 | `run(method,target)` | — |
| 50 | `api.Install()` | — |
| 55 | `api.Start()` | — |
| 59 | `api.Stop()` | — |
| 60 | `api.Poll()` | — |
| 61 | `api.Progress()` | — |

### kernel/server/billboards.lua

360 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `debug(level, message)` | — |
| 23 | `notify(source, data)` | — |
| 35 | `canManage(source)` | — |
| 44 | `clone(value)` | — |
| 48 | `trim(value)` | — |
| 56 | `boolValue(value, fallback)` | — |
| 64 | `numberValue(value, fallback)` | — |
| 68 | `vectorValue(value)` | — |
| 77 | `normalizeGroup(group)` | — |
| 85 | `normalizeBillboard(billboard)` | — |
| 107 | `normalizeState(state)` | — |
| 147 | `readState()` | — |
| 161 | `writeState(state)` | — |
| 166 | `findById(list, id)` | — |
| 173 | `countBillboards(groupId)` | — |
| 184 | `publish()` | — |
| 193 | `Service.getAll()` | — |
| 213 | `Service.load()` | — |
| 219 | `Service.save(draft)` | — |
| 228 | `Service.createGroup(source, name)` | — |
| 250 | `Service.renameGroup(source, groupId, name)` | — |
| 268 | `Service.deleteGroup(source, groupId)` | — |
| 284 | `Service.createBillboard(source, billboard)` | — |
| 303 | `Service.updateBillboard(source, billboardId, changes)` | — |
| 330 | `Service.deleteBillboard(source, billboardId)` | — |
| 345 | `Service.start()` | — |

### kernel/server/billboards_callbacks.lua

35 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `describeCallback(name,handler)` | — |

### kernel/server/billboards_core.lua

19 linhas na edição de referência.

O módulo importa `kernel.config.forge_billboards`, `kernel.server.billboards`, `kernel.server.billboards_callbacks`.

### kernel/server/bootstrap.lua

33 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 15 | `api.Begin()` | — |

### kernel/server/bridge_cache.lua

57 linhas na edição de referência.

O arquivo declara `QBCore:Server:PlayerLoaded`, `QBCore:Server:OnPlayerUnload`, `onResourceStart`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name, handler, network)` | — |
| 9 | `describeExport(name, handler)` | — |
| 10 | `thread(handler)` | — |
| 11 | `callback(name, handler)` | — |
| 18 | `Producer.player(player, reason, connected)` | — |
| 30 | `Producer.session(src, data)` | — |
| 36 | `Producer.logout(src, reason)` | — |

### kernel/server/callback_registration.lua

46 linhas na edição de referência.

O módulo importa `kernel.shared.callback_registration`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 13 | `resolve(path)` | — |
| 20 | `canonical()` | — |
| 36 | `cleanup()` | — |

### kernel/server/callback_security.lua

185 linhas na edição de referência.

O arquivo declara `playerDropped`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name, handler)` | — |
| 7 | `isPlayerAceAllowed(source, permission)` | — |
| 31 | `markAdmin(callbacks)` | — |
| 37 | `markSelected(callbacks, keys)` | — |
| 94 | `canManage(source)` | — |
| 102 | `payloadSize(...)` | — |
| 108 | `consume(source, name, limit, window)` | — |
| 122 | `deny(source, name, reason)` | — |
| 127 | `Security.register(name, handler, options)` | — |
| 169 | `Security.getRegistrations()` | — |

### kernel/server/character.lua

124 linhas na edição de referência.

O arquivo declara `qbx_core:server:getCharacters`, `qbx_core:server:getPreviewPedData`, `qbx_core:server:loadCharacter`, `qbx_core:server:createCharacter`, `qbx_core:server:deleteCharacter`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 20 | `callback(name, handler)` | — |
| 21 | `network(name, handler)` | — |
| 24 | `giveStarterItems(source)` | — |
| 46 | `characterPreviews()` | — |

### kernel/server/character_admin.lua

292 linhas na edição de referência.

O arquivo declara `GetCharacterPreviews`, `forge-core:server:inventory:reloaded`, `playerDropped`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `describeExport(name,handler)` | — |
| 9 | `listen(name,handler)` | — |
| 15 | `finiteNumber(value)` | — |
| 21 | `animationCatalog()` | — |
| 29 | `normalizePreview(data)` | — |
| 38 | `publishPreviews()` | — |
| 54 | `savePreviews(draft)` | — |
| 62 | `loadPreviews()` | — |
| 75 | `notify(source, description, kind)` | — |
| 85 | `localCall(name, ...)` | — |
| 98 | `ensureItem()` | — |
| 125 | `useItem(source, itemData)` | — |
| 159 | `Service.getSettings()` | — |
| 165 | `Service.getPreviews()` | — |
| 176 | `Service.savePreview(index, data)` | — |
| 192 | `Service.deletePreview(index)` | — |
| 200 | `Service.saveSettings(settings)` | — |
| 204 | `Service.getPlayer(target)` | — |
| 231 | `Service.setPlayerSlot(target, slot, unlocked)` | — |
| 237 | `Service.getOwnCharacters(source)` | — |
| 251 | `Service.logout(source)` | — |
| 269 | `Service.start()` | — |

### kernel/server/character_admin_callbacks.lua

55 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `describeCallback(name,handler,options)` | — |

### kernel/server/character_admin_core.lua

45 linhas na edição de referência.

O módulo importa `kernel.config.forge_character_slots`, `kernel.server.character_admin`, `kernel.server.character_admin_callbacks`, `kernel.server.vip.callbacks`, `kernel.server.inventory.usable_registry`.

### kernel/server/character_core.lua

25 linhas na edição de referência.

O módulo importa `kernel.server.character`, `kernel.server.document_items`.

### kernel/server/character_slots.lua

355 linhas na edição de referência.

O arquivo declara `GetCharacterSlotSettings`, `SetCharacterSlotSettings`, `GetCharacterSlotState`, `CanUnlockCharacterSlots`, `UnlockCharacterSlots`, `SetCharacterSlotUnlocked`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 15 | `describeExport(name, handler)` | — |
| 34 | `boolValue(value, fallback)` | — |
| 41 | `trim(value)` | — |
| 45 | `normalizeStarterItems(items)` | — |
| 60 | `normalizeSettings(value)` | — |
| 80 | `ensureTables()` | — |
| 106 | `getSettings()` | — |
| 119 | `getUserId(source)` | — |
| 125 | `getCharacters(source)` | — |
| 132 | `purchasedSlots(userId)` | — |
| 139 | `blockedSlots(userId)` | — |
| 146 | `highestCharacterSlot(characters)` | — |
| 155 | `validDate(year, month, day)` | — |
| 163 | `Service.getSettings()` | — |
| 167 | `Service.saveSettings(value)` | — |
| 177 | `Service.getState(source)` | — |
| 215 | `Service.validateAge(birthdate)` | — |
| 230 | `Service.canCreate(source, cid, data)` | — |
| 248 | `Service.recordTermsAcceptance(source)` | — |
| 257 | `Service.unlock(source, requested)` | — |
| 286 | `Service.hasAvailableSlot(source)` | — |
| 297 | `Service.setSpecificSlot(source, slot, unlocked)` | — |
| 325 | `Service.canLoad(source, character)` | — |
| 335 | `Service.handleCharacterDeleted(playerEntity)` | — |

### kernel/server/commands.lua

520 linhas na edição de referência.

O arquivo declara `tp`, `tpm`, `togglepvp`, `addpermission`, `removepermission`, `openserver`, `closeserver`, `car`, `dv`, `givemoney`, `setmoney`, `job`, `setjob`, `changejob`, `addjob`, `removejob`, `gang`, `setgang`, `ooc`, `me`, `id`, `logout`, `deletechar`, `optin`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `describeExport(name, handler)` | — |
| 8 | `network(name, handler)` | — |
| 34 | `describeCommand(name, options, handler, externalOwner, isEnabled)` | — |
| 40 | `api.Initialize()` | — |
| 47 | `isResourceStarted(resource)` | — |
| 52 | `removeTemporaryVehicleKey(source, vehicle)` | — |

### kernel/server/compat.lua

80 linhas na edição de referência.

O arquivo declara `CompatCreateJob`, `CompatRefreshJobs`, `CompatRefreshJob`, `CompatAddItems`, `CompatRefreshItems`, `CompatIsPaycheckEnabled`, `CompatTogglePaycheck`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `describeExport(name, handler)` | — |
| 9 | `trusted()` | — |
| 14 | `player(source)` | — |

### kernel/server/configuration_context.lua

120 linhas na edição de referência.

O módulo importa `kernel.config.shared`, `kernel.config.server`, `kernel.server.vehicle_integration_context`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `copy(t)` | — |
| 6 | `branch(root,path)` | — |
| 16 | `current()` | — |
| 36 | `ref(owner,key)` | — |
| 48 | `central.runtime.removeKeyItem(...)` | — |
| 53 | `central.lifecycle.disablePersistence(...)` | — |
| 58 | `p.createVehicles(bindings)` | — |
| 60 | `b.isCurrent()` | — |
| 63 | `guard(fn)` | — |
| 70 | `owner.Bind(lease,fn)` | — |
| 72 | `properties(value,seen)` | — |
| 79 | `pub.publishExport(name,fn)` | — |
| 86 | `life.events.listen(name,fn)` | — |
| 97 | `run(method,target)` | — |
| 103 | `api.Install()` | — |
| 108 | `api.Start()` | — |
| 112 | `api.Stop()` | — |
| 113 | `api.Poll()` | — |
| 114 | `api.IsCurrent()` | — |
| 115 | `api.Progress()` | — |

### kernel/server/database_backup.lua

179 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name,handler)` | — |
| 21 | `debug(level, message)` | — |
| 33 | `canManage(source)` | — |
| 44 | `saveHistory(draft)` | — |
| 48 | `addHistory(entry)` | — |
| 65 | `normalizeHistory(value)` | — |
| 80 | `Service.canManage(source)` | — |
| 84 | `Service.start()` | — |
| 95 | `Service.getHistory(source)` | — |
| 105 | `Service.create(source, mode)` | — |

### kernel/server/database_backup_callbacks.lua

15 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `describeCallback(name,handler)` | — |

### kernel/server/delivery_context.lua

146 linhas na edição de referência.

O módulo importa `kernel.server.media_context`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `copy(t)` | — |
| 4 | `branch(root,path)` | — |
| 9 | `canonical()` | — |
| 14 | `current()` | — |
| 34 | `ref(owner,key)` | — |
| 39 | `library(lib)` | — |
| 43 | `native(n)` | — |
| 58 | `ownFactory(holder,key,pending)` | — |
| 64 | `scope.Snapshot()` | — |
| 72 | `finish(...)` | — |
| 77 | `cleanup(fn,...)` | — |
| 81 | `guard(fn)` | — |
| 82 | `properties(value,seen)` | — |
| 87 | `public(value)` | — |
| 95 | `v.Bind(lease,fn)` | — |
| 98 | `life.events.listen(name,fn)` | — |
| 116 | `run(fn,target)` | — |
| 122 | `api.Install()` | — |
| 126 | `api.Start()` | — |
| 130 | `api.Stop()` | — |
| 135 | `api.Poll()` | — |
| 141 | `api.IsCurrent()` | — |
| 142 | `api.Progress()` | — |

### kernel/server/density.lua

258 linhas na edição de referência.

O arquivo declara `entityCreating`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name,handler)` | — |
| 21 | `debug(level, message)` | — |
| 33 | `notify(source, data)` | — |
| 45 | `canManage(source)` | — |
| 54 | `clone(value, seen)` | — |
| 70 | `mergeDefaults(defaults, value)` | — |
| 85 | `boolValue(value, fallback)` | — |
| 93 | `densityValue(value)` | — |
| 100 | `budgetValue(value)` | — |
| 107 | `normalizeList(list)` | — |
| 120 | `normalizeAreas(areas)` | — |
| 143 | `normalizeSettings(settings)` | — |
| 172 | `readJson(path, fallback)` | — |
| 176 | `writeJson(path, data)` | — |
| 180 | `updateBlockedModels()` | — |
| 191 | `publish()` | — |
| 196 | `Service.canManage(source)` | — |
| 200 | `Service.getSettings()` | — |
| 204 | `Service.load()` | — |
| 211 | `Service.save(source, settings)` | — |
| 230 | `Service.start()` | — |

### kernel/server/density_callbacks.lua

14 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `describeCallback(name,handler)` | — |

### kernel/server/document_items.lua

45 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `DocumentItems.get()` | — |

### kernel/server/domain_assembly.lua

127 linhas na edição de referência.

O módulo importa `kernel.server.assembly_core`, `kernel.helpers`, `kernel.server.multijob.multijob_core`, `kernel.server.staff.staff_core`, `kernel.server.skill.skill_core`, `kernel.server.automedic.automedic_core`, `kernel.server.access_core`, `kernel.server.server_settings_core`, `kernel.server.world_core`, `kernel.server.vehicle_core`, `kernel.server.vinewood_core`, `kernel.server.objects_core`, `kernel.server.npcs_core`, `kernel.server.spotlights_core`, `kernel.server.billboards_core`, `kernel.server.stores_core`, `kernel.server.farms_core`, `kernel.server.starterpack_core`, `kernel.server.player_admin_core`, `kernel.server.character_admin_core`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 27 | `copy(value)` | — |
| 53 | `canonical()` | — |
| 58 | `ready()` | — |
| 59 | `localLib()` | — |
| 71 | `stage(name,value)` | — |
| 72 | `bind(name,ctor,direct)` | — |
| 105 | `validate(entry)` | — |
| 110 | `collect(list)` | — |

### kernel/server/event_registration.lua

44 linhas na edição de referência.

O módulo importa `kernel.shared.event_registration`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `resolve(path)` | — |
| 7 | `include(path,first,field,net)` | — |
| 36 | `canonical()` | — |

### kernel/server/events.lua

331 linhas na edição de referência.

O arquivo declara `chatMessage`, `playerJoining`, `qbx_core:server:requestGlobalState`, `playerDropped`, `txAdmin:events:scheduledRestart`, `txAdmin:events:serverShuttingDown`, `onResourceStop`, `playerConnecting`, `onResourceStart`, `QBCore:Server:CloseServer`, `QBCore:Server:OpenServer`, `QBCore:ToggleDuty`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `listen(name, handler, network)` | — |
| 8 | `network(name, handler)` | — |
| 9 | `describeExport(name, handler)` | — |
| 106 | `ownsSession()` | — |
| 151 | `getIdentifiers(source)` | — |
| 170 | `onPlayerConnecting(eventSource, name, _, deferrals)` | — |
| 174 | `finish(...)` | — |

### kernel/server/farms.lua

618 linhas na edição de referência.

O arquivo declara `playerDropped`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `listen(name,handler)` | — |
| 19 | `debug(level, message)` | — |
| 29 | `notify(source, data)` | — |
| 41 | `trim(value)` | — |
| 47 | `clone(value)` | — |
| 51 | `boolValue(value, fallback)` | — |
| 59 | `numberValue(value, fallback)` | — |
| 63 | `normalizeId(value, fallback)` | — |
| 70 | `vectorValue(value)` | — |
| 79 | `canManage(source)` | — |
| 85 | `gradeLevel(group)` | — |
| 91 | `canUseFarm(source, farm)` | — |
| 105 | `itemExists(name)` | — |
| 114 | `itemLabel(name)` | — |
| 122 | `addItem(source, name, count, metadata)` | — |
| 134 | `hasTool(source, required)` | — |
| 158 | `consumeTool(source, required)` | — |
| 180 | `normalizeAnimation(animation)` | — |
| 194 | `normalizeExtra(extra, index)` | — |
| 204 | `normalizeFarmItem(item, index)` | — |
| 249 | `normalizeFarm(farm)` | — |
| 274 | `normalizeState(state)` | — |
| 301 | `playerCitizenId(source)` | — |
| 312 | `usageKey(source, farmId, item)` | — |
| 318 | `activeRouteKey(source, farmId, itemId)` | — |
| 322 | `currentDay()` | — |
| 326 | `checkUsageLimit(source, farmId, item)` | — |
| 347 | `registerUsage(source, farmId, item, draft)` | — |
| 358 | `readState()` | — |
| 366 | `writeState(state, frequent)` | — |
| 371 | `findFarm(farmId, state)` | — |
| 378 | `findItem(farm, itemId)` | — |
| 385 | `publish()` | — |
| 389 | `Service.getAll()` | — |
| 397 | `Service.getGroups(source, groupType)` | — |
| 408 | `Service.getItems(source)` | — |
| 443 | `Service.getVehicles(source)` | — |
| 476 | `Service.load()` | — |
| 482 | `Service.save(draft)` | — |
| 491 | `Service.saveSettings(source, settings)` | — |
| 499 | `Service.createFarm(source, farm)` | — |
| 511 | `Service.updateFarm(source, farmId, farm)` | — |
| 524 | `Service.deleteFarm(source, farmId)` | — |
| 535 | `Service.startRoute(source, farmId, itemId)` | — |
| 563 | `Service.finishRoute(source, farmId, itemId)` | — |
| 568 | `Service.collect(source, farmId, itemId)` | — |
| 595 | `Service.start()` | — |

### kernel/server/farms_callbacks.lua

50 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `describeCallback(name,handler)` | — |

### kernel/server/farms_core.lua

30 linhas na edição de referência.

O módulo importa `kernel.config.forge_farms`, `kernel.server.farms`, `kernel.server.farms_callbacks`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 15 | `kernel.GetPlayerData(source)` | — |

### kernel/server/forge_session.lua

39 linhas na edição de referência.

O arquivo declara `pr_bridge:server:OnPlayerLoaded`, `pr_bridge:server:OnPlayerUnloaded`, `playerDropped`, `onResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name,handler)` | — |
| 7 | `playerData(src)` | — |
| 11 | `Session.isLoaded(src)` | — |
| 19 | `Session.character(src)` | — |

### kernel/server/framework_backend.lua

47 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 15 | `resolve(path)` | — |
| 24 | `canonical()` | — |
| 42 | `api.Describe()` | — |
| 43 | `api.IsCurrent()` | — |
| 44 | `api.Close()` | — |
| 45 | `api.Progress()` | — |

### kernel/server/functions.lua

455 linhas na edição de referência.

O arquivo declara `GetBucketObjects`, `SetPlayerBucket`, `SetEntityBucket`, `GetPlayersInBucket`, `GetEntitiesInBucket`, `CreateUseableItem`, `CanUseItem`, `IsWhitelisted`, `AddPermission`, `RemovePermission`, `HasPermission`, `GetPermission`, `IsOptin`, `ToggleOptin`, `IsPlayerBanned`, `Notify`, `GetCoreVersion`, `ExploitBan`, `HasPrimaryGroup`, `HasGroup`, `GetGroups`, `GetPlayersData`, `SearchPlayers`, `IsGradeBoss`, `GetGroupMembers`, `DeleteVehicle`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `listen(name, handler, network)` | — |
| 8 | `network(name, handler)` | — |
| 9 | `describeExport(name, handler)` | — |
| 46 | `GetBucketObjects()` | — |
| 56 | `SetPlayerBucket(source, bucket)` | — |
| 71 | `SetEntityBucket(entity, bucket)` | — |
| 84 | `GetPlayersInBucket(bucket)` | — |
| 104 | `GetEntitiesInBucket(bucket)` | — |
| 124 | `CreateUseableItem(item, data)` | — |
| 132 | `CanUseItem(item)` | — |
| 141 | `IsWhitelisted(source)` | — |
| 154 | `AddPermission(source, permission)` | — |
| 170 | `RemovePermission(source, permission)` | — |
| 205 | `HasPermission(source, permission)` | — |
| 224 | `GetPermission(source)` | — |
| 243 | `IsOptin(source)` | — |
| 255 | `ToggleOptin(source)` | Opt in or out of admin reports |
| 269 | `IsPlayerBanned(source)` | — |
| 300 | `Notify(source, text, notifyType, duration, subTitle, notifyPosition, notifyStyle, notifyIcon, notifyIconColor)` | — |
| 330 | `GetCoreVersion(InvokingResource)` | — |
| 343 | `ExploitBan(playerId, origin)` | — |
| 371 | `HasPrimaryGroup(source, filter)` | — |
| 381 | `HasGroup(source, filter)` | — |
| 390 | `GetGroups(source)` | — |
| 398 | `getPlayersData()` | — |
| 410 | `searchPlayerEntities(filters)` | — |
| 430 | `isGradeBoss(group, grade)` | — |
| 438 | `getGroupMembers(group, type)` | — |
| 446 | `DeleteVehicle(vehicle)` | Disables persistence before deleting a vehicle, then deletes it. |

### kernel/server/groups.lua

439 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 40 | `escapeQuotes(str)` | Removes any quotes to ensure functionality |
| 58 | `convertGroupsToPlainText(groupTable, type)` | — |
| 129 | `CreateJob(jobName, job, commitToFile)` | Adds or updates a job entry in shared/jobs.lua. If the job already exists, it will be overwritten. @param jobName string The unique name of the job. @param job table The job data containing relevant job propert |
| 164 | `CreateJobs(newJobs, commitToFile)` | Adds or updates multiple jobs in shared/jobs.lua. Calls CreateJob for each job in the provided table. @param newJobs table<string, table> A table where keys are job names and values are job data tables. @param  |
| 203 | `RemoveJob(jobName, commitToFile)` | — |
| 228 | `CreateGangs(newGangs, commitToFile)` | Adds or overwrites gangs in shared/gangs.lua |
| 248 | `RemoveGang(gangName, commitToFile)` | — |
| 272 | `GetJobs()` | — |
| 279 | `GetGangs()` | — |
| 287 | `GetJob(name)` | — |
| 295 | `GetGang(name)` | — |
| 304 | `upsertJobData(name, data, commitToFile)` | — |
| 332 | `upsertGangData(name, data, commitToFile)` | — |
| 355 | `upsertJobGrade(name, grade, data, commitToFile)` | — |
| 375 | `upsertGangGrade(name, grade, data, commitToFile)` | — |
| 394 | `removeJobGrade(name, grade, commitToFile)` | — |
| 413 | `removeGangGrade(name, grade, commitToFile)` | — |

### kernel/server/initialization_sequence.lua

46 linhas na edição de referência.

O módulo importa `kernel.shared.initialization_sequence`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `resolve(path)` | — |
| 7 | `remember(path)` | — |
| 8 | `step(path)` | — |
| 19 | `service(name)` | — |
| 27 | `canonical()` | — |

### kernel/server/inventory/callbacks.lua

61 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `describeCallback(name,handler)` | — |

### kernel/server/inventory/consumables.lua

164 linhas na edição de referência.

O arquivo declara `consumables:server:setHunger`, `consumables:server:addHunger`, `consumables:server:setThirst`, `consumables:server:addThirst`, `SetHunger`, `AddHunger`, `SetThirst`, `AddThirst`, `setHunger`, `addHunger`, `setThirst`, `addThirst`, `forge-core:server:inventory:reloaded`, `playerDropped`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `listen(name, handler)` | — |
| 8 | `network(name, handler)` | — |
| 9 | `describeExport(name, handler)` | — |
| 13 | `clamp(value, minimum, maximum)` | — |
| 17 | `randomRange(range)` | — |
| 25 | `applyVitals(source, interaction)` | — |
| 45 | `itemUse(source, itemData)` | — |
| 85 | `Service.refreshItem(name)` | — |
| 95 | `Service.refreshAll()` | — |
| 100 | `setStatus(source, key, value)` | — |
| 107 | `addStatus(source, key, value)` | — |
| 140 | `registerSpecial(name, advanced)` | — |
| 153 | `Service.Initialize()` | — |

### kernel/server/inventory/consumption_core.lua

20 linhas na edição de referência.

O módulo importa `kernel.server.inventory.usable_registry`, `kernel.server.inventory.consumables`.

### kernel/server/inventory/inventory_core.lua

25 linhas na edição de referência.

O módulo importa `kernel.config.forge_inventory`, `kernel.server.inventory.service`, `kernel.server.inventory.callbacks`.

### kernel/server/inventory/service.lua

1058 linhas na edição de referência.

O arquivo declara `onResourceStart`, `CanUseInventoryItem`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `listen(name,handler)` | — |
| 8 | `describeExport(name,handler)` | — |
| 21 | `notify(source, data)` | — |
| 33 | `canManage(source)` | — |
| 45 | `clone(value, seen)` | — |
| 61 | `decodeJson(path, fallback)` | — |
| 65 | `saveJson(path, data)` | — |
| 69 | `bumpRevision()` | — |
| 73 | `trim(value)` | — |
| 77 | `normalizeItemName(name)` | — |
| 82 | `normalizeOxName(name)` | — |
| 86 | `normalizeAccessList(list)` | — |
| 107 | `normalizeVipAccess(values)` | — |
| 121 | `normalizeAccess(access)` | — |
| 162 | `playerData(source)` | — |
| 171 | `hasGroup(source, groupType, groupName, grade)` | — |
| 200 | `checkAccess(source, entry)` | — |
| 230 | `normalizeFileName(name)` | — |
| 236 | `isUrl(value)` | — |
| 241 | `extensionFromUrl(url)` | — |
| 251 | `listMap(map)` | — |
| 269 | `syncItem(name, item)` | — |
| 287 | `syncAllItems()` | — |
| 293 | `syncInventoryEntry(group, name, entry)` | — |
| 323 | `syncAllWeaponInventory()` | — |
| 333 | `clamp(value, minimum, maximum)` | — |
| 338 | `normalizeRange(value)` | — |
| 346 | `normalizeVector(value)` | — |
| 355 | `getGrantDefinition(kind, name)` | — |
| 387 | `Service.getGiveCatalog(source)` | — |
| 398 | `append(kind, entries)` | — |
| 428 | `Service.give(source, target, kind, name, count)` | — |
| 479 | `normalizeProps(props)` | — |
| 498 | `normalizeInteraction(value)` | — |
| 547 | `legacyInteraction(data)` | — |
| 576 | `normalizeItem(data, fallbackName)` | — |
| 632 | `normalizeInventoryEntry(data, fallbackName, defaults)` | — |
| 651 | `loadInventoryFile()` | — |
| 661 | `saveInventoryFile(draft)` | — |
| 665 | `Service.canManage(source)` | — |
| 669 | `Service.getItem(name)` | — |
| 673 | `migrateLegacyInteractions()` | — |
| 685 | `Service.reload()` | — |
| 700 | `Service.saveItems(draft)` | — |
| 704 | `Service.getPayload()` | — |
| 713 | `Service.canUseItem(source, itemName)` | — |
| 739 | `Service.upsertItem(source, itemData)` | — |
| 762 | `Service.addCompatibilityItems(items)` | — |
| 794 | `Service.deleteItem(source, name)` | — |
| 812 | `Service.setItemActive(source, name, active)` | — |
| 831 | `upsertInventoryEntry(source, group, defaults, data)` | — |
| 850 | `deleteInventoryEntry(source, group, name)` | — |
| 869 | `setInventoryEntryActive(source, group, name, active)` | — |
| 889 | `Service.upsertAmmo(source, data)` | — |
| 893 | `Service.deleteAmmo(source, name)` | — |
| 897 | `Service.setAmmoActive(source, name, active)` | — |
| 901 | `Service.upsertComponent(source, data)` | — |
| 905 | `Service.deleteComponent(source, name)` | — |
| 909 | `Service.setComponentActive(source, name, active)` | — |
| 913 | `parseSnippet(snippet)` | — |
| 931 | `T(key)` | — |
| 932 | `vec3(x, y, z)` | — |
| 933 | `vector3(x, y, z)` | — |
| 945 | `Service.parseDefinition(source, kind, snippet)` | — |
| 1037 | `Service.Initialize()` | — |

### kernel/server/inventory/usable_registry.lua

144 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `debugUsable(options, level, message)` | — |
| 18 | `safeUseItemCallback(item, cb, source, itemData)` | — |
| 35 | `api.RegisterUsableItem(item, cb, options)` | — |
| 43 | `dispatchUse(source, itemData)` | — |
| 69 | `handleUse(payload)` | — |

### kernel/server/inventory_context.lua

78 linhas na edição de referência.

O módulo importa `kernel.server.startup_context`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `copy(t)` | — |
| 8 | `current()` | — |
| 24 | `library(lib)` | — |
| 47 | `p.lifecycle.events.listen(name,fn)` | — |
| 56 | `api.Install()` | — |
| 64 | `api.Start()` | — |
| 71 | `api.Stop()` | — |
| 72 | `api.Poll()` | — |
| 73 | `api.Progress()` | — |

### kernel/server/inventory_operations_context.lua

85 linhas na edição de referência.

O módulo importa `kernel.server.inventory_context`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `copy(t)` | — |
| 8 | `current()` | — |
| 24 | `library(lib)` | — |
| 57 | `lifecycle.events.listen(name,fn)` | — |
| 63 | `run(method,target)` | — |
| 69 | `api.Install()` | — |
| 74 | `api.Start()` | — |
| 78 | `api.Stop()` | — |
| 79 | `api.Poll()` | — |
| 80 | `api.Progress()` | — |

### kernel/server/jobs/business.lua

875 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 15 | `logBusiness(level, message)` | — |
| 32 | `boolValue(value)` | — |
| 39 | `normalizeId(value)` | — |
| 46 | `clone(value)` | — |
| 50 | `getGroup(groupType, groupName)` | — |
| 55 | `gradeLevel(groupData)` | — |
| 61 | `playerGroup(playerData, groupType)` | — |
| 66 | `getGradeData(group, level)` | — |
| 71 | `hasActiveGroup(source, groupType, groupName, minGrade)` | — |
| 87 | `canManageGroup(source, groupType, group)` | — |
| 97 | `canBossGroup(source, groupType, group)` | — |
| 107 | `coordsVector(coords)` | — |
| 114 | `getStation(group, stationId)` | — |
| 125 | `getPointFromList(list, pointId, onlyShop)` | — |
| 135 | `getScopedPoint(group, stationId, key, pointId, onlyShop)` | — |
| 143 | `shopId(groupType, groupName, stationId, point, forcedAccessMode)` | — |
| 149 | `itemName(item)` | — |
| 153 | `itemLabel(name)` | — |
| 167 | `shopStockCount(shop, item)` | — |
| 172 | `buildShopInventory(shop)` | — |
| 192 | `addSocietyRevenue(accountName, amount, accountLabel)` | — |
| 241 | `handleShopPurchase(success, payload)` | — |
| 293 | `validateShopOpen(payload)` | — |
| 313 | `registerOpenShopHook()` | — |
| 324 | `registerPurchaseHook()` | — |
| 339 | `registerShop(group, station, shop, accessMode)` | — |
| 369 | `Business.registerAll()` | — |
| 407 | `Business.openShop(source, groupType, groupName, stationId, pointId)` | — |
| 434 | `Business.getSupplyItems(source, groupType, groupName, stationId, pointId)` | — |
| 473 | `findShopItem(shop, name)` | — |
| 479 | `Business.supplyShop(source, groupType, groupName, stationId, pointId, selectedItem, amount, price)` | — |
| 527 | `Business.getRegisterBalance(source, groupType, groupName, stationId, pointId)` | — |
| 540 | `validateRegisterAccess(source, register, password)` | — |
| 548 | `Business.registerAction(source, groupType, groupName, stationId, pointId, action, amount, password)` | — |
| 588 | `Business.robRegister(source, groupType, groupName, stationId, pointId, amount)` | — |
| 640 | `Business.sendAlarm(source, groupType, groupName, stationId, pointId)` | — |
| 663 | `playerIdentity(source)` | — |
| 683 | `Business.submitApplication(source, groupType, groupName, stationId, pointId, answers)` | — |
| 732 | `Business.getApplications(source, groupType, groupName, stationId, pointId)` | — |
| 754 | `Business.reviewApplication(source, groupType, groupName, stationId, pointId, submissionId, status)` | — |
| 784 | `playerNameByCitizenid(citizenid)` | — |
| 792 | `Business.getEmployees(source, groupType, groupName)` | — |
| 827 | `Business.hirePlayer(source, groupType, groupName, citizenid, grade, groupOverride)` | — |
| 850 | `Business.fireEmployee(source, groupType, groupName, citizenid)` | — |
| 866 | `Business.setEmployeeGrade(source, groupType, groupName, citizenid, grade)` | — |

### kernel/server/jobs/business_core.lua

60 linhas na edição de referência.

O módulo importa `kernel.server.jobs.points`, `kernel.server.jobs.business`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 14 | `GetPlayerData(source)` | — |
| 18 | `SetPlayerDuty(source, onDuty)` | — |
| 23 | `GetPlayerNameByIdentifier(identifier)` | — |
| 51 | `isReady()` | — |

### kernel/server/jobs/callbacks.lua

135 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `describeCallback(name, handler, options)` | — |

### kernel/server/jobs/catalog_core.lua

23 linhas na edição de referência.

O módulo importa `kernel.server.jobs.registry`, `kernel.server.jobs.storage`, `kernel.server.jobs.projection`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 17 | `getRegistry()` | — |
| 18 | `isReady()` | — |

### kernel/server/jobs/commands.lua

145 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `describeCommand(name, options, handler)` | — |
| 9 | `describeNativeCommand(name, handler, restricted)` | — |
| 12 | `registerCommand(commandName, properties, callback)` | — |
| 24 | `openMenu(source)` | — |
| 38 | `notify(source, data)` | — |
| 57 | `buildTestMeiGrades(count)` | — |
| 73 | `parseTestMeiArgs(source, args)` | — |
| 91 | `testMei(source, args)` | — |
| 121 | `canAccess(source)` | — |
| 136 | `canAccess(source)` | — |

### kernel/server/jobs/payments.lua

484 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 17 | `debug(level, message)` | — |
| 29 | `notify(source, data)` | — |
| 40 | `boolValue(value, fallback)` | — |
| 48 | `clampInterval(value)` | — |
| 58 | `clampPercent(value, fallback)` | — |
| 68 | `normalizeAccount(value)` | — |
| 78 | `normalizeSocietyAccount(value)` | — |
| 87 | `defaultSettings()` | — |
| 106 | `normalizeSettings(raw)` | — |
| 132 | `qbxReady()` | — |
| 136 | `getPlayers()` | — |
| 149 | `getJob(jobName)` | — |
| 161 | `getGradeData(jobData, level)` | — |
| 167 | `isMeiJob(jobData)` | — |
| 173 | `getSocietyBalance(accountName)` | — |
| 185 | `removeSocietyMoney(accountName, payment)` | — |
| 192 | `addSocietyMoney(accountName, amount, reason)` | — |
| 200 | `payPlayer(player, settings)` | — |
| 276 | `payVipSalary(player, settings)` | — |
| 297 | `Payments.getSettings()` | — |
| 313 | `Payments.load()` | — |
| 326 | `Payments.save(settings)` | — |
| 338 | `Payments.processAll(reason)` | — |
| 366 | `Payments.force(source)` | — |
| 381 | `Payments.update(source, settings)` | — |
| 398 | `Payments.updateMei(source, settings)` | — |
| 418 | `Payments.chargeMeiOpening(player, settings)` | — |
| 441 | `Payments.refundMeiOpening(player, settings)` | — |
| 458 | `Payments.start()` | — |

### kernel/server/jobs/payments_core.lua

31 linhas na edição de referência.

O módulo importa `kernel.server.jobs.payments`, `kernel.server.vip.service`, `kernel.config.forge_vip`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 17 | `ready()` | — |

### kernel/server/jobs/points.lua

279 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 16 | `normalizeId(value)` | — |
| 23 | `coordsVector(coords)` | — |
| 30 | `stashId(groupType, groupName, pointId)` | — |
| 39 | `getGroups()` | — |
| 57 | `getPoint(groupType, groupName, pointId)` | — |
| 73 | `pointEnabled(point)` | — |
| 77 | `stashEnabled(point)` | — |
| 81 | `dutyEnabled(point)` | — |
| 85 | `playerGroup(playerData, groupType)` | — |
| 90 | `gradeLevel(groupData)` | — |
| 99 | `hasGroupAccess(source, groupType, groupName, minGrade)` | — |
| 113 | `hasRequiredItem(source, item, amount)` | — |
| 124 | `sendWebhook(webhook, embed)` | — |
| 135 | `itemInfo(slot)` | — |
| 143 | `registerWebhookHook()` | — |
| 193 | `Points.registerAll()` | — |
| 237 | `Points.openStash(source, groupType, groupName, pointId, password)` | — |
| 261 | `Points.toggleDuty(source, groupName, pointId)` | — |

### kernel/server/jobs/projection.lua

170 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 15 | `debug(level, message)` | — |
| 27 | `qbxReady()` | — |
| 31 | `qbxCall(method, ...)` | — |
| 60 | `cloneGrade(grade)` | — |
| 70 | `qbxGrades(grades)` | — |
| 91 | `buildJobPayload(jobs)` | — |
| 107 | `buildGangPayload(gangs)` | — |
| 120 | `removeMissing(previous, current, protected, method)` | — |
| 128 | `Sync.syncAll()` | — |

### kernel/server/jobs/registry.lua

207 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `trim(value)` | — |
| 14 | `normalizeName(value)` | — |
| 20 | `tableHasValues(value)` | — |
| 24 | `clone(value, seen)` | — |
| 40 | `normalizeGrades(grades, groupType)` | — |
| 70 | `normalizeGroup(rawGroup, forcedType, fallbackName)` | — |
| 105 | `mapGroups(groups, forcedType)` | — |
| 125 | `listGroups(groups)` | — |
| 139 | `Registry.setAll(jobs, gangs)` | — |
| 145 | `Registry.normalizeGroup(group, forcedType)` | — |
| 149 | `Registry.upsert(group, forcedType, state)` | — |
| 161 | `Registry.remove(groupType, name, state)` | — |
| 174 | `Registry.exists(groupType, name)` | — |
| 179 | `Registry.get(groupType, name)` | — |
| 184 | `Registry.getJobs()` | — |
| 188 | `Registry.getGangs()` | — |
| 192 | `Registry.list(groupType)` | — |
| 196 | `Registry.payload()` | — |

### kernel/server/jobs/service.lua

518 linhas na edição de referência.

O arquivo declara `QBCore:Server:OnPlayerLoaded`, `QBCore:Server:OnJobUpdate`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 13 | `listen(name, handler, remote)` | — |
| 16 | `network(name, handler)` | — |
| 24 | `fallbackValidGrade(grades, requested)` | — |
| 39 | `reconcilePersistedGroups()` | — |
| 96 | `debug(level, message)` | — |
| 108 | `notify(source, data)` | — |
| 122 | `groupHasDutyPoint(group)` | — |
| 136 | `applyDutyDefaultRules(state)` | — |
| 150 | `forceOnlineJobOffDuty(jobName)` | — |
| 162 | `forceSourceOffDutyForDutyJob(source)` | — |
| 175 | `Service.canManage(source)` | — |
| 196 | `Service.getPayload()` | — |
| 206 | `Service.broadcast(target)` | — |
| 210 | `Service.sendTo(source)` | — |
| 214 | `Service.save(draft)` | — |
| 230 | `Service.reload()` | — |
| 251 | `Service.saveAndSync(draft)` | — |
| 268 | `Service.upsert(source, groupData, forcedType)` | — |
| 305 | `Service.delete(source, groupType, name)` | — |
| 346 | `normalizeMeiCode(label)` | — |
| 362 | `getQbxPlayer(source)` | — |
| 372 | `ensureSocietyAccount(accountName, accountLabel)` | — |
| 393 | `highestGrade(grades)` | — |
| 406 | `setPlayerMeiJob(source, jobName, grades)` | — |
| 414 | `Service.createMei(source, data)` | — |
| 434 | `recordMeiIncident(reason)` | — |
| 489 | `Service.start()` | — |

### kernel/server/jobs/service_core.lua

50 linhas na edição de referência.

O módulo importa `kernel.server.jobs.service`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 21 | `ready()` | — |
| 29 | `GetAllPlayers()` | — |
| 34 | `GetPlayerJob(source)` | — |
| 38 | `SetPlayerDuty(source, onDuty)` | — |

### kernel/server/jobs/storage.lua

67 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `debug(level, message)` | — |
| 20 | `readJson(path, fallback)` | — |
| 24 | `countTable(data)` | — |
| 34 | `writeJson(path, data)` | — |
| 38 | `Storage.load()` | — |
| 51 | `Storage.save(jobs, gangs)` | — |
| 56 | `Storage.loadPayments()` | — |
| 60 | `Storage.savePayments(settings)` | — |

### kernel/server/jobs/transport_core.lua

28 linhas na edição de referência.

O módulo importa `kernel.server.callback_security`, `kernel.server.jobs.callbacks`, `kernel.server.jobs.commands`, `kernel.server.compat`.

### kernel/server/lifecycle_context.lua

148 linhas na edição de referência.

O módulo importa `kernel.server.worker_context`, `kernel.shared.shutdown_sequence`, `kernel.shared.owned_ingress`, `kernel.server.event_registration`, `kernel.shared.event_registration`, `kernel.server.callback_registration`, `kernel.server.public_registration`.

O arquivo declara `onResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `copy(t)` | — |
| 17 | `resolve(path)` | — |
| 18 | `canonical()` | — |
| 28 | `gate(fn)` | — |
| 37 | `library(lib)` | — |
| 46 | `native(n)` | — |
| 66 | `p.onError(...)` | — |
| 93 | `e.listen(name,fn)` | — |
| 97 | `e.remove(t)` | — |
| 103 | `properties(v,seen)` | — |
| 116 | `resourceStart(resource)` | — |
| 135 | `attach(onOwnStop)` | — |
| 142 | `api.Progress()` | — |
| 144 | `api.Describe()` | — |

### kernel/server/lifecycle_core.lua

39 linhas na edição de referência.

O módulo importa `kernel.server.functions`, `kernel.server.queue`, `kernel.config.queue`, `kernel.server.events`.

### kernel/server/main.lua

183 linhas na edição de referência.

O arquivo declara `CreateSessionId`, `GetVehicleClass`, `SetVehicles`, `SetVehicleCatalog`, `qbx_core:server:requestVehicleCatalog`, `GetVehiclesByName`, `GetVehiclesByHash`, `GetVehiclesByCategory`, `GetWeapons`, `GetLocations`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `describeExport(name, handler)` | — |
| 8 | `network(name, handler)` | — |
| 20 | `api.Initialize()` | — |
| 70 | `createSessionId(entity)` | Sets a unique sessionId statebag on the entity. If the entity already has a sessionId, this will return it rather than overwrite. |
| 87 | `GetVehicleClass(model)` | Caches the vehicle classes the first time this is called by getting the data from a random client. Throws an error if there is no cache and no client is connected to get the data from. |
| 121 | `setVehicleCatalog(vehicles)` | — |
| 140 | `GetVehiclesByName(key)` | — |
| 149 | `GetVehiclesByHash(key)` | — |
| 157 | `GetVehiclesByCategory()` | — |
| 165 | `GetWeapons(key)` | — |
| 174 | `GetLocations()` | — |

### kernel/server/main_forge.lua

182 linhas na edição de referência.

O arquivo declara `CreateSessionId`, `GetVehicleClass`, `SetVehicles`, `SetVehicleCatalog`, `qbx_core:server:requestVehicleCatalog`, `GetVehiclesByName`, `GetVehiclesByHash`, `GetVehiclesByCategory`, `GetWeapons`, `GetLocations`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `describeExport(name, handler)` | — |
| 8 | `network(name, handler)` | — |
| 20 | `api.Initialize()` | — |
| 69 | `createSessionId(entity)` | Sets a unique sessionId statebag on the entity. If the entity already has a sessionId, this will return it rather than overwrite. |
| 86 | `GetVehicleClass(model)` | Caches the vehicle classes the first time this is called by getting the data from a random client. Throws an error if there is no cache and no client is connected to get the data from. |
| 120 | `setVehicleCatalog(vehicles)` | — |
| 139 | `GetVehiclesByName(key)` | — |
| 148 | `GetVehiclesByHash(key)` | — |
| 156 | `GetVehiclesByCategory()` | — |
| 164 | `GetWeapons(key)` | — |
| 173 | `GetLocations()` | — |

### kernel/server/media_context.lua

76 linhas na edição de referência.

O módulo importa `kernel.server.support_context`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `copy(t)` | — |
| 4 | `branch(root,path)` | — |
| 9 | `current()` | — |
| 24 | `guard(fn)` | — |
| 25 | `properties(value,seen)` | — |
| 30 | `public(value)` | — |
| 32 | `out.publishExport(name,fn)` | — |
| 43 | `owner.Bind(lease,fn)` | — |
| 46 | `life.events.listen(name,fn)` | — |
| 54 | `run(method,target)` | — |
| 60 | `api.Install()` | — |
| 65 | `api.Start()` | — |
| 69 | `api.Stop()` | — |
| 70 | `api.Poll()` | — |
| 71 | `api.Progress()` | — |

### kernel/server/multijob/callbacks.lua

47 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `describeCallback(name,handler)` | — |

### kernel/server/multijob/multijob_core.lua

48 linhas na edição de referência.

O módulo importa `kernel.config.forge_multijob`, `kernel.server.prison`, `kernel.server.multijob.service`, `kernel.server.multijob.callbacks`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 18 | `GetPlayerData(src)` | — |
| 19 | `GetPlayerMetadata(src,key)` | — |
| 20 | `SetPlayerMetadata(src,key,value)` | — |
| 25 | `SetPlayerJob(src,name,grade)` | — |
| 30 | `SetPlayerDuty(src,duty)` | — |

### kernel/server/multijob/service.lua

467 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 13 | `debug(level, message)` | — |
| 25 | `notify(source, data)` | — |
| 37 | `clone(value, seen)` | — |
| 53 | `readJson(path, fallback)` | — |
| 57 | `writeJson(path, data)` | — |
| 61 | `boolValue(value, fallback)` | — |
| 69 | `normalizeJobName(value)` | — |
| 77 | `normalizeStringList(list)` | — |
| 92 | `normalizeSettings(settings)` | — |
| 110 | `blockedMap(settings)` | — |
| 118 | `isBlocked(jobName)` | — |
| 122 | `player(source)` | — |
| 127 | `jobData(jobName)` | — |
| 142 | `gradeData(job, grade)` | — |
| 148 | `validGrade(job, requested)` | — |
| 164 | `currentJobEntry(source)` | — |
| 183 | `jobHasDutyPoint(jobName)` | — |
| 198 | `metadataJobs(source)` | — |
| 203 | `setMetadataJobs(source, jobs)` | — |
| 211 | `normalizeJobsList(list)` | — |
| 234 | `hasJob(source, jobName)` | — |
| 246 | `enrichJob(source, entry)` | — |
| 265 | `Service.canManage(source)` | — |
| 269 | `Service.getSettings()` | — |
| 273 | `Service.load()` | — |
| 278 | `Service.saveSettings(source, settings)` | — |
| 293 | `Service.getPlayerJobs(source)` | — |
| 324 | `Service.addJob(source, target, jobName, grade)` | — |
| 372 | `Service.removeJob(source, target, jobName, selfRemove)` | — |
| 412 | `Service.setActiveJob(source, jobName)` | — |
| 447 | `Service.start()` | — |
| 454 | `Service.Initialize()` | — |

### kernel/server/npcs.lua

410 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `debug(level, message)` | — |
| 23 | `notify(source, data)` | — |
| 35 | `canManage(source)` | — |
| 44 | `trim(value)` | — |
| 52 | `clone(value)` | — |
| 56 | `boolValue(value, fallback)` | — |
| 64 | `numberValue(value, fallback)` | — |
| 68 | `normalizeVector(value)` | — |
| 77 | `mergeTable(base, changes)` | — |
| 92 | `normalizeGroup(group)` | — |
| 101 | `normalizeAccess(access)` | — |
| 111 | `normalizeInteraction(interaction)` | — |
| 125 | `normalizeAnimation(animation)` | — |
| 134 | `normalizeNpc(npc)` | — |
| 154 | `readState()` | — |
| 168 | `writeState(state)` | — |
| 173 | `findById(list, id)` | — |
| 180 | `countNpcs(groupId)` | — |
| 191 | `normalizeState(state)` | — |
| 230 | `publish()` | — |
| 239 | `Service.canManage(source)` | — |
| 243 | `Service.getAll()` | — |
| 263 | `Service.load()` | — |
| 269 | `Service.save(draft)` | — |
| 278 | `Service.createGroup(source, data)` | — |
| 302 | `Service.renameGroup(source, groupId, data)` | — |
| 323 | `Service.deleteGroup(source, groupId)` | — |
| 339 | `Service.createNpc(source, data)` | — |
| 358 | `Service.updateNpc(source, npcId, changes)` | — |
| 380 | `Service.deleteNpc(source, npcId)` | — |
| 395 | `Service.start()` | — |

### kernel/server/npcs_callbacks.lua

35 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `describeCallback(name,handler)` | — |

### kernel/server/npcs_core.lua

22 linhas na edição de referência.

O módulo importa `kernel.config.forge_npcs`, `kernel.config.forge_npcs_peds`, `kernel.config.forge_npcs_animations`, `kernel.server.npcs`, `kernel.server.npcs_callbacks`.

### kernel/server/objects.lua

349 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `debug(level, message)` | — |
| 24 | `notify(source, data)` | — |
| 36 | `canManage(source)` | — |
| 45 | `clone(value)` | — |
| 49 | `trim(value)` | — |
| 57 | `boolValue(value, fallback)` | — |
| 65 | `numberValue(value, fallback)` | — |
| 69 | `normalizeVector(value)` | — |
| 78 | `normalizeScene(scene)` | — |
| 86 | `normalizeObject(object)` | — |
| 100 | `normalizeState(state)` | — |
| 140 | `readState()` | — |
| 154 | `writeState(state)` | — |
| 159 | `findById(list, id)` | — |
| 166 | `countObjects(sceneId)` | — |
| 177 | `publish()` | — |
| 186 | `Service.canManage(source)` | — |
| 190 | `Service.getAll()` | — |
| 210 | `Service.load()` | — |
| 216 | `Service.save(draft)` | — |
| 225 | `Service.createScene(source, name)` | — |
| 247 | `Service.renameScene(source, sceneId, name)` | — |
| 265 | `Service.deleteScene(source, sceneId)` | — |
| 281 | `Service.createObject(source, object)` | — |
| 300 | `Service.updateObject(source, objectId, changes)` | — |
| 319 | `Service.deleteObject(source, objectId)` | — |
| 334 | `Service.start()` | — |

### kernel/server/objects_callbacks.lua

35 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `describeCallback(name,handler)` | — |

### kernel/server/objects_core.lua

19 linhas na edição de referência.

O módulo importa `kernel.config.forge_objects`, `kernel.server.objects`, `kernel.server.objects_callbacks`.

### kernel/server/password.lua

220 linhas na edição de referência.

O arquivo declara `playerConnecting`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name,handler)` | — |
| 16 | `debug(level, message)` | — |
| 28 | `notify(source, data)` | — |
| 40 | `readJson(path, fallback)` | — |
| 44 | `writeJson(path, data)` | — |
| 48 | `boolValue(value, fallback)` | — |
| 56 | `normalizeSettings(settings)` | — |
| 70 | `canManage(source)` | — |
| 79 | `escapeCardText(value)` | — |
| 88 | `buildPasswordCard()` | — |
| 134 | `Service.canManage(source)` | — |
| 138 | `Service.getSettings()` | — |
| 142 | `Service.getSafeSettings()` | — |
| 156 | `Service.load()` | — |
| 161 | `Service.save(source, settings)` | — |
| 185 | `Service.start()` | — |

### kernel/server/password_callbacks.lua

19 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `describeCallback(name,handler)` | — |

### kernel/server/player.lua

1673 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 64 | `Login(source, citizenid, newData)` | — |
| 122 | `GetOfflinePlayer(citizenid)` | — |
| 137 | `SetJob(identifier, jobName, grade)` | Overwrites current primary job with a new job. Removing the player from their current primary job |
| 180 | `SetJobDuty(identifier, onDuty)` | — |
| 201 | `toPlayerJob(jobName, job, grade)` | — |
| 222 | `SetPlayerPrimaryJob(citizenid, jobName)` | Sets a player's job to be primary only if they already have it. |
| 271 | `AddPlayerToJob(citizenid, jobName, grade)` | Adds a player to the job or overwrites their grade for a job already held |
| 340 | `RemovePlayerFromJob(citizenid, jobName)` | If the job removed from is primary, sets the primary job to unemployed. |
| 391 | `SetGang(identifier, gangName, grade)` | Removes the player from their current primary gang and adds the player to the new gang |
| 437 | `SetPlayerPrimaryGang(citizenid, gangName)` | Sets a player's gang to be primary only if they already have it. |
| 495 | `AddPlayerToGang(citizenid, gangName, grade)` | Adds a player to the gang or overwrites their grade if already in the gang |
| 563 | `RemovePlayerFromGang(citizenid, gangName)` | Remove a player from a gang, setting them to the default no gang. |
| 620 | `CheckPlayerData(source, playerData)` | — |
| 748 | `ownsPlayerSession(source, player, data, character)` | On player logout |
| 752 | `Logout(source)` | — |
| 791 | `CreatePlayer(playerData, Offline)` | Create a new character Don't touch any of this unless you know what you are doing Will cause major issues! |
| 798 | `self.Functions.UpdatePlayerData()` | — |
| 813 | `self.Functions.SetJob(jobName, grade)` | Overwrites current primary job with a new job. Removing the player from their current primary job |
| 823 | `self.Functions.SetGang(gangName, grade)` | Removes the player from their current primary gang and adds the player to the new gang |
| 829 | `self.Functions.SetJobDuty(onDuty)` | — |
| 836 | `self.Functions.SetPlayerData(key, val)` | — |
| 843 | `self.Functions.SetMetaData(meta, val)` | — |
| 850 | `self.Functions.GetMetaData(meta)` | — |
| 856 | `self.Functions.SetStatus(key, value)` | — |
| 863 | `self.Functions.AddStatus(key, amount)` | — |
| 870 | `self.Functions.GetStatus(key)` | — |
| 877 | `self.Functions.AddJobReputation(amount)` | — |
| 893 | `self.Functions.AddMoney(moneytype, amount, reason)` | — |
| 901 | `self.Functions.RemoveMoney(moneytype, amount, reason)` | — |
| 909 | `self.Functions.SetMoney(moneytype, amount, reason)` | — |
| 915 | `self.Functions.GetMoney(moneytype)` | — |
| 919 | `qbItemCompat(item)` | — |
| 930 | `oxItemCompat(item)` | — |
| 940 | `self.Functions.AddItem(item, amount, slot, metadata)` | — |
| 950 | `self.Functions.RemoveItem(item, amount, slot)` | — |
| 958 | `self.Functions.GetItemBySlot(slot)` | — |
| 966 | `self.Functions.GetItemByName(itemName)` | — |
| 974 | `self.Functions.GetItemsByName(itemName)` | — |
| 980 | `self.Functions.ClearInventory()` | — |
| 986 | `self.Functions.SetInventory()` | — |
| 992 | `self.Functions.SetCreditCard(cardNumber)` | — |
| 1000 | `self.Functions.Save()` | — |
| 1009 | `self.Functions.Logout()` | — |
| 1115 | `withPlayerSaveLock(citizenid, callback)` | — |
| 1133 | `persistPlayerData(playerData, position)` | — |
| 1160 | `Save(source)` | Save player info to database (make sure citizenid is the primary key in your database) |
| 1204 | `SaveOffline(playerData)` | — |
| 1225 | `SaveAllPlayers(reason)` | — |
| 1262 | `SetPlayerData(identifier, key, value)` | — |
| 1277 | `UpdatePlayerData(identifier)` | — |
| 1292 | `SetMetadata(identifier, metadata, value)` | — |
| 1345 | `GetMetadata(identifier, metadata)` | — |
| 1374 | `SetCharInfo(identifier, charInfo, value)` | — |
| 1397 | `emitMoneyEvents(source, playerMoney, moneyType, amount, actionType, reason, difference)` | — |
| 1421 | `AddMoney(identifier, moneyType, amount, reason)` | — |
| 1470 | `RemoveMoney(identifier, moneyType, amount, reason)` | — |
| 1527 | `SetMoney(identifier, moneyType, amount, reason)` | — |
| 1577 | `GetMoney(identifier, moneyType)` | — |
| 1592 | `DeleteCharacter(source, citizenid)` | — |
| 1629 | `ForceDeleteCharacter(citizenid)` | — |
| 1659 | `GenerateUniqueIdentifier(type)` | Generate unique values for player identifiers |

### kernel/server/player_admin_core.lua

38 linhas na edição de referência.

O módulo importa `kernel.config.forge_player`, `kernel.config.forge_player_management`, `kernel.server.player_management`, `kernel.server.player_info`, `kernel.server.player_management_callbacks`, `kernel.server.plugins`.

### kernel/server/player_core.lua

33 linhas na edição de referência.

O módulo importa `kernel.server.player_lookup`, `kernel.server.storage`, `kernel.server.player`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 22 | `addPlayerToJob(...)` | — |
| 23 | `addPlayerToGang(...)` | — |

### kernel/server/player_info.lua

100 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `describeCallback(name,handler)` | — |
| 6 | `valueOrNone(value)` | — |
| 11 | `splitBirthdate(value)` | — |
| 27 | `formatBirthdate(value)` | — |
| 34 | `calculateAge(value)` | — |
| 49 | `groupLabel(group)` | — |
| 63 | `roleLabel(role)` | — |

### kernel/server/player_lookup.lua

145 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 16 | `GetSource(identifier)` | — |
| 32 | `GetUserId(identifier)` | — |
| 48 | `GetPlayer(source)` | — |
| 60 | `GetPlayerByCitizenId(citizenid)` | — |
| 72 | `GetPlayerByUserId(userId)` | — |
| 84 | `GetPlayerByPhone(number)` | — |
| 97 | `GetQBPlayers()` | Will return an array of QB Player class instances unlike the GetPlayers() wrapper which only returns IDs |
| 107 | `GetDutyCountJob(job)` | Gets a list of all on duty players of a specified job and the number |
| 127 | `GetDutyCountType(type)` | Gets a list of all on duty players of a specified job type and the number |

### kernel/server/player_management.lua

53 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `canManage(source)` | — |
| 6 | `qbx(source)` | — |
| 7 | `group(group)` | — |
| 11 | `name(data)` | — |
| 12 | `whitelistMap(source)` | — |
| 15 | `Service.list(source)` | — |
| 21 | `Service.details(source,target)` | — |
| 28 | `Service.whitelist(source,target,enabled)` | — |
| 36 | `Service.details(source, target)` | — |

### kernel/server/player_management_callbacks.lua

11 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `describeCallback(name,handler)` | — |

### kernel/server/plugins.lua

446 linhas na edição de referência.

O arquivo declara `forge-management:server:pluginsReady`, `onResourceStart`, `onResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `describeCallback(name,handler,options)` | — |
| 8 | `listen(name,handler)` | — |
| 262 | `registerPlugin(item)` | — |
| 308 | `registerAllPlugins()` | — |
| 316 | `unregisterAllPlugins()` | — |
| 331 | `loadModule(source, module)` | — |
| 374 | `runAction(source, module, action, payload)` | — |

### kernel/server/prison.lua

38 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `service.status(src)` | — |
| 11 | `service.canChangeJobs(src)` | — |
| 21 | `service.setSentence(actor, target, sentence)` | — |
| 29 | `service.release(actor, target)` | — |

### kernel/server/public_registration.lua

66 linhas na edição de referência.

O módulo importa `kernel.shared.public_registration`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `resolve(path)` | — |
| 7 | `module(path)` | — |
| 10 | `export(path,name,fn)` | — |
| 13 | `collectExports(path,field,names)` | — |
| 36 | `command(path,d,default)` | — |
| 44 | `commands(path,default)` | — |
| 59 | `canonical()` | — |

### kernel/server/qb_compat_backend.lua

42 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `resolve(path)` | — |
| 20 | `current()` | — |
| 37 | `api.IsCurrent()` | — |
| 38 | `api.Close()` | — |
| 39 | `api.Progress()` | — |
| 40 | `api.Describe()` | — |

### kernel/server/queue.lua

294 linhas na edição de referência.

O arquivo declara `onResourceStarting`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name, handler, network)` | — |
| 9 | `network(name, handler)` | — |
| 10 | `describeExport(name, handler)` | — |
| 33 | `api.Bootstrap()` | — |
| 73 | `enqueue(license, subQueueIndex)` | — |
| 101 | `dequeue(license)` | — |
| 135 | `removePlayerJoining(license)` | — |
| 143 | `awaitPlayerJoinsOrDisconnects(license)` | — |
| 170 | `updatePlayerJoining(source, license)` | — |
| 182 | `awaitPlayerTimeout(license)` | — |
| 198 | `isPlayerTimingOut(license)` | — |
| 206 | `createDisplayTime(waitingSeconds, waitingEmojiIndex)` | — |
| 215 | `awaitPlayerQueue(source, license, deferrals)` | — |

### kernel/server/runtime_core.lua

40 linhas na edição de referência.

O módulo importa `kernel.server.main`, `kernel.server.weapons`, `kernel.server.commands`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 26 | `api.Initialize()` | — |

### kernel/server/runtime_import_context.lua

157 linhas na edição de referência.

O módulo importa `kernel.server.delivery_context`.

O arquivo declara `ox_lib:setLocale`, `getLocale`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `copy(t)` | — |
| 4 | `branch(root,path)` | — |
| 10 | `canonical()` | — |
| 14 | `current()` | — |
| 22 | `ref(owner,key)` | — |
| 26 | `retire()` | — |
| 31 | `close()` | — |
| 32 | `finish(...)` | — |
| 37 | `cleanup(fn,...)` | — |
| 41 | `guard(fn)` | — |
| 42 | `properties(value,seen)` | — |
| 47 | `public(value)` | — |
| 49 | `out.publishExport(name,fn)` | — |
| 56 | `compose()` | — |
| 69 | `own(holder,key,pending)` | — |
| 84 | `v.Bind(lease,fn)` | — |
| 87 | `life.events.listen(name,fn)` | — |
| 97 | `api.Prepare(key)` | — |
| 115 | `api.Install()` | — |
| 130 | `api.Start()` | — |
| 137 | `api.Stop()` | — |
| 143 | `api.Poll()` | — |
| 150 | `api.IsCurrent()` | — |
| 151 | `api.Progress()` | — |

### kernel/server/server_settings_core.lua

30 linhas na edição de referência.

O módulo importa `kernel.config.forge_password`, `kernel.config.forge_database_backup`, `kernel.server.password`, `kernel.server.database_backup`, `kernel.server.password_callbacks`, `kernel.server.database_backup_callbacks`.

### kernel/server/session.lua

95 linhas na edição de referência.

O arquivo declara `QBCore:Server:PlayerLoaded`, `QBCore:Server:OnPlayerLoaded`, `QBCore:Server:OnPlayerUnload`, `qbx_core:server:playerLoggedOut`, `qbx_core:server:onSetMetaData`, `qbx_core:server:bucketChanged`, `IsPlayerLoaded`, `GetCachedState`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name, handler, network)` | — |
| 9 | `describeExport(name, handler)` | — |
| 10 | `thread(handler)` | — |
| 11 | `callback(name, handler)` | — |
| 12 | `network(name, handler)` | — |
| 22 | `copy(record)` | — |
| 27 | `refresh(src, publish)` | — |
| 53 | `Session.snapshot(src)` | — |
| 55 | `Session.canSavePosition(src, player)` | — |
| 59 | `Session.isLoaded(src)` | — |
| 63 | `Session.setLoaded(src, loaded)` | — |
| 71 | `Session.clear(src)` | — |

### kernel/server/session_core.lua

35 linhas na edição de referência.

O módulo importa `kernel.server.player_core`, `kernel.shared.bridge_cache`, `kernel.server.bridge_cache`, `kernel.server.status`, `kernel.server.session`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 15 | `bindings.cacheFactory(state)` | — |
| 20 | `bindings.statusFactory(state)` | — |
| 25 | `save(...)` | — |

### kernel/server/skill/callbacks.lua

39 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `describeCallback(name,handler)` | — |

### kernel/server/skill/commands.lua

43 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `describeCommand(name,options,handler)` | — |
| 7 | `describeNativeCommand(name,handler,restricted)` | — |
| 8 | `registerCommand(commandName, properties, callback)` | — |
| 20 | `openSkillsMenu(source)` | — |
| 35 | `canAccess(source)` | — |

### kernel/server/skill/registry.lua

292 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `trim(value)` | — |
| 15 | `normalizeName(value)` | — |
| 21 | `clone(value, seen)` | — |
| 37 | `normalizeLevels(levels)` | — |
| 60 | `normalizeSettings(settings)` | — |
| 75 | `normalizeSkill(rawSkill, fallbackName)` | — |
| 104 | `normalizeReputation(rawRep, fallbackName)` | — |
| 132 | `mapSkills(skills)` | — |
| 145 | `mapReputations(reputations)` | — |
| 158 | `listItems(items)` | — |
| 172 | `Registry.setAll(data)` | — |
| 181 | `Registry.export()` | — |
| 189 | `Registry.payload()` | — |
| 198 | `Registry.upsertSkill(skill, state)` | — |
| 214 | `Registry.upsertReputation(reputation, state)` | — |
| 230 | `Registry.removeSkill(name, state)` | — |
| 245 | `Registry.removeReputation(name, state)` | — |
| 256 | `Registry.getSkill(name)` | — |
| 260 | `Registry.getReputation(name)` | — |
| 264 | `Registry.getDefinition(name)` | — |
| 269 | `Registry.getLinkedReputations(skillName)` | — |
| 282 | `Registry.getLevels(definition)` | — |

### kernel/server/skill/service.lua

626 linhas na edição de referência.

O arquivo declara `updateSkill`, `fetchSkills`, `getCurrentSkill`, `getCurrentLevel`, `getSkillInfo`, `getSkillDefinitions`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `describeExport(name,handler)` | — |
| 11 | `describeNetEvent(name,handler)` | — |
| 12 | `describeListener(name,handler)` | — |
| 21 | `debug(level, message)` | — |
| 33 | `notify(source, data)` | — |
| 45 | `canManage(source)` | — |
| 54 | `qbxReady()` | — |
| 58 | `getQbxPlayer(source)` | — |
| 68 | `getCitizenid(source)` | — |
| 73 | `decodeValues(value)` | — |
| 83 | `valueFromData(data, key)` | — |
| 92 | `database()` | — |
| 100 | `normalizePlayerValues(data)` | — |
| 115 | `encodeValues(values)` | — |
| 119 | `ensureSkillsColumn()` | — |
| 142 | `loadPlayerValues(source)` | — |
| 184 | `savePlayerValues(citizenid, values)` | — |
| 200 | `getEffectiveXp(values, name)` | — |
| 217 | `getLevelData(definition, xp)` | — |
| 243 | `buildEntry(definition, values, entryType)` | — |
| 260 | `buildPlayerPayload(values)` | — |
| 281 | `Service.canManage(source)` | — |
| 285 | `Service.getPayload()` | — |
| 289 | `Service.save(draft)` | — |
| 306 | `Service.reload()` | — |
| 311 | `Service.upsertSkill(source, skill)` | — |
| 327 | `Service.deleteSkill(source, name)` | — |
| 343 | `Service.upsertReputation(source, reputation)` | — |
| 359 | `Service.deleteReputation(source, name)` | — |
| 375 | `Service.fetchPlayer(source)` | — |
| 382 | `Service.addXp(source, name, amount, context)` | — |
| 418 | `Service.getCurrentSkill(source, name)` | — |
| 425 | `Service.getCurrentLevel(source, name)` | — |
| 435 | `Service.getSkillInfo(name)` | — |
| 439 | `Service.start()` | — |
| 482 | `clientRule(name)` | — |
| 491 | `syncSession(src, definitions)` | — |
| 503 | `Service.forward(src, definition, delta, context)` | — |
| 525 | `Service.forwardChange(src, definition, delta, context)` | — |
| 539 | `accept(src, packet)` | — |
| 562 | `Service.flush(src, citizenid)` | — |

### kernel/server/skill/skill_core.lua

32 linhas na edição de referência.

O módulo importa `kernel.config.forge_skills`, `kernel.server.skill.registry`, `kernel.server.skill.storage`, `kernel.server.skill.service`, `kernel.server.skill.callbacks`, `kernel.server.skill.commands`.

### kernel/server/skill/storage.lua

15 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `Storage.load()` | — |
| 9 | `Storage.save(data)` | — |

### kernel/server/spotlights.lua

383 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `debug(level, message)` | — |
| 23 | `notify(source, data)` | — |
| 35 | `canManage(source)` | — |
| 44 | `clone(value)` | — |
| 48 | `trim(value)` | — |
| 56 | `boolValue(value, fallback)` | — |
| 64 | `numberValue(value, fallback)` | — |
| 68 | `vectorValue(value)` | — |
| 77 | `colorValue(value)` | — |
| 81 | `normalizeGroup(group)` | — |
| 89 | `normalizeLight(light)` | — |
| 107 | `normalizeState(state)` | — |
| 146 | `readState()` | — |
| 160 | `writeState(state)` | — |
| 165 | `findById(list, id)` | — |
| 172 | `countLights(groupId)` | — |
| 183 | `publish()` | — |
| 192 | `Service.canManage(source)` | — |
| 196 | `Service.getAll()` | — |
| 215 | `Service.load()` | — |
| 221 | `Service.save(draft)` | — |
| 233 | `Service.createGroup(source, name)` | — |
| 255 | `Service.renameGroup(source, groupId, name)` | — |
| 273 | `Service.deleteGroup(source, groupId)` | — |
| 289 | `Service.createLight(source, light)` | — |
| 307 | `Service.updateLight(source, lightId, changes)` | — |
| 353 | `Service.deleteLight(source, lightId)` | — |
| 368 | `Service.start()` | — |

### kernel/server/spotlights_callbacks.lua

35 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `describeCallback(name,handler)` | — |

### kernel/server/spotlights_core.lua

19 linhas na edição de referência.

O módulo importa `kernel.config.forge_spotlights`, `kernel.server.spotlights`, `kernel.server.spotlights_callbacks`.

### kernel/server/staff/callbacks.lua

30 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `describeCallback(name,handler)` | — |

### kernel/server/staff/commands.lua

149 linhas na edição de referência.

O arquivo declara `forgeace`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `describeCommand(name,options,handler)` | — |
| 7 | `describeNativeCommand(name,handler,restricted)` | — |
| 8 | `registerCommand(commandName, properties, callback)` | — |
| 20 | `notify(source, description, notifyType)` | — |
| 37 | `openStaffMenu(source)` | — |
| 49 | `canAccess(source)` | — |
| 63 | `canAccess(source)` | — |

### kernel/server/staff/service.lua

927 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 84 | `debug(level, message)` | — |
| 96 | `notify(source, data)` | — |
| 114 | `isAceAllowedResult(value)` | — |
| 118 | `isPlayerAceAllowedCompat(source, permission)` | — |
| 139 | `canManage(source)` | — |
| 154 | `roleKey(role)` | — |
| 163 | `normalizeRole(role)` | — |
| 170 | `roleLabel(role)` | — |
| 180 | `getFullName(playerData)` | — |
| 189 | `getQbxPlayer(source)` | — |
| 197 | `getOnlineByCitizenid(citizenid)` | — |
| 205 | `getOfflineByCitizenid(citizenid)` | — |
| 213 | `saveOffline(player)` | — |
| 223 | `sourcePrincipals(source)` | — |
| 225 | `push(value)` | — |
| 247 | `roleGrants(role)` | — |
| 261 | `executeAccessCommand(action, principal, value, aceType)` | — |
| 276 | `permissionPrincipal(permission)` | — |
| 284 | `permissionParent(permission)` | — |
| 289 | `ensurePermissionParent(permission)` | — |
| 300 | `grantPermission(principal, permission)` | — |
| 304 | `revokePermission(principal, permission)` | — |
| 308 | `hasPermission(source, permission)` | — |
| 312 | `applyRoleAccess(source, role)` | — |
| 335 | `removeRoleAccess(source, role)` | — |
| 358 | `shouldOptin(role)` | — |
| 363 | `setOnlineOptin(player, enabled)` | — |
| 371 | `setOfflineOptin(player, enabled)` | — |
| 378 | `isConfiguredAdmin(source)` | — |
| 388 | `applyGlobalGroupAces()` | — |
| 396 | `getStoredRole(player)` | — |
| 403 | `setOnlineRole(player, role)` | — |
| 416 | `setOfflineRole(player, role)` | — |
| 423 | `playerEntry(player, citizenid, offline)` | — |
| 440 | `fetchCitizenids()` | — |
| 447 | `Service.canManage(source)` | — |
| 451 | `Service.forceApply(source, role)` | — |
| 462 | `Service.permissionStatus(source)` | — |
| 493 | `Service.list()` | — |
| 525 | `Service.getPlayers(sources)` | — |
| 544 | `Service.add(source, data)` | — |
| 577 | `Service.remove(source, data)` | — |
| 610 | `Service.applyPlayer(source)` | — |
| 628 | `Service.start()` | — |
| 646 | `normalizePermission(value)` | — |
| 657 | `normalizePermissions(raw)` | — |
| 659 | `push(value)` | — |
| 677 | `permissionMetadata(permissions)` | — |
| 681 | `storedPermissionValue(player)` | — |
| 686 | `storedPermissions(player)` | — |
| 691 | `catalogFallback()` | — |
| 693 | `push(entry)` | — |
| 711 | `Service.getPermissionCatalog()` | — |
| 724 | `catalogMap()` | — |
| 730 | `validatedPermissions(raw)` | — |
| 738 | `permissionLabels(permissions)` | — |
| 746 | `addPermissionAccess(source, permission)` | — |
| 750 | `removePermissionAccess(source, permission)` | — |
| 754 | `refreshPermissionEvents(source)` | — |
| 759 | `applyPermissionSet(source, permissions)` | — |
| 775 | `removePermissionSet(source, permissions)` | — |
| 783 | `setOnlinePermissions(player, permissions)` | — |
| 801 | `setOfflinePermissions(player, permissions)` | — |
| 812 | `Service.getPlayerPermissions(playerOrSource)` | — |
| 817 | `Service.permissionDiagnostics(source)` | — |
| 850 | `Service.add(source, data)` | — |
| 877 | `Service.remove(source, data)` | — |
| 898 | `Service.applyPlayer(source)` | — |
| 916 | `playerEntry(player, citizenid, offline)` | — |

### kernel/server/staff/staff_core.lua

28 linhas na edição de referência.

O módulo importa `kernel.config.forge_staff`, `kernel.server.staff.service`, `kernel.server.staff.callbacks`, `kernel.server.staff.commands`.

### kernel/server/starterpack.lua

701 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 21 | `logStarter(level, message)` | — |
| 37 | `notify(source, data)` | — |
| 49 | `clone(value)` | — |
| 53 | `trim(value)` | — |
| 58 | `boolValue(value, fallback)` | — |
| 66 | `numberValue(value, fallback)` | — |
| 70 | `normalizeId(value)` | — |
| 77 | `readJson(path, fallback)` | — |
| 81 | `writeJson(path, data, frequent)` | — |
| 85 | `canManage(source)` | — |
| 94 | `playerData(source)` | — |
| 103 | `citizenId(source)` | — |
| 108 | `playerName(source)` | — |
| 115 | `itemExists(name)` | — |
| 123 | `itemLabel(name)` | — |
| 140 | `canCarry(source, name, count, metadata)` | — |
| 154 | `addItem(source, name, count, metadata)` | — |
| 166 | `normalizeCoords(value)` | — |
| 175 | `normalizeSettings(settings)` | — |
| 186 | `normalizeItem(item)` | — |
| 204 | `normalizeReward(reward, index)` | — |
| 224 | `normalizeStop(stop)` | — |
| 289 | `normalizePrologue(prologue)` | — |
| 324 | `normalizeState(state)` | — |
| 342 | `claimedCount(claimed)` | — |
| 350 | `publicPayload()` | — |
| 359 | `saveState(draft, frequent)` | — |
| 369 | `recordIncident(source, operation, details)` | — |
| 376 | `undoGrants(source, granted)` | — |
| 387 | `grant(source, item, granted)` | — |
| 395 | `itemById(itemId, state)` | — |
| 404 | `stopById(stopId, state)` | — |
| 413 | `rewardById(stop, rewardId)` | — |
| 422 | `Service.getAll()` | — |
| 426 | `Service.canManage(source)` | — |
| 430 | `Service.load()` | — |
| 437 | `Service.saveSettings(source, settings)` | — |
| 448 | `Service.savePrologue(source, prologue)` | — |
| 459 | `Service.setItem(source, item)` | — |
| 479 | `Service.removeItem(source, itemId)` | — |
| 493 | `Service.setStop(source, stop)` | — |
| 512 | `Service.removeStop(source, stopId)` | — |
| 526 | `Service.claim(source, forced)` | — |
| 573 | `Service.giveToPlayer(source, targetSource)` | — |
| 582 | `Service.startPrologueTest(source, targetSource)` | — |
| 592 | `Service.grantReward(source, stopId, rewardId)` | — |
| 632 | `Service.completePrologue(source)` | — |
| 655 | `Service.resetClaim(source, cid)` | — |
| 674 | `Service.handlePlayerLoaded(source)` | — |
| 686 | `Service.start()` | — |

### kernel/server/starterpack_callbacks.lua

54 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `describeCallback(name,handler)` | — |

### kernel/server/starterpack_commands.lua

66 linhas na edição de referência.

O arquivo declara `teststartpack`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `describeCommand(name,properties,handler)` | — |
| 6 | `describeNativeCommand(name,handler,restricted)` | — |
| 7 | `registerCommand(commandName, properties, callback)` | — |
| 19 | `notify(source, description, notifyType)` | — |
| 45 | `canAccess(source)` | — |

### kernel/server/starterpack_core.lua

23 linhas na edição de referência.

O módulo importa `kernel.config.forge_starterpack`, `kernel.server.starterpack`, `kernel.server.starterpack_callbacks`, `kernel.server.starterpack_commands`.

### kernel/server/startup_context.lua

136 linhas na edição de referência.

O módulo importa `kernel.server.lifecycle_context`, `kernel.server.startup_preflight`, `kernel.server.startup_schema`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `copy(t)` | — |
| 10 | `current()` | — |
| 20 | `guard(fn)` | — |
| 29 | `inspect()` | — |
| 50 | `p.worker.graph.central.lifecycle.querySchema(sql,...)` | — |
| 54 | `check()` | — |
| 58 | `p.worker.isReady()` | — |
| 73 | `p.events.listen(name,fn)` | — |
| 83 | `properties(v,seen)` | — |
| 92 | `library(lib)` | — |
| 104 | `out.inventoryIntegration.onPurchaseResult(id,fn)` | — |
| 119 | `api.Check()` | — |
| 120 | `api.Install()` | — |
| 125 | `api.Start()` | — |
| 131 | `api.Stop()` | — |
| 132 | `api.Poll()` | — |
| 133 | `api.Progress()` | — |
| 134 | `api.Describe()` | — |

### kernel/server/startup_forge_context.lua

136 linhas na edição de referência.

O módulo importa `kernel.server.lifecycle_context`, `kernel.server.startup_preflight_forge`, `kernel.server.startup_schema`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `copy(t)` | — |
| 10 | `current()` | — |
| 20 | `guard(fn)` | — |
| 29 | `inspect()` | — |
| 50 | `p.worker.graph.central.lifecycle.querySchema(sql,...)` | — |
| 54 | `check()` | — |
| 58 | `p.worker.isReady()` | — |
| 73 | `p.events.listen(name,fn)` | — |
| 83 | `properties(v,seen)` | — |
| 92 | `library(lib)` | — |
| 104 | `out.inventoryIntegration.onPurchaseResult(id,fn)` | — |
| 119 | `api.Check()` | — |
| 120 | `api.Install()` | — |
| 125 | `api.Start()` | — |
| 131 | `api.Stop()` | — |
| 132 | `api.Poll()` | — |
| 133 | `api.Progress()` | — |
| 134 | `api.Describe()` | — |

### kernel/server/startup_preflight.lua

37 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 19 | `api.Describe()` | — |
| 20 | `api.Check()` | — |

### kernel/server/startup_preflight_forge.lua

42 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 24 | `api.Describe()` | — |
| 25 | `api.Check()` | — |

### kernel/server/startup_schema.lua

51 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `valid()` | — |
| 7 | `matches(id,sql)` | — |
| 15 | `api.Execute(id,sql,...)` | — |
| 33 | `api.Prepare(handler)` | — |
| 44 | `api.Close()` | — |
| 45 | `api.Progress()` | — |

### kernel/server/status.lua

339 linhas na edição de referência.

O arquivo declara `GetStatus`, `GetStatusSnapshot`, `SetStatus`, `AddStatus`, `AddStatuses`, `qbx_core:server:requestStatus`, `qbx_core:server:receiveStatusSnapshot`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name, handler, network)` | — |
| 9 | `describeExport(name, handler)` | — |
| 10 | `thread(handler)` | — |
| 11 | `callback(name, handler)` | — |
| 12 | `network(name, handler)` | — |
| 36 | `clamp(value)` | — |
| 41 | `healthToPercent(value)` | — |
| 46 | `healthToNative(value)` | — |
| 50 | `getPlayer(source)` | — |
| 54 | `ownsSession(source, session)` | — |
| 60 | `updateMetadata(source, status)` | — |
| 73 | `initialize(source, metadata)` | — |
| 95 | `resolve(source)` | — |
| 104 | `snapshot(source)` | — |
| 124 | `copyCharacterState(input)` | — |
| 126 | `copy(value, depth)` | — |
| 153 | `acceptSnapshot(source, values)` | — |
| 192 | `protocolSnapshot(source)` | — |
| 201 | `matchesProtocol(source, values, session)` | — |
| 206 | `sync(source)` | — |
| 213 | `set(source, key, value)` | — |
| 220 | `add(source, key, amount)` | — |
| 227 | `addMany(source, values)` | — |
| 238 | `get(source, key)` | — |
| 245 | `prepareSave(source)` | — |
| 252 | `markSaved(source, revision)` | — |
| 261 | `remove(source)` | — |
| 266 | `requestClientSnapshot(source)` | — |
| 278 | `IsStatusKey(key)` | — |

### kernel/server/storage.lua

457 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 20 | `createUsersTable()` | — |
| 36 | `createUser(identifiers)` | — |
| 48 | `fetchUserByIdentifier(identifier)` | — |
| 58 | `insertBan(request)` | — |
| 81 | `getBanId(request)` | — |
| 95 | `fetchBan(request)` | — |
| 105 | `deleteBan(request)` | — |
| 112 | `upsertPlayerEntity(request)` | — |
| 133 | `fetchPlayerSkin(citizenId)` | — |
| 137 | `convertPosition(position)` | — |
| 146 | `fetchAllPlayerEntities(license2, license)` | — |
| 167 | `fetchPlayerEntity(citizenId)` | — |
| 188 | `handleSearchFilters(filters)` | — |
| 241 | `searchPlayerEntities(filters)` | — |
| 253 | `doesTableExist(tableName)` | Checks if a table exists in the database |
| 261 | `deletePlayer(citizenId)` | deletes character data using the characterDataTables object in the config file |
| 289 | `fetchIsUnique(type, value)` | checks the storage for uniqueness of the given value |
| 307 | `addToGroup(citizenid, type, group, grade)` | — |
| 319 | `addPlayerToJob(citizenid, group, grade)` | — |
| 326 | `addPlayerToGang(citizenid, group, grade)` | — |
| 333 | `fetchPlayerGroups(citizenid)` | — |
| 356 | `fetchGroupMembers(group, type)` | — |
| 363 | `removeFromGroup(citizenid, type, group)` | — |
| 369 | `removePlayerFromJob(citizenid, group)` | — |
| 375 | `removePlayerFromGang(citizenid, group)` | — |
| 398 | `cleanPlayerGroups()` | Removes invalid groups from the player_groups table. |
| 420 | `prepareSchema()` | — |

### kernel/server/stores.lua

1419 linhas na edição de referência.

O arquivo declara `onResourceStop`, `onResourceStart`, `forge-core:server:inventory:reloaded`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `listen(name,handler)` | — |
| 26 | `logStore(level, message)` | — |
| 42 | `notify(source, data)` | — |
| 64 | `clone(value)` | — |
| 68 | `trim(value)` | — |
| 73 | `boolValue(value, fallback)` | — |
| 81 | `numberValue(value, fallback)` | — |
| 85 | `normalizeId(value)` | — |
| 92 | `normalizeVector(value)` | — |
| 101 | `todayKey()` | — |
| 105 | `canManage(source)` | — |
| 114 | `playerData(source)` | — |
| 123 | `citizenId(source)` | — |
| 128 | `playerName(source)` | — |
| 135 | `playerContact(source)` | — |
| 141 | `itemLabel(name)` | — |
| 158 | `itemExists(name)` | — |
| 167 | `addItem(source, name, count, metadata)` | — |
| 179 | `removeItem(source, name, count, metadata, slot)` | — |
| 191 | `itemCount(source, name)` | — |
| 203 | `canCarry(source, name, count, metadata)` | — |
| 212 | `isMoneyCurrency(currency)` | — |
| 217 | `chargePlayer(source, amount, reason, currency)` | — |
| 246 | `refundPlayer(source, account, amount, reason)` | — |
| 262 | `normalizeItem(item)` | — |
| 278 | `normalizeStorePoints(store)` | — |
| 305 | `normalizeStore(store)` | — |
| 356 | `hasStoreAccess(source, store)` | — |
| 369 | `shopId(storeId)` | — |
| 373 | `itemName(item)` | — |
| 378 | `usesOwnerStock(store)` | — |
| 382 | `availableStock(store, item, daily)` | — |
| 397 | `setAvailableStock(store, item, amount, daily)` | — |
| 410 | `initializeDailyStock()` | — |
| 422 | `buildShopInventory(store)` | — |
| 449 | `registerShop(store)` | — |
| 464 | `storeDraft(storeId)` | — |
| 472 | `incident(storeId, source, operation, details)` | — |
| 480 | `compensate(storeId, source, operation, actions, details)` | — |
| 490 | `applyShopPurchase(success, payload)` | — |
| 542 | `handleShopPurchase(success, payload)` | — |
| 549 | `registerPurchaseHook()` | — |
| 563 | `normalizeSettings(settings)` | — |
| 588 | `normalizeState(state)` | — |
| 609 | `readState()` | — |
| 615 | `writeState(state, frequent)` | — |
| 620 | `storeById(storeId, state)` | — |
| 627 | `isBlacklisted(item)` | — |
| 631 | `importOxStores()` | — |
| 640 | `vec3(x, y, z)` | — |
| 641 | `vector3(x, y, z)` | — |
| 693 | `restockDaily(state)` | — |
| 705 | `migrateStockModel(state)` | — |
| 719 | `publish()` | — |
| 727 | `Service.getAll()` | — |
| 735 | `registerAllShops()` | — |
| 745 | `Service.load()` | — |
| 795 | `Service.save(draft, changedStoreId, daily, noPayload, frequent)` | — |
| 811 | `Service.start()` | — |
| 816 | `Service.saveSettings(source, settings)` | — |
| 832 | `Service.createStore(source, data)` | — |
| 852 | `Service.updateStore(source, storeId, changes)` | — |
| 899 | `Service.updateOwnerStore(source, storeId, changes)` | — |
| 941 | `Service.deleteStore(source, storeId)` | — |
| 954 | `Service.getItems(source)` | — |
| 983 | `Service.setItem(source, storeId, itemData)` | — |
| 1018 | `Service.removeItem(source, storeId, itemName)` | — |
| 1041 | `Service.getStore(source, storeId)` | — |
| 1054 | `Service.openShop(source, storeId)` | — |
| 1065 | `storeItem(store, itemName)` | — |
| 1071 | `hasGroupAccess(source, store)` | — |
| 1082 | `Service.buyItem(source, storeId, itemName, count)` | — |
| 1175 | `Service.buyStore(source, storeId, account)` | — |
| 1221 | `Service.transferStore(source, storeId, targetSource)` | — |
| 1245 | `Service.addManager(source, storeId, targetSource)` | — |
| 1275 | `Service.removeManager(source, storeId, citizenid)` | — |
| 1297 | `Service.withdraw(source, storeId)` | — |
| 1325 | `Service.getPlayerItems(source)` | — |
| 1348 | `Service.addStockFromPlayer(source, storeId, itemName, count, price)` | — |
| 1380 | `restoreItems()` | — |

### kernel/server/stores_callbacks.lua

83 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `describeCallback(name,handler)` | — |

### kernel/server/stores_core.lua

50 linhas na edição de referência.

O módulo importa `kernel.config.forge_stores`, `kernel.server.stores`, `kernel.server.stores_callbacks`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 13 | `player.GetPlayerData(source)` | — |
| 18 | `player.PlayerHasJob(source,jobName,grade)` | — |
| 32 | `wallet(name)` | — |
| 37 | `player.getPlayerMoney(source,account)` | — |
| 38 | `player.addPlayerMoney(source,account,amount,reason)` | — |
| 39 | `player.removePlayerMoney(source,account,amount,reason)` | — |

### kernel/server/support_context.lua

109 linhas na edição de referência.

O módulo importa `kernel.server.configuration_context`, `kernel.modules.owned_hooks`, `kernel.modules.logger`, `kernel.shared.public_registration`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `copy(t)` | — |
| 7 | `branch(root,path)` | — |
| 12 | `current()` | — |
| 22 | `onError(...)` | — |
| 40 | `revoke()` | — |
| 43 | `guard(fn)` | — |
| 46 | `owner.Bind(lease,fn)` | — |
| 48 | `properties(value,seen)` | — |
| 54 | `pub.publishExport(name,fn)` | — |
| 61 | `life.events.listen(name,fn)` | — |
| 75 | `handler(...)` | — |
| 78 | `fail()` | — |
| 79 | `run(method,target)` | — |
| 84 | `api.Install()` | — |
| 97 | `api.Start()` | — |
| 101 | `api.Stop()` | — |
| 102 | `api.Poll()` | — |
| 103 | `api.Progress()` | — |

### kernel/server/vehicle_callbacks.lua

334 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `describeCallback(name,handler)` | — |
| 102 | `giveSpawnKey(source, plate, netId)` | — |
| 149 | `notifyAdminCar(source, description, notificationType)` | — |
| 159 | `sanitizeOwnedPlate(value)` | — |
| 165 | `resolveVehicleModel(modelHash, expectedModel, clientModel)` | — |
| 181 | `rollbackOwnedVehicle(insertId)` | — |
| 186 | `registerAdminCar(source, target, snapshot, expectedModel, requireOccupant)` | — |

### kernel/server/vehicle_catalog.lua

331 linhas na edição de referência.

O arquivo declara `onResourceStart`, `GetVehicles`, `ReloadVehicles`, `UpsertVehicle`, `RemoveVehicle`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `listen(name,handler)` | — |
| 9 | `describeExport(name,handler)` | — |
| 19 | `notify(source, key, params, notificationType)` | — |
| 31 | `canManage(source)` | — |
| 42 | `clone(value, seen)` | — |
| 57 | `trim(value)` | — |
| 61 | `normalizeIdentifier(value)` | — |
| 65 | `normalizeVehicleClass(value)` | — |
| 76 | `decodeCatalog()` | — |
| 89 | `saveCatalog(catalog)` | — |
| 99 | `normalizeVehicle(data, fallbackKey)` | — |
| 140 | `rebuildRuntime(catalog)` | — |
| 159 | `listEntries()` | — |
| 170 | `commitCatalog(catalog)` | — |
| 180 | `parseSnippet(snippet)` | — |
| 197 | `Service.canManage(source)` | — |
| 201 | `Service.sync()` | — |
| 221 | `Service.reload()` | — |
| 226 | `Service.getPayload()` | — |
| 230 | `Service.getAll()` | — |
| 234 | `Service.getEntry(model)` | — |
| 238 | `Service.get(model)` | — |
| 242 | `Service.upsert(data)` | — |
| 254 | `Service.remove(model)` | — |
| 265 | `Service.setActive(model, active)` | — |
| 276 | `Service.importDefinition(snippet)` | — |
| 313 | `api.Initialize()` | — |

### kernel/server/vehicle_core.lua

32 linhas na edição de referência.

O módulo importa `kernel.config.forge_vehicles`, `kernel.server.vehicle_catalog`, `kernel.server.vehicle_callbacks`, `kernel.server.vehicle_projection`.

### kernel/server/vehicle_integration_context.lua

60 linhas na edição de referência.

O módulo importa `kernel.server.banking_context`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `copy(t)` | — |
| 8 | `current()` | — |
| 32 | `life.events.listen(name,fn)` | — |
| 38 | `run(method,target)` | — |
| 44 | `api.Install()` | — |
| 49 | `api.Start()` | — |
| 53 | `api.Stop()` | — |
| 54 | `api.Poll()` | — |
| 55 | `api.Progress()` | — |

### kernel/server/vehicle_persistence_compat.lua

32 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `setPersistence(vehicle, enabled)` | — |
| 21 | `EnablePersistence(vehicle)` | — |
| 25 | `DisablePersistence(vehicle)` | — |

### kernel/server/vehicle_projection.lua

12 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `setVehicleCatalog(vehicles)` | — |

### kernel/server/vinewood.lua

159 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `debug(level, message)` | — |
| 24 | `notify(source, data)` | — |
| 36 | `canManage(source)` | — |
| 45 | `clone(value)` | — |
| 49 | `boolValue(value, fallback)` | — |
| 57 | `normalizeHexColor(value)` | — |
| 73 | `normalizeText(value)` | — |
| 87 | `normalizeSettings(settings)` | — |
| 98 | `readSettings()` | — |
| 104 | `writeSettings(settings)` | — |
| 109 | `publish()` | — |
| 114 | `Service.canManage(source)` | — |
| 118 | `Service.getSettings()` | — |
| 122 | `Service.load()` | — |
| 128 | `Service.save(source, settings)` | — |
| 144 | `Service.start()` | — |

### kernel/server/vinewood_callbacks.lua

14 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `describeCallback(name,handler)` | — |

### kernel/server/vinewood_core.lua

20 linhas na edição de referência.

O módulo importa `kernel.config.forge_vinewood`, `kernel.server.vinewood`, `kernel.server.vinewood_callbacks`.

### kernel/server/vip/callbacks.lua

16 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `describeCallback(name,handler)` | — |
| 5 | `public(active)` | — |

### kernel/server/vip/service.lua

406 linhas na edição de referência.

O arquivo declara `QBCore:Server:OnPlayerLoaded`, `playerDropped`, `onResourceStart`, `GetVip`, `GetVipXpMultiplier`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `listen(name, handler, remote)` | — |
| 8 | `network(name, handler)` | — |
| 9 | `thread(handler)` | — |
| 10 | `describeExport(name, handler)` | — |
| 19 | `now()` | — |
| 23 | `clone(value)` | — |
| 34 | `trim(value)` | — |
| 38 | `normalizeId(value)` | — |
| 42 | `player(source)` | — |
| 46 | `canManage(source)` | — |
| 50 | `metadata(source)` | — |
| 55 | `principal(source)` | — |
| 60 | `normalizeTier(data, fallback)` | — |
| 83 | `save(draft)` | — |
| 91 | `Vip.load()` | — |
| 106 | `Vip.getTiers()` | — |
| 116 | `tier(id)` | — |
| 120 | `updateInventory(source, config)` | — |
| 138 | `queueInventoryUpdate(source, config)` | — |
| 182 | `Vip.get(source)` | — |
| 200 | `removeSession(source)` | — |
| 214 | `Vip.clearSession(source, resetInventory)` | — |
| 222 | `Vip.apply(source)` | — |
| 250 | `Vip.grant(actor, target, tierId, durationDays)` | — |
| 271 | `Vip.revoke(actor, target)` | — |
| 283 | `Vip.upsertTier(source, data)` | — |
| 300 | `Vip.deleteTier(source, id)` | — |
| 317 | `applyOnlinePlayers()` | — |
| 391 | `Vip.Initialize()` | — |

### kernel/server/weapon/callbacks.lua

23 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `callback(name,handler)` | — |

### kernel/server/weapon/commands.lua

100 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `command(name,handler,restricted)` | — |
| 8 | `notify(source, message, notifyType)` | — |
| 24 | `normalizeName(name)` | — |
| 32 | `canCheck(source)` | — |
| 37 | `checkWeapon(source, args)` | — |

### kernel/server/weapon/ox_sync.lua

81 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `oxReady()` | — |
| 12 | `oxCall(method, ...)` | — |
| 31 | `toOxWeapon(weapon)` | — |
| 48 | `removeMissing(previous, current)` | — |
| 56 | `Sync.syncAll()` | — |

### kernel/server/weapon/projection.lua

79 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `coreReady()` | — |
| 12 | `coreCall(method, ...)` | — |
| 29 | `removeMissing(previous, current)` | — |
| 37 | `toQbxWeapons(weapons)` | — |
| 59 | `Sync.syncAll()` | — |

### kernel/server/weapon/registry.lua

175 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `trim(value)` | — |
| 13 | `normalizeName(value)` | — |
| 22 | `normalizeAccess(access)` | — |
| 37 | `clone(value, seen)` | — |
| 53 | `normalizeWeapon(rawWeapon, fallbackName)` | — |
| 76 | `mapWeapons(weapons)` | — |
| 90 | `listWeapons(weapons)` | — |
| 104 | `Registry.setAll(weapons)` | — |
| 109 | `Registry.normalizeWeapon(weapon)` | — |
| 113 | `Registry.upsert(weapon, state)` | — |
| 124 | `Registry.remove(name, state)` | — |
| 135 | `Registry.setActive(name, active, state)` | — |
| 147 | `Registry.getWeapons()` | — |
| 151 | `Registry.getActiveWeapons()` | — |
| 163 | `Registry.list()` | — |
| 167 | `Registry.payload()` | — |

### kernel/server/weapon/service.lua

165 linhas na edição de referência.

O arquivo declara `onResourceStart`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `listen(name,handler)` | — |
| 12 | `notify(source, data)` | — |
| 24 | `canManage(source)` | — |
| 37 | `Service.canManage(source)` | — |
| 41 | `Service.getPayload()` | — |
| 45 | `Service.save(draft)` | — |
| 54 | `Service.reload()` | — |
| 66 | `Service.saveAndSync(draft)` | — |
| 74 | `Service.upsert(source, weaponData)` | — |
| 91 | `Service.delete(source, name)` | — |
| 108 | `Service.setActive(source, name, active)` | — |
| 127 | `Service.start()` | — |
| 153 | `Service.Initialize()` | — |

### kernel/server/weapon/storage.lua

14 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `Storage.load()` | — |
| 9 | `Storage.save(data)` | — |

### kernel/server/weapon/weapon_core.lua

38 linhas na edição de referência.

O módulo importa `kernel.config.forge_weapons`, `kernel.server.weapon.registry`, `kernel.server.weapon.storage`, `kernel.server.weapon.projection`, `kernel.server.weapon.ox_sync`, `kernel.server.weapon.service`, `kernel.server.weapon.callbacks`, `kernel.server.weapon.commands`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 22 | `ready()` | — |

### kernel/server/weapons.lua

102 linhas na edição de referência.

O arquivo declara `CreateWeapons`, `RemoveWeapon`, `GetManagedWeapons`, `HasWeapon`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `describeExport(name, handler)` | — |
| 8 | `network(name, handler)` | — |
| 14 | `clone(value, seen)` | — |
| 30 | `normalizeWeapon(data)` | — |
| 43 | `CreateWeapons(newWeapons)` | — |
| 70 | `RemoveWeapon(nameOrHash)` | — |
| 83 | `GetManagedWeapons()` | — |
| 89 | `HasWeapon(nameOrHash)` | — |

### kernel/server/weather.lua

145 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `describeCallback(name,handler)` | — |
| 7 | `canManage(source)` | — |
| 16 | `normalizeHour(value)` | — |
| 23 | `normalizeMinute(value)` | — |
| 30 | `normalizeDuration(value)` | — |
| 37 | `boolValue(value)` | — |
| 44 | `validWeatherType(value)` | — |
| 52 | `weatherBridge(method, ...)` | — |
| 63 | `getState(source)` | — |
| 68 | `setWeather(source, index, weatherType, weatherEvent)` | — |
| 74 | `setDuration(source, index, duration, weatherEvent)` | — |
| 79 | `addWeather(source, data)` | — |
| 87 | `removeWeather(source, index, weatherEvent)` | — |
| 92 | `setTime(source, hour, minute)` | — |
| 97 | `setTimeScale(source, scale)` | — |
| 106 | `setFreezeTime(source, enabled)` | — |

### kernel/server/whitelist/callbacks.lua

42 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `describeCallback(name,handler)` | — |

### kernel/server/whitelist/service.lua

765 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 5 | `listen(name,handler)` | — |
| 20 | `debug(level, message)` | — |
| 32 | `notify(source, data)` | — |
| 44 | `database()` | — |
| 52 | `canManage(source)` | — |
| 65 | `clone(value, seen)` | — |
| 81 | `jsonSafe(value, seen)` | — |
| 105 | `mergeDefaults(defaults, value)` | — |
| 120 | `decodeConfig(value)` | — |
| 131 | `decodeLegacyConfig(value)` | — |
| 166 | `encodeConfig(config)` | — |
| 170 | `configPath()` | — |
| 174 | `readJsonConfig()` | — |
| 178 | `writeJsonConfig(config)` | — |
| 182 | `getQbxPlayer(identifier)` | — |
| 197 | `waitForQbxPlayer(source)` | — |
| 210 | `getCitizenid(source)` | — |
| 215 | `getIdentifierByType(source, identifierType)` | — |
| 225 | `playerIdentifiers(source)` | — |
| 244 | `addUniqueIdentifier(list, value)` | — |
| 254 | `licenseValues(identifiers)` | — |
| 266 | `persistentLicense(identifiers)` | — |
| 271 | `getPlayerNameFromData(player)` | — |
| 279 | `decodeCharinfo(value)` | — |
| 287 | `recordName(row)` | — |
| 294 | `setPlayerBucket(source, bucket)` | — |
| 299 | `ensureSchema()` | — |
| 313 | `legacyTableExists(tableName)` | — |
| 321 | `migrateLegacyPlayers()` | — |
| 328 | `legacyConfig()` | — |
| 336 | `hasWhitelist(citizenid, identifiers)` | — |
| 366 | `hasWhitelistByPlayerRecord(citizenid)` | — |
| 383 | `pendingConfig(config, reason)` | — |
| 390 | `syncWhitelistIdentifiers(citizenid, identifiers, name)` | — |
| 412 | `getOfflineRecord(identifier)` | — |
| 424 | `targetData(identifier)` | — |
| 454 | `rgbToLong(color)` | — |
| 459 | `Service.canManage(source)` | — |
| 463 | `refreshOnlineClients(config)` | — |
| 476 | `Service.getConfig()` | — |
| 493 | `Service.saveConfig(source, config)` | — |
| 511 | `Service.loadConfig()` | — |
| 526 | `Service.check(source)` | — |
| 550 | `Service.listPlayers(source)` | — |
| 599 | `Service.add(source, identifier)` | — |
| 644 | `Service.remove(source, identifier)` | — |
| 669 | `Service.ban(source, data)` | — |
| 710 | `Service.submitPreExam(source, data)` | — |
| 729 | `Service.getPlayerRecord(source, identifier)` | — |
| 746 | `Service.start()` | — |

### kernel/server/worker_context.lua

69 linhas na edição de referência.

O módulo importa `kernel.server.domain_assembly`, `kernel.server.bootstrap`, `kernel.server.initialization_sequence`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `copy(t)` | — |
| 11 | `resolve(path)` | — |
| 12 | `current()` | — |
| 22 | `wrap(native)` | — |
| 53 | `api.Start()` | — |
| 65 | `api.Close()` | — |
| 66 | `api.Progress()` | — |
| 67 | `api.Describe()` | — |

### kernel/server/world_core.lua

32 linhas na edição de referência.

O módulo importa `kernel.shared.world_state`, `kernel.config.forge_weather`, `kernel.config.forge_density`, `kernel.server.weather`, `kernel.server.density`, `kernel.server.density_callbacks`.
