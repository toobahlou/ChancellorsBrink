import sys
from playwright.sync_api import sync_playwright
root='/home/claude/shots/package/'
def handler(r): r.fulfill(body=open(root+r.request.url.split('three@0.128.0/')[1],'rb').read(),content_type='application/javascript')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    errs=[];pg=b.new_page(viewport={"width":1440,"height":810});pg.on("pageerror",lambda e: errs.append(str(e)));pg.route("**/three@0.128.0/**",handler)
    pg.goto("file:///home/claude/front42/dbg.html");pg.wait_for_timeout(3000)
    E=lambda js: pg.evaluate("EV(%r)"%js)
    E("$('tcard').classList.remove('show');document.body.classList.remove('tshow')")
    for js in sys.argv[1:]: print(E(js))
    pg.wait_for_timeout(800);pg.screenshot(path='dbg.png')
    print(errs[:3]);b.close()
