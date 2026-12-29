#!/usr/bin/env python3
"""The place for "The bath that went to sea": the third house along, with the front off. python3 scenes/coast-2.py
The times come from audio/the-bath-that-went-to-sea.json, so if the voice changes, run this again."""
from parts import *
import os,random
S=Story('the-bath-that-went-to-sea',os.path.dirname(os.path.abspath(__file__)));T,AC,C,at,end,no=S.T,S.A,S.C,S.at,S.end,S.no
R=random.Random(7);pi=math.pi;TINY=(.02,.02,.02)
def mix(a,b,f):
    p=lambda h:[int(h[i:i+2],16) for i in(1,3,5)]
    return '#%02x%02x%02x'%tuple(round(x+(y-x)*f) for x,y in zip(p(a),p(b)))
WD,WD2,TH=['#a5825b','#97754f','#b08d65'],'#7c5f44','#b79a62'
F,X,ZF,ZB,H=1.5,1.55,.95,-1.15,2.05                         # the floor's up on legs, over the sea
WALL='#b99a72'
def thatch(w,d,h,y,c=TH):
    o=[]
    for k,(f,g) in enumerate(((1,.0),(.72,.33),(.44,.64))):
        for s in(-1,1):L=math.hypot(w*.62*.42,h*.42);o.append(box((L*1.25,.1,d*(1.12-.03*k)),(s*w*.62*(1-g-.17),y+h*(g+.17),0),mix(c,'#6e5a3a',.12*k+.04),rot=(0,0,-s*math.atan2(h,w*.62))))
    return o+[cone(.075,.075,d*1.16,(0,y+h*.99,0),mix(c,'#5b4a30',.35),seg=8,rot=(pi/2,0,0))]
hs=[box((2*X/13-.012,.07,ZF-ZB+.7),(-X+(k+.5)*2*X/13,F-.035,(ZF+ZB)/2+.3),WD[k%3]) for k in range(13)]
hs+=[box((2*X/16-.01,H,.05),(-X+(k+.5)*2*X/16,F+H/2,ZB),mix(WALL,'#6b5340',.08*(k%3))) for k in range(16)]+[box((.06,H,ZF-ZB),(s*X,F+H/2,(ZF+ZB)/2),mix(WALL,'#6b5340',.2)) for s in(-1,1)]+[box((.1,H+.06,.1),(s*X,F+H/2,ZF),WD2) for s in(-1,1)]
hs+=[box((2*X*(1-(k+.5)/11),1.45/11+.004,.05),(0,F+H+1.45*(k+.5)/11,ZB+.0),mix(WALL,'#6b5340',.1*(k%2)+.1)) for k in range(11)]+[dict(q) for q in thatch(2*X+.1,ZF-ZB+.1,1.55,F+H-.02)]
for q in hs[-7:]:q['pos'][2]+=(ZF+ZB)/2
LO=F+H+.02;hs+=[box((1.12,.07,1.5),(.98,LO,-.35),WD[0]),box((2*X,.1,.08),(0,LO-.05,.42),WD2)]     # upstairs is only half a floor
LX,LZ=.2,-.62;hs+=[path([(LX+s*.17,F,LZ+.42),(LX+s*.17,LO+.3,LZ-.12)],.05,.05,WD2) for s in(-1,1)]+[box((.36,.04,.06),(LX,F+.24+k*.26,LZ+.42-.54*(.24+k*.26)/(H+.3)),WD[k%3]) for k in range(8)]
hs+=[cone(.075,.09,F+.3,(s*1.2,(F-.3)/2,z),WD2,seg=8) for s in(-1,1) for z in(ZB+.2,ZF+.2)]+[cone(.16,.16,ZF-ZB+.9,(s*.95,F-.24,.2),'#6d5a4a',seg=10,rot=(pi/2,0,0)) for s in(-1,1)]
hs+=[box((.9,.012,.5),(-.1,F+.008,.72),'#5f7f8a'),box((.78,.014,.38),(-.1,F+.01,.72),'#7397a0')]
# a stove, with a rail
SX,SZ=1.26,-.86;hs+=[box((.5,.62,.42),(SX,F+.36,SZ),'#4f4a52'),box((.56,.05,.48),(SX,F+.69,SZ),'#3f3b44'),box((.26,.24,.02),(SX,F+.34,SZ+.215),'#d98a45',emissive=.6)]+[box((.27,.018,.03),(SX,F+.29+.09*k,SZ+.225),'#3f3b44') for k in range(2)]+[cone(.06,.06,H-.6,(SX+.1,F+.7+(H-.7)/2,SZ-.08),'#3f3b44',seg=9),lathe([(.01,0),(.1,.0),(.13,.05),(.1,.12),(.03,.15),(.02,.17),(.01,.18)],(SX-.1,F+.715,SZ+.03),'#c96f4a',seg=14)]
T['house']=dict(center=[0,F+1.3,0],glow=.35,touch=dict(type='sway',amp=.002,dur=2.),parts=hs)
# next door, and next door to that
def little(x,y,z,s,c,lit,n):
    w=[box((1.7,1.0,1.4),(0,1.5,0),c)]+thatch(1.7,1.4,1.1,2.0,mix(TH,c,.25))+[box((2.0,.08,2.2),(0,.97,.3),WD[0])]+[cone(.07,.08,1.2,(a*.8,.35,b),WD2,seg=6) for a in(-1,1) for b in(-.4,1.1)]+[box((.44,.84,.05),(.42,1.42,.72),mix(c,'#3a3038',.45)),box((.5,.46,.04),(-.36,1.55,.71),lit,emissive=.6),box((.03,.46,.05),(-.36,1.55,.725),WD2),box((.5,.03,.05),(-.36,1.55,.725),WD2)]
    return group(n,(x,y,z),w,scale=(s,s,s))
