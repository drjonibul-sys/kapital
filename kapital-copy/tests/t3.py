from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':1280,'height':900}); pg=c.new_page()
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file:///home/claude/kapital/kapital-copy/index.html')
    print('ver:',pg.inner_text('#side .ver'))
    pg.evaluate('go(14)')
    pg.click('button:has-text("Загрузить отчёт брокера") >> nth=0')
    pg.set_input_files('#bf','imp.json'); pg.wait_for_timeout(300); print(pg.inner_text('#bmsg'))
    pg.set_input_files('#bf','imp.json'); pg.wait_for_timeout(300); print('2nd:',pg.inner_text('#bmsg'))
    pg.click('#modal [data-act=close]')
    pg.evaluate('go(1)'); print(pg.inner_text('#app').replace('\n',' | ')[380:1300])
    print('newtags',pg.locator('.newtag').count())
    # редактирование операции: клик по строке покупки
    pg.click('tr.clk:has-text("Покупка")'); print(pg.inner_text('#modal h2'))
    pg.fill('#mf [name=qty]','3'); pg.fill('#mf [name=amt]','3057'); pg.click('#mf button[type=submit]')
    print(pg.evaluate("JSON.stringify(JSON.parse(localStorage.getItem('kapital-copy-v1')).pf[0].cash)"), pg.evaluate("JSON.stringify(JSON.parse(localStorage.getItem('kapital-copy-v1')).pf[0].ins.map(i=>[i.name,i.qty]))"))
    # удаление
    pg.click('tr.clk:has-text("Купон") >> nth=0'); pg.click('#modal [data-act=delop]'); pg.click('#modal [data-act=delop]')
    print(pg.evaluate("JSON.stringify(JSON.parse(localStorage.getItem('kapital-copy-v1')).pf[0].cash)"))
    # меню
    pg.evaluate('go(14)'); pg.uncheck('input[data-v="2"]'); pg.uncheck('input[data-v="9"]'); print('nav:',pg.inner_text('#side').replace('\n',' | '))
    # повторное открытие
    pg.reload(); print('after reload newtags:',pg.locator('.newtag').count()); pg.evaluate('go(1)'); print('newtags p1:',pg.locator('.newtag').count())
    print('nav after reload:',pg.inner_text('#side').replace('\n',' | ')[:300])
    print(errs); b.close()
