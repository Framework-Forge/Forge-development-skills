# 3. Persistência e salvamento

## O ciclo periódico

Nesta edição, há um laço que distribui salvamentos **por jogador**, percorrendo uma lista por rodada. O exemplo de dois lotes fixos ajuda a visualizar o escalonamento, mas o código implementa uma lista de tamanho variável.

1. `kernel/server/status.lua:317` captura os `source` presentes em `core.Players` no início da rodada. Novos jogadores entram na próxima captura.
2. Se a lista estiver vazia, o laço espera **5.000 ms** e consulta de novo.
3. Se houver `N` jogadores, usa `max(250, floor(checkpointCycleMs / N))` como intervalo entre entradas da lista, inclusive depois da última. A ordem de `pairs` não é um escalonamento por número de ID nem por ordem de conexão.
4. Para cada entrada ainda ativa, resolve o status e pede o snapshot do cliente por `qbx_core:client:getStatusSnapshot`. Se a sessão original ainda for proprietária do estado, chama `Save(source)`. Uma resposta ausente ou rejeitada não significa que a gravação fica proibida. O servidor pode salvar o estado que já possui.
5. Depois de avançar por toda a lista, volta ao início e mede a população novamente. Latência de RPC, SQL e retries aumenta a duração efetiva.

| Parâmetro | Default | Onde editar |
| --- | --- | --- |
| Duração alvo da rodada | 15 minutos | `kernel/config/server.lua:79`, `player.status.checkpointMinutes`. Confirme a chave no bloco `status` |
| Menor duração configurada aceita | 60.000 ms | `kernel/server/status.lua:34` |
| Intervalo mínimo entre entradas | 250 ms | `kernel/server/status.lua:324` |
| Decaimento lógico de fome e sede | 5 minutos | `kernel/config/server.lua:78`, `decayIntervalMinutes`. É uma configuração separada |
| Tentativas de gravação | 3 | `kernel/server/player.lua:53`, `saveRetryCount` |
| Espera entre tentativas | 250 ms após a 1ª, 500 ms após a 2ª | `kernel/server/player.lua:54` e `persistPlayerData`, linha 1133 |

Com 60 jogadores, o intervalo calculado pela fórmula é 15 segundos. Com 300, é 3 segundos. Esses valores são pausas, antes de contabilizar o trabalho de cada jogador. Alterar `checkpointMinutes` reduz ou amplia a frequência de gravação. Para medir o efeito, registre a população, o tempo entre duas rodadas e a demora do SQL e do callback em condições semelhantes de carga.

## Da informação em memória ao SQL

`PlayerData` reúne identidade de personagem, `charinfo`, dinheiro, emprego, gangue, posição e metadados. Status frequente tem uma estrutura de servidor com revisão própria. `PrepareSave` traz a vista atual para `metadata`. O armazenamento relacional serializa os campos compostos em JSON.

| Etapa | Implementação | Comportamento |
| --- | --- | --- |
| Trancar o personagem | `withPlayerSaveLock` em `kernel/server/player.lua:1115` | Serializa as tentativas pelo `citizenid` com espera cooperativa. Libera o lock ao sair do `pcall` |
| Validar identidade | `ownsPlayerSession` em `player.lua:751` e `Save` | Reconfere após obter o lock e após preparar status |
| Escolher posição | `Save` em `player.lua:1160` e política em `kernel/server/session.lua` | Usa a posição anterior por padrão. Captura `vec4` do ped se ele existe, a fase permite e o personagem está fora dos interiores detectados em `metadata.inside` |
| Gravar | `persistPlayerData` → `upsertPlayerEntity` em `kernel/server/storage.lua:112` | `INSERT ... ON DUPLICATE KEY UPDATE` com chave do personagem. Serializa `money`, `charinfo`, `job`, `gang`, `position` e `metadata`. Trata resposta vazia ou erro como falha de tentativa |
| Confirmar revisão | `Status.MarkSaved` em `kernel/server/status.lua:252` | Emite o checkpoint de progressão. Só atualiza a revisão salva quando a revisão do status ainda coincide |

`SaveOffline(playerData)` grava uma entidade offline sob o mesmo lock e passa `playerData.position.xyz`. Quem fornecer a entidade precisa conservar sua estrutura, inclusive posição. Ambos os métodos retornam sucesso booleano. `SaveAllPlayers(reason)` captura uma lista de jogadores, solicita snapshots e devolve `sucesso, salvos, falhas`. Esse flush percorre a lista sem usar a pausa do laço periódico.

