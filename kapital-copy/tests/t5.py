from playwright.sync_api import sync_playwright
import datetime
nbk='<?xml version="1.0" encoding="utf-8"?><rates><item><fullname>US</fullname><title>USD</title><description>470.50</description><quant>1</quant></item><item><title>RUB</title><description>5.60</description><quant>1</quant></item></rates>'
cbr='<?xml version="1.0" encoding="windows-1251"?><ValCurs Date="10.12.2026"><Valute><CharCode>USD</CharCode><Nominal>1</Nominal><Value>84,1234</Value></Valute></ValCurs>'.encode('cp1251')
H={'access-control-allow-origin':'*'}
def run(mode):
    with sync_playwright() as p:
        b=p.chromium.launch(); c=b.new_context(); pg=c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        def h(route):
            u=route.request.url
            if mode=='off': return route.abort()
            if 'nationalbank' in u: return route.fulfill(status=200,body=nbk,headers=H,content_type='text/xml')
            if 'cbr.ru' in u:
                if mode=='nbkonly': return route.abort()
                return route.fulfill(status=200,body=cbr,headers=H,content_type='text/xml')
            route.abort()
        c.route('**/*',lambda r: h(r) if r.request.url.startswith('http') else r.continue_())
        pg.goto('file:///home/claude/kapital/kapital-copy/index.html'); pg.wait_for_timeout(1500)
        print(mode,pg.evaluate("(()=>{const s=JSON.parse(localStorage.getItem('kapital-copy-v1'));return JSON.stringify([s.rates,s.pf[0].fx,s.pf[0].rub,s.pf[0].date])})()"),errs)
        pg.evaluate('go(14)'); print(' ui:',pg.inner_text('text=Курсы валют >> xpath=..')[:260].replace('\n',' | '))
        b.close()
for m in ['ok','nbkonly','off']: run(m)
