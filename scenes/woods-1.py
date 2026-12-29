#!/usr/bin/env python3
"""The place for "The stone in the wood": a stone, and everybody who came to sit down. python3 scenes/woods-1.py
The times come from audio/the-stone-in-the-wood.json, so if the voice changes, run this again."""
from parts import *
import os,random
S=Story('the-stone-in-the-wood',os.path.dirname(os.path.abspath(__file__)));T,AC,C,at,end,no=S.T,S.A,S.C,S.at,S.end,S.no
R=random.Random(5);cos,sin=math.cos,math.sin
TOPY=.64;PR=[(.01,0),(.84,0),(.93,.14),(.92,.34),(.83,.5),(.68,.6),(.4,.635),(.01,.64)];SZ=.74
# the wood, with a gap in it
hole=lambda x,y:abs(x)<1.55*(1. if y<8.3 else max(0,1-((y-8.3)/.95)**2)**.5) and 5.9<y<9.2
wd=[]
for j in range(10):
    for i in range(13):
        x=-6.6+i*1.1+(j%2)*.5;y=2.9+j*1.02
        if hole(x,y) or hole(x-.45*(1 if x>0 else -1),y):continue
        r=R.uniform(.72,.95);wd.append(ball((r,r*.85,r*.6),(x+R.uniform(-.1,.1),y,-9.5+R.uniform(-.7,.7)),R.choice(['#46664a','#527552','#3f5c46','#5c7c52','#6b7f4c']),seg=8))
