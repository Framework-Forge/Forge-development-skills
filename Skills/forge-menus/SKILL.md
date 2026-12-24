---
name: forge-menus
description: Cria e revisa menus no cliente FiveM com PR Bridge, incluindo contexto pai e filho, integração no /forgecore, retorno entre recursos, formulários e foco de NUI.
---

> **Consumidor / Consumer** — Edite só o recurso solicitado. Use APIs públicas do PR Bridge. Forge usa cache fora dos veículos. Veículos usam state bags em todas as bases. Demais frameworks confirmadas usam bags. Separe os dados mistos. / Edit only the requested resource. Use public PR APIs. Forge uses cache except for vehicles. Vehicles always use state bags. Other confirmed providers use bags. Split mixed fields. [Estado / Routing](../../references/state.md) · [Fluxos / Workflows](../../SKILL.md).

# Menus e navegação

1. Localize o manifesto cliente, o menu que abre a opção e o recurso que possui o destino. Dentro do Core, siga a biblioteca e os adaptadores já injetados. Em um consumidor, use a interface pública de menu do PR Bridge.
2. Para dois contextos do mesmo recurso, registre IDs únicos e estáveis. Na opção do pai, `menu = idFilho` abre o filho. No contexto do filho, `menu = idPai` indica o retorno. Use `onSelect` para destinos que precisam de dados recém-consultados ou de controle próprio de abertura.
3. Entre recursos, use o ponto de integração aceito pelo destino. Passe o ID e o nome do recurso pai. Na raiz do editor de contexto do recurso filho, configure `menu` e `menuResource`. Os descendentes locais continuam apontando para o pai local. Para NUI própria, deixe a tela fechar e devolver o foco antes de encaminhar o retorno.
4. Para uma ação privilegiada, a disponibilidade visual da opção ajuda a navegação. A autorização e o resultado da operação ficam no servidor. Preserve o rascunho em cancelamentos previstos e só publique alterações depois da confirmação do servidor.
5. Confira abertura, ida, retorno, Esc, reabertura, falta de permissão e destino indisponível. Teste também abertura por comando próprio quando o recurso a oferece. Em lista dinâmica, teste editar um registro, voltar e visualizar a revisão nova.

Leia [menus pai e filho com exemplos](references/menus-pai-e-filho.md) para as diferenças entre contexto, formulário e NUI. Para autorização, chamadas e erros de integração, leia [Integração pelo PR Bridge](../forge-integracao-pr-bridge/SKILL.md).
