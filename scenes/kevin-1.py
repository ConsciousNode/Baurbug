#!/usr/bin/env python3
"""The place for "Kevin counts sheep". python3 scenes/kevin-1.py  ->  scenes/kevin-counts-sheep.json
A phone's tall and thin, so everything's laid out up and down, not side to side. We start in the room, go out through the window, and end up outside looking back in."""
from parts import *
import os,random
R=random.Random(2)
HILLS=[dict(x=.2,z=-15.5,r=8.2,h=3.5),dict(x=-3,z=-30,r=12,h=4.6),dict(x=9,z=-26,r=9,h=3.)]
g=lambda x,z:height(HILLS,x,z)
on=lambda x,z,up=0:(x,g(x,z)+up,z)
T={}
WALL,WALL2,FLOOR,ROOF,WOOD='#8d6f63','#7a5e55','#6b4c3d','#5c3a40','#7d5a43'
WX,WW,WY,WH=-.3,1.36,.98,1.12                                         # the window: middle, width, sill height, height
L,Rr=-1.62,1.62
back=[box((WX-WW/2-L,2.5,.1),((L+WX-WW/2)/2,1.25,-1.05),WALL),box((Rr-(WX+WW/2),2.5,.1),((Rr+WX+WW/2)/2,1.25,-1.05),WALL),box((WW,WY,.1),(WX,WY/2,-1.05),WALL),box((WW,2.5-WY-WH,.1),(WX,(2.5+WY+WH)/2,-1.05),WALL)]
# a little window in the kitchen, only seen from outside: a warm square
back+=[box((.5,.5,.02),(1.33,1.5,-1.115),'#caa25a',emissive=.35),box((.6,.05,.05),(1.33,1.23,-1.13),WOOD),box((.6,.05,.05),(1.33,1.77,-1.13),WOOD),box((.05,.56,.05),(1.05,1.5,-1.13),WOOD),box((.05,.56,.05),(1.61,1.5,-1.13),WOOD),box((.03,.5,.03),(1.33,1.5,-1.13),WOOD)]
T['house']=dict(center=[0,1.4,0],glow=.3,touch=dict(type='pulse'),parts=back+[
    box((3.34,.12,2.2),(0,-.06,0),FLOOR),box((.1,2.5,2.1),(L-.03,1.25,0),WALL2),box((.1,2.5,2.1),(Rr+.03,1.25,0),WALL2),
    box((.07,2.5,.95),(.62,1.25,-.56),WALL2),                                                       # between the bedroom and the kitchen
    box((2.2,.1,2.5),(-.93,3.02,0),ROOF,rot=(0,0,.5)),box((2.2,.1,2.5),(.93,3.02,0),ROOF,rot=(0,0,-.5)),
    cone(.003,1.7,.93,(0,2.96,-1.05),WALL,seg=4,scale=[1,1,.05]),
    box((.34,.8,.34),(1.05,3.2,-.4),WALL2),box((.42,.08,.42),(1.05,3.62,-.4),ROOF),
    box((1.5,.02,1.0),(-.55,.012,.35),'#a4606f'),box((1.3,.024,.8),(-.55,.014,.35),'#b9788a'),              # a rug
    box((.34,.42,.3),(-1.36,.21,-.72),WOOD),cone(.03,.05,.16,(-1.36,.5,-.72),'#b9a27f'),cone(.09,.15,.18,(-1.36,.66,-.72),'#f0cd84',seg=16,emissive=.75), # a lamp
    box((.34,.28,.03),(-1.34,1.8,-.985),WOOD),box((.28,.22,.032),(-1.34,1.8,-.98),'#5f8f7d'),ball((.05,.03,.01),(-1.34,1.79,-.955),'#d9876f',seg=8),
    group('front',(0,0,1.08),[box((3.3,2.5,.06),(0,1.25,0),'#c08a50',emissive=.42)],scale=(.001,.001,.001))])        # the wall that was lifted off. it goes back while nobody's looking # a picture of a fish
