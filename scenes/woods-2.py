#!/usr/bin/env python3
"""The place for "The fox who carried the dark": a hill, with a river at the bottom. python3 scenes/woods-2.py
The times come from audio/the-fox-who-carried-the-dark.json, so if the voice changes, run this again."""
from parts import *
import os,random
S=Story('the-fox-who-carried-the-dark',os.path.dirname(os.path.abspath(__file__)));T,AC,C,at,end,no=S.T,S.A,S.C,S.at,S.end,S.no
R=random.Random(12);pi=math.pi;TINY=(.02,.02,.02)
HL=[dict(x=0,z=-9,r=9.5,h=4.6),dict(x=-7,z=-14,r=8,h=2.6),dict(x=8,z=-13,r=7,h=2.2)]
G=lambda x,z:height(HL,x,z);px=lambda z:math.sin(z*.62)*.9*(1-math.exp(-((z+9)/2.2)**2));on=lambda x,z,d=0:(x,G(x,z)+d,z)
# the hill, and the way down it
gd=dict(type='ground',size=[30,26],segments=[34,34],pos=[0,0,-6],hills=HL,color='#58764f',unlitColor='#1d202c')
def ribbon(z0,z1,w,c,n,lift=.03):
    o=[]
    for i in range(n):
        z=z0+(z1-z0)*i/(n-1);o.append(on(px(z),z,lift))
    return path(o,w,.05,c)
tuft=dict(type='copies',maxBatchTriangles=9000,template=[cone(.002,.028,.26,(0,.12,0),'#7a9a5c',seg=4,rot=(.12,0,.1)),cone(.002,.022,.2,(.05,.09,.02),'#8aa868',seg=4,rot=(-.1,0,-.25))],instances=[dict(pos=r3(on(x,z,-.02)),rot=[0,round(R.uniform(0,6),2),0]) for x,z in [(R.uniform(-4.5,4.5),R.uniform(-9.5,1.4)) for _ in range(230)] if abs(x-px(z))>.4])
T['hill']=dict(center=[0,3,-7],glow=.3,touch=dict(type='pulse'),parts=[gd,ribbon(-8.6,1.7,.42,'#a08a62',26),tuft])
def oak(x,z,h,n=''):
    y=G(x,z);o=[cone(.1*h,.2*h,1.5*h,(x,y+.7*h,z),'#6b5344',seg=9),cone(.04*h,.08*h,.7*h,(x+.25*h,y+1.35*h,z+.05),'#6b5344',seg=7,rot=(0,0,-.9))]
    for a,b,c,r in((0,2.05,0,.72),(-.55,1.75,.1,.55),(.58,1.8,.05,.55),(-.2,1.6,.4,.42),(.25,2.5,-.1,.5),(-.35,2.35,0,.48)):o.append(ball((r*h,r*h*.82,r*h*.9),(x+a*h,y+b*h,z+c*h),R.choice(['#7d8f4c','#8b8a45','#6f8a4e','#96803f']),seg=11))
    return o
