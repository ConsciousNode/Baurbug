#!/usr/bin/env python3
"""The place for "The bear looks out": half a hill, with a bear in it. python3 scenes/snow-2.py
The times come from audio/the-bear-looks-out.json, so if the voice changes, run this again."""
from parts import *
import os,random
S=Story('the-bear-looks-out',os.path.dirname(os.path.abspath(__file__)));T,AC,C,at,end,no=S.T,S.A,S.C,S.at,S.end,S.no
R=random.Random(8);cos,sin=math.cos,math.sin
SN,SN2='#a3accb','#8f9abc';EA=['#5f4a40','#69523f','#574339']
HL=[dict(x=0,z=0,r=12,h=5.5),dict(x=-13,z=-24,r=10,h=4.6),dict(x=13,z=-27,r=10,h=5.2),dict(x=1,z=-40,r=13,h=5.8)];BASE=-3.5
gy=lambda x,z:BASE+height(HL,x,z)
bump=lambda x:.2*math.exp(-((x-.1)/1.0)**2)                    # where the snow's a slightly different shape
top=lambda x:gy(x,0)+bump(x)
ground=dict(type='ground',size=[60,60],segments=[40,40],pos=[0,BASE,-29.9],hills=[dict(h) for h in HL],color=SN,unlitColor='#1d202c')
DX,DY,RX,RY=0,.92,1.18,.74;HX=.62;HW=.24;ZF=.7
earth=[]
for i in range(38):
    x=-3.7+.2*i;t=top(x);q=1-((x-DX)/RX)**2;h=RY*math.sqrt(q) if q>0 else 0;c=lambda k:EA[(i*7+k)%3]
    if h>.05:earth.append(box((.205,(DY-h)+4.2,1.0),(x,((DY-h)-4.2)/2,ZF-.5),c(0)))
    if abs(x-HX)>HW or h<=.05:
        lo=DY+h if h>.05 else -4.2;earth.append(box((.205,t-lo,1.0),(x,(t+lo)/2,ZF-.5),c(1)))