T['fridge']=dict(center=[1.12,.85,-.45],idle=dict(type='hum',amp=.006,speed=2.2),touch=dict(type='pulse'),parts=[
    box((.66,1.36,.6),(1.12,.74,-.5),'#9fc0ae'),ball((.33,.14,.3),(1.12,1.42,-.5),'#9fc0ae',seg=18),box((.6,.9,.04),(1.12,.56,-.18),'#aecbba'),box((.6,.34,.04),(1.12,1.24,-.18),'#aecbba'),
    box((.03,.26,.05),(.89,.86,-.14),'#d9d2bd'),box((.03,.14,.05),(.89,1.2,-.14),'#d9d2bd'),ball(.022,(1.33,1.32,-.15),'#f0cd84',seg=8,emissive=.9),
    box((.08,.09,.02),(1.14,.92,-.15),'#d98aa8'),box((.07,.07,.02),(1.24,.74,-.15),'#e8c46a'),cone(.03,.03,.08,(.88,.04,-.28),INK),cone(.03,.03,.08,(1.36,.04,-.28),INK)])
BX,BZ=-.72,.3
T['bed']=dict(center=[BX,.4,BZ],touch=dict(type='pulse'),parts=[
    box((1.62,.16,.74),(BX,.22,BZ),WOOD),box((.07,.72,.78),(BX-.82,.42,BZ),WOOD),box((.07,.46,.78),(BX+.82,.3,BZ),WOOD),box((1.54,.14,.68),(BX,.36,BZ),'#d8ccb4'),
    ball((.2,.085,.27),(BX-.58,.47,BZ),'#e2d8c2',seg=14),
    group('blanket',(BX+.24,.42,BZ),[ball((.62,.2,.37),(0,0,0),'#c0607e',seg=18),ball((.3,.17,.33),(.24,.05,0),'#b45674',seg=14),box((.07,.03,.72),(-.42,.13,0),'#e2d8c2',rot=(0,0,.35))])])
k=kevin();k[0]['pos']=[BX+.42,.6,BZ];k[0]['rot']=[0,1.5,1.571]
T['kevin']=dict(center=[BX-.1,.62,BZ],idle=dict(type='breathe',amp=.012,speed=1.1),touch=dict(type='hop',amp=.07,dur=1.1),parts=k)
T['hat']=dict(center=[BX-.7,.62,BZ],attachTo='kevin',attachPart='head',attachOffset=[0,0,0],touch=dict(type='nod',amp=.12,dur=1.),parts=[group('crown',(-.05,.175,-.03),crown(),rot=(-.12,0,.38))])
sh=lambda s:[group('shutter-'+('l' if s<0 else 'r'),(WX+s*WW/2,WY+WH/2,-1.12),[box((WW/2-.01,WH-.03,.04),(s*WW/4,0,0),'#5f8f7d')]+[box((WW/2-.12,.03,.055),(s*WW/4,-.42+i*.12,0),'#4d7a69') for i in range(8)]+[ball(.03,(s*(WW/2-.08),0,.03 if s<0 else .03),'#e8c46a',seg=8)],rot=(0,3.1416*(1 if s>0 else -1),0))]
T['window']=dict(center=[WX,WY+WH/2,-1.05],touch=dict(type='pulse'),parts=[box((WW+.2,.07,.3),(WX,WY-.035,-1.05),WOOD),box((WW+.16,.07,.14),(WX,WY+WH+.035,-1.05),WOOD),box((.07,WH,.14),(WX-WW/2-.035,WY+WH/2,-1.05),WOOD),box((.07,WH,.14),(WX+WW/2+.035,WY+WH/2,-1.05),WOOD)]+sh(-1)+sh(1))
T['hill']=dict(center=[0,1.2,-9],glow=.22,idle=dict(type='breathe',amp=.0),touch=dict(type='pulse'),parts=[dict(type='ground',size=[30,34],segments=[52,58],pos=[0,-.13,-15],hills=HILLS,color='#5f8a62')])
# the wall wanders across, with the gate in it
GX,GZ=.5,-10.6
wx=[-3.6+i*.36 for i in range(24)];stones=[]
for i,x in enumerate(wx):
    z=GZ+.22*math.sin(x*1.1+.6)-.2*math.sin(GX*1.1+.6)
    if GX-.52<x<GX+.52:continue
    for row in range(2):stones.append(box((.34+R.uniform(-.05,.04),.17,.24),on(x+row*.12+R.uniform(-.03,.03),z,.08+row*.16),R.choice(['#8b8791','#7c7883','#96919a']),rot=(0,R.uniform(-.2,.2),R.uniform(-.07,.07))))
