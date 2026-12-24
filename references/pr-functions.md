# PR Bridge · Índice de funções / Function index

[Catálogo do Pierre](https://pierremoraes-ofc.github.io/portifolio/#docs/pr_bridge) · [Dados públicos / Public data](https://github.com/PierreMoraes-ofc/portifolio/blob/e5f602d2b42432666546c49a3eae9aff4db2bf81/src/data/prBridgeApi.generated.js) · [Revisões / Reviews 1.4.16](https://github.com/PierreMoraes-ofc/portifolio/tree/e5f602d2b42432666546c49a3eae9aff4db2bf81/docs/pr-bridge) · [Recursos / Resources](services.md) · [Rotas conferidas / Checked routes](bindings.md)

A versão histórica 1.4.8 anuncia 1.341 funções. O arquivo consultado inclui revisões parciais de 1.4.16 e contém 1.342 registros, 1.249 assinaturas distintas e 89 módulos. Mantemos as variações de contexto. O caminho é uma ocorrência do nome final nos arquivos indicados da instalação 1.4.16. Um traço indica que essa busca não encontrou o nome. Confirme o caminho público, lado, adaptador, permissões e retorno antes de usar. Não acrescente `pr_lib` a nomes internos.

The historical 1.4.8 catalog advertises 1,341 functions. Its data includes partial 1.4.16 reviews and contains 1,342 rows, 1,249 distinct signatures and 89 modules. Context variants are retained. A path is a token match for the final name in the indicated installed 1.4.16 files. A dash means no such match. Verify the public path, side, adapter, permissions and result before use. Never prefix internal names with `pr_lib`.

- [ace](#ace) · 24
- [addcommand](#addcommand) · 14
- [addExports](#addexports) · 1
- [addkeybind](#addkeybind) · 3
- [alert](#alert) · 1
- [appearance](#appearance) · 35
- [banking](#banking) · 10
- [cache](#cache) · 34
- [callback](#callback) · 27
- [collections.array](#collectionsarray) · 22
- [collections.heap](#collectionsheap) · 7
- [collections.lru](#collectionslru) · 9
- [collections.map](#collectionsmap) · 12
- [collections.ringbuffer](#collectionsringbuffer) · 9
- [collections.selector](#collectionsselector) · 9
- [collections.set](#collectionsset) · 13
- [core](#core) · 16
- [database](#database) · 45
- [debug](#debug) · 9
- [devtools](#devtools) · 1
- [doorlock](#doorlock) · 6
- [emotes](#emotes) · 3
- [entities](#entities) · 4
- [environment](#environment) · 12
- [events](#events) · 1
- [fivem.aliases](#fivemaliases) · 25
- [fivem.blips](#fivemblips) · 20
- [fivem.devtools](#fivemdevtools) · 19
- [fivem.drawtext](#fivemdrawtext) · 17
- [fivem.dui](#fivemdui) · 60
- [fivem.gizmo](#fivemgizmo) · 8
- [fivem.identifiers](#fivemidentifiers) · 10
- [fivem.instructionalButtons](#fiveminstructionalbuttons) · 4
- [fivem.net](#fivemnet) · 12
- [fivem.objects](#fivemobjects) · 52
- [fivem.raycast](#fivemraycast) · 5
- [fivem.streaming](#fivemstreaming) · 49
- [fivem.tuning](#fivemtuning) · 17
- [fivem.ui](#fivemui) · 7
- [fivem.vehicleCache](#fivemvehiclecache) · 10
- [fivem.vehicleProperties](#fivemvehicleproperties) · 11
- [fivem.vehicleState](#fivemvehiclestate) · 15
- [framework](#framework) · 125
- [frameworkRouting](#frameworkrouting) · 5
- [fuel](#fuel) · 3
- [garage](#garage) · 8
- [getLocales](#getlocales) · 1
- [github](#github) · 3
- [ids](#ids) · 2
- [input](#input) · 1
- [interact](#interact) · 29
- [interface](#interface) · 3
- [inventory](#inventory) · 104
- [jsonDraft](#jsondraft) · 1
- [library](#library) · 7
- [loadJsonRecovery](#loadjsonrecovery) · 1
- [locale](#locale) · 9
- [locale.lua](#localelua) · 1
- [logger](#logger) · 1
- [math](#math) · 41
- [menu](#menu) · 22
- [minigame](#minigame) · 6
- [notification](#notification) · 11
- [phone](#phone) · 21
- [player](#player) · 1
- [points](#points) · 3
- [police](#police) · 42
- [prison](#prison) · 4
- [progressbar](#progressbar) · 4
- [progression.lua](#progressionlua) · 11
- [radial](#radial) · 21
- [recordJsonIncident](#recordjsonincident) · 1
- [saveJsonBatch](#savejsonbatch) · 1
- [saveJsonRecovery](#savejsonrecovery) · 1
- [setInterval](#setinterval) · 1
- [settings](#settings) · 4
- [string](#string) · 1
- [table](#table) · 16
- [target](#target) · 63
- [textui_adapter](#textui_adapter) · 8
- [timer](#timer) · 3
- [translator](#translator) · 8
- [utils](#utils) · 7
- [vehicle_key](#vehicle_key) · 26
- [waitFor](#waitfor) · 1
- [weather](#weather) · 37
- [withJsonLock](#withjsonlock) · 1
- [wrapJsonMutations](#wrapjsonmutations) · 1
- [zones](#zones) · 3

## ace

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `pr_lib.ace.addAce(principal, aceName, allow)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.addPrincipal(child, parent)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.canAccess(source, options)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.discoverPermissions(options)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.ensureAce(principal, aceName)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.ensureCommandAce(principal, commandName)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.getIdentifiers(source)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.getPermissionCatalog(options)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.hasAce(source, aceName)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.hasCommandAce(source, commandName)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.hasFrameworkAccess(source, options)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.hasIdentifier(source, identifier)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.hasIdentifierAce(source, aceName)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.inWhitelist(source, whitelistName)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.isCommandAllowed(source, commandName)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.isIdentifierAceAllowed(source, aceName)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.isPlayerAceAllowed(source, aceName)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.isWhitelisted(source, whitelistName)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.listPermissions(options)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.parseConvarList(raw)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.registerPermission(name, options)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.removeAce(principal, aceName, allow)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.removePrincipal(child, parent)` | `bridge/ace/server.lua` |
| server | `pr_lib.ace.unregisterPermission(name)` | `bridge/ace/server.lua` |

## addcommand

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.addCommand(commandName, properties, callback)` | `bridge/addCommand/client.lua` |
| server | `pr_lib.addCommand(commandName, properties, callback)` | `bridge/addCommand/server.lua` |
| client | `pr_lib.addCommand.add(commandName, properties, cb)` | `bridge/addCommand/client.lua` |
| server | `pr_lib.addCommand.add(commandName, properties, cb)` | `bridge/addCommand/server.lua` |
| client | `pr_lib.addCommand.addCommand(commandName, properties, cb)` | `bridge/addCommand/client.lua` |
| server | `pr_lib.addCommand.addCommand(commandName, properties, cb)` | `bridge/addCommand/server.lua` |
| client | `pr_lib.addCommand.getSuggestions()` | `bridge/addCommand/client.lua` |
| server | `pr_lib.addCommand.getSuggestions()` | `bridge/addCommand/server.lua` |
| client | `pr_lib.addCommand.hasSuggestion(commandName)` | `bridge/addCommand/client.lua` |
| server | `pr_lib.addCommand.hasSuggestion(commandName)` | `bridge/addCommand/server.lua` |
| client | `pr_lib.addCommand.register(commandName, properties, cb)` | `bridge/addCommand/client.lua` |
| server | `pr_lib.addCommand.register(commandName, properties, cb)` | `bridge/addCommand/server.lua` |
| client | `pr_lib.addCommand.sendSuggestions(target?)` | `bridge/addCommand/client.lua` |
| server | `pr_lib.addCommand.sendSuggestions(target?)` | `bridge/addCommand/server.lua` |

## addExports

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client/server | `pr_lib.addExports(name, callback?)` | `init.lua` |

## addkeybind

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.addKeybind(data)` | `bridge/addKeybind/client.lua` |
| client | `pr_lib.addKeybind.get(name)` | `bridge/addKeybind/client.lua` |
| client | `pr_lib.addKeybind.remove(name)` | `bridge/addKeybind/client.lua` |

## alert

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.alertDialog(data, timeout)` | — |

## appearance

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `pr_lib.appearance.AppearanceInkStorage(...)` | — |
| server | `pr_lib.appearance.ClothingCatalogImage(...)` | — |
| server | `pr_lib.appearance.ClothingCatalogReference(...)` | — |
| client | `pr_lib.appearance.GetBaseDecorations(...)` | — |
| server | `pr_lib.appearance.ImageGenerationBegin(...)` | — |
| server | `pr_lib.appearance.ImageGenerationCheck(...)` | — |
| server | `pr_lib.appearance.ImageGenerationFail(...)` | — |
| server | `pr_lib.appearance.ImageGenerationFinish(...)` | — |
| server | `pr_lib.appearance.IsAppearanceAdmin(...)` | — |
| client | `pr_lib.appearance.OpenAdminMenu(...)` | — |
| client | `pr_lib.appearance.Reapply(...)` | — |
| client | `pr_lib.appearance.getPedAppearance(...)` | — |
| client | `pr_lib.appearance.getPedComponents(...)` | — |
| client | `pr_lib.appearance.getPedFaceFeatures(...)` | — |
| client | `pr_lib.appearance.getPedHair(...)` | — |
| client | `pr_lib.appearance.getPedHeadBlend(...)` | — |
| client | `pr_lib.appearance.getPedHeadOverlays(...)` | — |
| client | `pr_lib.appearance.getPedModel(...)` | — |
| client | `pr_lib.appearance.getPedProps(...)` | — |
| client | `pr_lib.appearance.getProvider()` | `bridge/appearance/api.lua` |
| server | `pr_lib.appearance.getProvider()` | `bridge/appearance/api.lua` |
| client | `pr_lib.appearance.setPedAppearance(...)` | — |
| client | `pr_lib.appearance.setPedComponent(...)` | — |
| client | `pr_lib.appearance.setPedComponents(...)` | — |
| client | `pr_lib.appearance.setPedEyeColor(...)` | — |
| client | `pr_lib.appearance.setPedFaceFeatures(...)` | — |
| client | `pr_lib.appearance.setPedHair(...)` | — |
| client | `pr_lib.appearance.setPedHeadBlend(...)` | — |
| client | `pr_lib.appearance.setPedHeadOverlays(...)` | — |
| client | `pr_lib.appearance.setPedProp(...)` | — |
| client | `pr_lib.appearance.setPedProps(...)` | — |
| client | `pr_lib.appearance.setPedTattoos(...)` | — |
| client | `pr_lib.appearance.setPlayerAppearance(...)` | — |
| client | `pr_lib.appearance.setPlayerModel(...)` | — |
| client | `pr_lib.appearance.startPlayerCustomization(...)` | — |

## banking

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.banking.AddAccountBalance(player, accountType, amount, reason)` | — |
| shared | `pr_lib.banking.AddJobAccountBalance(account, amount, reason)` | — |
| shared | `pr_lib.banking.AddPlayerAccountBalance(player, accountType, amount, reason)` | — |
| shared | `pr_lib.banking.GetAccountBalance(player, accountType)` | — |
| shared | `pr_lib.banking.GetJobAccountBalance(account)` | — |
| shared | `pr_lib.banking.GetPlayerAccountBalance(player, accountType)` | — |
| shared | `pr_lib.banking.GetResourceName()` | — |
| shared | `pr_lib.banking.RemoveAccountBalance(player, accountType, amount, reason)` | — |
| shared | `pr_lib.banking.RemoveJobAccountBalance(account, amount, reason)` | — |
| shared | `pr_lib.banking.RemovePlayerAccountBalance(player, accountType, amount, reason)` | — |

## cache

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `player:get(field)` | `bridge/cache/player_client.lua` |
| client | `player:set(field, value)` | `bridge/cache/player_client.lua` |
| client | `player:setr(field, value)` | `bridge/cache/player_client.lua` |
| shared | `pr_lib.cache(key, callback, timeout)` | `bridge/cache/central.lua` |
| shared | `pr_lib.cache.GetMetadata(source, metadata, timeout)` | `bridge/cache/shared.lua` |
| shared | `pr_lib.cache.GetPlayer(source, timeout)` | `bridge/cache/shared.lua` |
| client/server | `pr_lib.cache.GetResourceState(resource, key)` | `bridge/cache/resources.lua` |
| shared | `pr_lib.cache.InvalidatePlayer(source)` | `bridge/cache/shared.lua` |
| client/server | `pr_lib.cache.OnResourceState(resource, key, callback)` | `bridge/cache/resources.lua` |
| client/server | `pr_lib.cache.SetResourceState(resource, domain, data)` | `bridge/cache/resources.lua` |
| shared | `pr_lib.cache.call(key, callback, timeout)` | `bridge/cache/shared.lua` |
| shared | `pr_lib.cache.clear(key)` | `bridge/cache/central.lua` |
| shared | `pr_lib.cache.clearPrefix(prefix)` | `bridge/cache/central.lua` |
| shared | `pr_lib.cache.get(key, fallback)` | `bridge/cache/central.lua` |
| shared | `pr_lib.cache.onChange(key, callback)` | `bridge/cache/central.lua` |
| shared | `pr_lib.cache.remember(key, callback, timeout)` | `bridge/cache/shared.lua` |
| shared | `pr_lib.cache.set(key, value)` | `bridge/cache/central.lua` |
| shared | `pr_lib.cache.setShared(key, value, ttl?)` | `bridge/cache/central.lua` |
| shared | `pr_lib.cache:clear(key?)` | `bridge/cache/central.lua` |
| shared | `pr_lib.cache:clearPrefix(prefix)` | `bridge/cache/central.lua` |
| shared | `pr_lib.cache:get(key, fallback?)` | `bridge/cache/central.lua` |
| shared | `pr_lib.cache:getEntities(kind?)` | `bridge/cache/central.lua` |
| shared | `pr_lib.cache:getEntity(entityOrNetId)` | `bridge/cache/central.lua` |
| shared | `pr_lib.cache:getEntityState(entityOrNetId)` | `bridge/cache/shared.lua` |
| shared | `pr_lib.cache:getMetrics()` | `bridge/cache/shared.lua` |
| shared | `pr_lib.cache:has(key)` | `bridge/cache/shared.lua` |
| shared | `pr_lib.cache:onChange(key, callback)` | `bridge/cache/central.lua` |
| shared | `pr_lib.cache:remember(key, callback, ttl?)` | `bridge/cache/shared.lua` |
| shared | `pr_lib.cache:scanWorld()` | `bridge/cache/shared.lua` |
| shared | `pr_lib.cache:set(key, value, ttl?)` | `bridge/cache/central.lua` |
| shared | `pr_lib.cache:setShared(key, value, ttl?)` | `bridge/cache/central.lua` |
| shared | `pr_lib.cache:setWorldEnabled(enabled)` | `bridge/cache/shared.lua` |
| client | `pr_lib.getCacheMetrics()` | — |
| client | `pr_lib.onCache(key, callback)` | — |

## callback

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.callback(...)` | — |
| server | `pr_lib.callback(first, second, third, ...)` | `bridge/callback/secure_server.lua` |
| client | `pr_lib.callback.await(name, timeout, ...)` | — |
| server | `pr_lib.callback.await(target, name, timeout, ...)` | — |
| server | `pr_lib.callback.awaitClient(target, name, timeout, ...)` | — |
| server | `pr_lib.callback.awaitLegacy(target, name, timeout, ...)` | `bridge/callback/secure_server.lua` |
| client | `pr_lib.callback.awaitOx(name, delay, ...)` | `bridge/callback/secure_client.lua` |
| server | `pr_lib.callback.awaitOx(name, target, ...)` | `bridge/callback/secure_server.lua` |
| client | `pr_lib.callback.call(name, delay, cb, ...)` | `bridge/callback/secure_client.lua` |
| server | `pr_lib.callback.callOx(name, target, cb, ...)` | `bridge/callback/secure_server.lua` |
| client | `pr_lib.callback.cancel(requestId, reason?)` | — |
| server | `pr_lib.callback.cancel(requestId, reason?)` | — |
| shared | `pr_lib.callback.getMode()` | `bridge/init.lua` |
| client | `pr_lib.callback.getPending()` | — |
| server | `pr_lib.callback.getPending()` | — |
| client | `pr_lib.callback.getStats()` | — |
| server | `pr_lib.callback.getStats()` | — |
| server | `pr_lib.callback.ox(...)` | — |
| client | `pr_lib.callback.ox(name, delay, cb, ...)` | — |
| server | `pr_lib.callback.ox(name, target, cb, ...)` | `bridge/callback/secure_server.lua` |
| client | `pr_lib.callback.ox.await(name, delay, ...)` | — |
| server | `pr_lib.callback.ox.await(name, target, ...)` | `bridge/callback/secure_server.lua` |
| client | `pr_lib.callback.register(name, handler)` | `bridge/callback/secure_client.lua` |
| server | `pr_lib.callback.register(name, handler)` | `bridge/callback/secure_server.lua` |
| client | `pr_lib.callback.trigger(name, cb, ...)` | — |
| server | `pr_lib.callback.trigger(target, name, cb, ...)` | — |
| server | `pr_lib.callback.triggerClient(target, name, cb, ...)` | — |

## collections.array

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.collections.array.from(iter)` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array.isArray(tbl)` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:at(index)` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:every(testFn)` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:fill(value, start, endIndex)` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:filter(testFn)` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:find(testFn, last)` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:findIndex(testFn, last)` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:forEach(cb)` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:includes(element, fromIndex)` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:indexOf(value, last)` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:join(seperator)` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:map(cb)` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:merge(...)` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:pop()` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:push(...)` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:reduce(reducer, initialValue, reverse)` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:reverse()` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:shift()` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:slice(start, finish)` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:toReversed()` | `bridge/collections/array.lua` |
| shared | `pr_lib.collections.array:unshift(...)` | `bridge/collections/array.lua` |

## collections.heap

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.collections.heap:clear()` | `bridge/collections/heap.lua` |
| shared | `pr_lib.collections.heap:drain()` | `bridge/collections/heap.lua` |
| shared | `pr_lib.collections.heap:isEmpty()` | `bridge/collections/heap.lua` |
| shared | `pr_lib.collections.heap:peek()` | `bridge/collections/heap.lua` |
| shared | `pr_lib.collections.heap:pop()` | `bridge/collections/heap.lua` |
| shared | `pr_lib.collections.heap:push(...)` | `bridge/collections/heap.lua` |
| shared | `pr_lib.collections.heap:size()` | `bridge/collections/heap.lua` |

## collections.lru

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.collections.lru:capacity()` | `bridge/collections/lru.lua` |
| shared | `pr_lib.collections.lru:clear()` | `bridge/collections/lru.lua` |
| shared | `pr_lib.collections.lru:delete(key)` | `bridge/collections/lru.lua` |
| shared | `pr_lib.collections.lru:each()` | `bridge/collections/lru.lua` |
| shared | `pr_lib.collections.lru:get(key)` | `bridge/collections/lru.lua` |
| shared | `pr_lib.collections.lru:has(key)` | `bridge/collections/lru.lua` |
| shared | `pr_lib.collections.lru:peek(key)` | `bridge/collections/lru.lua` |
| shared | `pr_lib.collections.lru:set(key, value)` | `bridge/collections/lru.lua` |
| shared | `pr_lib.collections.lru:size()` | `bridge/collections/lru.lua` |

## collections.map

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.collections.map:clear()` | `bridge/collections/map.lua` |
| shared | `pr_lib.collections.map:delete(key)` | `bridge/collections/map.lua` |
| shared | `pr_lib.collections.map:entries()` | `bridge/collections/map.lua` |
| shared | `pr_lib.collections.map:get(key)` | `bridge/collections/map.lua` |
| shared | `pr_lib.collections.map:has(key)` | `bridge/collections/map.lua` |
| shared | `pr_lib.collections.map:isEmpty()` | `bridge/collections/map.lua` |
| shared | `pr_lib.collections.map:keys()` | `bridge/collections/map.lua` |
| shared | `pr_lib.collections.map:set(key, value)` | `bridge/collections/map.lua` |
| shared | `pr_lib.collections.map:size()` | `bridge/collections/map.lua` |
| shared | `pr_lib.collections.map:toArray()` | `bridge/collections/map.lua` |
| shared | `pr_lib.collections.map:toTable()` | `bridge/collections/map.lua` |
| shared | `pr_lib.collections.map:values()` | `bridge/collections/map.lua` |

## collections.ringbuffer

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.collections.ringbuffer:capacity()` | `bridge/collections/ringbuffer.lua` |
| shared | `pr_lib.collections.ringbuffer:clear()` | `bridge/collections/ringbuffer.lua` |
| shared | `pr_lib.collections.ringbuffer:each()` | `bridge/collections/ringbuffer.lua` |
| shared | `pr_lib.collections.ringbuffer:get(i)` | `bridge/collections/ringbuffer.lua` |
| shared | `pr_lib.collections.ringbuffer:isEmpty()` | `bridge/collections/ringbuffer.lua` |
| shared | `pr_lib.collections.ringbuffer:isFull()` | `bridge/collections/ringbuffer.lua` |
| shared | `pr_lib.collections.ringbuffer:push(value)` | `bridge/collections/ringbuffer.lua` |
| shared | `pr_lib.collections.ringbuffer:size()` | `bridge/collections/ringbuffer.lua` |
| shared | `pr_lib.collections.ringbuffer:toArray()` | `bridge/collections/ringbuffer.lua` |

## collections.selector

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.collections.selector:addSet(setName, items)` | `bridge/collections/selector.lua` |
| shared | `pr_lib.collections.selector:getAllSets()` | `bridge/collections/selector.lua` |
| shared | `pr_lib.collections.selector:getRandom(setName)` | `bridge/collections/selector.lua` |
| shared | `pr_lib.collections.selector:getRandomAmount(setName, count)` | `bridge/collections/selector.lua` |
| shared | `pr_lib.collections.selector:getRandomWeighted(setName)` | `bridge/collections/selector.lua` |
| shared | `pr_lib.collections.selector:getRandomWeightedAmount(setName, count)` | `bridge/collections/selector.lua` |
| shared | `pr_lib.collections.selector:getSet(setName)` | `bridge/collections/selector.lua` |
| shared | `pr_lib.collections.selector:removeSet(setName)` | `bridge/collections/selector.lua` |
| shared | `pr_lib.collections.selector:updateSet(setName, newItems)` | `bridge/collections/selector.lua` |

## collections.set

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.collections.set:add(value)` | `bridge/collections/set.lua` |
| shared | `pr_lib.collections.set:clear()` | `bridge/collections/set.lua` |
| shared | `pr_lib.collections.set:difference(other)` | `bridge/collections/set.lua` |
| shared | `pr_lib.collections.set:each()` | `bridge/collections/set.lua` |
| shared | `pr_lib.collections.set:equals(other)` | `bridge/collections/set.lua` |
| shared | `pr_lib.collections.set:has(value)` | `bridge/collections/set.lua` |
| shared | `pr_lib.collections.set:intersection(other)` | `bridge/collections/set.lua` |
| shared | `pr_lib.collections.set:isEmpty()` | `bridge/collections/set.lua` |
| shared | `pr_lib.collections.set:isSubsetOf(other)` | `bridge/collections/set.lua` |
| shared | `pr_lib.collections.set:remove(value)` | `bridge/collections/set.lua` |
| shared | `pr_lib.collections.set:size()` | `bridge/collections/set.lua` |
| shared | `pr_lib.collections.set:toArray()` | `bridge/collections/set.lua` |
| shared | `pr_lib.collections.set:union(other)` | `bridge/collections/set.lua` |

## core

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.addExports(name, callback)` | `init.lua` |
| shared | `pr_lib.checkDependency(resource, minimumVersion, printMessage)` | `bridge/init.lua` |
| shared | `pr_lib.deleteJson(path)` | `bridge/core.lua` |
| shared | `pr_lib.jsonExists(path)` | `bridge/core.lua` |
| shared | `pr_lib.load(path, env, optional)` | `bridge/core.lua` |
| shared | `pr_lib.loadFile(resource, fileName, env, optional)` | `bridge/core.lua` |
| shared | `pr_lib.loadJson(path, optional)` | `bridge/core.lua` |
| shared | `pr_lib.loadModule(path, env, optional)` | `bridge/core.lua` |
| shared | `pr_lib.logger(source, event, message, tag)` | `bridge/library/init.lua` |
| shared | `pr_lib.mergeJson(path, changes, options)` | `bridge/core.lua` |
| shared | `pr_lib.readJson(path, optional)` | `bridge/core.lua` |
| shared | `pr_lib.saveJson(path, value, options)` | `bridge/core.lua` |
| shared | `pr_lib.updateJson(path, changes, options)` | `bridge/core.lua` |
| shared | `pr_lib.versionCheck(repository)` | `bridge/init.lua` |
| shared | `pr_lib.waitFor(callback, message, timeout)` | `bridge/init.lua` |
| shared | `pr_lib.writeJson(path, value, options)` | `bridge/core.lua` |

## database

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `pr_lib.database.Execute(query, parameters, cb)` | — |
| client | `pr_lib.database.GetResourceName()` | `bridge/database/default/client.lua` |
| server | `pr_lib.database.GetResourceName()` | `bridge/database/default/server.lua` |
| server | `pr_lib.database.Insert(query, parameters, cb)` | — |
| server | `pr_lib.database.Prepare(...)` | — |
| server | `pr_lib.database.RawExecute(...)` | — |
| server | `pr_lib.database.Scalar(query, parameters, cb)` | — |
| server | `pr_lib.database.Select(query, parameters, cb)` | — |
| server | `pr_lib.database.Transaction(queries, parameters, cb)` | — |
| server | `pr_lib.database.Update(query, parameters, cb)` | — |
| server | `pr_lib.database.auto(query, parameters, cb)` | `bridge/database/ghmattimysql/server.lua` |
| server | `pr_lib.database.backup.create(options)` | `bridge/database/backup/server.lua` |
| server | `pr_lib.database.backup.export(options)` | `bridge/database/backup/server.lua` |
| server | `pr_lib.database.backup.run(options)` | `bridge/database/backup/server.lua` |
| server | `pr_lib.database.createBackup(options)` | — |
| client | `pr_lib.database.execute(query, parameters, cb)` | `bridge/database/default/client.lua` |
| server | `pr_lib.database.execute(query, parameters, cb)` | `bridge/database/default/server.lua` |
| client | `pr_lib.database.fetch(query, parameters, cb)` | `bridge/database/default/client.lua` |
| server | `pr_lib.database.fetch(query, parameters, cb)` | `bridge/database/default/server.lua` |
| client | `pr_lib.database.fetchAll(query, parameters, cb)` | `bridge/database/default/client.lua` |
| server | `pr_lib.database.fetchAll(query, parameters, cb)` | `bridge/database/default/server.lua` |
| client | `pr_lib.database.insert(query, parameters, cb)` | `bridge/database/default/client.lua` |
| server | `pr_lib.database.insert(query, parameters, cb)` | `bridge/database/backup/server.lua` |
| client | `pr_lib.database.isReady()` | `bridge/database/default/client.lua` |
| server | `pr_lib.database.isReady()` | `bridge/database/backup/server.lua` |
| server | `pr_lib.database.prepare(query, parameters, cb)` | `bridge/database/default/server.lua` |
| client | `pr_lib.database.query(query, parameters, cb)` | `bridge/database/default/client.lua` |
| server | `pr_lib.database.query(query, parameters, cb)` | `bridge/database/backup/server.lua` |
| server | `pr_lib.database.rawExecute(query, parameters, cb)` | `bridge/database/default/server.lua` |
| client | `pr_lib.database.read(query, parameters, cb)` | `bridge/database/default/client.lua` |
| server | `pr_lib.database.read(query, parameters, cb)` | `bridge/database/default/server.lua` |
| server | `pr_lib.database.ready(cb)` | `bridge/database/default/server.lua` |
| client | `pr_lib.database.run(query, parameters, cb)` | `bridge/database/default/client.lua` |
| server | `pr_lib.database.run(query, parameters, cb)` | `bridge/database/backup/server.lua` |
| client | `pr_lib.database.scalar(query, parameters, cb)` | `bridge/database/default/client.lua` |
| server | `pr_lib.database.scalar(query, parameters, cb)` | `bridge/database/default/server.lua` |
| client | `pr_lib.database.single(query, parameters, cb)` | `bridge/database/default/client.lua` |
| server | `pr_lib.database.single(query, parameters, cb)` | `bridge/database/backup/server.lua` |
| client | `pr_lib.database.transaction(queries, parameters, cb)` | `bridge/database/default/client.lua` |
| server | `pr_lib.database.transaction(queries, parameters, cb)` | `bridge/database/default/server.lua` |
| client | `pr_lib.database.update(query, parameters, cb)` | `bridge/database/default/client.lua` |
| server | `pr_lib.database.update(query, parameters, cb)` | `bridge/database/default/server.lua` |
| client | `pr_lib.database.write(query, parameters, cb)` | `bridge/database/default/client.lua` |
| server | `pr_lib.database.write(query, parameters, cb)` | `bridge/database/default/server.lua` |
| server | `pr_lib.sqlBackup.create(options)` | `bridge/database/backup/server.lua` |

## debug

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.debug(...)` | `bridge/debug.lua` |
| shared | `pr_lib.debug.error(...)` | `bridge/debug.lua` |
| shared | `pr_lib.debug.info(...)` | `bridge/debug.lua` |
| shared | `pr_lib.debug.isEnabled()` | `bridge/debug.lua` |
| shared | `pr_lib.debug.log(...)` | `bridge/debug.lua` |
| shared | `pr_lib.debug.setEnabled(state)` | `bridge/debug.lua` |
| shared | `pr_lib.debug.success(...)` | `bridge/debug.lua` |
| shared | `pr_lib.debug.warn(...)` | `bridge/debug.lua` |
| shared | `pr_lib.debug.warning(...)` | `bridge/debug.lua` |

## devtools

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.devtools.placeAnimatedPed(modelName, maxSlots, animations, cb, options?)` | `bridge/fivem/devtools/client.lua` |

## doorlock

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `doorlock.catalog()` | `bridge/doorlock/server.lua` |
| server | `doorlock.ensure(name, definition, group, access?)` | `bridge/doorlock/server.lua` |
| client | `doorlock.ensureRegistration(ids)` | `bridge/doorlock/client.lua` |
| server | `doorlock.getByName(name)` | `bridge/doorlock/server.lua` |
| server | `doorlock.setState(name, locked)` | `bridge/doorlock/server.lua` |
| client | `doorlock.snapshot()` | `bridge/doorlock/client.lua` |

## emotes

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `emotes.beginSession(models)` | `bridge/emotes/client.lua` |
| client | `emotes.finishSession(session)` | `bridge/emotes/client.lua` |
| client | `emotes.play(command)` | `bridge/emotes/client.lua` |

## entities

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.getClosestPlayer(coords, radius?, includePlayer?)` | `bridge/compat/entities_client.lua` |
| client | `pr_lib.getClosestVehicle(coords, radius?, includePlayerVehicle?)` | `bridge/compat/entities_client.lua` |
| client | `pr_lib.getNearbyPlayers(coords, radius?, includePlayer?)` | `bridge/compat/entities_client.lua` |
| client | `pr_lib.getNearbyVehicles(coords, radius?, includePlayerVehicle?)` | `bridge/compat/entities_client.lua` |

## environment

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client/server | `pr_lib.environment.canUseDeveloperTools(playerSource)` | `bridge/environment.lua` |
| client/server | `pr_lib.environment.getAdminAce()` | `bridge/environment.lua` |
| client/server | `pr_lib.environment.getCallbackLimits()` | `bridge/environment.lua` |
| client/server | `pr_lib.environment.getCallbackMode()` | `bridge/environment.lua` |
| client/server | `pr_lib.environment.getDeveloperAce()` | `bridge/environment.lua` |
| client/server | `pr_lib.environment.getMode()` | `bridge/environment.lua` |
| client/server | `pr_lib.environment.hasDeveloperAccess(playerSource)` | `bridge/environment.lua` |
| client/server | `pr_lib.environment.isDevelopment()` | `bridge/environment.lua` |
| client/server | `pr_lib.environment.isProduction()` | `bridge/environment.lua` |
| client/server | `pr_lib.environment.isSecureCallbackEnabled()` | `bridge/environment.lua` |
| client/server | `pr_lib.environment.isTest()` | `bridge/environment.lua` |
| client/server | `pr_lib.environment.normalizeBoolean(value, defaultValue?)` | `bridge/environment.lua` |

## events

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `pr_lib.triggerClientEvent(eventName, target, ...)` | `bridge/triggerClientEvent/server.lua` |

## fivem.aliases

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.fivem.vehicle.findClosest(coords, radius, options)` | `bridge/fivem/client.lua` |
| server | `pr_lib.fivem.vehicle.findClosest(coords, radius, options)` | `bridge/fivem/server.lua` |
| client | `pr_lib.fivem.vehicle.findInRadius(coords, radius, options)` | `bridge/fivem/client.lua` |
| server | `pr_lib.fivem.vehicle.findInRadius(coords, radius, options)` | `bridge/fivem/server.lua` |
| client | `pr_lib.fivem.vehicle.getEntity(netId, timeout)` | `bridge/fivem/client.lua` |
| server | `pr_lib.fivem.vehicle.getEntity(netId, timeout)` | `bridge/fivem/server.lua` |
| client | `pr_lib.fivem.vehicle.getNetId(entity)` | `bridge/fivem/client.lua` |
| server | `pr_lib.fivem.vehicle.getNetId(entity)` | `bridge/fivem/server.lua` |
| client | `pr_lib.fivem.vehicle.getOwner(entity)` | `bridge/fivem/client.lua` |
| server | `pr_lib.fivem.vehicle.getOwner(entity)` | `bridge/fivem/server.lua` |
| client | `pr_lib.fivem.vehicle.getProperties(vehicle)` | `bridge/fivem/client.lua` |
| client | `pr_lib.fivem.vehicle.getVehicle(vehicleOrNetId, timeout)` | `bridge/fivem/client.lua` |
| server | `pr_lib.fivem.vehicle.getVehicle(vehicleOrNetId, timeout)` | `bridge/fivem/server.lua` |
| client | `pr_lib.fivem.vehicle.resolve(vehicleOrNetId, timeout)` | `bridge/fivem/client.lua` |
| server | `pr_lib.fivem.vehicle.resolve(vehicleOrNetId, timeout)` | `bridge/fivem/server.lua` |
| client | `pr_lib.fivem.vehicle.setProperties(vehicle, props)` | `bridge/fivem/client.lua` |
| server | `pr_lib.fivem.vehicle.setProperties(vehicle, props, options)` | `bridge/fivem/server.lua` |
| client | `pr_lib.fivem.vehicles.findByModelInRadius(model, coords, radius, options)` | `bridge/fivem/client.lua` |
| server | `pr_lib.fivem.vehicles.findByModelInRadius(model, coords, radius, options)` | `bridge/fivem/server.lua` |
| client | `pr_lib.fivem.vehicles.findClosest(coords, radius, options)` | `bridge/fivem/client.lua` |
| server | `pr_lib.fivem.vehicles.findClosest(coords, radius, options)` | `bridge/fivem/server.lua` |
| client | `pr_lib.fivem.vehicles.findClosestByModel(model, coords, radius, options)` | `bridge/fivem/client.lua` |
| server | `pr_lib.fivem.vehicles.findClosestByModel(model, coords, radius, options)` | `bridge/fivem/server.lua` |
| client | `pr_lib.fivem.vehicles.findInRadius(coords, radius, options)` | `bridge/fivem/client.lua` |
| server | `pr_lib.fivem.vehicles.findInRadius(coords, radius, options)` | `bridge/fivem/server.lua` |

## fivem.blips

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.fivem.blips.describe(value, colorId)` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.getAssetImageUrl(kind, value)` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.getBlipImageUrl(value)` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.getCheckpointImageUrl(checkpointId)` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.getColorInfo(colorId)` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.getImageUrl(value)` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.getMarkerImageUrl(markerId)` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.getObjectImageUrl(model)` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.getPedImageUrl(model)` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.getPropHashId(model)` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.getPropImageUrl(model)` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.getSprite(value)` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.getSpriteId(value)` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.getSpriteName(value)` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.getVehicleImageUrl(model)` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.getWeaponImageUrl(model)` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.listColors()` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.listSprites()` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.setDocsBaseUrl(url)` | `bridge/fivem/blips/shared.lua` |
| shared | `pr_lib.fivem.blips.setRagePropsBaseUrl(url)` | `bridge/fivem/blips/shared.lua` |

## fivem.devtools

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.devtools.DrawModelBoxAtCoords(options)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.DrawPedBox(coords, heading, model, options)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.DrawPolyzone3D(options, cb)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.DrawSphereZone3D(options, cb)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.StartEntityPlacement(placementType, modelName, maxSlots, cb, options)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.createPlacement(placementType, modelName, maxSlots, cb, options)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.createPolyzone(options, cb)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.createSphereZone(options, cb)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.drawModelBoxAtCoords(options)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.drawPedBox(coords, heading, model, options)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.drawPolyzone3D(options, cb)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.drawSphereZone(options, cb)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.drawSphereZone3D(options, cb)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.placeAnimatedPed(modelName, maxSlots, animations, cb, options)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.placeObject(modelName, maxSlots, cb, options)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.placePed(modelName, maxSlots, cb, options)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.placeVehicle(modelName, maxSlots, cb, options)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.startEntityPlacement(placementType, modelName, maxSlots, cb, options)` | `bridge/fivem/devtools/client.lua` |
| client | `pr_lib.devtools.stop()` | `bridge/fivem/devtools/client.lua` |

## fivem.drawtext

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.drawtext.ChangeText(text, position, options)` | `bridge/fivem/drawtext/client.lua` |
| client | `pr_lib.drawtext.DrawText(text, position, options)` | `bridge/fivem/drawtext/client.lua` |
| client | `pr_lib.drawtext.DrawText2D(params)` | `bridge/fivem/drawtext/client.lua` |
| client | `pr_lib.drawtext.DrawText2d(params)` | `bridge/fivem/drawtext/client.lua` |
| client | `pr_lib.drawtext.DrawText3D(params)` | `bridge/fivem/drawtext/client.lua` |
| client | `pr_lib.drawtext.DrawText3d(params)` | `bridge/fivem/drawtext/client.lua` |
| client | `pr_lib.drawtext.HideText()` | `bridge/fivem/drawtext/client.lua` |
| client | `pr_lib.drawtext.KeyPressed(delay)` | `bridge/fivem/drawtext/client.lua` |
| client | `pr_lib.drawtext.change(text, position, options)` | `bridge/fivem/drawtext/client.lua` |
| client | `pr_lib.drawtext.draw2d(params)` | `bridge/fivem/drawtext/client.lua` |
| client | `pr_lib.drawtext.draw3d(params)` | `bridge/fivem/drawtext/client.lua` |
| client | `pr_lib.drawtext.drawText2d(params)` | `bridge/fivem/drawtext/client.lua` |
| client | `pr_lib.drawtext.drawText3d(params)` | `bridge/fivem/drawtext/client.lua` |
| client | `pr_lib.drawtext.hide()` | `bridge/fivem/drawtext/client.lua` |
| client | `pr_lib.drawtext.isOpen()` | `bridge/fivem/drawtext/client.lua` |
| client | `pr_lib.drawtext.keyPressed(delay)` | `bridge/fivem/drawtext/client.lua` |
| client | `pr_lib.drawtext.show(text, position, options)` | `bridge/fivem/drawtext/client.lua` |

## fivem.dui

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `pr_lib.dui.clear(target)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.create(options, width, height)` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.create(target, options)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.createPoly(target, options)` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.createPoly(target, options)` | `bridge/fivem/dui/server.lua` |
| server | `pr_lib.dui.createPoly4(target, options)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.createRenderTarget(target, options)` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.createRenderTarget(target, options)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.createReplaceTexture(target, options)` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.createReplaceTexture(target, options)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.createReplacement(target, options)` | `bridge/fivem/dui/client.lua` |
| client | `pr_lib.dui.createSprite(options)` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.createSprite(target, options)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.destroy(target)` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.destroy(target, id)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.disableMouse(target)` | `bridge/fivem/dui/client.lua` |
| client | `pr_lib.dui.drawSprite(target, options)` | `bridge/fivem/dui/client.lua` |
| client | `pr_lib.dui.enableMouse(target, options)` | `bridge/fivem/dui/client.lua` |
| client | `pr_lib.dui.focus(target, options)` | `bridge/fivem/dui/client.lua` |
| client | `pr_lib.dui.get(id)` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.get(id)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.list()` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.list()` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.nuiUrl(path, ownerResource)` | `bridge/fivem/dui/client.lua` |
| client | `pr_lib.dui.poly(target, options)` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.poly(target, options)` | `bridge/fivem/dui/server.lua` |
| server | `pr_lib.dui.poly4(target, options)` | `bridge/fivem/dui/server.lua` |
| server | `pr_lib.dui.remove(target, id)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.removeReplaceTexture(target, options)` | `bridge/fivem/dui/client.lua` |
| client | `pr_lib.dui.renderTarget(target, options)` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.renderTarget(target, options)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.replaceTexture(target, options)` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.replaceTexture(target, options)` | `bridge/fivem/dui/server.lua` |
| server | `pr_lib.dui.send(target, id, message)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.send(target, message)` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.sendMessage(target, id, message)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.sendMessage(target, message)` | `bridge/fivem/dui/client.lua` |
| client | `pr_lib.dui.sendMouseDown(target, button)` | `bridge/fivem/dui/client.lua` |
| client | `pr_lib.dui.sendMouseMove(target, x, y)` | `bridge/fivem/dui/client.lua` |
| client | `pr_lib.dui.sendMouseUp(target, button)` | `bridge/fivem/dui/client.lua` |
| client | `pr_lib.dui.sendMouseWheel(target, deltaX, deltaY)` | `bridge/fivem/dui/client.lua` |
| client | `pr_lib.dui.setBrightness(target, brightness)` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.setBrightness(target, id, brightness)` | `bridge/fivem/dui/server.lua` |
| server | `pr_lib.dui.setOpacity(target, id, opacity)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.setOpacity(target, opacity)` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.setUrl(target, id, url)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.setUrl(target, url)` | `bridge/fivem/dui/client.lua` |
| client | `pr_lib.dui.startPoly(target, options)` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.startSprite(target, id, options)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.startSprite(target, options)` | `bridge/fivem/dui/client.lua` |
| client | `pr_lib.dui.stopPoly(target)` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.stopPoly(target, id)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.stopRenderTarget(target)` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.stopRenderTarget(target, id)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.stopSprite(target)` | `bridge/fivem/dui/client.lua` |
| server | `pr_lib.dui.stopSprite(target, id)` | `bridge/fivem/dui/server.lua` |
| server | `pr_lib.dui.sync(target)` | `bridge/fivem/dui/server.lua` |
| client | `pr_lib.dui.toggleMouse(target, state)` | `bridge/fivem/dui/client.lua` |
| client | `pr_lib.dui.unfocus()` | `bridge/fivem/dui/client.lua` |
| client | `pr_lib.dui.url(path, ownerResource)` | `bridge/fivem/dui/client.lua` |

## fivem.gizmo

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.gizmo.await(entity, callback, offset, options)` | `bridge/fivem/gizmo/client.lua` |
| client | `pr_lib.gizmo.cancel(reason)` | `bridge/fivem/gizmo/client.lua` |
| client | `pr_lib.gizmo.confirm(reason)` | `bridge/fivem/gizmo/client.lua` |
| client | `pr_lib.gizmo.getResult()` | `bridge/fivem/gizmo/client.lua` |
| client | `pr_lib.gizmo.isActive()` | `bridge/fivem/gizmo/client.lua` |
| client | `pr_lib.gizmo.start(entity, callback, offset, options)` | `bridge/fivem/gizmo/client.lua` |
| client | `pr_lib.gizmo.stop()` | `bridge/fivem/gizmo/client.lua` |
| client | `pr_lib.gizmo.use(...)` | `bridge/fivem/gizmo/client.lua` |

## fivem.identifiers

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `pr_lib.fivem.identifiers.GetAll(source)` | `bridge/fivem/identifiers/server.lua` |
| server | `pr_lib.fivem.identifiers.GetByType(source, identifierType)` | `bridge/fivem/identifiers/server.lua` |
| server | `pr_lib.fivem.identifiers.GetLicenseSet(source, extraLicenses)` | `bridge/fivem/identifiers/server.lua` |
| server | `pr_lib.fivem.identifiers.GetPrimaryLicense(source)` | `bridge/fivem/identifiers/server.lua` |
| server | `pr_lib.fivem.identifiers.Has(source, identifier)` | `bridge/fivem/identifiers/server.lua` |
| server | `pr_lib.fivem.identifiers.getAll(source)` | `bridge/fivem/identifiers/server.lua` |
| server | `pr_lib.fivem.identifiers.getByType(source, identifierType)` | `bridge/fivem/identifiers/server.lua` |
| server | `pr_lib.fivem.identifiers.getLicenseSet(source, extraLicenses)` | `bridge/fivem/identifiers/server.lua` |
| server | `pr_lib.fivem.identifiers.getPrimaryLicense(source)` | `bridge/fivem/identifiers/server.lua` |
| server | `pr_lib.fivem.identifiers.has(source, identifier)` | `bridge/fivem/identifiers/server.lua` |

## fivem.instructionalButtons

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.fivem.instructionalButtons.create(buttons, options)` | `bridge/fivem/instructionalButtons/client.lua` |
| client | `pr_lib.fivem.instructionalButtons.show(buttons, options)` | `bridge/fivem/instructionalButtons/client.lua` |
| client | `pr_lib.fivem.instructionalButtons.showClickable(label, control, controlId, options)` | `bridge/fivem/instructionalButtons/client.lua` |
| client | `pr_lib.fivem.instructionalButtons.showSimple(label, control, options)` | `bridge/fivem/instructionalButtons/client.lua` |

## fivem.net

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.fivem.net.getEntity(netId, timeout)` | `bridge/fivem/net/client.lua` |
| server | `pr_lib.fivem.net.getEntity(netId, timeout)` | `bridge/fivem/net/server.lua` |
| client | `pr_lib.fivem.net.getNetId(entity)` | `bridge/fivem/net/client.lua` |
| server | `pr_lib.fivem.net.getNetId(entity)` | `bridge/fivem/net/server.lua` |
| client | `pr_lib.fivem.net.getOwner(entityOrNetId, timeout)` | `bridge/fivem/net/client.lua` |
| server | `pr_lib.fivem.net.getOwner(entityOrNetId, timeout)` | `bridge/fivem/net/server.lua` |
| client | `pr_lib.fivem.net.getVehicle(netId, timeout)` | `bridge/fivem/net/client.lua` |
| server | `pr_lib.fivem.net.getVehicle(netId, timeout)` | `bridge/fivem/net/server.lua` |
| client | `pr_lib.fivem.net.isValidNetId(netId)` | `bridge/fivem/net/client.lua` |
| server | `pr_lib.fivem.net.isValidNetId(netId)` | `bridge/fivem/net/server.lua` |
| client | `pr_lib.fivem.net.resolveVehicle(vehicleOrNetId, timeout)` | `bridge/fivem/net/client.lua` |
| server | `pr_lib.fivem.net.resolveVehicle(vehicleOrNetId, timeout)` | `bridge/fivem/net/server.lua` |

## fivem.objects

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.fivem.objects.findObjectsInRadius(coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.findObjectsInRadius(coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.findObjectsInRadiusUsingPool(coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.findObjectsInRadiusUsingPool(coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.findVehiclesInRadius(coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.findVehiclesInRadius(coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.findVehiclesInRadiusUsingPool(coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.findVehiclesInRadiusUsingPool(coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.freezeByModelInRadius(model, coords, radius, state)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.freezeByModelInRadius(model, coords, radius, state)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getByModelInRadius(model, coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getByModelInRadius(model, coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getByPoolInRadius(poolName, coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getByPoolInRadius(poolName, coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getClosestByModel(model, coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getClosestByModel(model, coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getClosestFromPool(poolName, coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getClosestFromPool(poolName, coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getClosestObject(coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getClosestObject(coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getClosestVehicle(coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getClosestVehicle(coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getClosestVehicleByModel(model, coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getClosestVehicleByModel(model, coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getNetworkedObjectsInRadius(coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getNetworkedObjectsInRadius(coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getObjectsByPool(poolName, coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getObjectsByPool(poolName, coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getObjectsInRadius(coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getObjectsInRadius(coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getObjectsInRadiusUsingPool(coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getObjectsInRadiusUsingPool(coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getPedsByModelInRadius(model, coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getPedsByModelInRadius(model, coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getPedsInRadius(coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getPedsInRadius(coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getPickupsInRadius(coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getPickupsInRadius(coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getPool(poolName)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getPool(poolName)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getPoolByModelInRadius(poolName, model, coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getPoolByModelInRadius(poolName, model, coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getPoolInRadius(poolName, coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getPoolInRadius(poolName, coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getPoolName(poolName)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getPoolName(poolName)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getVehiclesByModelInRadius(model, coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getVehiclesByModelInRadius(model, coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getVehiclesInRadius(coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getVehiclesInRadius(coords, radius, options)` | `bridge/fivem/objects/server.lua` |
| client | `pr_lib.fivem.objects.getVehiclesInRadiusUsingPool(coords, radius, options)` | `bridge/fivem/objects/client.lua` |
| server | `pr_lib.fivem.objects.getVehiclesInRadiusUsingPool(coords, radius, options)` | `bridge/fivem/objects/server.lua` |

## fivem.raycast

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.raycast.FromCamera(distance, flags, ignoreFlags, ignoreEntity)` | `bridge/fivem/raycast/client.lua` |
| client | `pr_lib.raycast.FromCoords(origin, destination, flags, ignoreFlags, ignoreEntity)` | `bridge/fivem/raycast/client.lua` |
| client | `pr_lib.raycast.cam(flags, ignoreFlags, distance)` | `init.lua` |
| client | `pr_lib.raycast.fromCamera(distance, flags, ignoreFlags, ignoreEntity)` | `bridge/fivem/raycast/client.lua` |
| client | `pr_lib.raycast.fromCoords(origin, destination, flags, ignoreFlags, ignoreEntity)` | `bridge/fivem/raycast/client.lua` |

## fivem.streaming

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.fivem.streaming.PerformAction(data)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.PlayAction(data)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.PlayAnim(data, clip, duration, options)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.PlayAnimation(data, clip, duration, options)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.PlayInteraction(data)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.RequestAnimDict(asset, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.RequestAnimSet(asset, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.RequestAudioBank(asset, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.RequestModel(model, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.RequestNamedPtfxAsset(asset, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.RequestScaleformMovie(asset, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.RequestStreamedTextureDict(asset, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.configureEntity(entity, options)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.createEntity(placementType, model, coords, heading, options)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.createObject(model, coords, options)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.createPed(model, coords, heading, options)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.createProp(model, coords, options)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.createVehicle(model, coords, heading, options)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.delete(entity)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.deleteEntity(entity)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.findGroundZ(coords, options)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.getModelDimensions(model, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.getModelGroundOffset(model, timeout)` | `bridge/fivem/streaming/client.lua` |
| server | `pr_lib.fivem.streaming.hash(model)` | `bridge/fivem/streaming/server.lua` |
| client | `pr_lib.fivem.streaming.loadAnimDict(asset, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.loadWeaponAsset(model, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.performAction(data)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.placeEntityProperly(entity, placementType, options)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.playAction(data)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.playAnim(data, clip, duration, options)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.playAnimation(data, clip, duration, options)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.playInteraction(data)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.releaseAnimDict(animDict)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.releaseAnimSet(animSet)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.releaseAudioBank(audioBank)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.releaseModel(model)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.releasePtfxAsset(asset)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.releaseScaleformMovie(handle)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.releaseTextureDict(textureDict)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.releaseWeaponAsset(model)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.requestAnimDict(animDict, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.requestAnimSet(animSet, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.requestAudioBank(audioBank, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.requestModel(model, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.requestPtfxAsset(asset, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.requestScaleformMovie(name, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.requestTextureDict(textureDict, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.requestWeaponAsset(model, timeout)` | `bridge/fivem/streaming/client.lua` |
| client | `pr_lib.fivem.streaming.setEntityTransform(entity, coords, heading, options)` | `bridge/fivem/streaming/client.lua` |

## fivem.tuning

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.fivem.tuning.apply(vehicle, props, options)` | `bridge/fivem/tuning/client.lua` |
| server | `pr_lib.fivem.tuning.apply(vehicle, props, options)` | `bridge/fivem/tuning/server.lua` |
| client | `pr_lib.fivem.tuning.applyNetId(netId, props, options)` | `bridge/fivem/tuning/client.lua` |
| server | `pr_lib.fivem.tuning.applyNetId(netId, props, target, options)` | `bridge/fivem/tuning/server.lua` |
| client | `pr_lib.fivem.tuning.get(vehicle)` | `bridge/fivem/tuning/client.lua` |
| client | `pr_lib.fivem.tuning.repair(vehicle)` | `bridge/fivem/tuning/client.lua` |
| client | `pr_lib.fivem.tuning.restore(vehicle, snapshot, options)` | `bridge/fivem/tuning/client.lua` |
| server | `pr_lib.fivem.tuning.restore(vehicle, snapshot, options)` | `bridge/fivem/tuning/server.lua` |
| client | `pr_lib.fivem.tuning.setExtra(vehicle, extraId, state)` | `bridge/fivem/tuning/client.lua` |
| client | `pr_lib.fivem.tuning.setFuel(vehicle, fuelLevel)` | `bridge/fivem/tuning/client.lua` |
| client | `pr_lib.fivem.tuning.setMod(vehicle, modType, modIndex, customTires)` | `bridge/fivem/tuning/client.lua` |
| client | `pr_lib.fivem.tuning.setNeon(vehicle, enabled, color)` | `bridge/fivem/tuning/client.lua` |
| client | `pr_lib.fivem.tuning.setPlate(vehicle, plate)` | `bridge/fivem/tuning/client.lua` |
| client | `pr_lib.fivem.tuning.setXenon(vehicle, enabled, color)` | `bridge/fivem/tuning/client.lua` |
| server | `pr_lib.fivem.tuning.snapshot()` | `bridge/fivem/tuning/server.lua` |
| client | `pr_lib.fivem.tuning.snapshot(vehicle)` | `bridge/fivem/tuning/client.lua` |
| client | `pr_lib.fivem.tuning.toggleMod(vehicle, modType, state)` | `bridge/fivem/tuning/client.lua` |

## fivem.ui

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.setClipboard(value)` | — |
| client | `pr_lib.ui.Draw2DText(text, x, y, scale, textColor, font)` | `bridge/fivem/ui/client.lua` |
| client | `pr_lib.ui.Draw3DText(text, coords, scale, textColor, font)` | `bridge/fivem/ui/client.lua` |
| client | `pr_lib.ui.DrawRect(x, y, width, height, rectColor)` | `bridge/fivem/ui/client.lua` |
| client | `pr_lib.ui.draw2DText(text, x, y, scale, textColor, font)` | `bridge/fivem/ui/client.lua` |
| client | `pr_lib.ui.draw3DText(text, coords, scale, textColor, font)` | `bridge/fivem/ui/client.lua` |
| client | `pr_lib.ui.drawRect(x, y, width, height, rectColor)` | `bridge/fivem/ui/client.lua` |

## fivem.vehicleCache

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.fivem.vehicleCache.clear(vehicleOrNetId)` | `bridge/fivem/vehicleCache/shared.lua` |
| shared | `pr_lib.fivem.vehicleCache.clearAll()` | `bridge/fivem/vehicleCache/shared.lua` |
| shared | `pr_lib.fivem.vehicleCache.get(vehicleOrNetId)` | `bridge/fivem/vehicleCache/shared.lua` |
| shared | `pr_lib.fivem.vehicleCache.getByPlate(plate)` | `bridge/fivem/vehicleCache/shared.lua` |
| shared | `pr_lib.fivem.vehicleCache.getPersistentMeta(vehicle)` | `bridge/fivem/vehicleCache/shared.lua` |
| shared | `pr_lib.fivem.vehicleCache.getState(vehicle, name)` | `bridge/fivem/vehicleCache/shared.lua` |
| shared | `pr_lib.fivem.vehicleCache.getStateKey(name)` | `bridge/fivem/vehicleCache/shared.lua` |
| shared | `pr_lib.fivem.vehicleCache.set(vehicleOrNetId, data)` | `bridge/fivem/vehicleCache/shared.lua` |
| shared | `pr_lib.fivem.vehicleCache.setPersistentMeta(vehicle, meta)` | `bridge/fivem/vehicleCache/shared.lua` |
| shared | `pr_lib.fivem.vehicleCache.setState(vehicle, name, value, replicated)` | `bridge/fivem/vehicleCache/shared.lua` |

## fivem.vehicleProperties

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.fivem.getVehicleProperties(vehicle)` | — |
| client | `pr_lib.fivem.setVehicleProperties(vehicle, props)` | `bridge/fivem/vehicleProperties/client.lua` |
| server | `pr_lib.fivem.setVehicleProperties(vehicle, props, options)` | `bridge/fivem/vehicleProperties/server.lua` |
| client | `pr_lib.vehicleProperties.GetVehicleProperties(vehicle)` | `bridge/fivem/vehicleProperties/client.lua` |
| server | `pr_lib.vehicleProperties.SetNetIdProperties(netId, props, target, options)` | `bridge/fivem/vehicleProperties/server.lua` |
| client | `pr_lib.vehicleProperties.SetVehicleProperties(vehicle, props, fixVehicle)` | `bridge/fivem/vehicleProperties/client.lua` |
| server | `pr_lib.vehicleProperties.SetVehicleProperties(vehicle, props, options)` | `bridge/fivem/vehicleProperties/server.lua` |
| client | `pr_lib.vehicleProperties.get(vehicle)` | `bridge/fivem/vehicleProperties/client.lua` |
| client | `pr_lib.vehicleProperties.set(vehicle, props, fixVehicle)` | `bridge/fivem/vehicleProperties/client.lua` |
| server | `pr_lib.vehicleProperties.set(vehicle, props, options)` | `bridge/fivem/vehicleProperties/server.lua` |
| server | `pr_lib.vehicleProperties.setNetId(netId, props, target, options)` | `bridge/fivem/vehicleProperties/server.lua` |

## fivem.vehicleState

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.fivem.vehicleState.channel(name, defaults)` | `bridge/fivem/vehicleState/shared.lua` |
| shared | `pr_lib.fivem.vehicleState.clearWatchers()` | `bridge/fivem/vehicleState/shared.lua` |
| shared | `pr_lib.fivem.vehicleState.get(entity, channel, key, options)` | `bridge/fivem/vehicleState/shared.lua` |
| shared | `pr_lib.fivem.vehicleState.getMetrics()` | `bridge/fivem/vehicleState/shared.lua` |
| shared | `pr_lib.fivem.vehicleState.props.link(prop, vehicle, data, options)` | `bridge/fivem/vehicleState/shared.lua` |
| shared | `pr_lib.fivem.vehicleState.registerChannel(name, defaults)` | `bridge/fivem/vehicleState/shared.lua` |
| shared | `pr_lib.fivem.vehicleState.remove(...)` | `bridge/fivem/vehicleState/shared.lua` |
| shared | `pr_lib.fivem.vehicleState.set(...)` | `bridge/fivem/vehicleState/shared.lua` |
| shared | `pr_lib.fivem.vehicleState.setMany(entity, channel, values, options)` | `bridge/fivem/vehicleState/shared.lua` |
| shared | `pr_lib.fivem.vehicleState.snapshot(entity, channel, keys, options)` | `bridge/fivem/vehicleState/shared.lua` |
| shared | `pr_lib.fivem.vehicleState.unwatch(id)` | `bridge/fivem/vehicleState/shared.lua` |
| shared | `pr_lib.fivem.vehicleState.update(entity, channel, key, updater, options)` | `bridge/fivem/vehicleState/shared.lua` |
| shared | `pr_lib.fivem.vehicleState.wait(entity, channel, key, predicate, timeout, options)` | `bridge/fivem/vehicleState/shared.lua` |
| shared | `pr_lib.fivem.vehicleState.watch(entity, channel, key, callback, options)` | `bridge/fivem/vehicleState/shared.lua` |
| shared | `pr_lib.fivem.vehicleState.watchAny(channel, key, callback, options)` | `bridge/fivem/vehicleState/shared.lua` |

## framework

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `pr_lib.framework.AddAccountBalance(source, account, amount, reason)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.AddItem(source, itemName, count, metadata, slot)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.AddJobAccountBalance(account, amount, reason)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.AddPlayerAccountBalance(source, account, amount, reason)` | `bridge/framework_normalizer.lua` |
| shared | `pr_lib.framework.AddPlayerStatus(source, status, amount)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.AddPlayerToGang(citizenid, gangName, grade)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.AddPlayerToJob(citizenid, jobName, grade)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.AddWeapon(source, data)` | `bridge/frameworks/custom/server.lua` |
| server | `pr_lib.framework.CanCarryItem(source, itemName, count, metadata)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.ClearPlayerInventory(source)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.CreateWeaponData(source, data, weaponData)` | `bridge/frameworks/custom/server.lua` |
| server | `pr_lib.framework.DeleteOwnedVehicle(plate)` | `bridge/frameworks/custom/server.lua` |
| client | `pr_lib.framework.GetAccountBalance(account)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetAccountBalance(source, account)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetAllPlayers()` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.GetClosestPlayer()` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.GetClosestVehicle()` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetCoords(source, withHeading)` | `bridge/frameworks/custom/server.lua` |
| server | `pr_lib.framework.GetFrameworkGangs()` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetFrameworkJobs()` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetIdentifier(source)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetItemByName(source, itemName, metadata, slot)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetItemBySlot(source, slot)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.GetItemCount(itemName, metadata, strict)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetItemCount(source, itemName, metadata, strict)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetItemData(source, itemName, metadata, slot)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetItemLabel(itemName)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetItemlabel(itemName)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetJobAccountBalance(account)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetJobCount(jobName)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.GetJobInfo()` | `bridge/frameworks/custom/client.lua` |
| client | `pr_lib.framework.GetMoney(account)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetOfflinePlayer(identifier)` | `bridge/frameworks/qbx/server.lua` |
| server | `pr_lib.framework.GetOwnedVehicleData(plate)` | `bridge/frameworks/custom/server.lua` |
| server | `pr_lib.framework.GetOwnedVehicleOwner(plate)` | `bridge/frameworks/custom/server.lua` |
| shared | `pr_lib.framework.GetPhoneProfile(source)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.GetPlayer()` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetPlayer(source)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetPlayerAccountBalance(source, account)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.GetPlayerData()` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetPlayerData(source)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.GetPlayerDob()` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetPlayerDob(source)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.GetPlayerFromId()` | `bridge/frameworks/forge/consumer_schema.lua` |
| server | `pr_lib.framework.GetPlayerFromId(source)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetPlayerFromIdentifier(identifier)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.GetPlayerGender()` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetPlayerGender(source)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.GetPlayerGroup()` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetPlayerGroup(source)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.GetPlayerIdentifier()` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetPlayerIdentifier(source)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.GetPlayerInventory()` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetPlayerInventory(source)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.GetPlayerJob()` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetPlayerJob(source)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.GetPlayerMetadata(key)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetPlayerMetadata(source, key)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.GetPlayerName()` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetPlayerName(source)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetPlayerNameByIdentifier(identifier)` | `bridge/frameworks/custom/server.lua` |
| shared | `pr_lib.framework.GetPlayerStatus(source, status)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.GetResourceName()` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetResourceName()` | `bridge/framework_normalizer.lua` |
| shared | `pr_lib.framework.GetVehicleData(model)` | `bridge/framework_normalizer.lua` |
| shared | `pr_lib.framework.GetVehiclesByHash(model)` | `bridge/framework_normalizer.lua` |
| client/server | `pr_lib.framework.GetVehiclesByHash(model?)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.GetWeapon(source, name)` | `bridge/frameworks/custom/server.lua` |
| client | `pr_lib.framework.HasItem(itemName, count, metadata, strict)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.HasItem(source, itemName, count, metadata, strict)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.HasPermission(source, permissions)` | `bridge/frameworks/forge/server_factory.lua` |
| client | `pr_lib.framework.HideTextUI()` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.InsertOwnedVehicle(plate, owner, vehicle)` | `bridge/frameworks/custom/server.lua` |
| server | `pr_lib.framework.InventoryManagement(source, data)` | `bridge/frameworks/qb/server.lua` |
| client | `pr_lib.framework.IsPlayerDead()` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.IsPlayerLoaded()` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.IsSessionReady()` | `bridge/frameworks/qbx/client.lua` |
| server | `pr_lib.framework.Items(itemName)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.Notify(message, kind, duration)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.PlayerHasJob(jobName, grade)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.PlayerHasJob(source, jobName, grade)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.RegisterCallback(name, callback)` | `bridge/frameworks/custom/server.lua` |
| server | `pr_lib.framework.RegisterUsableItem(itemName, callback)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.RemoveAccountBalance(source, account, amount, reason)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.RemoveItem(source, itemName, count, metadata, slot)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.RemoveJobAccountBalance(account, amount, reason)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.RemovePlayerAccountBalance(source, account, amount, reason)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.RemovePlayerFromGang(citizenid, gangName)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.RemovePlayerFromJob(citizenid, jobName)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.RemoveWeapon(source, data)` | `bridge/frameworks/custom/server.lua` |
| server | `pr_lib.framework.SetMetadata(source, slot, metadata)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.SetPlayerDuty(source, onDuty)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.SetPlayerJob(source, jobName, grade)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.SetPlayerMetadata(source, key, value)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.SetPlayerPrimaryGang(citizenid, gangName)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.SetPlayerPrimaryJob(citizenid, jobName)` | `bridge/framework_normalizer.lua` |
| shared | `pr_lib.framework.SetPlayerStatus(source, status, value)` | `bridge/framework_normalizer.lua` |
| shared | `pr_lib.framework.SetVehiclePersistence(vehicle, enabled)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.ShowTextUI(text)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.addMoney(src, amount, account, reason)` | `bridge/frameworks/esx/server.lua` |
| server | `pr_lib.framework.addPlayerMoney(source, account, amount, reason)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.addPlayerStatus(source, status, amount)` | `bridge/frameworks/forge/server_factory.lua` |
| server | `pr_lib.framework.addSocietyBalance(account, amount, reason)` | `bridge/frameworks/custom/server.lua` |
| client | `pr_lib.framework.getCharacterName()` | `bridge/frameworks/qb/client.lua` |
| server | `pr_lib.framework.getItemByName(name)` | `bridge/frameworks/qb/server.lua` |
| server | `pr_lib.framework.getPlayerDOB(source)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.getPlayerFromId()` | `bridge/frameworks/forge/consumer_schema.lua` |
| server | `pr_lib.framework.getPlayerFromId(source)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.getPlayerGroup(source)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.getPlayerHeight(source)` | `bridge/frameworks/custom/server.lua` |
| client | `pr_lib.framework.getPlayerJob(dataType?)` | `bridge/frameworks/forge/normalization_factory.lua` |
| server | `pr_lib.framework.getPlayerJob(source, dataType)` | `bridge/framework_normalizer.lua` |
| client | `pr_lib.framework.getPlayerMetadata(key)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.getPlayerMetadata(source, key)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.getPlayerMoney(source, account)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.getPlayerName(source)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.getPlayerSex(source)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.getPlayerSourceFromPlayer(player)` | `bridge/frameworks/custom/server.lua` |
| server | `pr_lib.framework.getPlayerStatus(source, status)` | `bridge/frameworks/forge/server_factory.lua` |
| server | `pr_lib.framework.removePlayerMoney(source, account, amount, reason)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.removeSocietyBalance(account, amount, reason)` | `bridge/frameworks/custom/server.lua` |
| server | `pr_lib.framework.setPlayerMetadata(source, key, value)` | `bridge/framework_normalizer.lua` |
| server | `pr_lib.framework.setPlayerStatus(source, status, value)` | `bridge/frameworks/forge/server_factory.lua` |
| server | `pr_lib.framework.takeMoney(src, amount, reason)` | `bridge/frameworks/qbx/server.lua` |
| client | `pr_lib.framework.toggleOutfit(wear, outfits)` | `bridge/frameworks/custom/client.lua` |

## frameworkRouting

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.frameworkRouting.assertAllowed(source, owner)` | `bridge/compat/framework_routing.lua` |
| shared | `pr_lib.frameworkRouting.forget(owner)` | `bridge/compat/framework_routing.lua` |
| shared | `pr_lib.frameworkRouting.getActive()` | `bridge/compat/framework_routing.lua` |
| shared | `pr_lib.frameworkRouting.isNative(name)` | `bridge/compat/framework_routing.lua` |
| shared | `pr_lib.frameworkRouting.select(supported)` | `bridge/compat/framework_routing.lua` |

## fuel

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.fuel.GetFuel(vehicle)` | `bridge/fuel/cdn/client.lua` |
| client | `pr_lib.fuel.GetResourceName()` | `bridge/fuel/cdn/client.lua` |
| client | `pr_lib.fuel.SetFuel(vehicle, amount, type)` | `bridge/fuel/cdn/client.lua` |

## garage

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.garage.commitPropertyGarageDraft(options)` | `bridge/garages/client.lua` |
| client | `pr_lib.garage.createPropertyGarage(options, done)` | `bridge/garages/client.lua` |
| client | `pr_lib.garage.getProvider()` | `bridge/garages/client.lua` |
| server | `pr_lib.garage.getProvider()` | `bridge/garages/server.lua` |
| client | `pr_lib.garage.registerProperty(options)` | `bridge/garages/client.lua` |
| server | `pr_lib.garage.registerProperty(options)` | `bridge/garages/server.lua` |
| client | `pr_lib.garage.unregisterProperty(handle)` | `bridge/garages/client.lua` |
| server | `pr_lib.garage.validateLink(propertyId, data)` | `bridge/garages/server.lua` |

## getLocales

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client/server | `pr_lib.getLocales(invokingResource?)` | `bridge/library/init.lua` |

## github

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.github.checkDependency(resource, minimumVersion, printMessage)` | `bridge/github/client.lua` |
| server | `pr_lib.github.checkDependency(resource, minimumVersion, printMessage)` | `bridge/github/server.lua` |
| server | `pr_lib.github.versionCheck(repository)` | `bridge/github/server.lua` |

## ids

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.ids.CreateUniqueId(registry, length, pattern)` | `bridge/utils/ids.lua` |
| shared | `pr_lib.ids.createUniqueId(registry, length, pattern)` | `bridge/utils/ids.lua` |

## input

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.inputDialog(heading, rows, options)` | — |

## interact

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.interact.AddEntityBoneInteraction(data)` | `bridge/interact/api.lua` |
| client | `pr_lib.interact.AddEntityInteraction(data)` | `bridge/interact/api.lua` |
| client | `pr_lib.interact.AddGlobalPlayerInteraction(data)` | `bridge/interact/api.lua` |
| client | `pr_lib.interact.AddGlobalVehicleInteraction(data)` | `bridge/interact/api.lua` |
| client | `pr_lib.interact.AddInteraction(data)` | `bridge/interact/api.lua` |
| client | `pr_lib.interact.AddLocalEntityInteraction(data)` | `bridge/interact/api.lua` |
| client | `pr_lib.interact.AddModelInteraction(data)` | `bridge/interact/api.lua` |
| client | `pr_lib.interact.Disable(state)` | `bridge/interact/api.lua` |
| client | `pr_lib.interact.RemoveEntityInteraction(netId, id)` | `bridge/interact/api.lua` |
| client | `pr_lib.interact.RemoveGlobalPlayerInteraction(id)` | `bridge/interact/api.lua` |
| client | `pr_lib.interact.RemoveGlobalVehicleInteraction(id)` | `bridge/interact/api.lua` |
| client | `pr_lib.interact.RemoveInteraction(id)` | `bridge/interact/api.lua` |
| client | `pr_lib.interact.RemoveInteractionByEntity(entity)` | `bridge/interact/api.lua` |
| client | `pr_lib.interact.RemoveInteractionOption(id, name)` | `bridge/interact/api.lua` |
| client | `pr_lib.interact.RemoveLocalEntityInteraction(entity, id)` | `bridge/interact/api.lua` |
| client | `pr_lib.interact.RemoveModelInteraction(models, id)` | `bridge/interact/api.lua` |
| client | `pr_lib.interact.UpdateInteraction(id, options)` | `bridge/interact/api.lua` |
| client | `pr_lib.interact.addEntityBoneInteraction(data)` | `bridge/interact/client.lua` |
| client | `pr_lib.interact.addEntityInteraction(data)` | `bridge/interact/client.lua` |
| client | `pr_lib.interact.addGlobalPlayerInteraction(data)` | `bridge/interact/client.lua` |
| client | `pr_lib.interact.addGlobalVehicleInteraction(data)` | `bridge/interact/client.lua` |
| client | `pr_lib.interact.addInteraction(data)` | `bridge/interact/client.lua` |
| client | `pr_lib.interact.addLocalEntityInteraction(data)` | `bridge/interact/client.lua` |
| client | `pr_lib.interact.addModelInteraction(data)` | `bridge/interact/client.lua` |
| client | `pr_lib.interact.disable(state)` | `bridge/interact/client.lua` |
| client | `pr_lib.interact.removeInteraction(id)` | `bridge/interact/client.lua` |
| client | `pr_lib.interact.removeInteractionByEntity(entity)` | `bridge/interact/client.lua` |
| client | `pr_lib.interact.removeInteractionOption(id, name)` | `bridge/interact/client.lua` |
| client | `pr_lib.interact.updateInteraction(id, options)` | `bridge/interact/client.lua` |

## interface

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `exports.pr_bridge:CanOpenForgeBossPanel(source)` | `interface/server/config.lua` |
| client | `pr_lib.getVisualConfig()` | `interface/client/ui.lua` |
| client | `pr_lib.openVisualAdminMenu(parentMenu)` | `interface/client/ui.lua` |

## inventory

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `pr_lib.inventory.AddItem(inv, item, count, metadata, slot, cb)` | `bridge/inventories/ak47/server.lua` |
| server | `pr_lib.inventory.AddItemIntoStash(id, item, amount, slot, metadata, slots, maxWeight)` | `bridge/inventories/quasar/server.lua` |
| server | `pr_lib.inventory.AddStashItems(id, items)` | `bridge/inventories/compat/server.lua` |
| server | `pr_lib.inventory.AddTrunkItems(identifier, items)` | `bridge/inventories/qb/server.lua` |
| server | `pr_lib.inventory.CanCarryAmount(inv, item)` | `bridge/inventories/ox/server.lua` |
| server | `pr_lib.inventory.CanCarryItem(inv, item, count, metadata)` | `bridge/inventories/ak47/server.lua` |
| server | `pr_lib.inventory.CanCarryWeight(inv, weight)` | `bridge/inventories/ox/server.lua` |
| server | `pr_lib.inventory.CanSwapItem(inv, firstItem, firstItemCount, testItem, testItemCount)` | `bridge/inventories/ox/server.lua` |
| server | `pr_lib.inventory.CheckItemValid(source, name, count)` | `bridge/inventories/codem/server.lua` |
| server | `pr_lib.inventory.ClearInventory(inv, keep)` | `bridge/inventories/ak47/server.lua` |
| server | `pr_lib.inventory.ClearOtherInventory(type, id)` | `bridge/inventories/quasar/server.lua` |
| server | `pr_lib.inventory.ClearPlayerInventory(inv, keep)` | `bridge/inventories/compat/server.lua` |
| server | `pr_lib.inventory.ClearStash(id)` | `bridge/inventories/compat/server.lua` |
| server | `pr_lib.inventory.ConfiscateInventory(source)` | `bridge/inventories/ox/server.lua` |
| server | `pr_lib.inventory.CreateDropFromPlayer(playerId)` | `bridge/inventories/ox/server.lua` |
| server | `pr_lib.inventory.CreateTemporaryStash(properties)` | `bridge/inventories/ox/server.lua` |
| server | `pr_lib.inventory.CreateUsableItem(item, cb)` | `bridge/inventories/origen/server.lua` |
| server | `pr_lib.inventory.CustomDrop(prefix, items, coords, slots, maxWeight, instance, model)` | `bridge/inventories/ox/server.lua` |
| server | `pr_lib.inventory.GetContainerFromSlot(inv, slotId)` | `bridge/inventories/ox/server.lua` |
| server | `pr_lib.inventory.GetCurrentWeapon(inv)` | `bridge/inventories/ox/server.lua` |
| server | `pr_lib.inventory.GetEmptySlot(inv)` | `bridge/inventories/ox/server.lua` |
| client | `pr_lib.inventory.GetImagePath(item)` | `bridge/inventories/ak47/client.lua` |
| server | `pr_lib.inventory.GetImagePath(item)` | `bridge/inventories/ak47/server.lua` |
| server | `pr_lib.inventory.GetInventory(inv, owner)` | `bridge/inventories/ak47/server.lua` |
| client | `pr_lib.inventory.GetInventoryImg(image)` | `bridge/inventory_normalizer.lua` |
| server | `pr_lib.inventory.GetInventoryImg(image)` | `bridge/inventory_normalizer.lua` |
| server | `pr_lib.inventory.GetInventoryItems(inv, owner)` | `bridge/inventories/ak47/server.lua` |
| server | `pr_lib.inventory.GetItem(inv, item, metadata, returnsCount)` | `bridge/inventories/ak47/server.lua` |
| server | `pr_lib.inventory.GetItemByName(inv, item, metadata, returnsCount)` | `bridge/inventories/ak47/server.lua` |
| server | `pr_lib.inventory.GetItemBySlot(inv, slot)` | `bridge/inventories/codem/server.lua` |
| server | `pr_lib.inventory.GetItemCount(inv, itemName, metadata, strict)` | `bridge/inventories/ak47/server.lua` |
| client | `pr_lib.inventory.GetItemCount(itemName, metadata, strict)` | `bridge/inventories/ak47/client.lua` |
| client | `pr_lib.inventory.GetItemInfo(item)` | `bridge/inventories/qb/client.lua` |
| server | `pr_lib.inventory.GetItemInfo(item)` | `bridge/inventories/qb/server.lua` |
| client | `pr_lib.inventory.GetItemLabel(item)` | `bridge/inventories/ak47/client.lua` |
| server | `pr_lib.inventory.GetItemLabel(item)` | `bridge/inventories/ak47/server.lua` |
| client | `pr_lib.inventory.GetItemList()` | `bridge/inventories/codem/client.lua` |
| server | `pr_lib.inventory.GetItemSlots(inv, item, metadata)` | `bridge/inventories/ox/server.lua` |
| client | `pr_lib.inventory.GetPlayerInventory()` | `bridge/inventories/ak47/client.lua` |
| server | `pr_lib.inventory.GetPlayerInventory(source)` | `bridge/inventories/compat/server.lua` |
| client | `pr_lib.inventory.GetPlayerItems()` | `bridge/inventories/ak47/client.lua` |
| client | `pr_lib.inventory.GetPlayerMaxWeight()` | `bridge/inventories/origen/client.lua` |
| client | `pr_lib.inventory.GetPlayerWeight()` | `bridge/inventories/origen/client.lua` |
| client | `pr_lib.inventory.GetResourceName()` | `bridge/inventories/ak47/client.lua` |
| server | `pr_lib.inventory.GetResourceName()` | `bridge/inventories/compat/server.lua` |
| server | `pr_lib.inventory.GetSlot(inv, slot)` | `bridge/inventories/compat/server.lua` |
| server | `pr_lib.inventory.GetSlotForItem(inv, itemName, metadata)` | `bridge/inventories/ox/server.lua` |
| server | `pr_lib.inventory.GetSlotIdWithItem(inv, itemName, metadata, strict)` | `bridge/inventories/ox/server.lua` |
| client | `pr_lib.inventory.GetSlotIdWithItem(itemName, metadata, strict)` | `bridge/inventories/ox/client.lua` |
| server | `pr_lib.inventory.GetSlotIdsWithItem(inv, itemName, metadata, strict)` | `bridge/inventories/ox/server.lua` |
| client | `pr_lib.inventory.GetSlotIdsWithItem(itemName, metadata, strict)` | `bridge/inventories/ox/client.lua` |
| server | `pr_lib.inventory.GetSlotWithItem(inv, itemName, metadata, strict)` | `bridge/inventories/ox/server.lua` |
| client | `pr_lib.inventory.GetSlotWithItem(itemName, metadata, strict)` | `bridge/inventories/ox/client.lua` |
| server | `pr_lib.inventory.GetSlotsWithItem(inv, itemName, metadata, strict)` | `bridge/inventories/ox/server.lua` |
| client | `pr_lib.inventory.GetSlotsWithItem(itemName, metadata, strict)` | `bridge/inventories/ox/client.lua` |
| server | `pr_lib.inventory.GetStashItems(id)` | `bridge/inventories/codem/server.lua` |
| server | `pr_lib.inventory.GetTotalUsedSlots(source)` | `bridge/inventories/quasar/server.lua` |
| server | `pr_lib.inventory.GetTotalWeight(items)` | `bridge/inventories/codem/server.lua` |
| server | `pr_lib.inventory.GetWeaponAttachmentItems()` | `bridge/inventories/quasar/server.lua` |
| server | `pr_lib.inventory.HasItem(inv, item, count, metadata, strict)` | `bridge/inventories/ak47/server.lua` |
| client | `pr_lib.inventory.HasItem(item, count, metadata, strict)` | `bridge/inventories/ak47/client.lua` |
| server | `pr_lib.inventory.InspectInventory(target, source)` | `bridge/inventories/ox/server.lua` |
| client | `pr_lib.inventory.Items(itemName)` | `bridge/inventories/codem/client.lua` |
| server | `pr_lib.inventory.Items(itemName)` | `bridge/inventories/ak47/server.lua` |
| server | `pr_lib.inventory.LoadInventory(source, identifier)` | `bridge/inventories/codem/server.lua` |
| server | `pr_lib.inventory.OpenPlayerInventory(src, target)` | `bridge/inventories/qb/server.lua` |
| server | `pr_lib.inventory.OpenShop(src, shopTitle)` | `bridge/inventories/qb/server.lua` |
| server | `pr_lib.inventory.OpenStash(source, id)` | `bridge/inventories/ak47/server.lua` |
| server | `pr_lib.inventory.RegisterShop(shopTitle, invData, shopCoords, shopGroups)` | `bridge/inventories/ox/server.lua` |
| server | `pr_lib.inventory.RegisterStash(id, label, slots, maxWeight, owner, groups, coords)` | `bridge/inventories/ak47/server.lua` |
| client | `pr_lib.inventory.RegisterStash(id, slots, weight)` | `bridge/inventories/quasar/client.lua` |
| server | `pr_lib.inventory.RegisterUsableItem(item, cb, options)` | `bridge/inventories/origen/server.lua` |
| server | `pr_lib.inventory.RemoveItem(inv, item, count, metadata, slot)` | `bridge/inventories/ak47/server.lua` |
| server | `pr_lib.inventory.RemoveItemIntoStash(id, item, amount, slot, slots, maxWeight)` | `bridge/inventories/quasar/server.lua` |
| server | `pr_lib.inventory.ReturnInventory(source)` | `bridge/inventories/ox/server.lua` |
| server | `pr_lib.inventory.SaveInventory(source, offline)` | `bridge/inventories/codem/server.lua` |
| server | `pr_lib.inventory.Search(inv, search, item, metadata)` | `bridge/inventories/ox/server.lua` |
| client | `pr_lib.inventory.Search(search, item, metadata)` | `bridge/inventories/codem/client.lua` |
| server | `pr_lib.inventory.SetDurability(inv, slot, durability)` | `bridge/inventories/ox/server.lua` |
| server | `pr_lib.inventory.SetInventoryItems(source, item, amount)` | `bridge/inventories/codem/server.lua` |
| server | `pr_lib.inventory.SetItemBySlot(source, slot, itemdata)` | `bridge/inventories/codem/server.lua` |
| server | `pr_lib.inventory.SetItemMetadata(inv, slot, metadata)` | `bridge/inventories/codem/server.lua` |
| server | `pr_lib.inventory.SetMaxWeight(inv, maxWeight)` | `bridge/inventories/ox/server.lua` |
| server | `pr_lib.inventory.SetMetadata(inv, slot, metadata)` | `bridge/inventories/ak47/server.lua` |
| server | `pr_lib.inventory.SetSlotCount(inv, slots)` | `bridge/inventories/ox/server.lua` |
| server | `pr_lib.inventory.UpdateStash(stashid, items)` | `bridge/inventories/codem/server.lua` |
| server | `pr_lib.inventory.UpdateVehicle(oldPlate, newPlate)` | `bridge/inventories/codem/server.lua` |
| client | `pr_lib.inventory.closeInventory()` | `bridge/inventories/codem/client.lua` |
| client | `pr_lib.inventory.displayMetadata(metadata, value)` | `bridge/inventories/origen/client.lua` |
| server | `pr_lib.inventory.forceOpenInventory(playerId, invType, data)` | `bridge/inventories/codem/server.lua` |
| client | `pr_lib.inventory.getCurrentWeapon()` | `bridge/inventories/codem/client.lua` |
| client | `pr_lib.inventory.getInventoryImg(image)` | `bridge/inventories/ak47/client.lua` |
| server | `pr_lib.inventory.getInventoryImg(image)` | `bridge/inventories/ak47/server.lua` |
| client | `pr_lib.inventory.getItemInfo(item)` | `bridge/inventories/origen/client.lua` |
| server | `pr_lib.inventory.getItemInfo(item)` | `bridge/inventories/origen/server.lua` |
| client | `pr_lib.inventory.giveItemToTarget(serverId, slotId, count)` | `bridge/inventories/origen/client.lua` |
| client | `pr_lib.inventory.openInventory(invType, data)` | `bridge/inventories/codem/client.lua` |
| client | `pr_lib.inventory.openNearbyInventory()` | `bridge/inventories/origen/client.lua` |
| server | `pr_lib.inventory.setItemMetadata(inv, slot, metadata)` | `bridge/inventories/origen/server.lua` |
| server | `pr_lib.inventory.setPlayerInventory(player, data)` | `bridge/inventories/codem/server.lua` |
| client | `pr_lib.inventory.setStashTarget(id, owner)` | `bridge/inventories/origen/client.lua` |
| client | `pr_lib.inventory.useItem(data, cb)` | `bridge/inventories/origen/client.lua` |
| client | `pr_lib.inventory.useSlot(slot)` | `bridge/inventories/origen/client.lua` |
| client | `pr_lib.inventory.weaponWheel(state)` | `bridge/inventories/origen/client.lua` |

## jsonDraft

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `pr_lib.jsonDraft(value, branches?)` | `bridge/persistence.lua` |

## library

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.library.getLocaleKey()` | `bridge/library/init.lua` |
| shared | `pr_lib.library.hasLoaded()` | `bridge/library/init.lua` |
| shared | `pr_lib.library.module(path)` | `bridge/library/init.lua` |
| client | `pr_lib.library.requestModel(asset, timeout?)` | `bridge/library/init.lua` |
| client | `pr_lib.library.requestScaleformMovie(asset, timeout?)` | `bridge/library/init.lua` |
| client | `pr_lib.library.requestStreamedTextureDict(asset, timeout?)` | `bridge/library/init.lua` |
| shared | `pr_lib.library.setLocale(key)` | `bridge/library/init.lua` |

## loadJsonRecovery

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `pr_lib.loadJsonRecovery(path)` | `bridge/persistence.lua` |

## locale

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `lang.getAll()` | `bridge/locale.lua` |
| shared | `lang:delete(phraseTarget, prefix)` | `bridge/locale.lua` |
| shared | `lang:extend(phrases, prefix)` | `bridge/locale.lua` |
| shared | `lang:has(key)` | `bridge/locale.lua` |
| shared | `lang:locale(newLocale)` | `bridge/locale.lua` |
| shared | `lang:replace(phrases)` | `bridge/locale.lua` |
| shared | `lang:t(key, substitutions)` | `bridge/locale.lua` |
| shared | `pr_lib.getLocales(invokingResource)` | `bridge/library/init.lua` |
| shared | `pr_lib.locale(invokingResource)` | `bridge/locale.lua` |

## locale.lua

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client/server | `lang:getAll()` | `bridge/locale.lua` |

## logger

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client/server | `pr_lib.logger(source, event, message, tag?)` | `bridge/library/init.lua` |

## math

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.math.AlmostEqual(a, b, epsilon)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.Clamp(value, minimum, maximum)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.Deg2Rad(value)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.Distance2D(x1, y1, x2, y2)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.Distance3D(x1, y1, z1, x2, y2, z2)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.HexToRGB(value)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.HexToRGBA(value)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.InverseLerp(startValue, finishValue, value)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.Length2(x, y)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.Length3(x, y, z)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.Lerp(startValue, finishValue, duration)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.Map(value, inMin, inMax, outMin, outMax)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.NormalToRotation(input)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.ParseNumber(value, minimum, maximum, shouldRound)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.Rad2Deg(value)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.Round(value, places)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.Sign(value)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.ToHex(value, upper)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.ToScalars(value, minimum, maximum, shouldRound)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.ToVector(value, minimum, maximum, shouldRound)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.almostEqual(a, b, epsilon)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.clamp(value, minimum, maximum)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.degToRad(value)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.distance2D(x1, y1, x2, y2)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.distance3D(x1, y1, z1, x2, y2, z2)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.groupdigits(value, separator?)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.hexToRGB(value)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.hexToRGBA(value)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.inverseLerp(startValue, finishValue, value)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.length2(x, y)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.length3(x, y, z)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.lerp(startValue, finishValue, factor)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.map(value, inMin, inMax, outMin, outMax)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.normalToRotation(input)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.parse(value, minimum, maximum, shouldRound)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.radToDeg(value)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.round(value, places)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.sign(value)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.toHex(value, upper)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.toScalars(value, minimum, maximum, shouldRound)` | `bridge/utils/numbers.lua` |
| shared | `pr_lib.math.toVector(value, minimum, maximum, shouldRound)` | `bridge/utils/numbers.lua` |

## menu

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.getOpenContextMenu()` | `bridge/menus/ox_lib/client.lua` |
| client | `pr_lib.hideContext(onExit)` | `bridge/menus/ox_lib/client.lua` |
| client | `pr_lib.hideMenu(onExit)` | `bridge/menus/ox_lib/client.lua` |
| client | `pr_lib.menus.AlertDialog(data, timeout)` | `bridge/menus/default/client.lua` |
| client | `pr_lib.menus.GetOpenContextMenu()` | `bridge/menus/default/client.lua` |
| client | `pr_lib.menus.HideContext(onExit)` | `bridge/menus/default/client.lua` |
| client | `pr_lib.menus.HideMenu(onExit)` | `bridge/menus/default/client.lua` |
| client | `pr_lib.menus.InputDialog(heading, rows, options)` | `bridge/menus/default/client.lua` |
| client | `pr_lib.menus.RegisterContext(context)` | `bridge/menus/default/client.lua` |
| client | `pr_lib.menus.RegisterMenu(data, cb)` | `bridge/menus/default/client.lua` |
| client | `pr_lib.menus.ShowContext(id)` | `bridge/menus/default/client.lua` |
| client | `pr_lib.menus.ShowMenu(id, startIndex)` | `bridge/menus/default/client.lua` |
| client | `pr_lib.menus.alertDialog(data, timeout)` | `bridge/menus/ox_lib/client.lua` |
| client | `pr_lib.menus.getOpenContextMenu()` | `bridge/menus/ox_lib/client.lua` |
| client | `pr_lib.menus.hideContext(onExit)` | `bridge/menus/ox_lib/client.lua` |
| client | `pr_lib.menus.inputDialog(heading, rows, options)` | `bridge/menus/ox_lib/client.lua` |
| client | `pr_lib.menus.registerContext(context)` | `bridge/menus/ox_lib/client.lua` |
| client | `pr_lib.menus.showContext(id)` | `bridge/menus/ox_lib/client.lua` |
| client | `pr_lib.registerContext(context)` | `bridge/menus/ox_lib/client.lua` |
| client | `pr_lib.registerMenu(data, cb)` | `bridge/menus/ox_lib/client.lua` |
| client | `pr_lib.showContext(id)` | `bridge/menus/ox_lib/client.lua` |
| client | `pr_lib.showMenu(id, startIndex)` | `bridge/menus/ox_lib/client.lua` |

## minigame

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.cancelSkillCheck()` | `bridge/minigames/default/client.lua` |
| client | `pr_lib.minigame.CancelSkillCheck()` | `bridge/minigames/default/client.lua` |
| client | `pr_lib.minigame.SkillCheck(...)` | `bridge/minigames/default/client.lua` |
| client | `pr_lib.minigame.Start(config, mode)` | `bridge/minigames/default/client.lua` |
| client | `pr_lib.minigames.Start(config, mode)` | `bridge/minigames/default/client.lua` |
| client | `pr_lib.skillCheck(difficulties, keys, options)` | `bridge/minigames/default/client.lua` |

## notification

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client/server | `pr_lib.HideNotifyBubble(id)` | — |
| client | `pr_lib.Notify(data)` | `bridge/notifications/codem_notification/client.lua` |
| client/server | `pr_lib.NotifyBubble(data, kind, duration)` | — |
| client/server | `pr_lib.NotifyBubbleAll(actorSource, data)` | — |
| client/server | `pr_lib.hideNotifyBubble(id)` | — |
| client/server | `pr_lib.notify(src, data, kind, duration)` | `interface/client/modules/notify.lua` |
| client | `pr_lib.notify.GetResourceName()` | `bridge/notifications/codem_notification/client.lua` |
| server | `pr_lib.notify.GetResourceName()` | `bridge/notifications/codem_notification/server.lua` |
| client | `pr_lib.notify.Notify(data, kind, duration)` | `bridge/notifications/codem_notification/client.lua` |
| server | `pr_lib.notify.Notify(src, data, kind, duration)` | `bridge/notifications/codem_notification/server.lua` |
| client/server | `pr_lib.notifyBubble(data, kind, duration)` | — |

## phone

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.phone.ClosePhone()` | `bridge/phones/default/client.lua` |
| client | `pr_lib.phone.CreateCall(name, number, image, anonymous)` | `bridge/phones/default/client.lua` |
| client | `pr_lib.phone.EndCall()` | `bridge/phones/default/client.lua` |
| server | `pr_lib.phone.GetActiveContext(source)` | `bridge/phones/default/server.lua` |
| server | `pr_lib.phone.GetActiveDeviceId(source)` | `bridge/phones/default/server.lua` |
| server | `pr_lib.phone.GetActiveOwnerIdentifier(source)` | `bridge/phones/default/server.lua` |
| client | `pr_lib.phone.GetCall()` | `bridge/phones/default/client.lua` |
| server | `pr_lib.phone.GetMetaFromSource(source)` | `bridge/phones/default/server.lua` |
| server | `pr_lib.phone.GetPhoneNames()` | `bridge/phones/default/server.lua` |
| server | `pr_lib.phone.GetPhoneNumberFromIdentifier(source, mustBePhoneOwner)` | `bridge/phones/default/server.lua` |
| server | `pr_lib.phone.HasEmailAccount(source)` | `bridge/phones/default/server.lua` |
| client | `pr_lib.phone.InPhone()` | `bridge/phones/default/client.lua` |
| client | `pr_lib.phone.IsInCall()` | `bridge/phones/default/client.lua` |
| client | `pr_lib.phone.IsInCamera()` | `bridge/phones/default/client.lua` |
| server | `pr_lib.phone.IsInJobDuty(source)` | `bridge/phones/default/server.lua` |
| server | `pr_lib.phone.RemoveFromJobDuty(source)` | `bridge/phones/default/server.lua` |
| server | `pr_lib.phone.SendNewMessageFromApp(target, phoneNumber, message, appName)` | `bridge/phones/default/server.lua` |
| server | `pr_lib.phone.SendSOSMessage(source, job, coords, messageType)` | `bridge/phones/default/server.lua` |
| client | `pr_lib.phone.SetCanOpenPhone(bool)` | `bridge/phones/default/client.lua` |
| server | `pr_lib.phone.SetInJobDuty(source)` | `bridge/phones/default/server.lua` |
| client | `pr_lib.phone.SetSOS(bool)` | `bridge/phones/default/client.lua` |

## player

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.player.new()` | `bridge/cache/player_client.lua` |

## points

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.points.getAllPoints()` | — |
| client | `pr_lib.points.getClosestPoint(filter)` | — |
| client | `pr_lib.points.new(data, distance, extraData)` | `init.lua` |

## police

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.police.addKeybind(key, command, description)` | `bridge/compat/police.lua` |
| server | `pr_lib.police.addMoney(source, account, amount, reason?)` | `bridge/compat/police.lua` |
| client/server | `pr_lib.police.callback(name, ...)` | `bridge/compat/police.lua` |
| client/server | `pr_lib.police.debug(...)` | `bridge/compat/police.lua` |
| client/server | `pr_lib.police.error(...)` | `bridge/compat/police.lua` |
| server | `pr_lib.police.getAllPlayers()` | `bridge/compat/police.lua` |
| client | `pr_lib.police.getCharInfo(key)` | `bridge/compat/police.lua` |
| server | `pr_lib.police.getCharInfo(source, key)` | `bridge/compat/police.lua` |
| client/server | `pr_lib.police.getIdentifier(source?)` | `bridge/compat/police.lua` |
| client/server | `pr_lib.police.getJob(source?)` | `bridge/compat/police.lua` |
| server | `pr_lib.police.getJobCount(name)` | `bridge/compat/police.lua` |
| client/server | `pr_lib.police.getJobData(source?, key?)` | `bridge/compat/police.lua` |
| client/server | `pr_lib.police.getJobDuty(source?)` | `bridge/compat/police.lua` |
| client/server | `pr_lib.police.getJobGradeName(source?)` | `bridge/compat/police.lua` |
| client/server | `pr_lib.police.getJobGradePay(source?)` | `bridge/compat/police.lua` |
| client/server | `pr_lib.police.getJobName(source?)` | `bridge/compat/police.lua` |
| client/server | `pr_lib.police.getJobType(source?)` | `bridge/compat/police.lua` |
| server | `pr_lib.police.getJobTypeCount(name)` | `bridge/compat/police.lua` |
| client | `pr_lib.police.getMetadata(key)` | `bridge/compat/police.lua` |
| server | `pr_lib.police.getMetadata(source, key)` | `bridge/compat/police.lua` |
| client | `pr_lib.police.getPlayer()` | `bridge/compat/police.lua` |
| server | `pr_lib.police.getPlayer(source)` | `bridge/compat/police.lua` |
| server | `pr_lib.police.getPlayerByIdentifier(identifier)` | `bridge/compat/police.lua` |
| client | `pr_lib.police.getPlayerData()` | `bridge/compat/police.lua` |
| server | `pr_lib.police.getPlayerData(source)` | `bridge/compat/police.lua` |
| client/server | `pr_lib.police.getPlayerName(source?)` | `bridge/compat/police.lua` |
| server | `pr_lib.police.getPlayerNameByIdentifier(identifier)` | `bridge/compat/police.lua` |
| server | `pr_lib.police.getSharedJob(name)` | `bridge/compat/police.lua` |
| server | `pr_lib.police.getSharedJobData(name, key)` | `bridge/compat/police.lua` |
| server | `pr_lib.police.getSharedJobGrade(name, grade)` | `bridge/compat/police.lua` |
| server | `pr_lib.police.getSharedJobGradeData(name, grade, key)` | `bridge/compat/police.lua` |
| client/server | `pr_lib.police.getVehicleDefinition(model)` | `bridge/compat/police.lua` |
| client/server | `pr_lib.police.info(...)` | `bridge/compat/police.lua` |
| client/server | `pr_lib.police.isBoss(source?)` | `bridge/compat/police.lua` |
| client | `pr_lib.police.isDead()` | `bridge/compat/police.lua` |
| client | `pr_lib.police.notify(message, kind?, duration?)` | `bridge/compat/police.lua` |
| server | `pr_lib.police.notify(source, message, kind?, duration?)` | `bridge/compat/police.lua` |
| client/server | `pr_lib.police.registerCallback(name, handler)` | `bridge/compat/police.lua` |
| server | `pr_lib.police.removeMoney(source, account, amount, reason?)` | `bridge/compat/police.lua` |
| client | `pr_lib.police.requestAnim(dict)` | `bridge/compat/police.lua` |
| client | `pr_lib.police.requestModel(model)` | `bridge/compat/police.lua` |
| client/server | `pr_lib.police.warn(...)` | `bridge/compat/police.lua` |

## prison

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `prison.getStatus(src)` | `bridge/prison/server.lua` |
| server | `prison.isAvailable()` | `bridge/prison/server.lua` |
| server | `prison.jail(src, sentence)` | `bridge/prison/server.lua` |
| server | `prison.release(src)` | `bridge/prison/server.lua` |

## progressbar

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.progress.doProgressCircle(duration, label, anim)` | `bridge/progressbar/default/client.lua` |
| client | `pr_lib.progress.doProgressbar(duration, label, anim)` | `bridge/progressbar/default/client.lua` |
| client | `pr_lib.progress.progressCircle(data)` | `bridge/progressbar/native/client.lua` |
| client | `pr_lib.progressCircle(data)` | `bridge/progressbar/native/client.lua` |

## progression.lua

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `PRProgression.accept(session, packet, resolve, now)` | — |
| shared | `PRProgression.change(session, name, delta, maximum)` | — |
| shared | `PRProgression.client()` | — |
| shared | `PRProgression.clientChange(client, name, delta, maximum)` | — |
| shared | `PRProgression.copy(value)` | — |
| shared | `PRProgression.number(value)` | — |
| shared | `PRProgression.packet(session)` | — |
| shared | `PRProgression.receive(client, packet, maximum)` | — |
| shared | `PRProgression.round(value)` | — |
| shared | `PRProgression.session(values, token, now)` | — |
| shared | `PRProgression.snapshot(client)` | — |

## radial

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.addRadialItem(items, parentMenuId)` | `init.lua` |
| client | `pr_lib.clearRadialItems()` | `init.lua` |
| client | `pr_lib.disableRadial(state)` | `init.lua` |
| client | `pr_lib.getCurrentRadialId()` | `init.lua` |
| client | `pr_lib.hideRadial()` | `init.lua` |
| client | `pr_lib.interface.AddRadialItem(items, parentMenuId)` | `interface/client/modules/radial.lua` |
| client | `pr_lib.interface.ClearRadialItems()` | `interface/client/modules/radial.lua` |
| client | `pr_lib.interface.DisableRadial(state)` | `interface/client/modules/radial.lua` |
| client | `pr_lib.interface.GetCurrentRadialId()` | `interface/client/modules/radial.lua` |
| client | `pr_lib.interface.HideRadial()` | `interface/client/modules/radial.lua` |
| client | `pr_lib.interface.RegisterRadial(data)` | `interface/client/modules/radial.lua` |
| client | `pr_lib.interface.RemoveRadialItem(id, parentMenuId)` | `interface/client/modules/radial.lua` |
| client | `pr_lib.interface.addRadialItem(items, parentMenuId)` | `interface/client/ui.lua` |
| client | `pr_lib.interface.clearRadialItems()` | `interface/client/ui.lua` |
| client | `pr_lib.interface.disableRadial(state)` | `interface/client/ui.lua` |
| client | `pr_lib.interface.getCurrentRadialId()` | `interface/client/ui.lua` |
| client | `pr_lib.interface.hideRadial()` | `interface/client/ui.lua` |
| client | `pr_lib.interface.registerRadial(data)` | `interface/client/ui.lua` |
| client | `pr_lib.interface.removeRadialItem(id, parentMenuId)` | `interface/client/ui.lua` |
| client | `pr_lib.registerRadial(data)` | `init.lua` |
| client | `pr_lib.removeRadialItem(id, parentMenuId)` | `init.lua` |

## recordJsonIncident

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `pr_lib.recordJsonIncident(path, key, details)` | `bridge/persistence.lua` |

## saveJsonBatch

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `pr_lib.saveJsonBatch(changes)` | `bridge/persistence.lua` |

## saveJsonRecovery

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `pr_lib.saveJsonRecovery(path, value, options?)` | `bridge/persistence.lua` |

## setInterval

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client/server | `pr_lib.setInterval(callback, interval?, ...)` | `init.lua` |

## settings

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client/server | `exports.pr_bridge:GetCachedState(domain)` | `bridge/settings.lua` |
| client/server | `pr_lib.settings.get(domain, fallback?)` | `bridge/settings.lua` |
| server | `pr_lib.settings.publish(domain, data)` | `bridge/settings.lua` |
| client/server | `pr_lib.settings.snapshot(domain)` | `bridge/settings.lua` |

## string

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.string.random(pattern, length?)` | `bridge/utils/strings.lua` |

## table

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.table.Contains(source, value)` | `bridge/utils/tables.lua` |
| shared | `pr_lib.table.Count(source)` | `bridge/utils/tables.lua` |
| shared | `pr_lib.table.DeepClone(value, seen)` | `bridge/utils/tables.lua` |
| shared | `pr_lib.table.Map(source, callback)` | `bridge/utils/tables.lua` |
| shared | `pr_lib.table.Matches(left, right)` | `bridge/utils/tables.lua` |
| shared | `pr_lib.table.Merge(target, source, override)` | `bridge/utils/tables.lua` |
| shared | `pr_lib.table.Shuffle(source, copy, random)` | `bridge/utils/tables.lua` |
| shared | `pr_lib.table.clone(value, seen)` | `bridge/utils/tables.lua` |
| shared | `pr_lib.table.contains(source, value)` | `bridge/utils/tables.lua` |
| shared | `pr_lib.table.count(source)` | `bridge/utils/tables.lua` |
| shared | `pr_lib.table.freeze(value)` | `bridge/utils/tables.lua` |
| shared | `pr_lib.table.isfrozen(value)` | `bridge/utils/tables.lua` |
| shared | `pr_lib.table.map(source, callback)` | `bridge/utils/tables.lua` |
| shared | `pr_lib.table.matches(left, right)` | `bridge/utils/tables.lua` |
| shared | `pr_lib.table.merge(target, source, override)` | `bridge/utils/tables.lua` |
| shared | `pr_lib.table.shuffle(source, copy, random)` | `bridge/utils/tables.lua` |

## target

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.target.AddBoxZone(name, coords, size, rotation, options, debug)` | — |
| client | `pr_lib.target.AddEntity(netIds, options)` | — |
| client | `pr_lib.target.AddGlobalObject(options)` | — |
| shared | `pr_lib.target.AddGlobalOption(options)` | — |
| client | `pr_lib.target.AddGlobalPed(options)` | — |
| client | `pr_lib.target.AddGlobalPickup(options)` | `bridge/api_normalizer.lua` |
| client | `pr_lib.target.AddGlobalPlayer(options)` | — |
| client | `pr_lib.target.AddGlobalVehicle(options)` | — |
| client | `pr_lib.target.AddLocalEntity(entities, options)` | — |
| client | `pr_lib.target.AddModel(models, options)` | — |
| client | `pr_lib.target.AddPickup(pickups, options)` | `bridge/api_normalizer.lua` |
| client | `pr_lib.target.AddPickupType(pickupTypes, options)` | `bridge/api_normalizer.lua` |
| client | `pr_lib.target.AddPolyZone(name, points, thickness, options, debug)` | — |
| client | `pr_lib.target.AddSphereZone(name, coords, radius, options, debug)` | — |
| client | `pr_lib.target.DisableTargeting(state)` | — |
| client | `pr_lib.target.GetResourceName()` | — |
| shared | `pr_lib.target.GetTargetOptions(...)` | — |
| client | `pr_lib.target.InspectModels(models)` | `bridge/api_normalizer.lua` |
| shared | `pr_lib.target.IsActive()` | — |
| client | `pr_lib.target.RemoveEntity(netIds, optionNames)` | — |
| client | `pr_lib.target.RemoveGlobalObject(optionNames)` | — |
| shared | `pr_lib.target.RemoveGlobalOption(names)` | — |
| client | `pr_lib.target.RemoveGlobalPed(optionNames)` | — |
| client | `pr_lib.target.RemoveGlobalPickup(names)` | `bridge/api_normalizer.lua` |
| client | `pr_lib.target.RemoveGlobalPlayer(optionNames)` | — |
| client | `pr_lib.target.RemoveGlobalVehicle(optionNames)` | — |
| client | `pr_lib.target.RemoveLocalEntity(entities, optionNames)` | — |
| client | `pr_lib.target.RemoveModel(models, optionNames)` | — |
| client | `pr_lib.target.RemovePickup(pickups, names)` | `bridge/api_normalizer.lua` |
| client | `pr_lib.target.RemovePickupType(pickupTypes, names)` | `bridge/api_normalizer.lua` |
| client | `pr_lib.target.RemoveZone(id)` | — |
| shared | `pr_lib.target.ZoneExists(id)` | — |
| client | `pr_lib.target.addBoxZone(parameters)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.addEntity(netIds, options)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.addGlobalObject(options)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.addGlobalOption(options)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.addGlobalPed(options)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.addGlobalPickup(options)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.addGlobalPlayer(options)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.addGlobalVehicle(options)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.addLocalEntity(entities, options)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.addModel(models, options)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.addPickup(pickups, options)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.addPickupType(pickupTypes, options)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.addPolyZone(parameters)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.addSphereZone(parameters)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.disableTargeting(state)` | `bridge/targets/native/api.lua` |
| shared | `pr_lib.target.getTargetOptions(entity, entityType, model)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.inspectModels(models)` | `bridge/targets/native/api.lua` |
| shared | `pr_lib.target.isActive()` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.removeEntity(netIds, optionNames)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.removeGlobalObject(optionNames)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.removeGlobalOption(optionNames)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.removeGlobalPed(optionNames)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.removeGlobalPickup(names)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.removeGlobalPlayer(optionNames)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.removeGlobalVehicle(optionNames)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.removeLocalEntity(entities, optionNames)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.removeModel(models, optionNames)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.removePickup(pickups, names)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.removePickupType(pickupTypes, names)` | `bridge/targets/native/api.lua` |
| client | `pr_lib.target.removeZone(id)` | `bridge/targets/native/api.lua` |
| shared | `pr_lib.target.zoneExists(id)` | `bridge/targets/native/api.lua` |

## textui_adapter

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.hideTextUI()` | `bridge/textui/ox_lib/client.lua` |
| client | `pr_lib.isTextUIOpen()` | — |
| client | `pr_lib.showTextUI(text, options)` | `bridge/textui/ox_lib/client.lua` |
| client | `pr_lib.textuiBridge.GetResourceName()` | `bridge/textui/brutal/client.lua` |
| client | `pr_lib.textuiBridge.Hide()` | `bridge/textui/brutal/client.lua` |
| client | `pr_lib.textuiBridge.Show(text)` | `bridge/textui/brutal/client.lua` |
| client | `pr_lib.textuiBridge.hide()` | `bridge/textui/brutal/client.lua` |
| client | `pr_lib.textuiBridge.show(text)` | `bridge/textui/brutal/client.lua` |

## timer

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.clearInterval(id)` | `init.lua` |
| shared | `pr_lib.setInterval(callback, interval, ...)` | `init.lua` |
| shared/client/server | `pr_lib.timer(duration, onEnd?, async?)` | `bridge/utils/timer.lua` |

## translator

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.translator.showTranslatedNotify(title, description, notifyType, targetLang)` | `bridge/translator/client.lua` |
| client | `pr_lib.translator.translate(text, targetLang)` | `bridge/translator/client.lua` |
| server | `pr_lib.translator.translate(text, targetLang, cb)` | `bridge/translator/server.lua` |
| client | `pr_lib.translator.translateBatch(strings, targetLang)` | `bridge/translator/client.lua` |
| server | `pr_lib.translator.translateBatch(strings, targetLang, cb)` | `bridge/translator/server.lua` |
| client | `pr_lib.translator.translateMenu(menuData, targetLang)` | `bridge/translator/client.lua` |
| client | `pr_lib.translator.translateText(text, targetLang)` | `bridge/translator/client.lua` |
| server | `pr_lib.translator.translateText(text, targetLang, cb)` | `bridge/translator/server.lua` |

## utils

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| shared | `pr_lib.utils.deepCopy(value, seen)` | `bridge/utils/shared.lua` |
| shared | `pr_lib.utils.dumpTable(value, depth, seen)` | `bridge/utils/shared.lua` |
| shared | `pr_lib.utils.ensureTable(value)` | `bridge/utils/shared.lua` |
| shared | `pr_lib.utils.firstToUpper(value)` | `bridge/utils/shared.lua` |
| shared | `pr_lib.utils.hash(value)` | `bridge/utils/shared.lua` |
| shared | `pr_lib.utils.round(value, decimals)` | `bridge/utils/shared.lua` |
| shared | `pr_lib.utils.trim(value)` | `bridge/utils/shared.lua` |

## vehicle_key

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `pr_lib.vehicle_key.GetAllKeys(source)` | `bridge/vehicle_key/default/server.lua` |
| client | `pr_lib.vehicle_key.GetAllKeys(target)` | `bridge/vehicle_key/wasabi_carlock/client.lua` |
| client | `pr_lib.vehicle_key.GetResourceName()` | `bridge/vehicle_key/default/client.lua` |
| client | `pr_lib.vehicle_key.GiveKey(plate)` | `bridge/vehicle_key/default/client.lua` |
| server | `pr_lib.vehicle_key.GiveKey(source, plate)` | `bridge/vehicle_key/default/server.lua` |
| client | `pr_lib.vehicle_key.GiveKeyItem(plate, vehicle)` | `bridge/vehicle_key/mm_carkeys/client.lua` |
| server | `pr_lib.vehicle_key.GiveKeyItem(source, plate, netId)` | `bridge/vehicle_key/default/server.lua` |
| client | `pr_lib.vehicle_key.GiveKeyMenu(plate)` | `bridge/vehicle_key/wasabi_carlock/client.lua` |
| client | `pr_lib.vehicle_key.GiveKeys(vehicle, plate)` | `bridge/vehicle_key/default/client.lua` |
| client | `pr_lib.vehicle_key.GiveTempKeys(plate)` | `bridge/vehicle_key/mm_carkeys/client.lua` |
| server | `pr_lib.vehicle_key.GiveTempKeys(source, plate)` | `bridge/vehicle_key/default/server.lua` |
| client | `pr_lib.vehicle_key.HasKey(plate)` | `bridge/vehicle_key/default/client.lua` |
| server | `pr_lib.vehicle_key.HasKey(source, plate)` | `bridge/vehicle_key/default/server.lua` |
| client | `pr_lib.vehicle_key.HavePermanentKey(plate)` | `bridge/vehicle_key/default/client.lua` |
| server | `pr_lib.vehicle_key.HavePermanentKey(source, plate)` | `bridge/vehicle_key/default/server.lua` |
| client | `pr_lib.vehicle_key.HaveTemporaryKey(plate)` | `bridge/vehicle_key/default/client.lua` |
| server | `pr_lib.vehicle_key.HaveTemporaryKey(source, plate)` | `bridge/vehicle_key/default/server.lua` |
| client | `pr_lib.vehicle_key.ManageKeysMenu()` | `bridge/vehicle_key/wasabi_carlock/client.lua` |
| client | `pr_lib.vehicle_key.RemoveKey(plate)` | `bridge/vehicle_key/default/client.lua` |
| server | `pr_lib.vehicle_key.RemoveKey(source, plate)` | `bridge/vehicle_key/default/server.lua` |
| client | `pr_lib.vehicle_key.RemoveKeyItem(plate)` | `bridge/vehicle_key/mm_carkeys/client.lua` |
| server | `pr_lib.vehicle_key.RemoveKeyItem(source, plate)` | `bridge/vehicle_key/default/server.lua` |
| client | `pr_lib.vehicle_key.RemoveKeys(vehicle, plate)` | `bridge/vehicle_key/default/client.lua` |
| client | `pr_lib.vehicle_key.RemoveTempKeys(plate)` | `bridge/vehicle_key/mm_carkeys/client.lua` |
| server | `pr_lib.vehicle_key.RemoveTempKeys(source, plate)` | `bridge/vehicle_key/default/server.lua` |
| client | `pr_lib.vehicle_key.ToggleLock()` | `bridge/vehicle_key/wasabi_carlock/client.lua` |

## waitFor

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client/server | `pr_lib.waitFor(callback, message?, timeout?)` | `bridge/init.lua` |

## weather

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `pr_lib.weather.AddWeatherEvent(weatherType, duration, index)` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.AddWeatherEvent(weatherType, duration, index?)` | `bridge/weather/renewed/server.lua` |
| client | `pr_lib.weather.GetCurrentRegion()` | `bridge/weather/renewed/client.lua` |
| client | `pr_lib.weather.GetRegionFromCoords(coords)` | `bridge/weather/renewed/client.lua` |
| client | `pr_lib.weather.GetRegionalWeather()` | `bridge/weather/renewed/client.lua` |
| server | `pr_lib.weather.GetRegionalWeather(regionId)` | `bridge/weather/renewed/server.lua` |
| client | `pr_lib.weather.GetResourceName()` | `bridge/weather/cd_easytime/client.lua` |
| server | `pr_lib.weather.GetResourceName()` | `bridge/weather/renewed/server.lua` |
| client | `pr_lib.weather.GetSnapshot()` | `bridge/weather/renewed/client.lua` |
| server | `pr_lib.weather.GetState()` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.GetWeatherList()` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.GetWeeklyForecast()` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.IsStarted()` | `bridge/weather/renewed/server.lua` |
| client | `pr_lib.weather.OnChange(fn)` | `bridge/weather/renewed/client.lua` |
| server | `pr_lib.weather.RemoveWeatherEvent(index, match)` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.RemoveWeatherEvent(index, match?)` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.SetEventTime(index, duration, match)` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.SetEventTime(index, duration, match?)` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.SetFreezeTime(enabled)` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.SetTime(hour, minute)` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.SetTimeScale(scale)` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.SetWeatherType(index, weatherType, match)` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.SetWeatherType(index, weatherType, match?)` | `bridge/weather/renewed/server.lua` |
| client | `pr_lib.weather.ToggleSync(toggle)` | `bridge/weather/cd_easytime/client.lua` |
| server | `pr_lib.weather.addWeatherEvent(weatherType, duration, index)` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.getRegionalWeather(regionId)` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.getResourceName()` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.getState()` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.getWeatherList()` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.getWeeklyForecast()` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.isStarted()` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.removeWeatherEvent(index, match)` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.setEventTime(index, duration, match)` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.setFreezeTime(enabled)` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.setTime(hour, minute)` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.setTimeScale(scale)` | `bridge/weather/renewed/server.lua` |
| server | `pr_lib.weather.setWeatherType(index, weatherType, match)` | `bridge/weather/renewed/server.lua` |

## withJsonLock

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `pr_lib.withJsonLock(path, action, ...)` | `bridge/persistence.lua` |

## wrapJsonMutations

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| server | `pr_lib.wrapJsonMutations(path, service, methods)` | `bridge/persistence.lua` |

## zones

| Contexto / Context | Assinatura / Signature | Indício local / Local hint |
|---|---|---|
| client | `pr_lib.zones.box(data)` | — |
| client | `pr_lib.zones.poly(data)` | — |
| client | `pr_lib.zones.sphere(data)` | — |