earth+=[ball((R.uniform(.05,.12),R.uniform(.04,.08),.04),(x,y,ZF+.0),R.choice(['#857468','#77675e','#93857a']),seg=7) for x,y in [(R.uniform(-3,3),R.uniform(-2.6,1.5)) for _ in range(46)] if ((x-DX)/(RX+.14))**2+((y-DY)/(RY+.14))**2>1 and y<top(x)-.3 and abs(x-HX)>.34]
earth+=[path([(x,y,ZF+.01),(x+a*.25,y-.22,ZF+.02),(x+a*.3,y-.5,ZF+.01)],.03,.02,'#8a7258') for x,y,a in((-1.6,1.45,1),(1.55,1.4,-1),(-2.4,1.0,1),(2.3,1.0,1),(1.25,.0,-1))]
caps=[ball((.3,.13,.62),(-3.7+.25*i,top(-3.7+.25*i)-.0,ZF-.42),[SN,SN2][i%2] if i%5==0 else SN,seg=11) for i in range(31) if abs(-3.7+.25*i-HX)>.3]
den=[ball((RX+.14,RY+.14,.1),(DX,DY,ZF-1.02),'#3f312d',seg=24),box((2*HW+.06,.62,.08),(HX,top(HX)-.44,ZF-1.02),'#46372f')]
lid=[ball((RX+.65,RY+.55,.42),(DX,DY-.12,ZF+.12),SN,seg=26),ball((1.1,.5,.4),(-1.5,.2,ZF+.15),SN2,seg=16),ball((1.2,.55,.4),(1.5,.15,ZF+.12),SN2,seg=16),ball((.46,.5,.2),(HX,1.5,ZF+.06),SN,seg=16)]
T['hill']=dict(center=[0,1.6,ZF],glow=.45,touch=dict(type='pulse'),parts=[ground]+caps+[group('drift',(0,0,0),lid)])
T['den']=dict(center=[DX,DY,ZF],glow=.6,touch=dict(type='pulse'),parts=earth+den)
AC['open-den']=dict(dur=4.,targets=[],also=dict(hill=[mv('drift',(0,-3.4,.7),(.5,0,0))]));AC['cover-up']=dict(dur=12.,targets=[mv('drift',(0,0,0),(0,0,0))])
# one small hole, about as big as a cup
TY=top(HX);HO=(HX,TY,ZF-.42)
def rim(r,n,s,c):return [ball((s,s*.62,s),(cos(a)*r,.02,sin(a)*r),c,seg=8) for a in [k*2*pi/n for k in range(n)]]
T['hole']=dict(center=list(HO),glow=1.,touch=dict(type='pulse'),parts=[group('plug',(HO[0],HO[1]+.0,HO[2]),rim(.17,9,.12,SN)+[ball((.105,.02,.105),(0,.04,0),'#3a3a56',seg=14)]+rim(.29,11,.11,SN2)),group('flump',(HO[0],HO[1]-.05,HO[2]),[ball((.15,.1,.13),(a,b,c_),SN,seg=9) for a,b,c_ in((-.42,.08,.1),(.45,.06,.05),(-.3,.05,-.3),(.32,.08,-.28),(.62,.0,.2),(-.6,.0,-.05))],scale=TINY)])
AC['open']=dict(dur=.9,targets=[mv('plug',(HO[0]+.1,HO[1]+.35,HO[2]),(0,0,-.7),TINY),mv('flump',None,None,1)]);AC['flump-down']=dict(dur=.5,targets=[mv('flump',(HO[0],HO[1]-.12,HO[2]))]);C(at('And the snow went',1.),'hole','flump-down')
AC['close']=dict(dur=7.,targets=[mv('plug',HO,(0,0,0),(1.05,1.05,1.05)),mv('flump',(HO[0],HO[1]-.2,HO[2]),None,TINY)])
puff=lambda n:group(n,(HO[0],HO[1]+.02,HO[2]),[ball((.07,.06,.06),(0,0,0),'#dfe3ee',seg=10,emissive=.4),ball((.05,.045,.045),(.06,.04,.01),'#dfe3ee',seg=8,emissive=.4),ball((.045,.04,.04),(-.055,.045,0),'#dfe3ee',seg=8,emissive=.4)],scale=TINY)
T['breath']=dict(center=[HO[0],HO[1]+.3,HO[2]],glow=1.,touch=dict(type='sway',amp=.03,dur=1.6),parts=[puff('puff-a'),puff('puff-b')])
for n in'ab':
    AC[f'p-{n}-0']=dict(dur=.02,targets=[mv(f'puff-{n}',(HO[0],HO[1]+.02,HO[2]),None,TINY)]);AC[f'p-{n}-1']=dict(dur=1.7,targets=[mv(f'puff-{n}',(HO[0]+.04,HO[1]+.42,HO[2]),None,(1.7,1.7,1.7))]);AC[f'p-{n}-2']=dict(dur=1.6,targets=[mv(f'puff-{n}',(HO[0]+.14,HO[1]+.85,HO[2]),None,TINY)])
