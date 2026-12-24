# 7. Exports e interfaces de compatibilidade

Comece por [Integração pelo PR Bridge](06-integracao-pr-bridge.md). Este catálogo serve à manutenção e ao rastreio. A assinatura é a forma do manipulador no código. Um descritor em arquivo antigo não comprova disponibilidade no runtime.

## Superfícies principais

A publicação ocorre em `kernel/server/public_registration.lua` e `kernel/client/public_registration.lua`. A camada comum valida donos e colisões. `GetCachedState` é publicado como roteador de sessão e mundo. O produtor de sessão abaixo é uma de suas duas rotas.

### Servidor

| Export | Assinatura Lua | Finalidade | Retorno declarado | Referência |
| --- | --- | --- | --- | --- |
| AddHunger | `AddHunger(source, value)` | Soma um delta à fome. | — | `kernel/server/inventory/consumables.lua:132` |
| addHunger | `addHunger(source, value)` | Alias de AddHunger. | — | `kernel/server/inventory/consumables.lua:136` |
| AddMoney | `AddMoney(identifier, moneyType, amount, reason)` | Credita um tipo de conta aceito e publica a alteração. Considere representação da conta como item e motivo. | `boolean success if money was added` | `kernel/server/player.lua:1421` |
| AddPermission | `AddPermission(source, permission)` | Acrescenta grupo de permissão ao jogador por comandos ACE e publica a atualização. | — | `kernel/server/functions.lua:165` |
| AddPlayerToGang | `AddPlayerToGang(citizenid, gangName, grade)` | Adiciona ou atualiza vínculo e grau de gangue do personagem. | `boolean success`<br>`ErrorResult? errorResult` | `kernel/server/player.lua:495` |
| AddPlayerToJob | `AddPlayerToJob(citizenid, jobName, grade)` | Adiciona ou atualiza vínculo e grau de emprego do personagem. | `boolean success`<br>`ErrorResult? errorResult` | `kernel/server/player.lua:271` |
| AddStatus | `AddStatus(source, key, amount)` | Soma um delta a um status aceito. | — | `kernel/server/status.lua:298` |
| AddStatuses | `AddStatuses(source, values)` | Aplica deltas para várias chaves reconhecidas. | — | `kernel/server/status.lua:299` |
| AddThirst | `AddThirst(source, value)` | Soma um delta à sede. | — | `kernel/server/inventory/consumables.lua:134` |
| addThirst | `addThirst(source, value)` | Alias de AddThirst. | — | `kernel/server/inventory/consumables.lua:138` |
| CanUnlockCharacterSlots | `CanUnlockCharacterSlots(source)` | Verifica se há slot elegível para liberação conforme a política. | — | `kernel/server/character_slots.lua:347` |
| CanUseInventoryItem | `CanUseInventoryItem(source, itemName)` | Valida uso de item pelas regras Forge de inventário, acesso e bloqueio. Não executa os efeitos do item. | — | `kernel/server/inventory/service.lua:1031` |
| CanUseItem | `CanUseItem(item)` | Consulta a função/entrada registrada para o item usável. Não substitui a regra CanUseInventoryItem. | `unknown` | `kernel/server/functions.lua:136` |
| CompatAddItems | `CompatAddItems(items)` | Encaminha definições de itens ao serviço do catálogo. Não entrega itens ao jogador. | — | `kernel/server/compat.lua:53` |
| CompatCreateJob | `CompatCreateJob(input)` | Recebe o formato de emprego do adaptador e encaminha ao catálogo de jobs do Forge. | — | `kernel/server/compat.lua:17` |
| CompatIsPaycheckEnabled | `CompatIsPaycheckEnabled(source)` | Consulta a preferência de pagamento do personagem. | — | `kernel/server/compat.lua:65` |
| CompatRefreshItems | `CompatRefreshItems()` | Atualiza a vista de definições de itens do adaptador. | — | `kernel/server/compat.lua:58` |
| CompatRefreshJob | `CompatRefreshJob(name)` | Atualiza a projeção de um emprego específico. | — | `kernel/server/compat.lua:47` |
| CompatRefreshJobs | `CompatRefreshJobs()` | Recarrega ou sincroniza as definições de empregos expostas pela compatibilidade. | — | `kernel/server/compat.lua:42` |
| CompatTogglePaycheck | `CompatTogglePaycheck(source, enabled)` | Altera a preferência de pagamento do personagem. | — | `kernel/server/compat.lua:69` |
| CreateGangs | `CreateGangs(newGangs, commitToFile)` | Cria definições de gangue em lote. | — | `kernel/server/groups.lua:228` |
| CreateJob | `CreateJob(jobName, job, commitToFile)` | Cria uma definição de emprego, com caminho opcional de commit do catálogo em arquivo. | — | `kernel/server/groups.lua:129` |
| CreateJobs | `CreateJobs(newJobs, commitToFile)` | Cria várias definições de emprego. Observe validações, colisões e modo de commit. | — | `kernel/server/groups.lua:164` |
| CreatePlayer | `CreatePlayer(playerData, Offline)` | Monta objeto Player e métodos. Com Offline falso, integra status, sessão e eventos de carregamento. | `Player player` | `kernel/server/player.lua:791` |
| CreateSessionId | `CreateSessionId(entity)` | Cria um identificador de sessão utilizado no runtime. | `integer sessionId` | `kernel/server/main.lua:81` |
| CreateUseableItem | `CreateUseableItem(item, data)` | Registra o manipulador de uso de um item no catálogo de usáveis por nome. | — | `kernel/server/functions.lua:128` |
| CreateWeapons | `CreateWeapons(newWeapons)` | Registra ou atualiza armas na projeção gerenciada pelo runtime. | — | `kernel/server/weapons.lua:68` |
| DeleteCharacter | `DeleteCharacter(citizenid)` | Solicita a exclusão do personagem com as verificações de titularidade e armazenamento do Core. | `boolean success` | `kernel/server/player.lua:1629` |
| DeleteVehicle | `DeleteVehicle(vehicle)` | Desativa a persistência associada conforme o contexto e remove a entidade de veículo. | — | `kernel/server/functions.lua:453` |
| DisablePersistence | `DisablePersistence(vehicle)` | Pede desabilitação da persistência de uma entidade de veículo. | — | `kernel/server/vehicle_persistence_compat.lua:25` |
| EnablePersistence | `EnablePersistence(vehicle)` | Pede habilitação da persistência de uma entidade de veículo ao responsável configurado. | — | `kernel/server/vehicle_persistence_compat.lua:21` |
| ExploitBan | `ExploitBan(playerId, origin)` | Grava e aplica a reação administrativa prevista para uma violação identificada. Uso interno. | — | `kernel/server/functions.lua:366` |
| fetchSkills | `fetchSkills(source)` | Entrega a visão dos dados de skills ou solicita sua atualização, conforme o lado. | — | `kernel/server/skill/service.lua:464` |
| GenerateUniqueIdentifier | `GenerateUniqueIdentifier(type)` | Gera uma chave para o tipo suportado e consulta unicidade no armazenamento. | `string \| number UniqueVal unique value generated` | `kernel/server/player.lua:1659` |
| GetBucketObjects | `GetBucketObjects()` | Expõe a composição de mapas internos de jogadores e entidades por routing bucket. | `table`<br>`table` | `kernel/server/functions.lua:50` |
| GetCachedState | `GetCachedState(domain)` | Lê snapshot de sessão ou de mundo. Servidor distingue session:<source> e cliente distingue session ao encaminhar. | — | `kernel/server/session.lua:90` |
| GetCharacterPreviews | `GetCharacterPreviews()` | Entrega as definições normalizadas de prévia dos personagens. | — | `kernel/server/character_admin.lua:171` |
| GetCharacterSlotSettings | `GetCharacterSlotSettings()` | Lê as regras atuais do serviço de slots. | — | `kernel/server/character_slots.lua:344` |
| GetCharacterSlotState | `GetCharacterSlotState(source)` | Calcula o estado de slots para a conta do jogador, com liberados, usados e restrições do serviço. | — | `kernel/server/character_slots.lua:346` |
| GetCoreVersion | `GetCoreVersion(InvokingResource)` | Lê versão do core. A função pode usar o argumento para contexto de diagnóstico de quem consulta. | `string version` | `kernel/server/functions.lua:339` |
| getCurrentLevel | `getCurrentLevel(source, name)` | Consulta nível e faixa calculados para a skill. | — | `kernel/server/skill/service.lua:473` |
| getCurrentSkill | `getCurrentSkill(source, name)` | Lê o valor efetivo de uma skill, incluindo as composições configuradas. | — | `kernel/server/skill/service.lua:469` |
| GetDutyCountJob | `GetDutyCountJob(job)` | Conta em serviço para o emprego informado e entrega a lista associada. | `integer`<br>`Source[]` | `kernel/server/player_lookup.lua:107` |
| GetDutyCountType | `GetDutyCountType(type)` | Conta em serviço pelo tipo do emprego e entrega a lista associada. | `integer`<br>`Source[]` | `kernel/server/player_lookup.lua:127` |
| GetEntitiesInBucket | `GetEntitiesInBucket(bucket)` | Lista as entidades de um bucket cadastrado. | `boolean \| integer[]` | `kernel/server/functions.lua:119` |
| GetGang | `GetGang(name)` | Consulta uma definição de gangue pelo nome. | `Gang?` | `kernel/server/groups.lua:295` |
| GetGangs | `GetGangs()` | Consulta o catálogo de gangues carregado neste lado. | `table<string, Gang>` | `kernel/server/groups.lua:279` |
| GetGroupMembers | `GetGroupMembers(group, type)` | Consulta membros e graus associados com o grupo no armazenamento. | — | `kernel/server/functions.lua:442` |
| GetGroups | `GetGroups(source)` | Lê o conjunto normalizado de grupos do jogador. | `table<string, integer>` | `kernel/server/functions.lua:395` |
| GetJob | `GetJob(name)` | Consulta uma definição de emprego pelo nome. | `Job?` | `kernel/server/groups.lua:287` |
| GetJobs | `GetJobs()` | Consulta o catálogo de empregos carregado neste lado. | `table<string, Job>` | `kernel/server/groups.lua:272` |
| GetLocations | `GetLocations()` | Consulta a projeção compartilhada de localizações, com chave opcional. | `table<string, vector4>` | `kernel/server/main.lua:179` |
| GetManagedWeapons | `GetManagedWeapons()` | Retorna a vista do conjunto de armas gerenciadas. | — | `kernel/server/weapons.lua:87` |
| GetMetadata | `GetMetadata(identifier, metadata)` | Lê chave de metadata do personagem. | `any` | `kernel/server/player.lua:1345` |
| GetMoney | `GetMoney(identifier, moneyType)` | Lê saldo de um tipo de conta do personagem. | `boolean \| number amount or false if moneytype does not exist` | `kernel/server/player.lua:1577` |
| GetOfflinePlayer | `GetOfflinePlayer(citizenid)` | Carrega um objeto de personagem offline a partir do armazenamento sem iniciar sua sessão no jogo. | `Player? player if found in storage` | `kernel/server/player.lua:122` |
| GetPermission | `GetPermission(source)` | Retorna mapa das permissões que a configuração reconhece para o jogador. | `table<string, boolean>` | `kernel/server/functions.lua:238` |
| GetPlayer | `GetPlayer(source)` | Obtém o objeto de jogador pelo source ou identificador aceito pelo lookup. Ausência retorna nil. | `Player` | `kernel/server/player_lookup.lua:48` |
| GetPlayerByCitizenId | `GetPlayerByCitizenId(citizenid)` | Procura o objeto conectado pela chave persistente do personagem. | `Player?` | `kernel/server/player_lookup.lua:60` |
| GetPlayerByPhone | `GetPlayerByPhone(number)` | Procura jogador conectado pelo telefone do personagem. | `Player?` | `kernel/server/player_lookup.lua:84` |
| GetPlayerByUserId | `GetPlayerByUserId(userId)` | Procura objeto conectado pelo identificador de conta. | `Player?` | `kernel/server/player_lookup.lua:72` |
| GetPlayersData | `GetPlayersData()` | Lista PlayerData das instâncias conectadas. Pode conter dados pessoais ou administrativos. | `PlayerData[]` | `kernel/server/functions.lua:406` |
| GetPlayersInBucket | `GetPlayersInBucket(bucket)` | Lista os jogadores de um bucket cadastrado. | `Source[]\|boolean` | `kernel/server/functions.lua:99` |
| GetQBPlayers | `GetQBPlayers()` | Retorna o mapa de instâncias conectadas indexado por source. Trate como vista interna e não edite o mapa. | `table<Source, Player>` | `kernel/server/player_lookup.lua:97` |
| getSkillDefinitions | `getSkillDefinitions()` | Entrega as definições de skills e reputações cadastradas. | — | `kernel/server/skill/service.lua:623` |
| getSkillInfo | `getSkillInfo(name)` | Consulta os dados de definição da skill no catálogo deste lado. | — | `kernel/server/skill/service.lua:477` |
| GetSource | `GetSource(identifier)` | Resolve identificador para source conectado. Retorna zero quando não encontra. | `integer source of the player with the matching identifier or 0 if no player found` | `kernel/server/player_lookup.lua:16` |
| GetStatus | `GetStatus(source, key)` | Lê um status ou todo o snapshot quando aplicável. A sessão e o lado determinam a origem. | — | `kernel/server/status.lua:295` |
| GetStatusSnapshot | `GetStatusSnapshot(source)` | Lê a projeção dos status atuais, em formato próprio do produtor. | — | `kernel/server/status.lua:296` |
| GetUserId | `GetUserId(identifier)` | Consulta o identificador persistente da conta pela identificação fornecida. | `integer source of the player with the matching identifier or 0 if no player found` | `kernel/server/player_lookup.lua:32` |
| GetVehicleClass | `GetVehicleClass(model)` | Consulta a classe de um modelo de veículo, conforme o runtime de classificação. | `VehicleClass` | `kernel/server/main.lua:119` |
| GetVehicles | `GetVehicles(model)` | Consulta o cadastro completo ou um modelo no serviço autoritativo de veículos. | — | `kernel/server/vehicle_catalog.lua:323` |
| GetVehiclesByCategory | `GetVehiclesByCategory()` | Consulta o índice agrupado por categoria, conforme o lado. | `table<string, Vehicle[]>` | `kernel/server/main.lua:161` |
| GetVehiclesByHash | `GetVehiclesByHash(key)` | Consulta por hash de modelo ou retorna o índice por hash. | `table<number, Vehicle>` | `kernel/server/main.lua:154` |
| GetVehiclesByName | `GetVehiclesByName(key)` | Consulta por nome de modelo ou retorna o índice por nome, conforme o parâmetro. | `table<string, Vehicle>` | `kernel/server/main.lua:145` |
| GetVip | `GetVip(source)` | Consulta o benefício VIP ativo para o jogador, considerando o tier e a expiração. | — | `kernel/server/vip/service.lua:382` |
| GetVipXpMultiplier | `GetVipXpMultiplier(source)` | Consulta o multiplicador de experiência do VIP. O serviço usa o padrão sem benefício quando aplicável. | — | `kernel/server/vip/service.lua:386` |
| GetWeapons | `GetWeapons(key)` | Consulta a projeção compartilhada do catálogo de armas, com chave opcional. | `table<number, Weapon>` | `kernel/server/main.lua:170` |
| HasGroup | `HasGroup(source, filter)` | Compara os grupos associados ao jogador e os critérios de grau informados. | `boolean` | `kernel/server/functions.lua:386` |
| HasPermission | `HasPermission(source, permission)` | Verifica autorização ACE para o grupo ou lista de grupos informada. | `boolean` | `kernel/server/functions.lua:219` |
| HasPrimaryGroup | `HasPrimaryGroup(source, filter)` | Compara o grupo principal e os critérios de grau informados. | `boolean` | `kernel/server/functions.lua:376` |
| HasWeapon | `HasWeapon(nameOrHash)` | Consulta a presença de uma arma na projeção gerenciada. | — | `kernel/server/weapons.lua:98` |
| IsGradeBoss | `IsGradeBoss(group, grade)` | Consulta se o registro do grupo e grau tem a marca de chefia. | — | `kernel/server/functions.lua:436` |
| IsOptin | `IsOptin(source)` | Consulta se o jogador optou por receber comunicações de administração. | `boolean` | `kernel/server/functions.lua:251` |
| IsPlayerBanned | `IsPlayerBanned(source)` | Consulta ban por licença e expiração. Retorna indicador e, quando aplicável, mensagem de recusa. | `boolean`<br>`string? playerMessage` | `kernel/server/functions.lua:297` |
| IsPlayerLoaded | `IsPlayerLoaded(src)` | Consulta a condição de sessão carregada do jogador no servidor ou do jogador local no cliente. | — | `kernel/server/session.lua:89` |
| IsWhitelisted | `IsWhitelisted(source)` | Consulta a política de whitelist de ingresso aplicável ao jogador. | `boolean` | `kernel/server/functions.lua:147` |
| Login | `Login(source, citizenid, newData)` | Vincula source a personagem existente ou cria sessão a partir de novos dados, com verificação de conta, licença e slot. | `boolean success` | `kernel/server/player.lua:64` |
| Logout | `Logout(source)` | Persiste o personagem, publica unload e limpa a sessão em caso de saída voluntária bem-sucedida. | — | `kernel/server/player.lua:752` |
| Notify | `Notify(source, text, notifyType, duration, subTitle, notifyPosition, notifyStyle, notifyIcon, notifyIconColor)` | Entrega uma notificação normalizada. O servidor recebe o destinatário e o cliente usa o contexto local. | — | `kernel/server/functions.lua:326` |
| ReloadVehicles | `ReloadVehicles()` | Recarrega o catálogo persistido e projeta a atualização. | — | `kernel/server/vehicle_catalog.lua:327` |
| RemoveGang | `RemoveGang(gangName, commitToFile)` | Remove uma definição de gangue e propaga a mudança correspondente. | `boolean success`<br>`string message` | `kernel/server/groups.lua:248` |
| RemoveGangGrade | `RemoveGangGrade(name, grade, commitToFile)` | Remove um grau de gangue. | — | `kernel/server/groups.lua:413` |
| RemoveJob | `RemoveJob(jobName, commitToFile)` | Remove definição de emprego e dispara a projeção correspondente. | `boolean success`<br>`string message` | `kernel/server/groups.lua:203` |
| RemoveJobGrade | `RemoveJobGrade(name, grade, commitToFile)` | Remove um grau de emprego. | — | `kernel/server/groups.lua:394` |
| RemoveMoney | `RemoveMoney(identifier, moneyType, amount, reason)` | Debita um tipo de conta aceito se as regras de saldo permitirem. | `boolean success if money was removed` | `kernel/server/player.lua:1470` |
| RemovePermission | `RemovePermission(source, permission)` | Remove permissão ACE do jogador. Consulte o ramo sem grupo para a remoção ampla. | — | `kernel/server/functions.lua:198` |
| RemovePlayerFromGang | `RemovePlayerFromGang(citizenid, gangName)` | Remove o vínculo de gangue e trata a situação em que era a gangue principal. | `boolean success`<br>`ErrorResult? errorResult` | `kernel/server/player.lua:563` |
| RemovePlayerFromJob | `RemovePlayerFromJob(citizenid, jobName)` | Remove vínculo de emprego e trata a situação em que era o emprego principal. | `boolean success`<br>`ErrorResult? errorResult` | `kernel/server/player.lua:340` |
| RemoveVehicle | `RemoveVehicle(model)` | Remove modelo do catálogo e atualiza a projeção. | — | `kernel/server/vehicle_catalog.lua:329` |
| RemoveWeapon | `RemoveWeapon(nameOrHash)` | Retira arma da projeção gerenciada. | — | `kernel/server/weapons.lua:81` |
| Save | `Save(source)` | Grava o jogador conectado com lock, validação de sessão, regras de posição e retries. | `boolean success` | `kernel/server/player.lua:1160` |
| SaveAllPlayers | `SaveAllPlayers(reason)` | Solicita snapshots e percorre os jogadores conectados. Retorna sucesso, quantidade salva e quantidade de falhas. | `boolean success`<br>`integer saved`<br>`integer failed` | `kernel/server/player.lua:1225` |
| SaveOffline | `SaveOffline(playerData)` | Grava os dados fornecidos para um personagem offline, sob lock por citizenid. | `boolean success` | `kernel/server/player.lua:1204` |
| SearchPlayers | `SearchPlayers(filters)` | Busca entidades de personagem por filtros suportados pelo storage. | `Player[]` | `kernel/server/functions.lua:428` |
| SetCharacterSlotSettings | `SetCharacterSlotSettings(value)` | Valida e grava ajustes das regras de slots. | — | `kernel/server/character_slots.lua:345` |
| SetCharacterSlotUnlocked | `SetCharacterSlotUnlocked(source, slot, unlocked)` | Ajusta explicitamente a liberação de um slot específico com as validações do serviço. | — | `kernel/server/character_slots.lua:349` |
| SetCharInfo | `SetCharInfo(identifier, charInfo, value)` | Altera um campo de identidade de personagem em charinfo. | — | `kernel/server/player.lua:1374` |
| SetEntityBucket | `SetEntityBucket(entity, bucket)` | Aplica routing bucket de entidade e atualiza o registro local. | `boolean` | `kernel/server/functions.lua:79` |
| SetGang | `SetGang(identifier, gangName, grade)` | Aplica a gangue e o grau conforme o catálogo e o Player. | `boolean success if gang was set`<br>`ErrorResult? errorResult` | `kernel/server/player.lua:391` |
| SetHunger | `SetHunger(source, value)` | Define a fome por meio do produtor de status. | — | `kernel/server/inventory/consumables.lua:131` |
| setHunger | `setHunger(source, value)` | Alias de SetHunger. | — | `kernel/server/inventory/consumables.lua:135` |
| SetJob | `SetJob(identifier, jobName, grade)` | Aplica emprego e grau conforme o catálogo e a política de filiação do Player. | `boolean success if job was set`<br>`ErrorResult? errorResult` | `kernel/server/player.lua:137` |
| SetJobDuty | `SetJobDuty(identifier, onDuty)` | Altera o estado em serviço do jogador e emite a atualização de emprego. | — | `kernel/server/player.lua:180` |
| SetMetadata | `SetMetadata(identifier, metadata, value)` | Atualiza uma chave de metadata do personagem e sincroniza o fluxo correspondente. | — | `kernel/server/player.lua:1292` |
| SetMoney | `SetMoney(identifier, moneyType, amount, reason)` | Define valor da conta conforme os limites e políticas do núcleo. | `boolean success if money was set` | `kernel/server/player.lua:1527` |
| SetPlayerBucket | `SetPlayerBucket(source, bucket)` | Aplica routing bucket de jogador e atualiza o registro local. | `boolean` | `kernel/server/functions.lua:65` |
| SetPlayerData | `SetPlayerData(identifier, key, value)` | Atribui um campo de primeiro nível no PlayerData conforme a API de jogador. | — | `kernel/server/player.lua:1262` |
| SetPlayerPrimaryGang | `SetPlayerPrimaryGang(citizenid, gangName)` | Escolhe a gangue principal do personagem entre as filiações aplicáveis. | `boolean success`<br>`ErrorResult? errorResult` | `kernel/server/player.lua:437` |
| SetPlayerPrimaryJob | `SetPlayerPrimaryJob(citizenid, jobName)` | Escolhe o emprego principal entre as filiações aplicáveis. | `boolean success`<br>`ErrorResult? errorResult` | `kernel/server/player.lua:222` |
| SetStatus | `SetStatus(source, key, value)` | Define um status aceito pelo produtor. Os valores passam por normalização e pelo estado da sessão. | — | `kernel/server/status.lua:297` |
| SetThirst | `SetThirst(source, value)` | Define a sede por meio do produtor de status. | — | `kernel/server/inventory/consumables.lua:133` |
| setThirst | `setThirst(source, value)` | Alias de SetThirst. | — | `kernel/server/inventory/consumables.lua:137` |
| SetVehicleCatalog | `SetVehicleCatalog(vehicles)` | Atualiza os índices de veículos de runtime. Edição ou persistência de cadastro passa pelo serviço de catálogo. | — | `kernel/server/main.lua:133` |
| SetVehicles | `SetVehicles(vehicles)` | Alias de SetVehicleCatalog. Atualiza os índices do catálogo usados pelo runtime. | — | `kernel/server/main.lua:132` |
| ToggleOptin | `ToggleOptin(source)` | Alterna a opção de administração mantida no estado do jogador, quando autorizada. | — | `kernel/server/functions.lua:263` |
| UnlockCharacterSlots | `UnlockCharacterSlots(source, amount)` | Tenta liberar a quantidade solicitada de slots para a conta. | — | `kernel/server/character_slots.lua:348` |
| UpdatePlayerData | `UpdatePlayerData(identifier)` | Publica a vista do PlayerData atual. A publicação não confirma persistência. | — | `kernel/server/player.lua:1277` |
| updateSkill | `updateSkill(source, name, amount, context)` | Aplica alteração de experiência conforme o serviço e o contexto. No cliente, passa pelo runtime e sua sincronização. | — | `kernel/server/skill/service.lua:460` |
| UpsertGangData | `UpsertGangData(name, data, commitToFile)` | Inclui ou atualiza os campos de uma definição de gangue. | — | `kernel/server/groups.lua:332` |
| UpsertGangGrade | `UpsertGangGrade(name, grade, data, commitToFile)` | Inclui ou atualiza um grau de gangue no catálogo. | — | `kernel/server/groups.lua:375` |
| UpsertJobData | `UpsertJobData(name, data, commitToFile)` | Inclui ou atualiza os campos de uma definição de emprego. | — | `kernel/server/groups.lua:304` |
| UpsertJobGrade | `UpsertJobGrade(name, grade, data, commitToFile)` | Inclui ou atualiza um grau de emprego no catálogo. | — | `kernel/server/groups.lua:355` |
| UpsertVehicle | `UpsertVehicle(data)` | Valida os dados do veículo e inclui ou atualiza o registro do catálogo. | — | `kernel/server/vehicle_catalog.lua:328` |

