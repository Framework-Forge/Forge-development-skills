# Funções compartilhadas e árvores legadas

[Voltar ao mapa](../09-mapa-de-fontes.md)

### client/automedic/hospital.lua

114 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `t(key)` | — |
| 7 | `requestAnimation(dict)` | — |
| 13 | `current(generation)` | — |
| 16 | `Hospital.isRecovering()` | — |
| 17 | `Hospital.clear(release)` | — |
| 32 | `Hospital.recover(payload, applyHealth)` | — |
| 80 | `Hospital.leave()` | — |

### client/automedic/main.lua

730 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

O arquivo declara `useBandage`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 33 | `awaitServer(name, ...)` | — |
| 40 | `notify(description, kind)` | — |
| 51 | `isNativeDead()` | — |
| 56 | `isDead()` | — |
| 65 | `hasBleeding(value)` | — |
| 74 | `classify(info)` | — |
| 91 | `cleanupNpc()` | — |
| 114 | `formatTime(seconds)` | — |
| 119 | `currentTime()` | — |
| 123 | `hideStatus()` | — |
| 131 | `showStatus(text, icon)` | — |
| 144 | `requestModel(model)` | — |
| 152 | `requestAnimation(dict, timeoutMs)` | — |
| 159 | `findSpawn(origin)` | — |
| 173 | `cancelTreatment(reason)` | — |
| 179 | `hospitalFallback(reason)` | — |
| 201 | `getTreatmentPosition(medic, playerPed)` | — |
| 219 | `preparePatientForTreatment(playerPed)` | — |
| 249 | `playCrowdControlGesture(medic, playerPed)` | — |
| 270 | `alignMedicForTreatment(medic, playerPed)` | — |
| 299 | `performTreatment()` | — |
| 374 | `dispatchMedic()` | — |
| 455 | `refreshStatus()` | — |
| 506 | `resetDeathState()` | — |
| 515 | `markRevived()` | — |
| 521 | `reportDeath()` | — |
| 542 | `playWakeupAnimation(ped)` | — |
| 593 | `applyReviveHealth(ped)` | — |

### client/billboards/main.lua

375 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 14 | `t(key, params)` | — |
| 18 | `vec3(value)` | — |
| 24 | `serialVector(value)` | — |
| 33 | `boolValue(value, fallback)` | — |
| 41 | `textureNames(id)` | — |
| 45 | `normalFromVertices(topLeft, topRight, bottomLeft)` | — |
| 60 | `offsetVertices(vertices, offset)` | — |
| 70 | `destroyDui(id)` | — |
| 78 | `ensureDui(billboard)` | — |
| 111 | `drawBillboard(billboard)` | — |
| 142 | `applyPayload(payload)` | — |
| 169 | `Billboards.applyPayload(payload)` | — |
| 173 | `Billboards.setBillboardEnabled(id, enabled)` | — |
| 187 | `setText(text)` | — |
| 193 | `hideText()` | — |
| 197 | `raycastPoint(label, previous)` | — |
| 244 | `Billboards.captureVertices()` | — |
| 277 | `tuneText(offset)` | — |
| 283 | `Billboards.fineTuneOffset(billboard)` | — |

### client/config_delivery.lua

42 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `receive(record)` | — |
| 11 | `request()` | — |

### client/density/main.lua

105 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `currentSettings()` | — |
| 12 | `densityValue(settings, key)` | — |
| 19 | `applyDispatch(settings)` | — |
| 27 | `applyBudgets(settings)` | — |
| 34 | `applyGeneratorAreas(settings)` | — |
| 54 | `applyBlacklist(settings)` | — |
| 73 | `applyLongIntervalSettings(settings)` | — |

### client/farms/main.lua

459 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 15 | `t(key, params)` | — |
| 19 | `notify(data)` | — |
| 29 | `coordsVector(coords)` | — |
| 38 | `clearZones()` | — |
| 47 | `clearBlips()` | — |
| 54 | `clearRouteZones()` | — |
| 63 | `getPlayerData()` | — |
| 71 | `gradeLevel(group)` | — |
| 77 | `canAccess(farm)` | — |
| 86 | `itemLabel(itemName)` | — |
| 94 | `findFarm(farmId)` | — |
| 101 | `findItem(farm, itemId)` | — |
| 107 | `createRouteBlip(coords, label)` | — |
| 120 | `pickNextPoint()` | — |
| 155 | `stopFarm()` | — |
| 167 | `animationConfig(animation)` | — |
| 189 | `doFarmProgress(duration, label, animation)` | — |
| 232 | `routeLimitReached(active)` | — |
| 237 | `canUsePoint(pointIndex)` | — |
| 244 | `collectPoint(pointIndex)` | — |
| 304 | `addPointTargets(farm, item)` | — |
| 319 | `canInteract()` | — |
| 322 | `onSelect()` | — |
| 333 | `startFarm(farm, item)` | — |
| 355 | `openFarmMenu(farm)` | — |
| 365 | `onSelect()` | — |
| 389 | `addStartZone(farm)` | — |
| 407 | `onSelect()` | — |
| 417 | `Farms.refresh(payload)` | — |

### client/inventory/consumables.lua

318 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `normalizeProps(props)` | — |
| 27 | `resolveInteraction(interaction)` | — |
| 44 | `removePersistentProps(props)` | — |
| 55 | `stopPersistentInteraction()` | — |
| 67 | `playPersistentAnimation(state)` | — |
| 86 | `createPersistentProps(ped, props)` | — |
| 127 | `togglePersistentInteraction(itemName, interaction)` | — |
| 195 | `onPressed()` | — |
| 225 | `clamp(value, minimum, maximum)` | — |
| 229 | `stopEffectVisuals()` | — |
| 235 | `startSpecialEffect(effect, durationMs, strength)` | — |

### client/job/business.lua

475 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `boolValue(value)` | — |
| 19 | `t(key, params)` | — |
| 23 | `normalizeId(value)` | — |
| 30 | `coordsVector(coords)` | — |
| 37 | `getPlayerData()` | — |
| 46 | `playerGroup(data, groupType)` | — |
| 50 | `gradeLevel(group)` | — |
| 56 | `accessSignature()` | — |
| 63 | `canUseGroup(groupType, groupName, minGrade)` | — |
| 72 | `notify(data)` | — |
| 83 | `awaitServer(callbackName, ...)` | — |
| 88 | `showContext(context)` | — |
| 95 | `inputDialog(title, rows, options)` | — |
| 100 | `clearZones()` | — |
| 110 | `addZone(data)` | — |
| 124 | `shopId(groupType, groupName, stationId, point)` | — |
| 130 | `openShopSupply(groupType, group, station, shop)` | — |
| 183 | `lockpickDifficulty(config)` | — |
| 190 | `runLockpick(config)` | — |
| 197 | `openRegister(groupType, group, station, register)` | — |
| 216 | `onSelect()` | — |
| 230 | `onSelect()` | — |
| 248 | `onSelect()` | — |
| 272 | `openApplication(groupType, group, station, application)` | — |
| 303 | `openBoss(groupType, group)` | — |
| 312 | `addPointZone(groupType, group, station, key, point, icon, labelKey, handler, publicAllowed, gradeField)` | — |
| 329 | `canInteract()` | — |
| 332 | `onSelect()` | — |
| 340 | `buildStation(groupType, group, station)` | — |
| 353 | `canInteract()` | — |
| 356 | `onSelect()` | — |
| 379 | `onSelect()` | — |
| 402 | `canInteract()` | — |
| 405 | `onSelect()` | — |
| 427 | `buildForGroup(groupType, group)` | — |
| 433 | `Business.refresh(payload)` | — |
| 444 | `Business.refreshCurrent(accessOnly)` | — |

### client/job/creator.lua

18 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `Creator.openJob()` | — |
| 12 | `Creator.openGang()` | — |

### client/job/main.lua

11 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### client/job/points.lua

305 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `normalizeId(value)` | — |
| 19 | `coordsVector(coords)` | — |
| 26 | `getPlayerData()` | — |
| 49 | `playerGroup(data, groupType)` | — |
| 53 | `gradeLevel(group)` | — |
| 62 | `accessSignature()` | — |
| 69 | `canUseGroup(groupType, groupName, minGrade)` | — |
| 78 | `notify(data)` | — |
| 89 | `awaitServer(callbackName, ...)` | — |
| 97 | `inputDialog(title, rows, options)` | — |
| 102 | `clearZones()` | — |
| 115 | `addZone(data)` | — |
| 131 | `pointTitle(group, point)` | — |
| 137 | `openStash(groupType, group, point)` | — |
| 164 | `toggleDuty(group, point)` | — |
| 180 | `buildForGroup(groupType, group)` | — |
| 206 | `canInteract()` | — |
| 209 | `onSelect()` | — |
| 231 | `canInteract()` | — |
| 234 | `onSelect()` | — |
| 246 | `Points.refresh(payload)` | — |
| 265 | `Points.refreshCurrent(accessOnly)` | — |

### client/job/state.lua

76 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `debug(level, message)` | — |
| 24 | `State.set(payload, canManage)` | — |
| 59 | `State.request()` | — |
| 68 | `State.getGroups(groupType)` | — |

### client/main.lua

28 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `debug(level, message)` | — |

### client/menu/menu.lua

690 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `t(key, params)` | — |
| 13 | `debug(level, message)` | — |
| 25 | `notify(data)` | — |
| 36 | `showContext(context)` | — |
| 51 | `inputDialog(title, rows, options)` | — |
| 64 | `alertDialog(data)` | — |
| 69 | `awaitServer(callbackName, ...)` | — |
| 77 | `notifyFailure(localeKey, error)` | — |
| 85 | `openGarageAdminMenu()` | — |
| 107 | `openRentalAdminMenu()` | — |
| 125 | `openDocumentsAdminMenu()` | — |
| 140 | `openInterfaceAdminMenu()` | — |
| 154 | `openLoadscreenAdminMenu()` | — |
| 168 | `openPauseAdminMenu()` | — |
| 182 | `openSynSitAdminMenu()` | — |
| 199 | `groupTitle(group)` | — |
| 207 | `listGrades(grades)` | — |
| 229 | `nextGradeLevel(grades)` | — |
| 242 | `boolLabel(value)` | — |
| 246 | `boolValue(value)` | — |
| 253 | `boolDefault(value)` | — |
| 257 | `boolOptions()` | — |
| 264 | `accountOptions()` | — |
| 272 | `accountLabel(account)` | — |
| 278 | `buildJobTypeOptions()` | — |
| 291 | `skillCalculationOptions()` | — |
| 298 | `calculationLabel(value)` | — |
| 306 | `fetchSkillsPayload()` | — |
| 316 | `countLinkedReputations(payload, skillName)` | — |
| 328 | `skillSelectOptions(payload)` | — |
| 341 | `levelCount(item)` | — |
| 345 | `saveSkillDefinition(kind, item)` | — |
| 356 | `staffRoleOptions()` | — |
| 369 | `nearbyServerIds(radius)` | — |
| 390 | `fetchPlayerSkillsPayload()` | — |
| 404 | `levelProgress(level)` | — |
| 419 | `levelXpText(entry)` | — |
| 434 | `playerSkillDescription(entry)` | — |
| 441 | `linkedPlayerReputations(payload, skillName)` | — |
| 453 | `jobTypeDefault(value)` | — |
| 457 | `gradeTitle(level, grade)` | — |
| 461 | `gradeDescription(groupType, grade)` | — |
| 477 | `saveGroup(group, failureLocale)` | — |
| 487 | `buildGrades(groupType, count)` | — |
| 573 | `Menu.openMain()` | — |
| 587 | `onSelect()` | — |
| 595 | `onSelect()` | — |
| 603 | `onSelect()` | — |
| 611 | `onSelect()` | — |
| 620 | `onSelect()` | — |
| 629 | `onSelect()` | — |
| 637 | `onSelect()` | — |
| 674 | `onSelect()` | — |
| 680 | `onSelect()` | — |

### client/menu/menu_automedic.lua

245 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `t(key, params)` | — |
| 9 | `currentPosition()` | — |
| 15 | `disabledIconColor(enabled)` | — |
| 20 | `fetchSettings()` | — |
| 29 | `saveSettings(settings)` | — |
| 42 | `Menu.openAutoMedicMenu()` | — |
| 55 | `onSelect()` | — |
| 61 | `onSelect()` | — |
| 71 | `onSelect()` | — |
| 80 | `onSelect()` | — |
| 93 | `onSelect()` | — |
| 108 | `onSelect()` | — |
| 121 | `onSelect()` | — |
| 135 | `onSelect()` | — |
| 145 | `onSelect()` | — |
| 155 | `onSelect()` | — |
| 165 | `saveBed(bed)` | — |
| 174 | `placeBed(existing)` | — |
| 210 | `Menu.openAutoMedicBeds()` | — |
| 221 | `onSelect()` | — |

### client/menu/menu_billboards.lua

468 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 14 | `boolOptions()` | — |
| 21 | `boolValue(value, fallback)` | — |
| 29 | `boolDefault(value)` | — |
| 33 | `vectorPayload(coords)` | — |
| 42 | `billboardPayload(billboard, overrides)` | — |
| 70 | `applyBillboardsPayload(payload)` | — |
| 77 | `fetchPayload()` | — |
| 91 | `groupBillboards(payload, groupId)` | — |
| 105 | `formatCoords(coords)` | — |
| 110 | `createGroup()` | — |
| 126 | `renameGroup(group)` | — |
| 142 | `deleteGroup(group)` | — |
| 165 | `editBillboardData(billboard)` | — |
| 195 | `createBillboard(group)` | — |
| 235 | `recaptureBillboard(billboard)` | — |
| 254 | `fineTuneBillboard(billboard)` | — |
| 273 | `deleteBillboard(billboard)` | — |
| 296 | `Menu.openBillboardsMenu()` | — |
| 320 | `onSelect()` | — |
| 334 | `Menu.openBillboardsGroup(groupId, groupName)` | — |
| 348 | `onSelect()` | — |
| 355 | `onSelect()` | — |
| 364 | `onSelect()` | — |
| 386 | `onSelect()` | — |
| 400 | `Menu.openBillboardActions(billboardId)` | — |
| 420 | `onSelect()` | — |
| 428 | `onSelect()` | — |
| 436 | `onSelect()` | — |
| 444 | `onSelect()` | — |
| 462 | `onSelect()` | — |

### client/menu/menu_bindings.lua

78 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `openMainMenu()` | — |
| 20 | `openPlayerMenu()` | — |
| 30 | `registerOpenCommand()` | — |
| 57 | `onPressed(self)` | — |
| 70 | `onPressed(self)` | — |

### client/menu/menu_business.lua

690 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 19 | `normalizeId(value)` | — |
| 31 | `plainCoords(coords)` | — |
| 41 | `coordsText(coords)` | — |
| 54 | `captureRaycastPoint(title)` | — |
| 88 | `Menu.openBossPanel(groupType, group)` | — |
| 96 | `onSelect()` | — |
| 103 | `onSelect()` | — |
| 110 | `Menu.openBossEmployees(groupType, group)` | — |
| 121 | `onSelect()` | — |
| 138 | `onSelect()` | — |
| 152 | `Menu.openBossEmployeeActions(groupType, group, employee)` | — |
| 161 | `onSelect()` | — |
| 174 | `onSelect()` | — |
| 190 | `upsertStationPoint(group, stationId, key, point)` | — |
| 219 | `removeStationPoint(group, stationId, key, pointId)` | — |
| 241 | `stationSaveAndBack(groupType, updated, station, key)` | — |
| 257 | `Menu.openStationBusinessList(groupType, group, station, key)` | — |
| 263 | `onSelect()` | — |
| 278 | `onSelect()` | — |
| 292 | `Menu.openStationBusinessPointDetails(groupType, group, station, key, point)` | — |
| 298 | `onSelect()` | — |
| 305 | `onSelect()` | — |
| 315 | `onSelect()` | — |
| 330 | `onSelect()` | — |
| 339 | `onSelect()` | — |
| 346 | `onSelect()` | — |
| 356 | `onSelect()` | — |
| 380 | `Menu.openStationBusinessPointEditor(groupType, group, station, key, point)` | — |
| 482 | `Menu.openStationShopItems(groupType, group, station, shop)` | — |
| 487 | `onSelect()` | — |
| 504 | `onSelect()` | — |
| 518 | `Menu.openStationShopItemEditor(groupType, group, station, shop, item, itemIndex)` | — |
| 543 | `Menu.openStationApplicationQuestions(groupType, group, station, application)` | — |
| 548 | `onSelect()` | — |
| 559 | `onSelect()` | — |
| 573 | `Menu.openStationQuestionEditor(groupType, group, station, application, question, questionIndex)` | — |
| 600 | `Menu.openStationCandidates(groupType, group, station, application)` | — |
| 618 | `onSelect()` | — |
| 634 | `Menu.openStationCandidateActions(groupType, group, station, application, candidate)` | — |
| 643 | `onSelect()` | — |
| 651 | `onSelect()` | — |
| 660 | `Menu.openBossApplications(groupType, group)` | — |
| 676 | `onSelect()` | — |

### client/menu/menu_character_slots.lua

216 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `boolOptions()` | — |
| 11 | `isTrue(value)` | — |
| 15 | `Menu.openCharacterSlotSettings(parent)` | — |
| 60 | `previewAnimationLabel(settings, animationId)` | — |
| 67 | `positionCharacterPreview(parent, index)` | — |
| 99 | `Menu.openCharacterPreviewSettings(parent)` | — |
| 107 | `onSelect()` | — |
| 118 | `onSelect()` | — |
| 126 | `onSelect()` | — |
| 130 | `onSelect()` | — |
| 159 | `Menu.openCharacterCreationSettings(parent)` | — |
| 169 | `onSelect()` | — |
| 175 | `onSelect()` | — |
| 181 | `Menu.openPlayerCharacterSlots(target)` | — |
| 198 | `onSelect()` | — |
| 207 | `onSelect()` | — |

### client/menu/menu_density.lua

198 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 19 | `fetchDensitySettings()` | — |
| 29 | `saveDensitySettings(settings, reopen)` | — |
| 49 | `densityText(settings, key)` | — |
| 54 | `Menu.openDensityMenu()` | — |
| 70 | `onSelect()` | — |
| 82 | `onSelect()` | — |
| 93 | `onSelect()` | — |
| 104 | `onSelect()` | — |
| 114 | `Menu.openDensityGeneralEditor(settings)` | — |
| 135 | `Menu.openDensityValuesEditor(settings)` | — |
| 162 | `Menu.openDensityPopulationEditor(settings)` | — |
| 181 | `Menu.openDensityBlacklistEditor(settings)` | — |