T['house-next']=dict(center=[-3.5,1.6,-1.6],glow=.7,dimTo=.35,idle=dict(type='sway',amp=.002,speed=.5),touch=dict(type='sway',amp=.004,dur=2.),parts=[little(-3.6,.1,-1.6,1.05,'#b8705a','#f0b45e','next')])
T['houses']=dict(center=[2,1.5,-6],glow=.5,dimTo=.3,idle=dict(type='sway',amp=.0015,speed=.45),touch=dict(type='sway',amp=.003,dur=2.),crowd=['h-a','h-b','h-c'],parts=[little(3.9,.1,-2.6,1.0,'#5f8f94','#f0b45e','h-a'),little(-6.6,.2,-7.,1.0,'#a3627e','#eaa854','h-b'),little(-2.2,.35,-10.5,1.,'#7f8f5a','#f0b45e','h-c')])
# the bath used to be the front half of a boat
BX,BZ,BY=-.52,.16,F+.02
def ring(k,y,pad=0):
    a,b=.72*k+pad,.4*k+pad;p=[(.5+pad,-b),(.2,-b),(-.18,-b*.92),(-.48*k-.02,-b*.62),(-.74*k-.06-pad,0)];q=p+[(x,-z) for x,z in p[-2::-1]]
    return [(BX+x,y,BZ+z) for x,z in q]+[(BX+p[0][0],y,BZ+p[0][1])]
KS=[(.6,.05),(.74,.14),(.85,.23),(.93,.32),(.99,.41),(1.03,.5)]
bt=[path(ring(k,BY+y),.055,.105,['#8c6a4a','#9a7653','#a5825b'][i%3]) for i,(k,y) in enumerate(KS)]+[path(ring(1.06,BY+.565),.09,.05,'#c79f70')]+[ball((.5,.03,.24),(BX-.05,BY+.03,BZ),'#7c5f44',seg=14),path([(BX-.83,BY+.5,BZ),(BX-.93,BY+.7,BZ),(BX-.96,BY+.78,BZ)],.08,.08,'#8c6a4a'),box((.07,.6,.76),(BX+.53,BY+.3,BZ),'#8c6a4a')]+[ball((.02,.02,.012),(BX+x,BY+.32,BZ+z),'#d9c08a',seg=6) for x,z in((.3,.4),(0,.39),(-.3,.32))]+[box((.12,.08,.5),(BX+x,F+.02,BZ),WD2) for x in(-.35,.3)]
bt+=[group('water',(BX-.02,BY+.45,BZ),[ball((.54,.014,.34),(.0,0,0),'#6fa6b8',seg=22),ball((.32,.013,.24),(-.32,-.001,0),'#6fa6b8',seg=18)]+[ball((.05,.035,.045),(x,.012,z),'#dfe9e4',seg=8) for x,z in((.33,.2),(.4,.13),(.27,.26),(.38,.24),(.2,.29),(-.42,-.13),(-.36,-.17))])]
T['bath']=dict(center=[BX,BY+.35,BZ],glow=.8,touch=dict(type='sway',amp=.006,dur=2.),parts=bt)
W0=(BX-.02,BY+.45,BZ);t0=at('And the water started');t1=at('And the last of the water')
AC['going']=dict(dur=t1-t0-.5,targets=[mv('water',(BX,BY+.17,BZ),None,(.78,1,.7))]);AC['gone']=dict(dur=2.4,targets=[mv('water',(BX,BY+.05,BZ),None,(.3,.3,.3))]);AC['all-gone']=dict(dur=.8,targets=[mv('water',(BX,BY+.02,BZ),None,TINY)]);C(t0+.4,'bath','going');C(t1,'bath','gone');C(t1+2.4,'bath','all-gone')
PG=(BX+.2,BY+.62,BZ+.42);T['plug']=dict(center=[PG[0],PG[1]-.02,PG[2]],glow=1.,touch=dict(type='sway',amp=.06,dur=1.2),parts=[group('plug',(PG[0],PG[1]-.05,PG[2]-.16),[ball((.018,)*3,(0,-.03*k,0),'#c9ced0',seg=6) for k in range(7)]+[cone(.055,.045,.05,(0,-.24,0),'#4f4a52',seg=14),ball((.02,.02,.02),(0,-.205,0),'#c9ced0',seg=7)]),path([(PG[0]-.05,BY+.6,BZ+.36),(PG[0],BY+.62,PG[2]-.0),(PG[0]+.05,BY+.6,BZ+.36)],.02,.02,'#c9ced0')])
AC['plug-out']=dict(dur=1.4,targets=[mv('plug',(PG[0],PG[1]+.06,PG[2]+.05))])
# them
SK,HR='#c08a66','#4a332c';CX=BX+.26
def face(sk,shut=False,n='c'):
    e=[group(n+'-awake',(0,.0,.142),[ball((.018,.022,.012),(s*.055,.01,0),INK,seg=7) for s in(-1,1)],scale=TINY if shut else (1,1,1)),group(n+'-shut',(0,.0,.146),[path([(s*.055-.022,.012,-.002),(s*.055,.0,.002),(s*.055+.022,.012,-.004)],.009,.008,INK) for s in(-1,1)],scale=(1,1,1) if shut else TINY)]
    return e