def out_(t):C(t-.05,'breath','p-a-0');C(t,'breath','p-a-1');C(t+1.7,'breath','p-a-2');C(t+.35,'breath','p-b-0');C(t+.4,'breath','p-b-1');C(t+2.1,'breath','p-b-2')
out_(at('And every now and again',1.6))
for k in range(3):out_(at('And out.',.1,k))
t=at("It's not a bad place",1.)
while t<at('And then, one day')-5:out_(t);t+=5.4
t=at('And it started to snow',2.)
while t<at('And down in the valley'):out_(t);t+=6.4
# him
BR,BR2,BR3='#8a5f42','#74503a','#c79f78'
BH=(.56,.0,.3);def_hd=[ball((.3,.265,.27),(0,0,0),BR,seg=20),ball((.15,.12,.13),(0,-.075,.22),BR3,seg=15),ball((.062,.048,.045),(0,-.025,.34),INK,seg=10),path([(-.06,-.125,.315),(0,-.145,.335),(.06,-.125,.315)],.014,.012,'#4a332c')]
for s in(-1,1):def_hd+=[ball((.1,.1,.055),(s*.205,.2,-.03),BR2,seg=12),ball((.06,.06,.035),(s*.205,.195,.012),BR3,seg=9)]
def_hd+=[group('awake',(0,.045,.225),[ball((.03,.036,.022),(s*.115,0,0),INK,seg=9) for s in(-1,1)]+[ball(.009,(s*.115+.01,.014,.02),'#f2ead8',seg=5) for s in(-1,1)],scale=TINY),group('asleep',(0,.035,.235),[path([(s*.115-.04,.012,-.006),(s*.115,-.006,.004),(s*.115+.04,.012,-.012)],.014,.012,'#3a2620') for s in(-1,1)])]
bear=[group('bulk',(0,0,0),[ball((.8,.5,.42),(-.12,0,0),BR,seg=24),ball((.46,.46,.42),(-.5,-.02,.05),BR2,seg=18),ball((.42,.42,.4),(.32,-.02,.0),BR,seg=18),ball((.09,.09,.08),(-.93,.12,.0),BR2,seg=9)]),group('foot',(-.42,-.36,.32),[ball((.2,.12,.14),(0,0,0),BR2,seg=12),ball((.06,.05,.02),(.03,.0,.135),BR3,seg=8)]),group('paw-one',(.26,-.32,.34),[ball((.21,.1,.12),(0,0,0),BR,seg=12)]+[ball((.03,.026,.03),(.17,-.01,-.05+.05*k),INK,seg=5) for k in range(3)]),group('paw-two',(.5,-.36,.22),[ball((.18,.09,.11),(0,0,0),BR2,seg=12)]),group('head',(.5,-.12,.34),def_hd,rot=(.18,.55,-.18))]
B0=(-.02,DY-.16,.18);T['bear']=dict(center=[.1,DY,.4],glow=.8,idle=dict(type='breathe',amp=.012,speed=.75),touch=dict(type='nod',amp=.02,dur=1.4),parts=[group('bear',B0,bear)])
SHUT=[mv('awake',None,None,TINY),mv('asleep',None,None,1)];OPEN=[mv('awake',None,None,1),mv('asleep',None,None,TINY)]
AC['ears']=dict(dur=.5,targets=[mv('head',(.5,-.1,.34),(.1,.55,-.05))]);AC['half']=dict(dur=2.6,targets=[mv('head',(.5,.06,.36),(-.12,.35,.04)),mv('awake',None,None,(1,.55,1)),mv('asleep',None,None,TINY)]);C(at('And then, one day',2.4),'bear','ears');C(at('And then, one day',3.6),'bear','half')
AC['look-up']=dict(dur=2.,targets=[mv('head',(.5,.12,.34),(-.5,.3,.0))]+OPEN);C(at('He thought, is it time'),'bear','look-up')
AC['push']=dict(dur=3.,targets=[mv('bulk',(.16,.12,-.02),(0,0,.5),(.95,1.02,1)),mv('head',(.62,.72,.06),(-.9,.1,0)),mv('paw-one',(.46,.42,.24),(0,0,1.1)),mv('paw-two',(.76,.4,.12),(0,0,1.2)),mv('foot',(-.36,-.36,.3))]+OPEN)
UP=(HX-B0[0],TY+.2-B0[1],HO[2]-B0[2]);PWS=[mv('paw-one',(HX-B0[0]-.3,TY+.06-B0[1],HO[2]-B0[2]+.2),(0,-.5,0),(.8,.9,.9)),mv('paw-two',(HX-B0[0]+.3,TY+.05-B0[1],HO[2]-B0[2]+.16),(0,.4,0),(.8,.9,.9))]
def head(n,t,d,x,y,z=0,extra=(),p=UP):AC[n]=dict(dur=d,targets=[mv('head',p,(x,y,z))]+list(extra));C(t,'bear',n)
head('pop',at('And the snow went',.35),.9,-.25,.2,0,[mv('bulk',(.34,.42,-.06),(0,0,1.05),(.98,.84,.95))]+PWS);head('sky-look',at('And there was the sky'),2.2,-.45,-2.3);head('valley-look',at('And there was the whole valley'),2.6,.1,-2.6);head('v-look',at('There were the houses'),2.,.15,-2.9,.03);head('r-look',at('There was the river'),2.,.2,-2.4);head('think',at('He thought about the fish',.2),2.,.05,-1.1,.1);head('b-look',at('There was one bird'),2.,-.1,-1.5)
head('meet',at('It looked at the bear'),1.6,-.08,-1.35);head('up-again',at('And then a single bit'),1.8,-.35,-.35);AC['cross']=dict(dur=1.4,targets=[mv('head',UP,(.05,-.12,0))]);C(at('It sat there',-.2),'bear','cross')
AC['ah']=dict(dur=2.6,targets=[mv('head',UP,(-.05,-.2,.08)),mv('awake',None,None,(1,.6,1))]);C(at('And the bear thought, ah'),'bear','ah');AC['one-more']=dict(dur=3.,targets=[mv('head',UP,(-.02,-1.9,0))]+OPEN);C(at('To wake up'),'bear','one-more')
AC['back-in']=dict(dur=3.4,hop=2,targets=[mv('bulk',(0,0,0),(0,0,0),(1,1,1)),mv('head',(.5,.1,.34),(-.1,.4,0)),mv('paw-one',(.26,-.32,.34),(0,0,0),1),mv('paw-two',(.5,-.36,.22),(0,0,0),1),mv('foot',(-.42,-.36,.32))])
AC['curl']=dict(dur=3.,hop=2,targets=[mv('bear',B0,(0,2*pi,0),(.94,.94,.94))]);AC['curl-2']=dict(dur=3.2,hop=2,targets=[mv('bear',B0,(0,0,0))]);C(at('And he went round the other'),'bear','curl-2');AC['let-go']=dict(dur=3.6,targets=[mv('bear',(B0[0],B0[1]-.05,B0[2]),(0,0,0),(1.05,.93,1.04)),mv('head',(.5,-.12,.36),(.2,.5,-.2))]+SHUT);C(at('And he let go of himself',.4),'bear','let-go')
# what he's got
lv=[ball((R.uniform(.11,.17),.03,R.uniform(.08,.12)),(DX+x,DY-RY*math.sqrt(max(0,1-(x/RX)**2))+.05+R.uniform(0,.07),R.uniform(-.1,.62)),R.choice(['#a8703f','#b98a45','#8f5a3a','#c2803f']),seg=7,rot=(R.uniform(-.3,.3),R.uniform(0,3),R.uniform(-.3,.3)+x*.45)) for x in [R.uniform(-1.02,1.02) for _ in range(62)]]
T['leaves']=dict(center=[-.1,DY-RY+.16,.5],glow=.9,touch=dict(type='pulse'),parts=lv+[box((.62,.03,.34),(-.62,DY-RY+.3,.46),'#a4526a',rot=(.12,.1,-.42)),box((.08,.034,.345),(-.76,DY-RY+.37,.46),'#d9b26a',rot=(.12,.1,-.42)),box((.08,.034,.345),(-.5,DY-RY+.255,.46),'#5f8f8a',rot=(.12,.1,-.42))])
SPN=(.72,DY-RY+.24,.72);T['spoon']=dict(center=list(SPN),glow=1.,touch=dict(type='sway',amp=.03,dur=1.2),parts=[group('spoon',SPN,[ball((.11,.035,.08),(.0,0,0),'#c99a5f',seg=14),ball((.08,.02,.055),(.0,.022,0),'#a87a45',seg=12),cone(.02,.026,.42,(-.29,0,0),'#c99a5f',seg=8,rot=(0,0,pi/2))],rot=(.35,.25,.16))])
# out there
cols=['#8d6f86','#93758a','#9a7a8c','#8a7690','#7b7090','#6b688a','#5f6082','#565879','#4f5272','#4a4d6c','#454866']
sk=[box((90,1.5,.1),(0,-3+1.45*i,-56),mix(cols[min(int(i/2.2),10)],cols[min(int(i/2.2)+1,10)],(i/2.2)%1),emissive=.3) for i in range(26)]+[ball((R.uniform(4,7),R.uniform(.3,.55),.3),(x,y,-55),mix('#a58396','#6b688a',R.random()*.6),seg=16,emissive=.28) for x,y in((-7,5.2),(5,6.8),(-2,8.8),(9,3.8),(-11,8.2),(3,11.5))]
T['sky']=dict(center=[0,5.5,-50],glow=.25,dimTo=.28,touch=dict(type='pulse'),parts=sk)
def pine(x,z,s):
    y=gy(x,z);b=[cone(.07*s,.1*s,.5*s,(x,y+.2*s,z),'#5a4538',seg=6)]
    for k in range(3):r=(.75-.2*k)*s;h=.85*s;yy=y+(.7+.5*k)*s;b+=[cone(.02,r,h,(x,yy,z),mix('#3f5f54','#4c7060',k/3),seg=8),cone(.02,r*.62,h*.62,(x,yy+h*.215,z),mix(SN,'#3f5f54',.12),seg=8)]
    return b