### Cliente

| Export | Assinatura Lua | Finalidade | Retorno declarado | Referência |
| --- | --- | --- | --- | --- |
| AddStatus | `AddStatus(key, value)` | Soma um delta a um status aceito. | — | `kernel/client/status.lua:475` |
| AddStatuses | `AddStatuses(values)` | Aplica deltas para várias chaves reconhecidas. | — | `kernel/client/status.lua:476` |
| fetchSkills | `fetchSkills()` | Entrega a visão dos dados de skills ou solicita sua atualização, conforme o lado. | — | `kernel/client/skill/runtime.lua:132` |
| FlushStatusSnapshot | `FlushStatusSnapshot(reason)` | Solicita envio do snapshot cliente com o motivo aceito no fluxo de status. | — | `kernel/client/status.lua:477` |
| GetCachedState | `GetCachedState(domain)` | Lê snapshot de sessão ou de mundo. Servidor distingue session:<source> e cliente distingue session ao encaminhar. | — | `kernel/client/session.lua:72` |
| getCurrentLevel | `getCurrentLevel(name)` | Consulta nível e faixa calculados para a skill. | — | `kernel/client/skill/runtime.lua:134` |
| getCurrentSkill | `getCurrentSkill(name)` | Lê o valor efetivo de uma skill, incluindo as composições configuradas. | — | `kernel/client/skill/runtime.lua:133` |
| GetGang | `GetGang(name)` | Consulta uma definição de gangue pelo nome. | `Gang?` | `kernel/client/groups.lua:37` |
| GetGangs | `GetGangs()` | Consulta o catálogo de gangues carregado neste lado. | `table<string, Gang>` | `kernel/client/groups.lua:21` |
| GetGroups | `GetGroups()` | Lê o conjunto normalizado de grupos do jogador. | `table<string, integer>` | `kernel/client/functions.lua:76` |
| GetJob | `GetJob(name)` | Consulta uma definição de emprego pelo nome. | `Job?` | `kernel/client/groups.lua:29` |
| GetJobs | `GetJobs()` | Consulta o catálogo de empregos carregado neste lado. | `table<string, Job>` | `kernel/client/groups.lua:14` |
| GetLocations | `GetLocations()` | Consulta a projeção compartilhada de localizações, com chave opcional. | `table<string, vector4>` | `kernel/client/main.lua:96` |
| GetPlayerData | `GetPlayerData()` | Lê o PlayerData local no cliente. Para recursos novos, consulte pr_lib.framework. | `PlayerData? playerData` | `kernel/client/functions.lua:52` |
| getSkillInfo | `getSkillInfo(name)` | Consulta os dados de definição da skill no catálogo deste lado. | — | `kernel/client/skill/runtime.lua:137` |
| GetStatus | `GetStatus(key)` | Lê um status ou todo o snapshot quando aplicável. A sessão e o lado determinam a origem. | — | `kernel/client/status.lua:472` |
| GetStatusSnapshot | `GetStatusSnapshot()` | Lê a projeção dos status atuais, em formato próprio do produtor. | — | `kernel/client/status.lua:473` |
| GetVehiclesByCategory | `GetVehiclesByCategory()` | Consulta o índice agrupado por categoria, conforme o lado. | `table<string, Vehicle[]>` | `kernel/client/main.lua:76` |
| GetVehiclesByHash | `GetVehiclesByHash(key)` | Consulta por hash de modelo ou retorna o índice por hash. | `table<number, Vehicle>` | `kernel/client/main.lua:68` |
| GetVehiclesByName | `GetVehiclesByName(key)` | Consulta por nome de modelo ou retorna o índice por nome, conforme o parâmetro. | `table<string, Vehicle>` | `kernel/client/main.lua:58` |
| GetWeapons | `GetWeapons(key)` | Consulta a projeção compartilhada do catálogo de armas, com chave opcional. | `table<number, Weapon>` | `kernel/client/main.lua:86` |
| HasGroup | `HasGroup(filter)` | Compara os grupos associados ao jogador e os critérios de grau informados. | `boolean` | `kernel/client/functions.lua:68` |
| HasPrimaryGroup | `HasPrimaryGroup(filter)` | Compara o grupo principal e os critérios de grau informados. | `boolean` | `kernel/client/functions.lua:60` |
| IsPlayerLoaded | `IsPlayerLoaded()` | Consulta a condição de sessão carregada do jogador no servidor ou do jogador local no cliente. | — | `kernel/client/session.lua:71` |
| Notify | `Notify(text, notifyType, duration, subTitle, notifyPosition, notifyStyle, notifyIcon, notifyIconColor)` | Entrega uma notificação normalizada. O servidor recebe o destinatário e o cliente usa o contexto local. | — | `kernel/client/functions.lua:45` |
| OpenMeiCreator | `OpenMeiCreator()` | Abre a interface cliente de criação de MEI. A operação de negócio ainda é verificada pelo servidor. | — | `kernel/client/menu/mei.lua:150` |
| OpenMEICreator | `OpenMEICreator()` | Alias de OpenMeiCreator. Abre a interface de criação de MEI. | — | `kernel/client/menu/mei.lua:154` |
| PublishClientContext | `PublishClientContext(values)` | Alimenta o snapshot de contexto no produtor cliente. | — | `kernel/client/bridge_cache.lua:111` |
| RefreshClientContext | `RefreshClientContext(reason)` | Reconstrói a vista cliente de contexto a partir das fontes do produtor. | — | `kernel/client/bridge_cache.lua:115` |
| SetStatus | `SetStatus(key, value)` | Define um status aceito pelo produtor. Os valores passam por normalização e pelo estado da sessão. | — | `kernel/client/status.lua:474` |
| updateSkill | `updateSkill(name, amount)` | Aplica alteração de experiência conforme o serviço e o contexto. No cliente, passa pelo runtime e sua sincronização. | — | `kernel/client/skill/runtime.lua:131` |
| useBandage | `useBandage(data, slot)` | Entrada cliente para usar bandagem no contexto AutoMedic, com dados e slot da ação. | — | `kernel/client/automedic/runtime.lua:551` |


