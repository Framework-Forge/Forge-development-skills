# Conversão / Conversion

[Recursos / Resources](services.md) · [Validação / Evidence](bindings.md) · [Exemplos / Examples](integration.md) · [Funções / Functions](pr-functions.md)

## PT

1. Faça a [análise](analyze.md) e confirme o objetivo Forge. Portar é substituir os caminhos internos da origem preservando as entradas, saídas e dados observáveis. Se a intenção for continuar com vários provedores, use [ponte](bridge.md).
2. Monte uma linha por operação com origem e linha, lado, argumentos, autoridade, retorno, efeito, API pública PR verificada, teste de equivalência. Rastreie funções indiretas, eventos recebidos, itens utilizáveis, jobs, menus e webhooks. Trate JS/C# com fronteira local e Lua no mesmo recurso quando o bootstrap exigir Lua.
3. Converta em fatias completas. Comece por leitura de identidade, depois uma ação com um único dono de escrita. Troque o bootstrap e consumidores juntos. Retire do manifesto somente dependências de origem sem chamadas restantes. Mantenha comandos, nomes públicos, mensagens NUI e contratos de terceiros autorizados. Não duplique o registro legado e PR para a mesma compra.
4. Aplique [estado](state.md) a cada campo. Compare dados de personagem por sessão e mantenha os identificadores de persistência existentes. Se faltar equivalência de identidade, saldo ou item, bloqueie a operação dependente e explique a lacuna. Sem migrar banco automaticamente.
5. Refaça a varredura, confira [regressões](review.md), detalhe resíduos intencionais e entregue o diff limitado ao recurso.

## EN

Inventory the source and confirm Forge as the target. Record source file and line, side, arguments, authority, result, effect, verified PR API and parity test per operation. Trace indirect callers and UI contracts. For JS/C# keep the PR Lua boundary in the same resource. Convert complete paths starting with identity reads. Preserve public contracts and stored identifiers. Retire dependencies only once their last caller is ported. Prevent duplicate actions. Apply [state routing](state.md) field by field. Block only unsupported effects and document missing equivalence. Re-scan, compare against original behavior and report residual calls, tests and consumer-only changes.

| Sinal de origem / Source signal | Destino a investigar / Verify target | Critério / Check |
|---|---|---|
| QB `GetCoreObject`, QBX `exports.qbx_core`, ESX `getSharedObject` | `pr_lib.framework.GetPlayerData(src)` servidor | Sessão ausente, estrutura do provedor / missing session, provider shape |
| ESX identifier, QB citizenid | `pr_lib.framework.GetIdentifier` e contrato real | Conta ≠ personagem / account ≠ character |
| Player.Functions, xPlayer money | `pr_lib.framework` ou `pr_lib.banking` | Conta, unidade, sucesso e compensação / account, unit, success and refund |
| qb-inventory, ox_inventory | `pr_lib.inventory` | Slot, metadata, peso, retorno parcial / metadata, capacity and partial returns |
| QB/ESX callbacks, ox_lib | `pr_lib.callback.register` e `await` | Origem do solicitante, prazo, erros / caller, timeout, errors |
| ox_target, qb-target | `pr_lib.target` ou `pr_lib.interact` | ID, distância, remoção / ID, distance, cleanup |
| oxmysql, mysql-async | `pr_lib.database` no servidor | Placeholders, transação, nil e zero / binding, transaction, nil vs zero |

Exemplo de leitura Forge substituindo a cadeia `GetPlayer(src).PlayerData.charinfo.firstname` após confirmação do schema / Example after shape verification:

```lua
local function firstName(src)
    local data = pr_lib.framework.GetPlayerData(src)
    if not data or not data.citizenid then return nil, 'no_character' end
    return data.charinfo and data.charinfo.firstname
end
```

Os sinais acima orientam busca. A tradução depende da assinatura local. / These are lookup hints. Avoid blind string substitutions.