zz=lambda x:GZ+.22*math.sin(x*1.1+.6)-.2*math.sin(GX*1.1+.6)
FALLEN=[];kept=[]
for st in stones:
    x,y,z=st['pos']
    if len(FALLEN)<3 and y-g(x,z)>.2 and any(abs(x-t)<.19 for t in(-.95,-.6,-.22)) and all(abs(x-f['pos'][0])>.3 for f in FALLEN):FALLEN.append(st)
    else:kept.append(st)
LIE=((-.8,GZ+.6),(-.3,GZ+.95),(.35,GZ+.62));fallen=[group('stone-'+str(i),on(*LIE[i],.07),[dict(st,pos=[0,0,0],rot=[0,0,0],size=[.36,.18,.25])],rot=(.1,.5-i*.7,.06)) for i,st in enumerate(FALLEN)]
T['wall']=dict(center=list(on(-1.0,GZ,.2)),touch=dict(type='pulse'),parts=kept+fallen)
gy=g(GX,GZ);bars=[box((.8,.035,.03),(.42,.1+i*.105,0),'#9a7354') for i in range(5)]+[box((.05,.56,.04),(.03,.3,0),'#9a7354'),box((.05,.56,.04),(.8,.3,0),'#9a7354'),box((.9,.03,.028),(.42,.31,0),'#8a6547',rot=(0,0,.5))]
T['gate']=dict(center=[GX,gy+.35,GZ],touch=dict(type='pulse'),parts=[box((.09,.8,.09),(GX-.46,gy+.36,GZ),'#8a6547'),box((.09,.8,.09),(GX+.46,gy+.36,GZ),'#8a6547'),group('gate-leaf',(GX+.46,gy+.02,GZ+.04),bars,rot=(0,-1.05,0))])
PX,PZ=-1.0,-12.0;py=g(PX,PZ)
T['pond']=dict(center=[PX,py+.1,PZ],idle=dict(type='shimmer',amp=.1,speed=.8),touch=dict(type='pulse'),parts=[ball((.86,.05,.62),(PX,py+.05,PZ),'#5d86a0',seg=26,rot=(.3,0,.1),emissive=.12),ball((.2,.052,.13),(PX+.25,py+.09,PZ-.12),'#d9c48c',seg=16,rot=(.3,0,.1),emissive=.4)]+
    [ball((R.uniform(.07,.12),.06,.08),(PX+math.cos(a)*.88,py+.04+math.sin(a)*.17-math.cos(a)*-.08,PZ-math.sin(a)*.64),R.choice(['#7c7883','#6b8a68','#8b8791']),seg=7) for a in[i*.42 for i in range(15)]]+
    [cone(.008,.018,.42,(PX-.72+i*.07,py+.2,PZ+.3-i*.05),'#7f9a62',seg=5,rot=(0,0,.1-i*.06)) for i in range(5)])
