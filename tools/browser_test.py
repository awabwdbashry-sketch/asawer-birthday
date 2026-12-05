from playwright.sync_api import sync_playwright
errs=[];L=[]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':375,'height':740})
    pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else 0);pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file:///home/claude/z/index.html')
    def c(s):pg.wait_for_timeout(900);pg.click(s,force=True);pg.wait_for_timeout(250)
    cur=lambda:pg.evaluate("[...document.querySelectorAll('.sc')].findIndex(s=>s.classList.contains('on'))")
    ev=lambda s:pg.eval_on_selector(s[0],s[1])
    c('[data-go="1"]');L.append(('s1',cur()==1));c('#cel');c('#nx');L.append(('s2',cur()==2))
    c('#env');L.append(('letter',ev(('#lt','e=>e.classList.contains("on")'))));L.append(('nosig','المحبة' not in pg.inner_text('#lb')))
    c('#cx');c('#env');L.append(('reopen',ev(('#lt','e=>e.classList.contains("on")'))));c('#cx')
    c('#nx');L.append(('s3',cur()==3));c('.it');L.append(('card',ev(('.it','e=>e.classList.contains("o")'))))
    c('#nx');L.append(('s4',cur()==4))
    for i in range(7):c(f'.star[data-i="{i}"]')
    L.append(('stars',pg.eval_on_selector_all('.star.done','e=>e.length')==7))
    c('#nx');L.append(('s5',cur()==5));c('#mk');pg.wait_for_timeout(2300);L.append(('wish',ev(('#wm','e=>e.classList.contains("on")'))))
    c('#nx');L.append(('s6',cur()==6));c('#rp');L.append(('replay',cur()==0))
    for w in(320,768,1280):pg.set_viewport_size({'width':w,'height':700});L.append((f'noscroll{w}',pg.evaluate('document.documentElement.scrollWidth<=innerWidth')))
    c('#mu');L.append(('audio playing',not pg.evaluate("document.getElementById('au').paused")));pg.wait_for_timeout(800)
    L.append(('time>0',pg.evaluate("document.getElementById('au').currentTime")>0));c('[data-go="1"]') if False else 0
    b.close()
print(L);print(errs)