### Campos gravados e campos mantidos no conflito

A inserção de uma linha inclui `userId`, `citizenid`, `cid`, `license`, `name`, `money`, `charinfo`, `job`, `gang`, `position`, `metadata` e `last_logged_out`. No conflito com a linha existente, o SQL atualiza `userId`, `name`, os campos serializados e a data de saída. A cláusula de atualização não reatribui `license` nem `cid` como colunas independentes. Para entender uma troca de identidade ou de slot, consulte o serviço que realiza a alteração em vez de presumir que salvar reescreve todas as colunas.

`storage.lua:138` reconstrói a posição. Se faltam coordenadas do registro, usa o spawn padrão. Se falta o heading, usa o heading padrão. A leitura de personagem inclui conversão JSON e de `last_logged_out` para horário Unix. `playerskins` é consultada à parte por skin ativa. Uma leitura de posição, aparência ou carteira tem fonte e momento próprios.

A criação chamada por `Login` invoca `Save`, mas sua confirmação é diferente de `Logout`. No ramo de criação, `Login` retorna verdadeiro depois da tentativa de salvamento sem devolver diretamente o booleano de `Save`. Em um erro de banco durante criação, confira a existência da linha e o log antes de concluir que o personagem persistiu.

## Gatilhos e divergências de falha

| Gatilho | Caminho |
| --- | --- |
| Criação de personagem | `Login` salva depois de construir os dados da criação |
| Rodada de checkpoint | `kernel/server/status.lua:317` |
| Snapshot recebido com motivo `death` ou `logout` | `kernel/server/status.lua:306`. É filtrado pelo protocolo e pela identidade da sessão |
| Troca/saída voluntária | `Logout` em `kernel/server/player.lua`. Conserva a sessão quando a gravação falha |
| Desconexão | `playerDropped` em `kernel/server/events.lua:93`. Tenta salvar o estado disponível e registra erro se falhar |
| Reinício agendado do txAdmin | `kernel/server/events.lua:135`. Faz o flush quando faltam 60 segundos |
| Encerramento ou parada do próprio Core | `kernel/server/events.lua:140` e `:144`. Um processo encerrado à força pode impedir que o flush termine |
| Operações offline de administração | Funções do Core que chamam `SaveOffline`. Consultar a operação no [catálogo](07-exports.md) |

O estado do cliente é delimitado. `kernel/server/status.lua:124` limita profundidade, tamanho e elementos e rejeita estruturas que não podem ser serializadas com segurança. `acceptSnapshot` só incorpora os campos de status definidos e mescla namespaces limitados em `metadata.clientState`. Isso explica por que higiene e aparência precisam de coletores explícitos. Uma variável qualquer de cache não passa a persistir só por existir.

## O que persiste em cada lugar

- **Conta e personagem** em `users` e `players`. `player_groups` guarda vínculos e graus, inclusive os grupos que não são o emprego/gangue principal na cópia do personagem. `bans` é consultada na admissão.
- **Skills e reputações** em `players.skills`, com serviço e cache próprios em `kernel/server/skill/service.lua`, configuração em `kernel/config/forge_skills.lua` e definições em `data/skills.json`. O evento de checkpoint de progressão tem tratamento separado do upsert geral.
- **Inventário** no provedor de inventário. O upsert acima não escreve a coluna de inventário. Alterações de slots devem usar o PR Bridge com o inventário personalizado configurado.
- **Finanças externas, telefone, moradia e garagem** nas tabelas e serviços de cada recurso. O fato de o Hub exibir essas informações juntas não as transforma em colunas de uma gravação única.
- **Configurações e catálogos Forge** em `data/*.json` ou no armazenamento descrito pelo domínio. A camada PR fornece operações de JSON, envelopes de cópia e bloqueio. Cada domínio decide normalização, gravação, publicação e recuperação.

Se um personagem voltou com dados antigos, anote o `citizenid` e o horário, procure `Player save attempt`, `Player flush completed` e o motivo, confirme se era logout voluntário ou queda e verifique o responsável por aquele campo. Estado visual e confirmação de um comando não equivalem a confirmação do armazenamento.
