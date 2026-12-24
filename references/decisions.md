# Decisões de integração e regressões / Integration and regression guide

Este guia reúne aprendizados das sete etapas de desenvolvimento. Use as regras atuais no [roteador](../SKILL.md). Em caso de divergência, investigue o contrato da versão instalada. Os casos abaixo são testes recomendados. / Seven development stages inform these checks. Use current routing rules and inspect the installed version. These are regression scenarios.

## 1 · Menus, garagens e HUD / Menus, garages and HUD

**Decisão.** Modele abertura, edição, confirmação, erro e retorno ao pai. Guarde o contexto antes de entregar o foco. Capture a posição em coordenadas e rotação com precisão suficiente. Ao cruzar a NUI ou persistência, normalize vetores e tabelas de forma simétrica. Painéis do jogador consomem projeções em cache.

**Teste.** Finalize a edição com Enter, compare quantidade e posição das vagas após reabrir e confira que câmera, animação e foco voltaram ao normal. Repita com cancelamento e recusa. Redimensione o HUD e confira a área de clique real.

**EN.** Preserve parent navigation, normalize vectors on both sides, round-trip saved parking positions and release focus and animation on every exit. Verify HUD hit areas after resizing.

## 2 · Interação, tradução e módulos / Interaction, localization and modules

Separe obtenção de dados, desenho por quadro e atualização de alvos. Um alvo só existe se o objeto, estado e contexto permitirem. Guarde o identificador de registro e remova-o ao sair. Traduza chaves estáveis uma vez a partir do texto de origem. Monte menus irmãos no mesmo nível e verifique que cada ação responde.

Teste câmera em movimento, reentrada, porta-malas fechado, troca de idioma duas vezes, atalhos de inventário e academias e mochilas exibidas simultaneamente. Confirme ausência de alvo duplicado e de tradução repetida.

**EN.** Separate collection and rendering cadence. Maintain one target registration per eligible object. Test motion, removal, sibling menu items and idempotent translation from immutable keys.

## 3 · Veículos e efeitos financeiros / Vehicles and financial effects

Separe identificador persistente, placa exibida, entidade atual, net ID, dono e condutor. Aparência de placa não prova posse. Revalide chave temporária quando o veículo ou ocupante mudar. Confirme autorização e faça uma única cobrança. Notificação e e-mail são entregas distintas da cobrança.

Teste entregar chave, retirar permissão durante a operação, trocar de banco e recriar a entidade. Simule uma multa confirmada com e-mail indisponível. Repita apenas a notificação, sem novo débito. Estado veicular vai à bag. Sessão e habilidade do motorista usam a rota de jogador.

**EN.** Do not infer ownership from a visible plate. Recheck temporary keys and occupant changes. Separate financial effects from delivery. Retry a failed notice without charging again.

## 4 · Telefone, loja e reconexão / Phone, shops and reconnect

Prefira adaptador no consumidor. Um aplicativo confirma o aparelho ativo e o proprietário no servidor antes de retornar dados. Revalide após espera. Quando os dados chegam em fases, reconcilie a aparência base antes de aplicar o uniforme temporário. Ao restaurar um provedor, refaça os registros do consumidor de modo idempotente.

Teste troca de aparelho com resposta pendente, reconexão durante efeito temporário, dois cliques na compra e reabertura de ponto de loja. No painel separe visibilidade da categoria de disponibilidade dos itens. Visível com zero produtos e categoria ocultada são resultados distintos.

**EN.** Check active device identity after waits. Restore temporary appearance after the baseline is ready. Re-register dependencies once and test duplicate buys, stale replies and empty visible categories.

## 5 · Inicialização e autoridade / Boot and authority

A descoberta de nomes QB ou QBX pode refletir compatibilidade. Determine o backend real no PR. Diferencie recurso iniciado, bootstrap importado, consumidor admitido, registro de callback e resolução no host. Um método existente pode continuar indisponível no transporte. Não contorne o contrato com acesso direto. Use um só canal PR para inventário.

Teste jogador ausente, logout durante callback, reuso de source, perda de cache, timeout e recusa. Guarde o primeiro erro observável e o lado em que ocorreu. Compare os nomes de registro com os de consulta. Confira que uma atualização limpa do PR não remove código do consumidor. [Ponte](bridge.md) · [Estado](state.md).

**EN.** Distinguish aliases, provider, bootstrap, admission, registration and transport. Test stale sessions, timeout, denial and a clean provider upgrade. Capture the first failing boundary.

## 6 · Distribuição / Distribution

Diferencie instalação pelo Hub, receita direta do txAdmin e instalação das skills. Confira o catálogo da versão escolhida, artefato publicado, dependências e prontidão. Um repositório existente não comprova disponibilidade de um pacote. Evite inserir pacotes opcionais manualmente no instalador do usuário.

Teste o ZIP extraído em pasta com espaços e colchetes, instalação repetida, integridade dos links, atualização com edição local, rede indisponível e comportamento de ausência de requisito. Não altere credenciais, configurações nem banco real para testar a documentação.

**EN.** Verify the selected recipe and release artifacts independently. Test extracted archives, paths with brackets, conflicts, offline behavior and idempotence. Skills and runtime recipes serve different purposes.

## 7 · Pausa, mapas e isolamento / Pause, maps and isolation

Ao abrir uma interface, registre apenas os estados necessários para restaurá-la. Prefira visualização sem alterar o bucket do jogador, especialmente próximo a veículos. Diferencie blip desenhado de destino navegável. Em mapas com escalas distintas, confirme transformações de ida e volta em pontos conhecidos.

Teste abrir e fechar ao lado de veículo intacto e com dano prévio. Compare estado antes e depois do lado do servidor e do cliente. Som ou efeito transitório isolado não prova dano persistido. Teste Esc, alteração de resolução, troca de foco e recarga da NUI. [Interface](frontend.md) · [Mapas](map.md).

**EN.** Preserve world context while viewing UI. Distinguish route targets from rendered blips, compare vehicle damage before and after, and verify effects separately from durable state changes.