LX,LZ=PX-.12,PZ+.16
T['lily-pad']=dict(center=[LX,py+.06,LZ],idle=dict(type='bob',amp=.006,speed=.7),touch=dict(type='pulse'),parts=[ball((.3,.018,.21),(LX,py+.065,LZ),'#6fae6e',seg=18,rot=(.3,0,.1)),ball((.04,.03,.04),(LX+.2,py+.1,LZ-.06),'#d98aa8',seg=8)])
def frog(n,x,y,z,c,rot):return group(n,(x,y,z),[ball((.12,.085,.13),(0,.07,0),c,seg=12),ball((.1,.07,.085),(0,.115,.09),c,seg=12),ball((.085,.035,.06),(0,.09,.125),'#c9cf95',seg=9),ball(.036,(-.055,.18,.09),c,seg=8),ball(.036,(.055,.18,.09),c,seg=8),ball(.017,(-.06,.187,.12),INK,seg=6),ball(.017,(.06,.187,.12),INK,seg=6),ball((.05,.03,.09),(-.12,.03,.02),c,seg=7),ball((.05,.03,.09),(.12,.03,.02),c,seg=7)],rot=rot)
T['frogs']=dict(center=[PX+.1,py+.2,PZ+.2],idle=dict(type='bob',amp=.035,speed=4.6),touch=dict(type='hop',amp=.09,dur=.9),parts=[frog('frog-one',PX-.42,py+.05,PZ+.36,'#7dae57',(0,.6,0)),frog('frog-two',PX+.42,py+.1,PZ+.1,'#94b45c',(0,-.7,0))])
TX,TZ=.72,-13.9;ty=g(TX,TZ);leaf=['#7a9a5a','#6b8d55','#86a561']
T['tree']=dict(center=[TX,ty+1.3,TZ],glow=.6,idle=dict(type='sway',amp=.004,speed=.55),touch=dict(type='sway',amp=.012,dur=1.6),parts=[lathe([(.34,-.1),(.2,.1),(.15,.5),(.17,.95),(.1,1.2)],(TX,ty,TZ),'#6d5343',seg=12),
    cone(.05,.1,.75,(TX-.24,ty+1.12,TZ),'#6d5343',seg=8,rot=(0,0,.75)),cone(.05,.1,.75,(TX+.24,ty+1.15,TZ),'#6d5343',seg=8,rot=(0,0,-.7))]+
    [ball((a,a*.72,a),(TX+x,ty+y,TZ+z),leaf[i%3],seg=13) for i,(x,y,z,a) in enumerate(((0,1.75,0,.66),(-.62,1.55,.1,.5),(.62,1.6,.05,.52),(-.3,2.05,-.1,.48),(.34,2.05,0,.46),(0,1.5,.35,.46),(-.95,1.38,0,.3),(.98,1.42,.05,.3)))])
