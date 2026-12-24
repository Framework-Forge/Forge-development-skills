# Validação de integrações / Integration validation

[66 recursos / 66 resources](services.md) · [Exemplos / Examples](integration.md) · [Catálogo Pierre / Pierre catalog](pr-functions.md) · [Esquema Forge / Forge schema](api.md)

## PT

As tabelas separam o **caminho que o consumidor pode investigar** dos **nomes registrados no provedor**. O contrato em produção depende de versão, provedor ativo, configuração, permissão, personagem e lado. Na dúvida, isole a operação e mantenha o restante do recurso funcionando.

| Marca | Evidência e decisão |
|---|---|
| PAIR | O adaptador Lua da instalação chamou um provedor simulado. Há uma declaração de export do mesmo nome e lado no provedor e um caminho no bootstrap. Confira os tipos e a resposta na versão em uso. |
| SIDE? | Houve encaminhamento no teste e existe símbolo em arquivo compatível, mas o carregamento desse arquivo não ficou comprovado. Aguarde confirmação antes de usar. |
| INTERNAL | Exercício de módulo interno. Não use `internal.*` como API e não transforme o nome em `pr_lib.*`. |
| GAP | O adaptador tentou a operação na simulação. Falta comprovar a publicação do export no lado solicitado. Não dependa da chamada. |
| ref | Correspondência de nome na árvore PR. Pode indicar um consumidor, alias, outro framework ou até um homônimo. Não garante integração. |
| DYN | O nome é calculado, uma tabela, um laço ou um registro indireto. A linha indica onde investigar. Pode coexistir com linhas já resolvidas. |
| — | Sem evidência correspondente nesta busca. Não implica ausência em outras versões. |

**Como ler a assinatura** · `C` cliente, `S` servidor, `CS` script compartilhado. `?` marca inferência ou parâmetro desconhecido. Os nomes entre parênteses são pistas extraídas do código. O `source` injetado pelo servidor em callbacks não é argumento do jogador. Eventos de rede, handlers locais e callbacks da NUI não são automaticamente públicos. Mesmo com PAIR, um retorno vazio não comprova que a operação ocorreu.

## EN

The tables distinguish a **candidate consumer path** from **provider registration names**. Production behavior depends on version, selected provider, configuration, permissions, character and runtime side. Isolate unresolved operations while keeping unrelated features working.

| Mark | Evidence and decision |
|---|---|
| PAIR | An installed Lua adapter invoked a simulated provider. A corresponding same-side export declaration and bootstrap path exist. Check types and responses on your release. |
| SIDE? | A simulated call was forwarded and a matching name found, but loading that source file on this side is unconfirmed. Wait for confirmation. |
| INTERNAL | Internal module exercise. Never call `internal.*` or turn it into a `pr_lib.*` path. |
| GAP | The adapter attempted a call but no matching export was verified on this side. Do not rely on it. |
| ref | Name match in PR sources only. This can be a consumer, alias, another framework or an unrelated match. |
| DYN | Computed registration, table, loop or wrapper. Inspect the indicated line. Individual resolved names may also appear. |
| — | No corresponding evidence in this scan. Other versions may differ. |

**Reading a signature** · `C` client, `S` server, `CS` shared script. `?` indicates an inference or unknown arguments. Argument names are source hints. A server-injected callback source is not a player argument. Network handlers, local listeners and NUI callbacks are not automatically public. An empty return does not establish success even for PAIR.

## Pendências concretas / Specific gaps

| Local / Location | PT | EN |
|---|---|---|
| [Aparência](services/forge-appearance.md) · `AppearanceInkStorage` | Declarado no contrato servidor. Registro no provedor não confirmado. | Server contract entry without a confirmed provider export. |
| [Aparência](services/forge-appearance.md) · `Reapply` e `GetBaseDecorations` | Nomes em `client/custom_tattoos/textures.lua`. Confira se a versão realmente carrega esse módulo. | Source found under custom tattoos. Check actual module loading. |
| [Inventário](services/ox_inventory.md) · `GetSlotIdsWithItem` | No cliente há uma função local e o adaptador espera um export. O export do servidor não cobre o cliente. | The client has a function, but the adapter expects an export. Server registration cannot satisfy the client. |
| [Trancas](services/ox_doorlock.md), [emotes](services/scully_emotemenu.md), [prisão](services/xt-prison.md) | A existência do módulo ou o uso pelo núcleo não garantem acesso de terceiros. | Internal use and module existence do not prove consumer access. |

## Método / Method

