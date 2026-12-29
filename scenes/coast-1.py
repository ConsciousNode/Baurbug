#!/usr/bin/env python3
"""The place for "Counting the ropes": five floating houses, with the tide out. python3 scenes/coast-1.py
The times come from audio/counting-the-ropes.json, so if the voice changes, run this again."""
from parts import *
import os,random
HERE=os.path.dirname(os.path.abspath(__file__));ID='counting-the-ropes';J=json.load(open(f'{HERE}/../audio/{ID}.json'));LN=J['lines']
def ln(w,k=0):return [l for l in LN if l['words'].startswith(w)][k]
at=lambda w,d=0,k=0:round(ln(w,k)['at']+d,2);end=lambda w,d=0,k=0:round(ln(w,k)['until']+d,2);no=lambda w,k=0:ln(w,k)['n']
R=random.Random(11);r3=lambda v:[round(q,3) for q in v];pi=math.pi
def mv(part,pos=None,rot=None,scale=None):return dict(part=part,**({'pos':r3(pos)} if pos else {}),**({'rot':r3(rot)} if rot else {}),**({'scale':r3(scale)} if scale else {}))
T={};AC={};CU=[]
C=lambda t,thing,do:CU.append(dict(at=round(t,2),thing=thing,do=do))
def mix(a,b,f):
    p=lambda h:[int(h[i:i+2],16) for i in(1,3,5)]
    return '#%02x%02x%02x'%tuple(round(x+(y-x)*f) for x,y in zip(p(a),p(b)))
# the shore goes away from you, and bends
HX=[.0,.75,1.15,.95,.1];HZ=[0,-8.5,-17,-25.5,-34.5];BIG=3
def shore(z):                                                # where the middle of the houses is, at any z
    for (a,b),(c,d) in zip(list(zip(HZ,HX)),list(zip(HZ,HX))[1:]):
        if a>=z>=c:f=(a-z)/(a-c);f=f*f*(3-2*f);return b+(d-b)*f
    return HX[0] if z>0 else HX[-1]
FY=1.02                                                      # how high a floor is, with the tide out
WOOD,WOOD2,THATCH=['#a5825b','#97754f','#b08d65'],'#7c5f44','#b79a62'
def thatch(w,d,h,y,c=THATCH):
    """a steep roof, in three goes, each one hanging over the last"""
    out=[]
    for k,(f,g) in enumerate(((1,.0),(.72,.33),(.44,.64))):
        for s in(-1,1):
            L=math.hypot(w*.62*.42,h*.42);a=math.atan2(h,w*.62);out.append(box((L*1.25,.1,d*(1.12-.03*k)),(s*w*.62*(1-g-.17),y+h*(g+.17),0),mix(c,'#6e5a3a',.12*k+.04),rot=(0,0,-s*a)))
    out.append(cone(.075,.075,d*1.16,(0,y+h*.99,0),mix(c,'#5b4a30',.35),seg=8,rot=(pi/2,0,0)));return out
def platform(i,w=2.0,d=1.9):
    x,z=HX[i],HZ[i];b=[]
    for k in range(7):b.append(box((w/7-.02,.07,d+.7),(x-w/2+(k+.5)*w/7,FY-.035,z+.3),WOOD[k%3]))
    for s in(-1,1):b+=[cone(.17,.17,d+.8,(x+s*w*.34,FY-.24,z+.3),'#6d5a4a',seg=10,rot=(pi/2,0,0)),box((.09,.11,d+.6),(x+s*w*.34,FY-.02,z+.3),WOOD2)]
    for s in(-1,1):
        for t in(-1,1):b+=[cone(.06,.075,FY-.3,(x+s*w*.34,(FY-.3)/2,z+.3+t*d*.42),WOOD2,seg=7),box((.5,.07,.12),(x+s*w*.34,FY-.42,z+.3+t*d*.42),WOOD2)]
    b+=[cone(.035,.045,2.1,(x+s*(w/2+.09),1.05,z-d*.4),WOOD2,seg=7) for s in(-1,1)]    # the poles it slides up
    if i!=4:                                                 # a short ladder
        lx=x+w*.27;b+=[box((.045,1.14,.045),(lx+s*.16,.53,z+d/2+.86),WOOD2,rot=(-.28,0,0)) for s in(-1,1)]+[box((.3,.035,.05),(lx,.2+.24*k,z+d/2+.95-.07*k),WOOD[k%3]) for k in range(4)]
    return b
T['houses']=dict(center=[.3,1,-6],glow=.7,touch=dict(type='pulse'),parts=[group('float-%d'%i,(0,0,0),platform(i,2.7 if i==BIG else 2.0,2.1 if i==BIG else 1.9)) for i in range(5)])
def hut(i,w,d,h,wall,roofc=THATCH,rh=1.15):
    """walls and a roof, with the front towards +z"""
    x,z=HX[i],HZ[i];b=[];n=int(w/.17)
    for k in range(n):b.append(box((w/n-.012,h,.05),(-w/2+(k+.5)*w/n,FY+h/2,d/2),mix(wall,'#2c2530',.07*(k%3))))
    b+=[box((w,h,.05),(0,FY+h/2,-d/2),wall),box((.05,h,d),(-w/2,FY+h/2,0),wall),box((.05,h,d),(w/2,FY+h/2,0),mix(wall,'#2c2530',.1))]
    b+=[box((.08,h+.06,.08),(s*w/2,FY+h/2,d/2),WOOD2) for s in(-1,1)]
    tri=[box((w*(1-(k+.5)/16)*1.02,rh/16+.005,.045),(0,FY+h+rh*(k+.5)/16,d/2-.02),mix(wall,'#2c2530',.16+.05*(k%2))) for k in range(16)]
    return b+tri+thatch(w,d,rh,FY+h,roofc)
def window(x,y,z,w,h,lit,frame='#7c5f44',em=.72):
    b=[box((w,h,.03),(x,y,z),'#f2b660' if lit else '#3d3a48',**({'emissive':em} if lit else {}))]
    return b+[box((w+.09,.05,.06),(x,y+s*(h/2+.02),z+.01),frame) for s in(-1,1)]+[box((.05,h+.09,.06),(x+s*(w/2+.02),y,z+.01),frame) for s in(-1,1)]
