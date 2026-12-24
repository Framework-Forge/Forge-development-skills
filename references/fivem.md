# FiveM · padrões de implementação / Implementation recipes

## Manifesto e Lua / Manifest and Lua

- `fxmanifest.lua` define scripts por lado e ordem. `shared_script` executa nos dois lados, com memórias separadas. Carregue `@pr_bridge/init.lua` uma vez antes do uso. Deixe segredos só no servidor. Declare em `files` somente o que o cliente precisa. Em instalação com alias OX, confira o caminho efetivo antes de acrescentar imports. / Keep secrets server-only. Shared code executes in separate runtimes. Load PR once before use and audit legacy OX aliases first.
- Use funções locais, configuração própria e limites de entrada. Preserve nil, zero, false e retornos múltiplos. Capture `source` antes de ceder a execução. Valide sessão e personagem novamente ao retornar. / Scope functions locally, preserve distinct return values, capture event source before yielding and recheck identity afterwards.
- Separe IDs de jogador, ped, handle e net ID. Verifique entidade em rede no lado que opera. / Distinguish source, ped, local handle and network ID. Check existence in the active context. [Cfx IDs](https://docs.fivem.net/docs/scripting-manual/networking/ids/) · [Manifest](https://docs.fivem.net/docs/scripting-reference/resource-manifest/resource-manifest/).

## RPC, eventos e NUI / RPC, events and NUI

No servidor `pr_lib.callback.register(nome, function(src, ...) ... end)` recebe o solicitante. O [cliente](../assets/resource/client/main.lua) usa prazo e valida resposta. Mantenha eventos locais para ciclo de vida local. Para pedidos de rede, valide formato, tamanho, frequência, sessão, distância, grupo e direito sobre o alvo. O servidor recalcula custo e prêmio. Identifique repetição por operação e sessão, incluindo cliques concorrentes. Faça a reserva antes de um await quando a operação puder ocorrer duas vezes.

Use the transport's caller, never an actor ID from the UI. Validate inputs, rate, identity, authorization, range and target. Recompute costs and rewards server-side. Guard concurrent claims before yielding. Use PR callbacks for requests and local events for lifecycle. Treat client responses as untrusted.

```lua
-- client.lua. Use alongside the supplied server status handler.
RegisterNUICallback('status', function(_, reply)
    local ok, result = pcall(pr_lib.callback.await, GetCurrentResourceName() .. ':status', 5000)
    if not ok or type(result) ~= 'table' or not result.ok then
        reply({ok=false})
        return
    end
    reply({ok=true, ready=result.ready == true})
end)
```

Registre o caminho `ui_page` e todos os arquivos de build. No navegador, use `GetParentResourceName()` e uma resposta por solicitação. Trate erro, cancelamento e dados atrasados. Libere foco ao fechar, trocar de tela ou parar. Para animações confira início, quadros intermediários e fim com ferramentas do navegador. / Declare all UI assets. Reply exactly once, handle timeouts and stale responses, release focus and verify actual animation frames. [Cfx NUI callbacks](https://docs.fivem.net/docs/scripting-manual/nui-development/nui-callbacks/) · [Menus](../Skills/forge-menus/SKILL.md).

## Dados e transações / Data and transactions

No servidor siga `pr_lib.database`. Verifique `bridge/database/oxmysql/server.lua` e a normalização ativa antes de usar `query`, `single`, `scalar` ou `transaction`. Parâmetros vinculados para valores, lista permitida para colunas. Confira inexistente, falha e zero linhas afetadas. Leia ou grave apenas tabelas pertencentes ao recurso. Para dados de outra equipe solicite a API PR do dono.

For server storage check the actual provider and await/callback convention. Bind values and allowlist dynamic identifiers. Use only consumer-owned tables. A SQL transaction cannot roll back an independent inventory call. Plan idempotency, compensation and reconciliation. In Forge keep the runtime projection in cache except vehicles. For JSON validate schema and previous versions, handle write failures before publishing and test with synthetic data.

## Dependências / Dependencies

- `ox_lib` → compare `pr_lib.callback`, `pr_lib.menu`, `pr_lib.progress`, `pr_lib.Notify` e `pr_lib.notify.NotifyPlayer` por lado. Compare assinaturas em vez de renomear em lote. / Check side and signature individually.
- `ox_inventory`, `qb-inventory` → `pr_lib.inventory`. Verifique variante selecionada, metadata e hooks. / Confirm provider, metadata and hook availability.
- `ox_target`, `qb-target` → `pr_lib.target` ou `pr_lib.interact`. Crie e remova apenas registros próprios. / Own and dispose only your registrations.
- `oxmysql`, `mysql-async` → `pr_lib.database`. Compare transações e convenção de erros. / Verify transaction and error semantics.
- Para módulos opcionais, teste ausência e retorno. Descarte handlers, zonas, timers, câmeras, entidades e foco no fim. / Exercise missing and restored optional capabilities. Release listeners, zones, timers, cameras, entities and focus when done.
