from playwright.sync_api import sync_playwright
root='/home/claude/shots/package/'
def handler(r): r.fulfill(body=open(root+r.request.url.split('three@0.128.0/')[1],'rb').read(),content_type='application/javascript')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=b.new_page(viewport={"width":960,"height":540});pg.route("**/three@0.128.0/**",handler)
    errs=[];pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto("file:///home/claude/front42/dbg.html");pg.wait_for_timeout(3000)
    E=lambda js: pg.evaluate("EV(%r)"%js)
    E("$('tcard').classList.remove('show');document.body.classList.remove('tshow');setView(true);for(var i=0;i<95;i++)landBlock(undefined,true);for(var i=0;i<80;i++)update(.05);$('lesson').style.display='none';$('lvl').style.display='none';$('wall').style.display='none';orbit.auto=999;1")
    n=0
    def shot(k,step=.06):
        global n
        for _ in range(k):
            E("update(%s);1"%step);pg.wait_for_timeout(20);pg.screenshot(path='gif42c/f%03d.png'%n);n+=1
    shot(14); E("setTView(1);clearTimeout($('tvb')._t);1"); shot(46); shot(14,.08); E("$('tvb').classList.remove('show');1"); shot(6); E("setTView(0);clearTimeout($('tvb')._t);1"); shot(40)
    print(n,errs[:2]);b.close()
