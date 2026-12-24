# 9. Mapa de fontes e configurações

Esta referência separa fontes por responsabilidade e inclui assinaturas nomeadas, linhas e registros de interfaces localizados nos arquivos. O índice de símbolos ajuda a encontrar a implementação de funções privadas grandes. Os capítulos explicam os fluxos e o catálogo de exports explica as interfaces publicadas.

| Referência | Arquivos |
| --- | --- |
| [Servidor — serviços e armazenamento](Referência/servidor.md) | 149 |
| [Cliente — apresentação e sessão](Referência/cliente.md) | 107 |
| [Configuração, dados e idiomas](Referência/configuracao.md) | 96 |
| [Composição, PR Bridge e compatibilidade](Referência/integracao.md) | 178 |
| [Funções compartilhadas e árvores legadas](Referência/compartilhado-e-legado.md) | 201 |

Foram indexados **731 arquivos** e **6887 declarações nomeadas de função**. A contagem inclui definições repetidas em escopos próprios. Closures anônimas e campos construídos dinamicamente são localizados pelo consumidor ou pelo registro do domínio. O índice usa as fontes locais e exclui cópias em backups.

## Dados por domínio

| Arquivo na pasta data | Responsável a consultar | O que guarda |
| --- | --- | --- |
| afk.json | kernel/server/afk/ | Política de inatividade |
| automedic.json | kernel/server/automedic/ | Configuração de recuperação |
| billboards.json | Domínio Billboards | Catálogo de outdoors |
| character_previews.json | kernel/server/character_admin.lua | Prévias de personagens |
| density.json | Domínio World | Configuração de densidade |
| farms.json | kernel/server/farms.lua | Pontos, regras e configuração de fazendas |
| gangs.json | kernel/server/groups.lua e jobs/storage.lua | Definições de gangues e patentes |
| items.json | kernel/server/inventory/service.lua | Definições e regras do catálogo |
| jobs.json | kernel/server/groups.lua e jobs/storage.lua | Empregos e graus |
| multijob.json | Domínio MultiJob | Configuração e política de múltiplos empregos |
| npcs.json | Domínio Npcs | Registros de NPCs |
| objects.json | Domínio Objects | Registros de objetos |
| payments.json | Domínio Finance | Opções de pagamento |
| server_password.json | Domínio Access | Configuração de acesso por senha. Trate como arquivo sensível |
| skills.json | kernel/server/skill/ | Catálogo de skills, reputações e níveis |
| spotlights.json | Domínio Spotlights | Registros de holofotes |
| starterpack.json | kernel/server/starterpack.lua | Opções de kits iniciais |
| stores.json | kernel/server/stores.lua | Catálogo, proprietários, equipe e estoque |
| vehicles.json | kernel/server/vehicle_catalog.lua | Cadastro de modelos |
| vinewood.json | Domínio Vinewood | Opções e registros administrados pelo domínio |
| vip.json | kernel/server/vip/ | Tiers e benefícios disponíveis |
| weapon_inventory.json | kernel/server/weapon/ | Integração do catálogo de armas com inventário |
| weapons.json | kernel/server/weapon/ | Definições de armas |
| whitelist.json | kernel/server/whitelist/ | Configuração do domínio de whitelist |

## Identificação da edição

- Versão do manifesto local: 1.1.4.
- Data da leitura: 24/11/2026.
- SHA-256 do inventário auditado: `220e7ccdd50478fbf190ea788a6b9f817047fbd9d2b15fa52f029468b4db98a5`. Para gerar o valor, percorra os caminhos relativos em ordem do sistema de arquivos utilizada pelo índice, concatene cada caminho UTF-8, byte nulo e SHA-256 binário do conteúdo com finais de linha normalizados. O valor identifica este conjunto local.
- As referências locais usam caminho e linha. Ao atualizar, confirme o nome da função e revalide o capítulo que descreve o fluxo.

Para encontrar um comando registrado a partir da configuração, procure pelo nome em kernel/config e siga a tabela Commands ao módulo servidor ou cliente. Para encontrar um callback, procure o nome na configuração e siga o descritor até o owner. O registro público e a função que executa a operação geralmente ficam em arquivos diferentes.