### client/menu/menu_farms.lua

1043 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 18 | `playerCoords()` | — |
| 27 | `normalizePoint(coords)` | — |
| 37 | `showDevLaserText()` | — |
| 43 | `hideDevLaserText()` | — |
| 47 | `capturePointWithDevLaser(onCapture, onCancel)` | — |
| 62 | `onStop()` | — |
| 105 | `playerHeading()` | — |
| 109 | `teleport(coords)` | — |
| 114 | `fetchPayload()` | — |
| 127 | `refreshClient(payload)` | — |
| 133 | `saveFarm(farm, back)` | — |
| 151 | `findFarm(farmId)` | — |
| 159 | `findItem(farm, itemId)` | — |
| 165 | `farmDescription(farm)` | — |
| 173 | `animationOptions()` | — |
| 184 | `fetchGroups(groupType)` | — |
| 193 | `fetchItems()` | — |
| 202 | `itemOptions(includeNone)` | — |
| 221 | `vehicleOptions(includeNone)` | — |
| 247 | `Menu.openFarmsMenu()` | — |
| 258 | `onSelect()` | — |
| 266 | `onSelect()` | — |
| 277 | `onSelect()` | — |
| 291 | `Menu.openFarmSettings(settings)` | — |
| 313 | `Menu.openFarmCreate()` | — |
| 340 | `Menu.openFarmAdmin(farmId)` | — |
| 353 | `onSelect()` | — |
| 361 | `onSelect()` | — |
| 367 | `onSelect()` | — |
| 373 | `onSelect()` | — |
| 379 | `onSelect()` | — |
| 385 | `Menu.openFarmEdit(farmId)` | — |
| 402 | `Menu.openFarmAccessMenu(farmId)` | — |
| 415 | `onSelect()` | — |
| 427 | `onSelect()` | — |
| 435 | `onSelect()` | — |
| 443 | `Menu.openFarmGroupList(farmId, groupType)` | — |
| 453 | `onSelect()` | — |
| 475 | `Menu.openFarmGroupGrade(farmId, groupType, group)` | — |
| 492 | `Menu.openFarmEntranceMenu(farmId)` | — |
| 505 | `onSelect()` | — |
| 511 | `onSelect()` | — |
| 517 | `onSelect()` | — |
| 522 | `onSelect()` | — |
| 531 | `Menu.openFarmTargetEdit(farmId)` | — |
| 546 | `Menu.markFarmStart(farmId)` | — |
| 557 | `Menu.markFarmStartWithDevLaser(farmId)` | — |
| 572 | `Menu.deleteFarm(farmId)` | — |
| 590 | `Menu.openFarmItems(farmId)` | — |
| 598 | `onSelect()` | — |
| 607 | `onSelect()` | — |
| 619 | `Menu.openFarmItemCreateSelect(farmId)` | — |
| 628 | `onSelect()` | — |
| 650 | `Menu.openFarmItemCreateDetails(farmId, itemName, itemLabel)` | — |
| 685 | `Menu.openFarmItemMenu(farmId, itemId)` | — |
| 707 | `Menu.openFarmItemEdit(farmId, itemId)` | — |
| 752 | `Menu.openFarmItemRequired(farmId, itemId)` | — |
| 773 | `Menu.openFarmItemLimits(farmId, itemId)` | — |
| 807 | `Menu.openFarmItemAnimation(farmId, itemId)` | — |
| 833 | `Menu.openFarmItemPoints(farmId, itemId)` | — |
| 844 | `onSelect()` | — |
| 853 | `onSelect()` | — |
| 867 | `Menu.openFarmPointCaptureMenu(farmId, itemId)` | — |
| 882 | `onSelect()` | — |
| 892 | `onSelect()` | — |
| 906 | `Menu.openFarmPointMenu(farmId, itemId, pointIndex)` | — |
| 923 | `onSelect()` | — |
| 929 | `onSelect()` | — |
| 938 | `Menu.openFarmPointReplaceMenu(farmId, itemId, pointIndex)` | — |
| 952 | `onSelect()` | — |
| 960 | `onSelect()` | — |
| 973 | `Menu.openFarmItemExtras(farmId, itemId)` | — |
| 988 | `onSelect()` | — |
| 1000 | `Menu.openFarmExtraEdit(farmId, itemId, extraIndex)` | — |
| 1027 | `Menu.deleteFarmItem(farmId, itemId)` | — |

### client/menu/menu_inventory.lua

671 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 19 | `encodeBlock(value)` | — |
| 26 | `decodeBlock(value, failureToken)` | — |
| 42 | `ensureOption(options, value, label)` | — |
| 52 | `fetchQbxGroups()` | — |
| 79 | `addGroupOptions(options, groups)` | — |
| 103 | `accessEntry(access, groupType)` | — |
| 127 | `accessGroupOptions(groupType, currentValue)` | — |
| 143 | `fetchInventoryPayload()` | — |
| 158 | `runInventoryAction(callbackName, failureLocale, ...)` | — |
| 174 | `giveEntryToSelf(kind, entry)` | — |
| 198 | `statusLabel(entry)` | — |
| 202 | `parsePaste(kind)` | — |
| 223 | `Menu.openInventoryMenu()` | — |
| 237 | `onSelect()` | — |
| 246 | `onSelect()` | — |
| 255 | `onSelect()` | — |
| 264 | `onSelect()` | — |
| 272 | `callbacksForKind(kind)` | — |
| 282 | `saveParsedEntries(kind, parsed)` | — |
| 306 | `listForKind(payload, kind)` | — |
| 312 | `inventoryEntryImage(entry)` | — |
| 335 | `Menu.openInventoryEntries(kind)` | — |
| 346 | `onSelect()` | — |
| 354 | `onSelect()` | — |
| 382 | `onSelect()` | — |
| 396 | `Menu.openInventoryEntryDetails(kind, entry)` | — |
| 417 | `onSelect()` | — |
| 428 | `onSelect()` | — |
| 437 | `onSelect()` | — |
| 451 | `onSelect()` | — |
| 461 | `onSelect()` | — |
| 485 | `effectRange(effects, key)` | — |
| 491 | `Menu.openInventoryInteractionEditor(entry)` | — |
| 567 | `Menu.openInventoryEntryEditor(kind, entry)` | — |

### client/menu/menu_job.lua

1061 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 35 | `listPoints(group)` | — |
| 49 | `countPoints(group)` | — |
| 53 | `normalizePointId(value)` | — |
| 65 | `plainCoords(coords)` | — |
| 75 | `coordsText(coords)` | — |
| 88 | `captureRaycastPoint(title)` | — |
| 127 | `Menu.openJobsMenu()` | — |
| 140 | `onSelect()` | — |
| 148 | `onSelect()` | — |
| 159 | `onSelect()` | — |
| 171 | `onSelect()` | — |
| 179 | `onSelect()` | — |
| 187 | `Menu.openGroupList(groupType)` | — |
| 195 | `onSelect()` | — |
| 207 | `onSelect()` | — |
| 221 | `Menu.openPaymentSettings()` | — |
| 238 | `onSelect()` | — |
| 246 | `onSelect()` | — |
| 291 | `onSelect()` | — |
| 300 | `Menu.openPaymentEditor(settings)` | — |
| 387 | `Menu.openGroupCreator(groupType)` | — |
| 453 | `Menu.openGroupDetails(groupType, group)` | — |
| 462 | `onSelect()` | — |
| 470 | `onSelect()` | — |
| 478 | `onSelect()` | — |
| 486 | `onSelect()` | — |
| 510 | `Menu.openGroupEditor(groupType, group)` | — |
| 565 | `Menu.openGroupPointList(groupType, group)` | — |
| 572 | `onSelect()` | — |
| 593 | `onSelect()` | — |
| 608 | `Menu.openGroupPointDetails(groupType, group, point)` | — |
| 616 | `onSelect()` | — |
| 627 | `onSelect()` | — |
| 641 | `onSelect()` | — |
| 651 | `onSelect()` | — |
| 670 | `onSelect()` | — |
| 680 | `onSelect()` | — |
| 703 | `onSelect()` | — |
| 716 | `Menu.openGroupPointEditor(groupType, group, point, isNew)` | — |
| 771 | `Menu.openGroupStashEditor(groupType, group, point)` | — |
| 821 | `Menu.openGroupDutyEditor(groupType, group, point)` | — |
| 859 | `Menu.removeGroupPoint(groupType, group, point)` | — |
| 886 | `Menu.openGradeList(groupType, group)` | — |
| 892 | `onSelect()` | — |
| 904 | `onSelect()` | — |
| 918 | `Menu.openGradeDetails(groupType, group, level, gradeKey, grade)` | — |
| 928 | `onSelect()` | — |
| 936 | `onSelect()` | — |
| 944 | `Menu.openGradeEditor(groupType, group, level, gradeKey, isNew)` | — |
| 1029 | `Menu.removeGrade(groupType, group, gradeKey)` | — |

### client/menu/menu_mei.lua

159 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

O arquivo declara `OpenMeiCreator`, `OpenMEICreator`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 21 | `Menu.openMeiSettingsEditor(settings)` | — |
| 89 | `Menu.openMeiCreator()` | — |

### client/menu/menu_multijob.lua

381 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 19 | `fetchPlayerJobs()` | — |
| 32 | `fetchSettings()` | — |
| 48 | `blockedText(settings)` | — |
| 56 | `Menu.openMultiJobMenu(parent)` | — |
| 89 | `onSelect()` | — |
| 105 | `Menu.openMultiJobDetails(job, settings, parent)` | — |
| 113 | `onSelect()` | — |
| 136 | `onSelect()` | — |
| 173 | `Menu.openMultiJobAdminMenu()` | — |
| 189 | `onSelect()` | — |
| 198 | `onSelect()` | — |
| 206 | `onSelect()` | — |
| 214 | `onSelect()` | — |
| 222 | `onSelect()` | — |
| 230 | `Menu.openMultiJobSettingsEditor(settings)` | — |
| 292 | `Menu.openMultiJobAdminAdd()` | — |
| 312 | `Menu.openMultiJobAdminRemove()` | — |
| 331 | `Menu.openMultiJobAdminView()` | — |

### client/menu/menu_npcs.lua

828 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 14 | `notify(description, notifyType)` | — |
| 25 | `fetchPayload()` | — |
| 39 | `pedImage(model)` | — |
| 45 | `ensureOption(options, value, label)` | — |
| 56 | `fetchQbxGroups()` | — |
| 83 | `addGroupOptions(options, groups)` | — |
| 107 | `accessGroupOptions(groupType, currentValue)` | — |
| 119 | `createGroup()` | — |
| 151 | `renameGroup(group)` | — |
| 185 | `deleteGroup(group)` | — |
| 212 | `findPedModels(search)` | — |
| 234 | `choosePedModel(group, search, page)` | — |
| 252 | `onSelect()` | — |
| 274 | `onSelect()` | — |
| 291 | `onSelect()` | — |
| 333 | `onSelect()` | — |
| 347 | `createNpc(group)` | — |
| 351 | `deleteNpc(npc)` | — |
| 378 | `editBasic(npc)` | — |
| 423 | `editInteraction(npc)` | — |
| 516 | `editAnimation(npc)` | — |
| 607 | `Menu.openNpcsMenu()` | — |
| 623 | `onSelect()` | — |
| 640 | `onSelect()` | — |
| 654 | `Menu.openNpcsGroup(groupId, groupName)` | — |
| 677 | `onSelect()` | — |
| 685 | `onSelect()` | — |
| 695 | `onSelect()` | — |
| 715 | `onSelect()` | — |
| 725 | `onBack()` | — |
| 730 | `onExit()` | — |
| 739 | `Menu.openNpcActions(npcId)` | — |
| 753 | `onBack()` | — |
| 756 | `onExit()` | — |
| 764 | `onSelect()` | — |
| 773 | `onSelect()` | — |
| 782 | `onSelect()` | — |
| 791 | `onSelect()` | — |
| 799 | `onSelect()` | — |
| 809 | `onSelect()` | — |

### client/menu/menu_objects.lua

414 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 14 | `notify(description, notifyType)` | — |
| 25 | `fetchPayload()` | — |
| 40 | `getObjectImage(object, payload)` | — |
| 54 | `objectDescription(object)` | — |
| 63 | `createScene()` | — |
| 87 | `renameScene(scene)` | — |
| 112 | `deleteScene(scene)` | — |
| 139 | `createObject(scene)` | — |
| 172 | `duplicateObject(object)` | — |
| 185 | `deleteObject(object)` | — |
| 212 | `Menu.openObjectsMenu()` | — |
| 228 | `onSelect()` | — |
| 247 | `onSelect()` | — |
| 261 | `Menu.openObjectsScene(sceneId, sceneName)` | — |
| 284 | `onSelect()` | — |
| 292 | `onSelect()` | — |
| 302 | `onSelect()` | — |
| 321 | `onSelect()` | — |
| 331 | `onBack()` | — |
| 336 | `onExit()` | — |
| 345 | `Menu.openObjectActions(objectId)` | — |
| 359 | `onBack()` | — |
| 362 | `onExit()` | — |
| 369 | `onSelect()` | — |
| 377 | `onSelect()` | — |
| 385 | `onSelect()` | — |
| 395 | `onSelect()` | — |

### client/menu/menu_player.lua

117 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `displayScalar(value)` | — |
| 25 | `fetchPlayerInfo()` | — |
| 35 | `Menu.openPlayerMenu()` | — |
| 47 | `onSelect()` | — |
| 93 | `onSelect()` | — |
| 102 | `onSelect()` | — |

### client/menu/menu_players.lua

118 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `fetch(callback,...)` | — |
| 6 | `details(target)` | — |
| 7 | `money(data)` | — |
| 8 | `giveCatalog()` | — |
| 14 | `Menu.openPlayerGiveAdmin(target)` | — |
| 30 | `Menu.openPlayersManagement()` | — |
| 40 | `Menu.openManagedPlayer(target)` | — |
| 63 | `Menu.openPlayerWhitelistAdmin(target)` | — |
| 70 | `jobByName(list,name)` | — |
| 71 | `Menu.openPlayerJobsAdmin(target)` | — |
| 81 | `staffRoleOptions()` | — |
| 86 | `Menu.openPlayerStaffAdmin(target)` | — |
| 95 | `forgeStaffSelection(raw)` | — |
| 105 | `Menu.openPlayerStaffAdmin(target)` | — |

### client/menu/menu_prison.lua

44 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `Shared.prisonDescription(status)` | — |
| 17 | `action(callback, target, sentence)` | — |
| 24 | `Menu.setPlayerPrison(target)` | — |
| 40 | `Menu.releasePlayerPrison(target)` | — |

### client/menu/menu_server.lua

662 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 22 | `openResourcePanel(resource, key)` | — |
| 31 | `databaseBackupModeLabel(mode)` | — |
| 37 | `createDatabaseBackup(mode)` | — |
| 77 | `fetchAfkSettings()` | — |
| 91 | `fetchPasswordSettings()` | — |
| 110 | `Menu.openServerSettingsMenu()` | — |
| 137 | `onSelect()` | — |
| 148 | `onSelect()` | — |
| 156 | `onSelect()` | — |
| 164 | `onSelect()` | — |
| 172 | `onSelect()` | — |
| 180 | `onSelect()` | — |
| 188 | `onSelect()` | — |
| 196 | `onSelect()` | — |
| 204 | `onSelect()` | — |
| 212 | `onSelect()` | — |
| 220 | `onSelect()` | — |
| 228 | `onSelect()` | — |
| 236 | `onSelect()` | — |
| 244 | `onSelect()` | — |
| 271 | `onSelect()` | — |
| 298 | `onSelect()` | — |
| 324 | `onSelect()` | — |
| 329 | `onSelect()` | — |
| 335 | `onSelect()` | — |
| 362 | `onSelect()` | — |
| 389 | `onSelect()` | — |
| 416 | `onSelect()` | — |
| 443 | `onSelect()` | — |
| 451 | `onSelect()` | — |
| 459 | `onSelect()` | — |
| 467 | `Menu.openDatabaseBackupMenu()` | — |
| 482 | `onSelect()` | — |
| 491 | `onSelect()` | — |
| 500 | `onSelect()` | — |
| 537 | `Menu.openAfkSettingsEditor(settings)` | — |
| 584 | `Menu.openPasswordSettingsEditor(settings)` | — |

### client/menu/menu_skills.lua

706 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 21 | `fetchPlayerSkillsPayload()` | — |
| 32 | `Menu.openSkillsMenu()` | — |
| 44 | `onSelect()` | — |
| 52 | `onSelect()` | — |
| 60 | `Menu.openPlayerSkillsMenu(parentMenu)` | — |
| 74 | `onSelect()` | — |
| 98 | `Menu.openPlayerReputationsMenu(parentSkill)` | — |
| 138 | `Menu.openPlayerSkillDetails(payload, skill)` | — |
| 157 | `onSelect()` | — |
| 171 | `Menu.openSkillList()` | — |
| 177 | `onSelect()` | — |
| 192 | `onSelect()` | — |
| 206 | `Menu.openSkillDetails(skill)` | — |
| 215 | `onSelect()` | — |
| 222 | `onSelect()` | — |
| 230 | `onSelect()` | — |
| 238 | `onSelect()` | — |
| 263 | `addIntegrationRows(rows, definition)` | — |
| 282 | `readIntegrationRows(updated, result, offset)` | — |
| 295 | `Menu.openSkillEditor(skill, isNew)` | — |
| 376 | `Menu.openReputationList(skillName)` | — |
| 382 | `onSelect()` | — |
| 397 | `onSelect()` | — |
| 412 | `Menu.openReputationDetails(reputation, parentSkill)` | — |
| 421 | `onSelect()` | — |
| 429 | `onSelect()` | — |
| 437 | `onSelect()` | — |
| 461 | `Menu.openReputationEditor(reputation, isNew, parentSkill)` | — |
| 549 | `Menu.openSkillLevelList(kind, item, parentSkill)` | — |
| 556 | `onSelect()` | — |
| 579 | `onSelect()` | — |
| 593 | `Menu.openSkillLevelDetails(kind, item, index, level, parentSkill)` | — |
| 602 | `onSelect()` | — |
| 610 | `onSelect()` | — |
| 625 | `Menu.openSkillLevelEditor(kind, item, index, level, isNew, parentSkill)` | — |
| 683 | `registerClientCommand(commandName, properties, callback)` | — |

