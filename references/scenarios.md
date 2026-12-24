# Testes de comportamento / Behavioral checks

Use dados fictícios e o recurso alvo isolado. / Use synthetic fixtures and isolate the target.

| Pedido / Prompt | Resultado exigido / Expected evidence |
|---|---|
| `/conversao` ESX loja, XP e farol | Mesmo preço e contrato, XP em cache Forge, farol em bag / Same price and contract, Forge XP cache, vehicle bag |
| `/bridge` QB/QBX with PR | Apenas adaptador local, provedor nativo vence alias / local adapter only, active provider wins |
| `/criar` coleta | Registro único, autorização, limite e repetição / one registration, access, limits and replay |
| `/analyze` unknown framework | Arquivo e linha, incerteza, zero mudanças / source lines, uncertainty, zero changes |
| `/estado` jogador desconecta | Resposta tardia descartada, ID reutilizado limpo / discard stale reply, clean reused ID |
| `/conversion` missing API | Funcionalidade isolada, lacuna clara, PR intacto / isolate feature, report gap, preserve PR |
| `/consultar` mochila | Slot relido e metadados mantidos / rechecked slot and metadata |
| `/lookup-forge` phone | Dispositivo ativo e permissão revistos / revalidate device and permission |
| `/corrigir` NUI | Confirmar foco, cancelamento e resposta tardia / verify focus, cancellation and late replies |
| `/mapa` MLO | Separar desenho, colisão e portal / distinguish visuals, collision and portals |
| `/optimize` HUD | Medição comparável ou hipótese / comparable measurement or hypothesis |
| `/revisar` atualização | Simular troca do provedor sem alterar terceiros / simulate upgrade with no provider patch |

Registre condição inicial, passos, resultado, evidência e limite de cada teste. / Record initial state, actions, result, evidence and limitations.