ch=[ball((.135,.17,.105),(0,.16,0),SK,seg=14),group('c-head',(0,.42,.01),[ball((.16,.155,.15),(0,0,0),SK,seg=18),ball((.166,.12,.15),(0,.065,-.025),HR,seg=14),ball((.05,.06,.05),(.02,.19,-.02),HR,seg=8),ball((.03,.05,.03),(.05,.235,-.03),HR,seg=7),ball((.03,.04,.03),(-.03,.225,.0),HR,seg=7),ball((.026,.02,.018),(0,-.022,.15),mix(SK,'#c97a62',.4),seg=7)]+[ball((.03,.018,.01),(s*.09,-.035,.125),'#d08a72',seg=7) for s in(-1,1)]+face(SK)+[group('c-smile',(0,-.065,.14),[path([(-.035,.008,-.004),(0,-.006,.002),(.035,.008,-.004)],.01,.008,'#7a3f35')]),group('c-sing',(0,-.068,.138),[ball((.026,.032,.014),(0,0,0),'#6a2f2c',seg=9)],scale=TINY)])]
ch+=[group('c-arm-'+n,(s*.13,.23,.03),[path([(0,0,0),(s*.03,-.07,.09),(-s*.02,-.08,.2)],.055,.055,SK),ball(.036,(-s*.025,-.08,.22),SK,seg=8)]) for s,n in((-1,'l'),(1,'r'))]
TWL='#d9b27a';ch+=[group('wrap',(0,.08,0),[lathe([(.2,-.1),(.225,.02),(.215,.16),(.17,.26),(.1,.3)],(0,0,0),TWL,seg=18),path([(-.1,.27,.1),(-.02,.2,.185),(.06,.1,.215),(.12,.0,.19)],.06,.03,'#e6c794')],scale=TINY)]
C0=(CX,BY+.27,BZ-.02);RY=-pi/2+1.05;T['child']=dict(center=[CX,BY+.6,BZ],glow=1.,idle=dict(type='breathe',amp=.006,speed=1.2),touch=dict(type='nod',amp=.03,dur=1.),parts=[group('child',C0,ch,rot=(0,RY,0))])
CH=lambda x=0,y=0,z=0:mv('c-head',(0,.42,.01),(x,y,z));SM=[mv('c-smile',None,None,1),mv('c-sing',None,None,TINY)];SG=[mv('c-smile',None,None,TINY),mv('c-sing',None,None,1)]
AC['sing']=dict(dur=1.4,targets=SG+[CH(-.3,0,.06)]);AC['hum-on']=dict(dur=1.,targets=[CH(-.12,.1,-.06)])
# the boat, on its bit of string
B0=(BX-.45,BY+.475,BZ+.03);HULL='#c2553f'
def toy():return [ball((.105,.05,.05),(0,.01,0),HULL,seg=12),box((.17,.015,.075),(0,.04,0),'#d9b58a'),cone(.006,.007,.19,(-.01,.135,0),'#8c6a4a',seg=6),dict(type='path',points=[[-.005,.21,0],[.075,.07,0],[-.005,.065,0],[-.005,.21,0]],width=.008,height=.012,color='#efe6d2'),box((.055,.09,.006),(.022,.105,0),'#efe6d2'),box((.035,.022,.008),(-.028,.215,0),'#5a86dc')]
HND=(CX-.17,BY+.44,BZ+.03);strL=HND[0]-B0[0]
def string(L,y0=0,y1=.05):n=14;return [path([(-L*i/n,.05*(1-i/n)-.05+math.sin(i*1.9)*.004-.02*math.sin(pi*i/n),0) for i in range(n+1)],.014,.014,'#e6dcc2')]
T['boat']=dict(center=list(B0),glow=1.,idle=dict(type='bob',amp=.008,speed=1.4),touch=dict(type='nod',amp=.05,dur=1.2),parts=[group('toy',B0,toy(),rot=(0,.35,0),scale=(1.25,)*3),group('string',(HND[0],HND[1]+.04,HND[2]),string(strL-.1))])
KN=(HND[0]-.17,BY+.455,BZ+.035);T['knot']=dict(center=list(KN),glow=1.,touch=dict(type='hop',amp=.03,dur=.8),parts=[group('knot',KN,[ball((.026,.022,.022),(a,b,c),'#e6dcc2',seg=8) for a,b,c in((0,0,0),(.016,.012,.006),(-.014,.01,-.006),(.002,.016,.014))])])
P0,P1=[],[]
pull=[l for l in S.L if l['words'].startswith('Pull.')];rest=[l for l in S.L if l['words'].startswith('And rest.')];xs=[-.33,-.24,-.13]
ylev=lambda t:BY+.475-(.28*max(0,min(1,(t-t0-.4)/(t1-t0-.5))))
last=B0[0]-BX
for i in range(3):
    a,b=pull[i]['at'],rest[i]['at'];x1=xs[i]
    for nm,tm,x,d in((f'pull-{i}',a,x1,1.8),(f'rest-{i}',b,x1-.045,2.4)):
        y=ylev(tm+d);AC[nm]=dict(dur=d,targets=[mv('toy',(BX+x,y,B0[2]),(0,.35 if i<2 else 5.6,-.12 if nm[0]=='p' else 0)),mv('string',(HND[0],y+.02,HND[2]),(0,0,0),((HND[0]-BX-x-.1)/(strL-.1),1,1))]);C(tm+.05,'boat',nm)
    AC[f'k-{i}']=dict(dur=1.8,targets=[mv('knot',(HND[0]+.01-.03*(2-i),ylev(a+1.8),HND[2]+.01))]);C(a+.05,'knot',f'k-{i}')
    AC['heave']=dict(dur=1.2,targets=[mv('child',(CX+.04,C0[1],C0[2]),(0,RY,-.16)),mv('c-arm-l',(-.13,.23,-.02),(.25,0,0)),mv('c-arm-r',(.13,.23,-.02),(.25,0,0)),CH(-.12,0,.05)]);AC['ease']=dict(dur=1.8,targets=[mv('child',C0,(0,RY,0)),mv('c-arm-l',(-.13,.23,.03),(0,0,0)),mv('c-arm-r',(.13,.23,.03),(0,0,0)),CH(.05,0,-.03)]);C(a+.05,'child','heave');C(b+.05,'child','ease')