vp=[]
for x,z,s in((-6,-9,1.),(-7.4,-12,1.2),(6.4,-10,1.1),(7.6,-13.5,1.2),(-8,-17,1.3),(8.6,-19,1.2),(-5.4,-24,1.3),(5.8,-25,1.2),(-2.5,-27,1.2),(2.2,-28,1.3),(-9,-22,1.2),(10,-24,1.4),(4.2,-6.5,.8),(-4.4,-6.,.75)):vp+=pine(x,z,s)
vp+=[ball((R.uniform(.8,1.5),.25,R.uniform(.5,1.)),(x,gy(x,z)+.02,z),SN2,seg=11) for x,z in((-3,-9),(2.6,-8.4),(-5,-15.5),(5,-16),(0,-23.5),(-3.4,-20.5),(3.8,-21))]
vp+=[box((.05,.3,.05),(x,gy(x,-10.6)+.13,-10.6),'#6b5344') for x in [-4+.5*i for i in range(17)]]+[path([(x,gy(x,-10.6)+.22,-10.6) for x in [-4+.5*i for i in range(17)]],.03,.04,'#6b5344')]
T['valley']=dict(center=[0,-2.2,-14],glow=.4,dimTo=.4,touch=dict(type='pulse'),parts=vp)
def cot(x,z,s,c,n,ry=0):
    y=gy(x,z);b=[box((1.2,.8,.95),(0,.4,0),c)]
    for q in(-1,1):b+=[box((.9,.08,1.15),(q*.34,1.02,0),'#5c3a40',rot=(0,0,-q*.72)),box((.92,.12,1.2),(q*.35,1.09,0),SN,rot=(0,0,-q*.72))]
    b+=[box((1.0*(1-(k+.5)/4),.15,.9),(0,.87+.14*k,0),c) for k in range(4)]+[box((.17,.5,.17),(.32,1.3,-.15),'#7a5a52'),box((.2,.24,.02),(-.27,.45,.485),'#e9ab5c',emissive=.5),box((.24,.5,.02),(.25,.25,.485),mix(c,'#2c2530',.5))]
    return group(n,(x,y,z),b+[path([(.32+.02*sin(i*.9),1.6+i*.3,-.15) for i in range(9)],.09,.09,'#b9b7c6',emissive=.12)],rot=(0,ry,0),scale=(s,)*3)
