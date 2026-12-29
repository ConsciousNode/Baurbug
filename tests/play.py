#!/usr/bin/env python3
"""Plays a story the way somebody awake would, with a mouse, doing whatever it's waiting for. Then the way somebody asleep would. The voice is sped up."""
import sys,io,os,json,math
from playwright.sync_api import sync_playwright
from PIL import Image
html,story=os.path.abspath(sys.argv[1]),sys.argv[2];to=next((q for q in sys.argv[3:] if not q.startswith('--')),None)
S=json.load(open(f'{os.path.dirname(html)}/scenes/{story}.json'));PLAY=S.get('play',{});shots=[];bad=[]
PRE="()=>{try{if(!localStorage.getItem('baurbug_v1'))localStorage.setItem('baurbug_v1',JSON.stringify({finished:"+json.dumps(sorted(q.split('/')[-1][:-5] for q in __import__('glob').glob(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../scenes/*.json') if not q.endswith(story+'.json')))+",settings:{}}))}catch(_){}}"
with sync_playwright() as p:
    B=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);pg=B.new_page(viewport=dict(width=390,height=844));pg.add_init_script('('+PRE+')()');log=[];pg.on('pageerror',lambda e:log.append(str(e)))
    E=pg.evaluate;st=lambda:E("()=>({...window.baurbug.state(),...window.baurbug.waiting()})")
    def enter():
        pg.goto('file://'+html);pg.wait_for_timeout(900);w=[q for q in E("()=>window.baurbug.world()") if q['story']==story][0];pg.mouse.click(w['x'],w['y']);pg.wait_for_timeout(500);E("()=>{document.getElementById('voice').playbackRate=5}")
    enter();n=0;idle=0;done={}
    while n<900:
        n+=1;s=st()
        if s['screen']!='story':break
        if not s['holding'] or not s['for']:pg.wait_for_timeout(120);continue
        k=(s['line'],s['for'],s['how']);done[k]=done.get(k,0)+1
        if done[k]>30:bad.append(k);E("()=>{document.getElementById('voice').currentTime+=4}");done[k]=0
        pg.wait_for_timeout(250 if done[k]>1 else 700)
        if to and done[k]==1:shots.append((k,pg.screenshot()))
        s=st();m=pg.mouse
        if s['how'] in('touch','paint'):
            t=[q for q in E("()=>window.baurbug.things()") if q['id']==k[1]][0]
            if t['x'] is None:bad.append((k,'not on screen'));E("()=>{document.getElementById('voice').currentTime+=4}");continue
            if s['how']=='touch':m.click(t['x'],t['y'])
            else:
                m.move(t['x'],t['y']);m.down()
                for i in range(60):
                    a=i*.45;m.move(min(385,max(5,t['x']+math.cos(a)*i*3.2)),min(835,max(60,t['y']+math.sin(a)*i*2.2)));pg.wait_for_timeout(16)
                m.up()
        elif s['at']:
            q=s['at'][0]
            if s['how'] in('find','each'):m.click(q['x'],q['y'])
            else:
                m.move(q['x'],q['y']);m.down()
                for i in range(1,16):m.move(q['x']+(q['hx']-q['x'])*i/15,q['y']+(q['hy']+14-q['y'])*i/15);pg.wait_for_timeout(20)
                m.up()
        if to and done[k]==1:pg.wait_for_timeout(700);shots.append((k,pg.screenshot()))
    print('things it waited for:',len(done));[print('  ',*k,'x'+str(v)) for k,v in done.items()]
    print('ended:',st()['screen']);
    if '--asleep' in sys.argv:
        E("()=>localStorage.clear()");enter();t0=E("()=>performance.now()");pos=[]
        for _ in range(50):
            pg.wait_for_timeout(2500);s=st();pos.append(round(s['position'] or 0));
            if s['screen']!='story':break
        print('asleep, sped up five times:',pos,st()['screen'])
    print('went wrong:',log[:3],bad);B.close()
if to:
    c=6;W=Image.new('RGB',(c*300,-(-len(shots)//c)*650))
    for i,(k,b) in enumerate(shots):W.paste(Image.open(io.BytesIO(b)).convert('RGB').resize((300,649)),(i%c*300,i//c*650))
    W.save(to)
sys.exit(bool(bad or log))
