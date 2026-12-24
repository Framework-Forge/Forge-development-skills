# 5. Domínios de jogo e ferramentas

## Empregos, gangues, pagamento e MEI

**Catálogo e filiação.** `kernel/server/groups.lua` fornece cadastro, consulta, atualização, patentes e remoção. `kernel/server/storage.lua` persiste filiações em `player_groups`. `kernel/server/player.lua` aplica emprego/gangue principal, graus e estado de serviço no personagem, atualiza dados compartilhados e emite os eventos de compatibilidade. Um personagem pode possuir mais de uma filiação e manter apenas uma principal por categoria. `kernel/server/jobs/` contém catálogo, pontos, pagamentos, negócios e ferramentas de gestão.

**Edição.** Acompanhe `kernel/config/forge_jobs.lua` e os callbacks chamados pelos editores em `kernel/client/menu/`. Na base local, os arquivos `data/jobs.json`, `data/gangs.json`, `data/multijob.json` e `data/payments.json` participam de regras diferentes. Se alterar um grau, revise quem já o tem e o que o serviço faz ao remover ou renumerar. Alterar só o rótulo no menu não migra filiações.

**Contas e pagamentos.** As contas do personagem passam pelo Player. As contas de negócio podem usar o provedor da sociedade/banco pela integração PR. A composição em `kernel/server/jobs/payments_core.lua` e `business_core.lua` liga VIP, emprego e serviços do domínio. Consulte a condição de serviço, valor, conta, cargo e agenda no serviço de pagamentos. A existência de um provedor externo separado significa que o êxito de uma etapa deve ser confirmado nele, quando o fluxo aguarda retorno.

**MEI.** O servidor monta as regras de empresa em `kernel/server/jobs/business.lua`. O cliente entrega o criador pelo menu de `kernel/client/menu/mei.lua`. Os dois nomes de export do cliente são grafias do mesmo uso. Para diagnosticar criação parcial, verifique a chamada, a gravação do catálogo, a conta do negócio e os retornos de cada etapa.

## Inventário, objetos de uso e armas

1. `kernel/server/inventory/service.lua` carrega e normaliza `data/items.json`, resolve acesso e publica o catálogo por portas PR. `CanUseInventoryItem` é a decisão de uso do serviço Forge.
2. `kernel/server/inventory/consumables.lua` resolve os efeitos. `kernel/client/inventory/` trata o lado visual e a interação. Verifique o caminho do pedido até a remoção/efeito em vez de confiar apenas no botão desativado.
3. `kernel/server/weapon/`, `kernel/server/weapons.lua`, `data/weapons.json` e `data/weapon_inventory.json` dividem catálogo, projeção e operação de armas. A configuração do provedor não é equivalente à configuração de quais armas o Core gerencia.
4. O inventário mantém slots, pesos, metadados e transações próprias. O Bridge faz essa comunicação e precisa expor a capacidade requerente ao consumidor atual. A personalização de `ox_inventory` instalada pode ter regras e rotas que outro provedor não tem.

**Teste funcional de bloqueio.** Em uma base de teste, adquira um consumível, aplique um bloqueio pelo serviço Forge, tente usar o item que já estava em seu slot e confira o retorno, a notificação, a ausência de efeito e a quantidade. Depois desbloqueie e repita. Faça um caso separado para armas, porque equipar e aplicar efeitos seguem caminhos diferentes. Se o diagnóstico envolver o instante em que a ação e o bloqueio competem, registre qual validação de servidor recebeu a revisão mais nova.

## Lojas e estoque

| Tema | Implementação |
| --- | --- |
| Configuração e normalização | `kernel/server/stores.lua:278`, `normalizeStorePoints`, e `:305`, `normalizeStore`. Fonte de dados `data/stores.json` |
| Quantidade disponível | `usesOwnerStock`, `availableStock` e `setAvailableStock` em `kernel/server/stores.lua:378`. Diferencia estoque do proprietário e estoque diário |
| Catálogo do inventário | `buildShopInventory` e `registerShop` a partir de `:422`. O hook de compra sincroniza o domínio Forge com as operações de compra do inventário |
| Administração | `createStore`, `updateStore`, `updateOwnerStore`, `deleteStore` e `setItem`, entre `:832` e `:1018` |
| Operação de jogador | `buyItem` em `:1082`, `buyStore` em `:1175`, `transferStore`, equipe, saque e `addStockFromPlayer` em `:1348` |
| Reset e versões antigas | `restockDaily` em `:693` e `migrateStockModel` em `:705` |
| Publicação | `publish`, `registerAllShops` e `Service.save`. Verifique também o cliente e o contrato de abertura no inventário |