## Bootstrap, diagnóstico e protocolos

O travessão na coluna de retorno indica que a definição não foi acompanhada de anotação Lua de retorno. Em caso de dúvida, siga o corpo indicado na referência. Os gateways e a admissão são consumidos pelo PR. Verifique lado e geração. Hooks internos dependem da configuração e da identidade do recurso proprietário.

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| ForgeRuntimeStatus | `ForgeRuntimeStatus()` | Diagnóstico do estado da ativação do runtime. Registra a fase e a disponibilidade conforme o runtime do lado. | `kernel/pr_integration/core_activation_runtime.lua:50` |
| ForgePrConsumerState | — | Ponto de bootstrap usado pelo PR para consultar a admissão do consumidor. | `kernel/entry/consumer_admission_binding.lua:6` |
| ForgePrDescribe | `ForgePrDescribe()` | Anuncia protocolo, geração, lado e grupos de funções disponíveis ao PR admitido. | `kernel/compat/qbx/pr_native_api.lua:40` |
| ForgePrCall | `ForgePrCall(epoch, group, name, ...)` | Encaminha operação da família de API Forge para o PR admitido, com checagem de fase, identidade e geração. | `kernel/compat/qbx/pr_native_api.lua:41` |
| ForgeQbxCompatDescribe | `ForgeQbxCompatDescribe()` | Informa catálogo e geração do gateway de compatibilidade QBX. | `kernel/compat/qbx/gateway_binding.lua:22` |
| ForgeQbxCompatCall | `ForgeQbxCompatCall(epoch, name, caller, ...)` | Executa nome do contrato QBX pelo gateway com geração e identidade do solicitante. | `kernel/compat/qbx/gateway_binding.lua:22` |
| ForgeQbxCompatQBDescribe | `ForgeQbxCompatQBDescribe()` | Informa catálogo e geração do gateway de compatibilidade QB. | `kernel/compat/qbx/gateway_binding.lua:23` |
| ForgeQbxCompatQBCall | `ForgeQbxCompatQBCall(epoch, name, caller, ...)` | Executa nome do contrato QB pelo gateway com geração e identidade do solicitante. | `kernel/compat/qbx/gateway_binding.lua:23` |
| registerHook | — | Pede registro de hook interno com identidade do recurso chamador e propriedade. | `kernel/server/support_context.lua:74` |
| removeHooks | — | Pede remoção de hooks pertencentes ao chamador. | `kernel/server/support_context.lua:74` |

