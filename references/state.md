# Estado por campo / Per-field state

| Dado / Field | Forge | Outro provedor confirmado / Other confirmed provider |
|---|---|---|
| Jogador / player | `pr_lib.cache`, sessão e personagem | `Player(src).state` |
| Mundo / world | `pr_lib.cache`, chave própria | `GlobalState` no servidor |
| Serviço, missão, imóvel / service, mission, property | Cache com escopo e identificador | `GlobalState` para projeções públicas por ID / public ID-scoped fields |
| Veículo / vehicle | `pr_lib.fivem.vehicleState` | `pr_lib.fivem.vehicleState` |
| Motorista + veículo / driver + car | Cache do motorista + bag do veículo | Bag do jogador + bag do veículo |

## PT

1. Resolva `pr_lib.frameworkRouting.getActive()` após o bootstrap. Na versão conferida, Forge retorna `forge`. QB, QBX e ESX retornam `qb`, `qbx` e `esx`. A disponibilidade de um alias em `GetResourceState` e a presença de uma pasta não identificam o provedor. Configuração desconhecida, `default` ou serviço indisponível impede gravações. Ao reiniciar dependência, refaça a inicialização antes de processar pedidos.
2. Classifique pelo dono do fato. A habilidade pertence ao motorista, o farol ao carro e o clima ao mundo. Um emprego ligado a uma garagem continua sendo dado do personagem. Nunca mande um objeto misto inteiro para uma bag. Para duas mudanças, valide ambas primeiro. Se a segunda falhar, compense ou reconcilie pelo serviço responsável antes de publicar sucesso.
3. Use o [adaptador de servidor](../assets/resource/server/state.lua) para projeções públicas escalares do próprio script. `player` recebe o ID numérico da conexão, `world` recebe nil e `vehicle` recebe o handle local validado de veículo em rede. Resolva net ID no servidor, confira existência, tipo, bucket, distância, ocupante e permissão. O adaptador não autoriza pedidos. Nomes de campo e escopos são constantes do código. Para `mission`, `property` e `service` use ID textual estável com até 40 letras ASCII, dígitos, hífen ou sublinhado, sem dados privados. Exemplo `s.set('mission', 'rota_4', 'etapa', 0)`. Para entidades não veiculares, acrescente o escopo local com chave de domínio, limpeza e adaptador de bag correto fora da Forge.
4. Cache privado usa prefixo `app:<recurso>:`. Em PR 1.4.16, `bridge/cache/state.lua` implementa `pr_lib.Player`, `pr_lib.GlobalState` e `pr_lib.Entity` sobre cache. `bridge/cache/central.lua` trata apenas chaves próprias dos espaços compartilhados no mesmo lado. Cache de servidor não se replica. Envie projeção mínima por callback PR. Não substitua TTL em milissegundos pelo booleano de replicação. Nunca use `pr_lib.Entity` como bag veicular.
5. Limpe chaves da sessão ao trocar personagem mesmo sem desconexão. `playerDropped` cobre saída, a bag nativa do jogador sai com a conexão. Remova chaves de veículos e mundo ao terminar a atividade, inclusive ao descarregar o consumidor quando os alvos ainda existirem. Trate troca de dono, reentrada, handle reutilizado e repopulação. Grave registros duráveis pelo contrato do serviço. Cache e bags são representações temporárias.

## EN

Resolve the provider through PR after bootstrap. A compatibility alias can be active alongside Forge. Refuse writes on missing routing, unknown provider or default. Reinitialize after dependency changes. Determine ownership per field before writing. Validate both parts of mixed actions, reconcile partial failures and report success only after confirmation.

The [server adapter](../assets/resource/server/state.lua) handles public transient scalars. Pass a numeric server source, nil for world, or a verified local vehicle handle resolved from a network ID. Check session, bucket, seat, ownership, distance and permission in the caller. Keep keys server-defined. For `mission`, `property` and `service`, pass a stable string ID up to 40 characters, using ASCII letters, digits, underscore or hyphen. On non-Forge only use public projections here. Extend other domains with their own scoped keys, lifecycle and appropriate native bag on non-Forge. Never expose a generic setter.

PR state-style proxies are cache wrappers. Resource-local cache keys are private to that runtime. Shared PR namespaces also stay on the same side. Use a PR callback for a minimal client projection. TTL is in milliseconds. Always use the vehicle state API for vehicle bags. The stop handler makes a best-effort cleanup of tracked keys. Explicitly clear fields before releasing ownership. Clear session keys on character change, clean world and vehicle keys when work ends, handle stale entities and reconstruct projections on reconnect. Persist through the owning service. Keep private fields and financial decisions off replicated bags.

## Exemplo / Example

```lua
-- After validating the current session, driver and vehicle server-side.
local s = ForgeConsumerState
local driverReady, why = s.get('player', src, 'ready')
if why then return false, why end
local lights, err = s.get('vehicle', vehicle, 'lights')
if err then return false, err end
return true, { ready = driverReady == true, lights = lights == true }
```

`s.set('player', src, 'ready', false)` preserva false. `s.set('vehicle', vehicle, 'lights', nil)` limpa. `s.clearSession(src)` na troca de personagem. / False is data. Nil removes. Clear on character switch. Preserve legacy keys on ports with explicit mapping and tests.

[FiveM state bags](https://docs.fivem.net/docs/scripting-manual/networking/state-bags/) · `pr_bridge/bridge/compat/framework_routing.lua` · `bridge/fivem/vehicleState/shared.lua`.
