# 4. Painéis, acesso e operação

## Ferramentas de administração

Os comandos abaixo usam o contexto de jogo quando precisam abrir um menu de cliente. Um administrador precisa estar em um personagem ativo quando o comando depende de sessão, posição, aparência ou itens. Em caso de recusa, confira o domínio e a sua autorização antes de analisar o desenho do menu.

| Entrada | O que abre ou executa | Fonte |
| --- | --- | --- |
| `/forgecore` | Central Forge. A composição liga configurações e os menus de domínios que existem nesta edição | `kernel/config/forge_base.lua:34`, `kernel/config/forge_jobs.lua:46`, `kernel/server/jobs/commands.lua`, `kernel/client/menu/central.lua` |
| `/forgestaff` | Menu de operações de staff, com escopos e permissões para cada operação | `kernel/config/forge_staff.lua:15`, `kernel/server/staff/commands.lua` e `service.lua` |
| `/forgeskills` | Administração de skills, reputações e experiência | `kernel/config/forge_skills.lua:20`, `kernel/server/skill/commands.lua` |
| `/skills` e `/reps` | Consulta do jogador sobre skills e reputações, conforme o serviço de progressão | `kernel/config/forge_skills.lua:20`, `kernel/client/menu/skills.lua` |
| `/forgemeitest` | Ponto de teste da abertura do fluxo MEI | `kernel/config/forge_jobs.lua:49` e `kernel/server/jobs/commands.lua` |
| `/forgeweaponcheck` e `/armaqbx` | Entradas de diagnóstico do catálogo de armas. Leia a autorização e argumentos em cada registro | `kernel/server/weapon/commands.lua:92` |
| `/sit` e `/stand` | Alterna a postura, com controle de estado e limpeza por sessão. Os mapeamentos de teclado pertencem ao módulo de postura | `kernel/posture/` e `kernel/pr_integration/posture_runtime.lua` |

Para encontrar uma ação no menu, abra o arquivo de cliente do domínio, procure o callback usado pelo botão e siga a configuração do nome até o registro servidor. Um menu pode apresentar uma ação que o servidor recusa devido à permissão, versão da sessão, limites do recurso, dados inválidos ou provedor indisponível.

## Configurações e permissões

- **Operação do Forge.** `forge_core.cfg`, `kernel/config/server.lua` e `kernel/config/forge_*.lua` contêm opções de ambiente, política e defaults, conforme o domínio. `kernel/server/settings_core.lua`, `plugins.lua` e os módulos de menu montam as ferramentas que existem nesta edição. Gravações por painel passam pelos serviços correspondentes.
- **Permissões.** `permissions.cfg` e `pr_bridge.cfg` definem ACEs, vínculos e administradores do PR Bridge. Grupo de emprego, grupo de staff do personagem e ACE do FXServer atendem a propósitos diferentes. A autorização real é a condição usada pelo serviço, e não o nome mostrado no botão.
- **Acesso à cidade.** Fila, whitelist, senha de servidor e banimento são checagens de ingresso. Consulte `kernel/server/events.lua`, `kernel/server/queue.lua`, `kernel/server/functions.lua` e `kernel/server/whitelist/service.lua`. Para acesso por ID persistente, use o identificador adequado de conta ou de personagem.
- **Backup.** O ponto `kernel/server/database_backup.lua` oferece histórico e criação de backup dentro das condições do serviço. Os snapshots do Hub e o backup do Core têm entradas próprias. Antes de depender de um backup, confira se a cópia cobre o que pretende restaurar e valide a leitura em ambiente separado.
- **Idioma.** `locale/`, `kernel/locales/` e os módulos de contexto são caminhos distintos. Siga quem publica e quem recebe `getLocale`. `pr_bridge:locale` participa da seleção; menus antigos podem ter referências herdadas.


## Navegar pela central

Abra `/forgecore` com um personagem e a autorização da central. A raiz é `Menu.openMain` em `kernel/client/menu/central.lua:574`. A lista a seguir usa os nomes dos domínios. O idioma do Bridge define o rótulo da tela.

