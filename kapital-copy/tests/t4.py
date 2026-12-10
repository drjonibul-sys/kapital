from playwright.sync_api import sync_playwright
import glob,json
F=glob.glob('/mnt/user-data/uploads/*_all.json')[0]
# синтетический отчёт с покупкой и платежами
j=json.load(open(F)); j['trades']['detailed']=[{"trade_id":999001,"date":"2026-11-29 10:00:00","pay_d":"2026-11-30","instr_nm":"O.US","instr_type":1,"isin":"US7561091049","operation":"buy","p":60.5,"curr_c":"USD","q":1,"summ":60.5,"commission":0.5,"commission_currency":"USD","cancellation_mark":""}]
json.dump(j,open('/tmp/syn.json','w'))
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1280,'height':900})
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file:///home/claude/kapital/kapital-copy/index.html')
    pg.evaluate("S_=0")
    # новый пустой портфель
    pg.evaluate('go(14)'); pg.click('text=Новый портфель'); pg.fill('#mf [name=name]','Freedom'); pg.click('#mf button[type=submit]')
    pg.evaluate('go(14)')
    pg.click('button:has-text("Загрузить отчёт брокера") >> nth=1')
    pg.set_input_files('#bf',F); pg.wait_for_timeout(400); print(pg.inner_text('#bmsg')); 
    pg.click('#modal [data-act=close]')
    st=pg.evaluate("(()=>{const q=JSON.parse(localStorage.getItem('kapital-copy-v1')).pf[1];return JSON.stringify({cash:q.cash,n:q.ins.length,ops:q.ops.map(o=>[o.type,o.cur,o.amt,o.fromCur,o.fromAmt]),ex:q.ins.slice(0,2).map(i=>[i.name,i.qty,i.price,i.cost,i.cat]),bond:q.ins.filter(i=>i.cat==1).map(i=>[i.name,i.qty,i.price,i.cost])})})()")
    print(st)
    # повторная загрузка + синтетический
    pg.click('button:has-text("Загрузить отчёт брокера") >> nth=1'); pg.set_input_files('#bf',F); pg.wait_for_timeout(300); print('2nd:',pg.inner_text('#bmsg'))
    pg.set_input_files('#bf','/tmp/syn.json'); pg.wait_for_timeout(300); print('syn:',pg.inner_text('#bmsg'))
    print(errs); b.close()
