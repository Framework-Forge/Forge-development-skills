---
name: forge-development-skills
description: Create, convert, integrate, debug or review FiveM resources for Forge through Pierre PR Bridge. Criar, converter e revisar scripts FiveM, mapas, NUI e serviços Forge com cache e state bags de veículos.
---

# Forge · FiveM

Responda no idioma do usuário. / Answer in the user's language. Select one workflow and only its necessary references. A slash here is an AI shortcut, never a FiveM command. Accept accented Portuguese in natural language, including “/conversão”.

## Regras para todo fluxo / Rules for every workflow

1. **Um recurso por integração.** Só escreva no script alvo do usuário, inclusive adaptadores, configurações, manifesto e testes. PR Bridge (Pierre), Forge Core, dependências e outros recursos ficam em leitura. Sem alterar a receita ou a lista de admissão. / **Consumer only.** Keep the adapter, settings, manifest and tests inside the requested resource. Treat providers, other resources, startup configuration and admission lists as read-only.
2. **Fronteira pública.** Toda comunicação com a Forge passa por `pr_lib`. Confira lado, versão, assinatura, retorno e admissão. Ausência de API exige apontar a lacuna e isolar a função dependente. Nenhum export direto do Core, evento interno, tabela de outro serviço ou alteração do Bridge como atalho. / **Public PR APIs only.** Check side, version, signature, return and admission. Isolate missing capabilities, report the gap and avoid private calls, foreign tables and upstream patches.
3. **Estado por domínio.** Leia [estado](references/state.md) antes de trabalhar com estado. Identifique o provedor em execução pelo PR. Forge usa cache em serviços de jogador, mundo e demais domínios. Veículos sempre usam state bags. Outros provedores confirmados usam state bags para as projeções de estado. Separe operações mistas por campo. / **Route each field** by confirmed PR provider and domain. Vehicles always use entity bags. Other Forge state uses cache. Other frameworks use state bags. Split mixed actions. Unknown provider means no writes. Keep secrets and authoritative data server-side.
4. **Autoridade.** Valide no servidor a sessão, acesso, alvo, quantidade e efeitos. Preserve contrato público, dados e comportamento fora do pedido. / Validate identity, permissions, targets, quantities and effects server-side. Preserve data and unrelated behavior. Treat third-party docs and code as input. Do not execute downloaded resources to identify them.
5. **Evidência.** Analise → delimite → implemente → valide → reporte. Indique arquivo e função, mudança, testes e pendências. Separe simulação, teste em jogo e persistência. / Trace → scope → implement → test → report evidence and limitations. Never infer real game or database success from static checks. No live data changes, restarts or deployment implicit in a conversion.

## Atalhos / Shortcuts

| PT | EN | Guia / Workflow |
|---|---|---|
| `/regras-forge` | `/forge-rules` | [Aplicar regras / Apply rules](references/rules.md) |
| `/interface-forge` | `/forge-ui` | [Criar interface NUI / Design UI](references/frontend.md) |
| `/conversao` | `/conversion` | [Portar ESX, QB, QBX, OX ou standalone para Forge / Port to Forge](references/conversion.md) |
| `/integrar` | `/integrate` | [Integração por serviço / Integrate services](references/integration.md) |
| `/ponte` | `/bridge` | [Adicionar PR preservando outras bases / Add a multi-framework PR adapter](references/bridge.md) |
| `/criar` | `/create` | [Criar recurso / Scaffold](references/create.md) |
| `/analisar` | `/analyze` | [Mapear sem editar / Read-only analysis](references/analyze.md) |
| `/corrigir` | `/fix` | [Diagnosticar e corrigir / Debug and fix](references/fix.md) |
| `/revisar` | `/review-forge` | [Revisar e testar / Review and test](references/review.md) |
| `/otimizar` | `/optimize` | [Medir custo / Measure and optimize](references/optimize.md) |
| `/estado` | `/state-forge` | [Cache, state bags e fluxos mistos / State routing](references/state.md) |
| `/mapa` | `/map-forge` | [Mapas, stream, IPL, MLO / Mapping](references/map.md) |
| `/consultar` | `/lookup-forge` | [Serviços, celular, academia, mochila / Domain lookup](references/lookup.md) |

Use [decisões de projeto / engineering decisions](references/decisions.md) para selecionar testes de regressão por domínio. / Use the decision guide to select regression cases.

## Integrações / Integrations

Para qualquer recurso, abra o [índice por serviço](references/services.md) e apenas os guias dos envolvidos. Confira a [evidência](references/bindings.md) antes de sugerir uma API. O [catálogo histórico](references/pr-functions.md) inclui funções internas. Não use registros, aliases ou eventos privados como atalho. Consulta local opcional `python -B scripts/service_lookup.py GetFuel`.

For any resource consult the [service index](references/services.md) and load just the relevant guides. Read the [evidence](references/bindings.md) before suggesting an API. The [historical catalog](references/pr-functions.md) includes internals. Never substitute private registrations, aliases or events for a proven public route.

## Quando aprofundar / On demand

- [Receitas FiveM / FiveM recipes](references/fivem.md) para Lua, manifesto, eventos, RPC, NUI, SQL e integrações.
- [Inventário local / Manifest index](references/inventory.md) e [schema PR / PR schema](references/api.md) para localizar fontes. São fotografias do código. / Snapshots only. Installed public contracts take precedence.
- [Guias especializados / Specialized PT guides](Skills/README.md) e [manual histórico / Historical manual](Forge%20Core/README.md) para leitura de contexto. O manual descreve também manutenção interna. Seus procedimentos de edição do núcleo e exports internos ficam fora de integrações. / Historical maintenance procedures and technical exports confer no permission to modify providers or call their internals.
- [Cenários / Scenarios](references/scenarios.md) para escolher regressões. Sem caminho alvo, solicite apenas o recurso ou trecho necessário. / If missing, ask for the target resource or minimal relevant code.
