fx_version 'cerulean'
game 'gta5'
lua54 'yes'
dependency 'pr_bridge'
shared_script '@pr_bridge/init.lua'
server_scripts { 'server/state.lua', 'server/main.lua' }
client_script 'client/main.lua'
