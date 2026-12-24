# Serviços da Forge / Forge services

[Recursos / Resources](services.md) · [Validação / Evidence](bindings.md) · [Exemplos / Examples](integration.md) · [Funções / Functions](pr-functions.md)

Esta edição consultou `forge-core` 1.1.9 e `pr_bridge` 1.4.16. O manual antigo documenta outra revisão. A presença de um script não prova que exista contrato público para qualquer operação. / This edition checked these manifest versions. The older manual targets another revision. A script on disk does not guarantee public integration.

1. Ache o proprietário no [inventário de manifestos](inventory.md). / Find the owner by manifest.
2. Localize a família no bootstrap PR, o [schema Forge](api.md) quando se tratar da framework e o método realmente instalado no lado correto. Compare com um consumidor. / Trace from public PR bootstrap to the selected implementation on the correct side and compare a real consumer.
3. Registre entrada, permissão, formato de retorno, invalidação e teste de falha. Se faltar contrato, entregue a parte viável no consumidor e documente o que depende de publicação futura. / Record input, permission, return shape, invalidation and a negative test. Isolate missing APIs and document the gap. Never patch a provider.

## Celular / Phone

Em `[voice]/forge-npwd-mail/server/server.lua`, confira `pr_lib.phone.GetActiveOwnerIdentifier(src)` e `:mail:getMail`. Separe jogador, personagem, dispositivo ativo e dono da mensagem. Valide o vínculo de novo em leitura, atualização e exclusão após await. Nenhum identificador enviado pela NUI prova acesso. Na troca de aparelho descarte a resposta anterior. Os apps de garagem, moradia, banco e loja têm manifestos próprios.

Trace active device ownership in the mail consumer. Check the requested record belongs to the current device owner, revalidate after yields and discard responses from the previous device. Each app has its own manifest. Follow PR phone and database contracts, never import a private phone adapter or reuse another app's callback as a public API.

## Academia / Gym

`[forge]/forge-gym/server/skills.lua` usa `pr_lib.framework.GetIdentifier`, publica uma cópia de valores em `pr_lib.cache.set` e limpa em `clear`. O exemplo mostra uma chave local do próprio produtor. Não leia a chave privada de outro script. Confira `server/academy.lua` para matrícula e `client/workout.lua` para interação. Um treino exige validar matrícula, local, intervalo e limite de ganho no servidor. Teste desconexão antes de concluir.

Separate membership, exercise animation and server progression. Validate location, cadence, session and reward cap. A producer's private cache is not a public getter. Ask PR for an exposed capability. Test cancellation, duplicate finish and session change.

## Mochila e inventário / Backpack and inventory

`[forge]/forge-backpack/server/backpacks.lua` ilustra `pr_lib.inventory.GetInventoryItems`, registro de utilizáveis e hooks `swapItems` e `buyItem`. Confirme suporte do provedor antes de registrar. Releia slot e identificação da mochila ao abrir. Recuse contêiner dentro de si, verifique peso e regras de armas, trate transferência concorrente e preserve metadados.

Resolve the actual bag and owner server-side, check containment, weight and weapon rules, and re-read slot after a transfer. Exercise a full inventory, cancellation and concurrent moves. [Slots, lojas e compras / Slots and purchases](../Skills/forge-inventario-e-transacoes/SKILL.md).

## Rotas adicionais / Other areas

| Pedido / Need | Comece em / Start at | Teste / Test |
|---|---|---|
| Jogador, saúde, emprego / player, health, job | [Dados](../Skills/forge-dados-jogador/SKILL.md), `pr_lib.framework`, `forge-jobcenter` | troca de personagem, zero / swap, zero |
| Garagem, combustível, chaves / garage, fuel, keys | `forge-garage/server/parking.lua`, `pr_lib.garage`, `pr_lib.vehicleKey`, [estado](state.md) | modelo, dono, placa, net ID recriado / model, owner, plate, reused ID |
| Habitação, higiene e shells / housing | `forge-housing/shared/hygiene.lua`, `pr_lib.housing`, `forge-shellcreator`, [mapas](map.md) | visitante, bucket, saída / visitor, bucket, exit |
| Loja VIP, crafting, negócios / commerce | `forge-vipstore`, `forge-crafting`, `forge-boss`, `pr_lib.inventory`, `pr_lib.banking` | preço no servidor, estoque, rollback / server price, stock, rollback |
| HUD, aparência, radial, chat / UI | `forge-hud`, `forge-appearance`, `forge-radialmenu`, [menus](../Skills/forge-menus/SKILL.md) | foco, cancelamento, reentrada / focus, cancel, re-entry |
| Polícia e empregos / police and jobs | `forge-police`, `forge-jobcenter`, `pr_lib.ace` e `framework` | permissão no servidor / server permissions |
| Mapeamento / world assets | `[mapping]`, `[props-and-peds]`, `[clothing]` | [mapas / maps](map.md) |
| Voz e recursos externos / voice and external tools | [manifestos](inventory.md), `pr_bridge/init.lua` | confirmar API, isolar se ausente / confirm PR API or isolate |

Para outros recursos, abra o manifesto indicado e siga [análise](analyze.md). / For other resources trace the selected manifest using the analysis workflow.