for x,z,r in((-3.6,-8.3,.26),(-2.2,-9,.2),(2.5,-8.6,.24),(3.9,-8.,.28),(.9,-9.6,.17),(-.9,-9.8,.16),(-5.,-7.,.3),(5.2,-7.,.3)):wd.append(cone(r*.75,r*1.25,5.4,(x,2.6,z),R.choice(['#5a4a40','#66533f','#4f423c']),seg=8))
wd+=[dict(type='ground',size=[34,30],segments=[10,10],pos=[0,-.01,-4],hills=[],color='#4f6a47',unlitColor='#1d202c')]
wd+=[ball((1.5,1.25+.3*(i%2),.6),(-6.5+i*1.45,.7,-10.8),['#33483c','#2c4038','#3a5042'][i%3],seg=10) for i in range(10)]
for s in(-1,1):wd+=[cone(.34,.52,9,(s*3.15,4.4,-2.4),'#5a4a40',seg=11)]+[cone(.03,.3,1.1,(s*3.15-s*.6,.14,-2.1),'#524338',seg=6,rot=(0,0,s*1.3))]
T['wood']=dict(center=[0,4,-7],glow=.25,touch=dict(type='pulse'),parts=wd)
fern=lambda x,z,s:[path([(x,0,z),(x+cos(a)*.16*s,.24*s,z+sin(a)*.1*s),(x+cos(a)*.36*s,.2*s,z+sin(a)*.22*s)],.07*s,.012,c) for a,c in((.3,'#5e8a52'),(1.4,'#6d9a5c'),(2.5,'#56804c'),(3.9,'#6d9a5c'),(5.2,'#5e8a52'))]
bits=[q for x,z,s in((-2.1,-.6,1.2),(2.2,-.9,1.3),(-2.5,-2.,1.5),(1.9,-2.6,1.4),(-1.5,1.7,.9),(2.05,1.5,.9)) for q in fern(x,z,s)]
bits+=[dict(type='copies',maxBatchTriangles=9000,template=[ball((.085,.008,.05),(0,.012,0),'#a5703f',seg=6)],instances=[dict(pos=r3((x,R.uniform(0,.01),z)),rot=[0,round(R.uniform(0,6),2),0],scale=[q:=round(R.uniform(.7,1.3),2),q,q]) for x,z in [(R.uniform(-3.5,3.5),R.uniform(-3.5,3.5)) for _ in range(110)] if math.hypot(x,z*1.2)>1.05])]
bits+=[dict(type='copies',maxBatchTriangles=9000,template=[cone(.002,.022,.2,(0,.09,0),'#6b8a5a',seg=4,rot=(.12,0,.1)),cone(.002,.02,.15,(.04,.07,.02),'#7a9a62',seg=4,rot=(-.1,0,-.25))],instances=[dict(pos=r3((x,-.01,z)),rot=[0,round(R.uniform(0,6),2),0]) for x,z in [(R.uniform(-4,4),R.uniform(-4,3.6)) for _ in range(130)] if math.hypot(x,z*1.2)>1.1])]
# it
ST,ST2='#8f8c96','#7d7a86'
T['stone']=dict(center=[0,.35,0],glow=.7,touch=dict(type='pulse'),parts=[lathe(PR,(0,0,0),ST,seg=26,scale=[1,1,SZ]),ball((.3,.06,.17),(-.35,.6,-.12),'#9b98a2',seg=12),ball((.24,.17,.13),(.62,.2,.42),ST2,seg=10),ball((.2,.12,.12),(-.7,.13,.33),ST2,seg=10),path([(.2,.6,.36),(.27,.46,.56),(.22,.3,.66),(.31,.15,.665)],.018,.02,'#5f5c69'),path([(.27,.46,.555),(.4,.38,.58)],.014,.02,'#5f5c69')]+[ball((.05,.035,.012),p,'#a5a2ac',seg=8) for p in((-.3,.42,.635),(-.12,.27,.67),(-.45,.25,.595))])
TOPP=lambda x,z,d=0:(x,TOPY+d-.02*(abs(x)>.45),z)
# a beetle, in the mornings
bt=[ball((.075,.05,.055),(0,.045,0),'#3f7a6a',seg=13),ball((.034,.03,.036),(.078,.04,0),'#2c4a48',seg=9),path([(-.07,.075,0),(.0,.097,0),(.05,.08,0)],.007,.007,'#2c4a48')]+[path([(x,.035,s*.045),(x+.01,.04,s*.08),(x+.02,.0,s*.1)],.01,.01,'#2c3a3c') for x in(-.04,0,.045) for s in(-1,1)]+[path([(.1,.05,s*.012),(.135,.085,s*.03)],.007,.007,'#2c3a3c') for s in(-1,1)]+[ball(.007,(.098,.055,s*.022),'#e6dcc2',seg=5) for s in(-1,1)]
T['beetle']=dict(center=list(TOPP(.12,.25,.05)),glow=1.,revealOnInvite=True,touch=dict(type='hop',amp=.04,dur=.7),parts=[group('beetle',(-.95,.3,.35),bt,rot=(0,0,1.1),scale=(1.6,)*3)])
AC['b-up']=dict(dur=1.6,hop=3,targets=[mv('beetle',TOPP(-.55,.3),(0,0,.25))]);AC['b-sun']=dict(dur=2.6,hop=5,targets=[mv('beetle',TOPP(.1,.27),(0,-.4,0))]);C(at('In the mornings',.1),'beetle','b-up');C(at('In the mornings',1.8),'beetle','b-sun')
AC['b-off']=dict(dur=3.,hop=6,targets=[mv('beetle',(1.5,.02,.55),(0,-.2,-.5),(1.6,)*3)]);AC['b-gone']=dict(dur=2.2,hop=5,targets=[mv('beetle',(2.6,.02,.9),(0,-.2,0),TINY)]);C(at('Then there was a bird',-2.4),'beetle','b-off');C(at('Then there was a bird',.6),'beetle','b-gone')
# a bird that isn't very serious, and a snail
bd=[ball((.13,.115,.105),(0,.17,0),'#7c6a5a',seg=15),ball((.09,.085,.08),(.05,.15,0),'#d9a06a',seg=12),group('b-head',(.09,.29,0),[ball((.08,.076,.074),(0,0,0),'#7c6a5a',seg=13),cone(.003,.024,.075,(.098,-.008,0),'#e0ac44',seg=7,rot=(0,0,-1.6))]+[ball(.012,(.045,.02,s*.06),INK,seg=6) for s in(-1,1)]+[path([(-.02,.07,0),(-.045,.12,0)],.018,.012,'#5f5046')]),ball((.11,.025,.05),(-.16,.19,0),'#5f5046',seg=9,rot=(0,0,-.3))]+[ball((.1,.07,.025),(-.03,.18,s*.095),'#5f5046',seg=10,rot=(0,0,-.2)) for s in(-1,1)]+[path([(.01,.08,s*.04),(.01,.0,s*.045),(.05,.0,s*.05)],.012,.012,'#b9803f') for s in(-1,1)]
T['bird']=dict(center=list(TOPP(-.25,.1,.2)),glow=1.,revealOnInvite=True,touch=dict(type='hop',amp=.08,dur=.8),parts=[group('bird',(-3.2,2.6,.3),bd,scale=(1.5,)*3),group('snail',TOPP(.3,.22),[ball((.09,.022,.03),(.02,.02,0),'#d9c49a',seg=9),ball((.028,.05,.026),(.095,.05,0),'#d9c49a',seg=8,rot=(0,0,-.35)),ball((.06,.06,.042),(-.015,.085,0),'#a56a4a',seg=13)]+[path([(cos(a)*(.05-.006*a)-.015,.085+sin(a)*(.05-.006*a),.043) for a in [k*.6 for k in range(13)]],.009,.008,'#6f432e')]+[path([(.11,.09,s*.012),(.125,.135,s*.02)],.007,.007,'#d9c49a') for s in(-1,1)],scale=(1.35,)*3)])
t=at('Then there was a bird');AC['b-land']=dict(dur=1.3,targets=[mv('bird',TOPP(-.2,.14),(0,-.25,0))]);C(t+.05,'bird','b-land');AC['peck']=dict(dur=.35,targets=[mv('b-head',(.13,.2,0),(0,0,-.9))]);AC['peck-up']=dict(dur=.45,targets=[mv('b-head',(.09,.29,0),(0,0,0))])
for k in range(3):C(t+2.+k*.95,'bird','peck');C(t+2.4+k*.95,'bird','peck-up')
AC['snail-off']=dict(dur=9.,targets=[mv('snail',TOPP(.74,.3,-.06),(0,-.3,-.35))]);C(at('The snail got away',-1.2),'bird','snail-off');AC['look-round']=dict(dur=.6,targets=[mv('b-head',(.09,.29,0),(0,1.2,.15))]);C(at("The snail got away",2.4),'bird','look-round');C(at('And the bird said'),'bird','peck-up')
AC['b-away']=dict(dur=1.8,hop=1,targets=[mv('bird',(3.4,3.2,-1.),(0,.4,.35)),mv('snail',None,None,TINY)]);C(at('And the moss came',-1.6),'bird','b-away')
# moss. It didn't say anything
ms=[]
for i in range(30):
    a=i*2.4;d=math.sqrt((i+.5)/30);x,z=-.16+cos(a)*d*.56,-.03+sin(a)*d*.34;ms.append(ball((R.uniform(.09,.14),R.uniform(.03,.05),R.uniform(.08,.12)),(x,TOPY-.012-.05*d**3,z),R.choice(['#6f9a4c','#7dab55','#5f8a48']),seg=8))