| Área da central | Para que serve e o que conferir |
| --- | --- |
| Trabalho | Abra emprego ou gangue, selecione a definição ou crie uma nova. Em seguida revise os graus. Pagamentos editam regras de remuneração. O Submenu MultiJob edita a política de vínculos. O MEI usa a entrada específica do criador. Fonte `kernel/client/menu/jobs.lua:130` |
| Skills | Consulte a lista de skills e reputações e edite a definição correspondente. Confira a composição de XP e as faixas depois de editar. Fonte `kernel/client/menu/skills.lua` |
| Staff | Ajuste a função/permissão pelo menu permitido e verifique a mesma operação com um administrador e com um jogador sem a permissão. Fonte `kernel/server/staff/service.lua` |
| Configurações do servidor | Entrada para AFK, senha, backups, clima/tempo, whitelist, densidade, inventário, veículos, Vinewood, objetos, NPCs, holofotes, outdoors, chat, áreas seguras, lojas e fazendas. A função está em `kernel/client/menu/server_settings.lua:109` |
| Garagem e aluguel | A central abre o painel do recurso próprio se sua integração estiver habilitada. Confira o recurso e a ACE do painel. Fonte `kernel/client/menu/central.lua:86` |
| Interface, Loadscreen, Pause, Syn_Sit e documentos | A central encaminha ao painel do recurso correspondente quando a integração está disponível. A interface do recurso é que persiste as preferências específicas. O item da central pode ficar desativado enquanto o destino não estiver iniciado |
| Gestão de Players | Selecione a conta/personagem a administrar. A interface exibe perfil, whitelist, empregos, VIP e metadados conforme o backend e a autorização. Fonte `kernel/client/menu/players.lua:31` |
| Auto Atendimento Médico | Ajusta configuração, leitos e regras de atendimento disponíveis ao operador. Fonte `kernel/client/menu/automedic.lua:51` e serviço em `kernel/server/automedic/service.lua` |

## Roteiros de manutenção

### Conferir uma loja editada

Entre em **Configurações do servidor → Lojas**, abra o cadastro da loja e selecione os produtos. `Menu.openStoreProducts` entrega a lista do serviço. `openStoreProductEditor` edita o registro selecionado. Teste como jogador em um ponto configurado e confira preço, disponibilidade, débito e item recebido. Para lojas de jogador, confira também as áreas de gerente, transferência e estoque do proprietário. Referências em `kernel/client/menu/stores.lua:494`, `:566`, `:716` e `:917`.

### Cadastrar e testar um ponto de fazenda

Em **Configurações do servidor → Fazendas**, crie ou selecione o cadastro, confira quem tem acesso e defina o ponto de entrada. Edite os itens para tratar requisitos, limites, animação e pontos de coleta. Execute uma coleta em uma conta elegível e outra em uma conta sem a permissão, observando retorno e capacidade do inventário. O menu está em `kernel/client/menu/farms.lua:252`. O servidor processa `startRoute`, `finishRoute` e `collect` em `kernel/server/farms.lua:535` a `:595`.

### Verificar backup de banco

Em **Configurações do servidor → Backup**, escolha o escopo oferecido. O serviço recebe os modos `schema`, `data` e `both`, respectivamente estrutura, dados e ambos. `Service.create` em `kernel/server/database_backup.lua:105` valida a permissão e a disponibilidade de `library.database.backup.create` e gera arquivo com o modo e o horário. A tela mostra o histórico mantido pelo serviço. Confira o arquivo e o escopo antes de usá-lo em uma recuperação.

### Investigar atendimento médico preso

Localize primeiro a sessão e o estado do personagem. O domínio separa `reportDeath`, `requestTreatment`, `completeTreatment`, `recoverHospital` e `cancelTreatment`. O token do atendimento pertence à operação em andamento. Confira o provedor hospitalar, o tempo e a fase em que o tratamento ficou, depois o caminho de recuperação. O módulo possui limpeza por queda e unload. As implementações estão em `kernel/server/automedic/service.lua:316` a `:495`.

## Diagnóstico pela primeira falha

| Cenário | Verificação inicial | Onde aprofundar |
| --- | --- | --- |
| Servidor inicia e jogador recebe recusa | Licença, fila, whitelist, motivo da deferral e acesso à tabela consultada | `kernel/server/events.lua` e `kernel/server/storage.lua` |
| Personagem não aparece ou volta à seleção | Titularidade e slot, pronta entrega dos callbacks, estado da prévia e posição permitida | [Capítulo 2](02-personagens.md) |
| `Expected callback event` ou resposta pendente | Lado da chamada, transporte PR ou OX, dono do nome, preparação da instância | `kernel/pr_integration/callback_owner.lua`, `kernel/server/callback_security.lua` e [Capítulo 6](06-integracao-pr-bridge.md) |
| `Forge integration unavailable for consumer` | Manifesto e perfil do consumidor, prontidão do Core, geração, configuração instalada | `kernel/pr_integration/operational_profile.lua` e `kernel/entry/consumer_admission_binding.lua` |
| Dados do HUD não atualizam | Sessão ativa, relógio e revisão do produtor de status, callback e visualização do consumidor | `kernel/server/status.lua` e `kernel/client/status.lua` |
| Compra ou uso de item falha | Cadastro, canal PR/inventário, capacidade, blacklists, autorizações e resultado da gravação | [Capítulo 5](05-dominios.md) |
| Aviso de listagem Cfx | Diagnóstico do endpoint/listagem da instalação. Separar de um erro de carregamento do personagem | Console FXServer e configuração da base |

O Hub é uma interface operacional externa. Pode preparar a base, capturar console, iniciar o processo, ler recursos e solicitar ações de administração pelo coletor. Ele pode juntar dados do Core, inventário, propriedades e veículos na mesma tela. A origem da informação e da gravação continua sendo o serviço apontado em cada capítulo.
