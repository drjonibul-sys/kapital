from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1280,'height':900})
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file:///home/claude/kapital/kapital-copy/index.html')
    pg.evaluate('go(4)'); print(pg.inner_text('#scres').replace('\n',' | '))
    pg.evaluate('go(5)'); print(pg.inner_text('#mres').replace('\n',' | '))
    pg.evaluate('go(0)'); print(pg.inner_text('#app').replace('\n',' | ')[:900])
    pg.click('text=Операция'); pg.select_option('#mf [name=type]','Покупка')
    pg.fill('#mf [name=qty]','10'); pg.fill('#mf [name=price]','28'); pg.click('#mf button[type=submit]')
    pg.evaluate('go(1)'); print(pg.inner_text('#app').replace('\n',' | ')[500:900])
    pg.evaluate('go(0)'); pg.screenshot(path='o0.png',full_page=True)
    print(errs); b.close()