C(at('It was being very'),'child','ease')
AC['pull']=dict(dur=1.6,targets=[mv('toy',(BX-.4,ylev(at('So they took hold')+1.6),B0[2]),(0,.1,0)),mv('string',(HND[0],ylev(at('So they took hold')+1.6)+.02,HND[2]),(0,0,0),((HND[0]-BX+.4-.1)/(strL-.1),.3,1))])
AC['turn']=dict(dur=round(pull[2]['at']-at('The little boat went'),1),targets=[mv('toy',(BX-.2,ylev(pull[2]['at']),B0[2]),(0,.35+2*pi*.85,.05))])
AC['land']=dict(dur=3.2,targets=[mv('toy',(BX-.12,BY+.1,BZ+.02),(0,2*pi,0)),mv('string',(HND[0],BY+.2,HND[2]),None,(.3,1,1))]);AC['k-down']=dict(dur=3.,targets=[mv('knot',(HND[0]-.06,BY+.14,HND[2]))]);C(t1,'knot','k-down');AC['pup']=dict(dur=.35,targets=[mv('toy',(BX-.12,BY+.085,BZ+.02),(0,2*pi,.0))]);C(at('Pup.'),'boat','pup')
# steam, and the fish on the window
T['steam']=dict(center=[BX-.1,BY+1.0,BZ],glow=1.,idle=dict(type='bob',amp=.035,speed=.7),touch=dict(type='sway',amp=.02,dur=1.6),parts=[group(f'puff-{k}',(BX-.35+.27*k,BY+.72,BZ-.12+.06*(k%2)),[path([(math.sin(i*.34+k)*.045*(1+i*.03),i*.03,math.cos(i*.25)*.02) for i in range(25-k%2*6)],.016,.01,'#c5d3d3',emissive=.22)]) for k in range(4)])
AC['steam-off']=dict(dur=5.,targets=[mv(f'puff-{k}',(BX-.35+.27*k,BY+1.5,BZ-.12),None,TINY) for k in range(4)]);C(at('The room got its'),'steam','steam-off')
WX,WY=-.62,F+1.38;T['window']=dict(center=[WX,WY,ZB+.05],glow=1.,dimTo=.45,touch=dict(type='pulse'),parts=[box((.78,.6,.03),(WX,WY,ZB+.035),'#6f8a98',emissive=.12)]+[box((.9,.07,.09),(WX,WY+s*.33,ZB+.05),WD2) for s in(-1,1)]+[box((.07,.7,.09),(WX+s*.42,WY,ZB+.05),WD2) for s in(-1,1)]+[group('fish',(WX,WY+.02,ZB+.06),
    [path([(.22,.0,0),(.12,.1,0),(-.03,.12,0),(-.15,.03,0),(-.27,.12,0),(-.24,-.0,0),(-.27,-.11,0),(-.15,-.02,0),(-.03,-.1,0),(.12,-.09,0),(.22,.0,0)],.022,.008,'#2c3f55'),ball((.018,.018,.006),(.12,.025,0),'#2c3f55',seg=8),path([(.05,.07,0),(.02,.0,0),(.05,-.06,0)],.014,.007,'#2c3f55'),path([(-.03,-.1,0),(-.03,-.2,0)],.012,.007,'#2c3f55'),path([(.12,-.09,0),(.122,-.23,0)],.012,.007,'#2c3f55'),path([(-.26,-.11,0),(-.26,-.17,0)],.01,.007,'#2c3f55')])])
