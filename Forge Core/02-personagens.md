# 2. Contas, personagens e sessões

## Identidade e modelos de dado

| Chave | Estabilidade | Uso |
| --- | --- | --- |
| `source` | Identificador conectado, reaproveitável | Destino de evento, jogador atual, cache de sessão |
| `license` e `license2` | Identificadores recebidos de Cfx | Localizar conta e conferir titularidade |
| `userId` | Conta persistida em `users` | Relação entre conta e personagens |
| `citizenid` | Chave persistente do personagem em `players` | Identidade do personagem e vínculo com dados de outros domínios |
| `cid` | Índice de slot no contexto da conta | Seleção e organização da lista |

A conta pode ter vários personagens. O objeto em memória do jogador conectado é construído para um personagem específico. Um objeto offline consultado no armazenamento não tem a mesma presença, ped nem sessão do objeto conectado. Evite guardar `source` como chave durável e reencontre a sessão depois de uma operação que aguarda banco ou cliente.

## Sequência de entrada

1. `kernel/server/events.lua` recebe a conexão com deferral. Identifica a licença, aplica as condições da base e resolve a deferral uma vez. A fila e as rotas de acesso são separadas de criação e seleção de personagem. `playerJoining` retira a chegada da fila e aplica a política de duplicidade quando configurada.
2. As consultas a `users` e `players` passam por `kernel/server/storage.lua`. `Login` em `kernel/server/player.lua:63` busca a conta, compara a licença persistida quando se escolhe um `citizenid` e aplica `characterSlots.canLoad`. Um pedido incompatível pode ser recusado ou provocar desconexão, conforme o ramo.
3. `CheckPlayerData` completa estruturas, defaults de dinheiro e metadados, restaura grupos e posição e constrói o jogador. A inicialização online cria o estado de status, restaura saúde e colete, atualiza os dados compartilhados e emite o evento de carga.
4. A seleção/criação é composta por `kernel/server/character_core.lua` e `kernel/client/character_core.lua`. O cliente renderiza ped, câmera e prévia. O servidor valida dono do personagem, regras de slot e dados recebidos.
5. O fluxo de spawn coordena o encerramento da prévia e entrega à posição do jogo ou ao recurso opcional. Recursos de aparência e loadscreen têm seus próprios ciclos de prontidão.

## Administração de slots e prévias

A política está em `kernel/server/character_slots.lua` e `kernel/config/forge_character_slots.lua`. Investigue `canLoad`, `validateAge`, `getState` e `setSpecificSlot` ao alterar disponibilidade, data de nascimento e liberação. O cliente apresenta os limites, mas a decisão volta ao servidor. `GetCharacterSlotSettings` devolve a configuração do serviço e `GetCharacterSlotState` devolve o estado calculado para uma conta conectada. A configuração de prévias é domínio de `kernel/server/character_admin.lua` e `data/character_previews.json`, enquanto roupas efetivamente aplicadas voltam pelo fluxo de aparência e de estado do personagem.

## Saída, queda e retomada

- `Logout` pede um snapshot, chama `Save` e interrompe a troca se a gravação falhar. Na saída bem-sucedida, publica eventos de unload, espera 200 ms, verifica que ainda é o mesmo personagem e limpa o estado.
- `playerDropped` registra a saída, tenta salvar e limpa os registros de sessão mesmo após falha, desde que a identidade ainda seja a original. O registro do erro é o ponto de diagnóstico quando Cfx já encerrou a conexão.
- As verificações de propriedade comparam a instância do jogador, a referência a `PlayerData` e o `citizenid`. Elas impedem que uma finalização antiga limpe ou marque como salva a sessão nova que reutilizou aquele `source`.
- As consultas de status, cache e vida usam produtores próprios. Ao depurar um HUD ou menu, confira primeiro se o personagem carregou, se a amostra ainda pertence a ele e se a publicação foi entregue ao consumidor.

Para parâmetros, bloqueios e intervalos de gravação, veja [Persistência](03-persistencia.md).
