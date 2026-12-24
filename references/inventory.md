# Inventário local / Local inventory

Fonte / Source: `resources/`. Pastas imediatas com manifesto. Não indica execução, permissão ou disponibilidade. / Direct manifest folders only. Presence does not prove readiness, authorization or runtime availability.

Amostras extraídas de declarações literais dentro de cada manifesto, inclusive condicionais. Verifique o arquivo antes de usar. / Literal samples may be conditional. Verify the manifest.

| Grupo / Group | Recurso / Resource | Versão / Version | Linha PR init | Arquivos declarados / Declared files |
|---|---|---|---|---|
| [clothing] | forge-appearance | v5.7.3 | 79 | server/database/database.lua, client/hud_visibility.lua, web/dist/index.html, stream/jim_g_green_screen_v1.ytyp |
| [clothing] | forge-appearance-vip | v5.7.2 | 88 | server/database/database.lua, client/hud_visibility.lua, web/tattoo-studio/index.html, stream/jim_g_green_screen_v1.ytyp |
| [clothing] | forge-pack-clothing | 1.0.3 | — | server/version.lua |
| [forge] | forge-backpack | 1.0.6 | 12 | server/version.lua, client/client.lua, shared/*.lua, server/backpacks.lua |
| [forge] | forge-chat | 1.4.6 | 12 | config_server.lua, html/index.html, config.lua, cl_chat.lua |
| [forge] | forge-core | 1.1.9 | — | server/version.lua, kernel/entry/core_bootstrap_entry.lua, kernel/entry/boot_runtime_entry.lua, kernel/**/*.lua |
| [forge] | forge-crafting | 1.0.3 | 10 | server/boss_plugin.lua, client.lua, html/index.html, shared/config.lua |
| [forge] | forge-dk | 2.0.3 | 16 | server/store.lua, client/world.lua, web/build/index.html, shared/config.lua |
| [forge] | forge-fps | 1.3.4 | — | server/config.lua, client/graphics.lua, web/dist/index.html, config.lua |
| [forge] | forge-garage | 1.4.9 | 8 | server/db_update.lua, client/radialmenu.lua, shared/bridge.lua, shared/config.lua |
| [forge] | forge-gym | 1.0.5 | 12 | server/admin.lua, client/placement.lua, shared/config.lua, shared/academy.lua |
| [forge] | forge-hud | 2.2.3 | 11 | server/admin-config.lua, client/admin-config.lua, html/index.html, shared/config.lua |
| [forge] | forge-jobcenter | 1.2.3 | 8 | server/storage.lua, client/main.lua, web/dist/index.html, shared/config.lua |
| [forge] | forge-loadscreen | 1.0.3 | 8 | server.lua, client.lua, ui/dist/index.html, server/forge_plugin.lua |
| [forge] | forge-pause | 0.1.5 | 8 | server/admin.lua, client/environment.lua, web/index.html, config.lua |
| [forge] | forge-police | 3.1.4 | 19 | server/**.lua, client/**.lua, web/dist/index.html, stream/pnwsigns.ytyp |
| [forge] | forge-product | 1.3.1 | 6 | server.lua, client.lua, web/index.html, config.lua |
| [forge] | forge-radialmenu | 0.1.3 | 11 | server/*.lua, client/*.lua, shared/locale.lua, shared/utils.lua |
| [forge] | forge-rental | 0.1.3 | 10 | modules/**/server.lua, modules/**/client.lua, core/init.lua, server/version.lua |
| [forge] | forge-siren | 2.0.3 | 13 | server.lua, megaphone_client.lua, web/dist/index.html, shared.lua |
| [forge] | forge-sk8 | 1.0.0 | — | server/main.lua, client/assets.lua, web/index.html, shared/config.lua |
| [forge] | forge-smallresources | 1.0.3 | 10 | **/server.lua, **/client.lua, shared/config.lua, shared/init.lua |
| [forge] | space_spawn | 1.0.5 | 10 | server/prison.lua, client/hud_visibility.lua, html/dist/index.html, config/admin_schema.lua |
| [housing] | forge-housing | 2.0.11 | 22 | server/admin.lua, client/interactions.lua, html/index.html, stream/starter_shells_k4mb1.ytyp |
| [housing] | forge-realtor | 2.0.4 | 22 | client/zoneCreator.lua, html/index.html, shared/locale.lua, shared/config.lua |
| [housing] | forge-shellcreator | 0.17.1 | 8 | server.lua, index.html, domain.lua, catalog.lua |
| [mapping] | bob74_ipl | 2.6.3 | — | lib/observers/interiorIdObserver.lua, client.lua, lib/common.lua, lib/observers/officeSafeDoorHandler.lua |
| [mapping] | driver_license | 1.1.3 | — | server/version.lua, stream/sweettrailer/vw_prop_vw_accs.ytyp, stream/sweettrailer/vw_prop_vw_accs_01.ytyp, stream/sweettrailer/vw_prop_vw_animated_walls.ytyp |
| [mapping] | paletopd | 1.0.3 | — | server/version.lua |
| [mapping] | patoche_paleto_airport | 1.0.3 | — | server/version.lua |
| [mapping] | patoche_paleto_airport_minimap | 1.0.0 | — | — |
| [mapping] | prision_bolingbroke | 1.0.3 | — | server/version.lua |
| [ox] | ox_doorlock | 1.22.4 | 16 | server/main.lua, client/main.lua, web/build/index.html, config.lua |
| [ox] | ox_inventory | 2.47.13 | 17 | server.lua, client.lua, web/build/index.html, init.lua |
| [ox] | oxmysql | 2.12.6 | — | server/version.lua, web/build/index.html, ui.lua, dist/build.js |
| [pierre] | forge-boss | 0.6.1 | 6 | server.lua, player_management_client.lua, web/dist/index.html, telemetry.js |
| [pierre] | forge-vipstore | — | 4 | server.lua, client.lua, web/dist/index.html, signature.js |
| [pierre] | pr-wep | 1.0.0 | 44 | server/utils.lua, client/weapon_state.lua, web/dist/index.html, stream/prink/prink_models.ytyp |
| [pierre] | pr_animateConfig | 1.2.8 | 10 | server/**.lua, client/sequence.lua, web/index.html, shared/config.lua |
| [pierre] | pr_bridge | 1.4.16 | — | bridge/notifications/bubble_server.lua, bridge/targets/native/runtime_client.lua, interface/loader/index.html, bridge/core.lua |
| [pierre] | pr_scriptTest | 0.0.1 | 16 | server.lua, client.lua, client_callback_matrix.lua, client_manifest.lua |
| [props-and-peds] | ped_model | 1.0.3 | — | server/version.lua |
| [props-and-peds] | props | 1.0.3 | — | server/version.lua, stream/*.ytyp, stream/**/*.ytyp |
| [standalone] | glitch-minigames | 2.2.3 | — | server/version.lua, client/customMinigames/client.lua, ui/index.html, client/circuitBreaker/init.lua |
| [standalone] | pr_3dsound | 4.0.3 | — | server/server.lua, client/client.lua, html/index.html, client/native_sound.lua |
| [standalone] | pr_elevator | 1.1.5 | 14 | server/settings.lua, client/settings.lua, shared/config.lua, shared/settings.lua |
| [standalone] | ps-dispatch | 3.0.3 | 20 | html/index.html, shared/bridge.lua, shared/defaults.lua, shared/config.lua |
| [standalone] | Renewed-Banking | 2.1.7 | 12 | server/framework.lua, client/framework.lua, web/public/index.html, config.lua |
| [standalone] | Renewed-Weathersync | 3.0.4 | 11 | server/profiles_fs.js, client/time.lua, shared/init.lua, shared/regions.lua |
| [standalone] | screencapture | 0.13.3-beta.4 | — | game/dist/server.js, game/dist/client.js, game/nui/dist/index.html, server/version.lua |
| [standalone] | scully_emotemenu | 2.0.12 | 17 | server/state.lua, client/main.lua, bzzz_foodpack.ytyp, client/menu.lua |
| [standalone] | Syn_Sit | 1.0.8 | 21 | server/main.lua, client/client.lua, shared/locale.lua, shared/schema.lua |
| [standalone] | xt-prison | 1.4.13 | 12 | bridge/server/pr_bridge.lua, bridge/client/pr_bridge.lua, bridge/shared.lua, bridge/cache.lua |
| [vehicle_system] | cdn-fuel | 2.2.3 | 23 | server/database.lua, client/polyzone_compat.lua, client/utils.lua, client/fuel_cl.lua |
| [vehicle_system] | pr_carkeys | 1.3.4 | 21 | server/version.lua, client/cl_main.lua, config/config.lua, shared/main.lua |
| [vehicle_system] | pr_mileage | 2.3.5 | 15 | server/vehicle_identity.lua, client/client.lua, shared/state.lua, config/func_exported.lua |
| [voice] | forge-npwd | 3.15.4-beta.2 | 7 | apps/game/server/device_bridge.lua, apps/game/client/device_bridge.lua, dist/html/index.html, compat/exports.lua |
| [voice] | forge-npwd-banking | 1.0.3 | 11 | server/main.lua, client/main.lua, web/dist/index.html, server/version.lua |
| [voice] | forge-npwd-garage | 1.0.3 | 9 | server/main.lua, client/main.lua, web/dist/index.html, config.lua |
| [voice] | forge-npwd-housing | 1.0.3 | 10 | server/server.lua, client/client.lua, web/dist/index.html, server/version.lua |
| [voice] | forge-npwd-mail | 1.0.3 | 12 | server/server.lua, client/client.lua, web/dist/index.html, server/version.lua |
| [voice] | forge-npwd-management | 1.0.3 | 11 | server/main.lua, client/main.lua, web/dist/index.html, server/version.lua |
| [voice] | forge-npwd-shop | 1.0.3 | 15 | server/main.lua, client/main.lua, config.lua, server/version.lua |
| [voice] | forge-npwd-weather | 2.0.3 | 10 | server/main.lua, client/main.lua, web/dist/index.html, server/version.lua |
| [voice] | mm_radio | 0.2.4 | 15 | server/config.lua, client/interface.lua, build/index.html, shared/init.lua |
| [voice] | pma-voice | 7.0.4 | 15 | server/**/*.lua, client/init/proximity.lua, ui/index.html, shared.lua |

Raiz / Root `resources/<grupo>/<recurso>/fxmanifest.lua`. As instalações em níveis mais profundos exigem inspeção própria. / Inspect nested resources separately.
