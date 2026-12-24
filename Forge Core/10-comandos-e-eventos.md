# 10. Comandos, eventos e callbacks

## Operação em jogo

Para ver os parâmetros exatos de um comando, procure a sua chamada `describeCommand` em `kernel/server/commands.lua`. O comando pode estar sob ACE, transportado pelo provedor OX ou substituído por um recurso dedicado. Em execução, confira sugestão no chat, escopo e resultado da operação.

| Comando | Propósito | Referência |
| --- | --- | --- |
| `/tp` | Teleporte do operador conforme destino informado | `kernel/server/commands.lua:62` |
| `/tpm` | Teleporte ao marcador de mapa | `kernel/server/commands.lua:97` |
| `/togglepvp` | Alterna estado global de PvP | `kernel/server/commands.lua:106` |
| `/addpermission`, `/removepermission` | Altera vínculo de permissão do jogador. Não é cadastro de emprego | `kernel/server/commands.lua:116` e `:137` |
| `/openserver`, `/closeserver` | Altera a condição de abertura da cidade mantida pelo runtime | `kernel/server/commands.lua:158` e `:177` |
| `/car`, `/dv` | Criação e remoção de veículo no contexto da ação de administração | `kernel/server/commands.lua:207` e `:237` |
| `/givemoney`, `/setmoney` | Crédito e atribuição de saldo na família de contas do personagem | `kernel/server/commands.lua:267` e `:287` |
| `/job`, `/setjob`, `/changejob` | Consulta o emprego, aplica um emprego/grau ou troca o principal conforme o contrato de cada ação | `kernel/server/commands.lua:307` a `:354` |
| `/addjob`, `/removejob` | Adiciona ou remove vínculo de emprego | `kernel/server/commands.lua:355` e `:376` |
| `/gang`, `/setgang` | Consulta ou define gangue e grau | `kernel/server/commands.lua:396` e `:403` |
| `/ooc`, `/me` | Rotas herdadas de comunicação. A disponibilidade depende da seleção de dono e recursos de chat | `kernel/server/commands.lua:424` e `:466` |
| `/id` | Mostra o identificador conectado | `kernel/server/commands.lua:484` |
| `/logout` | Solicita saída do personagem atual, com o procedimento de salvamento | `kernel/server/commands.lua:488` |
| `/deletechar` | Ação administrativa de exclusão de personagem. Confira a guarda e as tabelas afetadas antes de operar | `kernel/server/commands.lua:493` |
| `/optin` | Alterna recebimento de avisos administrativos conforme a regra do comando | `kernel/server/commands.lua:510` |
| `/forgecore`, `/forgejobs`, `/forgemeitest` | Central, fluxo de empregos e teste do criador MEI | `kernel/server/jobs/commands.lua:119`. Ver `kernel/config/forge_jobs.lua:46` |
| `/forgeskills`, `/skills`, `/reps` | Gerência de progressão e visualização do jogador | `kernel/config/forge_skills.lua:20` |
| `/forgestaff`, `/staff`, `/forgeace` | Interface de staff, entrada direta e diagnóstico de ACE | `kernel/server/staff/commands.lua:47` a `:99` |
| `/teststartpack` | Exercita o fluxo de starterpack pela entrada de teste | `kernel/server/starterpack_commands.lua:35` |
| `/npcspawner`, `/objectspawner`, `/vinewood` | Editores cliente com nome configurável. Alterações continuam sujeitas às verificações servidor | `kernel/client/menu/npcs.lua:824`, `objects.lua:409` e `vinewood.lua:117` |
| `/sit`, `/stand` | Entrada do módulo de postura, dependente da sessão e do escopo de entrada | `kernel/pr_integration/posture_runtime.lua` e `kernel/posture/` |

### Comandos de manutenção que mexem em registros

`convertjobs` e `cleanplayergroups` são descritos em `kernel/server/storage.lua:381` e `:415` como restritos. O primeiro copia filiações do emprego/gangue principal para a tabela de vínculos conforme o fluxo do código. O segundo verifica e limpa entradas inválidas de grupos e graus. Esses comandos devem ser avaliados com o catálogo correspondente e uma cópia restaurável do banco. A limpeza pode remover registros que pareciam válidos em uma versão anterior do catálogo.

## Eventos de ciclo de vida

| Evento | Papel | Onde seguir |
| --- | --- | --- |
| `playerConnecting` e `playerJoining` | Receber conexão, aplicar deferral, iniciar política de admissão e acompanhar chegada | `kernel/server/events.lua` e `kernel/server/queue.lua` |
| `QBCore:Server:PlayerLoaded` | Publicação legada de jogador que completou a construção do estado de carga | `kernel/server/player.lua`, final de `CreatePlayer` |
| `QBCore:Client:OnPlayerUnload` e `QBCore:Server:OnPlayerUnload` | Sinais legados de saída voluntária | `kernel/server/player.lua`, `Logout` |
| `pr_bridge:server:OnPlayerUnloaded` | Saída publicada pelo fluxo de desconexão ao PR | `kernel/server/events.lua`, `playerDropped` |
| `qbx_core:server:requestStatus` | Pede sincronização do servidor para o jogador local | `kernel/server/status.lua:301` |
| `qbx_core:server:receiveStatusSnapshot` | Recepção do status, com verificação de sessão e tratamento de motivo | `kernel/server/status.lua:306` |
| `qbx_core:server:progressionCheckpoint` | Sinal de checkpoint usado pela progressão ao marcar gravação | `kernel/server/status.lua:252` |
| `txAdmin:events:scheduledRestart` e `txAdmin:events:serverShuttingDown` | Fazem flush nas condições descritas no capítulo de persistência | `kernel/server/events.lua:135` a `:142` |

## Localizar um callback

1. No consumidor, encontre o nome literal ou leia a tabela de configuração que o fornece.
2. No servidor, encontre o descritor em `kernel/server/` ou a ligação que compõe o domínio. O grafo recolhe callbacks centrais e listas de domínios em `kernel/server/domain_assembly.lua`. Na troca de transporte, confirme se este é o descritor PR ou o callback OX herdado.
3. Confira a etapa onde o registro é publicado em `kernel/pr_integration/callback_owner.lua` ou no transportador da composição. O host que recebe precisa consultar o mesmo cadastro onde o nome foi validado.
4. Leia `kernel/server/callback_security.lua` e a autorização do domínio. Débito, recebimento, edição e administração devem validar o pedido novamente após a passagem pelo transporte. A resposta do cliente não substitui os dados de conta no lado servidor.
5. Documente erro de nome ausente, recusa de autorização, expiração e falha no serviço separadamente. Ao investigar um timeout, anote se o servidor recebeu e executou a ação antes de tentar de novo.

O [índice de fontes](09-mapa-de-fontes.md) lista os nomes literais encontrados por arquivo e suas funções. Este capítulo descreve os pontos operacionais e o catálogo de [exports](07-exports.md) descreve as interfaces publicadas como exports.
