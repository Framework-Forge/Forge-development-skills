# Forge Core

Manual para administradores, operadores de servidor e desenvolvedores. O núcleo mantém personagens, sessões, regras e dados da framework. Para desenvolver um recurso que use essas capacidades, comece pelo PR Bridge.

| Parte | Capítulo | Quando consultar |
| --- | --- | --- |
| I | [Primeiros passos e funcionamento](01-funcionamento.md) | Instalar, entender dependências, conferir a inicialização |
| I | [Contas, personagens e sessões](02-personagens.md) | Investigar entrada, slots, spawn, reconexão e saída |
| I | [Persistência e salvamento](03-persistencia.md) | Alterar o intervalo ou entender o que é gravado em SQL ou JSON |
| II | [Painéis, acesso e operação](04-operacao.md) | Encontrar ferramentas, permissões e caminhos de diagnóstico |
| II | [Domínios de jogo e ferramentas](05-dominios.md) | Entender lojas, estoques, inventário, empregos, VIP, skills e mundo |
| III | [Integrar pelo PR Bridge](06-integracao-pr-bridge.md) | Criar recursos portáveis e diagnosticar transporte |
| III | [Exports e interfaces de compatibilidade](07-exports.md) | Identificar cada export, seu contexto e a implementação |
| IV | [Histórico de decisões e correções](08-historico.md) | Entender escolhas das conversas Forge Framework e mudanças verificadas |
| IV | [Mapa de fontes e configurações](09-mapa-de-fontes.md) | Localizar arquivos, funções e configurações da edição |
| IV | [Comandos, eventos e callbacks](10-comandos-e-eventos.md) | Rastrear comandos, permissões e eventos operacionais |
| IV | [Imagens e diagramas](Imagens/README.md) | Relacionar capturas e diagramas aos passos do manual |

## Como ler as referências

Os caminhos em `kernel/`, `data/` e `docs/` são relativos a `resources/[forge]/forge-core`. Os caminhos começados em `resources/` são relativos ao diretório da base. As linhas valem para a edição local usada nesta auditoria. Se o arquivo mudou, busque o identificador citado ao lado da linha. Um arquivo pode existir no diretório sem fazer parte do caminho executado pelo manifesto.