def at_house(i,ch):return group('hut-%d'%i,(HX[i],0,HZ[i]),ch)
DOOR=lambda x,z,c:[box((.42,.84,.05),(x,FY+.42,z),c),box((.5,.05,.07),(x,FY+.87,z),WOOD2)]+[box((.045,.86,.07),(x+s*.23,FY+.43,z),WOOD2) for s in(-1,1)]+[ball(.022,(x+.14,FY+.42,z+.035),'#d8b96c',seg=7)]
leafy=lambda x,y,z,s=1,c='#6f9a5c':[ball((.13*s,.09*s,.11*s),(x+a*s,y+b*s,z+e*s),mix(c,'#3f6a4a',f),seg=8) for a,b,e,f in((0,0,0,0),(.12,.05,.02,.3),(-.11,.03,.03,.5),(.03,.11,-.02,.15))]
# one: asleep already
h1=hut(0,1.62,1.45,.98,'#b8705a')+DOOR(.33,.75,'#7f4a40')+[box((.17,.4,.035),(-.37+s*.095,FY+.58,.76),'#8c9a76',rot=(0,s*.06,0)) for s in(-1,1)]+[box((.46,.05,.07),(-.37,FY+.36,.77),WOOD2)]+[box((.012,.012,.02),(-.37,FY+.58,.785),INK)]
h1+=[cone(.09,.07,.14,(-.7,FY+.07,.95),'#a0664c',seg=10)]+leafy(-.7,FY+.2,.95,.8)+[path([(-.8,FY+1.22,.86),(-.45,FY+1.14,.9),(0,FY+1.12,.91),(.45,FY+1.14,.9),(.8,FY+1.22,.86)],.012,.012,'#d9cba8')]+[box((.11,.15,.012),(x,FY+1.05,.91),c,rot=(0,0,r)) for x,c,r in((-.5,'#d9b25a',.05),(-.32,'#6f93b8',-.04),(-.1,'#d98aa8',.0),(.14,'#e6dcc2',.03),(.36,'#7aa06b',-.05))]
T['house-one']=dict(center=[HX[0],1.7,HZ[0]],glow=.5,idle=dict(type='sway',amp=.0025,speed=.5),touch=dict(type='sway',amp=.005,dur=2.),parts=[dict(at_house(0,h1),fixed=True)])
# two: somebody washing a bowl
who=[ball((.115,.12,.1),(0,.3,0),'#a87352',seg=14),ball((.125,.09,.11),(0,.36,-.015),'#3a2c2c',seg=12),ball(.05,(.09,.44,-.02),'#3a2c2c',seg=8),ball((.16,.17,.1),(0,.07,0),'#5f9a8c',seg=12)]+[ball((.011,.014,.01),(s*.04-.015,.305,.096),INK,seg=6) for s in(-1,1)]+[path([(-.035,.262,.094),(-.013,.254,.099),(.012,.262,.095)],.009,.009,'#5f3528')]
WX2,WY2=-.3,FY+.62
h2=hut(1,1.7,1.45,1.02,'#5f8f94',mix(THATCH,'#a58055',.4))+DOOR(.5,.75,'#c9a35e')+window(WX2,WY2,.735,.66,.56,False)+[group('pane',(WX2,WY2,.757),[box((.65,.55,.03),(0,0,0),'#f2b660',emissive=.72)])]
h2+=[box((.8,.05,.2),(WX2,WY2-.32,.85),WOOD[0]),group('washer',(WX2-.02,WY2-.27,.8),who),lathe([(.05,0),(.12,.03),(.16,.09),(.15,.095),(.1,.045),(.01,.02)],(WX2+.02,WY2-.29,.93),'#e6dcc6',seg=16),
    group('arm',(WX2-.17,WY2-.16,.86),[path([(0,0,0),(.05,-.03,.05),(.12,-.05,.08)],.05,.05,'#5f9a8c'),ball(.036,(.14,-.05,.085),'#a87352',seg=8)]),group('wave',(WX2+.14,WY2-.16,.86),[path([(0,0,0),(.02,.07,.02),(.035,.15,.03)],.05,.05,'#5f9a8c'),ball(.038,(.04,.19,.035),'#a87352',seg=8)],rot=(.9,0,-.4))]
