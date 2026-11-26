import os
P='/home/claude/front42/index.html'
os.makedirs('/home/claude/front42',exist_ok=True)
s=open('/home/claude/front40/index.html').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:100])
    s=s.replace(a,b)
# CloverPool is the old BTC.com (its coinbase tags still say btccom); b10c 2024 found BTC.com on AntPool's template
rep("FPROWS=['AntPool','Binance Pool','Poolin',","FPROWS=['AntPool','Binance Pool','Poolin','CloverPool',")
rep("else if(g==='ant')k='ant'","else if(g==='ant'||n==='CloverPool')k='ant'")
rep("var ABBR={'AntPool':'Ant',","var ABBR={'CloverPool':'Clv','AntPool':'Ant',")
# template family per block
rep("var hxTC=new T.Color(),hxW=new T.Color('#fff6d8');",
"""var TVIEW=0,HXFAM={},hxFC=new T.Color();
function famOf(n,h,k){if(k==='mb'||k==='unk')return k;if(FPROWS.indexOf(n)<0)return n;var f0=fprint(h,n),best=n,bw=-1;
  FPROWS.forEach(function(p){if(fsim(fprint(h,p),f0)>=.7){var w=0;POOLS.forEach(function(q){if(q[0]===p)w=q[2];});if(w>bw){bw=w;best=p;}}});return best;}
function famCount(){var c={},m={};HXS.forEach(function(o){if(!o||o.k==='unk')return;c[o.fam]=(c[o.fam]||0)+1;(m[o.fam]=m[o.fam]||{})[o.k]=1;});return {c:c,m:m};}
function setTView(v){TVIEW=v;HXS.forEach(function(o,i){if(o)o.td=(hxXi(i)+95)/190*1.4;});if(v&&!MAPV)setView(true);
  var b1=$('tvF'),b2=$('tvT');if(b1){b1.setAttribute('aria-pressed',v?'false':'true');b2.setAttribute('aria-pressed',v?'true':'false');}
  var fc=famCount(),nf=Object.keys(fc.c).length,np=0;for(var f in fc.m)np+=Object.keys(fc.m[f]).length;
  var e=$('tvb');e.innerHTML=v?'<b>'+np+' flags · '+nf+' templates</b><span>Coloured by who really chose the transactions today.</span>':'<b>'+np+' flags</b><span>Coloured by the pool that found each block.</span>';e.classList.add('show');clearTimeout(e._t);e._t=setTimeout(function(){e.classList.remove('show');},6500);}
var hxTC=new T.Color(),hxW=new T.Color('#fff6d8');""")
rep("function hxPaint(i){if(!HXCL)return;var o=HXS[i];hxTC.set(o?hxKCol(o.k):'#24231e');",
    "function hxPaint(i){if(!HXCL)return;var o=HXS[i];hxTC.set(o?hxKCol(o.k):'#24231e');if(o&&o.tm>0){hxFC.set(hxKCol(o.fam));hxTC.lerp(hxFC,o.tm);}")
rep("HXS[i]={k:k,g:q[1],n:q[0],h:h,fl:quiet?0:2.4};","var fm=famOf(q[0],h,k);HXFAM[k]=fm;HXS[i]={k:k,g:q[1],n:q[0],h:h,fl:quiet?0:2.4,fam:fm,tm:TVIEW,td:0};")
rep("function hxStep(dt){for(var i=0;i<HXT;i++){var o=HXS[i];if(o&&o.fl>0){o.fl-=dt;hxPaint(i);}}",
    "function hxStep(dt){for(var i=0;i<HXT;i++){var o=HXS[i];if(!o)continue;var rp=false;if(o.fl>0){o.fl-=dt;rp=true;}if(o.td>0)o.td-=dt;else if(o.tm!==TVIEW){o.tm=TVIEW?Math.min(1,o.tm+dt*2.2):Math.max(0,o.tm-dt*2.2);rp=true;if(o.tm>.45&&o.tm<.6&&TVIEW&&o.fam!==o.k)o.fl=Math.max(o.fl,.5);}if(rp)hxPaint(i);}")
# labels: in templates view, one label per family
rep("L.firstChild.style.background=hxKCol(k);L.lastChild.textContent=hxKName(k)+' · '+(c[k]||0);",
    "if(TVIEW){var fc=famCount(),fm=HXFAM[k]||k;if(fm!==k&&fc.c[fm]){L.style.display='none';continue;}var nm2=Object.keys((fc.m[k]||{})).length;L.firstChild.style.background=hxKCol(k);L.lastChild.textContent=(k==='mb'?'Miners':hxKName(k)+' template')+' · '+(fc.c[k]||0)+(nm2>1?' · '+nm2+' flags':'');}else{L.firstChild.style.background=hxKCol(k);L.lastChild.textContent=hxKName(k)+' · '+(c[k]||0);}")
rep("function hxReset(){","function hxReset(){HXFAM={};")
# UI
rep("<button type=\"button\" id=\"bMap\" class=\"fab\" aria-pressed=\"false\">Map</button>",
    "<button type=\"button\" id=\"bMap\" class=\"fab\" aria-pressed=\"false\">Map</button>\n<div id=\"tv\" role=\"group\" aria-label=\"Colour the map by\"><button type=\"button\" id=\"tvF\" aria-pressed=\"true\">Flags</button><button type=\"button\" id=\"tvT\" aria-pressed=\"false\">Templates</button></div>\n<div id=\"tvb\" aria-live=\"polite\"></div>")
rep("$('bMap').addEventListener('click',function(){setView(!MAPV);});",
    "$('bMap').addEventListener('click',function(){setView(!MAPV);});$('tvF').addEventListener('click',function(){setTView(0);});$('tvT').addEventListener('click',function(){setTView(1);});")
rep("#lvl b.lost{","""#tv{position:absolute;top:118px;left:50%;transform:translateX(-50%);display:flex;padding:3px;border-radius:999px;background:rgba(10,11,13,.82);z-index:6}
#tv button{border:0;background:none;color:#cfcac0;font:700 14px system-ui,sans-serif;padding:8px 16px;border-radius:999px;min-height:40px;cursor:pointer}
#tv button[aria-pressed=true]{background:#ffe27a;color:#15130f}
body.watch #tv{display:none}
#tvb{position:absolute;left:50%;top:34%;transform:translate(-50%,-50%) scale(.96);text-align:center;opacity:0;transition:opacity .4s,transform .4s;pointer-events:none;z-index:7}
#tvb.show{opacity:1;transform:translate(-50%,-50%) scale(1)}
#tvb b{display:block;font-size:44px;font-weight:900;color:#fff;text-shadow:0 3px 0 #000,0 0 30px rgba(0,0,0,.8);white-space:nowrap}
#tvb span{display:inline-block;margin-top:6px;padding:5px 12px;border-radius:999px;background:rgba(10,11,13,.8);font-size:15px;color:#e9e6dc}
@media (max-width:600px){#tvb b{font-size:30px}#tv{top:104px}}
#lvl b.lost{""")
open(P,'w').write(s)
open('/home/claude/front42/dbg.html','w').write(s.replace('var last=performance.now();','window.EV=function(s){return eval(s);};\nvar last=performance.now();'))
print('ok',len(s))
