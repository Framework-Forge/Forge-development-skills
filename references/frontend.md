# Interfaces Forge / Forge frontend

A [página da Forge](https://framework-forge.github.io/site/#inicio) é a referência visual. Para iniciar, use `python -B forge.py new "../meu_painel" --ui` no kit ou consulte o [HTML](../assets/nui/web/index.html), [CSS](../assets/nui/web/forge.css), [JavaScript](../assets/nui/web/app.js) e [cliente Lua](../assets/nui/client/panel.lua). O exemplo é uma NUI original com os tokens do site. / The Forge site is the visual reference. The sample is an original NUI built around its design tokens.

| Elemento / Element | Valor do site / Site token | Uso / Usage |
|---|---|---|
| Destaque / Accent | `#ff7a1a`, hover `#ff8c2a` | ação principal e foco / primary action and focus |
| Fundo / Background | `#0a0a0c`, `#121214` | topo e superfície / header and surface |
| Cartão e entrada / Card and input | `#18181c`, `#0f0f11` | grupos e formulários / groups and forms |
| Bordas / Borders | `#1f1f24`, `#2d2d35` | divisórias e contorno / dividers and outlines |
| Texto / Text | branco, `#8e8e9f` | aumente contraste conforme o fundo / raise contrast as needed |
| Tipografia / Type | Space Grotesk, Inter, JetBrains Mono | título, corpo, dados técnicos / titles, body, technical text |
| Raios / Corners | 4, 8, 12, 16 px | controles menores até painel / control to panel |

## PT

1. Respeite o fluxo existente e preferências do usuário. Em interfaces novas use uma ação principal clara, cabeçalho com contexto e saída, grupos por tarefa, mensagens de erro recuperáveis e ícones acompanhados de rótulo. Adapte ao tamanho da tela e à área segura. Não pinte o jogo inteiro para exibir um painel.
2. O template usa fontes disponíveis no sistema. Para tipografia exata, distribua fontes locais com licença e entradas de manifesto correspondentes. Não dependa da rede no CEF.
3. Abrir `web/index.html` como arquivo mostra apenas dados de demonstração. No FiveM use `/meu_painel_ui` com a integração já pronta. A NUI inicia oculta e pede ao callback PR somente a prontidão da sessão. O servidor é dono do efeito. Ao fechar descarte respostas antigas e solte o foco.
4. Teste 1280×720, 1920×1080 e ultrawide. Confira TAB, Esc, perda de foco, reabertura, latência, erro, idioma, texto longo, redução de movimento e cancelamento. Meça animação em quadros intermediários. Confira o build indicado pelo manifesto.

## EN

Preserve existing behavior and explicit user choices. Give new screens a clear primary action, context, exit and recoverable states. Use local licensed fonts or the supplied system fallbacks. The file preview uses demo data. In game, open with the resource name followed by `_ui`. Keep the body transparent while closed. Verify keyboard access, stale responses, error handling, close/reopen and cleanup at common and ultrawide resolutions. Test actual CEF separately. [NUI / RPC](fivem.md).