Ao analisar uma compra, identifique se ela ocorreu pelo callback direto da loja ou por hook do provedor. Confira identidade, acesso à loja, moeda, quantidade, estoque, capacidade, débito, entrega e persistência. Quando há falha depois de uma ação parcial, o serviço registra incidentes ou tenta compensar conforme o caminho. Procure `incident` e `compensate` em `:472` e `:480`. Isso não constitui uma transação SQL única para todos os recursos envolvidos.

Para investigar preço ou estoque, compare os campos normalizados e a configuração do proprietário, depois o estado salvo e o inventário publicado. Use o mapa de pontos na visualização cliente para testar cada localização separadamente. Registre versão e caminho ao interpretar pedidos antigos de múltiplos pontos e remoção do campo duplicado.

## Progressão, benefícios e economia

- **Skills e reputações.** `kernel/server/skill/service.lua` carrega os valores do personagem, aplica os limites do catálogo, decide XP direto ou somado de reputações vinculadas e monta os níveis. `data/skills.json` define entradas, rótulos, limites e progressão. Rotas do cliente tratam visualização e deltas autorizados. A definição, o XP salvo e o valor efetivo para uma skill composta são dados diferentes.
- **VIP.** Catálogo em `data/vip.json`, serviço em `kernel/server/vip/service.lua` e configuração `kernel/config/forge_vip.lua`. A associação ao jogador usa metadados com tier e expiração. Salário, slots, benefícios de inventário e multiplicadores dependem da configuração e das integrações. O consumo de bônus segue o serviço que consulta o VIP, portanto confira as duas pontas ao modificar um tier.
- **Starterpack.** `kernel/server/starterpack.lua` e `data/starterpack.json` atendem configuração e aplicação de kits. Consulte verificação de disponibilidade, controle de carregamento e chamadas para itens e recursos de veículo antes de alterar um pacote. A cena da prévia e a seleção também operam no cliente.
- **Fazendas.** `kernel/server/farms.lua`, `kernel/config/forge_farms.lua` e `data/farms.json` controlam configuração, coleta, processamento e entrega conforme o domínio. Confira as condições do ponto, a sessão, capacidade, permissão e os mecanismos de limpeza na desconexão.

## Mundo, mapas e serviços ao jogador

| Domínio | Onde pesquisar e qual responsabilidade |
| --- | --- |
| Veículos | `kernel/server/vehicle_catalog.lua` edita o catálogo e projeta os índices por nome, hash e categoria. `vehicle_persistence_compat.lua` e módulos de helpers cuidam de persistência de entidade conforme portas configuradas. Chaves, garagem e armazenamento especializado têm provedores próprios |
| Densidade e estado do mundo | `kernel/shared/world_state.lua` e os módulos de mundo publicados por ambos os lados. As regras de densidade usam `data/density.json` e condições do cliente |
| Objetos, NPCs e Vinewood | Domínios de servidor, menus cliente e `data/objects.json`, `data/npcs.json`, `data/vinewood.json`. Separe edição, sincronização e renderização. Remoção no catálogo e descarte de entidades são operações distintas |
| Holofotes e outdoors | Domínios Spotlights e Billboards do grafo e JSONs homônimos. Inspecione autoria da alteração, projeção para cliente e descarte local |
| AutoMedic | `kernel/server/automedic/service.lua`, `kernel/client/automedic/runtime.lua` e `data/automedic.json`. Coordena recuperação e integração com provedor hospitalar; a documentação do recurso tem a seção de recuperação |
| AFK, postura e status | `kernel/server/afk/`, `kernel/posture/`, `kernel/client/status.lua` e `kernel/server/status.lua`. São ciclos separados com efeitos de sessão. A publicação de postura é distinta do controle das teclas |
| Backups e acesso | `kernel/server/database_backup.lua`, `kernel/server/whitelist/`, `kernel/server/queue.lua` e `kernel/server/access_core.lua`. Contêm autorização, admissão e manutenção |
| Prisão | `docs/PRISON_INTEGRATION.md` é referência de investigação do acoplamento de sessão. Portas, mapas e o fluxo prisional pertencem aos recursos específicos |
| Loadscreen e spawn | `kernel/client/character_core.lua`, módulos de integração e perfil operacional. O Core mantém as fronteiras de sessão, o recurso visual apresenta a tela. Preserve o tempo mínimo quando configurado |

O [mapa de fontes](09-mapa-de-fontes.md) é o índice pesquisável de cada arquivo, inclusive funções internas que não são pontos de integração.