VL=[(-2.5,-17.4,1.05,'#8f7a62','v-a',.2),(-.7,-19.2,1.,'#7c6a72','v-b',0),(2.7,-18.6,1.05,'#6f7f7a','v-c',-.2),(-3.9,-20,1.,'#93705a','v-d',.25),(.9,-21.6,1.,'#7f7a62','v-e',0)]
T['village']=dict(center=[-.5,-1.9,-18.5],glow=.7,dimTo=.4,crowd=[v[4] for v in VL],touch=dict(type='pulse'),parts=[cot(*v) for v in VL])
PX,PZ=1.05,-16.6;py=gy(PX,PZ);pc=cot(PX,PZ,1.12,'#8a4a3f','p-house',-.05);T['porch']=dict(center=[PX,py+.7,PZ+.6],glow=.9,dimTo=.8,idle=dict(type='glow',amp=.05,speed=.5),touch=dict(type='pulse'),parts=[pc,box((.27,.56,.03),(PX+.26,py+.3,PZ+.56),'#4f7f9a'),box((1.2,.07,.34),(PX,py+.05,PZ+.72),'#a57f56'),ball((.075,.085,.07),(PX+.0,py+.66,PZ+.64),'#ffd98a',seg=11,emissive=.95),ball((.2,.2,.01),(PX+.0,py+.66,PZ+.585),'#c98f52',seg=16,emissive=.4)])
rvx=lambda z:0;RV=[(x,gy(x,-13.2+.7*sin(x*.35))+.045,-13.2+.7*sin(x*.35)) for x in [-13+.8*i for i in range(33)]]
T['river']=dict(center=[0,RV[16][1],RV[16][2]],glow=.7,dimTo=.4,touch=dict(type='pulse'),parts=[path(RV,1.5,.05,'#7f9fbe')]+[path([(x,RV[16][1]+.045+abs(x)*.0,z),(x+a,RV[16][1]+.045,z+.12),(x+a*1.7,RV[16][1]+.045,z+.02)],.03,.015,'#b9cbe0') for x,z,a in((-1.2,-13.5,.4),(.5,-12.9,-.35),(1.3,-13.3,.3),(-.3,-13.7,.45),(-2,-13.4,.3))])
fsh=lambda n,x,z,ry,c:group(n,(x,RV[16][1]+.055,z),[ball((.17,.018,.07),(0,0,0),c,seg=11),cone(.004,.075,.13,(-.2,0,0),c,seg=4,rot=(0,0,-pi/2),scale=[.25,1,1]),ball((.012,.012,.012),(.11,.014,.03),INK,seg=5)],rot=(0,ry,0))
T['fish']=dict(center=[0,RV[16][1]+.05,-13.1],glow=1.,revealOnInvite=True,crowd=['f-a','f-b','f-c'],touch=dict(type='pulse'),parts=[fsh('f-a',-.75,-13.25,.1,'#c98a5a'),fsh('f-b',.1,-12.85,-.12,'#b0705a'),fsh('f-c',.55,-13.4,.2,'#d0a06a')])
AC['f-swim']=dict(dur=15.,targets=[mv('f-a',(.35,RV[16][1]+.055,-13.2),(0,-.1,0)),mv('f-b',(1.1,RV[16][1]+.055,-12.8),(0,.12,0)),mv('f-c',(1.3,RV[16][1]+.055,-13.45),(0,-.05,0))]);C(at('And the fish were'),'fish','f-swim')
# one bird, on one tree
TX,TZ=-.82,-.1;ty=gy(TX,TZ);tw=[path([(TX,ty-.1,TZ),(TX-.03,ty+.6,TZ),(TX+.05,ty+1.15,TZ),(TX+.0,ty+1.7,TZ)],.075,.075,'#5a463c')]+[path([(TX+a*.02,ty+y0,TZ),(TX+a*.3,ty+y0+.22,TZ+b),(TX+a*.5,ty+y0+.42,TZ+b*1.6)],.04,.04,'#5a463c') for a,y0,b in((1,.62,.05),(-1,.8,-.04),(1,1.12,-.04),(-1,1.25,.05))]+[ball((.16,.03,.05),(TX+a,ty+y,TZ+.02),SN,seg=8) for a,y in((.32,.87),(-.32,1.04),(.33,1.37))]
BD=(TX+.42,ty+1.02,TZ+.09);bd=[ball((.095,.09,.08),(0,.1,0),'#6b6570',seg=14),ball((.07,.065,.045),(.02,.085,.05),'#c2604a',seg=11),ball((.06,.022,.035),(-.13,.09,-.01),'#5a5560',seg=8,rot=(0,0,-.35)),group('bird-head',(.05,.19,.01),[ball((.06,.056,.056),(0,0,0),'#6b6570',seg=12),cone(.002,.014,.045,(.065,-.005,.01),'#d9a24a',seg=6,rot=(0,0,-1.6)),ball(.011,(.03,.014,.046),INK,seg=6)])]+[path([(0,.03,.01),(0,-.02,.012)],.012,.012,'#b9803f')]
T['bird']=dict(center=[BD[0],BD[1]+.1,BD[2]],glow=1.,dimTo=.4,touch=dict(type='hop',amp=.05,dur=.8),parts=tw+[group('bird',BD,bd,scale=(1.35,)*3)])
AC['bird-tilt']=dict(dur=.5,targets=[mv('bird-head',(.05,.19,.01),(0,0,-.35))]);AC['bird-back']=dict(dur=.6,targets=[mv('bird-head',(.05,.19,.01),(0,-.4,0))]);C(at('It looked at the bear',.4),'bird','bird-tilt');C(at('Neither of them'),'bird','bird-back');AC['tuck']=dict(dur=2.6,targets=[mv('bird-head',(-.03,.15,.03),(0,-2.4,-.3)),mv('bird',BD,(0,0,0),(1.45,1.25,1.4))]);C(at('The bird put'),'bird','tuck')
# one bit of snow, with all its corners
def flake(s):
    o=[]
    for k in range(6):
        a=k*pi/3;u=(cos(a),sin(a));o.append(path([(0,0,0),(u[0]*s,u[1]*s,0)],s*.12,s*.08,'#e8ecf6',emissive=.45))
        for r in(.5,.75):
            for d in(-.7,.7):o.append(path([(u[0]*s*r,u[1]*s*r,0),(u[0]*s*r+cos(a+d)*s*.26,u[1]*s*r+sin(a+d)*s*.26,0)],s*.09,s*.07,'#e8ecf6',emissive=.45))
    return o
