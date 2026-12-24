"""Optional offline Chromium checks. Requires Playwright and its browser."""
from pathlib import Path
from playwright.sync_api import sync_playwright

url=(Path(__file__).resolve().parents[1]/'assets/nui/web/index.html').as_uri()
with sync_playwright() as api:
    browser=api.chromium.launch()
    for width,height in [(1280,720),(1920,1080),(2560,1080)]:
        page=browser.new_page(viewport=dict(width=width,height=height))
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(url)
        page.get_by_text('Disponível').wait_for()
        assert page.evaluate('document.body.scrollHeight<=innerHeight && document.body.scrollWidth<=innerWidth')
        page.get_by_text('Atualizar').click()
        page.keyboard.press('Escape')
        assert not page.locator('main').is_visible()
        page.add_init_script("window.GetParentResourceName=()=> 'sample'")
        page.reload()
        assert not page.locator('main').is_visible()
        page.evaluate("window.postMessage({action:'forge:open',resource:'sample'},'*')")
        page.evaluate("window.postMessage({action:'forge:status',ok:false},'*')")
        page.get_by_text('Falha na consulta.',exact=False).wait_for()
        page.evaluate("window.postMessage({action:'forge:close'},'*')")
        page.locator('main').wait_for(state='hidden')
        assert not errors,errors
        page.close()
        print('PASS NUI',width,height)
    browser.close()
