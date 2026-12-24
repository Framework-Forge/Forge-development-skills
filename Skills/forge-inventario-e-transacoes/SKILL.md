---
name: forge-inventario-e-transacoes
description: Implementa e revisa inventário, remoção parcial por slot, itens e armas, compras, estoque de loja e persistência de configurações Forge pelo PR Bridge.
---

> **Consumidor / Consumer** — Edite só o recurso solicitado. Use APIs públicas do PR Bridge. Forge usa cache fora dos veículos. Veículos usam state bags em todas as bases. Demais frameworks confirmadas usam bags. Separe os dados mistos. / Edit only the requested resource. Use public PR APIs. Forge uses cache except for vehicles. Vehicles always use state bags. Other confirmed providers use bags. Split mixed fields. [Estado / Routing](../../references/state.md) · [Fluxos / Workflows](../../SKILL.md).

# Inventário e transações

1. Use `pr_lib.inventory` para comunicação entre recursos com o inventário. Identifique o provedor da base e confira as regras da versão instalada. A edição do catálogo e o uso de um item podem pertencer a responsáveis diferentes.
2. Identifique a operação solicitada em termos observáveis. Em remoção por slot, a interface pode agrupar itens iguais para leitura, mas a ação usa o slot original, sua identidade e uma quantidade inteira. Leia o slot de novo no servidor, confira metadados e preserve o saldo restante.
3. Para compra, siga acesso → preço e quantidade → estoque → capacidade → débito → entrega → persistência. Localize o caminho real da compra, incluindo hooks do provedor. Trate erro parcial segundo as compensações existentes e só confirme sucesso pelo retorno do serviço.
4. Em configurações, siga normalização, validação, persistência e publicação. Leve em conta o formato antigo ao corrigir JSON existente. Trate prévia, rascunho e mudança publicada como estados que têm seus próprios efeitos.
5. Reproduza o caso real. Exemplos úteis são 10.000 → remover 1.000 → restam 9.000, slot substituído após abrir a tela, compra concorrente, item bloqueado em slot antigo e alteração de preço ou estoque confirmada após reabrir.

Leia [slots, compra e JSON](references/slots-lojas-e-json.md) para assinaturas, armadilhas e pontos do código.
