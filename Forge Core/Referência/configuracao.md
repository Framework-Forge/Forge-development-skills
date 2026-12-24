# Configuração, dados e idiomas

[Voltar ao mapa](../09-mapa-de-fontes.md)

### data/afk.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.
Entre as chaves de configuração estão `enabled`.

### data/automedic.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.
Entre as chaves de configuração estão `enabled`.

### data/billboards.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.
Entre as chaves de configuração estão `enabled`, `billboards`.

### data/character_previews.json

1 linhas na edição de referência.
Tipo do JSON principal — lista.

### data/density.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.
Entre as chaves de configuração estão `enabled`.

### data/farms.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.
Entre as chaves de configuração estão `settings`, `farms`.

### data/gangs.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.

### data/items.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.

### data/jobs.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.

### data/multijob.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.
Entre as chaves de configuração estão `enabled`.

### data/npcs.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.
Entre as chaves de configuração estão `enabled`, `npcs`.

### data/objects.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.
Entre as chaves de configuração estão `enabled`, `objects`.

### data/payments.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.
Entre as chaves de configuração estão `enabled`.

### data/server_password.json

1 linhas na edição de referência.
Entre as chaves de configuração estão `enabled`.

### data/skills.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.
Entre as chaves de configuração estão `settings`, `skills`, `reputations`.

### data/spotlights.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.
Entre as chaves de configuração estão `enabled`.

### data/starterpack.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.
Entre as chaves de configuração estão `settings`, `items`.

### data/stores.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.
Entre as chaves de configuração estão `settings`, `stores`.

### data/vehicles.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.

### data/vinewood.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.
Entre as chaves de configuração estão `enabled`.

### data/vip.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.

### data/weapon_inventory.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.

### data/weapons.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.

### data/whitelist.json

1 linhas na edição de referência.
Tipo do JSON principal — objeto.
Entre as chaves de configuração estão `enabled`.

### kernel/config/client.lua

161 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `isResourceStarted(resource)` | — |
| 16 | `trimPlate(plate)` | — |
| 125 | `hasKeys(plate, vehicle)` | Only used by QB bridge |

### kernel/config/forge_afk.lua

18 linhas na edição de referência.

### kernel/config/forge_automedic.lua

87 linhas na edição de referência.

### kernel/config/forge_base.lua

77 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 11 | `ForgeCore.t(key, params)` | — |
| 66 | `normalizeImagePath(path)` | — |

### kernel/config/forge_billboards.lua

28 linhas na edição de referência.

### kernel/config/forge_character_slots.lua

37 linhas na edição de referência.

### kernel/config/forge_database_backup.lua

18 linhas na edição de referência.

### kernel/config/forge_density.lua

106 linhas na edição de referência.

### kernel/config/forge_farms.lua

47 linhas na edição de referência.

### kernel/config/forge_inventory.lua

146 linhas na edição de referência.

### kernel/config/forge_jobs.lua

146 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 74 | `getForgeConvar(name, fallback)` | — |
| 82 | `getForgeConvarInt(name, fallback)` | — |

### kernel/config/forge_multijob.lua

30 linhas na edição de referência.

### kernel/config/forge_npcs.lua

29 linhas na edição de referência.

### kernel/config/forge_npcs_animations.lua

22 linhas na edição de referência.

### kernel/config/forge_npcs_peds.lua

854 linhas na edição de referência.

### kernel/config/forge_objects.lua

29 linhas na edição de referência.

### kernel/config/forge_password.lua

25 linhas na edição de referência.

### kernel/config/forge_player.lua

10 linhas na edição de referência.

### kernel/config/forge_player_management.lua

13 linhas na edição de referência.

### kernel/config/forge_skills.lua

71 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 29 | `PR.Skills.normalizeIntegration(value)` | — |
| 41 | `PR.Skills.normalizeDecay(value)` | — |

### kernel/config/forge_spotlights.lua

88 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 24 | `colorChannel(value, fallback)` | — |
| 30 | `PR.Spotlights.NormalizeColor(value, fallback)` | — |
| 83 | `PR.Spotlights.ColorToHex(value, fallback)` | — |

### kernel/config/forge_staff.lua

147 linhas na edição de referência.

### kernel/config/forge_starterpack.lua

59 linhas na edição de referência.

### kernel/config/forge_stores.lua

45 linhas na edição de referência.

### kernel/config/forge_vehicles.lua

62 linhas na edição de referência.

### kernel/config/forge_vinewood.lua

42 linhas na edição de referência.

### kernel/config/forge_vip.lua

20 linhas na edição de referência.

### kernel/config/forge_weapons.lua

55 linhas na edição de referência.

### kernel/config/forge_weather.lua

35 linhas na edição de referência.

### kernel/config/forge_whitelist.lua

123 linhas na edição de referência.

### kernel/config/queue.lua

187 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 57 | `generateCard(params)` | Generator function for the adaptive card. |

### kernel/config/server.lua

224 linhas na edição de referência.

| Linha | Função ou método | Descrição quando anotada no código |
| --- | --- | --- |
| 12 | `isResourceStarted(resource)` | — |
| 17 | `trimPlate(plate)` | — |
| 24 | `normalizeLockState(state)` | — |
| 34 | `givePrCarkeysVehicleKey(src, plate, vehicle, keyType, duration)` | — |
| 100 | `valueFunction()` | — |
| 105 | `valueFunction()` | — |
| 115 | `valueFunction()` | — |
| 120 | `valueFunction()` | — |
| 125 | `valueFunction()` | — |
| 130 | `valueFunction()` | — |
| 200 | `giveVehicleKeys(src, plate, vehicle, keyType, duration)` | — |
| 210 | `setVehicleLock(vehicle, state)` | — |

### kernel/config/shared.lua

14 linhas na edição de referência.

### kernel/data/nationalities.lua

209 linhas na edição de referência.

### kernel/locales/ar.json

174 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/bg.json

169 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/cn.json

174 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/cs.json

168 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/da.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/de.json

168 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/ee.json

174 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/en.json

192 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/es.json

169 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/et.json

169 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/fa.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/fi.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/fr.json

169 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/ge.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/he.json

169 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/hu.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/in.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/is.json

169 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/it.json

169 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/ja.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/lt.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/lv.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/nl.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/no.json

169 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/pl.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/pt-br.json

186 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/pt.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/ro.json

164 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/rs.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/ru.json

169 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/sl.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/sv.json

174 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/th.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/tr.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/vn.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### kernel/locales/zh-tw.json

175 linhas na edição de referência.
Tipo do JSON principal — objeto.

### locale/en-us.lua

1947 linhas na edição de referência.

### locale/pt-br.lua

1951 linhas na edição de referência.
