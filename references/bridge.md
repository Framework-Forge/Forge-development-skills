# Ponte local / Local bridge

[Recursos / Resources](services.md) · [Validação / Evidence](bindings.md) · [Exemplos / Examples](integration.md) · [Funções / Functions](pr-functions.md)

**PT** — Para manter várias bases, separe o domínio do script da adaptação ao PR. Adicione o [bootstrap](../assets/resource/fxmanifest.lua) uma vez. Em scripts existentes, mescle a ordem das entradas e os arquivos. Use `server/bridge.lua` e `client/bridge.lua` do alvo para expor operações pequenas do domínio. Normalize retornos na borda. Exemplo de contrato interno de servidor, `saldoDaConta(src, conta) → valor ou nil, motivo`. Um saldo zero é válido. Transporte indisponível nunca equivale a zero.

Resolva cada capacidade pelo PR, com [seleção de estado](state.md) separada. Ative um único adaptador por operação. Se o produto original também precisar funcionar sem PR fora da Forge, mantenha isso como modo legado explícito do consumidor, sem importar PR ausente. O modelo fornecido exige PR em todas as bases. Uma falha de PR na Forge nunca ativa fallback direto. Teste com versão atualizada do PR numa cópia isolada, sem arquivos customizados no provedor.

**EN** — Keep domain logic and compatibility adapters inside the target. Merge one [PR bootstrap](../assets/resource/fxmanifest.lua) before consumers. Separate server and client calls. Normalize missing, rejected, zero and successful results explicitly. Select one implementation per operation through PR and apply [state rules](state.md). The template requires PR across providers. Optional legacy operation without PR outside Forge needs an explicit independent loading mode. Never fall back to direct Forge calls. Simulate replacing PR with a clean version and confirm that the integration survives.

**Falhas / Failures** — confira manifesto → importação → provedor ativo → lado → admissão → assinatura → resultado. / Check manifest, bootstrap, active provider, side, admission, signature and result. Record the unavailable method, version and affected feature. No editing admission lists or adding a provider to PR. [Contratos / Contracts](../Skills/forge-integracao-pr-bridge/SKILL.md).