OW=(-1.75,-4.7);trees=[];
for x,z,h in((OW[0],OW[1],1.),(1.9,-5.2,.95),(3.1,-3.6,.9),(-3.3,-3.4,.95),(-3.2,-6.6,.85),(3.2,-7.3,.85),(-1.9,-8.3,.7)):trees+=oak(x,z,h)
T['wood']=dict(center=[0,3.5,-5],glow=.35,touch=dict(type='pulse'),parts=trees)
# the ditch. It fills up from the bottom
dz=-2.5;dx=[-3.5+.34*i for i in range(9)];DM=on(dx[4],dz)
dt=[ball((.3,.1,.27),on(x,dz,-.0),'#4a4444',seg=11) for x in dx]+[ball((.24,.14,.13),on(x+.1,dz+.3,-.0),['#7f9a5e','#74905a'][i%2],seg=9) for i,x in enumerate(dx)]+[ball((.26,.16,.12),on(x,dz-.33,.0),['#6b8a55','#789660'][i%2],seg=9) for i,x in enumerate(dx)]+[cone(.004,.022,.34,on(x+.12,dz+.34,.24),'#93ad6c',seg=4,rot=(.15,0,.2*(-1)**i)) for i,x in enumerate(dx)]
T['ditch']=dict(center=list(DM),glow=1.,touch=dict(type='pulse'),parts=dt+[group('ditch-dark',(DM[0],DM[1]-.02,DM[2]),[ball((.32,.2,.3),(x-DM[0],G(x,dz)-DM[1],.02),'#262a55',seg=11) for x in dx],scale=(1,.02,.4))])
AC['fill']=dict(dur=2.6,targets=[mv('ditch-dark',None,None,(1,1,1))]);AC['drain']=dict(dur=2.,targets=[mv('ditch-dark',None,None,(1,.02,.4))])
# the hedge, and the shed
hz=-.45;hd=[ball((.36,.34,.3),on(-3.4+i*.36,hz+.05*math.sin(i*2),.3+.04*(i%2)),['#4f7548','#5a8250','#476b43'][i%3],seg=10) for i in range(8)]+[ball(.04,on(-3.2+i*.42,hz+.27,.35+.12*(i%3)),'#c4564a',seg=6) for i in range(7)]
sx,sz=2.15,-.9;sy=G(sx,sz)-.05;hd+=[box((1.25,1.0,.9),(sx,sy+.5,sz),'#8a6f58',rot=(0,-.25,0)),box((1.45,.07,.75),(sx-.0,sy+1.2,sz+.3),'#6f4a4a',rot=(.55,-.25,0)),box((1.45,.07,.75),(sx+.14,sy+1.2,sz-.3),'#64424a',rot=(-.55,-.25,0)),box((.42,.72,.05),(sx-.3,sy+.38,sz+.4),'#5f7f78',rot=(0,-.25,0)),box((.3,.26,.05),(sx+.2,sy+.62,sz+.53),'#c9b88a',rot=(0,-.25,0)),box((.05,.9,.04),(sx-.72,sy+.42,sz+.52),'#a5845c',rot=(0,0,.22)),box((.18,.16,.03),(sx-.81,sy+.03,sz+.53),'#8d9a9c',rot=(0,0,.22))]
T['hedge']=dict(center=[-.4,1.,-.5],glow=.6,touch=dict(type='pulse'),parts=hd+[group('hedge-dark',(-2.1,G(-2.1,hz)+.05,hz+.22),[ball((1.35,.16,.2),(0,0,0),'#262a52',seg=14)],scale=(1,.02,1)),group('shed-dark',(sx+.95,sy+.02,sz+.15),[ball((.42,.5,.4),(0,.1,0),'#262a52',seg=12)],scale=(1,.02,1))])
AC['fill-hedge']=dict(dur=2.6,targets=[mv('hedge-dark',None,None,(1,1,1)),mv('shed-dark',None,None,(1,1,1))]);AC['empty-hedge']=dict(dur=2.,targets=[mv('hedge-dark',None,None,(1,.02,1)),mv('shed-dark',None,None,(1,.02,1))])
# the river. It hangs on to the light
RZ=2.35;rv=[(x,.42+.0*x,RZ+.28*math.sin(x*.7)) for x in [-6+.6*i for i in range(21)]];rvp=[path(rv,1.35,.06,'#4a6f8f')]+[path([(a,.47,b+d) for a,b in[(x,RZ+.28*math.sin(x*.7)) for x in [x0+.2*k for k in range(5)]]],.035,.014,'#7fa3b8') for x0,d in((-3.4,.3),(-1.9,-.25),(-.6,.12),(.9,-.3),(2.1,.25),(3.,-.05),(-2.8,-.1),(.2,.42))]
rvp+=[ball((.16,.09,.13),(x,.46,RZ+.28*math.sin(x*.7)+d),c,seg=9) for x,d,c in((-1.5,.72,'#8b8890'),(-1.1,.8,'#7a7780'),(1.4,.74,'#8b8890'),(.5,-.72,'#7a7780'),(2.2,.7,'#918d95'))]
gleam=[path([(a,.485,b+d) for a,b in[(x,RZ+.28*math.sin(x*.7)) for x in [x0+.16*k for k in range(n)]]],.05,.012,c,emissive=.6) for x0,d,n,c in((-.9,0,8,'#f0c27a'),(-.6,.18,6,'#eab070'),(-.3,-.17,5,'#f0c27a'),(-1.4,.32,5,'#e09a72'),(.5,.36,4,'#e09a72'),(.4,-.36,4,'#d98f7a'))]
T['river']=dict(center=[0,.5,RZ],glow=.8,idle=dict(type='shimmer',amp=.03,speed=.6),touch=dict(type='pulse'),parts=rvp+[group('gleam',(0,.48,RZ),[dict(q,points=[[a,b-.48,c-RZ] for a,b,c in q['points']]) for q in gleam])])
AC['let-go']=dict(dur=4.5,targets=[mv('gleam',None,None,(.02,1,.5))]);AC['hang-on']=dict(dur=1.5,targets=[mv('gleam',None,None,(1.35,1,1.1))]);AC['light-back']=dict(dur=2.,targets=[mv('gleam',None,None,(1,1,1))])
# the sky, in layers. Each one comes up in front of the last
def rise(name,cols,h,z,e,top=0,b=1.2):
    n=len(cols);return group(name,(0,b+top,z),[box((46,h/n+.02,.05),(0,h*(i+.5)/n-top,0),c,emissive=e) for i,c in enumerate(cols)],scale=(1,.02,1))
