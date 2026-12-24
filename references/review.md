# Revisão / Review

[Recursos / Resources](services.md) · [Validação / Evidence](bindings.md) · [Exemplos / Examples](integration.md) · [Funções / Functions](pr-functions.md)

**PT** — Comece pelas falhas reproduzíveis mais graves. Dê arquivo e linha, gatilho, impacto, correção e evidência. Execute [análise](analyze.md). Confira o diff do recurso contra a cópia anterior. Mudanças externas, gravação de jogador em bag na Forge, veículo em cache, chamada direta a framework, escrita sem autoridade e mutações duplicadas requerem revisão. Falso positivo comum, `pr_lib.Player(id).state` é cache.

**EN** — Report findings by impact with source line, reproduction, consequence, remedy and evidence. Compare against the previous consumer version. Review changes outside the consumer, player bags on Forge, vehicle state in cache, direct provider access, unauthorized writes and duplicate effects. A PR cache proxy with a state-like name is still cache.

- [ ] Fluxo válido e recusado, preço e quantidade do servidor / Allowed and denied requests, server-owned price and quantity.
- [ ] Desconexão durante await, troca de personagem, entrega concorrente / Disconnect during await, character swap, concurrent delivery.
- [ ] Resultado parcial, retry idempotente, zero, falso e nil / Partial result, idempotent retry, zero, false and nil.
- [ ] `luac -p` por arquivo Lua 5.4 compatível, build NUI local se houver. Extensões Cfx como literais de hash podem exigir o runtime. / Parse compatible Lua files individually, build NUI when applicable. Cfx extensions may need the actual runtime.
- [ ] Atualização do PR sem customização perdida, página reaberta e estado limpo / Clean provider upgrade, UI reopen and cleanup.

[Exercícios / Fixtures](scenarios.md). Informe os testes não executados. / State what did not run.