AC['swim-off']=dict(dur=4.2,hop=3,targets=[mv('fish',(WX+.3,WY+.14,ZB+.06),(0,0,.2),(.5,.7,1))]);AC['swum']=dict(dur=1.,targets=[mv('fish',(WX+.39,WY+.18,ZB+.045),None,TINY)]);C(at('The fish on the window',-.6),'window','swim-off');C(at('The fish on the window',3.5),'window','swum')
# him in the chair
GX,GZ=.84,-.12;JM,GSK='#4f6f94','#b57f5c'
gf=[lathe([(.21,0),(.25,.12),(.235,.34),(.18,.5),(.1,.58),(.01,.6)],(0,.36,0),JM,seg=18),ball((.24,.11,.2),(0,.42,.1),'#5a5048',seg=12)]+[cone(.075,.07,.34,(s*.1,.25,.27),'#5a5048',seg=9) for s in(-1,1)]+[ball((.065,.05,.11),(s*.1,.06,.33),'#7a5a43',seg=9) for s in(-1,1)]
gf+=[group('g-head',(0,1.08,.03),[ball((.17,.175,.165),(0,0,0),GSK,seg=18),ball((.165,.14,.12),(0,-.1,.07),'#e2dccd',seg=14),ball((.1,.08,.06),(0,-.19,.1),'#e2dccd',seg=10),ball((.034,.028,.03),(0,-.015,.175),mix(GSK,'#c97a62',.45),seg=8),lathe([(.18,.0),(.185,.05),(.14,.13),(.05,.17),(.01,.175)],(0,.055,-.01),'#c2553f',seg=16),ball(.035,(0,.24,-.01),'#e6dcc2',seg=8),path([(-.07,-.05,.17),(-.02,-.04,.188),(.02,-.04,.188),(.07,-.05,.17)],.03,.02,'#efeadc')]+[path([(s*.06-.026,.03,.155),(s*.06,.016,.162),(s*.06+.026,.03,.152)],.011,.008,INK) for s in(-1,1)]+[group('g-sing',(0,-.085,.185),[ball((.022,.024,.012),(0,0,0),'#6a2f2c',seg=8)],scale=TINY)])]
gf+=[path([(s*.2,.8,.02),(s*.25,.6,.12),(s*.08,.52,.26)],.09,.09,mix(JM,'#2c3848',.12)) for s in(-1,1)]+[ball((.05,.04,.05),(s*.05,.52,.29),GSK,seg=8) for s in(-1,1)]
chair=[box((.56,.06,.5),(GX,F+.36,GZ-.02),WD2)]+[cone(.03,.035,.36,(GX+a*.24,F+.18,GZ-.02+b*.2),WD2,seg=7) for a in(-1,1) for b in(-1,1)]+[box((.05,.75,.05),(GX+s*.24,F+.75,GZ-.25),WD2) for s in(-1,1)]+[box((.46,.08,.035),(GX,F+.62+.2*k,GZ-.25),WD[k%3]) for k in range(3)]
G0=(GX,F,GZ);GR=-.3;T['grandfather']=dict(center=[GX,F+.75,GZ],glow=.8,idle=dict(type='breathe',amp=.006,speed=.75),touch=dict(type='nod',amp=.03,dur=1.3),parts=chair+[group('gran',G0,gf,rot=(0,GR,0))])
GH=lambda x=0,y=0,z=0:mv('g-head',(0,1.08,.03),(x,y,z));AC['nod']=dict(dur=2.2,targets=[GH(.22,.1,.1)]);C(at("He'd got his eyes shut"),'grandfather','nod');AC['bass']=dict(dur=1.4,targets=[GH(-.08,0,-.05),mv('g-sing',None,None,(1.2,)*3)]);C(at('Grandfather did the low',.2),'grandfather','bass');AC['bass-off']=dict(dur=1.,targets=[mv('g-sing',None,None,TINY),GH(.1,0,.04)]);C(at('Pup.',-1.),'grandfather','bass-off')
# the towel, and up
TW=(SX-.02,F+.93,SZ+.42);T['towel']=dict(center=[SX,F+.8,SZ+.3],glow=1.,touch=dict(type='sway',amp=.02,dur=1.4),parts=[path([(SX-.27,F+.95,SZ+.3),(SX+.27,F+.95,SZ+.3)],.022,.022,'#8d9a9c')]+[box((.02,.02,.3),(SX+s*.26,F+.95,SZ+.17),'#8d9a9c') for s in(-1,1)]+[group('towel',(SX,F+.96,SZ+.3),[box((.4,.46,.03),(0,-.22,.025),TWL),box((.4,.3,.03),(0,-.14,-.025),TWL),ball((.2,.025,.04),(0,.005,0),TWL,seg=10)]+[box((.402,.022,.034),(0,-.36+.05*k,.025),'#c2607c') for k in range(2)])])
OUT=(BX+.32,F+.02,.98);AC['off-the-rail']=dict(dur=.8,targets=[mv('towel',(.4,F+.7,.7),None,TINY)])
AC['wrapped']=dict(dur=2.6,hop=2,targets=[mv('child',OUT,(0,.15+2*pi,0)),mv('wrap',None,None,1),mv('c-arm-l',None,None,TINY),mv('c-arm-r',None,None,TINY),CH(.05,0,.08)]+SM,also=dict(towel=[mv('towel',(.4,F+.8,.75),None,TINY)]))
top=(LX,LO+.12,LZ-.02);LA=0;AC['carry']=dict(dur=2.4,hop=3,targets=[mv('gran',(LX,F,.02),(0,pi,0)),GH(-.2,0,0)]);AC['pick-up']=dict(dur=2.4,hop=1,targets=[mv('child',(LX-.17,F+.62,-.12),(0,-.3+2*pi,-.12)),CH(.1,-.2,.25)]);tc=at('Grandfather carried');C(tc+.1,'child','pick-up')
AC['climb']=dict(dur=4.4,hop=7,targets=[mv('gran',(LX,F+1.3,-.3),(0,pi,0))]);AC['climb-c']=dict(dur=4.4,hop=7,targets=[mv('child',(LX-.17,F+1.92,-.46),(0,-.3+2*pi,-.12))]);C(tc+2.5,'grandfather','climb');C(tc+2.5,'child','climb-c')
BD=(.93,LO+.04,-.3);AC['in-bed']=dict(dur=2.8,hop=2,targets=[mv('child',(BD[0]+.12,LO+.24,BD[2]+.02),(-.25,.0+2*pi,1.25)),CH(.05,.1,-.15),mv('c-awake',None,None,1)]);C(at('You get in',-.4),'child','in-bed')
AC['c-sleep']=dict(dur=3.,targets=[mv('c-awake',None,None,TINY),mv('c-shut',None,None,1)]);C(at('You get in',4.4),'child','c-sleep')
AC['down-again']=dict(dur=.1,targets=[mv('gran',(GX,F,GZ),(0,GR+2*pi,0)),GH(.28,.1,.12)]);C(at('Down in the pipe',2.),'grandfather','down-again')
# the bed's a big basket
bd=[path([(BD[0]+math.cos(a)*r*.52,LO+.07+.075*j+.012*math.sin(a*9+j*3),BD[2]+math.sin(a)*r*.46) for a in [k*2*pi/22 for k in range(23)]],.07,.08,['#b08d65','#9a7653','#c0a076'][j%3]) for j,r in enumerate((.86,.95,1.02,1.06))]+[ball((.46,.1,.4),(BD[0],LO+.14,BD[2]),'#d8ccb4',seg=16),ball((.22,.1,.24),(BD[0]-.27,LO+.23,BD[2]-.02),'#e6dcc6',seg=12)]
Q=[('#c2607c',.3,-.1,.3),('#5a86c4',.12,.16,.24),('#e0b85a',.38,.18,.22),('#7aa06b',.5,-.02,.24)];bd+=[group('covers',(BD[0]+.12,LO+.17,BD[2]),[ball((r*.95,.09,r),((x-.25)*.7,.02+.02*i,z),c,seg=12) for i,(c,x,z,r) in enumerate(Q)])]
T['bed']=dict(center=[BD[0],LO+.2,BD[2]],glow=.8,touch=dict(type='pulse'),parts=bd);AC['close-up']=dict(dur=3.4,targets=[mv('covers',(BD[0]+.12,LO+.25,BD[2]+.04),None,(1.12,1.5,1.1))]);C(at('You get in',2.),'bed','close-up')
SHX,SHY=.3,LO+.56;KP=(SHX-.0,SHY+.075,-1.0);T['bed']['parts']+=[box((.5,.04,.24),(SHX,SHY,-1.0),WD[0]),box((.04,.14,.16),(SHX+.12,SHY-.08,-1.04),WD2)]
T['wooden-boat']=dict(center=[KP[0],KP[1]+.06,KP[2]],revealOnInvite=True,keepsake=True,glow=1.,touch=dict(type='nod',amp=.08,dur=1.4),parts=[group('kept',KP,toy()+[path([(-.045+.022*k,.052,-.052),(-.04+.022*k,-.045,0),(-.035+.022*k,.052,.052)],.01,.01,'#e6dcc2') for k in range(4)],rot=(0,.4,0),scale=(1.5,)*3)])
AC['toy-off']=dict(dur=1.4,targets=[mv('toy',(BX-.12,BY+.09,BZ+.02),None,TINY),mv('string',None,None,TINY)]);C(at("The little boat's on",-3.),'boat','toy-off');AC['knot-off']=dict(dur=1.,targets=[mv('knot',None,None,TINY)]);C(at("The little boat's on",-3.),'knot','knot-off')
# down the pipe, and out to the sea
PI=[(BX+.05,F-.08,BZ),(BX+.05,1.0,BZ+.02),(BX+.1,.8,.5),(BX+.32,.62,1.1),(BX+.5,.5,1.75),(BX+.55,.42,2.0)];pp=[path(PI,.13,.13,'#a5744e')]+[cone(.1,.1,.06,p,'#c08a5c',seg=11,rot=(r,0,0)) for p,r in((PI[1],0),(PI[3],1.3))]
steps=[box((.62,.06,.22),(-.0+1.05,F-.16-.24*k,ZF+.62+.24*k),WD[k%3]) for k in range(6)]+[box((.05,.05,1.9),(1.05+s*.3,F-.75,ZF+1.2),WD2,rot=(.78,0,0)) for s in(-1,1)]
T['drain']=dict(center=[BX+.3,.8,1.],glow=1.,touch=dict(type='pulse'),parts=pp+[group(f'glug-{k}',PI[0],[ball((.05,.05,.06),(0,0,0),'#9cc3d6',seg=9,emissive=.35)],scale=TINY) for k in range(3)])
END=(PI[-1][0]+.02,.1,2.35)
for k in range(3):
    for j,p in enumerate(PI[1:]+[END]):AC[f'glug-{k}-{j}']=dict(dur=.55,targets=[mv(f'glug-{k}',(p[0],p[1]-(.0 if j<4 else .0),p[2]+.0),None,(1.5,1.5,1.5) if j>=4 else TINY)])
    AC[f'glug-{k}-x']=dict(dur=.1,targets=[mv(f'glug-{k}',PI[0],None,TINY)])