def mix(a,b,f):
    p=lambda h:[int(h[i:i+2],16) for i in(1,3,5)]
    return '#%02x%02x%02x'%tuple(round(x+(y-x)*f) for x,y in zip(p(a),p(b)))
def grad(stops,n):
    o=[]
    for i in range(n):
        f=i/(n-1)*(len(stops)-1);k=min(int(f),len(stops)-2);o.append(mix(stops[k],stops[k+1],f-k))
    return o
SUN=(1.7,5.6,-25.)
sun=group('sun',(1.7,8.6,-25),[ball((1.5,1.5,.3),(0,0,0),'#e8b468',seg=26,emissive=.75)])
T['dusk']=dict(center=[0,7,-24],glow=.35,idle=dict(type='glow',amp=.02,speed=.4),touch=dict(type='pulse'),parts=[rise('dark',grad(['#6a5468','#4f466a','#383a62','#262a4c','#1b1c34','#15121c'],44),17,-27,.55),sun])
AC['dark-comes']=dict(dur=7.,targets=[mv('dark',None,None,(1,1,1)),mv('sun',SUN)]);AC['dark-goes']=dict(dur=6.,targets=[mv('dark',None,None,(1,.35,1)),mv('sun',(1.7,7.4,-25))]);AC['sun-low']=dict(dur=9.,targets=[mv('sun',(1.7,6.3,-25))])
T['sky']=dict(litWith='dusk',dimTo=.6,center=[0,7,-24],glow=.3,touch=dict(type='pulse'),parts=[rise('orange',grad(['#d08a48','#c07848','#93604f','#5f4a58','#37304a','#1f1b30','#15121c'],44),15,-26.4,.5),rise('pink',grad(['#c07a6c','#b56e78','#9a6078','#7a5562','#66504f'],24),7.2,-26.,.5,0,5.),rise('blue',grad(['#46639a','#38518a','#2c4078','#222f5e','#1a2144','#15162a','#15121c'],44),20,-24.4,.5,20)])
for n,d,t in(('orange',6.,at('And the sky went orange')),('pink',6.,at('And it went pink')),('blue',8.,at('And then it went that blue'))):AC[n+'-up']=dict(dur=d,targets=[mv(n,None,None,(1,1,1))]);C(t,'sky',n+'-up')
AC['sun-down']=dict(dur=9.,targets=[mv('sun',(1.7,1.2,-25))]);C(at('And the sky went orange'),'dusk','sun-down')
# him
FU,FU2,CR,DK='#c9703a','#b05f33','#e8dcc4','#4a332c'
def shutter(n,s):return [group(n+'-'+q,(s*.0,0,0),[],scale=(1,1,1)) for q in()]
hd_=[ball((.15,.13,.14),(0,0,0),FU,seg=16),cone(.02,.1,.2,(.17,-.035,0),FU,seg=12,rot=(0,0,-1.62)),ball((.1,.05,.09),(.1,-.075,0),CR,seg=11),ball((.028,.026,.028),(.272,-.028,0),INK,seg=8),ball((.09,.075,.05),(.0,-.045,.105),CR,seg=9),ball((.09,.075,.05),(.0,-.045,-.105),CR,seg=9)]
for s in(-1,1):hd_+=[cone(.006,.065,.19,(-.045,.165,s*.085),FU2,seg=5,rot=(s*.18,0,.12)),cone(.004,.04,.12,(-.02,.155,s*.09),DK,seg=5,rot=(s*.18,0,.12))]
hd_+=[group('awake',(0,0,0),[ball((.02,.026,.018),(.112,.03,s*.088),INK,seg=8) for s in(-1,1)]+[ball(.006,(.124,.042,s*.098),'#f2ead8',seg=5) for s in(-1,1)]),group('asleep',(0,0,0),[path([(.085,.03,s*.108),(.108,.018,s*.103),(.134,.024,s*.088)],.011,.009,DK) for s in(-1,1)],scale=TINY)]
tail_=[ball((.075+.05*math.sin(min(1,i/6)*pi*.72),)*3,(-.085*i,.012*i*i*.25,0),mix(FU,FU2,i/8) if i<6 else CR,seg=10) for i in range(7)]+[ball(.075,(-.6,.6*.25-.04,0),CR,seg=9),ball(.045,(-.665,.17-.04,0),CR,seg=8)]
leg=lambda n,x,z:group(n,(x,.3,z),[cone(.045,.03,.3,(0,-.15,0),FU2 if x<0 else FU,seg=8),cone(.032,.03,.12,(0,-.25,0),DK,seg=8),ball((.045,.025,.035),(.02,-.3,0),DK,seg=8)])
fox=[group('body',(0,.42,0),[ball((.33,.155,.15),(0,0,0),FU,seg=18),ball((.17,.165,.155),(.2,.02,0),FU,seg=14),ball((.1,.12,.11),(.3,-.02,0),CR,seg=11),ball((.17,.15,.155),(-.2,.0,0),FU2,seg=13)]),group('head',(.38,.62,0),hd_),group('tail',(-.34,.46,0),tail_,rot=(0,0,.35)),leg('la',.22,.08),leg('lb',.24,-.08),leg('lc',-.2,.08),leg('ld',-.22,-.08)]
FS=1.15;TOP=on(.0,-8.7,.0);F0=on(px(-7.4),-7.4,.02)
T['fox']=dict(center=list(F0),glow=1.,idle=dict(type='breathe',amp=.008,speed=1.),touch=dict(type='nod',amp=.04,dur=1.),parts=[group('fox',F0,fox,rot=(0,-.35,0),scale=(FS,)*3)])
STAND=[mv('body',(0,.42,0),(0,0,0)),mv('tail',(-.34,.46,0),(0,0,.35)),mv('la',(.22,.3,.08),(0,0,0),1),mv('lb',(.24,.3,-.08),(0,0,0),1),mv('lc',(-.2,.3,.08),(0,0,0),1),mv('ld',(-.22,.3,-.08),(0,0,0),1)]
HU=lambda x=0,y=0,z=0:mv('head',(.38,.62,0),(x,y,z))
SITP=[mv('body',(-.03,.36,0),(0,0,.75)),mv('tail',(-.3,.12,0),(0,.9,.1)),mv('la',(.16,.3,.08),(0,0,0),1),mv('lb',(.18,.3,-.08),(0,0,0),1),mv('lc',(-.12,.12,.13),(0,0,1.2),(.9,.8,1)),mv('ld',(-.12,.12,-.13),(0,0,1.2),(.9,.8,1))]
HS=lambda x=0,y=0,z=0:mv('head',(.24,.74,0),(x,y,z))
LIE=[mv('body',(0,.17,0),(0,0,0),(1.08,.95,1.1)),mv('la',(.36,.09,.1),(0,-.1,1.45),(1,.9,1)),mv('lb',(.38,.09,-.06),(0,.1,1.45),(1,.9,1)),mv('lc',(-.18,.1,.16),(0,0,1.3),(1,.7,1)),mv('ld',(-.2,.1,-.14),(0,0,1.3),(1,.7,1)),mv('tail',(-.34,.12,.12),(0,2.62,.02))]
HD=lambda x=0,y=0,z=0:mv('head',(.45,.2,.03),(x,y,z))
SH=[mv('awake',None,None,TINY),mv('asleep',None,None,1)];OP=[mv('awake',None,None,1),mv('asleep',None,None,TINY)]
def fx(p,ry,rz=0):return mv('fox',p,(0,ry,rz))
# down he comes, a bit at a time
zs=[-7.4,-6.,-4.6,-3.2,-1.8,-.4,.9];RUN=.62
AC['run']=dict(dur=RUN,hop=2,targets=[fx(on(px(zs[1]),zs[1],.02),-1.2),mv('tail',(-.34,.46,0),(0,0,-.1)),HU(0,0,-.1)])
t0=at('And he')
for i in range(2,7):
    a,b=zs[i-1],zs[i];AC[f'run-{i}']=dict(dur=RUN,hop=2,targets=[fx(on(px(b),b,.02),math.atan2(-(b-a),px(b)-px(a)))]);C(at("And he'd run")+RUN*(i-1),'fox',f'run-{i}')