h2+=[path([(.86,FY+.1,.8),(.9,FY+.75,.78)],.03,.03,WOOD2)]+[ball((.05,.09,.05),(.88,FY+.2+.13*k,.82),c,seg=8) for k,c in enumerate(('#c96f4a','#d9a24e','#c96f4a','#8a5a7a'))]
T['house-two']=dict(dimTo=.5,center=[HX[1],1.7,HZ[1]],glow=.5,idle=dict(type='sway',amp=.002,speed=.6),touch=dict(type='sway',amp=.005,dur=2.),parts=[at_house(1,h2)])
AC['scrub']=dict(dur=3.,hop=5,targets=[mv('arm',(WX2-.13,WY2-.17,.87))]);AC['wave']=dict(dur=.7,targets=[mv('wave',None,(0,0,-.35))]);AC['wave-back']=dict(dur=.45,targets=[mv('wave',None,(0,0,.45))]);AC['wave-down']=dict(dur=1.2,targets=[mv('wave',None,(.9,0,-.4))]);AC['go-to-bed']=dict(dur=3.5,targets=[mv('pane',None,None,(.02,.02,.02)),mv('washer',(WX2+.5,WY2-.5,.45)),mv('arm',None,None,(.02,)*3),mv('wave',None,None,(.02,)*3)])
C(end('In the second house',-1.8),'house-two','scrub');t=at('They wave');[C(t+.1+.5*k,'house-two','wave' if k%2==0 else 'wave-back') for k in range(6)];C(t+3.4,'house-two','wave-down');C(at("The bowl's been"),'house-two','go-to-bed')
# three: a small light, down near the floor
h3=hut(2,1.55,1.4,.96,'#d2b27c',mix(THATCH,'#7f9a5a',.35))+DOOR(-.38,.725,'#5f7f9a')+window(.34,FY+.2,.73,.36,.26,True,em=.8)+window(.34,FY+.66,.73,.36,.26,False)
h3+=[cone(.015,.015,.36,(.86,FY+.75,.75),WOOD2,seg=5),box((.17,.03,.03),(.86,FY+.93,.75),WOOD2)]+[ball((.025,.05,.012),(.86+s*.06,FY+.85-.03*(s+1),.75),c,seg=7) for s,c in((-1,'#d98aa8'),(0,'#e8c46a'),(1,'#6f93b8'))]
DK='#2b2536';dark=group('dark',(.42,FY-.32,1.33),[lathe([(.24,0),(.25,.03),(.2,.13),(.15,.27),(.12,.37),(.07,.44),(.01,.46)],(0,0,0),DK,seg=18,emissive=.55),ball((.3,.02,.2),(.03,.012,.04),DK,seg=16,emissive=.5)]+[path([(s*.055-.026,.335,.115),(s*.055,.326,.128),(s*.055+.026,.335,.115)],.011,.011,'#b9a9d6',emissive=.7) for s in(-1,1)],scale=(.02,.02,.02))   # it's got its hands in its lap
T['house-three']=dict(center=[HX[2],1.6,HZ[2]],glow=.5,idle=dict(type='sway',amp=.002,speed=.55),touch=dict(type='sway',amp=.005,dur=2.),parts=[at_house(2,h3+[dark])])
AC['dark-sits']=dict(dur=2.6,targets=[mv('dark',(.42,FY,1.12),None,(1,1,1))]);C(at("So the dark's agreed",.6),'house-three','dark-sits')
# four: nine of them
h4=hut(3,2.3,1.6,1.05,'#a3627e',mix(THATCH,'#9a6a4a',.3),1.35)+DOOR(.0,.83,'#d9b25a')+window(-.72,FY+.6,.83,.42,.42,True)+window(.72,FY+.6,.83,.42,.42,True)+window(-.36,FY+1.32,.82,.24,.24,True)+window(.2,FY+1.32,.82,.24,.24,True)+window(-.08,FY+1.78,.82,.2,.2,True)
T['house-four']=dict(center=[HX[3],1.9,HZ[3]],glow=.5,idle=dict(type='sway',amp=.0015,speed=.45),touch=dict(type='sway',amp=.004,dur=2.),parts=[dict(at_house(3,h4),fixed=True)])
SC=['#c2553f','#5a86dc','#7aa06b','#d9a24e','#b77aa0','#4f7d86','#d98aa8','#8a6fb8','#e0c890'];SS=[1.15,1.1,1.0,1.0,.9,.8,.72,.6,.42]
shoe=lambda x,s,c:[ball((.05*s,.028*s,.092*s),(x,.03*s,0),c,seg=9),ball((.036*s,.02*s,.05*s),(x,.05*s,-.026*s),INK,seg=8),path([(x-.045*s,.045*s,.03*s),(x,.066*s,.04*s),(x+.045*s,.045*s,.03*s)],.02*s,.012*s,mix(c,'#ffffff',.35))]
sx=[-.78+.39*k for k in range(5)]+[-.58+.39*k for k in range(4)];T['shoes']=dict(center=[HX[3],FY+.05,HZ[3]+1.2],glow=.9,touch=dict(type='pulse'),parts=[group('pair-%d'%k,(HX[3]+x,FY,HZ[3]+(1.5 if k<5 else 1.18)),shoe(-.058*s,s,c)+shoe(.058*s,s,c),rot=(0,R.uniform(-.2,.2),0),scale=(1.45,1.45,1.45)) for k,(x,s,c) in enumerate(zip(sx,SS,SC))])
# five: hers. It's up on longer legs, because of the ladder
UP=1.02;h5=hut(4,1.55,1.4,.95,'#7f8f5a',mix(THATCH,'#8a7a5a',.3))+DOOR(-.36,.725,'#b5563f')+window(.34,FY+.55,.73,.36,.36,True)+[cone(.075,.06,.12,(.72,FY+.06,1.0),'#a0664c',seg=10)]+leafy(.72,FY+.18,1.0,.75,'#8aa35c')
LX,LZ=HX[4]-.36,HZ[4]+1.62;rung=lambda k:(LX,.22+k*(FY+UP-.22)/9.,LZ+.78-.78*(k/9.))
for q in T['houses']['parts'][4]['children']:q['pos'][1]+=UP
T['houses']['parts'][4]['children']+=[cone(.07,.09,UP+.35,(HX[4]+s*.68,(UP+.35)/2,HZ[4]+.3+t*.8),WOOD2,seg=7) for s in(-1,1) for t in(-1,1)]+[box((1.4,.06,.06),(HX[4],.62,HZ[4]+1.1),WOOD2,rot=(0,0,.42)),box((1.4,.06,.06),(HX[4],.62,HZ[4]+1.12),WOOD2,rot=(0,0,-.42))]
T['house-five']=dict(center=[HX[4],2.6,HZ[4]],glow=.5,idle=dict(type='sway',amp=.0015,speed=.5),touch=dict(type='sway',amp=.004,dur=2.),parts=[group('hut-4',(HX[4],UP,HZ[4]),h5),path([(LX-.2,.02,LZ+.86),(LX-.2,FY+UP+.35,LZ-.12)],.05,.05,WOOD2),path([(LX+.2,.02,LZ+.86),(LX+.2,FY+UP+.35,LZ-.12)],.05,.05,WOOD2)]+[group('rung-%d'%k,rung(k),[box((.42,.045,.075),(0,0,0),[ '#c79f70','#b98f63','#d2ad7c'][k%3])]) for k in range(9)])
# the posts, and the ropes
PP=[(HX[i]-1.3,HZ[i]+3.05) for i in range(5)];PH=.92;QQ=[(HX[i]-(1.28 if i==BIG else .95),(FY+(UP if i==4 else 0))+.02,HZ[i]+1.22) for i in range(5)]
T['ropes']=dict(center=[PP[0][0],.6,PP[0][1]],glow=.9,touch=dict(type='pulse'),parts=[dict(fixed=True,**group('post-%d'%i,(x,0,z),[cone(.085,.1,1.12,(0,.56,0),'#8a6a4a',seg=10),ball((.092,.04,.092),(0,1.12,0),'#a07e58',seg=10),cone(.115,.115,.09,(0,PH,0),'#c9ad7c',seg=10),cone(.112,.112,.05,(0,PH-.08,0),'#b89a68',seg=10)])) for i,(x,z) in enumerate(PP)])
def rope(i,cols,sag=.3,bits=(),lump=0,ends=.034,seed=0):
    """two strands, twisted, from the post to the house. cols: (from, to, colour, colour)"""
    q=random.Random(seed);(x0,z0),(x1,y1,z1)=PP[i],QQ[i];n=46;P=[]
    for k in range(n+1):
        f=k/n;P.append((x0+(x1-x0)*f,PH+(y1-PH)*f-sag*4*f*(1-f),z0+(z1-z0)*f))
    out=[]
    for m,(a,b,c,d) in enumerate(cols):
        ch=[]
        for k in range(int(a*n),max(int(a*n)+1,int(b*n))):
            u=[P[k+1][j]-P[k][j] for j in range(3)];L=math.hypot(*u);r=ends*(1.22+(q.random()-.5)*lump);yaw=math.atan2(u[0],u[2]);pit=-math.atan2(u[1],math.hypot(u[0],u[2]))
            mid=[(P[k][j]+P[k+1][j])/2 for j in range(3)];ch.append(ball((r*.98,r*.98,L*.98),(mid[0]-x0,mid[1]-PH,mid[2]-z0),(c,d)[k%2],seg=9,rot=(pit+.42,yaw+.5,0)))
        out.append(group('bit-%d'%m,(0,0,0),ch))
    return P,group('rope-%d'%i,(x0,PH,z0),out+[dict(b) for b in bits])