NO=(B0[0]+UP[0]-.04,B0[1]+UP[1]+.06,B0[2]+UP[2]+.4);T['snowflake']=dict(center=list(NO),glow=1.,revealOnInvite=True,touch=dict(type='sway',amp=.03,dur=1.),parts=[group('flake',(NO[0]-.5,NO[1]+2.1,NO[2]+.05),flake(.075),rot=(-.3,0,0))])
t=at('And then a single');AC['fl-1']=dict(dur=1.7,targets=[mv('flake',(NO[0]+.24,NO[1]+1.2,NO[2]+.05),(-.3,0,.9))]);AC['fl-2']=dict(dur=1.7,targets=[mv('flake',(NO[0]-.16,NO[1]+.5,NO[2]+.04),(-.3,0,1.8))]);AC['fl-3']=dict(dur=1.5,targets=[mv('flake',NO,(-.45,0,2.4))]);C(t+.1,'snowflake','fl-1');C(t+1.8,'snowflake','fl-2');C(t+3.5,'snowflake','fl-3')
AC['melt']=dict(dur=2.4,targets=[mv('flake',(NO[0],NO[1]-.01,NO[2]),None,TINY)]);C(at("It's not time"),'snowflake','melt')
# and then a lot of them
def fall_(n,seed):
    q=random.Random(seed);return group(n,(0,9,0),[dict(type='copies',maxBatchTriangles=9000,template=[ball(.024,(0,0,0),'#dde2f0',seg=5,emissive=.4)],instances=[dict(pos=r3((q.uniform(-4,4),q.uniform(0,8),q.uniform(-5,3.4))),scale=[u:=round(q.uniform(.6,1.4),2),u,u]) for _ in range(110)])])
