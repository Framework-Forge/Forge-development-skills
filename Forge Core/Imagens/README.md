# Diagramas / Diagrams

## Fluxo de salvamento por personagem

```mermaid
flowchart TD
    A["Captura a lista de jogadores"] --> B{"Lista vazia?"}
    B -- Sim --> C["Aguarda 5 segundos"] --> A
    B -- Não --> D["Calcula a pausa para a rodada"]
    D --> E["Resolve sessão e pede snapshot"]
    E --> F{"A mesma sessão continua?"}
    F -- Sim --> G["Lock por citizenid, status e posição"]
    G --> H["Upsert SQL com até três tentativas"]
    F -- Não --> I["Ignora a entrada antiga"]
    H --> J["Aguarda a pausa"]
    I --> J
    J --> K{"Terminou a lista?"}
    K -- Sim --> A
    K -- Não --> E
```

Veja os intervalos, ramos de falha e pontos de alteração no [capítulo de persistência](../03-persistencia.md).