ms+=[ball((R.uniform(.07,.11),.05,.05),(x,y,z),R.choice(['#6f9a4c','#5f8a48']),seg=8,rot=(.9,0,0)) for x,y,z in((-.5,.55,.36),(-.38,.52,.47),(-.6,.44,.44),(-.27,.55,.45),(-.46,.38,.57),(-.7,.34,.42),(-.12,.58,.42))]
T['moss']=dict(center=[-.2,TOPY,0],glow=1.,dimTo=.3,revealOnInvite=True,touch=dict(type='pulse'),parts=[group('moss',(0,0,0),ms)])
# weather
def shower(n,seed):
    q=random.Random(seed);o=[]
    for _ in range(34):
        x,y,z=q.uniform(-2.4,2.4),q.uniform(0,4.6),q.uniform(-2.6,2.2);o.append(box((.011,.3,.011),(x,y,z),'#9fc0d0',rot=(0,0,.05),emissive=.3))
    return group(n,(0,.3,0),o)
T['rain']=dict(center=[0,1.6,.5],glow=.8,revealOnInvite=True,touch=dict(type='pulse'),parts=[shower('rain-a',1),shower('rain-b',2)])
AC['a-top']=dict(dur=.02,targets=[mv('rain-a',(0,4.9,0))]);AC['a-fall']=dict(dur=1.6,targets=[mv('rain-a',(.2,-4.9,0))]);AC['b-top']=dict(dur=.02,targets=[mv('rain-b',(0,4.9,0))]);AC['b-fall']=dict(dur=1.6,targets=[mv('rain-b',(.2,-4.9,0))])
t=at('Then it rained',.0);e=end('The stone thought that might',.8);k=0;C(t+.0,'rain','a-fall')
while t<e:C(t+.8,'rain','b-top');C(t+.84,'rain','b-fall');C(t+1.62,'rain','a-top');C(t+1.66,'rain','a-fall');t+=1.66
AC['dry']=dict(dur=.02,targets=[mv('rain-a',(0,-9,0),None,TINY),mv('rain-b',(0,-9,0),None,TINY)]);C(t+1.9,'rain','dry')
# people. One of them's the other one
SKN='#c99272';COAT,SHOE='#d9a640','#c2443a'
def person(n,hair,old):
    k=[lathe([(.17,0),(.2,.1),(.185,.26),(.13,.42),(.07,.48),(.01,.49)],(0,0,0),COAT,seg=16),ball((.012,)*3,(0,.18,.196),'#7a5a3a',seg=6),ball((.012,)*3,(0,.29,.172),'#7a5a3a',seg=6),path([(-.09,.44,.07),(0,.41,.13),(.09,.44,.07)],.05,.05,SHOE if not old else '#8a5a7a')]
    for s in(-1,1):k.append(group(n+('-leg-l' if s<0 else '-leg-r'),(s*.08,.04,.06),[cone(.045,.04,.26,(0,-.13,0),'#5a5f7a',seg=8),ball((.055,.045,.085),(0,-.27,.03),SHOE,seg=10),path([(-.035,-.245,.05),(.035,-.235,.05)],.012,.01,'#efe6d2')]))
    for s in(-1,1):k.append(group(n+('-arm-l' if s<0 else '-arm-r'),(s*.14,.38,0),[cone(.05,.042,.26,(0,-.12,0),COAT,seg=8),ball(.04,(0,-.26,0),SKN,seg=8)],rot=(0,0,s*.25)))
    h=[ball((.145,.145,.14),(0,0,0),SKN,seg=17),ball((.155,.12,.145),(0,.06,-.03),hair,seg=14),ball((.024,.019,.018),(0,-.02,.142),'#c97f62',seg=7)]+[ball((.028,.018,.01),(s*.085,-.035,.115),'#d8836c',seg=7) for s in(-1,1)]+[path([(-.035,-.062,.128),(0,-.074,.133),(.035,-.062,.128)],.01,.008,'#7a3f35')]
    h+=[group(n+'-awake',(0,.01,.132),[ball((.016,.02,.011),(s*.052,0,0),INK,seg=7) for s in(-1,1)]),group(n+'-shut',(0,.01,.135),[path([(s*.052-.021,-.004,0),(s*.052,.006,.003),(s*.052+.021,-.004,-.002)],.009,.008,INK) for s in(-1,1)],scale=TINY)]
    if old:h+=[ball(.065,(0,.165,-.07),hair,seg=10)]+[path([(s*.052-.028,.052,.128),(s*.052+.028,.054,.126)],.012,.008,'#e4dfd6') for s in(-1,1)]
    else:h+=[q for s in(-1,1) for q in(ball((.035,.075,.035),(s*.155,-.07,-.03),hair,seg=8,rot=(0,0,s*.25)),ball((.03,.06,.03),(s*.18,-.17,-.02),hair,seg=8),ball(.024,(s*.168,-.12,-.025),SHOE,seg=7))]
    return k+[group(n+'-head',(0,.6,.01),h)]
