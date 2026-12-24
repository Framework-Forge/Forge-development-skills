# Modo Forge / Forge mode

**Nesta conversa.** Ao receber `/regras-forge` ou `/forge-rules`, leia [a política](policy.md) e aplique-a às tarefas da Forge/FiveM nesta sessão. Resuma o escopo e siga o pedido de desenvolvimento atual. A ativação na conversa não autoriza edição dos arquivos de instruções. Se a pessoa pedir apenas diagnóstico, não faça alterações.

**This conversation.** Read the [policy](policy.md) and follow it for Forge/FiveM tasks in this conversation. Summarize scope and continue the current request. Session mode gives no permission to edit project instructions. Analysis stays read-only.

## Persistência opcional / Optional project persistence

No kit completo, com o projeto escolhido pelo usuário, use / From the full kit, using the user's project folder:

```sh
python -B forge.py rules on "./project" --dry-run
python -B forge.py rules on "./project"
python -B forge.py rules status "./project"
python -B forge.py rules off "./project"
```

Use `--tool codex`, `--tool claude`, `--tool gemini` ou `--tool vscode` para limitar a um assistente. O padrão `all` escreve um bloco delimitado nos arquivos de contexto correspondentes. `status` indica presença local e `outdated` indica texto antigo. Edite instruções próprias fora dos marcadores. `off` retira o bloco e mantém o restante, inclusive arquivos que ficaram vazios. Arquivos de contexto são compartilhados com a equipe se versionados. O desligamento passa a valer nas próximas sessões. Para chats sem sistema de arquivos, forneça o texto de política nas instruções do projeto.

Use `--tool` to scope the action. The default targets all four project instruction files. Review changes before sharing. Keep personal edits outside the managed block. Status checks the files only. Turning the mode off preserves other text and leaves newly empty files in place. Reopen the client and verify loaded context. On chat-only clients use the policy as project instructions.

[Codex AGENTS.md](https://developers.openai.com/codex/guides/agents-md/) · [Claude Code CLAUDE.md](https://code.claude.com/docs/en/memory) · [Gemini CLI GEMINI.md](https://geminicli.com/docs/cli/gemini-md/) · [VS Code copilot-instructions.md](https://code.visualstudio.com/docs/agent-customization/custom-instructions).