S1,S2=[],[]
A=on(-2.7,-13.6);B=on(-2.7,-13.2)
s1=sheep('sheep-one');s1[0]['pos']=list(A);s2=sheep('sheep-two',wool='#bdb8b4',face='#4a4038');s2[0]['pos']=list(B)
for n,s in(('sheep-one',s1),('sheep-two',s2)):T[n]=dict(center=list(A),idle=dict(type='breathe',amp=.012,speed=1.2),touch=dict(type='nod',amp=.05,dur=1.),parts=s)
T['bell']=dict(center=list(A),attachTo='sheep-one',attachPart='sheep-one-head',attachOffset=[.0,-.12,.0],touch=dict(type='sway',amp=.35,dur=1.4),sound=dict(kind='chime',cooldown=4.,freq=1046.5),parts=[group('bell',(0,0,0),[path([(-.07,.05,-.09),(-.07,-.01,0),(-.07,.05,.09)],.025,.025,'#a8524f'),cone(.025,.055,.085,(-.02,-.06,0),'#e8c46a',seg=12,emissive=.3),ball(.016,(-.02,-.11,0),'#8a6a35',seg=6)])])
T['moon']=dict(center=[-1.75,8.3,-26],idle=dict(type='glow',amp=.05,speed=.45),touch=dict(type='pulse'),parts=[ball(1.35,(-1.75,8.3,-26),'#d9bd84',seg=40,emissive=.42)]+[ball((a,a,.05),(-1.75+x,8.3+y,-26+math.sqrt(max(0,1.35**2-x*x-y*y))-.02),'#c4a76f',seg=16,emissive=.36) for x,y,a in((-.4,.35,.3),(.35,.5,.18),(.2,-.35,.34),(-.55,-.4,.16),(.7,.05,.14))])
hat=lambda n:[group(n,(0,0,0),crown(r=.085,h=.085),rot=(0,0,-.1))]
for n,s in(('hat-one','sheep-one'),('hat-two','sheep-two')):T[n]=dict(center=list(A),attachTo=s,attachPart=s+'-head',attachOffset=[-.01,.125,0],revealOnInvite=True,touch=dict(type='nod',amp=.2,dur=1.),parts=hat(n+'-in'))
# all of them. they were there the whole time
inst=[];tries=0
while len(inst)<270 and tries<9000:
    tries+=1;x=R.uniform(-7.5,7.5);z=R.uniform(-30,-8.6)
    if abs(x-GX)<1.0 and z>-11.4 or abs(x-TX)<1.25 and abs(z-TZ+.1)<1.15 or math.hypot((x-PX)/1.2,(z-PZ))<1.0 or abs(z-GZ)<.4 or math.hypot(x+.2,z+13.3)<.8:continue
    if any(math.hypot(x-p[0],z-p[1])<.62 for p in inst):continue
    if g(x,z)<.35 or -1.2<x<2.4 and -13.9<z<-9.3:continue
    inst.append((x,z,R.uniform(-3.1,3.1),R.uniform(.82,1.05)))
I=[dict(pos=[x,g(x,z)-.03,z],yaw=y,scale=s) for x,z,y,s in inst]
T['flock']=dict(center=[0,2.4,-16],glow=.35,revealOnInvite=True,idle=dict(type='breathe',amp=.004,speed=.8),touch=dict(type='pulse'),parts=[dict(type='copies',maxBatchTriangles=14000,template=[ball((.3,.21,.22),(0,.24,0),'#c9c0b0',seg=8),ball((.1,.08,.08),(.33,.32,0),'#3a3338',seg=5)],instances=I)])
T['flock-hats']=dict(center=[0,2.6,-16],glow=.4,revealOnInvite=True,touch=dict(type='pulse'),parts=[dict(type='copies',maxBatchTriangles=14000,template=[cone(.1,.075,.09,(.31,.44,0),'#d9447f',seg=5)]+[cone(.003,.045,.07,(.31+math.cos(a)*.07,.51,math.sin(a)*.07),'#d9447f',seg=4) for a in(0,2.1,4.2)],instances=I)])
SX=WX+.42
T['little-bell']=dict(center=[SX,WY+.1,-1.12],revealOnInvite=True,keepsake=True,touch=dict(type='sway',amp=.25,dur=1.2),sound=dict(kind='chime',cooldown=4.,freq=1046.5),parts=[cone(.035,.08,.12,(SX,WY+.065,-1.13),'#e0b95c',seg=16,emissive=.3),ball((.02,.02,.02),(SX,WY+.14,-1.13),'#e0b95c',seg=8,emissive=.3),path([(SX,WY+.15,-1.13),(SX+.07,WY+.13,-1.1),(SX+.13,WY+.015,-1.12),(SX+.2,WY+.012,-1.16)],.012,.012,'#a8524f')])
# nobody mentions these
stars=[dict(pos=[x,y,z],scale=s) for x,y,z,s in[(R.uniform(-15,15),R.uniform(5.5,24),-38+R.uniform(-1,1),R.uniform(.5,1.5)) for _ in range(150)] if math.hypot(x+2.6,y-10.6)>2.6]
stars+=[dict(pos=[R.uniform(-14,14),R.uniform(3.8,20),30],scale=R.uniform(.5,1.3)) for _ in range(90)]
for _ in range(420):                                                    # and all the way round, for when we look up
    a,h=R.uniform(0,6.283),R.uniform(.12,1.);d=36;x,y,z=math.cos(a)*d*math.sqrt(1-h*h*.9),h*d*.95,math.sin(a)*d*math.sqrt(1-h*h*.9)-6
    if not(z<-20 and abs(x)<16 and y<26):stars.append(dict(pos=[x,y,z],scale=R.choice([.6,.8,1,1.2,1.9])))