def ropething(name,i,made,**k):P,g_=made;T[name]=dict(center=[round(v,3) for v in P[20]],glow=1.,touch=dict(type='sway',amp=.004,dur=1.5),parts=[g_],**k);return P
P1=ropething('rope-one',0,rope(0,[(0,.3,'#c9b07e','#b89c68'),(.3,.7,'#8a7350','#77623f'),(.7,1,'#7f97a8','#c9b891')]))
P2=ropething('rope-two',1,rope(1,[(0,1,'#9a8a6a','#7d7f74')],sag=.38,bits=[group('drip-%d'%k,(0,0,0),[ball((.016,.026,.016),(0,0,0),'#9cc3d6',seg=7,emissive=.4)]) for k in range(3)]))
def onrope(P,f,dy=0):p=P[int(f*(len(P)-1))];return p[0],p[1]+dy,p[2]
def rel(i,p):return (p[0]-PP[i][0],p[1]-PH,p[2]-PP[i][1])
DR=[.34,.5,.66]
for k,f in enumerate(DR):T['rope-two']['parts'][0]['children'][1+k]['pos']=r3(rel(1,onrope(P2,f,-.06)))
AC['drip']=dict(dur=1.1,targets=[mv('drip-%d'%k,rel(1,(onrope(P2,f)[0],.03,onrope(P2,f)[2]))) for k,f in enumerate(DR)]);AC['drip-back']=dict(dur=.1,targets=[mv('drip-%d'%k,rel(1,onrope(P2,f,-.06)),None,(.02,)*3) for k,f in enumerate(DR)])
C(at("It's a bit damp",.5),'rope-two','drip');C(at("It's a bit damp",1.7),'rope-two','drip-back')
NEW=['#d9654a','#e0b050','#6fa06b','#5a86c8','#e8dcc0','#b06fa0','#4f9a94','#d98aa8']
cols=[(k/8,(k+1)/8,c,mix(c,'#ffffff',.25)) for k,c in enumerate(NEW)];P3=ropething('rope-three',2,rope(2,cols,sag=.26))
bb=rel(2,onrope(P3,.81));baby=T['rope-three']['parts'][0]['children'][6]                                  # you can see which bit
baby['children']+=[ball((.05,.045,.05),(bb[0]+a,bb[1]+b,bb[2]+c),q,seg=8) for a,b,c,q in((0,.01,0,'#4f9a94'),(.02,.045,.05,'#f0a0b8'),(-.02,-.02,.06,'#8fd0c4'),(.01,.03,-.06,'#f0a0b8'))]+[path([(bb[0],bb[1],bb[2]),(bb[0]+.05,bb[1]-.09,bb[2]+.02),(bb[0]+.02,bb[1]-.17,bb[2]+.05)],.02,.02,'#f0a0b8'),path([(bb[0],bb[1],bb[2]),(bb[0]-.05,bb[1]-.07,bb[2]+.03),(bb[0]-.1,bb[1]-.11,bb[2])],.02,.02,'#8fd0c4')]
P4=ropething('rope-four',3,rope(3,[(0,1,'#b59a6a','#a3875a')],sag=.32));kk=rel(3,onrope(P4,.42))
T['rope-four']['parts'][0]['children'].append(group('knot',kk,[path([(math.cos(a)*.085*(1+.25*math.sin(2*a+o)),math.sin(a*1.0)*.075+.02*math.cos(3*a),math.sin(a*2+o)*.05) for a in [j*2*pi/18 for j in range(19)]],.045,.045,c) for o,c in((0,'#b59a6a'),(1.6,'#c4ab7c'),(3.1,'#9a7f52'))]))
P5=ropething('rope-five',4,rope(4,[(0,.45,'#c4a06a','#a88452'),(.45,1,'#a08a66','#8a7550')],sag=.36,lump=1.1))
bumps=[rel(4,onrope(P5,f)) for f in(.12,.22,.31,.4)];T['rope-five']['parts'][0]['children'][0]['children']+=[ball((.052,.048,.055),b,'#b8925c',seg=8) for b in bumps]
# the ground, and the wet, and the sea
def ribbon(off,w,y,h,color,z0=14,z1=-60,**k):return path([(shore(z)+off,y,z) for z in [z0+(z1-z0)*i/22 for i in range(23)]],w,h,color,**k)
sand=[ribbon(-9,24.6,-.06,.1,'#857c70')]+[ball((.055,.012,.085),(shore(z)-1.62+(.09 if k%2 else -.09)+R.uniform(-.03,.03),-.008,z),'#6e665f',seg=8) for k,z in enumerate([8-j*.36 for j in range(125)])]
mud=[ribbon(2.75,2.4,-.055,.1,'#766f68'),ribbon(3.4,2.0,-.05,.1,'#66666a')]
SEA='#2f6278'
T['sea']=dict(center=[4.4,0,-4],glow=.45,idle=dict(type='bob',amp=.012,speed=.55),touch=dict(type='pulse'),parts=[ribbon(21.4,36,-.07,.12,SEA,emissive=.12),group('foam',(0,0,0),[path([(shore(z)+3.42+.16*math.sin(z*.9),.0,z) for z in [13-i*.9 for i in range(70)]],.13,.05,'#cfe0de',emissive=.25)]),group('foam-two',(0,0,0),[path([(shore(z)+4.6+.2*math.sin(z*.6+1),.0,z) for z in [13-i*1.1 for i in range(56)]],.09,.04,'#7fb0ba',emissive=.2)]),
    group('foam-three',(0,0,0),[path([(shore(z)+6.4+.3*math.sin(z*.45+2),.0,z) for z in [13-i*1.3 for i in range(48)]],.09,.04,'#5f94a4',emissive=.15)])]+[path([(9+R.random()*14,.0,z),(9.6+R.random()*14,.0,z-.5)],.05,.03,'#5a8fa0') for z in range(8,-40,-3)])