### Entregas adicionais — Servidor

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| getLocale | — | Entrega a informação de locale do contexto de importação correspondente ao lado. | `kernel/server/runtime_import_context.lua:123` |
| GetCachedPlayerPosture | `GetCachedPlayerPosture(src)` | Entrega cópia do estado de postura do jogador publicado pelo produtor. | `kernel/posture/server.lua:102` |

### Entregas adicionais — Cliente

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| getLocale | — | Entrega a informação de locale do contexto de importação correspondente ao lado. | `kernel/client/locale_context.lua:100` |
| GetCachedPlayerPosture | `GetCachedPlayerPosture(id)` | Entrega cópia do estado de postura do jogador publicado pelo produtor. | `kernel/posture/client.lua:120` |

## Compatibilidade do QB

A fachada QB usa o próprio namespace e seu destino é o mesmo grafo. `SetField` é descrito como export do recurso na ligação QB. Os outros contratos da tabela são nomes da fachada. Na base atual, a configuração de aliases reserva a entrega pública QB/QBX ao PR Bridge.

### kernel/compat/qb/server_functions.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| AddItem | `AddItem(itemName, item)` | Adiciona uma definição ao catálogo de itens do QB legado. Para itens do personagem, use a interface de inventário do PR. | `kernel/compat/qb/server_functions.lua:164` |
| UpdateItem | `UpdateItem(itemName, item)` | Altera uma definição de item do catálogo QB. | `kernel/compat/qb/server_functions.lua:183` |
| AddItems | `AddItems(items)` | Adiciona várias definições ao catálogo QB. | `kernel/compat/qb/server_functions.lua:220` |
| RemoveItem | `RemoveItem(itemName)` | Remove uma definição de item do catálogo QB. | `kernel/compat/qb/server_functions.lua:242` |
| AddJob | `AddJob(jobName, job)` | Cria definição de emprego via fachada QB. | `kernel/compat/qb/server_functions.lua:266` |
| AddJobs | `AddJobs(jobs)` | Cria definições de emprego em lote via fachada QB. | `kernel/compat/qb/server_functions.lua:292` |
| UpdateJob | `UpdateJob(jobName, job)` | Atualiza definição de emprego via fachada QB. | `kernel/compat/qb/server_functions.lua:316` |
| AddGang | `AddGang(gangName, gang)` | Cria definição de gangue via fachada QB. | `kernel/compat/qb/server_functions.lua:340` |
| UpdateGang | `UpdateGang(gangName, gang)` | Atualiza definição de gangue via fachada QB. | `kernel/compat/qb/server_functions.lua:364` |
| AddGangs | `AddGangs(gangs)` | Cria definições de gangue em lote via fachada QB. | `kernel/compat/qb/server_functions.lua:390` |
| RemoveJob | Ver ligação em `kernel/server/groups.lua` | Remove definição de emprego e dispara a projeção correspondente. | `kernel/compat/qb/server_functions.lua:395` |
| RemoveGang | Ver ligação em `kernel/server/groups.lua` | Remove uma definição de gangue e propaga a mudança correspondente. | `kernel/compat/qb/server_functions.lua:400` |
| SetMethod | `SetMethod(methodName, handler)` | Adiciona método de compatibilidade à instância de jogador selecionada. | `kernel/compat/qb/server_functions.lua:502` |
| SetField | `SetField(fieldName, data)` | Define campo complementar na estrutura do jogador através da compatibilidade QB. | `kernel/compat/qb/server_functions.lua:523` |

