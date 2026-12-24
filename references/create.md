# Criação / Creation

[Recursos / Resources](services.md) · [Validação / Evidence](bindings.md) · [Exemplos / Examples](integration.md) · [Funções / Functions](pr-functions.md)

**PT** — Escolha nome único, domínio, permissão, interface e persistência. No kit extraído use `python -B forge.py new "../meu_recurso"`. A pasta pai deve existir. Em uma skill instalada, copie apenas [o modelo](../assets/resource/fxmanifest.lua) e seus três arquivos Lua para uma pasta nova. Nomes de 1 a 32 letras ASCII, dígitos, _ ou hífen mantêm o canal compatível. Para recurso existente use [ponte](bridge.md).

O cliente registra `/<nome>_status`. Em jogo o comando lê a projeção `ready` do próprio jogador pelo callback PR. Até que o serviço publique o valor, retorna falso. Adicione `ForgeConsumerState.set('player', src, 'ready', true)` somente no ponto de prontidão já confirmado no servidor. Chame `clearSession(src)` na troca de personagem. O exemplo demonstra transporte e estado, sem dar dinheiro, permissão ou item.

**EN** — Choose a unique resource name, owner, permissions, interface and persistence. In the kit run `python -B forge.py new "../my_resource"` with an existing parent. For an installed skill copy the four linked files into a new directory. Use 1–32 ASCII letters, digits, underscores or hyphens. Existing project? Follow [bridge](bridge.md). The read-only in-game probe `/<name>_status` fetches the caller’s ready flag. Default is false. Set readiness only on an authorized server lifecycle event and call `clearSession(src)` on character change. This grants no privileges.

- [Manifesto / Manifest](../assets/resource/fxmanifest.lua) → [estado servidor / server state](../assets/resource/server/state.lua) → [callback](../assets/resource/server/main.lua) ↔ [cliente / client](../assets/resource/client/main.lua).
- Confirme ordem, OneSync para entidades em rede, admissão e permissões. Verifique ausência, falso, verdadeiro, saída, reentrada, dependência indisponível e descarte. / Check load order, OneSync for network entities, admission, rights, missing data, false, true, reconnect, dependency failure and teardown.
- Não registre automaticamente no CFG ou no PR. / No automatic registration in server configuration or PR.
