# Contratos do PR Bridge

## Manifesto de um consumidor

```lua
fx_version 'cerulean'
game 'gta5'
lua54 'yes'

dependency 'pr_bridge'
shared_script '@pr_bridge/init.lua'

client_script 'client.lua'
server_script 'server.lua'
```

O `init.lua` é compartilhado. O consumidor separa a implementação de cliente e servidor e carrega o bootstrap antes de usá-lo. Declare outras dependências somente quando o recurso realmente exigir a presença delas. Para integração opcional, observe como a base testa estado e escolhe o provedor. O manifesto do próprio Forge Core tem outro caminho de inicialização.

## Mapa para escolher uma família

| Trabalho | Família do PR Bridge | Onde conferir na base |
| --- | --- | --- |
| Informações do jogador, permissões, emprego, conta e status | `pr_lib.framework` | `bridge/frameworks/forge/consumer_schema.lua`, factories de cliente e servidor e `normalization_factory.lua`. Compare as superfícies por lado |
| Callback cliente → servidor | `pr_lib.callback.register(nome, handler)` no servidor e `pr_lib.callback.await(nome, timeoutMs, ...)` no cliente | `forge-jobcenter/server/main.lua` e `client/main.lua` mostram nome composto e validação do solicitante. Um callback PR e o transporte de compatibilidade OX devem combinar com o registro |
| Callback servidor → cliente | `pr_lib.callback.awaitClient(target, nome, timeoutMs, ...)` e registro cliente correspondente | `pr_bridge_docs/API_FUNCTIONS.md`, seção callback, e implementação em `bridge/callback/`. Uma resposta cliente é entrada para validação de servidor |
| Notificação em jogo | `pr_lib.Notify(data)` no cliente e `pr_lib.notify.NotifyPlayer(source, data)` no servidor | `bridge/notifications/cl_events.lua` e provedor selecionado. Campos comuns `title`, `description`, `type` e `duration` em milissegundos |
| Contexto, diálogo, lista, foco e interface própria | `pr_lib.menu` e atalhos de `pr_lib` | `init.lua`, `interface/client/ui.lua` e [Menus e navegação](../../forge-menus/SKILL.md) |
| Ação por alvo, interação de proximidade ou zona | `pr_lib.target` ou integração de interact escolhida pelo recurso | `pr_bridge_docs/TARGET_NATIVE.md` e `INTERACT_NATIVE.md`. Observe a família já usada, o ID de cada registro, o modo de descarte e o retorno do provedor |
| Progressão de uma ação e texto de interação | `pr_lib.progress` e TextUI da interface | `pr_bridge_docs/API_FUNCTIONS.md` e implementação da base. Limpe estado temporário se a ação for cancelada. Para entrega de recompensa, o servidor repete os critérios relevantes |
| Itens, inventário, bancos, garagem e telefone | Família de domínio e provedor selecionado | Confira o catálogo do PR e o recurso proprietário. `GARAGE_BRIDGE.md` documenta a escolha de garagem, e o [guia de dados](../../forge-dados-jogador/SKILL.md) aponta as fontes de conta e telefone |
| Localização e arquivos | `pr_lib.locale` e utilitários de JSON | `pr_bridge_docs/API_FUNCTIONS.md`, `init.lua` e consumidores ativos. Confira fallback de idioma, escopo do recurso e schema ao carregar |

Antes de assumir disponibilidade, procure a API no bootstrap, schema e adaptador da versão instalada. O PR Bridge pode funcionar em outras composições e oferecer capacidades diferentes por provedor. Um retorno `false`, `nil`, uma tupla ou uma tabela de resultado têm significados definidos pelo método. Em exemplos de envio ao jogador, `NotifyPlayer` encaminha a mensagem e o envio em si não fornece confirmação de renderização.

### Aviso direcionado

Exemplo de servidor para uma ação já autorizada e um alvo validado na sessão atual. O painel pode aceitar a duração em segundos e converter para milissegundos antes de montar o payload. A operação que chama a notificação valida e limita texto e duração de acordo com o recurso.

```lua
local function avisarJogador(target, message, durationMs)
    pr_lib.notify.NotifyPlayer(target, {
        title = 'Administração',
        description = message,
        type = 'inform',
        duration = durationMs
    })
end
```

## Confirmar a fronteira quando algo falha

1. Confirme o nome físico do recurso consumidor, manifesto, lado, versão e estado de inicialização de cada dependência.
2. Descubra qual categoria e adaptador o `pr_lib` escolheu. Procure o ponto em que o método é normalizado e de quem ele lê ou grava. O nome público pode ser um alias.
3. Para uma integração Forge indisponível, procure a seleção de consumidores e a admissão no lado correto em `forge-core/kernel/pr_integration/operational_profile.lua` e `activation_profile.lua`. Confira recursos opcionais, prontidão e geração. Para uma nova capacidade, siga o modelo de admissão existente sem ampliar o escopo de outros consumidores.
4. Para callback ausente, confira qual host verificou o nome. O incidente histórico de `qbx_core:server:getGroups` ocorreu porque a validade foi registrada numa instância privada e a validação ocorria no host OX do PR. A correção de `kernel/pr_integration/callback_owner.lua` publica no cadastro consultado pelo host e conserva a propriedade interna. Em consumidores novos, registre pelo transporte público que será usado, preservando o mesmo dono no registro e na limpeza.
5. Para timeout, separe a rota ausente de uma recusa, um argumento inválido, uma chamada fora da fase esperada ou uma espera que concluiu tarde. Confirme as identidades e a mutação efetiva antes de repetir uma escrita.
6. Para função que chega através da fronteira Cfx, reveja a compatibilidade do ponto de entrega com funcrefs. A implementação de contextos PR aceita as referências chamáveis legítimas usadas pelo Cfx. Preserve a validação do registrador e a limpeza por dono.

O [capítulo de integração do manual](../../../Forge%20Core/06-integracao-pr-bridge.md) detalha as fronteiras entre Forge, PR e compatibilidade.