### kernel/compat/qb/server_main.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| GetCoreObject | `GetCoreObject()` | Devolve a fachada QB legada, com Functions, Shared e seus contratos. | `kernel/compat/qb/server_main.lua:145` |

### kernel/compat/qb/client_main.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| GetCoreObject | `GetCoreObject()` | Devolve a fachada QB legada, com Functions, Shared e seus contratos. | `kernel/compat/qb/client_main.lua:121` |

### kernel/compat/qb/client_drawtext.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| DrawText | `DrawText(text, position)` | Mostra texto da interface QB legada pelo provedor de UI. | `kernel/compat/qb/client_drawtext.lua:72` |
| ChangeText | `ChangeText(text, position)` | Troca o texto já apresentado pelo provedor de UI. | `kernel/compat/qb/client_drawtext.lua:74` |
| HideText | `HideText()` | Oculta o texto da fachada legada. | `kernel/compat/qb/client_drawtext.lua:76` |
| KeyPressed | `KeyPressed()` | Aciona o tratamento visual da tecla na interface de texto da fachada. | `kernel/compat/qb/client_drawtext.lua:78` |

### Como localizar a operação equivalente

- As operações de jogador, saldo, emprego, gangue, status e permissões que o adaptador anuncia usam o mapa explícito de `kernel/server/framework_backend.lua:3`. A nomenclatura pública do consumidor é especificada em `resources/[pierre]/pr_bridge/bridge/frameworks/forge/consumer_schema.lua`.
- O grupo `core` do protocolo nativo anuncia `GetVehiclesByHash`, `GetJobs` e `GetGangs` nos dois lados. No servidor também inclui `EnablePersistence` e `DisablePersistence`. Este grupo é consumido pelo adaptador. Os métodos comuns de catálogo do consumidor incluem `pr_lib.framework.GetFrameworkJobs` e `GetFrameworkGangs`.
- O grupo `inventory` do protocolo anuncia no servidor `GetPlayer`, `GetPlayersData`, `CanUseItem`, `GetGroups` e `IsGradeBoss`. São consultas para a integração do provedor. Para operações de slot, use `pr_lib.inventory`.
- O grupo `native` pode carregar `GetCoreObject` quando o provedor está autorizado a expô-lo. A aplicação do dia a dia usa a família normalizada do PR. Forçar a fachada QB para ganhar acesso a um método interno acopla o script à compatibilidade.
- Serviços internos como a gravação de personagem, o cadastro de hooks e a emissão de status de runtime têm finalidade própria. Antes de depender de uma API sem equivalente normalizado, documente a capacidade exigida e a direção do contrato no PR Bridge.

