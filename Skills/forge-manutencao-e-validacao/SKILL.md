---
name: forge-manutencao-e-validacao
description: Diagnostica regressões Forge em boot, sessão, HUD, Core, PR Bridge, Hub e receita e registra evidências de validação local e em jogo.
---

> **Consumidor / Consumer** — Edite só o recurso solicitado. Use APIs públicas do PR Bridge. Forge usa cache fora dos veículos. Veículos usam state bags em todas as bases. Demais frameworks confirmadas usam bags. Separe os dados mistos. / Edit only the requested resource. Use public PR APIs. Forge uses cache except for vehicles. Vehicles always use state bags. Other confirmed providers use bags. Split mixed fields. [Estado / Routing](../../references/state.md) · [Fluxos / Workflows](../../SKILL.md).

# Manutenção e validação

1. Abra o `AGENTS.md` e confira qual recurso está rodando, versão, manifesto e fontes atuais. Em tarefas de migração do núcleo, siga a leitura e as autorizações da documentação de migração indicada pelo workspace.
2. Registre o sintoma e o caminho de entrada. Siga do clique, comando ou evento até o dono do estado e o efeito observado. Identifique se a falha está no produtor, no transporte, na autorização, na persistência ou na projeção da tela.
3. Reproduza com a menor combinação que atravesse a fronteira que falhou. Inclua um caso autorizado e um recusado. Para sessão, simule logout e entrada durante um await. Para menu, observe foco e retorno. Para callback, registre e valide no host efetivo.
4. Preserve os contratos e dados já usados. Aplique a menor correção que resolve a causa. Siga o escopo autorizado para restart, SQL, dados e instalação. Em alterações de ciclo de salvamento, confira também carga, identidade e efeitos na saída e reentrada.
5. Registre caminho, função, cenário, estado antes e depois e evidência. Indique se cada resultado foi conferido no código, em reprodução isolada ou no FiveM. Um arranque de processo, uma conexão bem-sucedida e uma operação persistida são verificações próprias.

Leia [casos das conversas e roteiros de diagnóstico](references/casos-e-verificacao.md) para exemplos de investigação e os respectivos critérios de comprovação.
