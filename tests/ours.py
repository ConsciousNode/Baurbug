#!/usr/bin/env python3
"""Our own checks, written without using any of Neon's. python3 tests/ours.py baurbug.html kevin-counts-sheep
Real taps from a real mouse, brightness off real screenshots, and our own count of what's drawn. Software graphics: it says nothing about speed on a phone."""
import sys,io,os,json
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np
html,story=os.path.abspath(sys.argv[1]),sys.argv[2];J=json.load(open(os.path.join(os.path.dirname(html),'audio',story+'.json')));bad=[];SC=json.load(open(os.path.join(os.path.dirname(html),'scenes',story+'.json')));WU=SC.get('waitsUntil',1e9);PLAY=json.load(open(os.path.join(os.path.dirname(html),'scenes',story+'.json'))).get('play',{})
lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
def lum(b):return lin(np.asarray(Image.open(io.BytesIO(b)).convert('RGB'))/255.)@[.2126,.7152,.0722]
def say(n,ok,m):
    print(('ok    ' if ok else 'BROKEN'),n,m);ok or bad.append(n)
COUNT="""()=>{const P=WebGL2RenderingContext.prototype;window.__n={now:[0,0,0],last:[0,0,0]};const add=(c,i)=>{const t=c/3*i,n=window.__n.now;n[0]++;n[1]+=t;n[2]=Math.max(n[2],t)};
const a=P.drawElements,b=P.drawElementsInstanced,c=P.clear;P.drawElements=function(m,n,...r){add(n,1);return a.call(this,m,n,...r)};P.drawElementsInstanced=function(m,n,t,o,i){add(n,i);return b.call(this,m,n,t,o,i)};P.clear=function(x){window.__n.last=window.__n.now;window.__n.now=[0,0,0];return c.call(this,x)}}"""
PRE="()=>{try{if(!localStorage.getItem('baurbug_v1'))localStorage.setItem('baurbug_v1',JSON.stringify({finished:"+json.dumps(sorted(q.split('/')[-1][:-5] for q in __import__('glob').glob(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../scenes/*.json') if not q.endswith(story+'.json')))+",settings:{}}))}catch(_){}}"
with sync_playwright() as p:
    B=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);cx=B.new_context(viewport=dict(width=390,height=844),has_touch=True)
    cx.add_init_script('('+PRE+')()');cx.add_init_script('('+COUNT+')()');pg=cx.new_page();log=[];net=[];pg.on('pageerror',lambda e:log.append(str(e)));pg.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and log.append(m.text));pg.on('request',lambda q:q.url.startswith(('blob:','data:','file:')) or net.append(q.url))
    E=pg.evaluate;seek=lambda t,w=500:(E("t=>{const v=document.getElementById('voice');v.pause();v.currentTime=t;}",t),pg.wait_for_timeout(w),E("()=>document.getElementById('resume-audio').classList.remove('visible')"))
    def enter():
        pg.wait_for_timeout(900);w=[q for q in E("()=>window.baurbug.world()") if q['story']==story][0];pg.mouse.click(w['x'],w['y']);pg.wait_for_timeout(900)
    th=lambda i:[q for q in E("()=>window.baurbug.things()") if q['id']==i][0]
    pg.goto('file://'+html);enter();say('opens with one tap',E("()=>window.baurbug.state().screen")=='story',E("()=>window.baurbug.state()"))
    # touch everything, where it says it is
    miss=[];worst=[0,0,0];firsts={}
    for l in J['lines']:
        if l.get('what')!='colour' or l['at']>=WU or PLAY.get(str(l['n']),{'type':'touch'}) in(False,) or PLAY.get(str(l['n']),{}).get('type','touch')!='touch':continue   # rubbing, finding and carrying are in play.py
        seek(l['at']+.9,900);t=th(l['thing'])
        if t['x'] is None or not(0<=t['x']<=390 and 0<=t['y']<=844):miss.append((l['thing'],'not on screen'));continue
        if t['state']=='coloured':firsts[l['thing']]='already';continue
        pg.mouse.click(t['x'],t['y']);pg.wait_for_timeout(250);s=th(l['thing'])['state']
        if s not in('colouring','coloured'):miss.append((l['thing'],s,t['x'],t['y']))
        worst=[max(a,b) for a,b in zip(worst,E("()=>window.__n.last"))]
    say('every thing can be seen and touched',not miss,miss or f"all of them, already coloured by a movement: {firsts}")
    # start again and touch nothing
    E("()=>localStorage.clear()");pg.reload();enter();L=J['length'];over=[];dark=[];mean=[]
    for t in range(2,int(L)-2,9):
        seek(t,650);a=lum(pg.screenshot());m=float(a.mean());mean.append(m);q=min(3,int(t/L*4));top=float(np.percentile(a,99));worst=[max(x,y) for x,y in zip(worst,E("()=>window.__n.last"))]
        if m>[.14,.11,.08,.05][q]:over.append((t,round(m,3)))
        if top<.10:dark.append((t,round(top,3)))
    say('never too bright',not over,over or f'most {max(mean):.3f}');print('note  ','brightest hundredth of the screen under 0.10 at',dark)
    say('never too much to draw',worst[0]<=80 and worst[1]<=120000 and worst[2]<=20000,[round(x) for x in worst])
    seek(L-1.2,900);W=[(q['id'],q['state']) for q in E("()=>window.baurbug.things()") if q['state'] not in('coloured','dimmed')];say('all coloured in by itself',not W,W or 'yes')
    E("()=>document.getElementById('voice').play()");pg.wait_for_timeout(2600);say('it ends',E("()=>window.baurbug.state().screen")=='end','')
    pg.wait_for_timeout(11000);m=float(lum(pg.screenshot()).mean());say('nearly black afterwards',m<=.004,round(m,5))
    pg.reload();pg.wait_for_timeout(900);say('still lit tomorrow',[q['state'] for q in E("()=>window.baurbug.world()") if q['story']==story]==['finished'],'');say('keeps nothing else',set(json.loads(E("()=>JSON.stringify(localStorage)")))=={'baurbug_v1'},E("()=>JSON.stringify(localStorage)"))
    # watch the moments things change, for flashes
    E("()=>localStorage.clear()");pg.reload();enter();jump=[]
    for at in [5.6,15.6,39.4,92.0,101.3,258.2,273.0,366.0]:
        seek(at,900);E("()=>document.getElementById('voice').play()");prev=None
        for _ in range(9):
            t0=E("()=>performance.now()");a=float(lum(pg.screenshot()).mean());t1=E("()=>performance.now()")
            if prev:jump.append((round(abs(a-prev[0])/max(1,(t0-prev[1])/200),4),at))
            prev=(a,t0);pg.wait_for_timeout(60)
    say('no flashes',max(jump)[0]<=.03,f'most in a fifth of a second: {max(jump)}');say('nothing went wrong',not log,log[:4]);say('never went on the internet',not net,net[:3]);B.close()
print('BROKEN: '+', '.join(bad) if bad else 'all right');sys.exit(bool(bad))