def legs(n,l,r):return [mv(n+'-leg-l',None,(l,0,0)),mv(n+'-leg-r',None,(r,0,0))]
def arms(n,l,r,z=.25):return [mv(n+'-arm-l',None,(l,0,-z)),mv(n+'-arm-r',None,(r,0,z))]
HD=lambda n,x=0,y=0,z=0:mv(n+'-head',None,(x,y,z))
GS=1.05;STL=.3*GS;SIT=(.12,TOPY-.05,.36)
T['girl']=dict(center=[SIT[0],.95,SIT[2]],glow=1.,revealOnInvite=True,touch=dict(type='nod',amp=.05,dur=1.),parts=[group('girl',(-3.2,STL,1.1),person('g','#4a332c',False),rot=(0,1.4,0),scale=(GS,)*3)])
t=at('There was a girl');AC['g-run']=dict(dur=1.7,hop=5,targets=[mv('girl',(-.35,STL,1.0),(0,1.4,0))]+arms('g',-.7,.7)+legs('g',.5,-.5));C(t+.0,'girl','g-run')
AC['g-sit']=dict(dur=.8,hop=1,targets=[mv('girl',SIT,(0,.1,0))]+legs('g',-1.25,-1.25)+arms('g',-.3,-.3));C(t+1.8,'girl','g-sit');AC['g-shoe']=dict(dur=.9,targets=[mv('girl',SIT,(.28,.1,0)),HD('g',.45),mv('g-leg-r',None,(-1.75,0,-.25))]+arms('g',-1.5,-1.5,-.25));C(t+2.8,'girl','g-shoe')
AC['g-puff']=dict(dur=1.,targets=[mv('girl',SIT,(-.12,.1,0)),HD('g',-.25)]+legs('g',-1.25,-1.25)+arms('g',.5,.5));C(at("She'd been running",.3),'girl','g-puff');AC['g-pat']=dict(dur=1.,targets=[HD('g',.35,-.5),mv('girl',SIT,(0,.1,0)),mv('g-arm-l',None,(.1,0,-.75))]);C(at('And she said, oh. Thank'),'girl','g-pat')
AC['g-down']=dict(dur=.7,hop=1,targets=[mv('girl',(.7,STL,1.),(0,1.5,0)),HD('g')]+legs('g',.4,-.4)+arms('g',-.6,.6));AC['g-go']=dict(dur=2.,hop=6,targets=[mv('girl',(3.6,STL,.6),(0,1.6,0))]);AC['g-gone']=dict(dur=.1,targets=[mv('girl',(6,STL,-3),None,TINY)]);t=at('And then she went');C(t-.3,'girl','g-down');C(t+.5,'girl','g-go');C(t+3.,'girl','g-gone')
# a fox, on the side where the wind isn't
FXP=(-.98,.0,.82);T['fox']=dict(center=[FXP[0],.3,FXP[2]],glow=1.,dimTo=.35,revealOnInvite=True,idle=dict(type='breathe',amp=.01,speed=.8),touch=dict(type='nod',amp=.03,dur=1.),parts=[group('fox',(-3.6,.0,1.),fox(),rot=(0,0,0),scale=(.98,)*3)])
def fx(n,t,d,hop,p,ry,extra):AC[n]=dict(dur=d,**({'hop':hop} if hop else {}),targets=[mv('fox',p,(0,ry,0))]+extra);C(t,'fox',n)
t=at('A fox slept');fx('f-in',t,1.7,5,(-1.05,0,.85),.0,STAND);fx('f-lie',t+1.8,1.5,0,FXP,.15,LIE+[HD_(0) if False else mv('head',(.45,.2,.03),(.1,-.2,-.04))]);fx('f-sleep',t+3.2,1.2,0,FXP,.15,SH)
t=at('And the stone went on');fx('f-wake',t-1.6,.8,0,FXP,.15,OP+[mv('head',(.4,.35,0),(0,0,.1))]);fx('f-off',t-.6,1.4,0,(-1.3,0,.9),pi-.1,STAND+[HU()]);fx('f-out',t+.8,2.2,6,(-3.8,0,1.2),pi-.1,[])
t=at('The fox came back');AC['f-back']=dict(dur=.05,targets=[mv('fox',(-3.6,0,1.),(0,0,0))]);C(t-3.4,'fox','f-back');fx('f-in-2',t-3.2,3.,7,(-1.05,0,.85),.0,STAND+OP);fx('f-lie-2',t+.4,2.4,0,FXP,.15,LIE+[mv('head',(.45,.2,.03),(.1,-.2,-.04))]);fx('f-sleep-2',t+3.,2.4,0,FXP,.15,SH)
# a deer, and somebody new
DE,DE2,DE3='#a87a52','#93683f','#e0cba6'
doe=[ball((.36,.2,.18),(0,.86,0),DE,seg=17),ball((.19,.2,.175),(.24,.88,0),DE,seg=13),ball((.28,.1,.13),(0,.74,0),DE3,seg=12),ball((.045,.08,.05),(-.37,.93,0),DE3,seg=8),cone(.075,.12,.42,(.4,1.13,0),DE,seg=11,rot=(0,0,-.55))]+[cone(.045,.022,.72,(x,.37,s*.09),DE2,seg=7) for x in(.25,-.25) for s in(-1,1)]+[ball((.03,.025,.03),(x+.01,.02,s*.09),INK,seg=6) for x in(.25,-.25) for s in(-1,1)]
doe+=[group('doe-head',(.54,1.36,0),[ball((.125,.1,.095),(0,0,0),DE,seg=14),cone(.035,.07,.17,(.14,-.045,0),DE,seg=10,rot=(0,0,-1.85)),ball((.028,.026,.03),(.225,-.07,0),INK,seg=7)]+[ball((.035,.095,.022),(-.05,.09,s*.12),DE2,seg=8,rot=(s*.95,0,.3)) for s in(-1,1)]+[ball((.018,.022,.015),(.055,.03,s*.082),INK,seg=7) for s in(-1,1)])]
faw=[ball((.24,.125,.15),(0,.13,0),'#b98a5e',seg=14),ball((.13,.11,.12),(.13,.14,.02),'#b98a5e',seg=11),ball((.17,.035,.05),(.05,.04,.15),DE2,seg=8),ball((.12,.03,.04),(.2,.03,.1),DE2,seg=8)]+[ball((.018,.012,.014),(math.sin(i*2.3)*.17,.235-.05*abs(math.sin(i*1.7)),.02+.075*math.cos(i*1.7)),DE3,seg=6) for i in range(11)]+[group('faw-head',(.26,.27,.04),[ball((.095,.08,.078),(0,0,0),'#b98a5e',seg=12),cone(.022,.05,.1,(.09,-.03,0),'#b98a5e',seg=8,rot=(0,0,-1.8)),ball((.02,.018,.02),(.142,-.042,0),INK,seg=6)]+[ball((.026,.08,.018),(-.035,.07,s*.09),DE2,seg=7,rot=(s*.95,0,.3)) for s in(-1,1)]+[ball((.016,.02,.013),(.04,.022,s*.066),INK,seg=6) for s in(-1,1)])]
T['deer']=dict(center=[1.15,.6,.3],glow=.9,revealOnInvite=True,idle=dict(type='breathe',amp=.004,speed=.9),touch=dict(type='nod',amp=.03,dur=1.2),parts=[group('doe',(1.5,0,-.55),doe,rot=(0,pi+.5,0),scale=(1.05,)*3),group('fawn',(1.12,0,.72),faw,rot=(0,pi+.25,0),scale=(1.15,)*3)])
AC['doe-bow']=dict(dur=2.2,targets=[mv('doe-head',(.585,1.3,.04),(0,-.35,-.5))]);C(at('A deer had her baby',1.4),'deer','doe-bow');AC['faw-up']=dict(dur=1.6,targets=[mv('faw-head',(.25,.31,.03),(0,.3,.35))]);C(at('A deer had her baby',3.),'deer','faw-up')
AC['deer-off']=dict(dur=3.6,hop=8,targets=[mv('doe',(4.2,0,-1.2),(0,.1,0)),mv('doe-head',(.54,1.36,0),(0,0,0)),mv('fawn',(3.8,.22,.2),(0,.1,0))]);AC['deer-gone']=dict(dur=.05,targets=[mv('doe',(7,0,-6),None,TINY),mv('fawn',(7,0,-6),None,TINY)]);t=at('Some mushrooms');C(t+3.,'deer','deer-off');C(t+7.,'deer','deer-gone')
# a meeting
def mush(i,x,z,h,c,tilt):return group(f'm-{i}',(x,0,z),[cone(.035*h,.05*h,.24*h,(0,.11*h,0),'#e6dcc6',seg=9),lathe([(.02,-.02),(.15,-.02),(.155,.01),(.12,.075),(.06,.11),(.01,.12)],(0,.24*h,0),c,seg=15,scale=[h,h,h])]+[ball((.02*h,.012*h,.02*h),(cos(a)*.085*h,.33*h,sin(a)*.085*h),'#f0e6d0',seg=6) for a in(.6,2.4,4.4)],rot=(0,0,tilt))
MS=[(.36,1.12,1.05,'#c2553f',-.05),(.78,1.3,.8,'#c97a4a',.1),(.6,1.62,.66,'#c2553f',.05),(.12,1.62,.75,'#c97a4a',-.08),(-.06,1.24,.6,'#c2553f',-.12)]
T['mushrooms']=dict(center=[.38,.2,1.4],glow=1.,revealOnInvite=True,crowd=[f'm-{i}' for i in range(5)],touch=dict(type='nod',amp=.05,dur=.9),parts=[mush(i,*q) for i,q in enumerate(MS)])
t=at('It went on for three')
for k,i in enumerate((0,3,1,4,2,0,3)):AC[f'mt-{i}']=dict(dur=.35,targets=[mv(f'm-{i}',None,(.22,0,MS[i][4]))]);AC[f'mb-{i}']=dict(dur=.6,targets=[mv(f'm-{i}',None,(0,0,MS[i][4]))]);C(t+.2+k*.85,'mushrooms',f'mt-{i}');C(t+.6+k*.85,'mushrooms',f'mb-{i}')
# her
WS=1.06;WST=.3*WS;W0=(3.4,WST,1.15);T['woman']=dict(center=[SIT[0],.95,SIT[2]],glow=1.,revealOnInvite=True,idle=dict(type='breathe',amp=.004,speed=.8),touch=dict(type='nod',amp=.03,dur=1.3),parts=[group('woman',W0,person('w','#cfcac4',True),rot=(0,-1.4,0),scale=(WS,)*3),group('stick',(W0[0]-.26,0,W0[2]+.1),[cone(.017,.02,.72,(0,.36,0),'#8a6547',seg=7),ball((.035,.04,.035),(0,.74,0),'#9a7350',seg=8)])])
def wk(n,t,d,hop,x,z,ry=-1.4,extra=()):AC[n]=dict(dur=d,hop=hop,targets=[mv('woman',(x,WST,z),(0,ry,0)),mv('stick',(x-.26,0,z+.12),(0,0,-.04))]+list(extra));C(t,'woman',n)
t=at('And then one evening');wk('w-1',t+.1,5.4,7,1.75,1.2,extra=arms('w',.1,-.35));wk('w-2',at('She was walking slowly'),5.,6,.5,1.08);wk('w-3',at('And she sat down on',-1.6),1.4,2,SIT[0],.98,-.1)
AC['w-sit']=dict(dur=2.,targets=[mv('woman',SIT,(0,.05,0)),mv('stick',(.62,0,.98),(-.42,0,.18))]+legs('w',-1.25,-1.25)+arms('w',-.35,-.35));C(at('And she sat down on',.1),'woman','w-sit')
AC['w-hand']=dict(dur=1.6,targets=[mv('w-arm-l',None,(.15,0,-.8)),HD('w',.35,-.55)]);C(at('And she sat down on',2.6),'woman','w-hand');AC['w-smile']=dict(dur=1.8,targets=[HD('w',.2,-.3,.08)]);C(at('There you are',-.2),'woman','w-smile');AC['w-far']=dict(dur=2.4,targets=[HD('w',-.05,.2)]);C(at("I've told people"),'woman','w-far');AC['w-feet']=dict(dur=1.4,targets=[HD('w',.4,0)]+legs('w',-1.5,-1.1));C(at('I had to do up',-.2),'woman','w-feet');AC['w-near']=dict(dur=2.6,targets=[HD('w',.25,-.4,.05)]+legs('w',-1.25,-1.25));C(at('You go as far as'),'woman','w-near')
AC['rest']=dict(dur=3.4,targets=[HD('w',.12,.1,.12),mv('woman',(SIT[0],SIT[1]-.012,SIT[2]-.02),(-.06,.05,0))]);AC['w-up']=dict(dur=3.,targets=[HD('w',-.38,.05)]);C(at('You can see the stars',.4),'woman','w-up');AC['w-shut']=dict(dur=3.,targets=[HD('w',.2,.08,.12),mv('w-awake',None,None,TINY),mv('w-shut',None,None,1)]);C(at('And the wood got quieter'),'woman','w-shut')
# the stars are in the gap
T['stars']=dict(center=[0,7.4,-14],glow=.8,revealOnInvite=True,idle=dict(type='shimmer',amp=.04,speed=.5),touch=dict(type='pulse'),parts=[sky_stars(R,(-2.6,2.6),(5.2,10.6),(-15.1,-14.2),58,.055,.5,1.7)])
# one of them let go of an acorn
AN=(-.32,TOPY+.075,.2);T['acorn']=dict(center=list(AN),glow=1.,revealOnInvite=True,keepsake=True,touch=dict(type='hop',amp=.05,dur=.8),parts=[group('acorn',(-.2,5.2,.1),[ball((.05,.065,.05),(0,0,0),'#b98a4c',seg=12),lathe([(.01,.05),(.045,.035),(.062,0),(.05,-.005),(.01,.0)],(0,.018,0),'#7d5f42',seg=13),cone(.006,.008,.035,(0,.08,0),'#6b4f38',seg=5)],scale=(1.25,)*3)])
t=at('One of them let go');AC['drop']=dict(dur=1.5,targets=[mv('acorn',(AN[0]+.06,AN[1],AN[2]),(0,0,4.))]);AC['bump']=dict(dur=.5,hop=1,targets=[mv('acorn',AN,(0,0,2*pi-1.1))]);AC['settle']=dict(dur=1.,targets=[mv('acorn',AN,(0,.3,2*pi-1.35))]);C(t+.5,'acorn','drop');C(t+2.02,'acorn','bump');C(t+2.55,'acorn','settle')
PLAY={no('In the middle of the wood'):dict(type='touch'),no('It was about as high'):dict(type='touch'),no('In the mornings'):dict(type='touch'),no('Then there was a bird'):dict(type='touch'),no('And the moss came'):dict(type='paint',size=.24,dabs=7),no('Some mushrooms'):dict(type='each',parts=[f'm-{i}' for i in range(5)],notes=[392,440,494,587,659])}
ALL=((.0,2.5,9.6),(0,3.2,-2.5),50);STN=((.05,1.5,4.3),(0,.62,0),44);CLOSE=((.0,1.35,2.5),(0,.66,.05),42);HER=((.35,1.25,3.1),(.08,.9,.2),42)
CAM=[K(0,0,*ALL),K(at('It was about as high',-1.2),6,*STN),K(at('And it was waiting'),9,(.2,1.3,3.7),(0,.6,0),44),K(at('In the mornings',-.8),5,*CLOSE),K(at('And the beetle said',-.4),5,(.2,1.05,1.75),(.1,.7,.2),42),K(at('Then there was a bird',-1.),4.5,(.05,1.55,3.1),(.02,.8,.1),44),K(at('And the moss came',-.8),5,(-.12,1.55,2.3),(-.18,.62,.05),44),K(at('Then it rained',-.8),6,(0,1.9,5.6),(0,1.35,0),46),
 K(at('There was a girl',-1.),4.6,(-.05,1.45,4.3),(.0,.85,.3),46),K(at("She'd been running",-.2),5,*HER),K(at('And then she went',-.6),4.5,(.15,1.55,4.9),(.1,.8,.2),46),K(at('And the stone thought about that all',1.),8,(0,2.0,6.),(0,1.3,-.5),46),K(at('A fox slept',-1.),5,(-.5,1.45,4.2),(-.55,.52,.3),44),K(at('A deer had',-1.),5,(.62,1.5,4.5),(.6,.72,.1),46),K(at('Some mushrooms',-1.2),5,(.35,1.25,3.9),(.33,.32,.9),44),
 K(at('And the stone went on',-.8),7,(0,1.9,5.6),(0,1.0,0),46),K(at('And then one evening',-1.),6,(.6,1.7,5.4),(.5,.85,.3),46),K(at('And she sat down on',-1.),6,(.2,1.45,4.4),(.12,.8,.3),44),K(at('And she said, oh.',-.8,1) if False else at('There you are',-1.6),6,*HER),K(at("I've told people"),10,(-.05,1.35,3.6),(.02,.85,.2),44),K(at('You go as far as',-.4),9,(.1,1.7,4.9),(.05,.85,.1),46),K(at('It was thinking.',-1.),10,*STN),
 K(at('They sat there',-1.),7,(0,1.9,5.8),(0,1.2,-.5),46),K(at('You can see the stars',-1.),8,(0,1.7,5.9),(0,4.2,-4.5),52),K(at('The fox came back',-1.6),7,(-.42,1.5,4.6),(-.45,.55,.3),44),K(at('And the wood got',-.6),9,(0,2.2,7.4),(0,2.4,-2.),48),K(at('One of them let go',-1.4),5,(-.05,1.5,3.4),(-.1,.95,.15),44),K(at("You've come far"),8,(-.02,1.4,3.9),(-.02,.78,.2),44),K(at("It isn't far, from"),20,*ALL)]
if __name__=='__main__':S.save(CAM,PLAY,[dict(parts=[box((9,9,.1),(0,7.6,-15.5),'#20254a',emissive=.25),sky_stars(R,(-14,14),(12,24),(-24,-20),70)]),dict(parts=bits,**{'with':'wood'})],at('And then one evening'),light=((-.3,.7,.7),'#dcc08a','#474458'),fog=('#191522',20.,46.))