**PT** · O escopo é o [inventário](inventory.md) de 66 manifestos, incluindo mapas e pacotes de assets. As entradas são ocorrências em fonte e podem repetir nomes, aliases e registros condicionais. Foram consultados Lua, manifestos, JS declarado, adaptadores conhecidos, o carregador OX e a compatibilidade NPWD. Testes, exemplos, cópias, dependências empacotadas separadamente e pastas de instalação externas ao recurso são excluídos pela seleção de caminhos. Um scanner estático pode omitir registros computados, confundir texto com código ou listar um arquivo que não inicializa. O nome em um guia não prova que uma permissão esteja ativa.

**EN** · Scope follows the [inventory](inventory.md) of 66 manifests including maps and asset packs. Rows are source occurrences including possible aliases, duplicates and conditional registrations. Inputs include Lua, manifests, declared JS, known adapters, the OX loader and NPWD compatibility. Path filters exclude test, example, backup, vendor and external installation folders. A static scanner can miss computed names, mistake text for code or list an inactive file. Documentation cannot establish live authorization.

| Validação / Check | PT | EN |
|---|---|---|
| Adaptadores / Adapters | 206 encaminhamentos em 15 recursos com módulos PR locais. Provedores e funções do jogo simulados. Os nomes registrados e os lados são conferidos à parte. | 206 forwarding probes across 15 resources with local PR modules. Providers and game functions simulated. Registration names and sides checked separately. |
| Transporte / Transport | Testa nomes literais por tipo e lado conhecido ou inferido, sem repetir a mesma chave. Usa o registrador de exports isolado de `init.lua`, os callbacks nativos, a NUI e o envio para cliente do PR. Os handlers são sintéticos. | Uses unique literal names per kind and identified or inferred side. Exercises the isolated export registrar in `init.lua`, native PR callbacks, NUI and client event dispatch. Handlers are synthetic. |
| Limites / Limits | Eventos recebidos pelo servidor, handlers locais, nomes dinâmicos e lados desconhecidos passam por revisão estática. Nenhuma validação de RPC concede acesso ao evento de outro recurso. | Server-bound events, local listeners, dynamic names and unknown sides receive static checks. A transport test never grants access to another resource's event. |

### Resultado local / Local results

**PT** · Com o PR Bridge 1.4.16, o levantamento encontrou 5.041 ocorrências, incluindo 244 registros com nome dinâmico. O ensaio de transporte exercitou 3.029 combinações de tipo, nome e lado com funções de teste. A seção **Uso no recurso** mostra a primeira chamada direta de cada nome `pr_lib` por lado no Lua pesquisado. Consulte `--kind usage` para localizar o consumidor e `--kind adapter` para o ensaio do provedor.

**EN** · The scan against PR Bridge 1.4.16 found 5,041 occurrences including 244 dynamic registrations. Transport checks exercised 3,029 combinations of kind, name and side with synthetic handlers. **Observed use** lists the first direct Lua call to each `pr_lib` name per side in the scanned files. Search with `--kind usage` for consumers and `--kind adapter` for provider probes.

| Transporte / Transport | Combinações / Combinations |
|---|---:|
| Exports | 1,054 |
| Callbacks | 519 |
| Eventos para o cliente / Client-bound events | 635 |
| NUI | 821 |

### Reproduzir / Reproduce

No kit completo, indique uma cópia confiável de `resources`. `--trusted-pr` executa módulos Lua locais de PR. Não execute com código de terceiros sem revisão. As verificações não iniciam FiveM ou banco de dados. / From the full kit, point to a trusted resources tree. `--trusted-pr` runs local PR modules. Review them before running. No FiveM server or database is started.

```sh
python -B scripts/catalog.py "../../resources" --check
python -B scripts/contracts.py "../../resources" --trusted-pr
python -B tests/integrations.py
```

Para atualizar após revisão use `--write` no segundo comando. Os textos manuais acima do marcador são preservados. Para conferir o índice histórico, salve os [dados públicos do Pierre](https://raw.githubusercontent.com/PierreMoraes-ofc/portifolio/e5f602d2b42432666546c49a3eae9aff4db2bf81/src/data/prBridgeApi.generated.js) localmente e execute o comando abaixo. / After review, append `--write` to the second command. Manual content above the marker is preserved. To check the historical index save [Pierre's data file](https://raw.githubusercontent.com/PierreMoraes-ofc/portifolio/e5f602d2b42432666546c49a3eae9aff4db2bf81/src/data/prBridgeApi.generated.js) locally and run the following command.

```sh
python -B scripts/pr_catalog.py "../../resources/[pierre]/pr_bridge" "prBridgeApi.generated.js" --check
```

No FiveM, com dados de teste e permissão, repita os casos de cada guia com o serviço disponível e indisponível. Confira lado, resposta, autorização, repetição, desconexão e recuperação. / With permission and test data in FiveM, repeat each guide's cases with the provider available and unavailable. Check side, result, authorization, repetition, disconnect and recovery.