AC['in']=dict(dur=3.8,targets=[dict(part=None,pos=[-.75,.02,0])]);AC['out']=dict(dur=4.4,targets=[dict(part=None,pos=[0,0,0])])
C(at("It hadn't gone far",.5),'sea','in');C(at("It hadn't gone far",4.),'sea','out')
C(at('The sea breathes in'),'sea','in');C(at('And out.'),'sea','out')
# and at the end it comes up, and fetches them
AC['tide']=dict(dur=32.,targets=[dict(part=None,pos=[-4.3,.17,0])]);C(at('In.'),'sea','tide')
LIFT=.2;ups=dict(targets=[dict(part=None,pos=[0,LIFT,0])]);AC['float']=dict(dur=20.,**ups);AC['down-a-bit']=dict(dur=7.,targets=[dict(part=None,pos=[0,LIFT*.62,0])]);AC['up-a-bit']=dict(dur=6.,targets=[dict(part=None,pos=[0,LIFT*1.25,0])])
FL=['houses','house-one','house-two','house-three','house-four','shoes'];tf=at("You're tied on",-6)
for k,q in enumerate(FL):
    C(tf,q,'float');C(at('In.',0,1),q,'up-a-bit');C(at('And out.',0,1 if len([l for l in LN if l['words'].startswith('And out.')])<3 else 2),q,'down-a-bit')
for i,q in enumerate(('rope-one','rope-two','rope-three','rope-four')):
    AC['rise-%d'%i]=dict(dur=20.,targets=[mv('rope-%d'%i,None,(LIFT/1.85,0,0))]);C(tf,q,'rise-%d'%i)
# her, and her lamp
SK='#a36f4e';SH='#4f6f9a';old=[lathe([(.23,0),(.25,.03),(.215,.3),(.165,.52),(.13,.6),(.01,.63)],(0,0,0),'#8a4f5c',seg=18),lathe([(.235,.34),(.24,.4),(.19,.58),(.12,.7),(.06,.72)],(0,0,.0),SH,seg=18),box((.03,.26,.014),(.05,.44,.215),mix(SH,'#ffffff',.18),rot=(.12,0,.1)),path([(-.15,.62,.15),(0,.52,.21),(.15,.62,.15)],.03,.03,'#e0c27c')]
old+=[ball((.055,.03,.085),(s*.09,.025,.06),'#5b4335',seg=8) for s in(-1,1)]
head=group('her-head',(0,.83,.06),[ball((.135,.135,.13),(0,0,0),SK,seg=18),ball((.145,.125,.135),(0,.035,-.028),'#d8d3cc',seg=16),ball((.062,.058,.06),(0,.135,-.11),'#d8d3cc',seg=10),ball((.026,.022,.026),(0,-.015,.13),mix(SK,'#c2553f',.2),seg=8)]+[ball((.013,.016,.01),(s*.05,.02,.121),INK,seg=7) for s in(-1,1)]+[path([(s*.075,.055,.1),(s*.05,.062,.113),(s*.028,.056,.12)],.01,.01,'#cfc9c0') for s in(-1,1)]+[path([(-.04,-.055,.115),(0,-.068,.122),(.04,-.055,.115)],.01,.01,'#6e3f30')]+[ball((.03,.02,.012),(s*.08,-.035,.097),mix(SK,'#d8574a',.35),seg=7,rot=(0,s*.7,0)) for s in(-1,1)],rot=(.1,0,0))
armr=group('arm-lamp',(-.17,.6,.04),[path([(0,0,0),(-.05,-.13,.07),(-.04,-.17,.2)],.075,.075,SH),ball(.04,(-.04,-.17,.235),SK,seg=9),group('hold',(-.04,-.2,.24),[])])
arml=group('arm-hand',(.17,.6,.04),[path([(0,0,0),(.03,-.12,.06),(.0,-.15,.2)],.075,.075,SH),ball(.042,(0,-.15,.235),SK,seg=9)],rot=(.35,0,0))
SPOT=[(x-.36,0,z+.3) for x,z in PP];FACE=[math.atan2(P[14][0]-s[0],P[14][2]-s[2]) for P,s in zip((P1,P2,P3,P4,P5),SPOT)]
W0=(-1.95,0,5.8)
T['woman']=dict(center=[W0[0],.6,W0[2]],glow=.8,idle=dict(type='breathe',amp=.004,speed=1.),touch=dict(type='nod',amp=.03,dur=1.2),parts=[group('her',W0,old+[head,armr,arml],rot=(0,pi-.5,0))])
T['lamp']=dict(center=[W0[0],.4,W0[2]],attachTo='woman',attachPart='hold',idle=dict(type='glow',amp=.06,speed=.9),touch=dict(type='pulse'),parts=[group('lamp',(0,0,0),[path([(-.045,-.06,0),(-.03,.0,0),(.03,.0,0),(.045,-.06,0)],.012,.012,'#6b5236'),cone(.03,.07,.05,(0,-.07,0),'#6b5236',seg=10),ball((.058,.072,.058),(0,-.15,0),'#ffd687',seg=12,emissive=.95),cone(.07,.06,.035,(0,-.225,0),'#6b5236',seg=10)]+[box((.01,.15,.01),(math.cos(a)*.062,-.15,math.sin(a)*.062),'#6b5236') for a in [j*pi/2+.4 for j in range(4)]])])
def her(name,p,ry,dur,hop,extra=()):AC[name]=dict(dur=dur,hop=hop,targets=[mv('her',p,(0,ry,0))]+list(extra))
REACH=[mv('arm-hand',None,(-.55,.0,0)),mv('her-head',None,(.22,.1,0))];REST=[mv('arm-hand',None,(.35,0,0)),mv('her-head',None,(.1,0,0))]
her('start',(-1.75,0,4.3),pi-.12,5.6,9,REST);C(at("She's done it a great",.2),'woman','start')
for i in range(5):her('to-%d'%i,SPOT[i],FACE[i],2.6 if i==0 else 3.2,5 if i==0 else 9,REACH)
AC['walk-off']=0;del AC['walk-off']
C(at('She puts her hand on the first',-1.6),'woman','to-0')
def onwards(i,t):                                            # off along the path to the next one
    x=lambda f:(PP[i-1][0]+(PP[i][0]-PP[i-1][0])*f-.35,0,PP[i-1][1]+(PP[i][1]-PP[i-1][1])*f);her('go-%d'%i,x(.62),pi+math.atan2(PP[i-1][0]-PP[i][0],8.5)*-1,5.,13,REST);C(t,'woman','go-%d'%i);