### client/menu/menu_spotlights.lua

419 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 14 | `boolOptions()` | — |
| 21 | `boolValue(value, fallback)` | — |
| 29 | `boolDefault(value)` | — |
| 33 | `rgbString(color)` | — |
| 37 | `colorFromRgb(value)` | — |
| 41 | `vectorPayload(coords)` | — |
| 50 | `lightPayload(light, overrides)` | — |
| 78 | `applySpotlightsPayload(payload)` | — |
| 85 | `formatCoords(coords)` | — |
| 90 | `fetchPayload()` | — |
| 104 | `groupLights(payload, groupId)` | — |
| 118 | `createGroup()` | — |
| 133 | `renameGroup(group)` | — |
| 148 | `deleteGroup(group)` | — |
| 170 | `createLight(group)` | — |
| 190 | `editLightData(light)` | — |
| 222 | `fineTuneLight(light)` | — |
| 239 | `deleteLight(light)` | — |
| 261 | `Menu.openSpotlightsMenu()` | — |
| 285 | `onSelect()` | — |
| 300 | `Menu.openSpotlightsGroup(groupId, groupName)` | — |
| 314 | `onSelect()` | — |
| 321 | `onSelect()` | — |
| 330 | `onSelect()` | — |
| 351 | `onSelect()` | — |
| 365 | `Menu.openSpotlightActions(lightId)` | — |
| 385 | `onSelect()` | — |
| 393 | `onSelect()` | — |
| 401 | `onSelect()` | — |
| 413 | `onSelect()` | — |

### client/menu/menu_staff.lua

304 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 20 | `permissionCatalog()` | — |
| 26 | `selectedMap(values)` | — |
| 36 | `permissionRows(catalog, selected, rows)` | — |
| 50 | `collectPermissions(catalog, result, offset)` | — |
| 58 | `Menu.openStaffMenu()` | — |
| 68 | `onSelect()` | — |
| 76 | `onSelect()` | — |
| 84 | `onSelect()` | — |
| 92 | `Menu.openStaffAddById(staffData)` | — |
| 142 | `Menu.openStaffNearbyList()` | — |
| 161 | `onSelect()` | — |
| 183 | `Menu.openStaffList()` | — |
| 202 | `onSelect()` | — |
| 228 | `Menu.openStaffDetails(member)` | — |
| 238 | `onSelect()` | — |
| 247 | `onSelect()` | — |
| 271 | `Menu.openStaffChangeRole(member)` | — |

### client/menu/menu_starterpack.lua

970 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 16 | `fetchPayload()` | — |
| 31 | `notifySuccess(key, data)` | — |
| 39 | `coordsNow()` | — |
| 48 | `headingNow()` | — |
| 52 | `pointFromPlacement(placement)` | — |
| 66 | `notifyStarterpack(key, notifyType, data)` | — |
| 74 | `countEnabledItems(items)` | — |
| 82 | `Menu.openStarterpackMenu()` | — |
| 101 | `onSelect()` | — |
| 112 | `onSelect()` | — |
| 123 | `onSelect()` | — |
| 133 | `onSelect()` | — |
| 141 | `Menu.openStarterpackSettings(settings)` | — |
| 183 | `Menu.openStarterpackItems()` | — |
| 192 | `onSelect()` | — |
| 207 | `onSelect()` | — |
| 221 | `Menu.openStarterpackItem(item)` | — |
| 233 | `onSelect()` | — |
| 242 | `onSelect()` | — |
| 252 | `Menu.openStarterpackItemEditor(item)` | — |
| 321 | `Menu.openStarterpackActions()` | — |
| 331 | `onSelect()` | — |
| 341 | `onSelect()` | — |
| 358 | `onSelect()` | — |
| 375 | `Menu.openStarterpackPrologue()` | — |
| 389 | `onSelect()` | — |
| 397 | `onSelect()` | — |
| 405 | `onSelect()` | — |
| 413 | `onSelect()` | — |
| 429 | `onSelect()` | — |
| 443 | `Menu.placeStarterpackVehicle(prologue)` | — |
| 483 | `Menu.placeStarterpackLamar(prologue)` | — |
| 521 | `Menu.openStarterpackPrologueSettings(prologue)` | — |
| 574 | `Menu.openStarterpackStopEditor(stop)` | — |
| 611 | `Menu.openStarterpackStop(stop)` | — |
| 625 | `onSelect()` | — |
| 633 | `onSelect()` | — |
| 649 | `onSelect()` | — |
| 659 | `onSelect()` | — |
| 670 | `onSelect()` | — |
| 679 | `onSelect()` | — |
| 690 | `Menu.openStarterpackStopRewards(stop)` | — |
| 699 | `onSelect()` | — |
| 716 | `onSelect()` | — |
| 730 | `Menu.openStarterpackReward(stop, rewardIndex)` | — |
| 747 | `onSelect()` | — |
| 756 | `onSelect()` | — |
| 767 | `Menu.openStarterpackRewardEditor(stop, rewardIndex)` | — |
| 843 | `Menu.openStarterpackStopDialogs(stop)` | — |
| 852 | `onSelect()` | — |
| 866 | `onSelect()` | — |
| 880 | `Menu.openStarterpackDialog(stop, dialogIndex)` | — |
| 897 | `onSelect()` | — |
| 906 | `onSelect()` | — |
| 919 | `Menu.openStarterpackDialogEditor(stop, dialogIndex)` | — |

### client/menu/menu_stores.lua

947 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 18 | `notify(data)` | — |
| 26 | `fetchPayload()` | — |
| 39 | `fetchStore(storeId)` | — |
| 49 | `storeItemOptions()` | — |
| 69 | `playerCoords()` | — |
| 78 | `heading()` | — |
| 82 | `normalizePoint(coords)` | — |
| 91 | `capturePointWithDevLaser(onCapture, onCancel)` | — |
| 105 | `onStop()` | — |
| 138 | `teleportToStore(store)` | — |
| 145 | `stockOf(store, itemName)` | — |
| 149 | `storeDescription(store)` | — |
| 157 | `blacklistToText(blacklist)` | — |
| 167 | `Menu.openStoresAdminMenu()` | — |
| 180 | `onSelect()` | — |
| 188 | `onSelect()` | — |
| 196 | `onSelect()` | — |
| 207 | `onSelect()` | — |
| 221 | `Menu.openStoresSettings(settings)` | — |
| 268 | `Menu.openStoresBlacklist(settings)` | — |
| 297 | `Menu.openStoreCreate()` | — |
| 323 | `Menu.openStorePoints(storeId, ownerMode)` | — |
| 342 | `onSelect()` | — |
| 359 | `onSelect()` | — |
| 393 | `Menu.openStoreAdmin(storeId)` | — |
| 407 | `onSelect()` | — |
| 415 | `onSelect()` | — |
| 422 | `onSelect()` | — |
| 431 | `onSelect()` | — |
| 438 | `onSelect()` | — |
| 446 | `onSelect()` | — |
| 464 | `Menu.openStoreEdit(store)` | — |
| 487 | `Menu.openStoreProducts(storeId)` | — |
| 497 | `onSelect()` | — |
| 516 | `onSelect()` | — |
| 530 | `Menu.openStoreProductActions(storeId, item)` | — |
| 541 | `onSelect()` | — |
| 549 | `onSelect()` | — |
| 559 | `Menu.openStoreProductEditor(storeId, item)` | — |
| 585 | `Menu.openStoreInventory(storeId)` | — |
| 601 | `Menu.openStorefront(storeId)` | — |
| 618 | `onSelect()` | — |
| 629 | `onSelect()` | — |
| 639 | `onSelect()` | — |
| 659 | `Menu.openStoreBuyStore(storeId)` | — |
| 689 | `Menu.openStoreBuyItem(storeId, item)` | — |
| 709 | `Menu.openStoreOwnerMenu(storeId)` | — |
| 719 | `onSelect()` | — |
| 731 | `onSelect()` | — |
| 740 | `onSelect()` | — |
| 751 | `onSelect()` | — |
| 760 | `onSelect()` | — |
| 769 | `onSelect()` | — |
| 778 | `onSelect()` | — |
| 786 | `onSelect()` | — |
| 805 | `Menu.openStoreOwnerEdit(store)` | — |
| 822 | `Menu.openStoreOwnerSettings(store)` | — |
| 841 | `Menu.openStoreTransfer(storeId)` | — |
| 856 | `Menu.openStoreManagers(storeId)` | — |
| 864 | `onSelect()` | — |
| 876 | `onSelect()` | — |
| 895 | `Menu.openStoreAddManager(storeId)` | — |
| 910 | `Menu.openStoreOwnerStock(storeId)` | — |

### client/menu/menu_vehicles.lua

473 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 19 | `fetchPayload()` | — |
| 31 | `runAction(callbackName, failureLocale, ...)` | — |
| 42 | `statusLabel(vehicle)` | — |
| 46 | `typeOptions(current)` | — |
| 60 | `classOptions()` | — |
| 82 | `categoryOptions(current)` | — |
| 96 | `formatCurrency(value)` | — |
| 101 | `vehicleMetadata(vehicle)` | — |
| 113 | `categoryContextId(category)` | — |
| 118 | `vehicleTitle(vehicle)` | — |
| 121 | `vehicleOption(vehicle, category)` | — |
| 136 | `onSelect()` | — |
| 140 | `getVehicleSnapshot(vehicle)` | — |
| 174 | `spawnAdminVehicle(vehicle, permanent)` | — |
| 235 | `Menu.openVehiclesMenu()` | — |
| 244 | `onSelect()` | — |
| 250 | `onSelect()` | — |
| 269 | `onSelect()` | — |
| 297 | `onSelect()` | — |
| 309 | `Menu.openVehiclesCategory(category)` | — |
| 337 | `Menu.openVehicleDetails(vehicle, category)` | — |
| 366 | `onSelect()` | — |
| 376 | `onSelect()` | — |
| 390 | `onSelect()` | — |
| 401 | `onSelect()` | — |
| 408 | `onSelect()` | — |
| 427 | `Menu.openVehicleEditor(vehicle, category)` | — |

### client/menu/menu_vinewood.lua

122 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 18 | `fetchSettings()` | — |
| 33 | `Menu.openVinewoodMenu()` | — |
| 50 | `onSelect()` | — |
| 58 | `Menu.openVinewoodEditor(settings)` | — |

### client/menu/menu_vip.lua

23 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `fetchTiers()` | — |
| 4 | `options(tiers)` | — |
| 5 | `boolOptions()` | — |
| 6 | `editTier(tier)` | — |
| 12 | `Menu.openVipClassesMenu(parent)` | — |
| 17 | `Menu.openPlayerVipAdmin(target)` | — |
| 23 | `Menu.openVipMenu()` | — |

### client/menu/menu_weapons.lua

380 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 16 | `weaponStatus(weapon)` | — |
| 20 | `optionList(items)` | — |
| 33 | `fetchWeaponsPayload()` | — |
| 46 | `runWeaponAction(callbackName, failureLocale, ...)` | — |
| 62 | `giveWeaponToSelf(weapon)` | — |
| 86 | `saveParsedWeapons(parsed)` | — |
| 112 | `Menu.openWeaponsMenu(parentMenu)` | — |
| 121 | `onSelect()` | — |
| 129 | `onSelect()` | — |
| 163 | `onSelect()` | — |
| 186 | `Menu.openWeaponDetails(weapon)` | — |
| 226 | `onSelect()` | — |
| 240 | `onSelect()` | — |
| 248 | `onSelect()` | — |
| 256 | `onSelect()` | — |
| 277 | `Menu.openWeaponEditor(weapon)` | — |

### client/menu/menu_weather.lua

36 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `Menu.openWeatherTimeMenu()` | — |

### client/menu/menu_whitelist.lua

897 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 23 | `currentPoint()` | — |
| 35 | `normalizePoint(coords, heading)` | — |
| 46 | `formatCoords(coords)` | — |
| 51 | `teleportToPoint(coords)` | — |
| 69 | `showDevLaserText()` | — |
| 75 | `hideDevLaserText()` | — |
| 81 | `capturePointWithDevLaser(onCapture, onCancel)` | — |
| 97 | `onStop()` | — |
| 140 | `openPointCaptureMethod(title, description, onCapture, onCancel, parentMenu)` | — |
| 151 | `onSelect()` | — |
| 159 | `onSelect()` | — |
| 167 | `markConfigPoint(config, title, description, applyPoint, reopen, parentMenu)` | — |
| 178 | `modeOptions()` | — |
| 186 | `fetchWhitelistConfig()` | — |
| 201 | `saveWhitelistConfig(config, reopen)` | — |
| 221 | `runWhitelistAction(callbackName, failureLocale, ...)` | — |
| 237 | `Menu.openWhitelistMenu()` | — |
| 253 | `onSelect()` | — |
| 262 | `onSelect()` | — |
| 271 | `onSelect()` | — |
| 280 | `onSelect()` | — |
| 288 | `onSelect()` | — |
| 297 | `onSelect()` | — |
| 307 | `Menu.openWhitelistPlayers()` | — |
| 332 | `onSelect()` | — |
| 358 | `Menu.openWhitelistPlayerDetails(player)` | — |
| 368 | `onSelect()` | — |
| 381 | `onSelect()` | — |
| 395 | `onSelect()` | — |
| 413 | `Menu.openWhitelistBanDialog(player)` | — |
| 436 | `Menu.openWhitelistSettingsEditor(config)` | — |
| 470 | `Menu.openWhitelistLocationPoint(config, pointType)` | — |
| 483 | `apply(point)` | — |
| 493 | `apply(point)` | — |
| 503 | `apply(point)` | — |
| 523 | `onSelect()` | — |
| 531 | `onSelect()` | — |
| 540 | `Menu.openWhitelistZoneMenu(config)` | — |
| 559 | `onSelect()` | — |
| 570 | `onSelect()` | — |
| 578 | `onSelect()` | — |
| 587 | `Menu.openWhitelistLocations(config)` | — |
| 601 | `onSelect()` | — |
| 610 | `onSelect()` | — |
| 619 | `onSelect()` | — |
| 628 | `onSelect()` | — |
| 636 | `onSelect()` | — |
| 644 | `Menu.openWhitelistZoneEditor(config)` | — |
| 671 | `Menu.openWhitelistBlipEditor(config)` | — |
| 697 | `Menu.openWhitelistPlayerAction(action)` | — |
| 722 | `Menu.openWhitelistQuestions(config)` | — |
| 730 | `onSelect()` | — |
| 745 | `onSelect()` | — |
| 759 | `Menu.openWhitelistQuestionDetails(config, index)` | — |
| 771 | `onSelect()` | — |
| 780 | `onSelect()` | — |
| 788 | `onSelect()` | — |
| 808 | `Menu.openWhitelistQuestionEditor(config, index)` | — |
| 836 | `Menu.openWhitelistOptions(config, questionIndex)` | — |
| 844 | `onSelect()` | — |
| 856 | `onSelect()` | — |
| 870 | `Menu.openWhitelistOptionEditor(config, questionIndex, optionIndex)` | — |

### client/npcs/main.lua

686 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 14 | `t(key, params)` | — |
| 18 | `notify(description, notifyType)` | — |
| 29 | `setTargetingDisabled(disabled)` | — |
| 35 | `vec3(value)` | — |
| 41 | `entryHeading(entry)` | — |
| 52 | `serialVector(value)` | — |
| 61 | `placementCoords(value)` | — |
| 66 | `getCurrentJob()` | — |
| 75 | `getCurrentGang()` | — |
| 84 | `canInteract(npc)` | — |
| 107 | `clearTarget(entry)` | — |
| 115 | `deleteEntry(entry)` | — |
| 126 | `deleteAll()` | — |
| 132 | `setPedEditMode(entry, enabled)` | — |
| 148 | `applyStoredHeading(entry)` | — |
| 155 | `applyAnimation(entry)` | — |
| 194 | `parseExportArg(rawArg, entry)` | — |
| 213 | `splitExportArgs(rawArgs, entry)` | — |
| 245 | `runExportAction(action, entry)` | — |
| 267 | `runInteraction(entry)` | — |
| 292 | `addTarget(entry)` | — |
| 307 | `canInteract()` | — |
| 310 | `onSelect()` | — |
| 319 | `configurePed(entity)` | — |
| 328 | `spawnEntry(entry)` | — |
| 356 | `applyPayload(payload)` | — |
| 419 | `currentPayload()` | — |
| 424 | `Npcs.get(npcId)` | — |
| 428 | `Npcs.getByGroup(groupId)` | — |
| 442 | `Npcs.toggleDebug()` | — |
| 455 | `drawDebugLabel(entry, coords, distance)` | — |
| 486 | `Npcs.createPreview(model, groupId, name, description, onCreated)` | — |
| 538 | `Npcs.edit(npcId, onUpdated)` | — |
| 593 | `Npcs.teleportTo(npcId)` | — |
| 602 | `Npcs.setOutline(npcId, enabled)` | — |

### client/objects/main.lua

425 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `t(key, params)` | — |
| 16 | `notify(description, notifyType)` | — |
| 27 | `vec3(value)` | — |
| 33 | `serialVector(value)` | — |
| 42 | `deleteEntry(entry)` | — |
| 51 | `deleteAll()` | — |
| 57 | `configureSpawned(entity)` | — |
| 64 | `spawnEntry(entry)` | — |
| 87 | `applyPayload(payload)` | — |
| 121 | `currentPayload()` | — |
| 126 | `Objects.getByScene(sceneId)` | — |
| 140 | `Objects.get(objectId)` | — |
| 144 | `Objects.toggleDebug()` | — |
| 159 | `getPropHash(model)` | — |
| 169 | `drawDebugLabel(entry, coords, distance)` | — |
| 203 | `cleanupEditor(entity, deleteEntity)` | — |
| 219 | `startGizmoEditor(entity, title, onDone, deleteOnCancel)` | — |
| 247 | `onFinish(result)` | — |
| 269 | `Objects.createPreview(model, sceneId, onCreated)` | — |
| 311 | `Objects.edit(objectId, onUpdated)` | — |
| 346 | `Objects.teleportTo(objectId)` | — |
| 355 | `Objects.setOutline(objectId, enabled, r, g, b)` | — |

### client/posture.lua

124 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

O arquivo declara `GetCachedPlayerPosture`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `key(id)` | — |
| 9 | `forget(id)` | — |
| 16 | `Posture.isCurrent(id,rev,ped)` | — |
| 20 | `apply(id,record,force)` | — |
| 49 | `Posture.set(kind,value)` | — |
| 57 | `changed(nextCharacter)` | — |

