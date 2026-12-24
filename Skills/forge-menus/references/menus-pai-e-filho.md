# Menus pai e filho, formulários e NUI

## Contexto dentro de um recurso

Um menu de contexto é uma tabela com `id`, `title` e `options`. A opção de navegação no pai usa `menu` com o ID do destino. No contexto do filho, o `menu` indica o pai. Os dois campos atuam em momentos diferentes. No PR Bridge instalado, selecionar uma opção com `menu` empilha o contexto atual. Ao voltar, o renderer consulta primeiro a pilha, em seguida o pai declarado. Uma chamada direta de `showContext` abre uma pilha nova, por isso o pai declarado também importa quando se chega ao filho via `onSelect` ou atalho.

Exemplo completo de `client.lua` de um consumidor já preparado com [o manifesto do PR Bridge](../../forge-integracao-pr-bridge/references/contratos-e-diagnostico.md). Substitua o prefixo `forge-exemplo` pelo nome do recurso. O comando serve para abrir a demonstração.

```lua
local resource = GetCurrentResourceName()
local parentId = resource .. ':painel'
local childId = resource .. ':informacoes'

pr_lib.registerContext({
    {
        id = parentId,
        title = 'Painel',
        options = {
            { title = 'Informações', menu = childId }
        }
    },
    {
        id = childId,
        title = 'Informações',
        menu = parentId,
        options = {
            {
                title = 'Recursos de ajuda',
                description = 'Consulte o manual do servidor.',
                readOnly = true
            }
        }
    }
})

RegisterCommand('forge-exemplo-painel', function()
    pr_lib.showContext(parentId)
end, false)
```

Para um filho dinâmico, registre o pai, use `onSelect` para consultar e montar as opções, registre o filho com `menu = parentId` e abra o filho. Evite colocar uma abertura manual em `onSelect` junto ao `menu` da mesma opção. O renderer pode executar `onSelect` e em seguida tentar abrir o destino declarado. Registre de novo só o contexto cujo conteúdo mudou. Quando a lista está vazia ou a leitura falha, mostre esse estado em texto.

O `registerMenu` de lista tem contrato próprio. Consulte `interface/client/ui.lua` e `interface/client/modules/menu.lua` ao manter um menu de lista. Para hierarquia de contextos, use `registerContext`. Para escolha ou texto, use `pr_lib.inputDialog`. O cancelamento retorna `nil`. Para confirmar mudanças relevantes no jogo, use `pr_lib.alertDialog` e prossiga apenas com o retorno `'confirm'`.

## Menu pai em um recurso e filho em outro

Cada consumidor possui seu cadastro de contextos. Uma opção do Core que abre um recurso externo usa o ponto de abertura combinado com aquele recurso. A sequência é a seguinte.

1. O pai registrado usa `onSelect` para acionar a integração existente. Em `/forgecore`, procure a opção em `kernel/client/menu/central.lua` e conecte o destino por meio da composição adotada pelo Core. Para um consumidor comum, siga o contrato público já aceito pelo destino.
2. Passe o ID do pai e o nome do recurso que o registrou como contexto de navegação. O recurso destino verifica prontidão e permissões, então exibe seu menu.
3. No editor de contexto, o recurso filho coloca `menu = idDoPai` e `menuResource = donoDoPai` **somente na raiz externa**. Os filhos do editor voltam aos próprios pais locais.
4. O renderer de contexto do PR emite a rota interna de retorno para o dono. O dono encontra o ID no seu cadastro. Se o dono parou ou deixou de registrar aquele contexto, o retorno fica indisponível. A abertura pelo comando próprio deve funcionar com ambos os campos ausentes.

### Onde ver o padrão real

| Caso | Fonte instalada e o que observar |
| --- | --- |
| Pai e filho no Core | `forge-core/kernel/client/menu/central.lua` abre `forge_core_main`. `kernel/client/menu/jobs.lua` registra `forge_core_jobs` com esse pai. Os detalhes, graus e pontos seguem a mesma cadeia |
| Editor de contexto entre recursos | `forge-loadscreen/client/admin_menu.lua`, funções `Admin.Open` e `show`. O modo clássico registra `menuResource` na raiz. A escolha entre clássico e visual ocorre em `forge-loadscreen/client.lua`, no handler `forge-loadscreen:client:openAdminMenu` |
| NUI própria com retorno | `forge-pause/client/admin_nui.lua` conserva o pai na sessão. Em `adminEnd`, restaura prévias e encerra a sessão, fecha a NUI e então pede retorno ao contexto externo. `adminSnapshot` descarta respostas cuja geração ficou obsoleta |
| Navegação e foco do PR | `pr_bridge/interface/client/modules/context.lua`, `HandleSelect`, `HandleBack` e `HideContext`. `pr_bridge/interface/client/ui.lua` recebe o retorno e abre somente o contexto do dono indicado |

A integração do Core com a Loadscreen abre o editor visual por padrão nesta base. A implementação de `menuResource` citada acima é a do modo clássico. Confira a assinatura atual antes de copiar o fluxo de um modo para o outro. Quando o destino é NUI, leia seu próprio fechamento e callback de retorno. O foco pertence à interface em uso e deve sobreviver somente enquanto essa interface permanece aberta.

## Editores, ações e cancelamento

- Para editar um catálogo, carregue a revisão, trabalhe em um rascunho e envie só ao salvar. Fechar uma prévia deve restaurar o efeito temporário. Cancelar um formulário preserva os dados publicados.
- Quando `onSelect` abre outro contexto, o fechamento causado pela seleção ocorre sem o `onExit` da interface anterior no renderer atual. Programe a limpeza para cancelamento e mudança de estado no ponto adequado. `onBack` pode rodar antes da abertura automática do pai.
- Em ações administrativas dentro do jogo, passe os dados pelo callback autorizado. No Hub desktop, siga o modal do próprio Hub para confirmação e formulário. Para um aviso que deve sair no clique, mantenha a confirmação fora do caminho conforme a preferência registrada e trate a resposta na interface.
- Em NUI, responda o callback em sucesso, recusa e erro. Rotas atrasadas devem conferir se a sessão da tela ainda é a mesma. Valide abertura, retorno, Esc, perda/reobtenção de foco e retirada de recurso opcional.

[Voltar à skill de menus](../SKILL.md).