t=at('Down in the pipe',1.5);k=0
while t<at('And it got to the sea',3.):
    C(t,'drain',f'glug-{k%3}-x')
    for j in range(6):C(t+.12+j*.55,'drain',f'glug-{k%3}-{j}')
    t+=1.3;k+=1
for k in range(3):C(t+4+.01*k,'drain',f'glug-{k}-x')
sea=[dict(type='ground',size=[46,40],segments=[12,12],pos=[0,0,-2],hills=[],color='#2f5a72',unlitColor='#1b2130')]+[path([(x+.3*i,.035,z+.05*math.sin(i+x)) for i in range(n)],.045,.012,c) for x,z,n,c in[(R.uniform(-4.5,3.5),R.uniform(1.6,7.5),R.randint(3,7),R.choice(['#5f91a6','#4d7f97','#78a8b8'])) for _ in range(26)]]
sea+=[path([(END[0]+math.cos(a)*r*1.3,.04,END[2]+math.sin(a)*r) for a in [q*2*pi/18 for q in range(19)]],.03,.012,'#9cc3d6') for r in(.2,.4,.66)]
T['sea']=dict(center=[0,.05,3.],glow=.5,idle=dict(type='shimmer',amp=.02,speed=.5),touch=dict(type='pulse'),parts=sea)
reeds=[];
for i in range(26):
    x=R.choice([R.uniform(-2.7,-1.),R.uniform(.55,2.6)]);z=R.uniform(1.7,3.2);h=R.uniform(.6,1.15);reeds.append(cone(.006,.02,h,(x,h/2-.03,z),R.choice(['#7f9a5c','#8aa368','#6f8a52']),seg=4,rot=(R.uniform(-.1,.1),0,R.uniform(-.13,.13))))
    if i%3==0:reeds.append(ball((.028,.085,.028),(x,h*.92,z),'#7a5a43',seg=7))
