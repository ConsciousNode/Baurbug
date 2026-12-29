#!/usr/bin/env python3
"""The place for "A plate left out": a road, a house at the end of it, and a kitchen. python3 scenes/snow-1.py
The times come from audio/a-plate-left-out.json, so if the voice changes, run this again."""
from parts import *
import os,random
HERE=os.path.dirname(os.path.abspath(__file__));ID='a-plate-left-out';J=json.load(open(f'{HERE}/../audio/{ID}.json'));LN=J['lines']
def ln(w,k=0):return [l for l in LN if l['words'].startswith(w)][k]
at=lambda w,d=0,k=0:round(ln(w,k)['at']+d,2);end=lambda w,d=0,k=0:round(ln(w,k)['until']+d,2);no=lambda w,k=0:ln(w,k)['n']
R=random.Random(30);r3=lambda v:[round(q,3) for q in v];pi=math.pi
def mv(part,pos=None,rot=None,scale=None):return dict(part=part,**({'pos':r3(pos)} if pos else {}),**({'rot':r3(rot)} if rot else {}),**({'scale':r3(scale)} if scale else {}))
T={};AC={};CU=[]
C=lambda t,thing,do:CU.append(dict(at=round(t,2),thing=thing,do=do))
def mix(a,b,f):
    p=lambda h:[int(h[i:i+2],16) for i in(1,3,5)]
    return '#%02x%02x%02x'%tuple(round(x+(y-x)*f) for x,y in zip(p(a),p(b)))
SNOW,SNOW2,ROAD='#9aa4c2','#8791b2','#7c86a6';LOG=['#8a5346','#7d4a40','#93594a'];TRIM='#d9c9a8';WOOD=['#b08a5f','#a57f56','#ba946a'];TW='#7a5a40'
# outside
rx=lambda z:.75*math.sin(z*.13)*min(1,max(0,(z-6)/8))+.85*max(0,1-abs(z-2)/6)*0    # the road isn't quite straight
HILLS=[dict(x=-9,z=6,r=5,h=1.1),dict(x=9.5,z=13,r=6,h=1.4),dict(x=-10,z=24,r=6,h=1.5),dict(x=10,z=30,r=6,h=1.2),dict(x=0,z=-12,r=9,h=1.6)]
gy=lambda x,z:height(HILLS,x,z)
ground=dict(type='ground',size=[44,64],segments=[22,32],pos=[0,0,16],hills=[dict(h,z=h['z']-0) for h in HILLS],color=SNOW,unlitColor='#1d202c')
banks=[ball((R.uniform(.5,1.1),R.uniform(.12,.24),R.uniform(.7,1.4)),(rx(z)+s*R.uniform(1.5,1.9),.0,z+R.uniform(-.4,.4)),R.choice([SNOW,SNOW2]),seg=11) for z in range(8,42,2) for s in(-1,1)]
T['snow']=dict(center=[0,0,10],glow=.35,touch=dict(type='pulse'),parts=[ground]+banks)
T['road']=dict(center=[0,.05,14],glow=.6,touch=dict(type='pulse'),parts=[cone(.95,.95,.03,(rx(z),.012,z),ROAD,seg=18) for z in [3.4+i*.55 for i in range(80)]]+[path([(rx(z)+s*.42,.01,z) for z in [3.4+i*.8 for i in range(54)]],.13,.05,'#6f7998') for s in(-1,1)])
def pine(x,z,s):
    y=gy(x,z);b=[cone(.09*s,.13*s,.7*s,(x,y+.3*s,z),'#5a4538',seg=7)]
    for k in range(4):
        r=(1.02-.2*k)*s;h=1.05*s;yy=y+(.95+.62*k)*s;b+=[cone(.02,r,h,(x,yy,z),mix('#3f5f54','#4c7060',k/4),seg=9),cone(.02,r*.62,h*.62,(x,yy+h*.215,z),mix(SNOW,'#3f5f54',.12),seg=9)]
    return b
pines=[]
for z in range(5,44,3):
    for s in(-1,1):
        for k in range(2):
            x=s*(3.0+k*2.3+R.uniform(-.2,.7));zz=z+R.uniform(-.9,.9)
            if s<0 and 14.5<zz<24 and k==0:x-=1.6
            pines+=pine(rx(zz)+x,zz,R.uniform(.85,1.35))
for x,z in((-3.4,-1.5),(-4.6,-3.5),(3.5,-2.2),(4.9,-.2),(-2.2,-5.),(1.6,-5.6),(3.4,-5.4)):pines+=pine(x,z,R.uniform(1.1,1.5))
H_=8.;fl=[]
for _ in range(520):
    x,y,z=R.uniform(-6,6),R.uniform(0,H_),R.uniform(-3,38)
    if abs(x)<2.0 and -1.9<z<4.6:continue
    q=round(R.uniform(.55,1.25),2);r_=round(R.uniform(0,6),1);fl+=[dict(pos=r3((x,y+j*H_,z)),rot=[0,r_,0],scale=[q,q,q]) for j in(0,1)]
flakes=dict(type='copies',maxBatchTriangles=15000,template=[ball(.02,(0,0,0),'#cfd6ea',seg=5,emissive=.35)],instances=fl)
st=dict(type='copies',maxBatchTriangles=9000,template=[ball(.07,(0,0,0),'#b9bdd0',seg=5,emissive=.6)],instances=[dict(pos=r3((R.uniform(-22,22),R.uniform(7,28),-30)),scale=[q:=round(R.uniform(.5,1.2),2),q,q]) for _ in range(70)])
# the house. The front of it's on a hinge
F0=.5;WH=2.25;X1=1.5;ZF=1.3;ZB=-1.3
def logs(x0,x1,z,holes=(),c=LOG,t=.13):
    out=[];n=10
    for k in range(n):
        y=F0+(k+.5)*WH/n;cut=[(a,b) for a,b,c0,c1 in holes if c0<y<c1];xs=[x0]
        for a,b in sorted(cut):xs+=[a,b]
        xs.append(x1)
        for a,b in zip(xs[::2],xs[1::2]):
            if b-a>.02:out.append(box((b-a,WH/n-.018,t),((a+b)/2,y,z),c[k%3]))
    return out
