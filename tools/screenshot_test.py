import sys
from playwright.sync_api import sync_playwright
root='/home/claude/shots/package/'
src=open('/home/claude/front42/index.html').read()
open('/home/claude/front42/dbg.html','w').write(src.replace('var last=performance.now();','window.EV=function(s){return eval(s);};\nvar last=performance.now();'))
def handler(r): r.fulfill(body=open(root+r.request.url.split('three@0.128.0/')[1],'rb').read(),content_type='application/javascript')
W=int(sys.argv[1]);H=int(sys.argv[2]);tag=sys.argv[3]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    errs=[];pg=b.new_page(viewport={"width":W,"height":H});pg.on("pageerror",lambda e: errs.append(str(e)));pg.route("**/three@0.128.0/**",handler)
    pg.goto("file:///home/claude/front42/dbg.html");pg.wait_for_timeout(3000)
    E=lambda js: pg.evaluate("EV(%r)"%js)
    E("$('tcard').classList.remove('show');document.body.classList.remove('tshow')")
    pg.screenshot(path=tag+'_start.png')
    print('hex',E('[HXS.filter(function(x){return x;}).length,JSON.stringify(hxCount(HXK)),$("wall").innerHTML.length]'))
    print('start',E('[BT.blocks,BT.mb,BT.p.toFixed(3),$("pM").textContent,$("pP").textContent]'))
    # a few real-looking blocks: pool, pool, unknown, datum
    E("landBlock('pool',true);landBlock('pool',true);landBlock(PG('unk'),true);landBlock('datum',true);for(var i=0;i<200;i++)update(.05);")
    print('after4',E('[BT.blocks,BT.mb,BT.p.toFixed(3),$("pM").textContent,$("ribbon").children.length,$("ribbon").textContent.slice(0,160)]'))
    pg.wait_for_timeout(2500);pg.screenshot(path=tag+'_over.png')
    # play a lot of blocks to the end of the day
    E("for(var i=0;i<200&&BT.over<=0;i++)landBlock(undefined,true);")
    print('end',E('[BT.blocks,BT.mb,BT.over>0,BT.winner,$("lvl").textContent,LOG[LOG.length-1].mb,rankOf(LOG[LOG.length-1])]'))
    E('for(var _i=0;_i<140;_i++)update(.05);');pg.wait_for_timeout(1500);pg.screenshot(path=tag+'_end.png')
    print('front end',E('JSON.stringify(mapTally())'))
    E('for(var _i=0;_i<500;_i++)update(.05);');pg.wait_for_timeout(1500)
    print('newbattle',E('[BT.n,BT.blocks,BT.mb,MAPI]'))
    # force a win
    E("for(var i=0;i<7;i++)landBlock('datum',true);for(var i=0;i<200&&BT.over<=0;i++)landBlock('pool',true);")
    print('win?',E('[BT.blocks,BT.mb,BT.winner,$("lvl").textContent]'))
    # sim ranks distribution
    print('sim',E('(function(){var r={},w=0;for(var i=0;i<4000;i++){var x=simBattle();var k=rankOf(x);r[k]=(r[k]||0)+1;}return JSON.stringify(r);})()'))
    E('closeCard();hexCard(HXS.findIndex(function(x){return x;}))');pg.wait_for_timeout(600);pg.screenshot(path=tag+'_card.png')
    print('errors',errs[:5]);b.close()