MO=(1.9,8.6,-20);moon=[ball((1.15,1.15,.3),MO,'#e2cd94',seg=26,emissive=.42)]+[ball((r,r,.05),(MO[0]+a,MO[1]+b,MO[2]+.28),'#c9b075',seg=9,emissive=.28) for a,b,r in((-.45,.4,.28),(.4,-.3,.24),(.45,.5,.15))]
PLAY={no('In the third house'):dict(type='touch'),no('They were very small'):dict(type='touch'),no("It's a good bath"):dict(type='touch'),no('Somebody had drawn'):dict(type='paint',size=.26,dabs=6),no('There was a little boat'):dict(type='touch'),no('And there was a knot'):dict(type='find',parts=['knot'],size=.18,quiet=True),no('Then the plug'):dict(type='touch',do='plug-out')}
ALL=((.0,3.1,13.8),(0,2.75,0),48);TUB=((BX+.05,BY+1.5,3.0),(BX+.02,BY+.5,.05),46);NEARB=((BX-.06,BY+2.0,2.15),(BX-.08,BY+.46,.04),45);RM=((.02,F+1.35,5.5),(.02,F+.82,-.2),47);GR_=((GX-.25,F+1.2,2.5),(GX-.02,F+.78,-.3),44);BEDC=((.42,LO+.66,2.75),(.86,LO+.26,-.3),44);WINC=((WX+.05,WY+.06,1.25),(WX,WY-.02,-1.1),42)
CAM=[K(0,0,*ALL),K(at('They were very small',-1.),6,*RM),K(at("It's a good bath",-.5),6,*TUB),K(at('There was steam',-.6),4.5,(BX+.02,BY+1.35,3.3),(BX-.03,BY+.95,-.3),46),K(at('Somebody had drawn',-1.),4,*WINC),K(at('There was a little boat',-1.4),4.2,*NEARB),K(at('Grandfather was in',-1.2),5,*GR_),K(at('Then the plug',-1.4),4.2,*TUB),
 K(at('And the water started',.4),6,*NEARB),K(at('Now, everybody on this',-.4),7,*RM),K(at('You sing.',-.6),4,(BX+.2,BY+1.35,2.4),(BX+.14,BY+.62,.05),44),K(at("It takes a hundred"),7,*RM),K(at('So they took hold',-1.),5,*NEARB),K(at('Grandfather did the low',-1.),5,*GR_),K(at('And next door',-1.2),7,(-1.2,2.6,8.6),(-2.0,2.2,-1),50),K(at('And then the house after',-.4),8,(0,3.4,14.5),(-.4,2.6,-3),50),K(at('The little boat went',-1.6),6,*NEARB),
 K(at('And the last of the water',-.2),6,(BX-.04,BY+2.05,1.2),(BX-.05,BY+.3,.1),46),K(at('It was home, and',-.2),6,*TUB),K(at('There was a towel',-1.2),4.6,(SX-.3,F+1.05,2.4),(SX-.12,F+.75,-.5),44),K(at('It went round them',-1.2),4.4,(-.15,F+1.3,4.3),(-.12,F+.72,.4),46),K(at('Grandfather carried',-.4),5,(.1,F+2.1,5.9),(.15,F+1.5,0),48),K(at("The bed's just",-1.),5.5,*BEDC),
 K(at('Down in the pipe',-1.),6,(BX+.5,1.45,5.2),(BX+.32,.95,.6),46),K(at('And it got to the sea',-.6),9,(.0,2.2,9.),(0,.95,.5),48),K(at('The fish on the window',-2.2),6,*WINC),K(at('The room got',-.6),7,*RM),K(at('All along the shore',-1.),9,*ALL),K(at("The little boat's on",-1.4),6,(KP[0]-.1,KP[1]+.22,1.25),(KP[0]+.03,KP[1]-.02,-.95),44),K(at("You've done the pulling",-.5),7,*BEDC),K(at("So it's just the other"),26,(0,3.3,15.5),(0,3.0,0),48)]
if __name__=='__main__':S.save(CAM,PLAY,[dict(parts=[sky_stars(R,(-15,15),(2,24),(-28,-23),130)]),dict(parts=moon),dict(parts=reeds,dim=.7),dict(parts=steps,**{'with':'house'})],at('And next door'),light=((-.25,.62,.75),'#dcbf86','#474256'),fog=('#191522',22.,60.))