onwards(1,at('In the first house',.6));C(at('She puts her hand on the second',-1.7),'woman','to-1')
her('lift-lamp',SPOT[1],FACE[1]-.35,1.,0,[mv('arm-lamp',None,(-1.0,0,0)),mv('arm-hand',None,(.35,0,0)),mv('her-head',None,(-.12,0,0))]);her('lower',SPOT[1],FACE[1]-.35,1.4,0,[mv('arm-lamp',None,(0,0,0))]);C(at('They wave',1.5),'woman','lift-lamp');C(end('They wave',.4),'woman','lower')
onwards(2,at('The third rope',-2.6));C(at('The third rope',.2),'woman','to-2');onwards(3,at('Behind the houses',-.5));C(at('The fourth rope',-2.),'woman','to-3');her('see-shoes',(SPOT[3][0]+.2,0,SPOT[3][2]-.5),FACE[3]-.1,2.2,4,REST);C(at("It's a big house",.4),'woman','see-shoes');onwards(4,at("That's everybody",1.4));C(at('The last rope',-1.4),'woman','to-4')
for w,k in(("Her grandmother",0),("Nobody's tried",0),("She made this end",0)):pass
her('lamp-down',(SPOT[4][0],0,SPOT[4][2]),FACE[4]-.5,2.2,0,[mv('arm-lamp',(-.19,.34,.1),(.1,0,0)),mv('arm-hand',None,(.35,0,0)),mv('her-head',(0,.82,.04),(-.62,0,0))]);C(at('She puts the lamp down'),'woman','lamp-down')
her('pick-up',(LX,0,LZ+1.25),pi,4.6,7,[mv('arm-lamp',(-.17,.6,.04),(0,0,0)),mv('her-head',(0,.83,.06),(.0,0,0))]);C(at('And out.',2.2),'woman','pick-up')
TOP=(LX+.28,FY+UP,LZ-.35);AC['climb']=dict(dur=6.2,hop=9,targets=[],also=dict(woman=[mv('her',TOP,(0,pi,0))]));her('turn',TOP,pi*2-.55,1.8,2,[mv('arm-hand',(.17,.6,.04),(-1.3,.0,0)),mv('her-head',None,(-.05,0,0))]);C(at('And then she does the last'),'woman','turn')
# the long line, from house to house to house
EV=[(HX[i]+(-1.02 if i!=BIG else -1.33),FY+(1.02 if i!=BIG else 1.1)+(UP if i==4 else 0),HZ[i]+.95) for i in range(5)];ln_=[]
line=[(HX[0]-1.05,FY+1.,9.)]+EV
for a,b in zip(line,line[1:]):
    m=16;ln_.append([(a[0]+(b[0]-a[0])*k/m,a[1]+(b[1]-a[1])*k/m-.42*4*(k/m)*(1-k/m)*(abs(b[2]-a[2])/9),a[2]+(b[2]-a[2])*k/m) for k in range(m+1)])
bell=lambda n,p:group(n,p,[cone(.006,.006,.12,(0,-.06,0),'#d9cba8',seg=5),cone(.03,.075,.12,(0,-.17,0),'#d9b25a',seg=12,emissive=.3),ball(.02,(0,-.24,0),'#8a6a35',seg=7)])
T['bell-rope']=dict(center=[EV[4][0],EV[4][1]-.1,EV[4][2]],revealOnInvite=False,glow=1.,touch=dict(type='pulse'),sound=dict(kind='chime',cooldown=3.,freq=784.),parts=[group('line',(0,0,0),[path(p,.028,.028,'#d9cba8') for p in ln_])]+[bell('bell-%d'%i,EV[i]) for i in range(5)]+[group('pull',(TOP[0]+.02,EV[4][1],EV[4][2]-.0),[path([(-.02,0,0),(.0,-.3,.02),(-.01,-.62,.0)],.026,.026,'#d9cba8'),ball(.045,(-.01,-.66,0),'#c2553f',seg=9)])])
T['bell-rope']['parts'][-1]['pos']=r3((EV[4][0]+.04,EV[4][1],EV[4][2]));tug=lambda a,w=range(5):[mv('bell-%d'%i,None,(0,0,a*(1 if i%2 else -1))) for i in w]
AC['tug']=dict(dur=.5,targets=[mv('pull',(EV[4][0]+.04,EV[4][1]-.22,EV[4][2]))]+tug(.55));AC['tug-off']=dict(dur=.7,targets=[mv('pull',(EV[4][0]+.04,EV[4][1],EV[4][2]))]+tug(-.35));AC['settle']=dict(dur=1.4,targets=tug(0))
C(end('She takes hold',.0),'bell-rope','settle');tg=at('And she gives it one pull',.3)
for t0 in(tg,end('And a long way down',-1.1)):
    for k,q in enumerate(('tug','tug-off','settle')):C(t0+[0,.55,1.2][k],'bell-rope',q)
her('pull-it',TOP,pi*2-.55,.5,0,[mv('arm-hand',None,(-.75,0,0))]);her('let-go',TOP,pi*2-.55,1.2,0,[mv('arm-hand',None,(-1.2,0,0))]);C(tg,'woman','pull-it');C(tg+.7,'woman','let-go');her('go-in',(HX[4]-.36,FY+UP,HZ[4]+.86),pi,3.2,4,[mv('arm-hand',None,(.35,0,0))]);C(at("So that's all right"),'woman','go-in');her('gone',(HX[4]-.36,FY+UP,HZ[4]-.2),pi,2.6,3);C(at("So that's all right",3.2),'woman','gone')
# the frogs, in the wet
def frog(n,p,s,ry,c):
    b=[ball((.13,.085,.13),(0,.085,0),c,seg=14),ball((.1,.05,.07),(0,.07,.09),mix(c,'#e8e0b8',.5),seg=10)]
    for q in(-1,1):b+=[ball((.04,.045,.04),(q*.065,.165,.055),c,seg=9),ball((.024,.028,.018),(q*.072,.17,.086),'#e8d27a',seg=8),ball((.017,.01,.008),(q*.074,.17,.102),INK,seg=7),ball((.07,.045,.09),(q*.12,.05,-.03),mix(c,'#2c4a3a',.2),seg=9),ball((.05,.016,.045),(q*.12,.012,.09),mix(c,'#2c4a3a',.1),seg=7)]
    b.append(group(n+'-puff',(0,.06,.115),[ball((.075,.065,.06),(0,0,0),'#e6dfae',seg=11)],scale=(.35,.35,.35)));return group(n,p,b,rot=(0,ry,0),scale=(s,s,s))