DXC,DW,DT=.82,.62,F0+1.62;WXC,WW,WB,WT=-.52,.86,F0+.78,F0+1.5
hole=[(DXC-DW/2,DXC+DW/2,F0,DT),(WXC-WW/2,WXC+WW/2,WB,WT)]
hung=lambda name,ch:group(name,(-X1,0,ZF),[dict(q,pos=[q['pos'][0]+X1,q['pos'][1],q['pos'][2]-ZF]) if 'pos' in q else dict(q,points=[[x+X1,y,z-ZF] for x,y,z in q['points']]) for q in ch])
frame=lambda x,w,b,t,z,c:[box((w+.16,.08,.17),(x,t+.03,z),c),box((.08,t-b+.1,.17),(x-w/2-.03,(t+b)/2,z),c),box((.08,t-b+.1,.17),(x+w/2+.03,(t+b)/2,z),c)]
front=logs(-X1,X1,ZF,hole)+[box((X1*2-.05,WH,.02),(0,0,0),'#000')][:0]+frame(DXC,DW,F0,DT,ZF,TRIM)+frame(WXC,WW,WB,WT,ZF,TRIM)+[box((WW+.2,.07,.24),(WXC,WB-.04,ZF+.03),TRIM),box((WW,WT-WB,.03),(WXC,(WB+WT)/2,ZF),'#e9ab5c',emissive=.62),box((.05,WT-WB,.07),(WXC,(WB+WT)/2,ZF),TRIM),box((WW,.05,.07),(WXC,(WB+WT)/2+.05,ZF),TRIM),ball((WW*.55,.06,.12),(WXC,WB+.0,ZF+.1),SNOW,seg=12)]
for s in(-1,1):front+=[box((.24,WT-WB+.04,.05),(WXC+s*(WW/2+.2),(WB+WT)/2,ZF+.09),'#4f7d6c'),box((.16,.05,.06),(WXC+s*(WW/2+.2),(WB+WT)/2+.12,ZF+.1),'#6f9f8b'),box((.16,.05,.06),(WXC+s*(WW/2+.2),(WB+WT)/2-.12,ZF+.1),'#6f9f8b')]
RP=1.55;sl=math.atan2(RP,X1+.32);SL=math.hypot(RP,X1+.32);roof=[]
for s in(-1,1):roof+=[box((SL+.1,.1,3.3),(s*(X1+.32)/2,F0+WH+RP/2+.02,0),'#5c3a40',rot=(0,0,-s*sl)),box((SL+.02,.17,3.38),(s*(X1+.32)/2+s*.03,F0+WH+RP/2+.15,0),SNOW,rot=(0,0,-s*sl)),cone(.1,.1,3.36,(s*(X1+.3),F0+WH+.09,0),SNOW,seg=9,rot=(pi/2,0,0))]
roof+=[cone(.14,.14,3.4,(0,F0+WH+RP+.13,0),SNOW,seg=10,rot=(pi/2,0,0)),box((.36,1.1,.36),(-.75,F0+WH+1.25,-.5),'#8b6a62'),ball((.25,.1,.25),(-.75,F0+WH+1.82,-.5),SNOW,seg=11)]
gable=[box((max(.1,2*X1*(1-(k+.5)/9)),RP/9-.012,.12),(0,F0+WH+RP*(k+.5)/9,ZF),LOG[k%3]) for k in range(9)]+[ball((.23,.23,.05),(0,F0+WH+.55,ZF+.05),'#4a4658',seg=16)]+[path([(math.cos(a)*.24,F0+WH+.55+math.sin(a)*.24,ZF+.08) for a in [i*pi/10 for i in range(21)]],.06,.07,TRIM),box((.04,.46,.06),(0,F0+WH+.55,ZF+.08),TRIM),box((.46,.04,.06),(0,F0+WH+.55,ZF+.08),TRIM)]
side=[box((.13,WH,ZF-ZB),(s*(X1-.0),F0+WH/2,0),LOG[1]) for s in(-1,1)]+[box((X1*2+.1,WH,.13),(0,F0+WH/2,ZB-.06),LOG[1]),box((X1*2+.2,F0,ZF-ZB+.2),(0,F0/2-.02,0),'#6b6470')]+[cone(.1,.1,WH+.04,(s*X1,F0+WH/2,ZF),LOG[2],seg=9) for s in(-1,1)]
for s in(-1,1):side.append(ball((.35,.2,1.7),(s*(X1+.25),.05,.0),SNOW,seg=12))
T['house']=dict(center=[0,2.6,1.2],glow=.45,touch=dict(type='pulse'),parts=roof+gable+side+[hung('front',front)])
OPEN=-2.45;AC['open-up']=dict(dur=4.6,targets=[],also=dict(house=[mv('front',None,(0,OPEN,0))],door=[mv('d-front',None,(0,OPEN,0))],**{'porch-light':[mv('p-front',None,(0,OPEN,0))]}));AC['close-up']=dict(dur=5.,targets=[],also=dict(house=[mv('front',None,(0,0,0))],door=[mv('d-front',None,(0,0,0))],**{'porch-light':[mv('p-front',None,(0,0,0))]}))
# the door, on its own hinge as well
leaf=[box((DW,DT-F0,.07),(-DW/2,(DT-F0)/2,0),'#4f7f9a'),box((DW*.7,.5,.09),(-DW/2,.42,0),'#6394ae'),box((DW*.7,.62,.09),(-DW/2,1.1,0),'#6394ae'),ball(.04,(-DW+.09,.74,.07),'#e0c070',seg=9),box((.16,.03,.03),(-DW/2,1.46,.05),'#c2413c')]+[path([(-DW/2+math.cos(a)*.17,1.14+math.sin(a)*.17,.075) for a in [i*pi/8 for i in range(17)]],.075,.06,'#5a8a5c')]+[ball(.03,(-DW/2+math.cos(a)*.17,1.14+math.sin(a)*.17,.11),'#c2413c',seg=7) for a in(.4,1.9,3.3,4.9)]
T['door']=dict(center=[DXC,1.4,ZF],glow=.8,touch=dict(type='pulse'),parts=[group('d-front',(-X1,0,ZF),[group('leaf',(DXC+DW/2+X1,F0,0),leaf)])])
AC['door-opens']=dict(dur=2.6,targets=[mv('leaf',None,(0,2.0,0))]);AC['door-shuts']=dict(dur=3.6,targets=[mv('leaf',None,(0,0,0))])
LPX=DXC-.52;T['porch-light']=dict(center=[LPX,F0+1.75,ZF+.2],glow=1.,idle=dict(type='glow',amp=.05,speed=.6),touch=dict(type='pulse'),parts=[hung('p-front',[path([(LPX,F0+1.92,ZF+.06),(LPX,F0+1.97,ZF+.16),(LPX,F0+1.92,ZF+.24)],.035,.035,'#4a4048'),cone(.03,.13,.1,(LPX,F0+1.86,ZF+.24),'#4a4048',seg=10),ball((.085,.1,.085),(LPX,F0+1.74,ZF+.24),'#ffd98a',seg=14,emissive=.95),ball((.22,.22,.01),(LPX,F0+1.74,ZF+.085),'#c98f52',seg=20,emissive=.35),ball((.34,.34,.008),(LPX,F0+1.74,ZF+.08),'#9a6348',seg=22,emissive=.15),ball((.12,.04,.11),(LPX,F0+1.93,ZF+.24),SNOW,seg=10)])])
# the steps, and the gate
T['steps']=dict(center=[DXC,.4,2.7],glow=.8,touch=dict(type='pulse'),parts=[box((2.6,.1,1.0),(.2,F0-.05,1.85),WOOD[0]),ball((.75,.06,.34),(-.62,F0+.0,2.0),SNOW,seg=12)]+[group('step-%d'%k,(DXC,.375-.125*k,2.5+.28*k),[box((1.05,.13,.3),(0,-.06,0),WOOD[k%3]),box((1.0,.012,.24),(0,.008,.0),mix(WOOD[k%3],'#ffffff',.18)),ball((.2,.05,.13),(-.5,.02,0),SNOW,seg=9),ball((.17,.05,.12),(.52,.02,.02),SNOW2,seg=9)]) for k in range(4)]+[group('fresh',(DXC,.41,2.5),[ball((.44,.02,.12),(0,.0+(-.125*k),.28*k),SNOW,seg=11) for k in range(4)],scale=(1,.02,1))]+[cone(.02,.05,.26,(1.36,F0+.12,1.55),'#c9a25e',seg=9),path([(1.36,F0+.2,1.55),(1.42,F0+1.15,1.42)],.035,.035,TW)])
AC['snows-on']=dict(dur=6.,targets=[mv('fresh',None,None,(1,1,1))]);C(at("They'd got snow on them"),'steps','snows-on')
GZ=6.4;pick=lambda x:[box((.09,.72,.035),(x,.4,GZ),TRIM),cone(.0,.063,.09,(x,.8,GZ),TRIM,seg=4,rot=(0,pi/4,0),scale=[1,1,.5]),ball((.055,.025,.03),(x,.84,GZ),SNOW,seg=6)]
fence=[q for s in(-1,1) for k in range(9) for q in pick(rx(GZ)+s*(.92+.2*k))]+[box((1.75,.06,.04),(rx(GZ)+s*1.7,y,GZ-.03),TRIM) for s in(-1,1) for y in(.24,.6)]
posts=[q for s in(-1,1) for q in(box((.15,1.05,.15),(rx(GZ)+s*.72,.5,GZ),TW),ball((.12,.07,.12),(rx(GZ)+s*.72,1.05,GZ),SNOW,seg=10))]
T['gate']=dict(center=[rx(GZ),.5,GZ],glow=.8,touch=dict(type='pulse'),parts=fence+posts+[group('gate-leaf',(rx(GZ)-.62,0,GZ),[box((.09,.66,.035),(.08+.2*k,.42,0),TRIM) for k in range(6)]+[box((1.12,.06,.04),(.58,y,-.03),TRIM) for y in(.26,.62)]+[box((1.05,.05,.035),(.58,.44,-.035),TRIM,rot=(0,0,.32)),ball((.55,.03,.035),(.58,.76,0),SNOW,seg=10)],rot=(0,.7,0))])
AC['gate-wide']=dict(dur=2.6,targets=[mv('gate-leaf',None,(0,1.75,0))])
# inside
IN=['#d6a878','#cf9f70','#dcb082'];TY=F0+.74;TX=-.28;room=[box((X1*2-.1,.05,ZF-ZB-.06),(0,F0+.01,0),'#a8794f')]+[box((.02,.012,ZF-ZB-.1),(x*.36,F0+.04,0),'#8c6240') for x in range(-3,5)]+[box((.24,WH,.03),(-X1+.2+k*.25,F0+WH/2,ZB+.03),IN[k%3]) for k in range(12)]+[box((.03,WH,ZF-ZB),(s*(X1-.08),F0+WH/2,0),IN[1]) for s in(-1,1)]+[box((X1*2-.1,.04,ZF-ZB),(0,F0+WH-.01,0),'#8c6240')]
room+=[box((1.08,.07,.8),(TX,TY-.035,.25),'#b98a5a'),box((.98,.1,.7),(TX,TY-.1,.25),'#a0754a')]+[cone(.04,.03,.66,(TX+a*.44,F0+.33,.25+b*.3),'#a0754a',seg=8) for a in(-1,1) for b in(-1,1)]+[box((.36,.012,.82),(TX+.02,TY+.004,.25),'#b5483f'),box((.05,.013,.82),(TX-.13,TY+.005,.25),'#e6d6b4'),box((.05,.013,.82),(TX+.17,TY+.005,.25),'#e6d6b4')]
CX,CZ=.64,.2;chair=lambda x,z,c,b:[box((.42,.05,.42),(x,F0+.44,z),c)]+[cone(.025,.022,.44,(x+i*.17,F0+.22,z+j*.17),b,seg=7) for i in(-1,1) for j in(-1,1)]
room+=chair(CX,CZ,'#c9925a','#8f6440')+[cone(.022,.022,.62,(CX+.19,F0+.74,CZ+j*.17),'#8f6440',seg=7) for j in(-1,1)]+[box((.04,.1,.4),(CX+.19,F0+y,CZ),'#c9925a') for y in(.72,.95)]+[ball((.2,.04,.2),(CX,F0+.485,CZ),'#7a9a6a',seg=14)]
room+=[box((.62,.72,.52),(-1.08,F0+.36,-.93),'#4a4650'),box((.4,.3,.03),(-1.08,F0+.34,-.66),'#5c5862'),box((.3,.1,.02),(-1.08,F0+.34,-.64),'#f08a3c',emissive=.8),box((.7,.05,.58),(-1.08,F0+.745,-.92),'#5c5862'),cone(.07,.07,1.5,(-1.22,F0+1.5,-1.08),'#4a4650',seg=9)]
room+=[box((.4,.07,.86),(-1.24,F0+.72,.55),'#c79f70'),box((.38,.68,.82),(-1.24,F0+.34,.55),'#8fa07a'),lathe([(.05,0),(.13,.02),(.15,.09),(.135,.09),(.11,.035),(.01,.03)],(-1.2,F0+.75,.42),'#d8d2c6',seg=14),path([(-1.36,F0+.76,.42),(-1.36,F0+1.0,.42),(-1.24,F0+1.0,.42),(-1.22,F0+.94,.42)],.03,.03,'#b9b4ac')]
room+=[box((.62,.045,.2),(-.95,F0+1.45,ZB+.14),'#a0754a')]+[q for k,(x,c) in enumerate(((-1.18,'#5a86a8'),(-1.0,'#d9a24e'),(-.82,'#b5574f'))) for q in(cone(.06,.05,.13,(x,F0+1.54,ZB+.15),c,seg=11),)]+[ball((.075,.075,.02),(-.68,F0+1.55,ZB+.1),'#e6dcc6',seg=12)]
pc=['#c2413c','#e0b050','#5f8f6c','#5a7fb0','#d98aa8'];chain=[(-1.4+2.8*k/30,F0+WH-.16-.34*4*(k/30)*(1-k/30)*.75-.07*abs(math.sin(k/30*pi*3)),.05) for k in range(31)]
room+=[ball((.052,.036,.018),p,pc[k%5],seg=8,rot=(0,(k%2)*1.2,.2)) for k,p in enumerate(chain)]                            # they'd danced a bit
T['kitchen']=dict(center=[0,1.6,.2],glow=.34,touch=dict(type='pulse'),parts=room)
T['pot']=dict(center=[-1.02,F0+.95,-.85],glow=.8,touch=dict(type='nod',amp=.02,dur=1.),parts=[lathe([(.2,0),(.25,.03),(.26,.3),(.24,.31),(.225,.08),(.01,.06)],(-1.02,F0+.77,-.85),'#a8453c',seg=20),ball((.225,.02,.225),(-1.02,F0+.86,-.85),'#7a4a34',seg=16),box((.08,.04,.05),(-1.31,F0+1.0,-.85),'#7f332d'),box((.08,.04,.05),(-.73,F0+1.0,-.85),'#7f332d'),path([(-.98,F0+.86,-.82),(-.84,F0+1.25,-.8)],.03,.03,'#c79f70')]+[ball((.03,.02,.022),(-1.02+math.cos(a)*r,F0+.875,-.85+math.sin(a)*r),'#96603f',seg=6) for a,r in((.3,.1),(1.5,.14),(2.6,.08),(3.7,.15),(4.9,.1),(5.7,.16),(.9,.04))])
SX=lambda k:1.22-.24*k;T['stairs']=dict(center=[.6,F0+.9,-.98],glow=.7,touch=dict(type='pulse'),parts=[group('stair-%d'%k,(SX(k),F0+.27*(k+1),-.98),[box((.26,.05,.5),(0,0,0),'#c9995f'),box((.03,.24,.48),(.11,-.13,0),'#a87c4c'),box((.2,.012,.26),(0,.03,0),'#5f7f9a')]) for k in range(7)]+[path([(1.3,F0+.95,-.72),(-.35,F0+2.2+.0,-.72)],.05,.05,'#8f6440')]+[cone(.02,.02,.72,(SX(k)+.02,F0+.27*(k+1)+.33,-.72),'#8f6440',seg=6) for k in range(0,6)])
PX,PZ=.02,.25
food=[group('potatoes',(PX-.07,TY+.03,PZ-.05),[ball((.035,.028,.032),(a,.01+c,b),'#e0c078',seg=9) for a,b,c in((0,0,0),(.05,.02,0),(.015,-.045,0),(.025,-.01,.03))]),group('beans',(PX+.075,TY+.028,PZ-.045),[ball((.016,.012,.012),(math.cos(a)*r,.006+(.012 if r<.02 else 0),math.sin(a)*r),'#9a4f36',seg=6,rot=(0,a,0)) for a,r in((0,.012),(1,.034),(2,.036),(3,.034),(4,.036),(5,.034),(6,.033),(2.5,.012))]),
    group('greens',(PX+.0,TY+.028,PZ+.03),[ball((.04,.012,.022),(a,.004+.006*k,b),c,seg=8,rot=(0,k,0)) for k,(a,b,c) in enumerate(((-.03,.0,'#6f9a5c'),(.03,.005,'#7fae62'),(0,.012,'#5d8a50')))]),
    group('fish',(PX-.005,TY+.034,PZ+.088),[ball((.062,.02,.034),(0,0,0),'#d49a52',seg=12),cone(.004,.034,.045,(.072,0,0),'#c98c46',seg=5,rot=(0,0,pi/2),scale=[1,1,.9]),ball(.006,(-.04,.018,-.008),'#5b3a22',seg=6)]+[path([(-.012+.022*k,.018,-.02),(-.006+.022*k,.021,0),(-.012+.022*k,.018,.02)],.005,.005,'#a86f34') for k in range(3)])]
