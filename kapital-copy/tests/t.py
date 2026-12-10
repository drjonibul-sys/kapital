from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1280,'height':900})
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: m.type=='error' and errs.append(m.text))
    pg.goto('file:///home/claude/kapital/kapital-copy/index.html')
    out={}
    for n in range(17):
        pg.evaluate(f'go({n})'); out[n]=pg.inner_text('#app').replace('\n',' | ')[:230]
    for n in (0,4,5,13,12,14): print(n,out[n]);print()
    pg.evaluate('go(0)'); pg.screenshot(path='o0.png',full_page=True)
    pg.evaluate('go(4)'); pg.screenshot(path='o4.png')
    pg.click('text=Операция'); pg.select_option('#mf [name=type]','Покупка'); print(pg.inner_text('#mf')[:300])
    print('ERR',errs)
    b.close()