### client/sit/main.lua

1115 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 21 | `t(key, params)` | — |
| 25 | `notify(description, notifyType)` | — |
| 36 | `toStateCoords(coords)` | — |
| 44 | `fromStateCoords(coords)` | — |
| 53 | `normaliseVector(value)` | — |
| 62 | `safeGroundZ(coords)` | — |
| 67 | `raycast(startPos, endPos, ignore)` | — |
| 97 | `detectSurface()` | — |
| 273 | `startCooldown()` | — |
| 280 | `Sit.stand()` | — |
| 307 | `Sit.sit()` | — |
| 412 | `Sit.toggle()` | — |
| 442 | `onPressed()` | — |
| 470 | `leanCfg(key)` | — |
| 479 | `requestAnimDict(dict)` | — |
| 496 | `animDurationMs(dict, anim, fallback)` | — |
| 508 | `playLeanAnim(ped, data, looped)` | — |
| 527 | `clamp(value, minimum, maximum)` | — |
| 531 | `getClampedVehicleSideY(minDim, maxDim, localY)` | — |
| 537 | `distanceToVehicleSide(vehicle, pedCoords)` | — |
| 547 | `closestVehicle(maxDistance)` | — |
| 564 | `raycastVehicleSurface(vehicle, pedCoords)` | — |
| 620 | `getBoundingBoxLeanTransform(vehicle, pedCoords)` | — |
| 633 | `getLeanTransform(vehicle, pedCoords)` | — |
| 663 | `setLeanState(animData)` | — |
| 666 | `isCurrentLean(token)` | — |
| 670 | `playLeanEntry(ped, current)` | — |
| 700 | `onBeforeMove()` | — |
| 703 | `onBeforeStart()` | — |
| 706 | `onStart(_, _, coords, heading)` | — |
| 733 | `leanStartCooldown()` | — |
| 740 | `returnToLeanBase()` | — |
| 765 | `startLeanIdleLoop(token)` | — |
| 800 | `resetLean(ped, withCooldown)` | — |
| 816 | `Lean.stop(skipExit)` | — |
| 851 | `Lean.start(surface)` | — |
| 938 | `Lean.toggle()` | — |
| 950 | `onPressed()` | — |
| 958 | `movementJustPressed()` | — |
| 982 | `clearLocalPosture()` | — |
| 1037 | `onBeforeStart()` | — |

### client/skills.lua

128 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

O arquivo declara `updateSkill`, `fetchSkills`, `getCurrentSkill`, `getCurrentLevel`, `getSkillInfo`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `maximum(name)` | — |
| 10 | `effective(name)` | — |
| 21 | `levelFor(definition, xp)` | — |
| 33 | `payload()` | — |
| 48 | `publish()` | — |
| 53 | `update(name, amount)` | — |

### client/spotlights/main.lua

389 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `t(key, params)` | — |
| 15 | `notify(description, notifyType)` | — |
| 26 | `vec3(value)` | — |
| 32 | `serialVector(value)` | — |
| 41 | `colorFromRgb(value)` | — |
| 45 | `rgbString(color)` | — |
| 49 | `boolValue(value, fallback)` | — |
| 57 | `direction(origin, target)` | — |
| 73 | `drawLight(light)` | — |
| 98 | `normalizeCachedLight(light)` | — |
| 116 | `applyPayload(payload)` | — |
| 139 | `Spotlights.applyPayload(payload)` | — |
| 143 | `currentPayload()` | — |
| 148 | `setText(text)` | — |
| 154 | `hideText()` | — |
| 158 | `raycastPoint(label, fromPoint)` | — |
| 207 | `editorText(data)` | — |
| 216 | `fineTune(data)` | — |
| 220 | `held(control, delay, interval)` | — |
| 299 | `Spotlights.createLight(groupId, defaults, onFinish)` | — |
| 344 | `Spotlights.editLight(light, onFinish)` | — |

### client/starterpack/main.lua

1144 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 50 | `t(key, params)` | — |
| 54 | `notify(description, notifyType)` | — |
| 65 | `vec3(value)` | — |
| 71 | `serialVector(value)` | — |
| 80 | `trim(value)` | — |
| 85 | `isZeroCoords(coords)` | — |
| 90 | `headingVector(heading)` | — |
| 95 | `rightVector(heading)` | — |
| 100 | `deleteEntity(entity)` | — |
| 112 | `clearRouteBlip()` | — |
| 120 | `clearTarget()` | — |
| 128 | `cleanupScene(keepVehicles)` | — |
| 161 | `configureLamar(ped)` | — |
| 170 | `unlockSceneVehicle(vehicle)` | — |
| 176 | `configureVehicle(vehicle)` | — |
| 190 | `setVehicleRouteLock(vehicle, locked)` | — |
| 202 | `spawnVehicle(model, coords, heading, generation)` | — |
| 253 | `spawnPed(model, coords, heading)` | — |
| 270 | `addLamarTarget()` | — |
| 282 | `canInteract()` | — |
| 285 | `onSelect()` | — |
| 294 | `currentPrologue(payload)` | — |
| 299 | `createScene(payload, generation)` | — |
| 340 | `ensureScene(payload)` | — |
| 349 | `showSubtitle(text, duration)` | — |
| 358 | `scheduleScenePreparation(delay)` | — |
| 393 | `makeRouteBlip(stop)` | — |
| 416 | `stopTrafficOverride()` | — |
| 424 | `startTrafficOverride()` | — |
| 432 | `stopRouteCamera()` | — |
| 440 | `startRouteCamera()` | — |
| 510 | `playCameraFrames(frames)` | — |
| 571 | `keepPlayerInVehicle(vehicle)` | — |
| 586 | `vehicleHasPlayer(vehicle)` | — |
| 598 | `clearSlowTrafficAhead(routeVehicle)` | — |
| 622 | `startAutopilotTask(ped, vehicle, coords, driveSpeed)` | — |
| 632 | `driveToStop(stop, routeIsCurrent)` | — |
| 711 | `finishRoute()` | — |
| 755 | `configuredStops()` | — |
| 768 | `hasRouteRewards(stops)` | — |
| 778 | `runPrologueRoute(stops)` | — |
| 783 | `routeIsCurrent()` | — |
| 879 | `Starterpack.preparePrologue()` | — |
| 930 | `Starterpack.startPrologue()` | — |
| 934 | `openKeyframeHelp(count)` | — |
| 948 | `closeKeyframeHelp()` | — |
| 952 | `dirFromRot(rot)` | — |
| 959 | `normalize(value)` | — |
| 965 | `editorFrame(camPos, camRot, camFov, duration)` | — |
| 978 | `editorControlJustPressed(control)` | — |
| 982 | `Starterpack.openStopKeyframer(stop)` | — |
| 1008 | `Starterpack.editorAddFrame()` | — |

### client/stores/main.lua

242 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 13 | `t(key, params)` | — |
| 17 | `notify(data)` | — |
| 28 | `coordsVector(value)` | — |
| 34 | `currentCitizenId()` | — |
| 40 | `hasStoreAccess(store)` | — |
| 53 | `clearZones()` | — |
| 63 | `clearBlips()` | — |
| 71 | `createBlip(store, coords)` | — |
| 88 | `addStoreZone(store, point, pointIndex)` | — |
| 100 | `onSelect()` | — |
| 110 | `openStorefront()` | — |
| 124 | `canInteract()` | — |
| 135 | `canInteract()` | — |
| 158 | `equal(a, b)` | — |
| 168 | `sameZones(previous, nextPayload)` | — |
| 181 | `Stores.refresh(payload)` | — |

### client/vinewood/main.lua

109 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `deleteLetters()` | — |
| 18 | `hexToRgb(color)` | — |
| 24 | `applyTextureColor(color)` | — |
| 40 | `createLetter(modelName, coords, heading)` | — |
| 58 | `applySettings(settings)` | — |
| 86 | `currentSettings()` | — |

### client/whitelist/main.lua

488 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 15 | `t(key, params)` | — |
| 19 | `notify(data)` | — |
| 30 | `awaitServer(callbackName, ...)` | — |
| 38 | `fetchWhitelistConfig()` | — |
| 45 | `isPlayerLoggedIn()` | — |
| 49 | `isCharacterCreationActive()` | — |
| 59 | `alertDialog(data)` | — |
| 65 | `inputDialog(title, rows)` | — |
| 71 | `coords3(coords)` | — |
| 76 | `heading(coords)` | — |
| 81 | `teleport(coords)` | — |
| 92 | `clearExamTarget()` | — |
| 100 | `clearExamBlip()` | — |
| 108 | `interactionMode(config)` | — |
| 118 | `setupExamBlip(config)` | — |
| 135 | `setupExamTarget(config)` | — |
| 153 | `canInteract()` | — |
| 156 | `onSelect()` | — |
| 164 | `shuffle(list)` | — |
| 179 | `isInsideZone(config)` | — |
| 190 | `drawText3d(coords, text)` | — |
| 201 | `submitPreExam(config)` | — |
| 233 | `askQuestion(question)` | — |
| 243 | `finishWhitelist()` | — |
| 248 | `stopWhitelist()` | — |
| 255 | `beginExam()` | — |
| 320 | `startWhitelist(config, forceTeleport)` | — |
| 372 | `checkWhitelist()` | — |

### docs/AUTOMEDIC_HOSPITAL_RECOVERY.md

79 linhas na edição de referência.

### docs/JSON_PERSISTENCE_PERFORMANCE.md

107 linhas na edição de referência.

### docs/PR_BRIDGE_MIGRATION.md

32 linhas na edição de referência.

### docs/PRISON_INTEGRATION.md

16 linhas na edição de referência.

### docs/STARTERPACK_SCENE_FIX.md

67 linhas na edição de referência.

### fxmanifest.lua

20 linhas na edição de referência.

### kernel/helpers.lua

30 linhas na edição de referência.

O módulo importa `kernel.modules.lib`, `kernel.shared.locale`, `kernel.server.vehicle_persistence_compat`, `kernel.modules.playerdata`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 19 | `getVehiclesByHash(key)` | — |
| 26 | `result.CreatePlayerDataView(getPlayerData)` | — |

### kernel/init.lua

14 linhas na edição de referência.

O módulo importa `kernel.shared.main`, `kernel.shared.functions`, `kernel.server.groups`.

### kernel/modules/hooks.lua

94 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 13 | `checkDependencies()` | — |
| 21 | `triggerEventHooks(event, payload)` | — |
| 50 | `registerHook(event, cb)` | Registers a callback function to be triggered by a resource. Returning false from the callback function cancels the event |
| 66 | `removeResourceHooks(resource, id)` | — |
| 82 | `removeHooks(id)` | Remove a previously registered hook by its id |

### kernel/modules/lib.lua