MX,MZ=-6.1,-12.6;FR=[(-.15,.08,1.25,1.5,.1,'#7fae5a'),(-.85,.06,.1,1.25,.35,'#5f9a6a'),(.75,.06,-.1,1.3,-.35,'#94b25a'),(-.2,.05,-1.05,1.1,.1,'#6fa58a'),(.9,.05,-1.6,.95,-.2,'#8aa85a')]
T['frogs']=dict(center=[MX,.2,MZ],glow=.9,crowd=['frog-%d'%i for i in range(5)],touch=dict(type='pulse'),parts=[frog('frog-%d'%i,(MX+x,y,MZ+z),s,ry,c) for i,(x,y,z,s,ry,c) in enumerate(FR)])
def croak(i,t):
    x,y,z,s,ry,c=FR[i];AC['puff-%d'%i]=dict(dur=.35,targets=[mv('frog-%d-puff'%i,None,None,(1.25,)*3)]);AC['unpuff-%d'%i]=dict(dur=.4,targets=[mv('frog-%d-puff'%i,None,None,(.35,)*3)]);C(t,'frogs','puff-%d'%i);C(t+.42,'frogs','unpuff-%d'%i)
[croak(0,at('One goes first',d)) for d in(.4,1.5,2.6)]
for r in range(6):
    for i in range(5):croak(i,at('And then all of them')+.1+r*1.35+i*.23)
AC['f-low']=dict(dur=6.,targets=[mv('frog-%d'%i,(MX+x,y-.03,MZ+z)) for i,(x,y,z,s,ry,c) in enumerate(FR)]);C(at('The frogs have run out'),'frogs','f-low')
pond=[ball((2.3,.03,2.7),(MX,.0,MZ-.1),'#3f6a6a',seg=26,emissive=.1)]+[ball((.34*s,.018,.3*s),(MX+x,.035,MZ+z),c,seg=12) for x,z,s,c in((-.15,1.25,1.1,'#5f8a52'),(-.85,.1,1,'#4f7d4c'),(.75,-.1,1,'#6b9458'),(-.2,-1.05,.9,'#5f8a52'),(.9,-1.6,.8,'#4f7d4c'),(1.1,1.5,.7,'#6b9458'),(-1.2,-1.4,.7,'#4f7d4c'))]
reeds=dict(type='copies',maxBatchTriangles=9000,template=[cone(.004,.02,1.1,(0,.5,0),'#5f7f4a',seg=4,rot=(0,0,.08)),cone(.004,.018,.85,(.08,.4,.03),'#74925a',seg=4,rot=(.08,0,-.14)),cone(.004,.018,.95,(-.07,.45,-.03),'#547548',seg=4,rot=(-.06,0,.16))],instances=[dict(pos=r3((MX+math.cos(a)*q*1.02,0,MZ-.1+math.sin(a)*q*1.18)),rot=[0,round(R.uniform(0,6),2),0],scale=[s:=round(R.uniform(.7,1.35),2),s,s]) for a,q in [(R.uniform(-2.9,.3)-.2,R.uniform(2.1,3.)) for _ in range(90)]])
# up above
T['stars']=dict(center=[0,14,-44],revealOnInvite=True,glow=.6,idle=dict(type='shimmer',amp=.08,speed=.7),touch=dict(type='pulse'),parts=[dict(type='copies',maxBatchTriangles=15000,template=[ball(.085,(0,0,0),'#e0d4b0',seg=5,emissive=.85)],instances=[dict(pos=r3((R.uniform(-20,20),4+30*R.random()**1.1,R.uniform(-58,-50))),scale=[s:=round(R.uniform(.4,1.6),2),s,s]) for _ in range(300)])])
# and what's just there
def palm(x,z,h,lean,c):
    b=[path([(x+lean*(k/6)**2,h*k/6,z) for k in range(7)],.17,.17,'#6a5846')];tx=x+lean
    for k in range(8):
        a=k*pi/4+.2;b.append(path([(tx,h,z),(tx+math.cos(a)*.7,h+.28,z+math.sin(a)*.7),(tx+math.cos(a)*1.35,h+.05,z+math.sin(a)*1.35),(tx+math.cos(a)*1.75,h-.5,z+math.sin(a)*1.75)],.3,.04,mix(c,'#2c4a3a',(k%3)*.15)))
    return b