AC['look-back']=dict(dur=1.4,targets=[fx(on(px(zs[6])+.0,zs[6],.02),-.5),HU(0,1.5,.2),mv('tail',(-.34,.46,0),(0,0,.35))]);C(at('And when he looked behind',.2),'fox','look-back');C(at('And when he looked behind',.8),'dusk','dark-comes')
def trot(name,x,z,ry,t,d=2.2,hop=5,extra=()):AC[name]=dict(dur=d,hop=hop,targets=[fx(on(x,z,.02),ry),HU()]+list(extra));C(t,'fox',name)
trot('to-ditch',-.85,-2.05,pi+.2,at('He had to do the oak',-.2));C(at("You can't miss",.6),'ditch','fill');trot('to-hedge',-.55,-.05,pi+.25,at('He had to do under',-1.4),2.4);C(at('He had to do under',1.),'hedge','fill-hedge');trot('to-river',-.05,1.35,-1.2,at('And he had to do the river',-1.2),2.)
trot('stay-up',-.1,.9,-.35,at('And then he had to stay up',-.5),1.8,3);AC['droop']=dict(dur=3.,targets=[HU(0,.35,-.35),mv('tail',(-.34,.44,0),(0,0,.75))]);C(at('And he never told',.6),'fox','droop')
AC['chin-up']=dict(dur=.7,targets=[HU(0,-.2,.32)]);C(at("He said, I'm fine"),'fox','chin-up');AC['droop-2']=dict(dur=2.5,targets=[HU(0,.5,-.3)]);C(at("He said, I'm fine",1.8),'fox','droop-2');AC['to-hog']=dict(dur=1.4,targets=[HU(0,.5,-.45)]);C(at("He said, I can't"),'fox','to-hog')
# and the evening he sat down
h0=at('And then one evening',-1.6);AC['up-the-hill']=dict(dur=.1,targets=[fx(on(px(-6.6),-6.6,.02),1.25)]+STAND+[HU()]);C(h0,'fox','up-the-hill')
for thing,do in(('ditch','drain'),('hedge','empty-hedge'),('river','light-back'),('dusk','dark-goes')):C(h0,thing,do)
FT=on(-.05,-8.35,.0);AC['to-the-top']=dict(dur=2.6,hop=6,targets=[fx(FT,.9)]);C(h0+.2,'fox','to-the-top');AC['sit']=dict(dur=1.4,targets=[fx(FT,-.45)]+SITP+[HS(0,0,0)]);C(at('And then one evening',2.2),'fox','sit')
AC['look-at-acorn']=dict(dur=1.4,targets=[HS(0,-.35,-.5)]);C(at('He found an acorn',.4),'fox','look-at-acorn');AC['look-out']=dict(dur=2.4,targets=[HS(0,.3,.05)]);C(at('And the sun was very low',.3),'fox','look-out');C(at('He found an acorn'),'dusk','sun-low')
AC['lie-down']=dict(dur=2.6,targets=LIE+[HD(0,-.1,-.02)]);AC['sleep']=dict(dur=2.4,targets=SH+[HD(.12,-.25,-.06)]);AC['wake-a-bit']=dict(dur=1.4,targets=OP+[HD(0,-.1,.12)]);AC['sky-look']=dict(dur=4.,targets=[HD(0,.25,.3)]);C(at('And it was dark',-.0),'fox','sky-look');AC['oh']=dict(dur=3.,targets=[HD(0,-.2,.1)]);C(at('What came was'),'fox','oh')
C(at('And the ditch filled'),'ditch','fill');C(at('And it got dark under'),'hedge','fill-hedge');C(at('And the river hung'),'river','hang-on');C(at('And the river hung',4.2),'river','let-go')
# the owl
OY=G(*OW)+1.62;ow=[ball((.17,.23,.16),(0,.2,0),'#8f7355',seg=15),ball((.11,.15,.06),(0,.16,.125),'#d8c6a0',seg=11)]+[ball((.05,.13,.1),(s*.15,.18,0),'#7a6046',seg=9,rot=(0,0,s*.12)) for s in(-1,1)]+[path([(s*.05-.03,-.02,.06),(s*.05+.03,-.02,.08)],.02,.02,'#d9a24a') for s in(-1,1)]
ow+=[group('owl-head',(0,.42,0),[ball((.165,.14,.15),(0,0,0),'#8f7355',seg=15)]+[q for s in(-1,1) for q in(ball((.075,.075,.03),(s*.066,.005,.125),'#e4d6b4',seg=12),cone(.005,.04,.1,(s*.11,.14,0),'#7a6046',seg=6,rot=(0,0,-s*.35)))]+[cone(.004,.02,.055,(0,-.035,.165),'#d9a24a',seg=6,rot=(2.6,0,0)),group('o-awake',(0,.005,.155),[ball((.03,.03,.014),(s*.066,0,0),INK,seg=9) for s in(-1,1)])])]
T['owl']=dict(center=[OW[0]+.55,OY+.3,OW[1]+.5],glow=1.,touch=dict(type='nod',amp=.05,dur=1.),parts=[path([(OW[0]+.05,OY-.1,OW[1]+.1),(OW[0]+.55,OY-.02,OW[1]+.5),(OW[0]+.95,OY+.08,OW[1]+.62)],.07,.07,'#6b5344'),group('owl',(OW[0]+.55,OY,OW[1]+.5),ow,rot=(0,.35,0))])
AC['owl-look']=dict(dur=1.2,targets=[mv('owl-head',(0,.42,0),(.35,.2,0))]);C(at('The owl said',-.2),'owl','owl-look');AC['owl-up']=dict(dur=2.4,targets=[mv('owl',(OW[0]+.55,OY,OW[1]+.5),(0,2.3,0)),mv('owl-head',(0,.42,0),(-.1,.25,.15))]);C(at('And the owl looked down',-.3),'owl','owl-up')
# the hedgehog
def spines():
    o=[]
    for j in range(5):
        th=.18+j*.3
        for i in range(3+j*3):
            a=i/(3+j*3)*2*pi+j;v=(math.sin(th)*math.cos(a),math.cos(th),math.sin(th)*math.sin(a));o.append(cone(.002,.028,.11,(-.03+v[0]*.21,.12+v[1]*.155,v[2]*.17),['#6b5340','#7d6149','#5c4636'][(i+j)%3],seg=4,rot=(math.asin(max(-1,min(1,v[2]))),0,-math.atan2(v[0],max(.05,v[1])))))
    return o
