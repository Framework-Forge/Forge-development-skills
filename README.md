# Forge Development Skills

**Assistentes de IA para desenvolver recursos FiveM com Forge Framework e Pierre PR Bridge.** Guias em português e inglês, 12 fluxos, 24 atalhos, instalador local e exemplo de NUI.

[Site da Forge](https://framework-forge.github.io/site/#inicio) · [Baixar kit completo](https://raw.githubusercontent.com/Framework-Forge/Forge-development-skills/main/dist/forge-kit.zip) · [Baixar skill para chat](https://raw.githubusercontent.com/Framework-Forge/Forge-development-skills/main/dist/forge-development-skills.zip) · [Comandos](SKILL.md) · [English](#english)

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

Para esta conversa, use `/regras-forge` ou `/forge-rules`. No Codex use `$regras-forge`. Para aplicar também em novas sessões do projeto, use o comando local. Exemplo para Claude Code:

```sh
python -B forge.py rules on "../meu-projeto" --tool claude --dry-run
python -B forge.py rules on "../meu-projeto" --tool claude
python -B forge.py rules status "../meu-projeto" --tool claude
python -B forge.py rules off "../meu-projeto" --tool claude
```

Escolha `--tool codex`, `claude`, `gemini` ou `vscode`. Sem `--tool` são considerados os quatro arquivos de contexto, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` e `.github/copilot-instructions.md`. O instalador preserva as instruções externas ao bloco gerenciado e recusa sobrescrever edições manuais dentro dele. `off` retira o bloco. `status` verifica os arquivos locais. Reabra a ferramenta para conferir o contexto carregado. A adesão depende do assistente e das instruções que ele recebe. [Funcionamento e limites](references/rules.md).

### Regras técnicas

- Modifique apenas o recurso do usuário. Toda integração passa pelas APIs públicas do PR Bridge. Mantenha adaptadores dentro do consumidor para sobreviver a atualizações.
- Identifique a framework por `pr_lib.frameworkRouting.getActive()`. Se a identificação falhar, suspenda gravações.
- Veículos usam state bags. Na Forge, jogador, mundo, missão, imóvel e serviços usam cache. Em outra framework confirmada, as projeções públicas desses domínios usam state bags. Separe dados mistos campo a campo.
- Valide identidade, acesso e efeitos no servidor. Não exponha credenciais nem decisões financeiras em dados replicados. [Matriz de estado](references/state.md).

## Exemplos

```sh
python -B forge.py scan "../meu_job"
python -B forge.py new "../meu_recurso"
python -B forge.py new "../meu_painel" --ui
```

`scan` gera evidências por arquivo e linha sem executar o script. `new` exige uma pasta nova e um diretório pai existente. Com `--ui`, abra `web/index.html` no navegador para a prévia simulada. Depois de integrar o recurso em ambiente de teste com PR Bridge, use `/meu_painel_ui` e `/meu_painel_status` dentro do jogo. A prontidão começa falsa até o serviço publicá-la.

![Prévia local do painel de sessão Forge](https://raw.githubusercontent.com/Framework-Forge/Forge-development-skills/main/dist/forge-nui.png)

[Guia de interface](references/frontend.md) · [Template](assets/nui/web/index.html) · [Referência visual](https://framework-forge.github.io/site/#inicio)

- `/conversao meu_job` — porte o recurso ESX preservando comandos, dados e pagamentos.
- `/bridge minha_garagem` — mantenha suporte QB e ESX, separe XP do motorista e estado do veículo.
- `/interface-forge` — crie uma NUI de academia seguindo a identidade da Forge.
- `/consultar` — localize o contrato de mochila, slots e metadados.
- `/revisar` — valide o fluxo, os limites de autoridade e a limpeza de sessão.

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

<a id="english"></a>
## English

Download the [full kit](https://raw.githubusercontent.com/Framework-Forge/Forge-development-skills/main/dist/forge-kit.zip), extract it outside FiveM resources and open a terminal in `forge-kit`. Use Python 3.10+. Select `codex`, `claude`, `gemini`, `vscode`, `all` or `portable`. Use an existing project directory.

```sh
python -B forge.py install gemini "../my-project" --dry-run
python -B forge.py install gemini "../my-project"
python -B forge.py rules on "../my-project" --tool gemini
python -B forge.py scan "../my-project"
python -B forge.py new "../my_panel" --ui
```

Reopen the target project. Try `/conversion my_job`, `/forge-ui` or `/forge-rules`. In Codex use `$conversion`. Use `rules status` or `rules off` with the same path and tool to inspect or disable project instructions. Use `--update` to refresh unmodified files.

For ChatGPT or Claude use the [single skill ZIP](https://raw.githubusercontent.com/Framework-Forge/Forge-development-skills/main/dist/forge-development-skills.zip) where uploads are supported. For a Gem or a chat without a skill installer, provide [policy](references/policy.md), [router](SKILL.md), the selected workflow and sanitized target files. [Full instructions](#chat). The [server recipe](#servidor) is separate. Only edit the consumer. Never patch PR Bridge or Forge Core to add an integration.
