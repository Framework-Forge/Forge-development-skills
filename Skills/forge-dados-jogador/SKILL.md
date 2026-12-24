---
name: forge-dados-jogador
description: Consulta e projeta dados do jogador Forge, como personagem, saúde, status, saldo, telefone, empregos, veículos, imóveis, inventário e skills, respeitando identidade e sessão.
---

> **Consumidor / Consumer** — Edite só o recurso solicitado. Use APIs públicas do PR Bridge. Forge usa cache fora dos veículos. Veículos usam state bags em todas as bases. Demais frameworks confirmadas usam bags. Separe os dados mistos. / Edit only the requested resource. Use public PR APIs. Forge uses cache except for vehicles. Vehicles always use state bags. Other confirmed providers use bags. Split mixed fields. [Estado / Routing](../../references/state.md) · [Fluxos / Workflows](../../SKILL.md).

# Dados do jogador

1. Separe o que a tela precisa da forma de armazenamento. Identifique se a busca é por sessão online, por personagem ou pela conta e todos os seus personagens. Escolha o identificador de cada consulta pelo contrato do dono do dado.
2. Para personagem ativo, consulte `pr_lib.framework.GetPlayerData(source)` no servidor ou `GetPlayerData()` no cliente. Projete apenas os campos necessários. Em uma operação assíncrona, valide de novo a sessão e o personagem antes de exibir ou gravar o resultado.
3. No servidor Forge, leia saúde e outros status com `GetPlayerStatus(source, chave)`. Saúde normalizada vai de 0 a 100. Preserve a diferença entre zero e informação indisponível. Para UI local de atualização rápida, verifique a origem do estado e diferencie percentual, saúde nativa do ped e snapshot de metadados.
4. Para ficha administrativa, consulte cada domínio com autorização no servidor. Conta, inventário, moradia, garagem, telefone e progressão podem pertencer a serviços diferentes. Reaproveite a consulta existente e associe dados de cada personagem ao identificador correto. Use paginação e sinalize fonte indisponível.
5. Para alterações, use o serviço dono do dado e confira seu retorno. Trate saldo, itens, saúde e desconexão como operações distintas. Se o trabalho for ajustar o intervalo de salvamento, siga o laço de checkpoint e as proteções de sessão antes de mudar o valor.

Leia [consultas e saúde](references/consultas-e-saude.md) para ver exemplos seguros de leitura e saber onde buscar cada domínio. Use [persistência do Forge Core](../../Forge%20Core/03-persistencia.md) para checkpoint, retries e armazenamento.
