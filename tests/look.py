#!/usr/bin/env python3
"""Takes pictures of a story at the seconds you say. python3 tests/look.py baurbug.html kevin-counts-sheep out.png 5 20 40 ..."""
import json,sys,io,math
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
import numpy as np
html,story,to=sys.argv[1:4];ts=[float(x) for x in sys.argv[4:]]
lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
PRE="()=>{try{if(!localStorage.getItem('baurbug_v1'))localStorage.setItem('baurbug_v1',JSON.stringify({finished:"+json.dumps(sorted(q.split('/')[-1][:-5] for q in __import__('glob').glob(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../scenes/*.json') if not q.endswith(story+'.json')))+",settings:{}}))}catch(_){}}"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    pg=b.new_page(viewport=dict(width=390,height=844),device_scale_factor=1);pg.add_init_script('('+PRE+')()');log=[];pg.on('console',lambda m:log.append(m.text));pg.on('pageerror',lambda e:log.append('ERROR '+str(e)))
    import os;pg.goto('file://'+os.path.abspath(html));pg.wait_for_timeout(900);S=[('world',Image.open(io.BytesIO(pg.screenshot())))]
    pg.evaluate("id=>{const n=window.baurbug.world().find(w=>w.story==id);const c=document.getElementById('stage');for(const t of['pointerdown','pointerup'])c.dispatchEvent(new PointerEvent(t,{clientX:n.x,clientY:n.y,pointerId:1,bubbles:true}))}",story);pg.wait_for_timeout(700)
    print(pg.evaluate("()=>window.baurbug.state()"))
    for t in ts:
        pg.evaluate("t=>{const v=document.getElementById('voice');v.pause();v.currentTime=t}",t);pg.wait_for_timeout(1100)
        pg.evaluate("()=>document.getElementById('resume-audio').classList.remove('visible')");im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB');S.append((t,im))
        a=lin(np.asarray(im)/255.);print(t,'light',round(float((a@[.2126,.7152,.0722]).mean()),4),pg.evaluate("()=>{const d=window.baurbug.drawn();return [d.calls,d.triangles,d.biggestCall]}"))
    print([l for l in log][:8]);b.close()
n=len(S);c=min(6,n);W=Image.new('RGB',(c*300,math.ceil(n/c)*650))
for i,(t,im) in enumerate(S):
    im=im.convert('RGB').resize((300,649));ImageDraw.Draw(im).text((90,6),str(t),fill='#fff');W.paste(im,(i%c*300,i//c*650))
W.save(to)