T['snow']=dict(center=[0,3,.5],glow=.6,revealOnInvite=True,touch=dict(type='pulse'),parts=[fall_('sn-a',1),fall_('sn-b',2)])
for n in'ab':AC[f'sn-{n}-t']=dict(dur=.02,targets=[mv(f'sn-{n}',(0,7.4,0))]);AC[f'sn-{n}-f']=dict(dur=44.,targets=[mv(f'sn-{n}',(.7,-8.6,0))])
AC['sn-in']=dict(dur=24.75,targets=[mv('sn-a',(.4,0,0))])
t=at('And it started to snow');AC['sn-a-1']=dict(dur=40.,targets=[mv('sn-a',(.7,-8.6,0))]);C(t-.0,'snow','sn-a-1');t+=20.
k=0
while t<S.J['length']:n='ba'[k%2];C(t-.05,'snow',f'sn-{n}-t');C(t,'snow',f'sn-{n}-f');t+=22.;k+=1
C(at('And it filled in',5.),'hill','cover-up') if False else None
# a big coat button
BN=(1.32,top(1.32)+.13,ZF-.1);T['blue-button']=dict(center=list(BN),glow=1.,revealOnInvite=True,keepsake=True,touch=dict(type='hop',amp=.04,dur=.8),parts=[group('button',BN,[cone(.1,.1,.03,(0,0,0),'#4f7fc4',seg=20),lathe([(.075,0),(.1,.0),(.105,.012),(.095,.022),(.075,.014)],(0,.012,0),'#5f92d8',seg=20)]+[cone(.014,.014,.034,(a*.028,.002,b*.028),'#27406b',seg=7) for a in(-1,1) for b in(-1,1)]+[path([(-.028,.022,-.028),(.028,.026,.028),(.07,.01,.09),(.13,-.02,.1)],.009,.009,'#e6dcc2')],rot=(.75,0,-.2))])
PLAY={no("There's a place"):dict(type='touch'),no("It's not a bad"):dict(type='touch',do='open-den'),no("He's got leaves"):dict(type='paint',size=.42,dabs=7),no('And the snow went'):dict(type='touch'),no('There were the houses'):dict(type='each',parts=[v[4] for v in VL],notes=[392,440,494,587,659])}
ALL=((.1,2.75,8.6),(.1,1.75,-.6),50);HOLE=((HX-.1,TY+.75,3.4),(HX-.05,TY+.12,0),44);DEN=((.05,1.2,5.6),(.02,1.12,.2),42);IN=((.25,1.02,3.7),(.2,.78,.3),42);FACE=((HX-.25,TY+.42,3.1),(HX-.05,TY+.28,0),42);OVER=((HX+.15,TY+1.35,3.9),(HX-.1,TY-.35,-6),50)
CAM=[K(0,0,*ALL),K(at("There's just one",-1.),6,*HOLE),K(at("It's not a bad place",-1.),6,*DEN),K(at("He's got leaves",-.8),5,*IN),K(at('It still smells'),6,((.62,.85,2.4)),(.6,.62,.4),40),K(at('And then, one day',-1.),6,*DEN),K(at('It was only half'),6,(.6,1.2,3.0),(.5,.98,.3),42),K(at('So he put his nose',-1.),5,(.2,1.75,5.4),(.2,1.55,.1),44),K(at('And there was the sky',-.6),5.5,(HX,TY+.7,4.6),(HX-.1,TY+1.4,-6),52),K(at('And there was the whole',-.8),7,*OVER),
 K(at('There were the houses',-1.),7,(-.2,1.7,-6.6),(-.4,-1.1,-18),46),K(at('One of them had got',-.8),6,(.9,-.2,-10.8),(.95,-1.75,-16.6),46),K(at('There was the river',-.8),5,(.1,.9,-7.2),(.05,-2.4,-13.2),50),K(at('And the fish were',-1.),5,(.2,-1.05,-11.4),(.2,-2.75,-13.1),46),K(at('He thought about the fish',-.6),2.6,(.1,5.0,-1.6),(.1,.2,-12),50),K(at('He thought about the fish',2.),3.6,*FACE),K(at('There was one bird',-1.2),5,(-.35,TY+.9,3.0),(-.4,TY+.8,-.1),42),K(at('It looked at the bear',-.2),5,(-.02,TY+.85,4.6),(.0,TY+.62,-.1),42),
 K(at('And then a single',-1.),5,(HX-.1,TY+.7,3.9),(HX-.05,TY+.62,0),44),K(at('It sat there',-.6),5,(HX-.05,TY+.38,1.95),(HX-.04,TY+.24,0),38),K(at("It's not time",-.4),7,*FACE),K(at('To wake up',-.4),8,*OVER),K(at('So he went back in',-1.),5,*DEN),K(at('They were still warm'),8,*IN),K(at('And it started to snow',-1.4),8,(.15,2.2,6.8),(.15,1.75,-.4),48),K(at('And it filled in',-.6),7,*HOLE),K(at('The smoke went on',-1.),10,(0,TY+1.0,2.2),(-.1,-.4,-14),50),K(at('The bird put',-1.),6,(-.35,TY+.9,3.4),(-.36,TY+.72,-.1),42),
 K(at("There's a blue button",-1.4),6,(BN[0]-.18,BN[1]+.5,2.7),(BN[0]-.12,BN[1]+.02,.3),40),K(at('And down in the valley',-1.),9,(.5,TY+.6,-1.2),(.8,-1.5,-16.6),46),K(at('In.',-1.5,1),9,*DEN),K(at("There's lots left",.6),22,*ALL)]
if __name__=='__main__':S.save(CAM,PLAY,[],at('There was the river'),sky='#1a1a28',fog=('#4a4a66',40.,120.),light=((-.3,.7,.65),'#b3aba4','#50546f'))