## Catálogo QBX roteado pelo Bridge

O destino é resolvido contra o grafo conforme o lado. As finalidades constam nas tabelas principais.

| Lado | Alias | Destino no grafo | Linha em `kernel/compat/qbx/export_catalog.lua` |
| --- | --- | --- | --- |
| server | GetCharacterSlotSettings | `PlayerCore.Characters.Slots.Exports.GetCharacterSlotSettings` | 3 |
| server | SetCharacterSlotSettings | `PlayerCore.Characters.Slots.Exports.SetCharacterSlotSettings` | 4 |
| server | GetCharacterSlotState | `PlayerCore.Characters.Slots.Exports.GetCharacterSlotState` | 5 |
| server | CanUnlockCharacterSlots | `PlayerCore.Characters.Slots.Exports.CanUnlockCharacterSlots` | 6 |
| server | UnlockCharacterSlots | `PlayerCore.Characters.Slots.Exports.UnlockCharacterSlots` | 7 |
| server | SetCharacterSlotUnlocked | `PlayerCore.Characters.Slots.Exports.SetCharacterSlotUnlocked` | 8 |
| server | GetSource | `PlayerCore.Lookup.GetSource` | 9 |
| server | GetUserId | `PlayerCore.Lookup.GetUserId` | 10 |
| server | GetPlayer | `PlayerCore.Lookup.GetPlayer` | 11 |
| server | GetPlayerByCitizenId | `PlayerCore.Lookup.GetPlayerByCitizenId` | 12 |
| server | GetPlayerByUserId | `PlayerCore.Lookup.GetPlayerByUserId` | 13 |
| server | GetPlayerByPhone | `PlayerCore.Lookup.GetPlayerByPhone` | 14 |
| server | GetQBPlayers | `PlayerCore.Lookup.GetQBPlayers` | 15 |
| server | GetDutyCountJob | `PlayerCore.Lookup.GetDutyCountJob` | 16 |
| server | GetDutyCountType | `PlayerCore.Lookup.GetDutyCountType` | 17 |
| server | GetBucketObjects | `PlayerCore.Lifecycle.Functions.Exports.GetBucketObjects` | 18 |
| server | SetPlayerBucket | `PlayerCore.Lifecycle.Functions.Exports.SetPlayerBucket` | 19 |
| server | SetEntityBucket | `PlayerCore.Lifecycle.Functions.Exports.SetEntityBucket` | 20 |
| server | GetPlayersInBucket | `PlayerCore.Lifecycle.Functions.Exports.GetPlayersInBucket` | 21 |
| server | GetEntitiesInBucket | `PlayerCore.Lifecycle.Functions.Exports.GetEntitiesInBucket` | 22 |
| server | CreateUseableItem | `PlayerCore.Lifecycle.Functions.Exports.CreateUseableItem` | 23 |
| server | CanUseItem | `PlayerCore.Lifecycle.Functions.Exports.CanUseItem` | 24 |
| server | IsWhitelisted | `PlayerCore.Lifecycle.Functions.Exports.IsWhitelisted` | 25 |
| server | AddPermission | `PlayerCore.Lifecycle.Functions.Exports.AddPermission` | 26 |
| server | RemovePermission | `PlayerCore.Lifecycle.Functions.Exports.RemovePermission` | 27 |
| server | HasPermission | `PlayerCore.Lifecycle.Functions.Exports.HasPermission` | 28 |
| server | GetPermission | `PlayerCore.Lifecycle.Functions.Exports.GetPermission` | 29 |
| server | IsOptin | `PlayerCore.Lifecycle.Functions.Exports.IsOptin` | 30 |
| server | ToggleOptin | `PlayerCore.Lifecycle.Functions.Exports.ToggleOptin` | 31 |
| server | IsPlayerBanned | `PlayerCore.Lifecycle.Functions.Exports.IsPlayerBanned` | 32 |
| server | Notify | `PlayerCore.Lifecycle.Functions.Exports.Notify` | 33 |
| server | GetCoreVersion | `PlayerCore.Lifecycle.Functions.Exports.GetCoreVersion` | 34 |
| server | ExploitBan | `PlayerCore.Lifecycle.Functions.Exports.ExploitBan` | 35 |
| server | HasPrimaryGroup | `PlayerCore.Lifecycle.Functions.Exports.HasPrimaryGroup` | 36 |
| server | HasGroup | `PlayerCore.Lifecycle.Functions.Exports.HasGroup` | 37 |
| server | GetGroups | `PlayerCore.Lifecycle.Functions.Exports.GetGroups` | 38 |
| server | GetPlayersData | `PlayerCore.Lifecycle.Functions.Exports.GetPlayersData` | 39 |
| server | SearchPlayers | `PlayerCore.Lifecycle.Functions.Exports.SearchPlayers` | 40 |
| server | IsGradeBoss | `PlayerCore.Lifecycle.Functions.Exports.IsGradeBoss` | 41 |
| server | GetGroupMembers | `PlayerCore.Lifecycle.Functions.Exports.GetGroupMembers` | 42 |
| server | DeleteVehicle | `PlayerCore.Lifecycle.Functions.Exports.DeleteVehicle` | 43 |
| server | CreateJob | `PlayerCore.Groups.CreateJob` | 44 |
| server | CreateJobs | `PlayerCore.Groups.CreateJobs` | 45 |
| server | RemoveJob | `PlayerCore.Groups.RemoveJob` | 46 |
| server | CreateGangs | `PlayerCore.Groups.CreateGangs` | 47 |
| server | RemoveGang | `PlayerCore.Groups.RemoveGang` | 48 |
| server | GetJobs | `PlayerCore.Groups.GetJobs` | 49 |
| server | GetGangs | `PlayerCore.Groups.GetGangs` | 50 |
| server | GetJob | `PlayerCore.Groups.GetJob` | 51 |
| server | GetGang | `PlayerCore.Groups.GetGang` | 52 |
| server | UpsertJobData | `PlayerCore.Groups.UpsertJobData` | 53 |
| server | UpsertGangData | `PlayerCore.Groups.UpsertGangData` | 54 |
| server | UpsertJobGrade | `PlayerCore.Groups.UpsertJobGrade` | 55 |
| server | UpsertGangGrade | `PlayerCore.Groups.UpsertGangGrade` | 56 |
| server | RemoveJobGrade | `PlayerCore.Groups.RemoveJobGrade` | 57 |
| server | RemoveGangGrade | `PlayerCore.Groups.RemoveGangGrade` | 58 |
| server | CreateSessionId | `PlayerCore.Runtime.Main.Exports.CreateSessionId` | 59 |
| server | GetVehicleClass | `PlayerCore.Runtime.Main.Exports.GetVehicleClass` | 60 |
| server | SetVehicles | `PlayerCore.Runtime.Main.Exports.SetVehicles` | 61 |
| server | SetVehicleCatalog | `PlayerCore.Runtime.Main.Exports.SetVehicleCatalog` | 62 |
| server | GetVehiclesByName | `PlayerCore.Runtime.Main.Exports.GetVehiclesByName` | 63 |
| server | GetVehiclesByHash | `PlayerCore.Runtime.Main.Exports.GetVehiclesByHash` | 64 |
| server | GetVehiclesByCategory | `PlayerCore.Runtime.Main.Exports.GetVehiclesByCategory` | 65 |
| server | GetWeapons | `PlayerCore.Runtime.Main.Exports.GetWeapons` | 66 |
| server | GetLocations | `PlayerCore.Runtime.Main.Exports.GetLocations` | 67 |
| server | Login | `PlayerCore.Players.Login` | 68 |
| server | GetOfflinePlayer | `PlayerCore.Players.GetOfflinePlayer` | 69 |
| server | SetJob | `PlayerCore.Players.SetJob` | 70 |
| server | SetJobDuty | `PlayerCore.Players.SetJobDuty` | 71 |
| server | SetPlayerPrimaryJob | `PlayerCore.Players.SetPlayerPrimaryJob` | 72 |
| server | AddPlayerToJob | `PlayerCore.Players.AddPlayerToJob` | 73 |
| server | RemovePlayerFromJob | `PlayerCore.Players.RemovePlayerFromJob` | 74 |
| server | SetGang | `PlayerCore.Players.SetGang` | 75 |
| server | SetPlayerPrimaryGang | `PlayerCore.Players.SetPlayerPrimaryGang` | 76 |
| server | AddPlayerToGang | `PlayerCore.Players.AddPlayerToGang` | 77 |
| server | RemovePlayerFromGang | `PlayerCore.Players.RemovePlayerFromGang` | 78 |
| server | Logout | `PlayerCore.Players.Logout` | 79 |
| server | CreatePlayer | `PlayerCore.Players.CreatePlayer` | 80 |
| server | Save | `PlayerCore.Players.Save` | 81 |
| server | SaveOffline | `PlayerCore.Players.SaveOffline` | 82 |
| server | SaveAllPlayers | `PlayerCore.Players.SaveAllPlayers` | 83 |
| server | SetPlayerData | `PlayerCore.Players.SetPlayerData` | 84 |
| server | UpdatePlayerData | `PlayerCore.Players.UpdatePlayerData` | 85 |
| server | SetMetadata | `PlayerCore.Players.SetMetadata` | 86 |
| server | GetMetadata | `PlayerCore.Players.GetMetadata` | 87 |
| server | SetCharInfo | `PlayerCore.Players.SetCharInfo` | 88 |
| server | AddMoney | `PlayerCore.Players.AddMoney` | 89 |
| server | RemoveMoney | `PlayerCore.Players.RemoveMoney` | 90 |
| server | SetMoney | `PlayerCore.Players.SetMoney` | 91 |
| server | GetMoney | `PlayerCore.Players.GetMoney` | 92 |
| server | DeleteCharacter | `PlayerCore.Players.DeleteCharacter` | 93 |
| server | GenerateUniqueIdentifier | `PlayerCore.Players.GenerateUniqueIdentifier` | 94 |
| server | IsPlayerLoaded | `PlayerCore.Producers.Session.Exports.IsPlayerLoaded` | 95 |
| server | GetCachedState | `PlayerCore.Producers.Session.Exports.GetCachedState` | 96 |
| server | GetStatus | `PlayerCore.Producers.Status.Exports.GetStatus` | 97 |
| server | GetStatusSnapshot | `PlayerCore.Producers.Status.Exports.GetStatusSnapshot` | 98 |
| server | SetStatus | `PlayerCore.Producers.Status.Exports.SetStatus` | 99 |
| server | AddStatus | `PlayerCore.Producers.Status.Exports.AddStatus` | 100 |
| server | AddStatuses | `PlayerCore.Producers.Status.Exports.AddStatuses` | 101 |
| server | EnablePersistence | `Parts.Vehicles.Helpers.Persistence.Exports.EnablePersistence` | 102 |
| server | DisablePersistence | `Parts.Vehicles.Helpers.Persistence.Exports.DisablePersistence` | 103 |
| server | CreateWeapons | `PlayerCore.Runtime.Weapons.Exports.CreateWeapons` | 104 |
| server | RemoveWeapon | `PlayerCore.Runtime.Weapons.Exports.RemoveWeapon` | 105 |
| server | GetManagedWeapons | `PlayerCore.Runtime.Weapons.Exports.GetManagedWeapons` | 106 |
| server | HasWeapon | `PlayerCore.Runtime.Weapons.Exports.HasWeapon` | 107 |
| client | PublishClientContext | `Central.Parts.Producers.Cache.Exports.PublishClientContext` | 108 |
| client | RefreshClientContext | `Central.Parts.Producers.Cache.Exports.RefreshClientContext` | 109 |
| client | Notify | `Central.Parts.Legacy.Functions.Exports.Notify` | 110 |
| client | GetPlayerData | `Central.Parts.Legacy.Functions.Exports.GetPlayerData` | 111 |
| client | HasPrimaryGroup | `Central.Parts.Legacy.Functions.Exports.HasPrimaryGroup` | 112 |
| client | HasGroup | `Central.Parts.Legacy.Functions.Exports.HasGroup` | 113 |
| client | GetGroups | `Central.Parts.Legacy.Functions.Exports.GetGroups` | 114 |
| client | GetJobs | `Central.Parts.Legacy.Groups.Exports.GetJobs` | 115 |
| client | GetGangs | `Central.Parts.Legacy.Groups.Exports.GetGangs` | 116 |
| client | GetJob | `Central.Parts.Legacy.Groups.Exports.GetJob` | 117 |
| client | GetGang | `Central.Parts.Legacy.Groups.Exports.GetGang` | 118 |
| client | GetVehiclesByName | `Central.Parts.Runtime.Main.Exports.GetVehiclesByName` | 119 |
| client | GetVehiclesByHash | `Central.Parts.Runtime.Main.Exports.GetVehiclesByHash` | 120 |
| client | GetVehiclesByCategory | `Central.Parts.Runtime.Main.Exports.GetVehiclesByCategory` | 121 |
| client | GetWeapons | `Central.Parts.Runtime.Main.Exports.GetWeapons` | 122 |
| client | GetLocations | `Central.Parts.Runtime.Main.Exports.GetLocations` | 123 |
| client | IsPlayerLoaded | `Central.Parts.Producers.Session.Exports.IsPlayerLoaded` | 124 |
| client | GetCachedState | `Central.Parts.Producers.Session.Exports.GetCachedState` | 125 |
| client | GetStatus | `Central.Parts.Producers.Status.Exports.GetStatus` | 126 |
| client | GetStatusSnapshot | `Central.Parts.Producers.Status.Exports.GetStatusSnapshot` | 127 |
| client | SetStatus | `Central.Parts.Producers.Status.Exports.SetStatus` | 128 |
| client | AddStatus | `Central.Parts.Producers.Status.Exports.AddStatus` | 129 |
| client | AddStatuses | `Central.Parts.Producers.Status.Exports.AddStatuses` | 130 |
| client | FlushStatusSnapshot | `Central.Parts.Producers.Status.Exports.FlushStatusSnapshot` | 131 |

