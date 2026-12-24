# Integração por operação / Integrate by operation

[Recursos / Services](services.md) · [Legenda / Legend](bindings.md) · [Pierre PR Bridge](pr-functions.md) · [Estado / State](state.md)

## PT

Use `/integrar` para aplicar uma API a um recurso do usuário. Para consultar sem editar use `/consultar`. Para múltiplos frameworks veja [ponte](bridge.md).

1. Identifique o resultado, o consumidor, os serviços envolvidos e a versão instalada. Se o pedido for só de análise, não edite. Leia o guia de cada dono necessário.
2. Monte uma linha por operação com lado, parâmetros, origem, provedor selecionado, assinatura pública, retorno, permissão, tratamento da falha e teste. Verifique primeiro o [mapa de chamadas](bindings.md). Confira a assinatura no bootstrap e no adaptador instalado. Use o catálogo histórico como pista. Um listener, uma string igual ou `pr_lib.addExports` não publicam um novo método em `pr_lib`.
3. Implemente somente no consumidor. Carregue `@pr_bridge/init.lua` antes dos scripts que usam `pr_lib` e declare `dependency 'pr_bridge'` no manifesto se necessário. Sem API pública comprovada, isole aquela operação e informe a lacuna. Não crie uma ponte editando o provedor, não leia banco alheio e não contorne a ausência com um evento privado.
4. Na Forge, separe cache do jogador e do mundo dos state bags de veículo. Para outro provedor identificado use a [matriz de estado](state.md). Bloqueie gravações se o provedor estiver indefinido. Depois de uma espera, confirme novamente sessão, entidade e permissão no servidor.
5. Teste sucesso, ausência, acesso negado, repetição e encerramento. Diga quais chamadas passaram no código local, quais foram simuladas e o que ainda precisa de jogo e persistência.

## EN

Use `/integrate` to implement a consumer operation. Use `/lookup-forge` for read-only research or [bridge](bridge.md) for multiple frameworks.

1. Identify the requested outcome, target resource, providers and installed versions. Keep analysis requests read-only. Load just the relevant owner guides.
2. For each operation record side, arguments, source, selected provider, public signature, result, permission, failure behavior and test. Check the [call map](bindings.md), bootstrap and installed adapter. Treat historical references as search hints. A listener, similar name or `pr_lib.addExports` does not publish a new method on `pr_lib`.
3. Change the consumer only. Load `@pr_bridge/init.lua` before using `pr_lib` and declare `dependency 'pr_bridge'` in the manifest if needed. Isolate unresolved capabilities and report them. Do not patch the provider, query another service's storage or invoke private events.
4. Separate player and world cache from vehicle state bags on Forge. Follow the [state guide](state.md) for another confirmed framework. Suspend writes for unknown providers. Revalidate session, entity and server permission after yielding.
5. Test success, absence, denied access, repeated requests and shutdown. Distinguish source evidence, simulated results and outstanding game or persistence checks.

## Exemplo de pedido / Sample request

```text
/integrar minha_garagem Mostre combustível e acesso ao carro.
Quero quilometragem se houver API pública. Preserve preços e estoque.
Liste o que está disponível antes de editar.
```

```text
/integrate my_garage Show fuel and vehicle access.
Include mileage if a public API exists. Preserve prices and stock.
List available operations before editing.
```

| Operação / Operation | Escolha / Choice | Comportamento esperado / Expected behavior |
|---|---|---|
| [Combustível / Fuel](services/cdn-fuel.md) | C · `pr_lib.fuel.GetFuel(vehicle)` | Entidade local válida, CDN selecionado. Zero também pode indicar ausência. / Require a valid local vehicle and CDN. Zero may mean missing entity. |
| [Chaves / Keys](services/pr_carkeys.md) | S · `pr_lib.vehicleKey.HavePermanentKey(source, plate)` | Este adaptador consulta acesso geral. Não garante posse ou tipo de chave. / This adapter checks general access. It cannot establish ownership or key type. |
| [Quilometragem / Mileage](services/pr_mileage.md) | sem rota confirmada / no confirmed path | Não inventar método. Ocultar o campo até haver contrato verificável. / Hide the field until a public contract is verified. |
| [Imóvel / Property](services/forge-housing.md) | S · `pr_lib.housing.IsOwner(src, property_id)` | Validar identidade e imóvel. Provedor ausente não autoriza. / Verify identity and property. Deny access when unavailable. |

### Cliente / Client

Exemplo local de leitura com o adaptador CDN selecionado. Não use o valor do cliente para cobrar. / Local read example for the selected CDN adapter. Never bill from a client reading.

```lua
local function readFuel(vehicle)
    local api = pr_lib and pr_lib.fuel
    if not api or type(api.GetFuel) ~= 'function' or type(api.GetResourceName) ~= 'function' then
        return nil, 'fuel_unavailable'
    end
    if api.GetResourceName() ~= 'cdn-fuel' then return nil, 'unexpected_provider' end
    if not vehicle or not DoesEntityExist(vehicle) or GetEntityType(vehicle) ~= 2 then
        return nil, 'missing_vehicle'
    end
    local ok, amount = pcall(api.GetFuel, vehicle)
    if not ok or type(amount) ~= 'number' or not DoesEntityExist(vehicle) then
        return nil, 'fuel_unavailable'
    end
    return amount
end
```

### Servidor / Server

Use o `source` do servidor. Compare a identidade e o aparelho com a nova leitura depois de operações assíncronas. / Use the server-provided source. Re-read and compare both identity and device after async work.

```lua
local function activeDevice(src)
    local api = pr_lib and pr_lib.phone
    if not api or type(api.GetActiveContext) ~= 'function' then return nil, 'phone_unavailable' end
    local ok, ctx = pcall(api.GetActiveContext, src)
    if not ok or type(ctx) ~= 'table' or not ctx.ownerIdentifier or not ctx.deviceId then
        return nil, 'no_active_device'
    end
    return ctx.ownerIdentifier, ctx.deviceId
end
```

Confirme que o proprietário pode ler o registro solicitado. A posse do aparelho sozinha não autoriza administrar contas. / Check that the owner may access the requested record. Device possession alone does not grant account administration.
