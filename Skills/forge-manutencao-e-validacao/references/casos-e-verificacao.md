# Casos das conversas e roteiros de verificação

O [histórico do Forge Core](../../../Forge%20Core/08-historico.md) reúne os chats **Forge Framework** e **Forge Framework 2 a 7** e os relatórios da migração. Use as lições abaixo como buscas iniciais. Confirme o estado atual no arquivo ativo, porque versões, nomes de diretórios, ordem de boot e disponibilidade de serviços mudaram durante o desenvolvimento.

| Sintoma ou tarefa | O que a experiência ensina a verificar |
| --- | --- |
| Core sai do loading ou conexão recusa durante a entrada | Identifique a primeira fase e a causa interna no log. Confira deferral, aridade, ingresso, geração e disponibilidade do cliente. Preserve o tempo mínimo de apresentação do Loadscreen. Repita com a mesma combinação de Core, Bridge, configuração e cliente |
| Callback `qbx_core:server:getGroups` inexistente | Rastreie até o cadastro que o host OX do PR consulta, além do método no Forge. Compare registro, remoção e validação. Caso histórico em `.planning/migration/CORRECAO-CALLBACK-HOST-20261030.md` |
| Colisão de tecla, comando ou ação de interface | Compare nomes das integrações pública e privada e quem registra primeiro. Preserve tecla, identidade do dono e limpeza. Históricos de gizmo e `/me` mostram que namespace e seleção de provedor fazem parte da causa |
| Ressincronização de status no logout ou acesso de jogador antigo | Verifique `source`, personagem, geração, dono e raiz do estado antes e depois de cada espera. Inclua saída antiga seguida de nova entrada. Um retorno atrasado só vale para a sessão que iniciou a operação |
| Prisão, aparência, postura, HUD ou efeito em veículo | Rastreie dados de sessão, estado visual e recurso externo. Compare modo, entidade, bucket, teardown e produtores de cache. Use medições de cliente para custo e reprodução para comportamento |
| Pessoa aparece no Hub, mas a ficha não abre | A telemetria de conexão pode chegar mesmo quando o consumidor de framework está recusado. Confira a admissão de `forge-hub-telemetry`, a versão instalada do coletor, personagem carregado e fontes de dados antes de alterar banco |
| Console fica vazio após trocar de página, ou métricas ficam paradas | Separe vida do FXServer, captura do log, estado da página e coleta. Confira se houve processo novo e se eventos já capturados foram preservados. CPU/RAM do host e telemetria de jogadores usam fontes diferentes |
| Avisar, kick, ban, unban e acessos no Hub | Use os modais e feedback do próprio Hub quando a ação pede formulário/confirmação. Revalide alvo e sessão no servidor. Preserve aviso via PR Bridge, motivo e registro persistente de ban conforme o fluxo vigente. Confira permissão e flags de expiração, além da lista de bans já gravados. No kick, siga a política vigente de aviso e desconexão sem criar registro de ban |
| Scripts aparecem parados ou licença não aparece | Verifique o estado medido pelo FXServer para oferecer start ou stop/restart. Para config, siga a cadeia de CFGs e procure o arquivo que contém a declaração na base instalada. Mantenha a chave mascarada por padrão e só forneça leitura/cópia pelo controle específico solicitado |
| Ajustar receita ou Loja do Hub | Siga manifesto de release, arquivo de catálogo, receita e fontes oficiais usadas pelo instalador. São contratos distintos. Confirme ordem de recursos, scripts obrigatórios, dependências distribuídas, SQL de instalação limpo e compatibilidade para dados já existentes |
| Instalação ou conexão com erro Cfx | Diferencie endereço de conexão, URL de documentação, listagem pública Cfx e handshake. Um log de listagem pública ou uma falha no cliente tem de ser correlacionado com os logs e eventos do servidor antes de atribuir a causa ao Forge |

## Exemplo de manutenção do intervalo de salvamento

1. Localize `player.status.checkpointMinutes` no bloco de configuração aplicável em `forge-core/kernel/config/server.lua`. O valor padrão da edição conferida é 15 minutos.
2. Leia o worker em `kernel/server/status.lua`. Com jogadores conectados, ele coleta os `source` do ciclo, calcula o intervalo por jogador e solicita um snapshot antes de salvar cada sessão ainda válida. O ciclo configurado é limitado a no mínimo 60 segundos e a pausa por jogador a no mínimo 250 ms. O tempo de coleta e escrita se soma às pausas. Sem jogadores, o worker aguarda 5 segundos para consultar de novo.
3. Confira o fluxo de `kernel/server/player.lua` e `kernel/server/storage.lua` para outras chamadas de save e suas garantias. Teste sem jogadores, com um, com vários e com saída/reentrada enquanto o snapshot está pendente. Ao mudar a frequência, observe pico de atividade e custo de escrita.
4. Referencie [Persistência](../../../Forge%20Core/03-persistencia.md) para distinguir o laço periódico, o flush de saída, bloqueios e reenvios.

## Registrar evidência que outro agente possa reproduzir

| Nível | Registre |
| --- | --- |
| Leitura estática | Manifesto, arquivo, símbolo, estados, lado, provedor e caminho chamado |
| Teste isolado | O que a fixture executou, quais dependências foram simuladas e casos de sucesso e recusa |
| FiveM real | Build, recursos carregados, log associado à ação real, efeito visível e retorno |
| Persistência | Chave ou dado fictício de teste, vista antes e depois autorizada, logout/reentrada quando relevante |

Em logs e imagens, oculte chaves Cfx, RCON, tokens, endereços sensíveis e dados de jogador que o caso não exige. Documente o que ficou pendente para reteste com o cenário concreto. Para consultas futuras, prefira apontar para o relatório e para o código que implementa a decisão vigente.