## Declarações em fontes antigas ou fora da publicação principal

As árvores antigas `client/`, `server/` e `shared/` não estão declaradas como entradas do manifesto vigente. Compare com o registro em `kernel/`. Por exemplo, `OpenMeiCreator` aparece em arquivo servidor antigo e tem implementação publicada pelo grafo cliente atual.

### client/automedic/main.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| useBandage | `useBandage(data, slot)` | Entrada cliente para usar bandagem no contexto AutoMedic, com dados e slot da ação. | `client/automedic/main.lua:466` |

### client/menu/menu_mei.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| OpenMeiCreator | `OpenMeiCreator()` | Abre a interface cliente de criação de MEI. A operação de negócio ainda é verificada pelo servidor. | `client/menu/menu_mei.lua:147` |
| OpenMEICreator | `OpenMEICreator()` | Alias de OpenMeiCreator. Abre a interface de criação de MEI. | `client/menu/menu_mei.lua:151` |

### client/posture.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| GetCachedPlayerPosture | `GetCachedPlayerPosture(id)` | Entrega cópia do estado de postura do jogador publicado pelo produtor. | `client/posture.lua:118` |

### client/skills.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| updateSkill | `updateSkill(name, amount)` | Aplica alteração de experiência conforme o serviço e o contexto. No cliente, passa pelo runtime e sua sincronização. | `client/skills.lua:122` |
| fetchSkills | `fetchSkills()` | Entrega a visão dos dados de skills ou solicita sua atualização, conforme o lado. | `client/skills.lua:123` |
| getCurrentSkill | `getCurrentSkill(name)` | Lê o valor efetivo de uma skill, incluindo as composições configuradas. | `client/skills.lua:124` |
| getCurrentLevel | `getCurrentLevel(name)` | Consulta nível e faixa calculados para a skill. | `client/skills.lua:125` |
| getSkillInfo | `getSkillInfo(name)` | Consulta os dados de definição da skill no catálogo deste lado. | `client/skills.lua:128` |