T['plate']=dict(center=[PX,TY+.03,PZ],glow=1.,touch=dict(type='pulse'),parts=[group('dish',(PX,TY+.012,PZ),[lathe([(.01,0),(.13,.0),(.19,.022),(.195,.03),(.13,.012),(.01,.01)],(0,0,0),'#efe6d2',seg=26),path([(math.cos(a)*.172,.024,math.sin(a)*.172) for a in [i*pi/14 for i in range(29)]],.012,.006,'#6f93b8')])]+food+[group('fork',(PX+.03,TY+.012,PZ+.25),[box((.2,.01,.014),(0,0,0),'#c9c6c0'),box((.06,.01,.034),(-.12,0,0),'#c9c6c0')])])
AC['eat']=dict(dur=.1,targets=[]);
for w,q,d in(('He had the potatoes',0,0),):pass
bite=lambda n,s=.02:mv(n,None,None,(s,)*3)
AC['e1']=dict(dur=3.,targets=[bite('greens')]);AC['e2']=dict(dur=2.6,targets=[bite('potatoes')]);AC['e3']=dict(dur=2.6,targets=[bite('beans')]);AC['e4']=dict(dur=2.4,targets=[bite('fish')])
C(at('And he ate all',.8),'plate','e1');C(at("He didn't hurry",1.4),'plate','e2');C(at("He didn't hurry",3.),'plate','e3');C(end('He had the little cake',.4),'plate','e4')
JX,JZ=-.52,.12;T['candle']=dict(center=[JX,TY+.12,JZ],glow=1.,idle=dict(type='glow',amp=.07,speed=1.1),touch=dict(type='pulse'),parts=[cone(.045,.048,.1,(JX,TY+.055,JZ),'#efe2c2',seg=12,emissive=.3)]+[path([(JX+math.cos(a)*.08,y,JZ+math.sin(a)*.08) for a in [i*pi/9 for i in range(19)]],.014,.014,'#9fb8b8') for y in(TY+.01,TY+.19)]+[box((.01,.18,.01),(JX+math.cos(a)*.08,TY+.1,JZ+math.sin(a)*.08),'#8aa5a8') for a in [k*pi/3 for k in range(6)]]+[group('flame',(JX,TY+.105,JZ),[ball((.018,.038,.018),(0,.036,0),'#ffcf72',seg=9,emissive=.98),ball((.009,.018,.012),(0,.028,.008),'#fff0c0',seg=7,emissive=.98)])])
AC['snuff']=dict(dur=1.6,targets=[mv('flame',None,None,(.02,)*3)]);C(at("The candle's gone"),'candle','snuff')
KX,KY=-.35,F0+1.62;T['clock']=dict(center=[KX,KY,ZB+.12],glow=.9,touch=dict(type='pulse'),parts=[box((.3,.42,.12),(KX,KY,ZB+.1),'#8f5f3c'),cone(.0,.24,.16,(KX,KY+.28,ZB+.1),'#7a4c30',seg=4,rot=(0,pi/4,0),scale=[1,1,.55]),ball((.115,.115,.02),(KX,KY+.06,ZB+.165),'#efe6d2',seg=18),group('big',(KX,KY+.06,ZB+.19),[box((.012,.09,.008),(0,.04,0),INK)],rot=(0,0,0)),group('little',(KX,KY+.06,ZB+.19),[box((.014,.06,.008),(0,.026,0),INK)],rot=(0,0,pi/6)),ball(.01,(KX,KY+.06,ZB+.196),INK,seg=6),group('swing',(KX,KY-.06,ZB+.17),[box((.01,.2,.008),(0,-.1,0),'#d9b25a'),ball((.036,.036,.012),(0,-.2,.004),'#d9b25a',seg=11)])])
for k in range(11):AC['tick']=dict(dur=.42,targets=[mv('swing',None,(0,0,.3))]);AC['tock']=dict(dur=.42,targets=[mv('swing',None,(0,0,-.3))]);C(at('The clock did')+k*.46,'clock','tick' if k%2 else 'tock')
AC['still']=dict(dur=2.,targets=[mv('swing',None,(0,0,0))]);C(at('The clock did')+11*.46,'clock','still')
# somebody in a very big coat
CO,CO2='#4a4458','#3d384a';BRD='#5a4438';SKN='#d2a283'
body=[lathe([(.36,.1),(.385,.13),(.33,.5),(.285,.85),(.235,1.06),(.14,1.16),(.01,1.18)],(0,0,0),CO,seg=22),box((.03,.92,.02),(0,.6,.325),CO2,rot=(-.13,0,0)),lathe([(.15,1.05),(.225,1.08),(.24,1.17),(.17,1.22),(.13,1.2)],(0,0,0),'#6a5a50',seg=18)]+[ball(.024,(.055,.4+.2*k,.352-.03*k),'#c9a25e',seg=8) for k in range(4)]
boots=group('boots',(0,0,0),[ball((.1,.07,.16),(s*.14,.07,.06),'#54382c',seg=11) for s in(-1,1)]+[cone(.085,.095,.16,(s*.14,.15,0),'#54382c',seg=10) for s in(-1,1)])
beard=[ball((.15,.17,.1),(0,-.13,.09),BRD,seg=14),ball((.11,.15,.075),(0,-.27,.12),BRD,seg=12),ball((.06,.1,.05),(.01,-.4,.13),mix(BRD,'#8a7466',.4),seg=9),ball((.07,.025,.035),(-.05,-.035,.165),mix(BRD,'#8a7466',.25),seg=8,rot=(0,0,.3)),ball((.07,.025,.035),(.05,-.035,.165),mix(BRD,'#8a7466',.25),seg=8,rot=(0,0,-.3))]
hd=[ball((.15,.165,.15),(0,.0,0),SKN,seg=18),ball((.032,.034,.036),(0,.005,.155),mix(SKN,'#c2553f',.35),seg=9)]+beard+[ball((.014,.016,.01),(s*.058,.045,.138),INK,seg=7) for s in(-1,1)]+[ball((.042,.014,.018),(s*.06,.085,.136),BRD,seg=7,rot=(0,s*.35,s*-.12)) for s in(-1,1)]+[ball((.085,.125,.158),(s*.078,.062,-.03),BRD,seg=13,rot=(0,0,s*.22)) for s in(-1,1)]+[ball((.05,.15,.085),(s*.135,-.05,-.045),BRD,seg=10) for s in(-1,1)]
hat=group('hat',(0,.1,-.01),[lathe([(.185,-.02),(.2,.02),(.19,.09),(.15,.1)],(0,0,0),'#6a5a50',seg=18),ball((.165,.15,.165),(0,.08,0),'#5a4c58',seg=16),group('hat-snow',(0,.17,0),[ball((.15,.07,.15),(0,0,0),'#c3cbe0',seg=13)])])
flecks=group('flecks',(0,-.17,.17),[ball((.026,.016,.014),(a,b,c),'#c3cbe0',seg=6) for a,b,c in((-.05,.03,.03),(.06,.0,.03),(.0,-.08,.045),(-.04,-.15,.045),(.05,-.17,.04),(.02,-.24,.02),(-.08,-.05,.0))])
head=group('his-head',(0,1.3,.03),hd+[hat,flecks]);SHO=group('shoulders',(0,1.08,0),[ball((.13,.045,.12),(s*.15,.0,0),'#c3cbe0',seg=10) for s in(-1,1)])
arm=lambda s,n:group(n,(s*.235,.98,.02),[path([(0,0,0),(s*.05,-.2,.02),(s*.03,-.36,.1)],.15,.15,CO),ball((.065,.065,.07),(s*.03,-.42,.13),'#8a4a42',seg=10)])
Z0=27.;man=group('man',(rx(Z0),0,Z0),body+[boots,arm(-1,'arm-one'),arm(1,'arm-other'),head,SHO],rot=(0,pi,0))
T['coat']=dict(center=[rx(Z0),.9,Z0],glow=.7,idle=dict(type='breathe',amp=.004,speed=.9),touch=dict(type='nod',amp=.02,dur=1.2),parts=[man])
def go(name,p,ry,dur,hop,extra=()):AC[name]=dict(dur=dur,hop=hop,targets=[mv('man',p,(0,ry,0))]+list(extra))
go('on-he-comes',(rx(18.6),0,18.6),pi,14.5,20);C(at('A long way up'),'coat','on-he-comes')
go('look-up',(rx(18.6),0,18.6),pi,1.4,0,[mv('his-head',None,(-.16,0,0))]);C(at('He saw the light',-.2),'coat','look-up')
go('to-the-gate',(rx(8.),0,8.),pi,8.2,14,[mv('his-head',None,(0,0,0))]);C(end('He saw the light',1.2),'coat','to-the-gate')
go('through',(1.75,0,4.15),pi+.35,4.4,7);C(at('And somebody had swept',-.6),'coat','through')
go('up',(DXC,F0,1.86),pi,3.6,6);C(at('He knocked',-4.6),'coat','up')
AC['knock']=dict(dur=.5,targets=[mv('arm-one',None,(-1.75,0,.25))]);AC['tap']=dict(dur=.16,targets=[mv('arm-one',None,(-1.95,0,.25))]);AC['untap']=dict(dur=.3,targets=[mv('arm-one',None,(-1.6,0,.25))]);AC['arm-down']=dict(dur=1.2,targets=[mv('arm-one',None,(0,0,0))])
C(end('He knocked',.4),'coat','tap');C(end('He knocked',.6),'coat','untap');C(at('He only did it once',1.),'coat','arm-down')
IX=lambda x,z:(x,F0+.04,z);go('in',IX(.85,.75),pi,2.4,3);C(end("The door wasn't",.5),'coat','in')
SIT=[mv('boots',(0,.12,.12),(0,0,0)),mv('hat-snow',None,None,(.02,)*3),mv('flecks',None,None,(.02,)*3),mv('shoulders',None,None,(.02,)*3)]
AC['sit']=dict(dur=2.8,hop=2,targets=[mv('man',(CX-.02,F0+.02,CZ),(0,-pi/2,0),(1,.93,1))]+SIT+[mv('arm-one',None,(-.75,0,.1)),mv('arm-other',None,(-.75,0,-.1))]);HATP=(-.0,0,0)
AC['hat-off']=dict(dur=1.6,targets=[mv('hat',(-.3,-.5,.72),(0,.4,0))]);C(end('He sat down',-.9),'coat','hat-off')
AC['fork-up']=dict(dur=.8,targets=[mv('arm-one',None,(-1.35,0,.1)),mv('his-head',None,(.18,0,0))]);AC['fork-down']=dict(dur=.8,targets=[mv('arm-one',None,(-.72,0,.1)),mv('his-head',None,(.1,0,0))])
t0=at('And he ate all',.5);k=0
while t0+k*1.9<at('He had the little cake',-1.):C(t0+k*1.9,'coat','fork-up');C(t0+k*1.9+.95,'coat','fork-down');k+=1
AC['look-fish']=dict(dur=1.4,targets=[mv('his-head',None,(.34,0,.06))]);C(at('He had the little cake',.4),'coat','look-fish');C(end('He had the little cake',.1),'coat','fork-up');C(end('He had the little cake',1.2),'coat','fork-down')
AC['see-cat']=dict(dur=1.4,targets=[mv('his-head',None,(.3,.35,0)),mv('arm-one',None,(-.6,0,.1))]);C(at('She looked at his feet'),'coat','see-cat');AC['stroke']=dict(dur=2.2,targets=[mv('arm-other',None,(-.85,.0,-.35)),mv('his-head',None,(.22,.1,0))]);C(end('So she got on',.2),'coat','stroke')
stand=[mv('boots',(0,0,0),(0,0,0))];SINK=(-.8,F0+.04,.62)
AC['stand']=dict(dur=1.4,targets=[mv('man',(.62,F0+.04,.72),(0,-pi/2,0),(1,1,1)),mv('arm-one',None,(-.7,0,0)),mv('arm-other',None,(-.7,0,0)),mv('his-head',None,(0,0,0))]+stand)
AC['wash-up']=dict(dur=3.,hop=5,targets=[mv('man',SINK,(0,-pi/2,0),(1,1,1)),mv('arm-one',None,(-.95,0,0)),mv('arm-other',None,(-.95,0,0)),mv('his-head',None,(.25,0,0))]+stand,also=dict(plate=[mv('dish',(-1.2,F0+.86,.44),(0,0,.5)),mv('fork',(-1.2,F0+.83,.56))],cat=[mv('cat',(CX,F0+.52,CZ),(0,-.6,0))]))
AC['scrub']=dict(dur=.6,targets=[mv('arm-one',None,(-.8,.2,0)),mv('arm-other',None,(-1.05,-.2,0))]);AC['scrub-back']=dict(dur=.6,targets=[mv('arm-one',None,(-1.05,-.1,0)),mv('arm-other',None,(-.85,.1,0))])
t1=at('He did the fork',.2);[C(t1+.62*k,'coat','scrub' if k%2==0 else 'scrub-back') for k in range(4)]
AC['put-back']=dict(dur=1.9,targets=[mv('dish',(PX,TY+.012,PZ),(0,0,0)),mv('fork',(PX+.03,TY+.012,PZ+.25))]);C(at('He did the fork',3.),'plate','put-back');go('turn-round',(-.72,F0+.04,.78),-pi/2+2.2,1.8,2,[mv('his-head',None,(.2,0,0))]);C(at('He did the fork',3.),'coat','turn-round')
AC['go']=dict(dur=2.6,hop=4,targets=[mv('man',(.58,F0+.04,.78),(0,pi,0)),mv('his-head',None,(.25,0,0)),mv('arm-one',None,(-.5,0,0)),mv('arm-other',None,(-.5,0,0)),mv('hat',(0,.1,-.01),(0,0,0))])
g0=at('And he put the cat');go('out',(.85,F0,1.95),0,2.6,4,[mv('his-head',None,(0,0,0)),mv('arm-one',None,(0,0,0)),mv('arm-other',None,(0,0,0))]);C(g0+3.,'coat','out');go('down',(.55,0,4.2),0,3.,5);C(g0+6.,'coat','down');go('off',(rx(12),0,12.),0,9.,14);C(g0+9.2,'coat','off');go('away',(rx(40),0,40.),0,16.,24);C(g0+18.4,'coat','away')
C(g0+5.8,'house','close-up');C(g0+7.4,'door','door-shuts')
C(at('A long way up',-3.),'house','close-up');C(end('He sat down',-4.4),'house','open-up');C(at('In the morning'),'house','open-up');C(at("He's left the spoon",-2.8),'house','close-up')
# the cat. She's come down to see who it was
K1,K2='#2f2b35','#c9814a';cat=[ball((.09,.1,.14),(0,.13,-.02),K1,seg=14),ball((.075,.12,.07),(0,.15,.07),K1,seg=12),ball((.05,.055,.05),(.045,.17,-.02),K2,seg=9)]+[cone(.022,.02,.12,(s*.035,.05,.1),K1,seg=7) for s in(-1,1)]+[ball((.024,.016,.03),(s*.035,.012,.115),K1 if s<0 else K2,seg=7) for s in(-1,1)]
cat+=[group('tail',(0,.1,-.14),[path([(0,0,0),(.02,.03,-.08),(.05,.1,-.13),(.05,.19,-.12)],.035,.035,K1)]),group('cat-head',(0,.29,.1),[ball((.075,.068,.068),(0,0,0),K1,seg=14),ball((.034,.03,.03),(.035,.025,.035),K2,seg=9),ball((.034,.024,.026),(0,-.022,.05),'#4a4450',seg=9),ball(.009,(0,-.008,.074),'#d98a92',seg=6)]+[cone(.003,.03,.055,(s*.042,.07,-.005),K1 if s<0 else K2,seg=5,rot=(0,0,s*-.2)) for s in(-1,1)]+[q for s in(-1,1) for q in(ball((.017,.017,.008),(s*.029,.012,.06),'#d9c25a',seg=8,emissive=.3),ball((.007,.013,.006),(s*.029,.012,.066),INK,seg=6))])]
ST=lambda k:(SX(k)-.0,F0+.27*(k+1)+.03,-.98);T['cat']=dict(center=list(ST(5)),revealOnInvite=True,glow=.9,touch=dict(type='nod',amp=.04,dur=1.),parts=[group('cat',ST(6),cat,rot=(0,pi/2,0))])
hopc=lambda n,p,ry,dur,h,e=():AC.__setitem__(n,dict(dur=dur,hop=h,targets=[mv('cat',p,(0,ry,0))]+list(e)))
hopc('c-down',ST(0),pi/2,4.2,6);C(at('The cat came down',.6),'cat','c-down');hopc('c-feet',(CX-.36,F0+.04,CZ+.42),2.3,2.4,3,[mv('cat-head',None,(.35,0,0))]);C(end('The cat came down',1.2),'cat','c-feet')
AC['count-1']=dict(dur=.7,targets=[mv('cat-head',None,(.4,.4,0))]);AC['count-2']=dict(dur=.7,targets=[mv('cat-head',None,(.4,-.3,0))]);AC['count-ok']=dict(dur=.8,targets=[mv('cat-head',None,(-.2,0,0))]);C(at('She counted'),'cat','count-1');C(at('She counted',.8),'cat','count-2');C(at('She counted',1.8),'cat','count-ok')
hopc('settle',(CX-.17,F0+.55,CZ+.37),.7,1.8,1,[mv('cat-head',(0,.24,.11),(.25,.3,0))]);hopc('c-watch',(CX,F0+.52,CZ),.2,2.,0,[mv('cat-head',(0,.29,.1),(0,.2,0))]);C(at('In the morning'),'cat','c-watch');hopc('c-sleep',(CX,F0+.5,CZ),.2,4.,0,[mv('cat-head',(0,.17,.13),(.35,.2,.2))]);C(end('Except the cat',.6),'cat','c-sleep')
# what he leaves
SPN=(DXC-.42,F0+.03,2.12);T['wooden-spoon']=dict(center=list(SPN),revealOnInvite=True,keepsake=True,touch=dict(type='pulse'),parts=[group('spoon',SPN,[ball((.075,.022,.055),(-.17,.012,0),'#c99a62',seg=14),ball((.05,.012,.036),(-.17,.028,0),'#a87a48',seg=11),path([(-.1,.012,0),(.24,.016,0)],.03,.022,'#c99a62'),ball(.018,(.245,.016,0),'#c99a62',seg=7)],rot=(0,.35,0))])
scenery=[dict(parts=pines,**{'with':'snow'}),dict(parts=[flakes],fall=dict(height=H_,speed=.34,drift=.22)),dict(parts=[st])]
n=lambda p,k:[p+str(i) for i in range(k)]
PLAY={no('It had been'):dict(type='paint',size=5.5,dabs=6),no('There was a road'):dict(type='touch'),no('And at the end'):dict(type='touch'),no('And it had its'):dict(type='touch'),no('It was warm'):dict(type='touch',do='open-up'),no("There'd been a pot"):dict(type='touch'),no("And now they'd"):dict(type='each',parts=n('stair-',7),notes=[659,587,523,440,392,330,294]),
 no('But there was one'):dict(type='each',parts=['dish','potatoes','beans','greens','fish','fork']),no('And a candle'):dict(type='touch'),no('The clock did'):dict(type='touch'),no('A long way up'):dict(type='touch'),no('The gate was'):dict(type='touch',do='gate-wide'),no('And somebody had swept'):dict(type='each',parts=n('step-',4)),no('He knocked'):dict(type='touch'),no("The door wasn't"):dict(type='touch',do='door-opens'),no('And he ate all'):dict(type='touch'),no('The cat came down'):dict(type='touch')}
