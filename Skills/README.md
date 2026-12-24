# Skills da Forge

Para instalar use o [roteador bilíngue / bilingual router](../SKILL.md). Para conversão e scripts novos use as [regras de estado / state rules](../references/state.md) e o [catálogo de serviços / service directory](../references/lookup.md).

## Guias de domínio / Domain guides

Guias em Markdown para uma IA implementar, revisar ou diagnosticar recursos da Forge. Cada `SKILL.md` é uma entrada independente. Em outra ferramenta, indique o arquivo como contexto. Os exemplos mais longos ficam nas referências de cada guia.

| Quero fazer | Abra |
| --- | --- |
| Ligar menu pai e filho, incluir um recurso no `/forgecore` ou devolver o foco ao menu anterior | [Menus e navegação](forge-menus/SKILL.md) |
| Ler nome, personagem, saúde, saldo, telefone, imóveis, veículos, inventário ou skills de jogo | [Dados do jogador](forge-dados-jogador/SKILL.md) |
| Portar um recurso, importar o PR Bridge, escolher um provedor, registrar callbacks ou enviar avisos | [Integração pelo PR Bridge](forge-integracao-pr-bridge/SKILL.md) |
| Implementar estoque, compra, edição de JSON, administração de slots ou regras de itens e armas | [Inventário e transações](forge-inventario-e-transacoes/SKILL.md) |
| Diagnosticar fluxo quebrou, revisar persistência, reproduzir regressão ou trabalhar no Hub e na receita | [Manutenção e validação](forge-manutencao-e-validacao/SKILL.md) |

As referências consideram o código local do Forge Core **1.1.4** e do PR Bridge **1.4.10**, conferido em 24 de novembro de 2026. Ao trabalhar em outro checkout, confira os manifestos e siga a implementação usada naquela base. As orientações valem para tarefas sobre a Forge e complementam o [Manual do Forge Core](../Forge%20Core/README.md) e o [histórico das conversas](../Forge%20Core/08-historico.md).
