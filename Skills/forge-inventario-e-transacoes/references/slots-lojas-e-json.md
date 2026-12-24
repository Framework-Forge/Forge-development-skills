# Slots, lojas e arquivos de configuração

## Remover a quantidade escolhida de um slot

A lista de inventário pode agrupar pelo nome técnico e mostrar a soma. Abra cada grupo para enxergar slots, quantidade e metadados relevantes. No modal de remoção, ofereça quantidade de 1 até o que a interface leu no slot. O servidor decide com a leitura atual. Deixe limpar o inventário como ação distinta, com confirmação explícita e procedimento definido pelo provedor.

Fluxo de servidor para **remoção por slot no OX personalizado desta base**.

1. Autorize o operador, identifique o personagem e confirme o vínculo com a sessão que recebeu a ficha. Valide o número do slot e a quantidade. Aceite apenas inteiros positivos.
2. Consulte `pr_lib.inventory.GetSlot(target, slot)`. Compare nome técnico e os dados que identificam a pilha com a leitura esperada. Forneça à UI um identificador ou revisão apropriada quando a substituição da pilha tiver impacto. Recuse slot ausente, trocado ou insuficiente.
3. Encaminhe `pr_lib.inventory.RemoveItem(target, item.name, quantidade, item.metadata, slot)` pelo Bridge, usando os dados atuais do servidor. Preserve o metadado necessário para que o provedor selecione a mesma pilha. O OX instalado pode percorrer outros slots se o alvo deixado em `slot` não corresponder ao filtro de item e metadados. Confira o contrato e serialize a verificação e a escrita quando o fluxo tiver esperas ou puder concorrer. Para outro provedor, confirme suporte à remoção exata antes de oferecê-la.
4. Confira a resposta do provedor. Leia o inventário de novo e devolva à tela o resultado. Se a ação tiver falhado, preserve a causa e deixe a UI atualizar a ficha. Se o item representar dinheiro, cheque se a base sincroniza esse slot com a carteira e use a interface do domínio adequado ao fazer uma operação de saldo.
5. Teste slot com 10.000, remova 1.000 e confirme 9.000. Teste quantidade vazia, fracionária, acima do estoque, alvo desconectado e duas pilhas com o mesmo nome em slots diferentes.

O adaptador `resources/[pierre]/pr_bridge/bridge/inventories/ox/server.lua` encaminha os argumentos. Para conferir as regras do caso, leia `Inventory.RemoveItem` e `Inventory.GetSlot` em `resources/[ox]/ox_inventory/modules/inventory/server.lua`. A integração do consumidor permanece por `pr_lib.inventory`.

Para leitura, use `GetInventoryItems(inv, owner)` conforme o provedor. Para adição, confira `CanCarryItem` e `AddItem(inv, item, count, metadata, slot, cb)` quando aplicável, e trate o resultado final. A checagem de capacidade anterior ajuda a UX e pode ficar obsoleta. Itens com metadados, armas e bloqueios de uso exigem os testes do catálogo vigente.

## Estoque e compra em lojas

O catálogo pode definir preço, locais e disponibilidade. O estoque do proprietário e o estoque diário têm operações próprias na configuração local. Confirme qual estoque é consumido, onde o reset atua e se há migração de formato antigo. Os pontos de uma loja ficam associados à mesma loja e cada ponto pode precisar de identificador próprio para interação, blip e limpeza.

O ponto de partida da revisão está em `forge-core/kernel/server/stores.lua`. Procure `normalizeStorePoints`, `availableStock`, `setAvailableStock`, `registerShop`, `buyItem` e `addStockFromPlayer`. Confira o menu `kernel/client/menu/stores.lua` e o runtime cliente responsável por abrir o ponto. O [capítulo de domínios](../../../Forge%20Core/05-dominios.md) contém o índice de compra, estoque, incidentes, compensações e restauração.

Antes de mexer numa compra, identifique se ela veio do callback da loja, do hook do inventário ou de um painel administrativo. Use o mesmo cálculo de preço na confirmação e na validação do servidor. Informe êxito após a entrega prevista. Quando estoque, débito e item passam por serviços distintos, siga a compensação existente e registre o ponto de falha. Uma falha depois do débito merece teste de repetição para evitar débito ou entrega duplicados.

## Persistir o editor com rascunho e revisão

1. Carregue configuração pelo dono do arquivo e normalize o formato existente, incluindo os valores legados que a base preserva.
2. Apresente o rascunho. Uma prévia só afeta a interface ou o mundo temporário. Cancelar ou fechar restaura o estado prévio conforme o recurso.
3. Receba dados no servidor, confira autorização, normalize e valide os campos. Se o contrato utiliza revisão, compare antes de substituir.
4. Grave via serviço dono do arquivo e reflita a configuração publicada após o sucesso. Confira `pr_lib.loadJson` e `pr_lib.saveJson` e, quando o recurso já usa, as funções de rascunho e lock do PR Bridge. Para conteúdo dependente, confira onde invalida cache ou publica versão.
5. Reabra o editor e confira o que ficou salvo. Teste arquivo legado, edição cancelada, respostas atrasadas e duas edições concorrentes.

O fluxo de rascunho e prévia do Loadscreen e a revisão por servidor do Pause são referências no [guia de menus](../../forge-menus/references/menus-pai-e-filho.md).