815 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 141 | `qbx.string.trim(str)` | Returns the given string with its trailing whitespaces removed. |
| 149 | `qbx.string.capitalize(str)` | Returns the given string with its first character capitalized. |
| 158 | `qbx.math.round(num, decimalPlaces)` | Rounds and returns the given number. |
| 167 | `qbx.table.size(tbl)` | Returns the number of items in a table. Useful for non-array tables. |
| 179 | `qbx.table.mapBySubfield(tble, subfield)` | Maps and returns the values of the given table by the given subfield. |
| 202 | `qbx.array.contains(arr, val)` | Returns true if the given array contains the given value. |
| 215 | `qbx.getVehiclePlate(vehicle)` | Returns the number plate of the given vehicle. |
| 226 | `qbx.generateRandomPlate(pattern)` | Generates and returns a random number plate with the given pattern. Note that the generated plate may or may not be already used by an existing vehicle. For more info about the pattern see [`lib.string.random`] |
| 250 | `qbx.getCardinalDirection(entity)` | X                 X /    '- - - - - - -'    \ 135°                      225° South ``` (art inspired by [`SET_PED_TURNING_THRESHOLDS`](https://github.com/citizenfx/fivem/blob/0b61c93a3308360ea70d443398eab17f474 |
| 294 | `qbx.spawnVehicle(params)` | — |
| 418 | `qbx.playAudio(target, params)` | Plays a native GTA/FiveM sound through pr_3dsound server exports. Use this from server code when the sound should be heard by other players. |
| 481 | `qbx.drawText2d(params)` | Draws text onto the screen in 2D space for a single frame. |
| 515 | `qbx.drawText3d(params)` | Draws text onto the screen in 3D space for a single frame. |
| 554 | `qbx.getEntityAndNetIdFromBagName(bagName)` | Gets and returns an entity handle and network id from a state bag name ([source](https://github.com/overextended/ox_core/blob/main/client/utils.lua)). |
| 576 | `qbx.entityStateHandler(keyFilter, cb)` | Returns a state bag handler made for entities ([source](https://github.com/overextended/ox_core/blob/main/client/utils.lua)). |
| 588 | `qbx.deleteVehicle(vehicle)` | Deletes the specified vehicle and returns whether it was successful. |
| 597 | `qbx.getVehicleDisplayName(vehicle)` | Returns the model name of the given vehicle. |
| 604 | `qbx.getVehicleMakeName(vehicle)` | Returns the brand name of the given vehicle. |
| 613 | `qbx.getVehicleModName(vehicle, modType, modIndex)` | Returns the mod type name of the given vehicle. |
| 621 | `qbx.getVehicleLiveryName(vehicle, liveryIndex)` | Returns the livery name of the given vehicle. |
| 628 | `qbx.getStreetName(coords)` | Returns the street name and cross section name at the given coords. |
| 636 | `qbx.getZoneName(coords)` | Returns the name of the zone at the given coords. |
| 644 | `qbx.setVehicleExtra(vehicle, extra, enable)` | Set an extra on the given vehicle. |
| 651 | `qbx.resetVehicleExtras(vehicle)` | Enables all the extras of the given vehicle. |
| 660 | `qbx.setVehicleExtras(vehicle, extras)` | Sets all the extras of the given vehicle. |
| 670 | `qbx.isWearingGloves()` | Returns if the local ped is wearing gloves. |
| 679 | `qbx.isWearingDuffelbag()` | Returns if the local ped is wearing a duffel bag. @return boolean |
| 691 | `qbx.loadAudioBank(audioBank, timeout)` | Attempts to load an audio bank and returns whether it was successful. Remember to use `ReleaseScriptAudioBank` since you can only load up to 10 banks. |
| 727 | `qbx.playAudio(params)` | Plays a sound with the provided audio name and audio ref. Positional sounds are shared through pr_3dsound by default. If `returnSoundId` is false or not specified the soundId is released, otherwise the function |
| 736 | `fallback()` | — |

### kernel/modules/logger.lua

168 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 37 | `applyRequestDelay()` | Log Queue |
| 64 | `logPayload(payload)` | Log Queue |
| 97 | `processLogQueue()` | Log Queue |
| 119 | `discordLog(log)` | Creates a discord log |
| 157 | `createLog(log)` | Logs using ox_lib, if ox_lib logging is configured. Additionally logs to discord if a web hook is passed. |

### kernel/modules/owned_hooks.lua

39 linhas na edição de referência.

O módulo importa `kernel.modules.hooks`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `live()` | — |
| 10 | `owner(cb)` | — |
| 11 | `clear()` | — |
| 19 | `invoke(fn,...)` | — |
| 25 | `api.Hooks.registerHook(event,cb)` | — |
| 31 | `api.Hooks.removeHooks(...)` | — |
| 32 | `api.Hooks.trigger(...)` | — |
| 33 | `api.ResourceStopped(resource)` | — |
| 34 | `api.CheckDependencies()` | — |
| 35 | `api.Open()` | — |
| 36 | `api.Close()` | — |
| 37 | `api.Progress()` | — |

### kernel/modules/playerdata.lua

20 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 13 | `api.Initialize()` | — |

### kernel/modules/utils.lua

981 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 30 | `GetCoordsFromEntity(entity)` | Get the coords including the heading from an entity |
| 39 | `GetPlate(vehicle)` | Returns the number plate of the specified vehicle |
| 48 | `CommaValue(num)` | Converts a number to a string version with commas |
| 57 | `string.split(str, delimiter)` | Split a string by a character |
| 68 | `string.trim(str)` | Trim unwanted characters off the string |
| 78 | `string.firstToUpper(str)` | Returns a string with the first character uppercase'd |
| 88 | `math.round(value, numDecimalPlaces)` | Returns a rounded number |
| 96 | `RandomLetter(length)` | Returns a random letter |
| 106 | `RandomNumber(length)` | Returns a random number |
| 115 | `RandomNumberOrLetter(length)` | Returns a random number or letter |
| 124 | `GenerateRandomPlate(pattern)` | Generates a random number plate according to a pattern, [pattern format](https://docs.fivem.net/natives/?_0x79780FD2), [plate generation source](https://github.com/citizenfx/fivem/blob/cb97fbc54050e2309930128d6 |
| 133 | `MapTableBySubfield(subfield, table)` | maps a table by the given subfield @param subfield string @param table table @return table<any, table[]> |
| 160 | `SpawnVehicle(source, model, coords, warp, props)` | — |
| 182 | `KickWithReason(source, reason, setKickReason, deferrals)` | — |
| 216 | `IsLicenseInUse(license)` | Check for duplicate license |
| 235 | `HasItem(source, items, amount)` | — |
| 261 | `DrawText2D(text, coords, width, height, scale, font, r, g, b, a)` | — |
| 283 | `DrawText3D(text, coords, scale, font, r, g, b, a)` | — |
| 298 | `GetEntityAndNetIdFromBagName(bagName)` | Wrapper for getting an entity handle and network id from a state bag name, [source](https://github.com/overextended/ox_core/blob/main/client/utils.lua) |
| 307 | `EntityStateHandler(keyFilter, cb)` | Wrapper for a state bag handler made for entities, [source](https://github.com/overextended/ox_core/blob/main/client/utils.lua) |
| 315 | `HasItem(items, amount)` | — |
| 336 | `PlayAnim(animDict, animName, upperbodyOnly, duration)` | Play an animation |
| 347 | `GetEntities(pool, ignoreList)` | Returns the entities from the specified pool in the current scope |
| 369 | `GetVehicles(ignoreList)` | Returns all vehicles in the current scope |
| 377 | `GetObjects(ignoreList)` | Returns all objects in the current scope |
| 385 | `GetPeds(ignoreList)` | Returns all peds in the current scope |
| 393 | `GetPickups(ignoreList)` | Returns all pickups in the current scope |
| 401 | `GetPlayersInScope(ignoreList)` | Returns all players in the current scope |
| 425 | `GetClosestEntity(entities, coords)` | Returns the closest entity from the list and the specified coords (if set) |
| 448 | `GetClosestPed(coords, ignoreList)` | Returns the closest ped Use QBCore.Functions.GetClosestPlayer if wanting to ignore non-player peds |
| 458 | `GetClosestVehicle(coords, ignoreList)` | Returns the closest vehicle |
| 466 | `GetClosestObject(coords, ignoreList)` | Returns the closest object |
| 476 | `DeleteVehicle(vehicle)` | Deletes the specified vehicle |
| 488 | `GetClosestPlayer(coords, maxDistance)` | Returns the closest player |
| 500 | `GetPlayersFromCoords(coords, distance)` | Returns the players close to the coords |
| 519 | `GetClosestBone(entity, list)` | Returns the closest bone to the local ped of the specified entity |
| 547 | `GetBoneDistance(entity, boneType, bone)` | Returns the distance from the player to the bone |
| 566 | `AttachProp(ped, model, boneId, x, y, z, xR, yR, zR, vertex)` | — |
| 580 | `GetVehicleDisplayName(vehicle)` | Returns the model name of the vehicle |
| 588 | `GetVehicleMakeName(vehicle)` | Returns the brand name of the vehicle |
| 597 | `IsVehicleSpawnClear(coords, radius)` | Check if there is no vehicle obstructing the coords |
| 624 | `StartParticleAtCoord(dict, ptName, looped, coords, rot, scale, alpha, color, duration)` | — |
| 666 | `StartParticleOnEntity(dict, ptName, looped, entity, bone, offset, rot, scale, alpha, color, evolution, duration)` | — |
| 711 | `GetStreetNameAtCoords(coords)` | Returns the street name and cross section from the coords |
| 719 | `GetZoneAtCoords(coords)` | Returns the name of the zone at the specified coords |
| 727 | `GetCardinalDirection(entity)` | Returns the direction the specified entity or local ped is standing towards |
| 746 | `GetCurrentTime()` | Returns the current time in-game |
| 769 | `GetGroundZCoord(coords)` | Returns the z coord at the first ground the game can find |
| 786 | `ChangeVehicleExtra(vehicle, extra, enable)` | Set the status of an extra on the vehicle |
| 794 | `SetVehicleExtras(vehicle, extras)` | Set the vehicle extras of a vehicle according to a table |
| 884 | `IsWearingGloves()` | Returns if the local ped is wearing gloves |
| 896 | `LoadAudioBank(audioBank, timeout)` | Loads an audiobank. Please remember to use ReleaseScriptAudioBank() because you can only load 10 banks max |
| 909 | `PlayAudio(audioName, audioRef, returnSoundId, entity, coords, range)` | Plays a sound with the provided audioName and audioRef |
| 973 | `api.Initialize()` | — |

### kernel/posture/client.lua

128 linhas na edição de referência.

O arquivo declara `GetCachedPlayerPosture`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `key(id)` | — |
| 11 | `forget(id)` | — |
| 18 | `Posture.isCurrent(id,rev,ped)` | — |
| 22 | `apply(id,record,force)` | — |
| 51 | `Posture.set(kind,value)` | — |
| 59 | `changed(nextCharacter)` | — |

### kernel/posture/config.lua

52 linhas na edição de referência.

### kernel/posture/contract.lua

65 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 35 | `Contract.finite(n)` | — |
| 36 | `Contract.normalize(kind,value)` | — |

### kernel/posture/interactions.lua

1119 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 23 | `t(key, params)` | — |
| 27 | `notify(description, notifyType)` | — |
| 38 | `toStateCoords(coords)` | — |
| 46 | `fromStateCoords(coords)` | — |
| 55 | `normaliseVector(value)` | — |
| 64 | `safeGroundZ(coords)` | — |
| 69 | `raycast(startPos, endPos, ignore)` | — |
| 99 | `detectSurface()` | — |
| 275 | `startCooldown()` | — |
| 282 | `Sit.stand()` | — |
| 309 | `Sit.sit()` | — |
| 414 | `Sit.toggle()` | — |
| 444 | `onPressed()` | — |
| 472 | `leanCfg(key)` | — |
| 481 | `requestAnimDict(dict)` | — |
| 498 | `animDurationMs(dict, anim, fallback)` | — |
| 510 | `playLeanAnim(ped, data, looped)` | — |
| 529 | `clamp(value, minimum, maximum)` | — |
| 533 | `getClampedVehicleSideY(minDim, maxDim, localY)` | — |
| 539 | `distanceToVehicleSide(vehicle, pedCoords)` | — |
| 549 | `closestVehicle(maxDistance)` | — |
| 566 | `raycastVehicleSurface(vehicle, pedCoords)` | — |
| 622 | `getBoundingBoxLeanTransform(vehicle, pedCoords)` | — |
| 635 | `getLeanTransform(vehicle, pedCoords)` | — |
| 665 | `setLeanState(animData)` | — |
| 668 | `isCurrentLean(token)` | — |
| 672 | `playLeanEntry(ped, current)` | — |
| 702 | `onBeforeMove()` | — |
| 705 | `onBeforeStart()` | — |
| 708 | `onStart(_, _, coords, heading)` | — |
| 735 | `leanStartCooldown()` | — |
| 742 | `returnToLeanBase()` | — |
| 767 | `startLeanIdleLoop(token)` | — |
| 802 | `resetLean(ped, withCooldown)` | — |
| 818 | `Lean.stop(skipExit)` | — |
| 853 | `Lean.start(surface)` | — |
| 940 | `Lean.toggle()` | — |
| 952 | `onPressed()` | — |
| 960 | `movementJustPressed()` | — |
| 984 | `clearLocalPosture()` | — |
| 1039 | `onBeforeStart()` | — |

### kernel/posture/server.lua

107 linhas na edição de referência.

O arquivo declara `GetCachedPlayerPosture`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `key(src)` | — |
| 9 | `binding(src)` | — |
| 10 | `nearby(a,b)` | — |
| 17 | `deliver(src,record)` | — |
| 26 | `store(src,character,data)` | — |
| 32 | `reset(src)` | — |
| 38 | `empty(visible)` | — |

### kernel/shared/bridge_cache.lua

79 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 2 | `copy(value)` | — |
| 6 | `equal(a, b)` | — |
| 20 | `markPending(key)` | — |
| 24 | `writer.stage(key, value)` | — |
| 30 | `writer.fields(prefix, data)` | — |
| 38 | `writer.flush(reason, force)` | — |
| 55 | `writer.patch(key, delta)` | — |
| 69 | `writer.record(key, data)` | — |

### kernel/shared/callback_registration.lua

88 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 25 | `setState(value)` | — |
| 26 | `canonical()` | — |
| 30 | `cleanup()` | — |
| 45 | `api.Describe()` | — |
| 48 | `api.Dispose()` | — |
| 54 | `api.Install()` | — |

### kernel/shared/event_registration.lua

77 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 21 | `setState(value)` | — |
| 22 | `canonical()` | — |
| 26 | `api.Describe()` | — |
| 29 | `removeKnown()` | — |
| 40 | `api.Dispose()` | — |
| 47 | `api.Install()` | — |
| 58 | `dispatch(...)` | — |

### kernel/shared/functions.lua

100 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 35 | `HasPlayerGotGroup(filter, playerData, primary)` | — |
| 82 | `GetPlayerGroups(playerData)` | — |

### kernel/shared/gangs.lua

12 linhas na edição de referência.

### kernel/shared/initialization_sequence.lua

62 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 2 | `copy(v)` | — |
| 24 | `setPhase(value)` | — |
| 25 | `canonical()` | — |
| 26 | `running()` | — |
| 27 | `api.Describe()` | — |
| 28 | `api.Progress()` | — |
| 29 | `api.Cancel()` | — |
| 33 | `api.Initialize()` | — |

### kernel/shared/jobs.lua

15 linhas na edição de referência.

### kernel/shared/locale.lua

154 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `translateKey(phrase, subs)` | Translate a key |
| 41 | `Locale.new(_, opts)` | Constructor function for a new Locale class instance |
| 61 | `Locale:extend(phrases, prefix)` | Method for extending an instances phrases map. This is also, used internally for initial population of phrases field. |
| 75 | `Locale:clear()` | Clear locale instance phrases Might be useful for memory management of large phrase maps. |
| 81 | `Locale:replace(phrases)` | Clears all phrases and replaces it with the passed phrases table |
| 90 | `Locale:locale(newLocale)` | Gets & Sets a locale depending on if an argument is passed |
| 101 | `Locale:t(key, subs)` | Primary translation method for a phrase of given key |
| 128 | `Locale:has(key)` | Check if a phrase key has already been defined within the Locale instance phrase maps. |
| 135 | `Locale:delete(phraseTarget, prefix)` | Will remove phrase keys from a Locale instance, using recursion/ |

### kernel/shared/locations.lua

3 linhas na edição de referência.

### kernel/shared/main.lua

39 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 16 | `qbShared.SetVehicles(vehicles)` | — |

### kernel/shared/owned_ingress.lua

79 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `live()` | — |
| 11 | `remove(r,exact)` | — |
| 26 | `api.Wrap(register,removePort,options)` | — |
| 30 | `unregister(token)` | — |
| 59 | `api.Install()` | — |
| 63 | `api.Dispose()` | — |
| 69 | `api.Pending()` | — |
| 70 | `api.Progress()` | — |

### kernel/shared/public_registration.lua

131 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 2 | `copy(value,seen)` | — |
| 44 | `api.GetDelegatedCommands()` | — |
| 45 | `setState(value)` | — |
| 46 | `canonical()` | — |
| 50 | `wrap(fn)` | — |
| 56 | `guardedProperties(value,seen)` | — |
| 64 | `release()` | — |
| 75 | `api.Describe()` | — |
| 81 | `api.Dispose()` | — |
| 87 | `api.Install()` | — |

### kernel/shared/shutdown_sequence.lua

108 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 16 | `canonical()` | — |
| 20 | `fail(name,err)` | — |
| 21 | `attempt(name,fn)` | — |
| 27 | `drain()` | — |
| 55 | `stop(native)` | — |
| 62 | `api.Install()` | — |
| 80 | `api.Start()` | — |
| 92 | `api.Stop()` | — |
| 93 | `api.Poll()` | — |
| 94 | `api.Describe()` | — |
| 97 | `api.Progress()` | — |

### kernel/shared/state_input_registration.lua

122 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 2 | `copy(value, wrap, seen)` | — |
| 28 | `setPhase(v)` | — |
| 29 | `canonical()` | — |
| 30 | `active()` | — |
| 31 | `guarded(fn)` | — |
| 32 | `check()` | — |
| 49 | `api.Describe()` | — |
| 50 | `api.Dispose()` | — |
| 79 | `api.Install()` | — |
| 92 | `handler(bagName,_,value)` | — |

### kernel/shared/subscription_registration.lua

66 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 2 | `leaseFor(handler,guard)` | — |
| 4 | `dispatch(...)` | — |
| 29 | `setPhase(value)` | — |
| 30 | `canonical()` | — |
| 31 | `active()` | — |
| 32 | `api.Describe()` | — |
| 35 | `api.Dispose()` | — |
| 44 | `api.Install()` | — |

### kernel/shared/weapons.lua

3 linhas na edição de referência.

### kernel/shared/world_state.lua

165 linhas na edição de referência.

O arquivo declara `playerDropped`, `pr_bridge:client:OnPlayerLoaded`, `onResourceStop`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `listen(name,handler)` | — |
| 7 | `listenNet(name,handler)` | — |
| 8 | `describeCallback(name,handler)` | — |
| 9 | `describeThread(handler)` | — |
| 23 | `copy(value)` | — |
| 27 | `equal(a,b)` | — |
| 34 | `finite(value)` | — |
| 36 | `State.peek(key)` | — |
| 40 | `State.get(key)` | — |
| 41 | `State.getRecord(key)` | — |
| 45 | `emit(key,record)` | — |
| 68 | `State.onChange(key,fn)` | — |
| 72 | `ready()` | — |
| 76 | `snapshot()` | — |
| 81 | `State.publish(key,value)` | — |
| 109 | `apply(packet)` | — |
| 134 | `State.refresh()` | — |
| 138 | `hydrate()` | — |
| 157 | `api.Initialize()` | — |

### kernel/support.lua

20 linhas na edição de referência.

O módulo importa `kernel.config.shared`, `kernel.config.client`, `kernel.config.server`, `kernel.modules.hooks`, `kernel.modules.logger`.

### server/afk/callbacks.lua

13 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/afk/service.lua

239 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 24 | `debug(level, message)` | — |
| 36 | `notify(source, data)` | — |
| 57 | `readJson(path, fallback)` | — |
| 61 | `writeJson(path, data)` | — |
| 65 | `boolValue(value, fallback)` | — |
| 73 | `normalizeSettings(settings)` | — |
| 86 | `canManage(source)` | — |
| 95 | `resetPlayer(source)` | — |
| 101 | `isPlayerLoggedIn(source)` | — |
| 105 | `isSamePosition(left, right)` | — |
| 111 | `formatWarning(seconds)` | — |
| 123 | `processPlayer(source)` | — |
| 172 | `Service.canManage(source)` | — |
| 176 | `Service.getSettings()` | — |
| 180 | `Service.load()` | — |
| 185 | `Service.save(source, settings)` | — |
| 206 | `Service.start()` | — |

### server/automedic/callbacks.lua

36 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/automedic/service.lua

494 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 14 | `clone(value)` | — |
| 21 | `boolValue(value, fallback)` | — |
| 28 | `finite(value)` | — |
| 32 | `position(value)` | — |
| 37 | `normalizeBed(bed)` | — |
| 53 | `normalizeSettings(settings)` | — |
| 82 | `readSettings()` | — |
| 88 | `writeSettings(settings)` | — |
| 92 | `canManage(source)` | — |
| 100 | `isPedDead(source)` | — |
| 109 | `isDead(source)` | — |
| 124 | `hasBleeding(value)` | — |
| 133 | `classify(source, requested)` | — |
| 148 | `deathAt(source)` | — |
| 160 | `publicStatus(source)` | — |
| 174 | `clearInventory(source)` | — |
| 184 | `chargeTreatment(source, amount)` | — |
| 207 | `refundTreatment(source, account, amount)` | — |
| 215 | `ensureMinimumReviveNeeds(source)` | — |
| 226 | `revive(source, hospital)` | — |
| 235 | `Service.canManage(source)` | — |
| 239 | `Service.getSettings()` | — |
| 243 | `Service.save(source, settings)` | — |
| 253 | `Service.saveBed(source, bed)` | — |
| 265 | `Service.deleteBed(source, id)` | — |
| 274 | `character(source)` | — |
| 280 | `Service.releaseHospital(source, token)` | — |
| 288 | `nearestBed(source)` | — |
| 309 | `Service.getStatus(source)` | — |
| 313 | `Service.reportDeath(source, info)` | — |
| 341 | `Service.requestTreatment(source, requestedCategory)` | — |
| 372 | `Service.completeTreatment(source, token, hospital)` | — |
| 416 | `Service.recoverHospital(source, token, reason)` | — |
| 433 | `Service.cancelTreatment(source, token)` | — |
| 442 | `Service.start()` | — |
| 481 | `clearCharacter(playerSource)` | — |

### server/billboards/callbacks.lua

29 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/billboards/service.lua

356 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `debug(level, message)` | — |
| 20 | `notify(source, data)` | — |
| 32 | `canManage(source)` | — |
| 41 | `clone(value)` | — |
| 45 | `trim(value)` | — |
| 53 | `boolValue(value, fallback)` | — |
| 61 | `numberValue(value, fallback)` | — |
| 65 | `vectorValue(value)` | — |
| 74 | `normalizeGroup(group)` | — |
| 82 | `normalizeBillboard(billboard)` | — |
| 104 | `normalizeState(state)` | — |
| 144 | `readState()` | — |
| 158 | `writeState(state)` | — |
| 163 | `findById(list, id)` | — |
| 170 | `countBillboards(groupId)` | — |
| 181 | `publish()` | — |
| 190 | `Service.getAll()` | — |
| 210 | `Service.load()` | — |
| 216 | `Service.save(draft)` | — |
| 225 | `Service.createGroup(source, name)` | — |
| 247 | `Service.renameGroup(source, groupId, name)` | — |
| 265 | `Service.deleteGroup(source, groupId)` | — |
| 281 | `Service.createBillboard(source, billboard)` | — |
| 300 | `Service.updateBillboard(source, billboardId, changes)` | — |
| 327 | `Service.deleteBillboard(source, billboardId)` | — |
| 342 | `Service.start()` | — |

### server/callback_security.lua

176 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `ForgeCore.isPlayerAceAllowed(source, permission)` | — |
| 27 | `markAdmin(callbacks)` | — |
| 33 | `markSelected(callbacks, keys)` | — |
| 90 | `canManage(source)` | — |
| 98 | `payloadSize(...)` | — |
| 104 | `consume(source, name, limit, window)` | — |
| 118 | `deny(source, name, reason)` | — |
| 123 | `Security.register(name, handler, options)` | — |
| 165 | `Security.getRegistrations()` | — |

### server/character_slots/callbacks.lua

49 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/character_slots/service.lua

283 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

O arquivo declara `GetCharacterPreviews`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `finiteNumber(value)` | — |
| 13 | `animationCatalog()` | — |
| 21 | `normalizePreview(data)` | — |
| 30 | `publishPreviews()` | — |
| 46 | `savePreviews(draft)` | — |
| 54 | `loadPreviews()` | — |
| 67 | `notify(source, description, kind)` | — |
| 77 | `qbxExport(name, ...)` | — |
| 91 | `ensureItem()` | — |
| 118 | `useItem(source, itemData)` | — |
| 152 | `Service.getSettings()` | — |
| 158 | `Service.getPreviews()` | — |
| 169 | `Service.savePreview(index, data)` | — |
| 185 | `Service.deletePreview(index)` | — |
| 193 | `Service.saveSettings(settings)` | — |
| 197 | `Service.getPlayer(target)` | — |
| 224 | `Service.setPlayerSlot(target, slot, unlocked)` | — |
| 230 | `Service.getOwnCharacters(source)` | — |
| 244 | `Service.logout(source)` | — |
| 262 | `Service.start()` | — |

### server/compat.lua

70 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

O arquivo declara `CompatCreateJob`, `CompatRefreshJobs`, `CompatRefreshJob`, `CompatAddItems`, `CompatRefreshItems`, `CompatIsPaycheckEnabled`, `CompatTogglePaycheck`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `trusted()` | — |
| 8 | `player(source)` | — |

### server/config_delivery.lua

10 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/database_backup/callbacks.lua

7 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/database_backup/service.lua

170 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 15 | `debug(level, message)` | — |
| 27 | `canManage(source)` | — |
| 38 | `saveHistory(draft)` | — |
| 42 | `addHistory(entry)` | — |
| 59 | `normalizeHistory(value)` | — |
| 74 | `Service.canManage(source)` | — |
| 78 | `Service.start()` | — |
| 89 | `Service.getHistory(source)` | — |
| 99 | `Service.create(source, mode)` | — |

### server/density/callbacks.lua

10 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/density/service.lua

246 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `debug(level, message)` | — |
| 23 | `notify(source, data)` | — |
| 35 | `canManage(source)` | — |
| 44 | `clone(value, seen)` | — |
| 60 | `mergeDefaults(defaults, value)` | — |
| 75 | `boolValue(value, fallback)` | — |
| 83 | `densityValue(value)` | — |
| 90 | `budgetValue(value)` | — |
| 97 | `normalizeList(list)` | — |
| 110 | `normalizeAreas(areas)` | — |
| 133 | `normalizeSettings(settings)` | — |
| 162 | `readJson(path, fallback)` | — |
| 166 | `writeJson(path, data)` | — |
| 170 | `updateBlockedModels()` | — |
| 181 | `publish()` | — |
| 186 | `Service.canManage(source)` | — |
| 190 | `Service.getSettings()` | — |
| 194 | `Service.load()` | — |
| 201 | `Service.save(source, settings)` | — |
| 220 | `Service.start()` | — |

### server/farms/callbacks.lua

45 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/farms/service.lua

606 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `debug(level, message)` | — |
| 19 | `notify(source, data)` | — |
| 31 | `trim(value)` | — |
| 37 | `clone(value)` | — |
| 41 | `boolValue(value, fallback)` | — |
| 49 | `numberValue(value, fallback)` | — |
| 53 | `normalizeId(value, fallback)` | — |
| 60 | `vectorValue(value)` | — |
| 69 | `canManage(source)` | — |
| 75 | `gradeLevel(group)` | — |
| 81 | `canUseFarm(source, farm)` | — |
| 95 | `itemExists(name)` | — |
| 104 | `itemLabel(name)` | — |
| 112 | `addItem(source, name, count, metadata)` | — |
| 124 | `hasTool(source, required)` | — |
| 148 | `consumeTool(source, required)` | — |
| 170 | `normalizeAnimation(animation)` | — |
| 184 | `normalizeExtra(extra, index)` | — |
| 194 | `normalizeFarmItem(item, index)` | — |
| 239 | `normalizeFarm(farm)` | — |
| 264 | `normalizeState(state)` | — |
| 291 | `playerCitizenId(source)` | — |
| 302 | `usageKey(source, farmId, item)` | — |
| 308 | `activeRouteKey(source, farmId, itemId)` | — |
| 312 | `currentDay()` | — |
| 316 | `checkUsageLimit(source, farmId, item)` | — |
| 337 | `registerUsage(source, farmId, item, draft)` | — |
| 348 | `readState()` | — |
| 356 | `writeState(state, frequent)` | — |
| 361 | `findFarm(farmId, state)` | — |
| 368 | `findItem(farm, itemId)` | — |
| 375 | `publish()` | — |
| 379 | `Service.getAll()` | — |
| 387 | `Service.getGroups(source, groupType)` | — |
| 398 | `Service.getItems(source)` | — |
| 433 | `Service.getVehicles(source)` | — |
| 466 | `Service.load()` | — |
| 472 | `Service.save(draft)` | — |
| 481 | `Service.saveSettings(source, settings)` | — |
| 489 | `Service.createFarm(source, farm)` | — |
| 501 | `Service.updateFarm(source, farmId, farm)` | — |
| 514 | `Service.deleteFarm(source, farmId)` | — |
| 525 | `Service.startRoute(source, farmId, itemId)` | — |
| 553 | `Service.finishRoute(source, farmId, itemId)` | — |
| 558 | `Service.collect(source, farmId, itemId)` | — |
| 585 | `Service.start()` | — |

### server/inventory/callbacks.lua

54 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/inventory/consumables.lua

150 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

O arquivo declara `SetHunger`, `AddHunger`, `SetThirst`, `AddThirst`, `setHunger`, `addHunger`, `setThirst`, `addThirst`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `clamp(value, minimum, maximum)` | — |
| 10 | `randomRange(range)` | — |
| 18 | `applyVitals(source, interaction)` | — |
| 38 | `itemUse(source, itemData)` | — |
| 78 | `Service.refreshItem(name)` | — |
| 88 | `Service.refreshAll()` | — |
| 93 | `setStatus(source, key, value)` | — |
| 100 | `addStatus(source, key, value)` | — |
| 133 | `registerSpecial(name, advanced)` | — |

### server/inventory/service.lua

1035 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

O arquivo declara `CanUseInventoryItem`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 15 | `notify(source, data)` | — |
| 27 | `canManage(source)` | — |
| 39 | `clone(value, seen)` | — |
| 55 | `decodeJson(path, fallback)` | — |
| 59 | `saveJson(path, data)` | — |
| 63 | `bumpRevision()` | — |
| 67 | `trim(value)` | — |
| 71 | `normalizeItemName(name)` | — |
| 76 | `normalizeOxName(name)` | — |
| 80 | `normalizeAccessList(list)` | — |
| 101 | `normalizeVipAccess(values)` | — |
| 115 | `normalizeAccess(access)` | — |
| 156 | `playerData(source)` | — |
| 165 | `hasGroup(source, groupType, groupName, grade)` | — |
| 194 | `checkAccess(source, entry)` | — |
| 224 | `normalizeFileName(name)` | — |
| 230 | `isUrl(value)` | — |
| 235 | `extensionFromUrl(url)` | — |
| 245 | `listMap(map)` | — |
| 263 | `syncItem(name, item)` | — |
| 281 | `syncAllItems()` | — |
| 287 | `syncInventoryEntry(group, name, entry)` | — |
| 317 | `syncAllWeaponInventory()` | — |
| 327 | `clamp(value, minimum, maximum)` | — |
| 332 | `normalizeRange(value)` | — |
| 340 | `normalizeVector(value)` | — |
| 349 | `getGrantDefinition(kind, name)` | — |
| 381 | `Service.getGiveCatalog(source)` | — |
| 392 | `append(kind, entries)` | — |
| 422 | `Service.give(source, target, kind, name, count)` | — |
| 473 | `normalizeProps(props)` | — |
| 492 | `normalizeInteraction(value)` | — |
| 541 | `legacyInteraction(data)` | — |
| 570 | `normalizeItem(data, fallbackName)` | — |
| 626 | `normalizeInventoryEntry(data, fallbackName, defaults)` | — |
| 645 | `loadInventoryFile()` | — |
| 655 | `saveInventoryFile(draft)` | — |
| 659 | `Service.canManage(source)` | — |
| 663 | `Service.getItem(name)` | — |
| 667 | `migrateLegacyInteractions()` | — |
| 679 | `Service.reload()` | — |
| 694 | `Service.saveItems(draft)` | — |
| 698 | `Service.getPayload()` | — |
| 707 | `Service.canUseItem(source, itemName)` | — |
| 733 | `Service.upsertItem(source, itemData)` | — |
| 756 | `Service.addCompatibilityItems(items)` | — |
| 788 | `Service.deleteItem(source, name)` | — |
| 806 | `Service.setItemActive(source, name, active)` | — |
| 825 | `upsertInventoryEntry(source, group, defaults, data)` | — |
| 844 | `deleteInventoryEntry(source, group, name)` | — |
| 863 | `setInventoryEntryActive(source, group, name, active)` | — |
| 883 | `Service.upsertAmmo(source, data)` | — |
| 887 | `Service.deleteAmmo(source, name)` | — |
| 891 | `Service.setAmmoActive(source, name, active)` | — |
| 895 | `Service.upsertComponent(source, data)` | — |
| 899 | `Service.deleteComponent(source, name)` | — |
| 903 | `Service.setComponentActive(source, name, active)` | — |
| 907 | `parseSnippet(snippet)` | — |
| 925 | `T(key)` | — |
| 926 | `vec3(x, y, z)` | — |
| 927 | `vector3(x, y, z)` | — |
| 939 | `Service.parseDefinition(source, kind, snippet)` | — |

### server/job/business.lua

869 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `logBusiness(level, message)` | — |
| 27 | `boolValue(value)` | — |
| 34 | `normalizeId(value)` | — |
| 41 | `clone(value)` | — |
| 45 | `getGroup(groupType, groupName)` | — |
| 50 | `gradeLevel(groupData)` | — |
| 56 | `playerGroup(playerData, groupType)` | — |
| 61 | `getGradeData(group, level)` | — |
| 66 | `hasActiveGroup(source, groupType, groupName, minGrade)` | — |
| 82 | `canManageGroup(source, groupType, group)` | — |
| 92 | `canBossGroup(source, groupType, group)` | — |
| 102 | `coordsVector(coords)` | — |
| 109 | `getStation(group, stationId)` | — |
| 120 | `getPointFromList(list, pointId, onlyShop)` | — |
| 130 | `getScopedPoint(group, stationId, key, pointId, onlyShop)` | — |
| 138 | `shopId(groupType, groupName, stationId, point, forcedAccessMode)` | — |
| 144 | `itemName(item)` | — |
| 148 | `itemLabel(name)` | — |
| 162 | `shopStockCount(shop, item)` | — |
| 167 | `buildShopInventory(shop)` | — |
| 187 | `addSocietyRevenue(accountName, amount, accountLabel)` | — |
| 236 | `handleShopPurchase(success, payload)` | — |
| 288 | `validateShopOpen(payload)` | — |
| 308 | `registerOpenShopHook()` | — |
| 319 | `registerPurchaseHook()` | — |
| 334 | `registerShop(group, station, shop, accessMode)` | — |
| 364 | `Business.registerAll()` | — |
| 402 | `Business.openShop(source, groupType, groupName, stationId, pointId)` | — |
| 429 | `Business.getSupplyItems(source, groupType, groupName, stationId, pointId)` | — |
| 468 | `findShopItem(shop, name)` | — |
| 474 | `Business.supplyShop(source, groupType, groupName, stationId, pointId, selectedItem, amount, price)` | — |
| 522 | `Business.getRegisterBalance(source, groupType, groupName, stationId, pointId)` | — |
| 535 | `validateRegisterAccess(source, register, password)` | — |
| 543 | `Business.registerAction(source, groupType, groupName, stationId, pointId, action, amount, password)` | — |
| 583 | `Business.robRegister(source, groupType, groupName, stationId, pointId, amount)` | — |
| 635 | `Business.sendAlarm(source, groupType, groupName, stationId, pointId)` | — |
| 658 | `playerIdentity(source)` | — |
| 678 | `Business.submitApplication(source, groupType, groupName, stationId, pointId, answers)` | — |
| 727 | `Business.getApplications(source, groupType, groupName, stationId, pointId)` | — |
| 749 | `Business.reviewApplication(source, groupType, groupName, stationId, pointId, submissionId, status)` | — |
| 779 | `playerNameByCitizenid(citizenid)` | — |
| 787 | `Business.getEmployees(source, groupType, groupName)` | — |
| 822 | `Business.hirePlayer(source, groupType, groupName, citizenid, grade, groupOverride)` | — |
| 845 | `Business.fireEmployee(source, groupType, groupName, citizenid)` | — |
| 861 | `Business.setEmployeeGrade(source, groupType, groupName, citizenid, grade)` | — |

### server/job/callbacks.lua

126 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/job/commands.lua

132 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `registerCommand(commandName, properties, callback)` | — |
| 15 | `openMenu(source)` | — |
| 29 | `notify(source, data)` | — |
| 48 | `buildTestMeiGrades(count)` | — |
| 64 | `parseTestMeiArgs(source, args)` | — |
| 82 | `testMei(source, args)` | — |
| 112 | `canAccess(source)` | — |
| 127 | `canAccess(source)` | — |

### server/job/payments.lua

476 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `debug(level, message)` | — |
| 21 | `notify(source, data)` | — |
| 32 | `boolValue(value, fallback)` | — |
| 40 | `clampInterval(value)` | — |
| 50 | `clampPercent(value, fallback)` | — |
| 60 | `normalizeAccount(value)` | — |
| 70 | `normalizeSocietyAccount(value)` | — |
| 79 | `defaultSettings()` | — |
| 98 | `normalizeSettings(raw)` | — |
| 124 | `qbxReady()` | — |
| 129 | `getPlayers()` | — |
| 142 | `getJob(jobName)` | — |
| 154 | `getGradeData(jobData, level)` | — |
| 160 | `isMeiJob(jobData)` | — |
| 166 | `getSocietyBalance(accountName)` | — |
| 178 | `removeSocietyMoney(accountName, payment)` | — |
| 185 | `addSocietyMoney(accountName, amount, reason)` | — |
| 193 | `payPlayer(player, settings)` | — |
| 269 | `payVipSalary(player, settings)` | — |
| 290 | `Payments.getSettings()` | — |
| 306 | `Payments.load()` | — |
| 319 | `Payments.save(settings)` | — |
| 331 | `Payments.processAll(reason)` | — |
| 359 | `Payments.force(source)` | — |
| 374 | `Payments.update(source, settings)` | — |
| 391 | `Payments.updateMei(source, settings)` | — |
| 411 | `Payments.chargeMeiOpening(player, settings)` | — |
| 434 | `Payments.refundMeiOpening(player, settings)` | — |
| 451 | `Payments.start()` | — |

### server/job/points.lua

273 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `normalizeId(value)` | — |
| 18 | `coordsVector(coords)` | — |
| 25 | `stashId(groupType, groupName, pointId)` | — |
| 34 | `getGroups()` | — |
| 52 | `getPoint(groupType, groupName, pointId)` | — |
| 68 | `pointEnabled(point)` | — |
| 72 | `stashEnabled(point)` | — |
| 76 | `dutyEnabled(point)` | — |
| 80 | `playerGroup(playerData, groupType)` | — |
| 85 | `gradeLevel(groupData)` | — |
| 94 | `hasGroupAccess(source, groupType, groupName, minGrade)` | — |
| 108 | `hasRequiredItem(source, item, amount)` | — |
| 119 | `sendWebhook(webhook, embed)` | — |
| 130 | `itemInfo(slot)` | — |
| 138 | `registerWebhookHook()` | — |
| 188 | `Points.registerAll()` | — |
| 232 | `Points.openStash(source, groupType, groupName, pointId, password)` | — |
| 256 | `Points.toggleDuty(source, groupName, pointId)` | — |

### server/job/qbx_sync.lua

160 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `debug(level, message)` | — |
| 20 | `qbxReady()` | — |
| 24 | `qbxCall(method, ...)` | — |
| 53 | `cloneGrade(grade)` | — |
| 63 | `qbxGrades(grades)` | — |
| 84 | `buildJobPayload(jobs)` | — |
| 100 | `buildGangPayload(gangs)` | — |
| 113 | `removeMissing(previous, current, protected, method)` | — |
| 121 | `Sync.syncAll()` | — |

### server/job/registry.lua

203 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `trim(value)` | — |
| 13 | `normalizeName(value)` | — |
| 19 | `tableHasValues(value)` | — |
| 23 | `clone(value, seen)` | — |
| 39 | `normalizeGrades(grades, groupType)` | — |
| 69 | `normalizeGroup(rawGroup, forcedType, fallbackName)` | — |
| 104 | `mapGroups(groups, forcedType)` | — |
| 124 | `listGroups(groups)` | — |
| 138 | `Registry.setAll(jobs, gangs)` | — |
| 144 | `Registry.normalizeGroup(group, forcedType)` | — |
| 148 | `Registry.upsert(group, forcedType, state)` | — |
| 160 | `Registry.remove(groupType, name, state)` | — |
| 173 | `Registry.exists(groupType, name)` | — |
| 178 | `Registry.get(groupType, name)` | — |
| 183 | `Registry.getJobs()` | — |
| 187 | `Registry.getGangs()` | — |
| 191 | `Registry.list(groupType)` | — |
| 195 | `Registry.payload()` | — |

### server/job/service.lua

500 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `fallbackValidGrade(grades, requested)` | — |
| 25 | `reconcilePersistedGroups()` | — |
| 82 | `debug(level, message)` | — |
| 94 | `notify(source, data)` | — |
| 108 | `groupHasDutyPoint(group)` | — |
| 122 | `applyDutyDefaultRules(state)` | — |
| 136 | `forceOnlineJobOffDuty(jobName)` | — |
| 148 | `forceSourceOffDutyForDutyJob(source)` | — |
| 161 | `Service.canManage(source)` | — |
| 182 | `Service.getPayload()` | — |
| 192 | `Service.broadcast(target)` | — |
| 196 | `Service.sendTo(source)` | — |
| 200 | `Service.save(draft)` | — |
| 216 | `Service.reload()` | — |
| 237 | `Service.saveAndSync(draft)` | — |
| 254 | `Service.upsert(source, groupData, forcedType)` | — |
| 291 | `Service.delete(source, groupType, name)` | — |
| 332 | `normalizeMeiCode(label)` | — |
| 348 | `getQbxPlayer(source)` | — |
| 358 | `ensureSocietyAccount(accountName, accountLabel)` | — |
| 379 | `highestGrade(grades)` | — |
| 392 | `setPlayerMeiJob(source, jobName, grades)` | — |
| 400 | `Service.createMei(source, data)` | — |
| 420 | `recordMeiIncident(reason)` | — |
| 475 | `Service.start()` | — |

### server/job/storage.lua

62 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `debug(level, message)` | — |
| 18 | `readJson(path, fallback)` | — |
| 22 | `countTable(data)` | — |
| 32 | `writeJson(path, data)` | — |
| 36 | `Storage.load()` | — |
| 49 | `Storage.save(jobs, gangs)` | — |
| 54 | `Storage.loadPayments()` | — |
| 58 | `Storage.savePayments(settings)` | — |

### server/main.lua

125 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/menu.lua

33 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

O arquivo declara `CanManageServerSettings`, `OpenMeiCreator`, `OpenMEICreator`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `ForgeCore.ServerMenu.open(source)` | — |
| 20 | `ForgeCore.ServerMenu.openMeiCreator(source)` | — |

### server/multijob/callbacks.lua

35 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/multijob/service.lua

451 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `debug(level, message)` | — |
| 21 | `notify(source, data)` | — |
| 33 | `clone(value, seen)` | — |
| 49 | `readJson(path, fallback)` | — |
| 53 | `writeJson(path, data)` | — |
| 57 | `boolValue(value, fallback)` | — |
| 65 | `normalizeJobName(value)` | — |
| 73 | `normalizeStringList(list)` | — |
| 88 | `normalizeSettings(settings)` | — |
| 106 | `blockedMap(settings)` | — |
| 114 | `isBlocked(jobName)` | — |
| 118 | `player(source)` | — |
| 123 | `jobData(jobName)` | — |
| 138 | `gradeData(job, grade)` | — |
| 144 | `validGrade(job, requested)` | — |
| 160 | `currentJobEntry(source)` | — |
| 179 | `jobHasDutyPoint(jobName)` | — |
| 194 | `metadataJobs(source)` | — |
| 199 | `setMetadataJobs(source, jobs)` | — |
| 207 | `normalizeJobsList(list)` | — |
| 230 | `hasJob(source, jobName)` | — |
| 242 | `enrichJob(source, entry)` | — |
| 261 | `Service.canManage(source)` | — |
| 265 | `Service.getSettings()` | — |
| 269 | `Service.load()` | — |
| 274 | `Service.saveSettings(source, settings)` | — |
| 289 | `Service.getPlayerJobs(source)` | — |
| 320 | `Service.addJob(source, target, jobName, grade)` | — |
| 368 | `Service.removeJob(source, target, jobName, selfRemove)` | — |
| 408 | `Service.setActiveJob(source, jobName)` | — |
| 443 | `Service.start()` | — |

### server/npcs/callbacks.lua

29 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/npcs/commands.lua

58 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `registerCommand(commandName, properties, callback)` | — |
| 15 | `notify(source, description, notifyType)` | — |
| 43 | `canAccess(source)` | — |

### server/npcs/service.lua

406 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `debug(level, message)` | — |
| 20 | `notify(source, data)` | — |
| 32 | `canManage(source)` | — |
| 41 | `trim(value)` | — |
| 49 | `clone(value)` | — |
| 53 | `boolValue(value, fallback)` | — |
| 61 | `numberValue(value, fallback)` | — |
| 65 | `normalizeVector(value)` | — |
| 74 | `mergeTable(base, changes)` | — |
| 89 | `normalizeGroup(group)` | — |
| 98 | `normalizeAccess(access)` | — |
| 108 | `normalizeInteraction(interaction)` | — |
| 122 | `normalizeAnimation(animation)` | — |
| 131 | `normalizeNpc(npc)` | — |
| 151 | `readState()` | — |
| 165 | `writeState(state)` | — |
| 170 | `findById(list, id)` | — |
| 177 | `countNpcs(groupId)` | — |
| 188 | `normalizeState(state)` | — |
| 227 | `publish()` | — |
| 236 | `Service.canManage(source)` | — |
| 240 | `Service.getAll()` | — |
| 260 | `Service.load()` | — |
| 266 | `Service.save(draft)` | — |
| 275 | `Service.createGroup(source, data)` | — |
| 299 | `Service.renameGroup(source, groupId, data)` | — |
| 320 | `Service.deleteGroup(source, groupId)` | — |
| 336 | `Service.createNpc(source, data)` | — |
| 355 | `Service.updateNpc(source, npcId, changes)` | — |
| 377 | `Service.deleteNpc(source, npcId)` | — |
| 392 | `Service.start()` | — |

### server/objects/callbacks.lua

29 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/objects/commands.lua

58 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `registerCommand(commandName, properties, callback)` | — |
| 15 | `notify(source, description, notifyType)` | — |
| 43 | `canAccess(source)` | — |

### server/objects/service.lua

344 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `debug(level, message)` | — |
| 20 | `notify(source, data)` | — |
| 32 | `canManage(source)` | — |
| 41 | `clone(value)` | — |
| 45 | `trim(value)` | — |
| 53 | `boolValue(value, fallback)` | — |
| 61 | `numberValue(value, fallback)` | — |
| 65 | `normalizeVector(value)` | — |
| 74 | `normalizeScene(scene)` | — |
| 82 | `normalizeObject(object)` | — |
| 96 | `normalizeState(state)` | — |
| 136 | `readState()` | — |
| 150 | `writeState(state)` | — |
| 155 | `findById(list, id)` | — |
| 162 | `countObjects(sceneId)` | — |
| 173 | `publish()` | — |
| 182 | `Service.canManage(source)` | — |
| 186 | `Service.getAll()` | — |
| 206 | `Service.load()` | — |
| 212 | `Service.save(draft)` | — |
| 221 | `Service.createScene(source, name)` | — |
| 243 | `Service.renameScene(source, sceneId, name)` | — |
| 261 | `Service.deleteScene(source, sceneId)` | — |
| 277 | `Service.createObject(source, object)` | — |
| 296 | `Service.updateObject(source, objectId, changes)` | — |
| 315 | `Service.deleteObject(source, objectId)` | — |
| 330 | `Service.start()` | — |

### server/password/callbacks.lua

13 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/password/service.lua

210 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 9 | `debug(level, message)` | — |
| 21 | `notify(source, data)` | — |
| 33 | `readJson(path, fallback)` | — |
| 37 | `writeJson(path, data)` | — |
| 41 | `boolValue(value, fallback)` | — |
| 49 | `normalizeSettings(settings)` | — |
| 63 | `canManage(source)` | — |
| 72 | `escapeCardText(value)` | — |
| 81 | `buildPasswordCard()` | — |
| 127 | `Service.canManage(source)` | — |
| 131 | `Service.getSettings()` | — |
| 135 | `Service.getSafeSettings()` | — |
| 149 | `Service.load()` | — |
| 154 | `Service.save(source, settings)` | — |
| 178 | `Service.start()` | — |

### server/player/callbacks.lua

95 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `valueOrNone(value)` | — |
| 8 | `splitBirthdate(value)` | — |
| 24 | `formatBirthdate(value)` | — |
| 31 | `calculateAge(value)` | — |
| 46 | `groupLabel(group)` | — |
| 60 | `roleLabel(role)` | — |

### server/player/management.lua

50 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `canManage(source)` | — |
| 4 | `qbx(source)` | — |
| 5 | `group(group)` | — |
| 9 | `name(data)` | — |
| 10 | `whitelistMap(source)` | — |
| 13 | `Service.list(source)` | — |
| 19 | `Service.details(source,target)` | — |
| 26 | `Service.whitelist(source,target,enabled)` | — |
| 34 | `Service.details(source, target)` | — |

### server/player/management_callbacks.lua

5 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/player/prison.lua

34 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `service.status(src)` | — |
| 9 | `service.canChangeJobs(src)` | — |
| 19 | `service.setSentence(actor, target, sentence)` | — |
| 27 | `service.release(actor, target)` | — |

### server/plugins.lua

437 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 255 | `registerPlugin(item)` | — |
| 301 | `registerAllPlugins()` | — |
| 309 | `unregisterAllPlugins()` | — |
| 324 | `loadModule(source, module)` | — |
| 367 | `runAction(source, module, action, payload)` | — |

### server/posture.lua

103 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

O arquivo declara `GetCachedPlayerPosture`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `key(src)` | — |
| 7 | `binding(src)` | — |
| 8 | `nearby(a,b)` | — |
| 15 | `deliver(src,record)` | — |
| 24 | `store(src,character,data)` | — |
| 30 | `reset(src)` | — |
| 36 | `empty(visible)` | — |

### server/skill/callbacks.lua

29 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/skill/commands.lua

35 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `registerCommand(commandName, properties, callback)` | — |
| 15 | `openSkillsMenu(source)` | — |
| 30 | `canAccess(source)` | — |

### server/skill/registry.lua

289 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 10 | `trim(value)` | — |
| 14 | `normalizeName(value)` | — |
| 20 | `clone(value, seen)` | — |
| 36 | `normalizeLevels(levels)` | — |
| 59 | `normalizeSettings(settings)` | — |
| 74 | `normalizeSkill(rawSkill, fallbackName)` | — |
| 103 | `normalizeReputation(rawRep, fallbackName)` | — |
| 131 | `mapSkills(skills)` | — |
| 144 | `mapReputations(reputations)` | — |
| 157 | `listItems(items)` | — |
| 171 | `Registry.setAll(data)` | — |
| 180 | `Registry.export()` | — |
| 188 | `Registry.payload()` | — |
| 197 | `Registry.upsertSkill(skill, state)` | — |
| 213 | `Registry.upsertReputation(reputation, state)` | — |
| 229 | `Registry.removeSkill(name, state)` | — |
| 244 | `Registry.removeReputation(name, state)` | — |
| 255 | `Registry.getSkill(name)` | — |
| 259 | `Registry.getReputation(name)` | — |
| 263 | `Registry.getDefinition(name)` | — |
| 268 | `Registry.getLinkedReputations(skillName)` | — |
| 281 | `Registry.getLevels(definition)` | — |

### server/skill/service.lua

615 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

O arquivo declara `updateSkill`, `fetchSkills`, `getCurrentSkill`, `getCurrentLevel`, `getSkillInfo`, `getSkillDefinitions`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `debug(level, message)` | — |
| 23 | `notify(source, data)` | — |
| 35 | `canManage(source)` | — |
| 44 | `qbxReady()` | — |
| 49 | `getQbxPlayer(source)` | — |
| 59 | `getCitizenid(source)` | — |
| 64 | `decodeValues(value)` | — |
| 74 | `valueFromData(data, key)` | — |
| 83 | `database()` | — |
| 91 | `normalizePlayerValues(data)` | — |
| 106 | `encodeValues(values)` | — |
| 110 | `ensureSkillsColumn()` | — |
| 133 | `loadPlayerValues(source)` | — |
| 175 | `savePlayerValues(citizenid, values)` | — |
| 191 | `getEffectiveXp(values, name)` | — |
| 208 | `getLevelData(definition, xp)` | — |
| 234 | `buildEntry(definition, values, entryType)` | — |
| 251 | `buildPlayerPayload(values)` | — |
| 272 | `Service.canManage(source)` | — |
| 276 | `Service.getPayload()` | — |
| 280 | `Service.save(draft)` | — |
| 297 | `Service.reload()` | — |
| 302 | `Service.upsertSkill(source, skill)` | — |
| 318 | `Service.deleteSkill(source, name)` | — |
| 334 | `Service.upsertReputation(source, reputation)` | — |
| 350 | `Service.deleteReputation(source, name)` | — |
| 366 | `Service.fetchPlayer(source)` | — |
| 373 | `Service.addXp(source, name, amount, context)` | — |
| 409 | `Service.getCurrentSkill(source, name)` | — |
| 416 | `Service.getCurrentLevel(source, name)` | — |
| 426 | `Service.getSkillInfo(name)` | — |
| 430 | `Service.start()` | — |
| 473 | `clientRule(name)` | — |
| 482 | `syncSession(src, definitions)` | — |
| 494 | `Service.forward(src, definition, delta, context)` | — |
| 517 | `Service.forwardChange(src, definition, delta, context)` | — |
| 531 | `accept(src, packet)` | — |
| 554 | `Service.flush(src, citizenid)` | — |

### server/skill/storage.lua

12 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `Storage.load()` | — |
| 8 | `Storage.save(data)` | — |

### server/spotlights/callbacks.lua

29 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/spotlights/service.lua

379 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `debug(level, message)` | — |
| 20 | `notify(source, data)` | — |
| 32 | `canManage(source)` | — |
| 41 | `clone(value)` | — |
| 45 | `trim(value)` | — |
| 53 | `boolValue(value, fallback)` | — |
| 61 | `numberValue(value, fallback)` | — |
| 65 | `vectorValue(value)` | — |
| 74 | `colorValue(value)` | — |
| 78 | `normalizeGroup(group)` | — |
| 86 | `normalizeLight(light)` | — |
| 104 | `normalizeState(state)` | — |
| 143 | `readState()` | — |
| 157 | `writeState(state)` | — |
| 162 | `findById(list, id)` | — |
| 169 | `countLights(groupId)` | — |
| 180 | `publish()` | — |
| 189 | `Service.canManage(source)` | — |
| 193 | `Service.getAll()` | — |
| 212 | `Service.load()` | — |
| 218 | `Service.save(draft)` | — |
| 230 | `Service.createGroup(source, name)` | — |
| 252 | `Service.renameGroup(source, groupId, name)` | — |
| 270 | `Service.deleteGroup(source, groupId)` | — |
| 286 | `Service.createLight(source, light)` | — |
| 304 | `Service.updateLight(source, lightId, changes)` | — |
| 350 | `Service.deleteLight(source, lightId)` | — |
| 365 | `Service.start()` | — |

### server/staff/callbacks.lua

24 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/staff/commands.lua

141 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `registerCommand(commandName, properties, callback)` | — |
| 15 | `notify(source, description, notifyType)` | — |
| 32 | `openStaffMenu(source)` | — |
| 44 | `canAccess(source)` | — |
| 58 | `canAccess(source)` | — |

### server/staff/service.lua

922 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 81 | `debug(level, message)` | — |
| 93 | `notify(source, data)` | — |
| 111 | `isAceAllowedResult(value)` | — |
| 115 | `isPlayerAceAllowedCompat(source, permission)` | — |
| 136 | `canManage(source)` | — |
| 151 | `roleKey(role)` | — |
| 160 | `normalizeRole(role)` | — |
| 167 | `roleLabel(role)` | — |
| 177 | `getFullName(playerData)` | — |
| 186 | `getQbxPlayer(source)` | — |
| 194 | `getOnlineByCitizenid(citizenid)` | — |
| 202 | `getOfflineByCitizenid(citizenid)` | — |
| 210 | `saveOffline(player)` | — |
| 220 | `sourcePrincipals(source)` | — |
| 222 | `push(value)` | — |
| 244 | `roleGrants(role)` | — |
| 258 | `executeAccessCommand(action, principal, value, aceType)` | — |
| 273 | `permissionPrincipal(permission)` | — |
| 281 | `permissionParent(permission)` | — |
| 286 | `ensurePermissionParent(permission)` | — |
| 297 | `grantPermission(principal, permission)` | — |
| 301 | `revokePermission(principal, permission)` | — |
| 305 | `hasPermission(source, permission)` | — |
| 309 | `applyRoleAccess(source, role)` | — |
| 332 | `removeRoleAccess(source, role)` | — |
| 355 | `shouldOptin(role)` | — |
| 360 | `setOnlineOptin(player, enabled)` | — |
| 368 | `setOfflineOptin(player, enabled)` | — |
| 375 | `isConfiguredAdmin(source)` | — |
| 385 | `applyGlobalGroupAces()` | — |
| 393 | `getStoredRole(player)` | — |
| 400 | `setOnlineRole(player, role)` | — |
| 413 | `setOfflineRole(player, role)` | — |
| 420 | `playerEntry(player, citizenid, offline)` | — |
| 437 | `fetchCitizenids()` | — |
| 444 | `Service.canManage(source)` | — |
| 448 | `Service.forceApply(source, role)` | — |
| 459 | `Service.permissionStatus(source)` | — |
| 490 | `Service.list()` | — |
| 522 | `Service.getPlayers(sources)` | — |
| 541 | `Service.add(source, data)` | — |
| 574 | `Service.remove(source, data)` | — |
| 607 | `Service.applyPlayer(source)` | — |
| 625 | `Service.start()` | — |
| 643 | `normalizePermission(value)` | — |
| 654 | `normalizePermissions(raw)` | — |
| 656 | `push(value)` | — |
| 674 | `permissionMetadata(permissions)` | — |
| 678 | `storedPermissionValue(player)` | — |
| 683 | `storedPermissions(player)` | — |
| 688 | `catalogFallback()` | — |
| 690 | `push(entry)` | — |
| 708 | `Service.getPermissionCatalog()` | — |
| 721 | `catalogMap()` | — |
| 727 | `validatedPermissions(raw)` | — |
| 735 | `permissionLabels(permissions)` | — |
| 743 | `addPermissionAccess(source, permission)` | — |
| 747 | `removePermissionAccess(source, permission)` | — |
| 751 | `refreshPermissionEvents(source)` | — |
| 756 | `applyPermissionSet(source, permissions)` | — |
| 772 | `removePermissionSet(source, permissions)` | — |
| 780 | `setOnlinePermissions(player, permissions)` | — |
| 798 | `setOfflinePermissions(player, permissions)` | — |
| 809 | `Service.getPlayerPermissions(playerOrSource)` | — |
| 814 | `Service.permissionDiagnostics(source)` | — |
| 847 | `Service.add(source, data)` | — |
| 874 | `Service.remove(source, data)` | — |
| 895 | `Service.applyPlayer(source)` | — |
| 913 | `playerEntry(player, citizenid, offline)` | — |

### server/starterpack/callbacks.lua

49 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/starterpack/commands.lua

60 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

O arquivo declara `teststartpack`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `registerCommand(commandName, properties, callback)` | — |
| 15 | `notify(source, description, notifyType)` | — |
| 41 | `canAccess(source)` | — |

### server/starterpack/service.lua

689 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `logStarter(level, message)` | — |
| 27 | `notify(source, data)` | — |
| 39 | `clone(value)` | — |
| 43 | `trim(value)` | — |
| 48 | `boolValue(value, fallback)` | — |
| 56 | `numberValue(value, fallback)` | — |
| 60 | `normalizeId(value)` | — |
| 67 | `readJson(path, fallback)` | — |
| 71 | `writeJson(path, data, frequent)` | — |
| 75 | `canManage(source)` | — |
| 84 | `playerData(source)` | — |
| 93 | `citizenId(source)` | — |
| 98 | `playerName(source)` | — |
| 105 | `itemExists(name)` | — |
| 113 | `itemLabel(name)` | — |
| 130 | `canCarry(source, name, count, metadata)` | — |
| 144 | `addItem(source, name, count, metadata)` | — |
| 156 | `normalizeCoords(value)` | — |
| 165 | `normalizeSettings(settings)` | — |
| 176 | `normalizeItem(item)` | — |
| 194 | `normalizeReward(reward, index)` | — |
| 214 | `normalizeStop(stop)` | — |
| 279 | `normalizePrologue(prologue)` | — |
| 314 | `normalizeState(state)` | — |
| 332 | `claimedCount(claimed)` | — |
| 340 | `publicPayload()` | — |
| 349 | `saveState(draft, frequent)` | — |
| 359 | `recordIncident(source, operation, details)` | — |
| 366 | `undoGrants(source, granted)` | — |
| 377 | `grant(source, item, granted)` | — |
| 385 | `itemById(itemId, state)` | — |
| 394 | `stopById(stopId, state)` | — |
| 403 | `rewardById(stop, rewardId)` | — |
| 412 | `Service.getAll()` | — |
| 416 | `Service.canManage(source)` | — |
| 420 | `Service.load()` | — |
| 427 | `Service.saveSettings(source, settings)` | — |
| 438 | `Service.savePrologue(source, prologue)` | — |
| 449 | `Service.setItem(source, item)` | — |
| 469 | `Service.removeItem(source, itemId)` | — |
| 483 | `Service.setStop(source, stop)` | — |
| 502 | `Service.removeStop(source, stopId)` | — |
| 516 | `Service.claim(source, forced)` | — |
| 563 | `Service.giveToPlayer(source, targetSource)` | — |
| 572 | `Service.startPrologueTest(source, targetSource)` | — |
| 582 | `Service.grantReward(source, stopId, rewardId)` | — |
| 622 | `Service.completePrologue(source)` | — |
| 645 | `Service.resetClaim(source, cid)` | — |
| 664 | `Service.handlePlayerLoaded(source)` | — |
| 676 | `Service.start()` | — |

### server/stores/callbacks.lua

77 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/stores/service.lua

1406 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 15 | `logStore(level, message)` | — |
| 31 | `notify(source, data)` | — |
| 53 | `clone(value)` | — |
| 57 | `trim(value)` | — |
| 62 | `boolValue(value, fallback)` | — |
| 70 | `numberValue(value, fallback)` | — |
| 74 | `normalizeId(value)` | — |
| 81 | `normalizeVector(value)` | — |
| 90 | `todayKey()` | — |
| 94 | `canManage(source)` | — |
| 103 | `playerData(source)` | — |
| 112 | `citizenId(source)` | — |
| 117 | `playerName(source)` | — |
| 124 | `playerContact(source)` | — |
| 130 | `itemLabel(name)` | — |
| 147 | `itemExists(name)` | — |
| 156 | `addItem(source, name, count, metadata)` | — |
| 168 | `removeItem(source, name, count, metadata, slot)` | — |
| 180 | `itemCount(source, name)` | — |
| 192 | `canCarry(source, name, count, metadata)` | — |
| 201 | `isMoneyCurrency(currency)` | — |
| 206 | `chargePlayer(source, amount, reason, currency)` | — |
| 235 | `refundPlayer(source, account, amount, reason)` | — |
| 251 | `normalizeItem(item)` | — |
| 267 | `normalizeStorePoints(store)` | — |
| 294 | `normalizeStore(store)` | — |
| 345 | `hasStoreAccess(source, store)` | — |
| 358 | `shopId(storeId)` | — |
| 362 | `itemName(item)` | — |
| 367 | `usesOwnerStock(store)` | — |
| 371 | `availableStock(store, item, daily)` | — |
| 386 | `setAvailableStock(store, item, amount, daily)` | — |
| 399 | `initializeDailyStock()` | — |
| 411 | `buildShopInventory(store)` | — |
| 438 | `registerShop(store)` | — |
| 453 | `storeDraft(storeId)` | — |
| 461 | `incident(storeId, source, operation, details)` | — |
| 469 | `compensate(storeId, source, operation, actions, details)` | — |
| 479 | `applyShopPurchase(success, payload)` | — |
| 531 | `handleShopPurchase(success, payload)` | — |
| 538 | `registerPurchaseHook()` | — |
| 552 | `normalizeSettings(settings)` | — |
| 577 | `normalizeState(state)` | — |
| 598 | `readState()` | — |
| 604 | `writeState(state, frequent)` | — |
| 609 | `storeById(storeId, state)` | — |
| 616 | `isBlacklisted(item)` | — |
| 620 | `importOxStores()` | — |
| 629 | `vec3(x, y, z)` | — |
| 630 | `vector3(x, y, z)` | — |
| 682 | `restockDaily(state)` | — |
| 694 | `migrateStockModel(state)` | — |
| 708 | `publish()` | — |
| 716 | `Service.getAll()` | — |
| 724 | `registerAllShops()` | — |
| 734 | `Service.load()` | — |
| 784 | `Service.save(draft, changedStoreId, daily, noPayload, frequent)` | — |
| 800 | `Service.start()` | — |
| 805 | `Service.saveSettings(source, settings)` | — |
| 821 | `Service.createStore(source, data)` | — |
| 841 | `Service.updateStore(source, storeId, changes)` | — |
| 888 | `Service.updateOwnerStore(source, storeId, changes)` | — |
| 930 | `Service.deleteStore(source, storeId)` | — |
| 943 | `Service.getItems(source)` | — |
| 972 | `Service.setItem(source, storeId, itemData)` | — |
| 1007 | `Service.removeItem(source, storeId, itemName)` | — |
| 1030 | `Service.getStore(source, storeId)` | — |
| 1043 | `Service.openShop(source, storeId)` | — |
| 1054 | `storeItem(store, itemName)` | — |
| 1060 | `hasGroupAccess(source, store)` | — |
| 1071 | `Service.buyItem(source, storeId, itemName, count)` | — |
| 1164 | `Service.buyStore(source, storeId, account)` | — |
| 1210 | `Service.transferStore(source, storeId, targetSource)` | — |
| 1234 | `Service.addManager(source, storeId, targetSource)` | — |
| 1264 | `Service.removeManager(source, storeId, citizenid)` | — |
| 1286 | `Service.withdraw(source, storeId)` | — |
| 1314 | `Service.getPlayerItems(source)` | — |
| 1337 | `Service.addStockFromPlayer(source, storeId, itemName, count, price)` | — |
| 1369 | `restoreItems()` | — |

### server/vehicle/callbacks.lua

312 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 82 | `giveSpawnKey(source, plate, netId)` | — |
| 129 | `notifyAdminCar(source, description, notificationType)` | — |
| 139 | `sanitizeOwnedPlate(value)` | — |
| 145 | `resolveVehicleModel(modelHash, expectedModel, clientModel)` | — |
| 161 | `rollbackOwnedVehicle(insertId)` | — |
| 166 | `registerAdminCar(source, target, snapshot, expectedModel, requireOccupant)` | — |

### server/vehicle/service.lua

315 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

O arquivo declara `GetVehicles`, `ReloadVehicles`, `UpsertVehicle`, `RemoveVehicle`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `notify(source, key, params, notificationType)` | — |
| 23 | `canManage(source)` | — |
| 34 | `clone(value, seen)` | — |
| 49 | `trim(value)` | — |
| 53 | `normalizeIdentifier(value)` | — |
| 57 | `normalizeVehicleClass(value)` | — |
| 68 | `decodeCatalog()` | — |
| 81 | `saveCatalog(catalog)` | — |
| 91 | `normalizeVehicle(data, fallbackKey)` | — |
| 132 | `rebuildRuntime(catalog)` | — |
| 151 | `listEntries()` | — |
| 162 | `commitCatalog(catalog)` | — |
| 172 | `parseSnippet(snippet)` | — |
| 189 | `Service.canManage(source)` | — |
| 193 | `Service.sync()` | — |
| 213 | `Service.reload()` | — |
| 218 | `Service.getPayload()` | — |
| 222 | `Service.getAll()` | — |
| 226 | `Service.getEntry(model)` | — |
| 230 | `Service.get(model)` | — |
| 234 | `Service.upsert(data)` | — |
| 246 | `Service.remove(model)` | — |
| 257 | `Service.setActive(model, active)` | — |
| 268 | `Service.importDefinition(snippet)` | — |

### server/version.lua

16 linhas na edição de referência.

### server/vinewood/callbacks.lua

10 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/vinewood/service.lua

154 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `debug(level, message)` | — |
| 20 | `notify(source, data)` | — |
| 32 | `canManage(source)` | — |
| 41 | `clone(value)` | — |
| 45 | `boolValue(value, fallback)` | — |
| 53 | `normalizeHexColor(value)` | — |
| 69 | `normalizeText(value)` | — |
| 83 | `normalizeSettings(settings)` | — |
| 94 | `readSettings()` | — |
| 100 | `writeSettings(settings)` | — |
| 105 | `publish()` | — |
| 110 | `Service.canManage(source)` | — |
| 114 | `Service.getSettings()` | — |
| 118 | `Service.load()` | — |
| 124 | `Service.save(source, settings)` | — |
| 140 | `Service.start()` | — |

### server/vip/callbacks.lua

10 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 1 | `public(active)` | — |

### server/vip/service.lua

382 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

O arquivo declara `GetVip`, `GetVipXpMultiplier`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `now()` | — |
| 15 | `clone(value)` | — |
| 26 | `trim(value)` | — |
| 30 | `normalizeId(value)` | — |
| 34 | `player(source)` | — |
| 38 | `canManage(source)` | — |
| 42 | `metadata(source)` | — |
| 47 | `principal(source)` | — |
| 52 | `normalizeTier(data, fallback)` | — |
| 75 | `save(draft)` | — |
| 83 | `Vip.load()` | — |
| 98 | `Vip.getTiers()` | — |
| 108 | `tier(id)` | — |
| 112 | `updateInventory(source, config)` | — |
| 130 | `queueInventoryUpdate(source, config)` | — |
| 174 | `Vip.get(source)` | — |
| 192 | `removeSession(source)` | — |
| 206 | `Vip.clearSession(source, resetInventory)` | — |
| 214 | `Vip.apply(source)` | — |
| 242 | `Vip.grant(actor, target, tierId, durationDays)` | — |
| 263 | `Vip.revoke(actor, target)` | — |
| 275 | `Vip.upsertTier(source, data)` | — |
| 292 | `Vip.deleteTier(source, id)` | — |
| 309 | `applyOnlinePlayers()` | — |

### server/weapon/callbacks.lua

18 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/weapon/commands.lua

93 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `notify(source, message, notifyType)` | — |
| 19 | `normalizeName(name)` | — |
| 27 | `canCheck(source)` | — |
| 32 | `checkWeapon(source, args)` | — |

### server/weapon/ox_sync.lua

79 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `oxReady()` | — |
| 11 | `oxCall(method, ...)` | — |
| 30 | `toOxWeapon(weapon)` | — |
| 47 | `removeMissing(previous, current)` | — |
| 55 | `Sync.syncAll()` | — |

### server/weapon/qbx_sync.lua

77 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `qbxReady()` | — |
| 11 | `qbxCall(method, ...)` | — |
| 28 | `removeMissing(previous, current)` | — |
| 36 | `toQbxWeapons(weapons)` | — |
| 58 | `Sync.syncAll()` | — |

### server/weapon/registry.lua

173 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `trim(value)` | — |
| 12 | `normalizeName(value)` | — |
| 21 | `normalizeAccess(access)` | — |
| 36 | `clone(value, seen)` | — |
| 52 | `normalizeWeapon(rawWeapon, fallbackName)` | — |
| 75 | `mapWeapons(weapons)` | — |
| 89 | `listWeapons(weapons)` | — |
| 103 | `Registry.setAll(weapons)` | — |
| 108 | `Registry.normalizeWeapon(weapon)` | — |
| 112 | `Registry.upsert(weapon, state)` | — |
| 123 | `Registry.remove(name, state)` | — |
| 134 | `Registry.setActive(name, active, state)` | — |
| 146 | `Registry.getWeapons()` | — |
| 150 | `Registry.getActiveWeapons()` | — |
| 162 | `Registry.list()` | — |
| 166 | `Registry.payload()` | — |

### server/weapon/service.lua

145 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 7 | `notify(source, data)` | — |
| 19 | `canManage(source)` | — |
| 32 | `Service.canManage(source)` | — |
| 36 | `Service.getPayload()` | — |
| 40 | `Service.save(draft)` | — |
| 49 | `Service.reload()` | — |
| 61 | `Service.saveAndSync(draft)` | — |
| 69 | `Service.upsert(source, weaponData)` | — |
| 86 | `Service.delete(source, name)` | — |
| 103 | `Service.setActive(source, name, active)` | — |
| 122 | `Service.start()` | — |

### server/weapon/storage.lua

12 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 4 | `Storage.load()` | — |
| 8 | `Storage.save(data)` | — |

### server/weather/callbacks.lua

139 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 3 | `canManage(source)` | — |
| 12 | `normalizeHour(value)` | — |
| 19 | `normalizeMinute(value)` | — |
| 26 | `normalizeDuration(value)` | — |
| 33 | `boolValue(value)` | — |
| 40 | `validWeatherType(value)` | — |
| 48 | `weatherBridge(method, ...)` | — |
| 59 | `getState(source)` | — |
| 64 | `setWeather(source, index, weatherType, weatherEvent)` | — |
| 70 | `setDuration(source, index, duration, weatherEvent)` | — |
| 75 | `addWeather(source, data)` | — |
| 83 | `removeWeather(source, index, weatherEvent)` | — |
| 88 | `setTime(source, hour, minute)` | — |
| 93 | `setTimeScale(source, scale)` | — |
| 102 | `setFreezeTime(source, enabled)` | — |

### server/whitelist/callbacks.lua

34 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### server/whitelist/service.lua

751 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 8 | `debug(level, message)` | — |
| 20 | `notify(source, data)` | — |
| 32 | `database()` | — |
| 40 | `canManage(source)` | — |
| 53 | `clone(value, seen)` | — |
| 69 | `jsonSafe(value, seen)` | — |
| 93 | `mergeDefaults(defaults, value)` | — |
| 108 | `decodeConfig(value)` | — |
| 119 | `decodeLegacyConfig(value)` | — |
| 154 | `encodeConfig(config)` | — |
| 158 | `configPath()` | — |
| 162 | `readJsonConfig()` | — |
| 166 | `writeJsonConfig(config)` | — |
| 170 | `getQbxPlayer(identifier)` | — |
| 185 | `waitForQbxPlayer(source)` | — |
| 198 | `getCitizenid(source)` | — |
| 203 | `getIdentifierByType(source, identifierType)` | — |
| 213 | `playerIdentifiers(source)` | — |
| 232 | `addUniqueIdentifier(list, value)` | — |
| 242 | `licenseValues(identifiers)` | — |
| 254 | `persistentLicense(identifiers)` | — |
| 259 | `getPlayerNameFromData(player)` | — |
| 267 | `decodeCharinfo(value)` | — |
| 275 | `recordName(row)` | — |
| 282 | `setPlayerBucket(source, bucket)` | — |
| 287 | `ensureSchema()` | — |
| 301 | `legacyTableExists(tableName)` | — |
| 309 | `migrateLegacyPlayers()` | — |
| 316 | `legacyConfig()` | — |
| 324 | `hasWhitelist(citizenid, identifiers)` | — |
| 354 | `hasWhitelistByPlayerRecord(citizenid)` | — |
| 371 | `pendingConfig(config, reason)` | — |
| 378 | `syncWhitelistIdentifiers(citizenid, identifiers, name)` | — |
| 400 | `getOfflineRecord(identifier)` | — |
| 412 | `targetData(identifier)` | — |
| 442 | `rgbToLong(color)` | — |
| 447 | `Service.canManage(source)` | — |
| 451 | `refreshOnlineClients(config)` | — |
| 464 | `Service.getConfig()` | — |
| 481 | `Service.saveConfig(source, config)` | — |
| 499 | `Service.loadConfig()` | — |
| 514 | `Service.check(source)` | — |
| 538 | `Service.listPlayers(source)` | — |
| 587 | `Service.add(source, identifier)` | — |
| 632 | `Service.remove(source, identifier)` | — |
| 657 | `Service.ban(source, data)` | — |
| 698 | `Service.submitPreExam(source, data)` | — |
| 717 | `Service.getPlayerRecord(source, identifier)` | — |
| 734 | `Service.start()` | — |

### shared/afk.lua

16 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/automedic.lua

84 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/billboards.lua

25 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/cache.lua

146 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

O arquivo declara `GetCachedState`.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `copy(value)` | — |
| 16 | `equal(a,b)` | — |
| 23 | `finite(value)` | — |
| 25 | `State.peek(key)` | — |
| 29 | `State.get(key)` | — |
| 30 | `State.getRecord(key)` | — |
| 34 | `emit(key,record)` | — |
| 57 | `State.onChange(key,fn)` | — |
| 61 | `ready()` | — |
| 65 | `snapshot()` | — |
| 71 | `State.publish(key,value)` | — |
| 100 | `apply(packet)` | — |
| 125 | `State.refresh()` | — |
| 129 | `hydrate()` | — |

### shared/character_slots.lua

34 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/config.lua

69 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `ForgeCore.t(key, params)` | — |
| 61 | `normalizeImagePath(path)` | — |

### shared/database_backup.lua

13 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/density.lua

103 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/farms.lua

44 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/inventory.lua

142 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/job.lua

139 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 71 | `getForgeConvar(name, fallback)` | — |
| 79 | `getForgeConvarInt(name, fallback)` | — |

### shared/multijob.lua

27 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/npcs.lua

26 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/npcs_animations.lua

19 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/npcs_peds.lua

851 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/objects.lua

25 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/password.lua

21 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/player.lua

7 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/player_management.lua

10 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/posture.lua

61 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 33 | `Contract.finite(n)` | — |
| 34 | `Contract.normalize(kind,value)` | — |

### shared/session.lua

81 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 6 | `playerData(src)` | — |
| 13 | `Session.isLoaded(src)` | — |
| 25 | `Session.character(src)` | — |
| 46 | `Session.refresh()` | — |
| 60 | `Session.group(kind)` | — |
| 69 | `deferRefresh()` | — |

### shared/sit.lua

48 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/skills.lua

68 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 29 | `PR.Skills.normalizeIntegration(value)` | — |
| 41 | `PR.Skills.normalizeDecay(value)` | — |

### shared/spotlights.lua

85 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 23 | `colorChannel(value, fallback)` | — |
| 29 | `PR.Spotlights.NormalizeColor(value, fallback)` | — |
| 82 | `PR.Spotlights.ColorToHex(value, fallback)` | — |

### shared/staff.lua

144 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/starterpack.lua

57 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/stores.lua

42 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/vehicles.lua

59 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/vinewood.lua

37 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/vip.lua

18 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/weapons.lua

53 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/weather.lua

32 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.

### shared/whitelist.lua

121 linhas na edição de referência.
Árvore histórica fora das entradas diretas do manifesto. Consulte o equivalente em kernel antes de usar.