grass=[]
for _ in range(330):
    x,z=R.uniform(-5.5,5.5),R.uniform(-15,-2.2)
    if math.hypot((x-PX)/1.1,z-PZ)>.95:grass.append(dict(pos=[x,g(x,z)-.03 if g(x,z)>.1 else g(x,z)-.13,z],scale=R.uniform(.6,1.2),yaw=R.uniform(-3,3)))
scenery=[dict(parts=[dict(type='copies',maxBatchTriangles=9000,template=[box((.085,.085,.085),(0,0,0),'#c9ba94',rot=(.6,.78,0),emissive=.85)],instances=stars)],dim=.8),
    dict(**{'with':'hill'},parts=[dict(type='copies',maxBatchTriangles=9000,template=[cone(.002,.02,.16,(x,.08,z),'#7ba06e',seg=4,rot=(0,0,t)) for x,z,t in((-.03,0,.25),(.03,.02,-.2),(0,-.02,.03))],instances=grass)]),
    dict(**{'with':'hill'},parts=[box((3.8,.5,2.6),(0,-.38,0),'#5f8a62'),box((9,.3,9),(0,-.34,5.4),'#5f8a62')]+[ball((.2,.16,.16),(x,.04,-1.3),'#6f9a62',seg=9) for x in(-1.5,-1.2,.75,1.45)]+[ball(.045,(x,.16+.03*(i%2),-1.36),c,seg=7) for i,(x,c) in enumerate(((-1.55,'#d98aa8'),(-1.35,'#e8c46a'),(-1.12,'#d98aa8'),(.7,'#e8c46a'),(.85,'#d98aa8'),(1.42,'#e8c46a'),(1.55,'#d98aa8')))])]