back=[]
for x,z,h,l in((-6.4,-1.5,5.,.9),(-8.2,-5.,6.2,-.6),(-9.5,-16,6.5,.8),(-8,-22,5.5,-.7),(-6.8,-29,5.8,.9),(-7.6,-36,6.6,.5),(-4.6,-42,5.4,-.8),(-12,-30,7.2,.6)):back+=palm(x,z,h,l,'#5b7f58')
hum=[ball((R.uniform(1.5,3),R.uniform(.7,1.5),R.uniform(1.4,2.2)),(R.uniform(-15,-10),.1,z),R.choice(['#4c6650','#56705a','#435c4a']),seg=10) for z in range(6,-46,-4)]
far=[ball((9,2.2,2),(-9,-.4,-58),'#39505a',seg=16),ball((7,1.4,2),(8,-.4,-60),'#33485a',seg=16)]
shells=[ball((.05,.025,.045),(shore(z)-1.2+x,.01,z),R.choice(['#e0cfb0','#d9a59a','#c9b8a8']),seg=7) for x,z in [(R.uniform(-.9,1.8),R.uniform(-34,7)) for _ in range(26)]]
canoe=[ball((.22,.16,1.25),(2.2,.1,3.3),'#96684a',seg=14,rot=(0,.25,.12)),ball((.15,.1,1.05),(2.18,.21,3.3),'#4a3630',seg=12,rot=(0,.25,.12)),path([(2.75,.1,2.3),(2.95,.08,3.2),(2.45+.3,.1,4.1)],.07,.07,'#a5825b'),path([(2.1,.24,2.9),(2.85,.12,2.75)],.04,.04,'#a5825b'),path([(2.0,.24,3.7),(2.85,.12,3.65)],.04,.04,'#a5825b')]
nets=[]
for z in(-4.6,-21.2):nets+=[cone(.04,.05,1.3,(shore(z)-2.6+q,.65,z),WOOD2,seg=6) for q in(-.5,.5)]+[path([(shore(z)-3.1,1.2-.24*k,z),(shore(z)-2.6,1.06-.24*k,z+.03),(shore(z)-2.1,1.2-.24*k,z)],.014,.014,'#c9b891') for k in range(4)]+[path([(shore(z)-3.1+.2*k,1.2-.1*(1-abs(k-2.5)/2.5),z+.01),(shore(z)-3.1+.2*k,.42,z+.02)],.012,.012,'#c9b891') for k in range(6)]
scenery=[dict(parts=sand+shells+canoe+nets),dict(parts=mud,**{'with':'sea'}),dict(parts=back+hum+far,dim=.75),dict(parts=pond),dict(parts=[reeds])]
# what she leaves
KP=(TOP[0]-.42,FY+UP+.02,HZ[4]+1.5);T['small-knot']=dict(center=list(KP),revealOnInvite=True,keepsake=True,touch=dict(type='pulse'),parts=[group('small-knot',KP,[path([(math.cos(a)*.07*(1+.3*math.sin(2*a+o)),.055+math.sin(a)*.045,math.sin(a*2+o)*.045) for a in [j*2*pi/16 for j in range(17)]],.034,.034,c) for o,c in((0,'#d9bd88'),(2.1,'#c9a86c'))]+[path([(.05,.04,.02),(.13,.02,.06),(.2,.018,.03)],.03,.03,'#d9bd88'),path([(-.05,.04,.0),(-.13,.02,.03),(-.19,.018,.08)],.03,.03,'#c9a86c')],scale=(1.25,1.25,1.25))])
n=lambda p,k:[p+str(i) for i in range(k)]
PLAY={no('The sea had'):dict(type='paint',size=5.5,dabs=5),no('On this shore'):dict(type='each',parts=n('float-',5)),no('So every house'):dict(type='touch'),no('Tonight'):dict(type='touch'),no("She's done"):dict(type='touch'),no('She puts her hand on the first'):dict(type='each',parts=n('bit-',3)),no('In the first'):dict(type='touch'),no('She puts her hand on the second'):dict(type='touch'),no('In the second'):dict(type='touch',do='scrub'),
 no('The third rope'):dict(type='each',parts=n('bit-',8)),no("There's a small light"):dict(type='touch'),no('Behind the houses'):dict(type='each',parts=n('frog-',5)),no('The fourth rope'):dict(type='touch'),no("It's a big"):dict(type='touch'),no("And there's a pair"):dict(type='each',parts=n('pair-',9)),no('The last rope'):dict(type='touch'),
 no('She puts the lamp down'):dict(type='paint',size=9,dabs=5),no('She goes up'):dict(type='each',parts=n('rung-',9),notes=[262,294,330,392,440,523,587,659,784],do='climb'),no('She takes hold'):dict(type='touch',do='tug')}
K=lambda t,dur,pos,target,fov=46:dict(at=round(t,2),dur=dur,pos=r3(pos),target=r3(target),fov=fov)
def close(i,f=.35):p=(P1,P2,P3,P4,P5)[i][int(f*46)];return ((PP[i][0]+1.25,1.85,PP[i][1]+2.7),(p[0]-.2,p[1]+.0,p[2]+.1),44)
def home(i,d=6.6,up=1.5,y=1.72):return ((HX[i]-.5,y+up,HZ[i]+d),(HX[i]-.02,y,HZ[i]),46)
ALL=((-1.35,6.6,13.5),(1.0,.9,-9.),50)
CAM=[K(0,0,(3.6,2.3,11.),(5.2,.6,-4),50),K(at('On this shore',-1.6),6,*ALL),K(at('So every house',-1.),5,(PP[0][0]+1.8,2.2,PP[0][1]+4.6),(PP[0][0]+.35,.9,PP[0][1]-.8),46),K(at('Tonight',-1.8),4,(-.6,1.5,8.8),(-1.8,.72,5.4),42),K(at("She's done it",1.4),5,(-.1,1.9,7.4),(-1.55,.8,3.6),46),K(at('She puts her hand on the first',-1.),4,*close(0)),
 K(at('In the first house',-1.2),5,*home(0)),K(at('She puts her hand on the second',-2.7),5.5,*close(1)),K(at('In the second',-1.4),4.6,(HX[1]-.75,2.75,HZ[1]+6.3),(HX[1]-.15,1.6,HZ[1]+.3),46),K(at('The third rope',-2.6),5,*close(2,.5)),K(at("There's a small light",-1.6),4.6,(HX[2]-.2,2.25,HZ[2]+5.2),(HX[2]+.05,1.5,HZ[2]),46),
 K(at('Behind the houses',-1.8),6,(MX+1.0,1.75,MZ+6.0),(MX,.3,MZ),44),K(at('The fourth rope',-3.),4.6,*close(3,.4)),K(at("It's a big",-1.6),4.8,*home(3,7.6,1.4,1.95)),K(at("And there's a pair",-.6),4.4,(HX[3]+.0,2.75,HZ[3]+5.0),(HX[3]+.0,1.2,HZ[3]+1.0),44),K(at('The last rope',-2.6),5.,*close(4,.3)),
 K(at('She puts the lamp down',-.8),7,(PP[4][0]+.75,1.35,PP[4][1]+4.6),(PP[4][0]+.2,2.75,PP[4][1]-3),52),K(at('The sea breathes in',-1.8),6,(2.7,1.9,HZ[4]+6.3),(4.5,.35,HZ[4]-8),50),K(at('She goes up',-2.),5,(LX+.5,2.5,LZ+5.4),(LX+.12,1.45,LZ+.2),46),K(at('She takes hold',-2.6),5,(TOP[0]-1.9,3.5,HZ[4]+5.2),(TOP[0]-.25,2.72,HZ[4]+.9),44),
 K(at('And a long way',-1.),6,*ALL),K(at("She's left a little",-1.6),5,(KP[0]+.7,KP[1]+1.35,KP[2]+3.2),(KP[0]+.1,KP[1]+.35,KP[2]),44),K(end("She's left a little",1.),10,(-3.0,4.4,10.5),(1.1,1.2,-7),50),K(at('You can float',2.),22,(-1.35,7.4,14.5),(1.2,1.2,-9.),50)]
if __name__=='__main__':out(dict(format='scene-format/1',sky='#15131c',fog=dict(color='#191822',near=24.,far=70.),light=dict(dir=[-.35,.75,.55],color='#e8c890',ambient='#474a5a'),camera=dict(keyframes=CAM),things=T,actions=AC,cues=sorted(CU,key=lambda c:c['at']),waitsUntil=at('And a long way',-.5),play={str(k):v for k,v in PLAY.items()},scenery=scenery,keepsakes={}),os.path.join(HERE,ID+'.json'))
