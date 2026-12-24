---
name: forge-integracao-pr-bridge
description: Integra ou porta recursos FiveM usando as interfaces públicas do PR Bridge, com bootstrap, seleção de provedor, callbacks, notificações, permissões e diagnóstico de admissão Forge.
---

> **Consumidor / Consumer** — Edite só o recurso solicitado. Use APIs públicas do PR Bridge. Forge usa cache fora dos veículos. Veículos usam state bags em todas as bases. Demais frameworks confirmadas usam bags. Separe os dados mistos. / Edit only the requested resource. Use public PR APIs. Forge uses cache except for vehicles. Vehicles always use state bags. Other confirmed providers use bags. Split mixed fields. [Estado / Routing](../../references/state.md) · [Fluxos / Workflows](../../SKILL.md).

# Integração pelo PR Bridge

1. Leia o manifesto e o ponto de chamada. Um consumidor normal declara `dependency 'pr_bridge'` e importa `@pr_bridge/init.lua` uma vez. O Core tem uma composição própria. Na base Forge autoritativa, a ordem de carregamento, a prontidão e a admissão do consumidor são verificações distintas.
2. Rastreie método, lado, argumentos, retornos, erros e efeitos até o provedor que roda na base. Use as famílias públicas de `pr_lib`. Os exports técnicos do Core e os adaptadores privados PR são pontos de manutenção interna. Quando faltar capacidade pública, registre a lacuna com o caso de uso e o dono da API.
3. Em RPC cliente → servidor, use o `source` entregue pelo transporte para identificar o solicitante. Trate IDs vindos no payload como alvos. Valide permissão, sessão e dados no servidor antes de escrever. Mantenha rotas namespaced e trate timeout e recusa separadamente.
4. Ao portar de QB/QBX, preserve os consumidores que ainda usam a compatibilidade e acompanhe o despacho até o Forge. Verifique qual cadastro atende a validação do callback. A presença de um alias QBX pode fazer parte da composição sem start do núcleo antigo.
5. Envie feedback pelo provedor público de notificação. Espere o resultado do serviço antes de anunciar uma alteração concluída. Envio de aviso em jogo e resposta visual no Hub têm pontos de entrega próprios.

Leia [bootstrap, contrato e diagnóstico](references/contratos-e-diagnostico.md) para a configuração mínima, os lados das chamadas e as verificações do Bridge.