K=lambda t,dur,pos,target,fov=46:dict(at=round(t,2),dur=dur,pos=r3(pos),target=r3(target),fov=fov)
INS=((0,2.15,6.9),(0,1.62,0),46);TAB=((.05,1.95,2.75),(-.12,1.3,.1),42)
CAM=[K(0,0,(1.1,5.2,27.),(0,1.4,4),50),K(at('And at the end',-1.6),6,(.6,3.0,15.5),(0,2.1,1),46),K(at('And it had its',-.6),5,(.35,2.5,8.6),(.15,2.05,1),46),K(at('It was warm',-.8),6,*INS),K(at("There'd been a pot",-1.),4,(-.75,2.0,2.5),(-.95,1.45,-.7),42),K(at("And now they'd",-1.8),4.5,(.5,2.25,4.3),(.42,1.75,-.9),42),K(at('But there was one',-1.8),4.4,(.12,2.05,1.95),(-.1,1.24,.2),38),K(at('Nobody in the house',-.5),7,*TAB),
 K(at('It snowed.',-1.2),7,*INS),K(at('The clock did',-1.6),4,(-.2,2.2,2.2),(KX,KY-.02,-1.2),40),K(at('A long way up',-3.3),5.6,(-1.5,2.5,32.),(.1,1.35,14.),46),K(at("He'd walked a long way",-.8),5,(-2.7,1.5,16.3),(.55,1.05,20.5),48),K(at("He'd got snow",-.3),5,(-1.15,1.45,16.5),(.45,1.17,18.6),42),K(end("He'd got snow",.6),4.2,(-.25,2.35,23.6),(.2,1.6,8.),46),
 K(at('The gate was',-3.2),4.6,(-1.5,2.3,11.6),(.2,.9,6.2),46),K(at('And somebody had swept',-.6),4.,(-.35,2.3,7.4),(.55,.65,2.6),44),K(at('He knocked',-4.),4.6,(-1.15,1.95,5.0),(.62,1.35,1.7),44),K(end('He sat down',-4.8),6,*INS),K(at('And he ate all',-1.6),5,(.25,1.95,4.3),(.3,1.5,.2),42),K(at('He had the little cake',-.4),5,(-.1,1.95,2.75),(.3,1.45,.2),42),K(at('The cat came down',-1.8),4.6,(.25,2.0,4.8),(.35,1.6,-.2),44),K(at('She looked at his',-.4),5,(-.3,1.35,3.5),(.42,1.0,.2),42),K(at('So she got on',1.),7,(-.1,1.75,3.6),(.3,1.45,.2),42),
 K(at('Nobody asked',.5),10,*INS),K(at('And he put the cat',4.6),7,(-.5,2.7,10.2),(.1,1.9,1),48),K(at('In the morning',-1.),7,(.05,2.1,5.4),(.0,1.55,0),46),K(at("And there'll be a clean",-.6),7,*TAB),K(at('Except the cat',-1.),7,(-.15,1.9,3.5),(.4,1.35,.1),42),K(at("The candle's gone",-1.6),7,*INS),K(at("He's left the spoon",-1.2),7,(.0,1.75,4.3),(.42,.72,2.0),42),K(end("He's left the spoon",1.),12,(.3,2.6,9.4),(.1,2.1,1),46),K(at("It's on."),22,(.75,3.6,17.),(0,2.2,1),46)]
if __name__=='__main__':out(dict(format='scene-format/1',sky='#17161f',fog=dict(color='#1a1922',near=26.,far=66.),light=dict(dir=[-.3,.75,.6],color='#d9c8a8',ambient='#4c5068'),camera=dict(keyframes=CAM),things=T,actions=AC,cues=sorted(CU,key=lambda c:c['at']),waitsUntil=end('The cat came down',.5),play={str(k):v for k,v in PLAY.items()},scenery=scenery,keepsakes={}),os.path.join(HERE,ID+'.json'))