r3=lambda v:[round(q,3) for q in v]
def mv(part,pos=None,rot=None,scale=None):return dict(part=part,**({'pos':r3(pos)} if pos else {}),**({'rot':r3(rot)} if rot else {}),**({'scale':r3(scale)} if scale else {}))
KW=(WX-.3,.2,-.48)                                                      # where he stands to look out
GF=on(GX+.05,GZ+.8,-.02);GB=on(GX,GZ-.75,-.02);GF2=on(GX-.75,GZ+.95,-.02);U1=on(TX-.42,TZ+.95,-.02);U2=on(TX+.42,TZ+1.0,-.02);UB=on(TX-.6,TZ+.4,-.02)
top1=on(-.35,-13.35,-.02);top2=on(-1.55,-13.5,-.02)
AC={'roll-one-side':dict(dur=2.6,targets=[mv('kevin',(BX+.42,.6,BZ),(0,.25,1.571))]),'roll-other-side':dict(dur=3.,targets=[mv('kevin',(BX+.42,.6,BZ),(0,2.85,1.571))]),
 'lie-back':dict(dur=2.6,targets=[mv('kevin',None,(0,1.5,1.571))]),
 'get-up':dict(dur=2.6,targets=[mv('kevin',(BX+.55,.05,-.28),(0,.55,0)),mv('blanket')]),'fold-back':dict(dur=2.2,targets=[mv('blanket',(BX+.45,.4,BZ),None,(.62,.8,1))]),
 'straighten':dict(dur=1.4,targets=[mv('crown',(0,.185,-.03),(-.1,0,0))]),
 'go-to-window':dict(dur=3.2,targets=[mv('kevin',(KW[0],.02,KW[2]),(0,3.2,0)),mv('wing-one',None,(0,0,1.2)),mv('wing-other',None,(0,0,-1.2))]),
 'walk-on-one':dict(dur=8.5,targets=[mv('sheep-one',top1,(0,-.12,0))]),'walk-on-two':dict(dur=6.5,targets=[mv('sheep-two',top2,(0,-.1,0))]),
 'look-up':dict(dur=2.4,targets=[mv('sheep-two-head',None,(0,.5,.55))]),'look-down':dict(dur=2.4,targets=[mv('sheep-two-head',None,(0,0,0))]),
 'to-the-gate':dict(dur=7.5,byThing={'sheep-one':[mv('sheep-one',GB,(0,-1.3,0))],'sheep-two':[mv('sheep-two',on(GX-.55,GZ-1.35,-.02),(0,-.7,0))]}),
 'through-gate':dict(dur=4.4,byThing={'sheep-one':[mv('sheep-one',GF,(0,-1.75,0))],'sheep-two':[mv('sheep-two',(GX,g(GX,GZ)-.02,GZ),(0,-1.4,0))]}),
 'and-out':dict(dur=3.6,targets=[mv('sheep-two',GF2,(0,-2.6,0))]),
 'back-up':dict(dur=6.5,byThing={'sheep-one':[mv('sheep-one',GB,(0,1.35,0))],'sheep-two':[mv('sheep-two',(GX,g(GX,GZ)-.02,GZ),(0,.9,0))]}),
 'stop-being-busy':dict(dur=2.4,targets=[dict(part=None,idleScale=.05)]),
 'chin-on-chin':dict(dur=3.6,targets=[mv('frog-one',(LX-.2,py+.045,LZ+.17),(.1,.95,0)),mv('frog-two',(LX-.29,py+.15,LZ+.08),(.32,.95,0))]),
 'sit-under-tree':dict(dur=4.6,targets=[mv('sheep-one',(U1[0],U1[1]-.12,U1[2]),(0,-.35,0)),mv('sheep-one-legs',None,None,(1,.45,1))]),
 'sit-beside':dict(dur=5.2,targets=[mv('sheep-two',(U2[0],U2[1]-.12,U2[2]),(0,-2.75,0)),mv('sheep-two-legs',None,None,(1,.45,1))]),
 'lie-down':dict(dur=3.4,byThing={'sheep-one':[mv('sheep-one',(U1[0],U1[1]-.2,U1[2])),mv('sheep-one-legs',None,None,(1,.1,1)),mv('sheep-one-head',(.27,.34,.03),(.2,-.3,-.35))],'sheep-two':[mv('sheep-two',(U2[0],U2[1]-.2,U2[2])),mv('sheep-two-legs',None,None,(1,.1,1)),mv('sheep-two-head',(.27,.34,.03),(.2,.3,-.35))],'bell':[mv('bell',(.03,-.02,.02),(.5,0,.9))]}),
 'shut-eyes':dict(dur=2.,byThing={'sheep-one':[mv('sheep-one-awake',None,None,(1,.1,1))],'sheep-two':[mv('sheep-two-awake',None,None,(1,.1,1))]}),
 'chin-on-sill':dict(dur=3.6,targets=[mv('kevin',(WX-.2,.31,-.6),(.06,3.14,0)),mv('head',(0,.95,.42),(-.04,0,0))]),
 'shut-one-eye':dict(dur=2.2,targets=[mv('lid-one',None,None,(1,1,1))]),'shut-other-eye':dict(dur=2.6,targets=[mv('lid-other',None,None,(1,1,1)),mv('head',(0,.935,.42),(.02,0,.1))])}
