# Análise sem escrita / Read-only analysis

[Recursos / Resources](services.md) · [Validação / Evidence](bindings.md) · [Exemplos / Examples](integration.md) · [Funções / Functions](pr-functions.md)

**PT** — Localize `fxmanifest.lua` ou `__resource.lua` do alvo. Leia os arquivos que ele carrega, na ordem declarada, antes de inferir o comportamento. Na pasta da skill, execute `python -B scripts/detect_framework.py "CAMINHO" --json`. O utilitário apenas lê arquivos. Verifique manualmente os casos `mixed` e `unknown` e os arquivos ignorados. Sinais estáticos não determinam a framework em execução. Compare bootstrap, chamadas concretas, versão instalada e `pr_lib.frameworkRouting.getActive()`.

Siga um caso de uso da entrada até o resultado. Para cada borda, identifique produtor, consumidor, lado, chave, permissão, falha e como liberar o estado. Separe chamadas PR, acesso direto a outra dependência, evento nativo e compatibilidade preexistente. Descreva o impacto antes de propor conversão.

**EN** — Locate the manifest and inspect loaded files in order. Run `python -B scripts/detect_framework.py "PATH" --json` from this skill. Review mixed, unknown and skipped sources manually. Confirm runtime provider via PR. Trace one user action end to end. Identify producer, consumer, side, key, permission, failure and cleanup. Distinguish PR calls, direct dependencies, engine events and compatibility. Report evidence and impact without editing.

| Arquivo e linha / Source | Entrada / Input | Lado / Side | Autoridade / Owner | Efeito / Effect | Teste / Check |
|---|---|---|---|---|---|
| `server/main.lua` · handler | `:status` | servidor | sessão | lê cache ou bag | troca de personagem |

**Limites / Limits** — Regex em Lua, JS, TS e C#. Há falsos positivos em strings, comentários e arquivos fora do manifesto. Pode omitir aliases, chamadas indiretas e código compilado. Exclui dependências empacotadas, builds, recursos aninhados e arquivos grandes. / Heuristics only. String matches and unloaded files can mislead. Indirect calls and compiled assets need manual review. Never execute untrusted input. [Próximo passo / Next](conversion.md).
