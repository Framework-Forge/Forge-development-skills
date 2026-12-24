'use strict'
const node = id => document.getElementById(id)
const inGame = typeof window.GetParentResourceName === 'function'
const preview = !inGame && location.protocol === 'file:'
const refresh = node('refresh')
function status(state, label) {
  document.body.dataset.state = state
  node('status').textContent = label
  refresh.disabled = state === 'loading'
}
function display(msg) {
  if (!msg) return
  if (msg.action === 'forge:open') {
    document.body.hidden = false
    node('resource').textContent = msg.resource
    node('close').focus()
  } else if (msg.action === 'forge:close') {
    document.body.hidden = true
  } else if (!document.body.hidden) {
    if (msg.action === 'forge:loading') status('loading', 'Consultando…')
    if (msg.action === 'forge:status') {
      if (!msg.ok) status('error', 'Falha na consulta. Tente novamente.')
      else if (msg.ready) status('ready', 'Disponível')
      else status('waiting', 'Aguardando confirmação')
    }
  }
}
async function send(action) {
  if (document.body.hidden) return
  if (preview) {
    if (action === 'close') display({action:'forge:close'})
    else display({action:'forge:status', ok:true, ready:true})
    return
  }
  if (!inGame) return
  try {
    const r = await fetch('https://' + GetParentResourceName() + '/' + action, {
      method:'POST', headers:{'Content-Type':'application/json'}, body:'{}'
    })
    if (!r.ok || !(await r.json()).ok) throw Error()
  } catch {
    if (!document.body.hidden) status('error','Sem resposta. Tente novamente.')
  }
}
node('close').onclick = () => send('close')
refresh.onclick = () => send('refresh')
window.addEventListener('keydown',e => { if (e.key === 'Escape') send('close') })
if (inGame) window.addEventListener('message', e => display(e.data))
if (preview) {
  document.body.classList.add('demo')
  node('source').textContent = 'Prévia local'
  display({action:'forge:open',resource:'meu_recurso'})
  display({action:'forge:status',ok:true,ready:true})
}