AC['open-shutters']=dict(dur=2.8,targets=[mv('shutter-l',None,(0,-.22,0)),mv('shutter-r',None,(0,.22,0))]);AC['put-the-wall-back']=dict(dur=.2,targets=[mv('front',None,None,(1,1,1))]);AC['get-up']['targets']=AC['get-up']['targets'][:1]
C=lambda at,thing,do:dict(at=at,thing=thing,do=do)
CU=[C(318.,'house','put-the-wall-back'),C(26.4,'kevin','lie-back'),C(29.6,'bed','fold-back'),C(30.0,'kevin','get-up'),C(34.3,'kevin','go-to-window'),
 C(52.0,'sheep-one','walk-on-one'),C(62.2,'sheep-two','walk-on-two'),C(101.4,'sheep-two','look-up'),C(114.6,'sheep-two','look-down'),
 C(138.4,'sheep-one','to-the-gate'),C(147.,'sheep-two','to-the-gate'),C(159.6,'sheep-two','and-out'),C(196.4,'sheep-one','back-up'),C(206.6,'sheep-two','back-up'),
 C(305.6,'sheep-two','shut-eyes'),C(300.,'sheep-one','shut-eyes')]
# what there is to do. Anything not in here just wants touching
PLAY={3:dict(type='touch'),4:dict(type='touch'),5:False,6:dict(type='touch',do='straighten'),7:dict(type='touch',do='open-shutters'),8:dict(type='paint',size=1.5,dabs=7),
 21:dict(type='paint',size=.62,dabs=7),26:dict(type='carry',pieces=[dict(part='stone-'+str(i),home=r3(st['pos']),rot=r3(st.get('rot',(0,0,0)))) for i,st in enumerate(FALLEN)]),
 30:dict(type='touch'),32:dict(type='touch'),34:dict(type='paint',size=.42,dabs=6),35:dict(type='find',parts=['frog-one','frog-two'],size=.45),38:dict(type='touch'),39:dict(type='paint',size=.5,dabs=7),
 45:dict(type='carry',pieces=[dict(part='hat-one-in',**{'from':[.24,.86]},big=1.7)]),47:dict(type='carry',pieces=[dict(part='hat-two-in',**{'from':[.72,.86]},big=1.7)]),
 51:dict(type='paint',size=3.4,dabs=8),53:dict(type='paint',size=3.4,dabs=6)}
K=lambda at,dur,pos,target,fov:dict(at=at,dur=dur,pos=r3(pos),target=r3(target),fov=fov)
CAM=[K(0,0,(0,1.75,8.3),(0,1.45,0),47),K(8,20,(-.14,1.6,7.9),(-.14,1.4,0),46),
 K(35.6,6.4,(.0,1.6,2.2),(-.2,1.5,-8),50),K(39.0,7.5,(.1,3.7,-5.2),(-.05,3.25,-14),56),
 K(100.,7.,(-.1,3.9,-5.6),(-.45,4.5,-14),50),K(117.,7.,(.1,3.7,-5.2),(.05,3.0,-14),56),
 K(163.,7.,(-.85,3.5,-7.7),(-1.02,2.1,-12.4),50),K(190.,7.5,(.45,4.1,-7.2),(.5,3.75,-14),56),
 K(257.,9.,(.2,10.2,-1.5),(-.1,2.2,-15.5),56),K(282.,8.,(.55,4.0,-7.9),(.6,3.5,-14),53),K(303.,7.,(.6,4.3,-8.),(.35,5.0,-15),56),
 K(319.5,6.5,(-1.2,3.2,-7.6),(-7.5,9.5,-5.),54),K(325.,8.5,(-.16,1.9,-6.9),(-.1,1.62,-1),46),K(342.,9.,(-.42,1.72,-4.5),(-.4,1.5,-1),44),K(357.,9.,(-.1,1.95,-7.2),(-.05,1.7,-1),46),
 K(379.,9.,(-.2,1.6,-4.9),(-.2,1.38,-1),42)]
if __name__=="__main__":out(dict(format='scene-format/1',sky='#15121c',fog=dict(color='#191522',near=22.,far=60.),light=dict(dir=[-.35,.8,.5],color='#e8c46a',ambient='#4a4152'),camera=dict(keyframes=CAM),things=T,actions=AC,cues=CU,waitsUntil=280,play=PLAY,scenery=scenery,keepsakes={}),os.path.join(os.path.dirname(os.path.abspath(__file__)),'kevin-counts-sheep.json'))