### kernel/server/main_forge.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| CreateSessionId | `CreateSessionId(entity)` | Cria um identificador de sessão utilizado no runtime. | `kernel/server/main_forge.lua:80` |
| GetVehicleClass | `GetVehicleClass(model)` | Consulta a classe de um modelo de veículo, conforme o runtime de classificação. | `kernel/server/main_forge.lua:118` |
| SetVehicles | `SetVehicles(vehicles)` | Alias de SetVehicleCatalog. Atualiza os índices do catálogo usados pelo runtime. | `kernel/server/main_forge.lua:131` |
| SetVehicleCatalog | `SetVehicleCatalog(vehicles)` | Atualiza os índices de veículos de runtime. Edição ou persistência de cadastro passa pelo serviço de catálogo. | `kernel/server/main_forge.lua:132` |
| GetVehiclesByName | `GetVehiclesByName(key)` | Consulta por nome de modelo ou retorna o índice por nome, conforme o parâmetro. | `kernel/server/main_forge.lua:144` |
| GetVehiclesByHash | `GetVehiclesByHash(key)` | Consulta por hash de modelo ou retorna o índice por hash. | `kernel/server/main_forge.lua:153` |
| GetVehiclesByCategory | `GetVehiclesByCategory()` | Consulta o índice agrupado por categoria, conforme o lado. | `kernel/server/main_forge.lua:160` |
| GetWeapons | `GetWeapons(key)` | Consulta a projeção compartilhada do catálogo de armas, com chave opcional. | `kernel/server/main_forge.lua:169` |
| GetLocations | `GetLocations()` | Consulta a projeção compartilhada de localizações, com chave opcional. | `kernel/server/main_forge.lua:178` |

### server/character_slots/service.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| GetCharacterPreviews | `GetCharacterPreviews()` | Entrega as definições normalizadas de prévia dos personagens. | `server/character_slots/service.lua:164` |

### server/compat.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| CompatCreateJob | `CompatCreateJob(input)` | Recebe o formato de emprego do adaptador e encaminha ao catálogo de jobs do Forge. | `server/compat.lua:11` |
| CompatRefreshJobs | `CompatRefreshJobs()` | Recarrega ou sincroniza as definições de empregos expostas pela compatibilidade. | `server/compat.lua:36` |
| CompatRefreshJob | `CompatRefreshJob(name)` | Atualiza a projeção de um emprego específico. | `server/compat.lua:41` |
| CompatAddItems | `CompatAddItems(items)` | Encaminha definições de itens ao serviço do catálogo. Não entrega itens ao jogador. | `server/compat.lua:47` |
| CompatRefreshItems | `CompatRefreshItems()` | Atualiza a vista de definições de itens do adaptador. | `server/compat.lua:52` |
| CompatIsPaycheckEnabled | `CompatIsPaycheckEnabled(source)` | Consulta a preferência de pagamento do personagem. | `server/compat.lua:59` |
| CompatTogglePaycheck | `CompatTogglePaycheck(source, enabled)` | Altera a preferência de pagamento do personagem. | `server/compat.lua:63` |

### server/inventory/consumables.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| SetHunger | `SetHunger(source, value)` | Define a fome por meio do produtor de status. | `server/inventory/consumables.lua:124` |
| AddHunger | `AddHunger(source, value)` | Soma um delta à fome. | `server/inventory/consumables.lua:125` |
| SetThirst | `SetThirst(source, value)` | Define a sede por meio do produtor de status. | `server/inventory/consumables.lua:126` |
| AddThirst | `AddThirst(source, value)` | Soma um delta à sede. | `server/inventory/consumables.lua:127` |
| setHunger | `setHunger(source, value)` | Alias de SetHunger. | `server/inventory/consumables.lua:128` |
| addHunger | `addHunger(source, value)` | Alias de AddHunger. | `server/inventory/consumables.lua:129` |
| setThirst | `setThirst(source, value)` | Alias de SetThirst. | `server/inventory/consumables.lua:130` |
| addThirst | `addThirst(source, value)` | Alias de AddThirst. | `server/inventory/consumables.lua:131` |

### server/inventory/service.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| CanUseInventoryItem | `CanUseInventoryItem(source, itemName)` | Valida uso de item pelas regras Forge de inventário, acesso e bloqueio. Não executa os efeitos do item. | `server/inventory/service.lua:1033` |

### server/menu.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| CanManageServerSettings | `CanManageServerSettings(source)` | Verifica a capacidade de gerenciar configurações do servidor. Encontrado no arquivo legado de menu. | `server/menu.lua:5` |
| OpenMeiCreator | `OpenMeiCreator(source)` | Abre a interface cliente de criação de MEI. A operação de negócio ainda é verificada pelo servidor. | `server/menu.lua:27` |
| OpenMEICreator | `OpenMEICreator(source)` | Alias de OpenMeiCreator. Abre a interface de criação de MEI. | `server/menu.lua:31` |

### server/posture.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| GetCachedPlayerPosture | `GetCachedPlayerPosture(src)` | Entrega cópia do estado de postura do jogador publicado pelo produtor. | `server/posture.lua:100` |

### server/skill/service.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| updateSkill | `updateSkill(source, name, amount, context)` | Aplica alteração de experiência conforme o serviço e o contexto. No cliente, passa pelo runtime e sua sincronização. | `server/skill/service.lua:451` |
| fetchSkills | `fetchSkills(source)` | Entrega a visão dos dados de skills ou solicita sua atualização, conforme o lado. | `server/skill/service.lua:455` |
| getCurrentSkill | `getCurrentSkill(source, name)` | Lê o valor efetivo de uma skill, incluindo as composições configuradas. | `server/skill/service.lua:460` |
| getCurrentLevel | `getCurrentLevel(source, name)` | Consulta nível e faixa calculados para a skill. | `server/skill/service.lua:464` |
| getSkillInfo | `getSkillInfo(name)` | Consulta os dados de definição da skill no catálogo deste lado. | `server/skill/service.lua:468` |
| getSkillDefinitions | `getSkillDefinitions()` | Entrega as definições de skills e reputações cadastradas. | `server/skill/service.lua:615` |

### server/vehicle/service.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| GetVehicles | `GetVehicles(model)` | Consulta o cadastro completo ou um modelo no serviço autoritativo de veículos. | `server/vehicle/service.lua:309` |
| ReloadVehicles | `ReloadVehicles()` | Recarrega o catálogo persistido e projeta a atualização. | `server/vehicle/service.lua:313` |
| UpsertVehicle | `UpsertVehicle(data)` | Valida os dados do veículo e inclui ou atualiza o registro do catálogo. | `server/vehicle/service.lua:314` |
| RemoveVehicle | `RemoveVehicle(model)` | Remove modelo do catálogo e atualiza a projeção. | `server/vehicle/service.lua:315` |

### server/vip/service.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| GetVip | `GetVip(source)` | Consulta o benefício VIP ativo para o jogador, considerando o tier e a expiração. | `server/vip/service.lua:375` |
| GetVipXpMultiplier | `GetVipXpMultiplier(source)` | Consulta o multiplicador de experiência do VIP. O serviço usa o padrão sem benefício quando aplicável. | `server/vip/service.lua:379` |

### shared/cache.lua

| Export | Assinatura no código | Finalidade | Referência |
| --- | --- | --- | --- |
| GetCachedState | `GetCachedState(key)` | Lê snapshot de sessão ou de mundo. Servidor distingue session:<source> e cliente distingue session ao encaminhar. | `shared/cache.lua:141` |
