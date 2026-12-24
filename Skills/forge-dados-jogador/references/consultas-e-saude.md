# Dados de jogador, saúde e ficha administrativa

## Escolha a identidade antes da consulta

| Identificador | Uso |
| --- | --- |
| `source` | ID de sessão no servidor FiveM. O servidor usa o valor recebido do transporte para identificar quem pediu a ação. Pode ser reutilizado após desconexão |
| `citizenid` | Identidade do personagem. Use para relacionar personagens, filiações e registros que declaram essa chave |
| ID da conta ou identidade externa | Use a chave declarada pelo serviço de conta, telefone, armazenamento ou moderação. Uma conta pode ter múltiplos personagens |
| Slot de inventário | Posição no inventário atual do alvo. O conteúdo pode mudar entre a leitura para exibição e a interação |

No servidor, `pr_lib.framework.GetPlayerData(src)` retorna os dados da sessão Forge ativa ou `nil`. No cliente, `GetPlayerData()` consulta o contexto local e a disponibilidade depende do carregamento. Para operações administrativas, faça a consulta de alvo após validar quem solicitou a ação. Guarde a identidade esperada durante uma espera assíncrona e revalide antes de responder ao painel ou aplicar um efeito. Ao adiar uma ação, use o vínculo de sessão que o serviço possuir para impedir que uma reconexão herde uma ação da sessão anterior.

## Ler saúde e status

| Vista | Semântica |
| --- | --- |
| `pr_lib.framework.GetPlayerStatus(src, 'health')` | Servidor Forge, status normalizado de 0 a 100. Consulte `GetPlayerData` para confirmar personagem ativo antes da leitura |
| `GetPlayerStatus(src, chave)` no servidor Forge | Chaves vigentes `health`, `armor`, `hunger`, `thirst`, `stress` e `oxygen`. Sem chave, o serviço retorna o snapshot de status, quando disponível. Chave desconhecida pode retornar `nil` |
| `PlayerData.metadata.health` | Valor serializado pelo servidor para persistência. O Forge vigente converte percentual para `100 + percentual` arredondado. Pode refletir o último checkpoint |
| Ped local | Saúde para interface local pode ser medida pelo ped. `kernel/client/status.lua` usa piso 100, máximo efetivo do ped, arredondamento e guarda para ped ausente ou morto |
| Incapacitação e morte | Confira o estado do domínio de sessão/hospital. A saúde percentual sozinha não descreve todos os estados de morte ou recuperação |

No adaptador Forge desta edição, `GetPlayerStatus` está na superfície de servidor. Para mostrar status vindo do servidor no cliente, use o transporte existente ou uma projeção restrita como a abaixo. Para HUD, priorize a assinatura de estado já usada pelo recurso. Evite pedir status do servidor a cada quadro. A leitura de ped local serve para UX e qualquer decisão que afete itens, saldo ou outro jogador continua no servidor.

### Exemplo de leitura do próprio personagem

Registre no `server.lua` do consumidor. O cliente só consegue pedir os próprios dados por esta rota, pois o handler utiliza o `src` do transporte e não recebe um argumento de alvo.

```lua
pr_lib.callback.register('forge-exemplo:server:meu-status', function(src)
    local player = pr_lib.framework.GetPlayerData(src)
    if not player or not player.citizenid then
        return { ok = false, motivo = 'personagem_indisponivel' }
    end

    local health, err = pr_lib.framework.GetPlayerStatus(src, 'health')
    if type(health) ~= 'number' then
        return { ok = false, motivo = err and 'consulta_falhou' or 'status_indisponivel' }
    end

    return { ok = true, saude = health }
end)
```

Chame quando o jogador abrir a interface. O exemplo em `client.lua` usa um comando para isolar o teste. Em UI real, se a tela fechar ou a sessão mudar durante o `await`, descarte a resposta atrasada.

```lua
RegisterCommand('forge-exemplo-saude', function()
    local ok, result = pcall(pr_lib.callback.await, 'forge-exemplo:server:meu-status', 3000)
    if not ok or type(result) ~= 'table' or result.ok ~= true then
        pr_lib.Notify({ title = 'Saúde', description = 'Saúde indisponível.', type = 'error' })
        return
    end

    pr_lib.Notify({
        title = 'Saúde',
        description = ('%d%%'):format(math.floor(result.saude + 0.5)),
        type = 'inform'
    })
end, false)
```

Caso a manutenção exija mudar status por outro recurso, consulte `SetPlayerStatus` e `AddPlayerStatus` do PR Bridge no servidor. Respeite a regra de jogo que autoriza o efeito e confirme o retorno do serviço. O HUD e o dado salvo podem refletir instantes diferentes dessa atualização.

## Montar uma ficha de conta e personagem

| Disponível para consulta | Como rastrear |
| --- | --- |
| Nome, nascimento, nacionalidade e telefone básico do personagem | Campos normalizados de `charinfo`. Observe o schema da base e apresente ausência quando o campo não for preenchido. Derive idade apenas com data válida |
| Telefone registrado pelo sistema de telefone | Confira `GetPhoneProfile` no normalizador Forge e a disponibilidade do provedor. O número em `charinfo` e o perfil do telefone podem ter origens distintas |
| Conta e personagens | Reutilize a leitura de conta/seleção de personagens do Core. Combine pela chave de conta confirmada e agrupe os dados de cada personagem pelo seu `citizenid` |
| Empregos e gangues | `kernel/server/groups.lua`, `kernel/server/storage.lua` e projeção de `PlayerData`. Emprego principal, grau, estado em serviço e lista de filiações representam dados distintos |
| VIP, skills e reputações | `kernel/server/vip/service.lua` e `kernel/server/skill/service.lua`. Use a regra vigente para tier e nível efetivo. Mantenha o XP bruto separado do nível calculado quando mostrar ambos |
| Saldo | Família `GetPlayerAccountBalance` no servidor. Confira conta e provedor. Saldo da carteira, da conta bancária e de uma empresa têm contextos diferentes |
| Inventário | `pr_lib.inventory` para leitura online. Para leitura offline, use o contrato de armazenamento do provedor. Marque a origem e a atualidade do dado |
| Imóveis e veículos | Use o serviço de moradia/garagem e as chaves de propriedade verificadas. Os provedores podem usar colunas diferentes e uma definição do catálogo não equivale a um bem registrado |
| Moderação | Consulte bans pelo serviço responsável e pelo identificador adotado na base. Exponha motivo, horário e expiração quando solicitados para administração e autorizados pelo servidor |

A ficha deve devolver campos selecionados por finalidade. Para cada bloco, trate carregando, vazio, indisponível e erro como estados distintos. Reserve identificadores completos para a operação que precisa deles. Evite serializar `PlayerData` inteiro, metadados arbitrários ou credenciais em NUI, logs e screenshots. Use consultas específicas e parametrizadas ao manter um serviço que possua acesso de persistência, com paginação para conjuntos longos.

Para a origem de campos e a cadência de salvamento, consulte [Personagens](../../../Forge%20Core/02-personagens.md), [Persistência](../../../Forge%20Core/03-persistencia.md) e [Domínios](../../../Forge%20Core/05-dominios.md). Para saldo e itens, leia [Inventário e transações](../../forge-inventario-e-transacoes/SKILL.md).
