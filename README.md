# Forge Development Skills

**Português** · [Primeiro pedido](#primeiro-pedido) · [26 atalhos](#comandos) · [Exemplo de conversa](#exemplo-de-conversa) · [Instalação](#terminal) · [Terminal](#ferramentas) · [Receita](#servidor)

**English** · [Get started](#english) · [26 shortcuts](#commands) · [Sample conversation](#sample-conversation) · [Installation](#installation) · [Terminal](#tools) · [Server recipe](#server-recipe)

[Site da Forge](https://framework-forge.github.io/site/#inicio) · [Kit completo / Full kit](https://raw.githubusercontent.com/Framework-Forge/Forge-development-skills/main/dist/forge-kit.zip) · [Skill para chat / Chat skill](https://raw.githubusercontent.com/Framework-Forge/Forge-development-skills/main/dist/forge-development-skills.zip)

[66 recursos / Resources](references/services.md) · [Contratos / Contracts](references/bindings.md) · [PR Bridge](references/pr-functions.md) · [Exemplos em Lua / Lua examples](references/integration.md)

## Primeiro pedido

O kit ensina a IA a desenvolver recursos FiveM com a Forge e o Pierre PR Bridge. **Instalar as skills não inicia uma análise nem modifica seus scripts.** Você escolhe o recurso, explica o que quer e decide se a IA pode editar. Se ainda não instalou, [escolha sua ferramenta](#escolha-sua-instalação).

Abra a pasta do recurso na IDE ou anexe o `fxmanifest.lua` e os arquivos relevantes no chat. Para conhecer o fluxo sem alterar nada, experimente este pedido.

```text
/analisar minha_garagem
Descubra onde o script consulta as chaves do veículo.
Mostre os arquivos e as funções envolvidos. Não altere nada.
```

A IA deve seguir a chamada até a verificação de acesso, indicar o que conseguiu confirmar e explicar o que falta. Se recebeu só o manifesto, deve apontar quais arquivos precisa consultar antes de concluir como as chaves funcionam.

**Como escrever o seu prompt** — combine o atalho com o recurso, o objetivo, os limites e uma forma de conferir o resultado. Troque os exemplos pelo nome ou caminho real do seu recurso.

```text
/atalho [recurso ou pasta]
Hoje acontece [comportamento observado]. Quero [resultado esperado].
Você pode [analisar ou editar]. Preserve [contratos, dados ou telas].
Confira [casos de teste] e informe o que ainda precisa de teste no jogo.
```

| Onde digitar | Exemplo | O que acontece |
|---|---|---|
| Chat do agente com atalhos instalados | `/analisar minha_garagem` | Seleciona um guia e envia o pedido à IA. |
| Codex CLI ou extensão | `$analisar minha_garagem` | Usa a mesma skill com o prefixo `$`. |
| Chat sem atalhos, modo portátil ou `--no-aliases` | “Use Forge Development Skills para analisar minha_garagem sem editar.” | Selecione a skill principal ou forneça os guias como contexto. |
| Terminal do computador | `python -B forge.py scan "../minha_garagem"` | O programa local busca indícios e imprime JSON. Funciona sem IA. |
| Chat do FiveM | `/meu_painel_ui` | Abre o exemplo de interface se o recurso `meu_painel` foi gerado com `--ui` e está rodando. |

## Comandos

Há **13 tarefas e 26 atalhos**. Os dois nomes de cada linha escolhem o mesmo guia. Use apenas um por pedido. Os nomes de comando em português são escritos sem acento. Clique no nome da tarefa para ler o guia completo.

**No Codex**, substitua `/` por `$` em qualquer exemplo da tabela. Se o chat não reconhecer o atalho, selecione a skill principal e escreva o pedido em linguagem natural. Por exemplo, “Use as regras da Forge para revisar minha_loja. Procure cobranças duplicadas e mostre as evidências sem editar arquivos.”

| Tarefa e atalhos | Exemplo de prompt | O que esperar da IA |
|---|---|---|
| [Aplicar regras](references/rules.md) · `/regras-forge` · `/forge-rules` | `/regras-forge Siga o padrão Forge nesta conversa e resuma as regras.` | Explica os limites e aplica a política aos próximos pedidos da sessão. Não grava instruções no projeto. |
| [Analisar](references/analyze.md) · `/analisar` · `/analyze` | `/analisar meu_job Identifique o framework e quem paga o salário.` | Mapeia dependências e chamadas com arquivo e linha, sem editar. Indica incertezas. |
| [Consultar](references/lookup.md) · `/consultar` · `/lookup-forge` | `/consultar Como verificar o dono do celular ativo no servidor?` | Localiza o serviço responsável e o contrato público PR. Informa se a API precisa ser confirmada na sua versão. |
| [Converter para Forge](references/conversion.md) · `/conversao` · `/conversion` | `/conversao minha_loja Converta de ESX para Forge. Preserve preços e estoque.` | Mapeia as chamadas antigas, adapta apenas a loja e compara o comportamento antes e depois. |
| [Integrar serviços](references/integration.md) · `/integrar` · `/integrate` | `/integrar minha_garagem Mostre combustível e chaves. Confira a quilometragem antes de editar.` | Confere o lado, o provedor e os retornos por operação. Informa as lacunas sem editar o PR ou chamar eventos privados. |
| [Adicionar compatibilidade](references/bridge.md) · `/ponte` · `/bridge` | `/ponte minha_garagem Adicione suporte à Forge e mantenha QB e ESX.` | Cria o adaptador no próprio recurso, seleciona um provedor por operação e evita registros duplicados. |
| [Criar recurso](references/create.md) · `/criar` · `/create` | `/criar meu_job Crie uma consulta de turno sem pagar salário.` | Prepara manifesto, cliente, servidor e consulta via PR. Explica como testar sem conceder recompensas. |
| [Criar interface](references/frontend.md) · `/interface-forge` · `/forge-ui` | `/interface-forge meu_job Mostre o turno em um painel que fecha com Esc.` | Adapta o visual Forge, trata carregamento e falha, devolve o foco ao fechar e verifica a reabertura. |
| [Separar estado](references/state.md) · `/estado` · `/state-forge` | `/estado minha_garagem Separe o XP do motorista e o farol do veículo.` | Identifica o dono de cada campo. Na Forge usa cache para XP e state bag para o farol. Explica a limpeza. |
| [Corrigir](references/fix.md) · `/corrigir` · `/fix` | `/corrigir meu_menu Depois de fechar com Esc o cursor fica preso. Corrija e teste.` | Rastreia o fechamento, busca reproduzir a falha, corrige a causa no recurso e informa como verificou. |
| [Revisar](references/review.md) · `/revisar` · `/review-forge` | `/revisar minha_loja Confira se dois cliques podem cobrar duas vezes. Só relate.` | Lista achados por impacto, evidências e testes de repetição. Respeita o pedido de revisão sem edição. |
| [Otimizar](references/optimize.md) · `/otimizar` · `/optimize` | `/otimizar meu_hud Procure consultas repetidas com o painel fechado.` | Investiga trabalho desnecessário, propõe uma medição comparável e distingue ganhos medidos de hipóteses. |
| [Verificar mapa](references/map.md) · `/mapa` · `/map-forge` | `/mapa meu_mlo Verifique por que a parede aparece mas o jogador atravessa.` | Confere manifesto, arquivos de colisão e dependências. Indica quais testes de câmera e movimento exigem o jogo. |

**Como escolher** — use `/consultar` para descobrir qual API está disponível e `/analisar` para entender o código de um recurso. Escolha `/conversao` quando a Forge for o destino da portabilidade. Escolha `/ponte` quando quiser continuar atendendo outros frameworks.

### Integração com os recursos da Forge

Abra o [índice de 66 recursos](references/services.md) ou digite `/consultar forge-npwd-mail Como confirmar o dono do aparelho ativo?`. Para implementar use `/integrar` ou `$integrar` no Codex. O [catálogo do Pierre](https://pierremoraes-ofc.github.io/portifolio/#docs/pr_bridge) é uma referência histórica. Leia a [legenda dos testes](references/bindings.md) antes de usar uma função. O nome de um export não comprova acesso pelo PR.

## Exemplo de conversa

Imagine uma loja que às vezes cobra duas vezes. Os trechos abaixo ilustram uma resposta possível. O diagnóstico real depende dos arquivos enviados.

**1. Você pede uma análise.**

> /analisar minha_loja Siga o clique em Comprar até o débito. Não edite. Mostre onde uma segunda solicitação poderia entrar.

**Resposta esperada da IA, se faltarem arquivos**

> Encontrei o envio do pedido no cliente. Ainda preciso do arquivo que registra a compra no servidor para verificar se ele bloqueia pedidos repetidos. Não alterei arquivos.

**2. Você fornece o arquivo e delimita a correção.**

> /corrigir minha_loja Se confirmar a duplicação, corrija só a compra no servidor. Preserve o preço e a entrega. Teste clique duplo, saldo insuficiente e uma nova compra legítima.

**Exemplo de resposta se a IA conseguir reproduzir e testar localmente**

> No exemplo, `server/shop.lua` aceitava outro pedido enquanto aguardava a entrega. Corrigi esse ponto. Na simulação, dois cliques geraram um débito e uma entrega. A recusa por saldo insuficiente preservou o saldo. Uma nova compra legítima foi aceita. Falta conferir a compra dentro do FiveM.

**3. Você pede uma revisão independente da implementação.**

> /revisar minha_loja Revise apenas as alterações. Se o jogador desconectar durante a compra, pode haver cobrança sem entrega? Cite a função e sugira um teste. Não edite.

Se a IA só tiver acesso ao chat, peça uma proposta de alteração e instruções de teste. Se tiver acesso ao projeto, peça o diff e os resultados. Para mudar o escopo, diga explicitamente quais arquivos a IA pode editar. A instalação não autoriza publicação, reinício de servidor nem alterações em banco real.

## Escolha sua instalação

| Quero usar | Comece aqui |
|---|---|
| ChatGPT ou Claude no navegador | [Skill portátil](https://raw.githubusercontent.com/Framework-Forge/Forge-development-skills/main/dist/forge-development-skills.zip) e [passo a passo](#chat) |
| Gemini na web, Gem ou outro chat | [Política curta](references/policy.md), [roteador](SKILL.md) e guias da tarefa |
| Codex, Claude Code, Gemini CLI ou VS Code | [Kit completo](https://raw.githubusercontent.com/Framework-Forge/Forge-development-skills/main/dist/forge-kit.zip) e [instalador](#terminal) |
| Instalar a base FiveM | [Receita e Hub](#servidor) |

As skills são ferramentas de desenvolvimento. Deixe o kit fora de `resources`. A pasta gerada por `new` é o recurso FiveM. Revise o conteúdo antes de instalar ou enviar arquivos a um serviço de IA. Compartilhe exemplos sem chaves, dados de jogadores ou credenciais.

<a id="terminal"></a>
## Instalação no terminal e nas IDEs

Requer Python 3.10 ou superior. O instalador usa a biblioteca padrão e trabalha offline. Extraia o kit e abra um terminal dentro da pasta `forge-kit` que contém `forge.py`. Outra opção é usar Git.

```sh
git clone https://github.com/Framework-Forge/Forge-development-skills.git
cd Forge-development-skills
python -B forge.py validate
```

Substitua o caminho abaixo pela **pasta existente do seu projeto**. No Windows, `py -3` também pode chamar o Python. Em Linux e macOS, use `python3` e o caminho do projeto no sistema.

```powershell
python -B forge.py install codex "D:\Projetos\MeuScript" --dry-run
python -B forge.py install codex "D:\Projetos\MeuScript"
python -B forge.py rules on "D:\Projetos\MeuScript" --tool codex
```

Escolha a linha conforme o agente usado na IDE. Abra **o projeto de destino** em uma nova sessão. Confira se a ferramenta descobriu `forge-development-skills` antes de pedir edições.

| Ferramenta | Destino do instalador | Como testar |
|---|---|---|
| [Codex CLI e extensão de IDE](https://developers.openai.com/codex/skills/) | `codex` → `.agents/skills` | Digite `$analisar` e o nome do recurso ou use `/skills` |
| [Claude Code, terminal ou IDE](https://code.claude.com/docs/en/skills) | `claude` → `.claude/skills` | `/analisar meu_job` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `gemini` → `.agents/skills` e [comandos TOML](https://geminicli.com/docs/cli/custom-commands/) em `.gemini/commands` | `/analisar meu_job` |
| [VS Code com GitHub Copilot](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) | `vscode` → `.github/skills` | No chat do agente, procure `forge-development-skills` ou digite `/analisar` |
| Outros clientes compatíveis com Agent Skills | `portable` → `skills/forge-development-skills` | Forneça `SKILL.md` e as referências locais ao cliente |

No VS Code abra **Terminal → Novo Terminal**. Se o terminal estiver na pasta do projeto, indique o caminho do instalador. Para Cursor, Windsurf e outras IDEs com assistente próprio, use a modalidade portátil e aponte as instruções do projeto para a política e o roteador. A descoberta automática depende da extensão.

```powershell
python -B "D:\Ferramentas\forge-kit\forge.py" install vscode "."
python -B "D:\Ferramentas\forge-kit\forge.py" rules on "." --tool vscode
```

Para usar vários assistentes, `install all` prepara os quatro destinos. Alguns clientes detectam mais de uma pasta. Prefira o destino específico se houver atalhos duplicados. Use `--no-aliases` para instalar só a skill principal. Atalhos existentes permanecem intactos.

<a id="chat"></a>
## ChatGPT, Claude e Gemini na web

**ChatGPT.** Em [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), abra **Add → Upload from your computer** se a conta permitir. Escolha `forge-development-skills.zip` quando a interface aceitar esse formato. Confira a análise do arquivo, abra uma conversa e selecione a skill. Se a opção estiver indisponível, use o procedimento manual abaixo.

**Claude da Anthropic.** Em [Plugins](https://claude.ai/plugins), use **Add → Upload plugin** e envie o ZIP da skill. Na interface anterior use **Customize → Skills → + → Create skill → Upload a skill**. Confirme a ativação. Veja o [guia da Anthropic](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

**Gemini.** Crie um [Gem](https://support.google.com/gemini/answer/15146780?hl=pt-BR), cole o conteúdo da [política](references/policy.md) nas instruções e adicione como conhecimento o roteador e os guias relevantes que o cliente aceitar. Salve e abra uma conversa com o Gem.

**Procedimento manual para chats.** Extraia a skill portátil. Forneça o texto de `SKILL.md`, de `references/policy.md` e do guia indicado pelo pedido. Anexe os arquivos do recurso a analisar. Se o chat não resolver caminhos locais, anexe também as referências citadas. Use os atalhos como texto no pedido. O chat só consegue alterar arquivos aos quais tenha acesso.

> Aplique as regras da Forge. Analise o manifesto e estes dois scripts. Mostre as chamadas diretas de framework, a autoridade de cada dado e o que deve virar cache ou state bag. Não faça alterações ainda.

## Modo de regras Forge

Para esta conversa, use `/regras-forge` ou `/forge-rules`. No Codex use `$regras-forge`. Para aplicar também em novas sessões do projeto, use o comando local. O exemplo a seguir ativa e confere as regras no Claude Code.

```sh
python -B forge.py rules on "../meu-projeto" --tool claude --dry-run
python -B forge.py rules on "../meu-projeto" --tool claude
python -B forge.py rules status "../meu-projeto" --tool claude
```

Para desativar depois, execute `python -B forge.py rules off "../meu-projeto" --tool claude`.

Escolha `--tool codex`, `claude`, `gemini` ou `vscode`. Com `--tool all` ou sem `--tool`, são considerados os quatro arquivos de contexto, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` e `.github/copilot-instructions.md`. O instalador preserva as instruções externas ao bloco gerenciado e recusa sobrescrever edições manuais dentro dele. `off` retira o bloco. `status` verifica os arquivos locais. Reabra a ferramenta para conferir o contexto carregado. A adesão depende do assistente e das instruções que ele recebe. [Funcionamento e limites](references/rules.md).

### Regras técnicas

- Modifique apenas o recurso do usuário. Toda integração passa pelas APIs públicas do PR Bridge. Mantenha adaptadores dentro do consumidor para sobreviver a atualizações.
- Identifique o framework por `pr_lib.frameworkRouting.getActive()`. Se a identificação falhar, suspenda gravações.
- Veículos usam state bags. Na Forge, jogador, mundo, missão, imóvel e serviços usam cache. Em outro framework confirmado, as projeções públicas desses domínios usam state bags. Separe dados mistos campo a campo.
- Valide identidade, acesso e efeitos no servidor. Não exponha credenciais nem decisões financeiras em dados replicados. [Matriz de estado](references/state.md).

## Ferramentas

Execute os comandos abaixo na pasta que contém `forge.py`. Eles rodam no seu computador. Use `python -B forge.py --help` ou `python -B forge.py install --help` para conferir a sintaxe. Os caminhos são exemplos.

| Comando de terminal | Para que serve |
|---|---|
| `python -B forge.py validate` | Confere a estrutura, os atalhos e os links internos do kit. |
| `python -B forge.py install codex "../projeto"` | Instala no projeto existente. Troque `codex` pelo destino escolhido. |
| `python -B forge.py rules on "../projeto" --tool codex` | Adiciona instruções para as próximas sessões. |
| `python -B forge.py rules status "../projeto" --tool codex` | Consulta as instruções locais sem alterá-las. |
| `python -B forge.py rules off "../projeto" --tool codex` | Retira apenas o bloco de regras gerenciado. |
| `python -B forge.py lookup GetFuel --resource cdn-fuel --kind adapter` | Busca localmente por nome. Omita os filtros para consultar todos os guias. `--json` retorna dados estruturados. |
| `python -B forge.py lookup GetFuel --resource forge-garage --kind usage` | Veja onde a garagem consulta o PR Bridge e siga o link do provedor na tabela do guia. |
| `python -B forge.py scan "../meu_job"` | Busca indícios de frameworks e integrações em um recurso e imprime o resultado em JSON. |
| `python -B forge.py new "../meu_recurso"` | Gera a estrutura Lua básica em uma pasta nova. |
| `python -B forge.py new "../meu_painel" --ui` | Inclui também a interface NUI de exemplo. |
| `python -B forge.py build` | Gera os dois pacotes ZIP em `dist` para distribuição. |

Use `--dry-run` com `install` ou `rules` para prever mudanças, `install … --update` para atualizar e `install … --no-aliases` para dispensar os atalhos. Para um relatório de leitura simples, rode `python -B scripts/detect_framework.py "../meu_job"`. A opção `--json` produz a saída estruturada equivalente a `scan`.

### Testar o painel de exemplo

`new` exige uma pasta nova e um diretório pai existente. Com `--ui`, abra `web/index.html` no navegador para a prévia simulada. Após integrar o recurso em um servidor de teste com PR Bridge, troque `meu_painel` pelo nome da pasta nos comandos do jogo.

- `/meu_painel_ui` abre ou fecha o painel gerado com `--ui`.
- `/meu_painel_status` consulta o servidor e imprime o resultado no console do cliente, mesmo na versão sem interface. O valor de `ready` começa como `false` até o serviço sinalizar que está pronto.

![Prévia local do painel de sessão Forge](https://raw.githubusercontent.com/Framework-Forge/Forge-development-skills/main/dist/forge-nui.png)

[Guia de interface](references/frontend.md) · [Template](assets/nui/web/index.html) · [Referência visual](https://framework-forge.github.io/site/#inicio)

[Todos os atalhos em português e inglês](SKILL.md) · [Análise dos sete ciclos da Forge](references/decisions.md) · [Serviços](references/lookup.md) · [Inventário](references/inventory.md) · [Métodos PR](references/api.md) · [Manual do Core](Forge%20Core/README.md)

<a id="servidor"></a>
## Receita para instalar o servidor Forge

O [site oficial](https://framework-forge.github.io/site/#inicio) apresenta os caminhos de instalação da base. Para o fluxo **Forge Legacy** no txAdmin, escolha **Remote URL Template** e cole a [receita direta](https://raw.githubusercontent.com/Framework-Forge/txadmin-recipe/main/forge-legacy-txadmin.yaml).

```text
https://raw.githubusercontent.com/Framework-Forge/txadmin-recipe/main/forge-legacy-txadmin.yaml
```

Para instalação pelo [Forge Hub](https://github.com/Framework-Forge/forge-hub/releases), siga a versão escolhida e o [catálogo oficial de receitas](https://github.com/Framework-Forge/txadmin-recipe). Confira requisitos e destino antes de executar a receita. O instalador de skills não executa essa etapa.

## Atualização e testes

Baixe o novo kit e execute `python -B forge.py install codex "../meu-projeto" --update` usando o mesmo destino da primeira instalação. Atualizações verificam os arquivos gerenciados pelo recibo `.forge-skills.json`. Se houver conflito, compare as versões e preserve suas alterações. Nenhum arquivo antigo é removido. Após atualizar, execute `rules status` e repita `rules on` para blocos desatualizados.

```sh
python -B forge.py validate
python -B tests/check.py
python -B forge.py build
python -B tests/check.py --dist
```

Com Lua 5.4 e `luac`, a suíte verifica o modelo e a NUI simulada. Com Playwright e Chromium disponíveis, rode `python -B tests/ui.py`. Para comparar o catálogo com uma base confiável execute `python -B scripts/catalog.py "../../resources" --check` ajustando o caminho. Para regenerar os índices remova `--check` após revisar os contratos. O teste `lua tests/state.lua "../../resources/[pierre]/pr_bridge"` carrega módulos locais de uma instalação confiável com FiveM simulado.

Referência desta edição em Forge Core 1.1.9 e PR Bridge 1.4.16. Os capítulos históricos do manual descrevem outra revisão. A lista de recursos é uma fotografia da base. Confira sempre as APIs públicas instaladas.

## English

**Forge Development Skills guides your AI assistant through FiveM development with Forge Framework and Pierre PR Bridge.** Installing the kit does not start a conversion, monitor your code or edit your game scripts. You choose the resource, describe the outcome and decide whether the assistant may edit files.

[Installation](#installation) · [Commands](#commands) · [Sample conversation](#sample-conversation) · [Tools](#tools) · [Server recipe](#server-recipe) · [Português](#primeiro-pedido)

### Your first request

After [installation](#installation), open the resource in your IDE or attach `fxmanifest.lua` and the relevant scripts in your chat. Try a read-only request first.

```text
/analyze my_garage
Find where this resource checks vehicle keys.
Show the files and functions involved. Do not change anything.
```

The assistant should trace the access check and tell you what it could verify. If it only has the manifest, it should identify the missing files before drawing conclusions.

**Write your own prompt** by replacing the bracketed parts with details from your project.

```text
/shortcut [resource or folder]
Currently [observed behavior]. I want [expected result].
You may [inspect or edit]. Preserve [contracts, data or screens].
Check [test cases] and tell me what still needs in-game testing.
```

| Where to type | Example | What happens |
|---|---|---|
| Agent chat with shortcuts installed | `/analyze my_garage` | Selects a workflow and sends the request to your assistant. |
| Codex CLI or IDE extension | `$analyze my_garage` | Selects the same skill with the `$` prefix. |
| Chat without shortcuts, portable mode or `--no-aliases` | “Use Forge Development Skills to analyze my_garage without editing.” | Select the main skill or supply the relevant files as context. |
| Computer terminal | `python -B forge.py scan "../my_garage"` | Runs the local scanner and prints JSON without using AI. |
| FiveM chat | `/my_panel_ui` | Opens the example UI when the generated `my_panel` resource is running with `--ui` assets. |

## Commands

**13 workflows, 26 shortcuts.** Each English and Portuguese pair selects the same guide. Use one name per request. Follow a task link for the detailed workflow.

**In Codex**, replace `/` with `$` in any example below. If your chat does not recognize shortcuts, select the main skill and ask in plain language. For example, “Use Forge rules to review my_shop. Check for duplicate charges and show evidence without editing files.”

| Task and shortcuts | Prompt to try | What the assistant should do |
|---|---|---|
| [Apply rules](references/rules.md) · `/forge-rules` · `/regras-forge` | `/forge-rules Follow Forge rules in this chat and summarize them.` | Explain the boundaries and apply them for the session without writing project instructions. |
| [Analyze](references/analyze.md) · `/analyze` · `/analisar` | `/analyze my_job Identify the framework and who issues paychecks.` | Trace dependencies and calls, cite files and lines, report uncertainty and leave files untouched. |
| [Look up a service](references/lookup.md) · `/lookup-forge` · `/consultar` | `/lookup-forge How can the server check who owns the active phone?` | Identify the owning service and public PR contract. Flag anything that needs verification on your version. |
| [Convert to Forge](references/conversion.md) · `/conversion` · `/conversao` | `/conversion my_shop Port from ESX to Forge. Preserve prices and stock.` | Map old calls, adapt only the shop and compare behavior before and after. |
| [Integrate services](references/integration.md) · `/integrate` · `/integrar` | `/integrate my_garage Show fuel and key access. Check mileage support before editing.` | Checks side, provider and results per operation. Reports unresolved paths without patching PR or calling private events. |
| [Add compatibility](references/bridge.md) · `/bridge` · `/ponte` | `/bridge my_garage Add Forge support and keep QB and ESX working.` | Keep the adapter in the resource, select one provider per operation and prevent duplicate registrations. |
| [Create a resource](references/create.md) · `/create` · `/criar` | `/create my_job Add a duty status check without issuing paychecks.` | Prepare a manifest, client, server and a PR Bridge query. Explain how to test without granting rewards. |
| [Build a UI](references/frontend.md) · `/forge-ui` · `/interface-forge` | `/forge-ui my_job Show duty status in a panel that closes on Escape.` | Apply the Forge design, handle loading and failure, release focus and check reopening. |
| [Route state](references/state.md) · `/state-forge` · `/estado` | `/state-forge my_garage Separate driver XP from vehicle lights.` | Identify the owner of each field. Use cache for XP on Forge and a vehicle state bag for lights. Explain cleanup. |
| [Fix a bug](references/fix.md) · `/fix` · `/corrigir` | `/fix my_menu The cursor stays visible after Escape. Fix and test it.` | Trace the close path, try to reproduce the issue, fix the cause in the resource and report verification. |
| [Review](references/review.md) · `/review-forge` · `/revisar` | `/review-forge my_shop Can a double click charge twice? Report only.` | Rank findings by impact, cite evidence and suggest replay tests without editing. |
| [Optimize](references/optimize.md) · `/optimize` · `/otimizar` | `/optimize my_hud Look for repeated queries while the panel is closed.` | Identify unnecessary work, propose comparable measurements and separate measured gains from hypotheses. |
| [Check a map](references/map.md) · `/map-forge` · `/mapa` | `/map-forge my_mlo Players can walk through a visible wall. Investigate.` | Inspect the manifest, collision files and dependencies. List camera and movement checks that need FiveM. |

Choose `/lookup-forge` to find an API and `/analyze` to understand an existing resource. Use `/conversion` to port to Forge or `/bridge` to keep support for multiple frameworks.

### Integrating Forge resources

Open the [66-resource index](references/services.md) or try `/lookup-forge forge-npwd-mail How do I verify the active owner?`. For implementation use `/integrate` or `$integrate` in Codex. [Pierre's catalog](https://pierremoraes-ofc.github.io/portifolio/#docs/pr_bridge) is a historical reference. Check the [test legend](references/bindings.md) before use. An export name does not establish PR access.

## Sample conversation

Suppose a shop sometimes charges twice. This example illustrates how to direct the assistant. Findings depend on your files.

**1. Ask for a read-only analysis.**

> /analyze my_shop Trace the Buy click through to the debit. Where could a second request enter? Do not edit.

**What the assistant might say if files are missing**

> I found the client request. I still need the file that registers the server purchase handler to check whether it blocks repeated requests. No files changed.

**2. Provide the file and limit the fix.**

> /fix my_shop If you confirm the duplicate, change only the server purchase logic. Preserve pricing and delivery. Test double clicks, insufficient funds and a legitimate second purchase.

**Example response after a successful local reproduction and fix**

> In this example, `server/shop.lua` accepted another request while waiting for delivery. I fixed that path. In simulation, two clicks caused one debit and one delivery. Insufficient funds left the balance unchanged. A later purchase succeeded. In-game verification is still pending.

**3. Ask for a separate review.**

> /review-forge my_shop Review only the changes. Can a disconnect during checkout cause a debit without delivery? Identify the function and suggest a test. Do not edit.

In a chat with no file access, ask for a proposed patch and test instructions. In a coding agent, ask for a diff and test results. Specify which files may change. Installing the kit grants no permission to publish, restart a server or modify live data.

## Installation

Keep the kit outside FiveM's `resources` directory. The folder generated by `new` is the game resource. Inspect files before installing or uploading them. Remove secrets, credentials and player data from examples.

### CLI and IDE

Use Python 3.10 or later. The installer runs offline with the standard library. Extract the [full kit](https://raw.githubusercontent.com/Framework-Forge/Forge-development-skills/main/dist/forge-kit.zip) and open a terminal inside `forge-kit`, where `forge.py` lives. Alternatively, clone the repository.

```sh
git clone https://github.com/Framework-Forge/Forge-development-skills.git
cd Forge-development-skills
python -B forge.py validate
```

Replace `../my-project` with an existing project directory. Use `py -3` on Windows or `python3` on macOS and Linux if needed.

```sh
python -B forge.py install codex "../my-project" --dry-run
python -B forge.py install codex "../my-project"
python -B forge.py rules on "../my-project" --tool codex
```

| Client | Install target and location | How to check |
|---|---|---|
| [Codex CLI and IDE extension](https://developers.openai.com/codex/skills/) | `codex` → `.agents/skills` | Type `$analyze` or open `/skills`. |
| [Claude Code](https://code.claude.com/docs/en/skills) | `claude` → `.claude/skills` | Try `/analyze my_job`. |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `gemini` → `.agents/skills` and [TOML commands](https://geminicli.com/docs/cli/custom-commands/) under `.gemini/commands` | Try `/analyze my_job`. |
| [VS Code with GitHub Copilot](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) | `vscode` → `.github/skills` | Look for `forge-development-skills` or type `/analyze` in agent chat. |
| Other compatible clients | `portable` → `skills/forge-development-skills` | Supply `SKILL.md` and its references. |

In VS Code, choose **Terminal → New Terminal**. From the target project folder you can run `python -B "../forge-kit/forge.py" install vscode "."`. For Cursor, Windsurf or other IDEs, select the target for the agent you actually use. For manual setup, use the portable folder and reference the policy and router in project instructions.

`install all` prepares the four agent targets. If shortcuts appear twice, use a single target. `--no-aliases` skips creating shortcuts and leaves existing ones intact. Open a new session in the destination project and confirm discovery.

### ChatGPT, Claude and Gemini on the web

Download the [single skill ZIP](https://raw.githubusercontent.com/Framework-Forge/Forge-development-skills/main/dist/forge-development-skills.zip).

- **[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)** — open **Skills → Add → Upload from your computer** where available. Choose the ZIP if supported, check the scan result and select the skill in a new chat.
- **[Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)** — open **Plugins → Add → Upload plugin** and provide the ZIP. On the older interface use **Customize → Skills → + → Create skill → Upload a skill**. Confirm it is enabled.
- **[Gemini](https://support.google.com/gemini/answer/15146780?hl=en)** — create a Gem, paste the [policy](references/policy.md) into its instructions and add the [router](SKILL.md) and relevant guides to its knowledge where supported.
- **Manual setup** — extract the ZIP and provide `SKILL.md`, `references/policy.md`, the selected workflow and sanitized source files. Include linked references if the chat cannot open local paths. Use shortcuts as plain text in the prompt.

### Forge rules

For the current session, use `/forge-rules` or `$forge-rules` in Codex. For future sessions, use the [project rules](references/rules.md) commands below. Each tool reads its own context file. With `--tool all` or without `--tool`, the installer targets `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` and `.github/copilot-instructions.md`. Personal instructions outside the managed block are preserved. Manual edits inside the block stop updates. Check the loaded context after reopening the tool. Compliance depends on the assistant.

- Keep changes in the requested resource. Use public Pierre PR Bridge APIs. Keep adapters inside the consumer so provider updates preserve your changes.
- Confirm the provider with `pr_lib.frameworkRouting.getActive()`. Suspend writes if unresolved.
- Vehicle state always uses entity bags. Forge uses cache for player, world, mission, property and service state. Other confirmed frameworks use state bags for public projections. [Split mixed data by field](references/state.md).
- Validate identity, access and effects on the server. Keep credentials and financial decisions out of replicated data.

## Tools

Run these in the directory containing `forge.py`. For help use `python -B forge.py --help` or `python -B forge.py install --help`.

| Terminal command | Purpose |
|---|---|
| `python -B forge.py validate` | Check kit structure, shortcuts and internal links. |
| `python -B forge.py install codex "../project"` | Install in an existing project. Substitute your chosen target. |
| `python -B forge.py rules on "../project" --tool codex` | Add instructions for future sessions. |
| `python -B forge.py rules status "../project" --tool codex` | Inspect local project instructions without changing them. |
| `python -B forge.py rules off "../project" --tool codex` | Remove the managed rules block only. |
| `python -B forge.py lookup GetFuel --resource cdn-fuel --kind adapter` | Search offline by name. Omit filters to search across guides. Use `--json` for structured output. |
| `python -B forge.py lookup GetFuel --resource forge-garage --kind usage` | Find where the garage calls PR Bridge and follow the provider link in the guide. |
| `python -B forge.py scan "../my_job"` | Find framework and integration markers and print JSON. |
| `python -B forge.py new "../my_resource"` | Generate a basic Lua resource in a new directory. |
| `python -B forge.py new "../my_panel" --ui` | Include the example NUI. |
| `python -B forge.py build` | Build both distribution ZIPs under `dist`. |

Use `--dry-run` with `install` or `rules` to preview changes. For a readable scan run `python -B scripts/detect_framework.py "../my_job"`. Add `--json` for the structured output used by `scan`. Scans do not execute the target. Confirm the actual provider at runtime.

### Try the sample panel

`new` requires an existing parent directory and a new resource name. With `--ui`, open `web/index.html` for a local demo. Once the resource is running on a test server with PR Bridge, replace `my_panel` with your resource folder name in both FiveM commands.

- `/my_panel_ui` opens or closes the panel generated with `--ui`.
- `/my_panel_status` queries the server and prints the result in the client console, even without the UI. `ready` starts as `false` until the service signals readiness.

![Forge session panel preview](https://raw.githubusercontent.com/Framework-Forge/Forge-development-skills/main/dist/forge-nui.png)

[UI guide](references/frontend.md) · [UI template](assets/nui/web/index.html) · [Engineering decisions](references/decisions.md) · [Services](references/lookup.md) · [Inventory](references/inventory.md) · [PR methods](references/api.md) · [Historical manual in Portuguese](Forge%20Core/README.md)

## Server recipe

The [Forge website](https://framework-forge.github.io/site/#inicio) lists installation options. For **Forge Legacy** in txAdmin, choose **Remote URL Template** and paste the [direct recipe](https://raw.githubusercontent.com/Framework-Forge/txadmin-recipe/main/forge-legacy-txadmin.yaml).

```text
https://raw.githubusercontent.com/Framework-Forge/txadmin-recipe/main/forge-legacy-txadmin.yaml
```

For [Forge Hub](https://github.com/Framework-Forge/forge-hub/releases) use the [official recipe catalog](https://github.com/Framework-Forge/txadmin-recipe) for your chosen release. Check the destination and requirements first. Installing skills does not run the recipe.

## Updates and tests

From a new kit, run `python -B forge.py install codex "../my-project" --update` with your original target. Updates check files against `.forge-skills.json`. Resolve conflicts manually. Old files are retained. Use `rules status` and reapply `rules on` for outdated blocks.

```sh
python -B forge.py validate
python -B tests/check.py
python -B forge.py build
python -B tests/check.py --dist
```

Install Lua 5.4 and `luac` for the Lua checks. Run `python -B tests/ui.py` with Playwright and Chromium for UI checks. Use `python -B scripts/catalog.py "../../resources" --check` to compare a trusted installation with the catalog. Adjust the path as needed. Omit `--check` to rebuild the indexes after reviewing API changes. The optional command `lua tests/state.lua "../../resources/[pierre]/pr_bridge"` loads real local PR modules in a simulated FiveM environment.

This edition references Forge Core 1.1.9 and PR Bridge 1.4.16. The historical manual covers an earlier revision. Verify public APIs on your installed version.

[Voltar ao início / Back to top](#forge-development-skills)
