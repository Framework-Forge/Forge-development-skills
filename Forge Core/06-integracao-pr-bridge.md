# 6. Integração pelo PR Bridge

## Regra para recursos novos

Use a interface de domínio do PR Bridge. Reserve exports diretos do Core para diagnóstico e manutenção da própria framework, conforme o catálogo. Os aliases legados atendem integrações já existentes. Um export publicado pelo FiveM pode servir ao Bridge, ao transporte ou ao carregamento do núcleo e ainda assim ficar fora da interface de integração recomendada.

A biblioteca standalone pode oferecer a mesma família de operações por meio de provedores diferentes. A disponibilidade depende da categoria, do provedor selecionado e da prontidão. Um exemplo de leitura do personagem no Forge é `pr_lib.framework.GetPlayerData(source)` no servidor e `pr_lib.framework.GetPlayerData()` no cliente. O contrato de inventário usa `pr_lib.inventory`. Notificações direcionadas no servidor usam `pr_lib.notify.NotifyPlayer`.

## Preparar o consumidor

```lua
fx_version 'cerulean'
game 'gta5'
lua54 'yes'

dependency 'pr_bridge'
shared_script '@pr_bridge/init.lua'

server_script 'server.lua'
client_script 'client.lua'
```

1. Use uma única importação no consumidor. `resources/[pierre]/pr_bridge/init.lua:1` valida Lua 5.4, dependência iniciada e duplicidade do bootstrap. O `forge-core` tem entrada própria no manifesto e não deve importar o consumidor `@pr_bridge/init.lua` dentro do Core.
2. Decida o lado e a família antes de escrever código. Uma janela exibida pelo cliente não deve decidir a autorização nem gravar SQL com base no pedido do jogador. O servidor confirma identidade, escopo, disponibilidade e resultado.
3. Consulte `bridge/frameworks/forge/consumer_schema.lua` e as factories/normalizações correspondente ao lado. Ali ficam nomes, aliases e disponibilidade da família de framework. A presença de uma API no adaptador Forge não garante que o mesmo provedor a exporte em outra framework.
4. Na composição Forge autoritativa instalada, as capacidades do consumidor são admitidas pelo perfil. Abra `kernel/pr_integration/operational_profile.lua` e `activation_profile.lua` quando um recurso novo não conseguir resolver a integração. A presença de um script no servidor, a importação e a admissão são condições diferentes.
5. Trate jogador ausente e falha de operação como situações normais. Releia o estado depois de um await quando a identidade for relevante.

```lua
-- server.lua, dentro de uma ação de servidor que já autorizou o pedido.
local function nomeDoPersonagem(src)
    local info = pr_lib.framework.GetPlayerData(src)
    if not info or not info.citizenid then return nil end
    local charinfo = info.charinfo or {}
    return (charinfo.firstname or '') .. ' ' .. (charinfo.lastname or '')
end
```

```lua
-- server.lua, depois de conferir identidade e permissão.
pr_lib.notify.NotifyPlayer(src, {
    title = 'Administração',
    description = 'Sua solicitação foi recebida.',
    type = 'info',
    duration = 5000
})
```

## Escolher a interface

| Necessidade | Use | Conferência |
| --- | --- | --- |
| Ler o jogador | `pr_lib.framework.GetPlayerData` | No servidor passa `source`. No cliente lê o contexto local |
| Ler e movimentar saldo | Família de conta de `pr_lib.framework` | `GetPlayerAccountBalance`, `AddPlayerAccountBalance` e `RemovePlayerAccountBalance`. Confirme conta, valor, motivo, retorno e se o provedor implementa a operação |
| Ler/manipular slots | `pr_lib.inventory` | `GetInventoryItems`, `GetSlot`, `AddItem` e `RemoveItem` conforme o provedor. Preserve slot/metadados e trate recusa de capacidade |
| Informar jogador | `pr_lib.notify` | A entrega depende do jogador conectado e do provedor de notificações |
| Menu e interação | Biblioteca de menu/UI e target/interact do PR | Nomes no `init.lua`, interfaces e provedor escolhido. Registre e limpe com o dono do consumidor |
| JSON de configuração | `pr_lib.loadJson`, `saveJson`, `jsonDraft`, `withJsonLock` e APIs de recuperação conforme o caso | Normalize, trate erro de gravação e só depois publique o estado que o consumidor pode usar |
| RPC | Família `callback` do PR com lados e transporte explícitos | Cadastro, nome, lado e rota precisam coincidir. Uma função local, export e callback RPC têm protocolos diferentes |

## Caminho técnico de uma chamada

```mermaid
flowchart LR
    A["Recurso consumidor"] --> B["pr_lib e provedor selecionado"]
    B --> C["Adaptador Forge admitido"]
    C --> D["Grafo autoritativo Forge Core"]
    D --> C --> B --> A
    B --> E["Inventário e outros provedores"]
```

Em Forge, `ForgePrConsumerState` expõe a fronteira de admissão usada pelo Bridge. `ForgePrDescribe` anuncia protocolo, geração, lado e grupos de métodos. `ForgePrCall` valida dono, prontidão, admissão e geração, então encaminha para o método real. No servidor, `kernel/server/framework_backend.lua` liga os nomes internos a Lookup, Player, Status e Lifecycle. Um consumidor novo não deve descobrir esses exports para chamá-los manualmente. O Bridge já realiza a negociação.

Os gateways `ForgeQbxCompat*` preservam representação e aliases QB/QBX junto ao host do PR. São fachadas de compatibilidade sobre a autoridade atual. O serviço interno do Forge chama seus próprios responsáveis. Quando precisa do inventário ou de outro recurso, passa pela porta do PR Bridge.

## Diagnóstico de integração

| Mensagem ou sintoma | O que conferir primeiro |
| --- | --- |
| `pr_bridge must be started before this resource` | Dependência e ordem dos starts |
| `Cannot load pr_bridge more than once` | Manifesto do consumidor, includes repetidos e aliases `@ox_lib` |
| `Forge PR consumer not admitted` | Nome exato do recurso, lado, metadados e perfil operacional |
| `stale Forge PR generation` | Consumidor com informação de uma ativação anterior. Reabra o contexto pelo Bridge |
| Callback indisponível ou expirado | Provedor a que o registro real foi entregue, autorização, timeout e identidade do jogador |
| Campo vazio ou `nil` ao ler um jogador | Prontidão do adaptador e personagem ativo. Não tente normalizar fallback inventando um personagem |

Em integração de produção, registre recurso, lado, operação, motivo, resultado e versão. Evite imprimir o conteúdo integral de `PlayerData` ou credenciais no console. Ao portar de QBX, confirme os retornos e efeitos observáveis em vez de substituir nomes em massa.
