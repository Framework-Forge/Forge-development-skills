# Mapas, interiores e stream / Mapping

**PT** — Se o pedido envolve apenas arquivos de mapa, mantenha o recurso de stream independente. Caso haja integração de serviços, o código consumidor usa PR. Separe `.ymap` (instâncias), `.ytyp` (arquétipos, MLO), `.ydr` (modelo), `.ytd` (texturas), `.ybn` (colisão) e `.ymf` (manifesto de mapa). Faça inventário de nomes e dependências, colisões de hash, versão de jogo, coordenadas e arquivos faltantes. Não confunda objetos visíveis com colisão ou água simulada com volume de água funcional.

```lua
fx_version 'cerulean'
game 'gta5'
this_is_a_map 'yes'
-- Only when this dictionary exists in the target.
files { 'stream/example.ytyp' }
data_file 'DLC_ITYP_REQUEST' 'stream/example.ytyp'
```

Em mapa já instalado, confira capitalização e cada `data_file`. Não declare dicionários duplicados. Diferencie IPL solicitado em tempo de execução e mapa carregado por stream. Só remova na saída o IPL que o próprio script possui. No MLO confira limites de salas, orientação de portais, conjuntos de entidades e oclusão. Em shell dinâmica confira pivô, rotação, escala, chão, teto, bucket e ciclo de criação e descarte.

**EN** — Keep asset-only maps independent. Route script integrations through PR. Audit placement, archetypes, models, textures, collision and manifest dependencies. Verify dictionary paths, casing, duplicates and game build. Use the example only with the actual dictionary present. Distinguish streamed maps from runtime IPL activation and release only what this consumer owns. Inspect MLO rooms, portals, entity sets and culling. Test shell pivot, rotation, floor levels, bucket and disposal.

**Validação / Test** — caminhe, pule e gire a câmera em ambos os lados, verifique portas, chuva, teto, streaming à distância, ida e volta, duas sessões e entidades órfãs. / Walk, jump, rotate camera on both sides, verify doors, rain, roof, distance streaming, re-entry, concurrent sessions and orphan cleanup. A valid manifest alone cannot verify geometry. [Manifesto Cfx](https://docs.fivem.net/docs/scripting-reference/resource-manifest/resource-manifest/) · [Inventário / Map folders](inventory.md). · [Formatos / Asset types](https://docs.sollumz.org/features).
