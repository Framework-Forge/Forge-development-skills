# 1. Primeiros passos e funcionamento

## Quatro responsabilidades

| Camada | Responsabilidade | Onde investigar |
| --- | --- | --- |
| Forge Core | Sessão, personagem, grupos, regras de negócio, montagem de domínios e integrações privadas | `kernel/server/`, `kernel/client/`, `kernel/pr_integration/` |
| PR Bridge | Biblioteca de integração para recursos, seleção de provedores e compatibilidade de APIs, RPC, notificações, menus, inventário, targets e outras portas | `resources/[pierre]/pr_bridge/init.lua`, `bridge/frameworks/forge/`, `bridge/compat/` |
| Banco SQL | Armazenamento relacional e registros dos domínios que persistem pelo driver de banco | `kernel/server/storage.lua` e o instalador ou schema da base |
| Recursos especializados | Inventário, interface, garagem, moradia, voz, banco bancário e demais operações delegadas | Manifesto e contrato PR do recurso responsável |

O PR Bridge é a referência de integração da framework para recursos externos e também pode funcionar como biblioteca standalone com provedores de outros ecossistemas. No Forge, ele resolve os contratos comuns para o núcleo e para os demais recursos. A autoridade sobre personagens e regras próprias permanece no Forge Core. Um snapshot no Bridge é uma leitura produzida pela autoridade, com validade ligada à sessão. O armazenamento pode ficar no SQL, em JSON do Core ou no recurso especializado.

Na composição atual, nomes como `qbx_core:server:...` e `QBCore:Client:...` continuam sendo contratos de compatibilidade. O CFG local inicia `pr_bridge` antes de `forge-core` e mantém desativado o `ensure qbx_core` nominal. O manifesto do PR Bridge oferece aliases. Iniciar o núcleo QBX legado em paralelo nessa composição pode gerar competição por nomes, eventos, serviços e dados.

## Ordem observada e dependências

1. Carregar os CFGs da base antes dos recursos que os consomem. A ordem está em `server.cfg`, especialmente as linhas 26, 56, 59, 65 e 68 desta edição.
2. Iniciar o driver SQL `oxmysql`. Na base local a linha é 99.
3. Iniciar `pr_bridge`. O `fxmanifest.lua` do Forge Core declara o Bridge como dependência explícita.
4. Iniciar `forge-core` na linha 104. Sua entrada compartilhada é `kernel/entry/core_bootstrap_entry.lua`. A entrada por lado é `kernel/entry/boot_runtime_entry.lua`. Ambos usam o grafo da edição atual.
5. Iniciar `ox_inventory` personalizado na linha 106. Abrir o catálogo/serviço de inventário depende da composição realmente ativa. A declaração de dependência no manifesto e a ordem operacional do conjunto têm papéis diferentes.
6. Conferir os recursos opcionais usados por cada domínio. Na base local há integrações posteriores com Renewed Banking, chaves de veículos, carregamento, spawn e outras interfaces.

A configuração sensível pertence à base administrada. Ao preparar uma instalação para terceiros, use os modelos que correspondem à sua receita e preencha as credenciais no destino. Verifique se a compatibilidade `provide` do PR está coordenada com o provedor escolhido.

## Do manifesto à prontidão

| Etapa de leitura | Ponto de entrada | O que resolve |
| --- | --- | --- |
| Contrato de recurso | `fxmanifest.lua:1` | Versão, entradas, árvore entregue e bloqueio de integração pelo carregamento indevido da inicialização do PR dentro do Core |
| Bootstrap | `kernel/entry/core_bootstrap_entry.lua` e `kernel/entry/boot_runtime_entry.lua` | Captura das portas, opções da base, configuração e montagem da execução |
| Perfil | `kernel/pr_integration/operational_profile.lua` e `activation_profile.lua` | Lado, consumidores previstos, módulos de infraestrutura e entregas opcionais |
| Composição central | `kernel/server/assembly_core.lua` e `kernel/client/assembly_core.lua` | Uma instância dos módulos centrais por lado e ligação entre seus responsáveis |
| Domínios | `kernel/server/domain_assembly.lua` e `kernel/client/domain_assembly.lua` | Serviços e menus adicionais ligados ao grafo já composto |
| Publicação | `kernel/server/public_registration.lua`, `kernel/client/public_registration.lua` e `kernel/shared/public_registration.lua` | Define, valida e publica as superfícies com o dono correto |
| Prontidão | `kernel/pr_integration/core_activation_runtime.lua` e `kernel/entry/ingress_ports.lua` | Diagnóstico de ativação e barreira de entrada |

O carregamento de um arquivo, a construção do serviço, a publicação de um nome e a abertura do ingresso são momentos diferentes. Um recurso estar iniciado no FXServer não garante que o consumidor esteja admitido, que o jogador tenha personagem ativo ou que a integração opcional já tenha retornado.

## Primeira conferência operacional

- No console, confirme a passagem por SQL, PR Bridge, Forge Core e inventário e anote a primeira falha antes de seguir avisos derivados.
- Entre com uma conta de teste. Separe conexão, catálogo de personagens, entrada no personagem e início de gameplay. Uma falha pode afetar só um desses pontos.
- Verifique a função em seu lado. Consulta de saldo, propriedade e escrita são operações de servidor. Menu, câmera e controle de foco são de cliente.
- Reproduza primeiro em uma base de teste ou janela de manutenção. Antes de alterar persistência, confirme a cópia do banco, dos CFGs necessários e dos JSONs.