hg=[ball((.2,.15,.165),(-.03,.12,0),'#5c4636',seg=14),group('hog-head',(.15,.1,0),[ball((.1,.08,.09),(0,0,0),'#c9a883',seg=12),cone(.012,.055,.12,(.09,-.01,0),'#c9a883',seg=9,rot=(0,0,-1.65)),ball(.022,(.155,-.012,0),INK,seg=7),group('hog-awake',(0,0,0),[ball((.013,.016,.011),(.06,.03,s*.062),INK,seg=6) for s in(-1,1)])])]+[ball((.03,.018,.025),(x,.015,s*.09),'#a5835f',seg=6) for x in(-.1,.09) for s in(-1,1)]+spines()
H0=on(.75,1.15,.01);T['hedgehog']=dict(center=[H0[0],H0[1]+.15,H0[2]],glow=1.,touch=dict(type='hop',amp=.03,dur=.8),parts=[group('hog',H0,hg,rot=(0,pi+.15,0),scale=(1.15,)*3)])
AC['hog-looks']=dict(dur=1.6,targets=[mv('hog-head',(.15,.12,0),(0,0,.35))]);C(at('And the hedgehog looked'),'hedgehog','hog-looks')
HE=(FT[0]+1.12,0,-7.95);HE=on(HE[0],HE[2],.0);AC['hog-hill']=dict(dur=.1,targets=[mv('hog',on(px(-3.6)+.1,-3.6,.01),(0,1.3,0)),mv('hog-head',(.15,.1,0),(0,0,.1))]);C(at('And the owl looked down',1.),'hedgehog','hog-hill')
g1=on(.55,-6.2,.01);AC['plod']=dict(dur=4.4,hop=15,targets=[mv('hog',g1,(0,1.35,0))]);C(at('And the hedgehog came',.1),'hedgehog','plod');AC['plod-2']=dict(dur=3.4,hop=11,targets=[mv('hog',HE,(0,2.2,0))]);C(at('And the hedgehog came',4.5),'hedgehog','plod-2')
AC['hog-down']=dict(dur=2.4,targets=[mv('hog',(HE[0],HE[1]-.03,HE[2]),(0,-.3,0),(1.2,1.0,1.2)),mv('hog-head',(.13,.07,0),(0,0,-.1)),mv('hog-awake',None,None,TINY)]);C(at('And it lay down next',3.2),'hedgehog','hog-down')
# an acorn, a lantern, and the stars
AN=(FT[0]+.42,G(FT[0]+.42,FT[2]+.42)+.06,FT[2]+.42);T['acorn']=dict(center=list(AN),glow=1.,touch=dict(type='hop',amp=.06,dur=.8),parts=[ball((.05,.065,.05),AN,'#b98a4c',seg=11),lathe([(.01,.05),(.045,.035),(.062,0),(.05,-.005),(.01,.0)],(AN[0],AN[1]+.018,AN[2]),'#7d5f42',seg=12),cone(.006,.008,.035,(AN[0],AN[1]+.08,AN[2]),'#6b4f38',seg=5)])
T['stars']=dict(center=[0,9,-23],glow=.8,idle=dict(type='shimmer',amp=.05,speed=.5),touch=dict(type='pulse'),revealOnInvite=True,parts=[group(f'st-{k}',(0,0,0),[sky_stars(R,(-10,10),(5.,18),(-24,-23.4),24,.05,.7,1.6)],scale=(1,1,1) if k==0 else TINY) for k in range(4)])
for k in range(1,4):AC[f'st-{k}']=dict(dur=1.4,targets=[mv(f'st-{k}',None,None,1)]);C(at('And the stars came out',.9*k),'stars',f'st-{k}')
LT=on(-.95,-7.75,.0);T['tin-lantern']=dict(center=[LT[0],LT[1]+.25,LT[2]],revealOnInvite=True,keepsake=True,touch=dict(type='sway',amp=.04,dur=1.2),parts=[lantern('lamp',LT,rot=(0,.3,.04),scale=.95)])
PLAY={no('There was a fox'):dict(type='touch'),no('He had to do under'):dict(type='touch'),no('And he had to do the river'):dict(type='paint',size=.8,dabs=7),no('He found an acorn'):dict(type='touch')}
def near(p,d,h=.6,up=.35,x=0,fov=42):return ((p[0]+x,p[1]+h+up,p[2]+d),(p[0],p[1]+up,p[2]),fov)
ALL=((.0,5.2,14.5),(0,3.6,-5),48);BED=((FT[0]+.42,FT[1]+.8,FT[2]+4.3),(FT[0]+.42,FT[1]+.5,FT[2]),43);SKYV=((FT[0]+.25,FT[1]+.9,FT[2]+5.6),(FT[0]+.25,FT[1]+2.0,FT[2]-4),50)
LOW=((.1,2.2,6.6),(.1,1.0,.6),44)
CAM=[K(0,0,*ALL),K(at('Nobody had given it',-1.),6,*near(F0,4.2,.7,.4)),K(at('Every evening',-1.),6,(.4,6.4,2.5),(.5,5.6,-12),50),K(at("He'd worked it out",-.6),5,(0,5.4,9.5),(0,3.9,-7),46),K(at("And he'd run",-.8),3.2,(0,4.6,8.),(0,2.7,-4),48),K(at('And when he looked behind',-.2),5,(0,2.3,6.6),(0,3.1,-4),50),
 K(at('He had to do the oak',-1.),4.5,(-1.5,3.7,3.0),(-1.5,2.3,-2.7),48),K(at('He had to do under',-1.4),4.5,(-.1,2.9,6.2),(-.1,1.1,-.5),50),K(at('And he had to do the river',-1.2),4.5,(0,3.6,7.4),(0,.7,1.6),46),K(at('And then he had to stay up',.2),6,*LOW),K(at('And he never told',-.2),6,(.15,1.8,5.),(-.0,1.05,.9),44),
 K(at('The owl said',-1.2),4.4,(OW[0]+1.1,OY+.35,OW[1]+3.6),(OW[0]+.6,OY+.3,OW[1]+.4),42),K(at("He said, I'm fine",-.6),3.4,(.15,1.8,5.),(-.0,1.05,.9),44),K(at('The hedgehog said',-1.),3.6,(.45,1.55,4.0),(.35,.85,1.05),44),K(h0-.8,3.2,(.1,G(0,-7)+1.6,-2.6),(0,G(0,-8)+.5,-8.2),46),K(at('He found an acorn',-.8),4,(FT[0]+.35,FT[1]+.85,FT[2]+3.),(FT[0]+.2,FT[1]+.45,FT[2]),42),
 K(at('And the sun was very low'),6,*SKYV),K(at('And he put his chin',-1.),5,*BED),K(at('And the sky went orange',-1.),7,*SKYV),K(at('And the ditch filled',-1.),6,(-1.5,3.7,3.0),(-1.5,2.4,-2.7),48),K(at('And it got dark under',-.8),5.5,(-.1,2.9,6.2),(-.1,1.1,-.5),50),K(at('And the river hung',-.8),6,(0,3.6,7.4),(0,.7,1.6),46),K(at('And the stars came out',-1.),8,(0,4.4,12.5),(0,6.,-8),50),
 K(at('And the owl looked down',-1.2),5,(OW[0]+1.2,OY+.45,OW[1]+3.8),(OW[0]+.6,OY+.25,OW[1]+.4),42),K(at('And the hedgehog came',-.8),6,(.3,G(0,-5)+1.35,-1.4),(.3,G(0,-6.6)+.55,-7),44),K(at('And it lay down next'),6,*BED),K(at('And in the very middle',-.5),6,(FT[0]+.55,FT[1]+.55,FT[2]+2.3),(FT[0]+.45,FT[1]+.32,FT[2]),40),K(at('And it was dark',.2),9,*SKYV),K(at("And it didn't come",-.4),8,*BED),
 K(at('He could have got up',-1.),10,(0,G(0,-6)+2.2,1.2),(0,5.6,-9),50),K(at('There was a little tin',-1.2),6,(LT[0]+.35,LT[1]+.7,LT[2]+2.6),(LT[0]+.1,LT[1]+.3,LT[2]),42),K(at('So he put his chin',-1.2),6,*BED),K(at('You can put it down',-.5),24,*ALL)]
if __name__=='__main__':S.save(CAM,PLAY,[],at('And he put his chin'),fog=('#191522',34.,70.),light=((-.3,.6,.7),'#d8ba82','#454258'))
