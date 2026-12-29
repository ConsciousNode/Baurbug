#!/usr/bin/env python3
"""The place for "The night the fridge stopped": Kevin's kitchen, at two o'clock. python3 scenes/kevin-3.py
The times come from audio/the-fridge-stops.json, so if the voice changes, run this again."""
from parts import *
import os,random
HERE=os.path.dirname(os.path.abspath(__file__));ID='the-fridge-stops';J=json.load(open(f'{HERE}/../audio/{ID}.json'));LN=J['lines']
def ln(w,k=0):return [l for l in LN if l['words'].startswith(w)][k]
at=lambda w,d=0,k=0:round(ln(w,k)['at']+d,2);end=lambda w,d=0,k=0:round(ln(w,k)['until']+d,2);no=lambda w,k=0:ln(w,k)['n']
R=random.Random(2);r3=lambda v:[round(q,3) for q in v];pi=math.pi
def mv(part,pos=None,rot=None,scale=None):return dict(part=part,**({'pos':r3(pos)} if pos else {}),**({'rot':r3(rot)} if rot else {}),**({'scale':r3(scale)} if scale else {}))
T={};AC={};CU=[]
C=lambda t,thing,do:CU.append(dict(at=round(t,2),thing=thing,do=do))
def mix(a,b,f):
    p=lambda h:[int(h[i:i+2],16) for i in(1,3,5)]
    return '#%02x%02x%02x'%tuple(round(x+(y-x)*f) for x,y in zip(p(a),p(b)))
WALL,WALL2,KW,KW2,WOOD,WOOD2='#8d6f63','#7a5e55','#8f9a80','#7d8a72','#a5795a','#7d5a43'
ZB=-1.15;WX,WY,WW,WH=-.42,1.12,.82,.86                     # the window over the sink
def tri(*a):return box(*a)
# two rooms, with the front off
hs=[box((WX-WW/2+1.5,2.5,.1),((WX-WW/2-1.5)/2,1.25,ZB),KW),box((1.5-WX-WW/2,2.5,.1),((1.5+WX+WW/2)/2,1.25,ZB),KW),box((WW,WY,.1),(WX,WY/2,ZB),KW),box((WW,2.5-WY-WH,.1),(WX,(2.5+WY+WH)/2,ZB),KW),box((.1,2.5,2.2),(1.55,1.25,-.1),KW2)]
hs+=[box((.1,2.5,.9),(-1.55,1.25,-.75),KW2),box((.1,.45,1.35),(-1.55,2.275,.35),KW2),box((.14,2.05,.09),(-1.55,1.02,-.28),WOOD2),box((.14,.09,1.3),(-1.55,2.05,.35),WOOD2)]
hs+=[box((3.1,2.5,.1),(-3.15,1.25,ZB),WALL),box((.1,2.5,2.2),(-4.75,1.25,-.1),WALL2),box((3.1,.12,2.4),(-3.15,-.06,0),'#6b4c3d'),box((6.4,.1,2.4),(-1.6,2.55,-.05),'#5c3a40'),box((6.4,.1,.1),(-1.6,-.07,1.18),WOOD2)]
hs+=[box((.5,.62,.03),(-3.95,1.55,-1.09),'#2c3350'),box((.6,.05,.07),(-3.95,1.22,-1.07),WOOD2),box((.6,.05,.07),(-3.95,1.88,-1.07),WOOD2),box((.05,.68,.07),(-4.22,1.55,-1.07),WOOD2),box((.05,.68,.07),(-3.68,1.55,-1.07),WOOD2),box((.03,.62,.04),(-3.95,1.55,-1.07),WOOD2),
    box((.34,.28,.03),(-2.35,1.62,-1.08),WOOD2),box((.28,.22,.032),(-2.35,1.62,-1.075),'#5f8f7d'),ball((.05,.03,.01),(-2.35,1.61,-1.05),'#d9876f',seg=8)]
BX,BZ=-3.15,.2;hs+=[box((1.62,.16,.74),(BX,.22,BZ),WOOD2),box((.07,.72,.78),(BX-.82,.42,BZ),WOOD2),box((.07,.46,.78),(BX+.82,.3,BZ),WOOD2),box((1.54,.14,.68),(BX,.36,BZ),'#d8ccb4'),ball((.2,.085,.27),(BX-.58,.47,BZ),'#e2d8c2',seg=14),box((1.5,.02,.5),(BX,.012,.85),'#a4606f'),box((1.3,.024,.36),(BX,.014,.85),'#b9788a'),
    group('blanket',(BX+.24,.42,BZ),[ball((.62,.2,.37),(0,0,0),'#c0607e',seg=18),ball((.3,.17,.33),(.24,.05,0),'#b45674',seg=14),box((.07,.03,.72),(-.42,.13,0),'#e2d8c2',rot=(0,0,.35))]),
    box((.34,.42,.3),(-4.42,.21,-.72),WOOD2),cone(.03,.05,.16,(-4.42,.5,-.72),'#b9a27f'),cone(.09,.15,.18,(-4.42,.66,-.72),'#cdb27a',seg=16)]
# the sink, the cupboards, and his things
hs+=[box((1.5,.07,.56),(-.72,.86,-.85),'#c9a878'),box((1.44,.82,.5),(-.72,.42,-.86),'#6f9a8b')]+[q for x in(-1.2,-.72,-.24) for q in(box((.42,.6,.03),(x,.42,-.6),'#7fab9b'),ball(.024,(x+.14,.62,-.575),'#d9c08a',seg=8))]
hs+=[lathe([(.05,-.1),(.2,-.09),(.23,.02),(.25,.03),(.25,.045),(.21,.04),(.18,-.06),(.01,-.07)],(WX,.88,-.84),'#d8dcd4',seg=22,scale=[1.15,1,.8]),box((.05,.2,.12),(-1.15,.99,-.95),'#d9876f',rot=(0,.3,0)),cone(.05,.045,.13,(-.96,.96,-.92),'#e6dcc2',seg=12),cone(.004,.004,.2,(-.96,1.08,-.92),'#d98aa8',seg=5,rot=(0,0,.2))]
hs+=[box((.8,.04,.2),(.95,2.02,-1.0),WOOD)]+[q for x,c in((.68,'#d98aa8'),(.86,'#6fa58f'),(1.04,'#e0b85a')) for q in(cone(.055,.05,.11,(x,2.1,-1.),c,seg=12),path([(x+.05,2.13,-1.),(x+.09,2.1,-1.),(x+.05,2.07,-1.)],.014,.014,c))]+[lathe([(.06,0),(.08,.03),(.085,.14),(.06,.17),(.065,.19)],(1.24,2.04,-1.),'#8a7fae',seg=12)]
hs+=[box((.3,.045,.3),(.22,.46,-.9),WOOD)]+[cone(.02,.028,.46,(.22+a*.11,.22,-.9+b*.11),WOOD2,seg=7) for a in(-1,1) for b in(-1,1)]
T['house']=dict(center=[-3.1,1.3,0],glow=.3,touch=dict(type='pulse'),parts=hs)
tiles=[]
for i in range(7):
    for j in range(5):tiles.append(box((.425,.05,.425),(-1.32+i*.44,-.025,-.95+j*.44),'#d9cba8' if (i+j)%2 else '#7fa594'))
T['floor']=dict(dimTo=.6,center=[0,0,.3],glow=.6,touch=dict(type='pulse'),parts=[box((3.1,.08,2.4),(0,-.075,0),'#5f7a6c')]+tiles)
# the clock's got to two
KX,KY=-1.13,1.78;hand=lambda n,l,w,a:group(n,(KX,KY,ZB+.115),[box((w,l,.008),(0,l*.42,0),INK)],rot=(0,0,a))
T['clock']=dict(dimTo=.5,center=[KX,KY,ZB+.1],glow=.9,touch=dict(type='pulse'),parts=[cone(.235,.235,.05,(KX,KY,ZB+.075),'#c2607c',seg=26,rot=(pi/2,0,0)),cone(.2,.2,.055,(KX,KY,ZB+.08),'#f0e7d0',seg=26,rot=(pi/2,0,0))]+[ball((.014,.014,.006) if i%3 else (.022,.022,.007),(KX+math.sin(i*pi/6)*.165,KY+math.cos(i*pi/6)*.165,ZB+.11),INK if i%3 else '#c2607c',seg=7) for i in range(12)]+[hand('two',.1,.022,-pi/3),hand('twelve',.145,.016,0),group('second',(KX,KY,ZB+.125),[box((.007,.17,.006),(0,.06,0),'#d9447f')]),ball(.014,(KX,KY,ZB+.13),INK,seg=8)])
AC['tick']=dict(dur=round(at('The clock listened')-22,1),targets=[mv('second',None,(0,0,-2*pi*2.35))]);AC['stop']=dict(dur=1.,targets=[mv('second',None,(0,0,-2*pi*2.35-.0))]);AC['tick-on']=dict(dur=110.,targets=[mv('second',None,(0,0,-2*pi*4.2))]);C(20.,'clock','tick');C(at('They did that'),'clock','tick-on')
# the tap
TX_,TZ_=WX,-.98;T['tap']=dict(center=[TX_,1.1,TZ_],glow=1.,touch=dict(type='pulse'),parts=[path([(TX_,.89,TZ_),(TX_,1.16,TZ_),(TX_,1.21,TZ_+.05),(TX_,1.21,TZ_+.13),(TX_,1.15,TZ_+.16)],.04,.04,'#b9c4c4'),cone(.05,.055,.04,(TX_,.905,TZ_),'#9fb0b0',seg=12)]+[q for s,c in((-1,'#c9584e'),(1,'#5a86c4')) for q in(cone(.022,.026,.07,(TX_+s*.15,.92,TZ_),'#b9c4c4',seg=9),box((.1,.022,.024),(TX_+s*.15,.965,TZ_),'#b9c4c4'),ball(.015,(TX_+s*.15,.982,TZ_),c,seg=7))]+[group('drip',(TX_,1.125,TZ_+.16),[ball((.013,.02,.013),(0,0,0),'#a8d0dc',seg=8,emissive=.35)],scale=(.02,.02,.02))])
AC['swell']=dict(dur=.9,targets=[mv('drip',None,None,(1,1,1))]);AC['fall']=dict(dur=.32,targets=[mv('drip',(TX_,.86,TZ_+.16))]);AC['again-soon']=dict(dur=.1,targets=[mv('drip',(TX_,1.125,TZ_+.16),None,(.02,)*3)])
for t in(31.5,34.8,37.4,43.,52.,58.,75.,86.,112.,126.,138.,148.,157.):C(t,'tap','swell');C(t+.95,'tap','fall');C(t+1.4,'tap','again-soon')
AC['forget']=dict(dur=1.,targets=[mv('drip',(TX_,1.125,TZ_+.16),None,(.8,.8,.8))]);C(at('The tap forgot'),'tap','forget')
# the fridge
FX,FZ,FH=.78,-.72,1.62;FC,FC2,IN='#9fc0ae','#aecbba','#dfe6da';fw,fd=.8,.62;zf=FZ+fd/2
fr=[box((.05,FH,fd),(FX+s*(fw/2-.025),FH/2+.06,FZ),FC) for s in(-1,1)]+[box((fw,FH,.05),(FX,FH/2+.06,FZ-fd/2+.02),FC),box((fw,.1,fd),(FX,FH+.02,FZ),FC),box((fw,.1,fd),(FX,.11,FZ),FC),ball((fw/2,.11,fd/2),(FX,FH+.07,FZ),FC,seg=20)]+[cone(.035,.035,.08,(FX+a*.32,.03,FZ+b*.22),INK) for a in(-1,1) for b in(-1,1)]
DX,DZ=FX+fw/2-.02,zf;dw=fw-.02
door=[box((dw,FH-.02,.07),(-dw/2,(FH)/2+.06,.035),FC2),box((dw-.1,FH-.14,.03),(-dw/2,FH/2+.06,-.012),IN),box((.035,.4,.06),(-dw+.09,1.05,.1),'#d9d2bd'),box((dw-.06,.02,.012),(-dw/2,1.24,.073),'#8fb09f'),ball(.022,(-.12,1.52,.075),'#f0cd84',seg=8,emissive=.9),
    box((.1,.12,.02),(-.4,.92,.08),'#d98aa8'),box((.09,.09,.02),(-.24,.72,.08),'#e8c46a'),ball((.045,.045,.012),(-.52,.62,.08),'#7fb0c8',seg=12)]+[box((.17,.21,.008),(-.44,1.42,.075),'#efe6d2',rot=(0,0,.06)),path([(-.49,1.40,.082),(-.46,1.46,.082),(-.42,1.44,.082),(-.4,1.38,.082),(-.45,1.36,.082),(-.49,1.40,.082)],.012,.006,'#3f9a68'),path([(-.47,1.47,.082),(-.455,1.5,.082),(-.44,1.475,.082),(-.425,1.5,.082),(-.415,1.465,.082)],.01,.006,'#d9447f')]
moonmag=[ball((.05,.05,.014),(0,0,0),'#f0dca0',seg=16,emissive=.4)]+[ball((r,r,.006),(x,y,.012),'#d2b878',seg=8,emissive=.25) for x,y,r in((-.015,.014,.012),(.018,-.01,.009),(-.004,-.024,.007))]
arc=lambda n,x,y,z,s,c:group(n,(x,y,z),[path([(math.cos(a)*r*s,math.sin(a)*r,0) for a in [-.75+k*.25 for k in range(7)]],.016,.01,c,emissive=.55) for r in(.09,.15,.21)],scale=(.02,.02,.02))
T['fridge']=dict(center=[FX,.95,zf],glow=.7,idle=dict(type='hum',amp=.007,speed=2.6),touch=dict(type='pulse'),parts=fr+[group('fdoor',(DX,0,DZ),door+[group('moon-mag',(-.16,1.2,.08),moonmag)]),arc('fhum-r',FX+.46,1.5,zf+.05,1,'#cfe6d8'),arc('fhum-l',FX-.46,1.5,zf+.05,-1,'#cfe6d8')])
AC['quiet']=dict(dur=.1,targets=[dict(part=None,idleScale=0.)]);C(.05,'fridge','quiet')
AC['open-fridge']=dict(dur=2.4,targets=[],also=dict(fridge=[mv('fdoor',None,(0,2.0,0))]));AC['shut-fridge']=dict(dur=1.7,targets=[],also=dict(fridge=[mv('fdoor',None,(0,0,0))]))
T['light']=dict(center=[FX,1.5,FZ],glow=.8,touch=dict(type='pulse'),parts=[box((fw-.12,FH-.12,.02),(FX,FH/2+.06,FZ-fd/2+.06),'#fbeec0',emissive=.55),box((fw-.12,.02,fd-.1),(FX,FH-.04,FZ),'#fbeec0',emissive=.6),box((.02,FH-.14,fd-.1),(FX-fw/2+.065,FH/2+.06,FZ),'#efe2b8',emissive=.4),box((.02,FH-.14,fd-.1),(FX+fw/2-.065,FH/2+.06,FZ),'#efe2b8',emissive=.4),ball((.06,.05,.06),(FX,FH-.1,FZ+.1),'#fff3c0',seg=12,emissive=.95)])
SY=(.2,.58,.92,1.24);sh=[box((fw-.13,.018,fd-.1),(FX,y,FZ+.01),'#c9dcd6') for y in SY]+[box((fw-.13,.03,.02),(FX,y+.005,FZ+fd/2-.05),'#e8f0ea') for y in SY]
sh+=[lathe([(.06,0),(.065,.02),(.065,.2),(.035,.27),(.035,.31)],(FX-.22,SY[3]+.01,FZ+.02),'#f4f0e4',seg=14),cone(.037,.037,.03,(FX-.22,SY[3]+.33,FZ+.02),'#5a86c4',seg=11),lathe([(.055,0),(.06,.02),(.06,.13),(.05,.15)],(FX+.2,SY[3]+.01,FZ),'#b5483f',seg=14),cone(.055,.055,.03,(FX+.2,SY[3]+.175,FZ),'#e6dcc6',seg=12),lathe([(.045,0),(.05,.02),(.05,.1),(.04,.115)],(FX+.05,SY[3]+.01,FZ+.08),'#d9a23f',seg=13),cone(.045,.045,.025,(FX+.05,SY[3]+.13,FZ+.08),'#7a9a6a',seg=12)]
sh+=[box((.62,.26,.42),(FX,.34,FZ+.02),'#b9d0c8'),box((.2,.03,.02),(FX,.42,FZ+.24),'#8fb0a6')]+[ball((.05,.05,.05),(FX-.2+.1*k,.5,FZ+.0),c,seg=9) for k,c in enumerate(('#c9584e','#7fae57','#c9584e','#e0a040'))]
T['shelves']=dict(center=[FX,.95,FZ+.1],glow=.5,touch=dict(type='pulse'),parts=sh)
T['butter']=dict(center=[FX-.17,SY[2]+.06,FZ+.1],glow=1.,touch=dict(type='pulse'),parts=[box((.25,.02,.15),(FX-.17,SY[2]+.02,FZ+.1),'#8fb4cc'),box((.18,.075,.09),(FX-.17,SY[2]+.068,FZ+.1),'#f3d878'),box((.045,.075,.091),(FX-.045,SY[2]+.055,FZ+.105),'#f6e08c',rot=(0,0,-.5))])
T['beans']=dict(center=[FX+.19,SY[2]+.08,FZ+.08],glow=1.,touch=dict(type='pulse'),parts=[lathe([(.05,0),(.09,.02),(.13,.09),(.135,.11),(.12,.105),(.08,.04),(.01,.03)],(FX+.19,SY[2]+.01,FZ+.08),'#c2607c',seg=18),ball((.115,.02,.115),(FX+.19,SY[2]+.095,FZ+.08),'#8f4a33',seg=14)]+[ball((.02,.014,.015),(FX+.19+math.cos(a)*q,SY[2]+.112,FZ+.08+math.sin(a)*q),'#a65a3e',seg=6,rot=(0,a,0)) for a,q in((0,.03),(1.1,.07),(2.2,.05),(3.3,.075),(4.4,.05),(5.4,.08))]+[group('lid',(FX+.19,SY[2]+.135,FZ+.08),[lathe([(.01,.0),(.1,.0),(.15,.02),(.155,.028),(.1,.012),(.01,.012)],(0,0,0),'#f0e7d0',seg=20)])])
AC['peep']=dict(dur=1.1,targets=[mv('lid',(FX+.19,SY[2]+.24,FZ+.12),(-.5,0,0))]);AC['back-on']=dict(dur=1.1,targets=[mv('lid',(FX+.19,SY[2]+.135,FZ+.08),(0,0,0))]);C(end('There was a bowl',.6),'beans','peep');C(end('There was a bowl',1.75),'beans','back-on')
on_=[ball((.095,.088,.095),(0,.0,-.0),'#cf9a56',seg=16)]+[ball((.088-.0*i,.082,.012),(0,0,.05),'#f3ead2',seg=18)]+[path([(math.cos(a)*r,math.sin(a)*r*.93,.063) for a in [k*pi/9 for k in range(19)]],.007,.004,'#cdb9a0' if j%2 else '#b99ac0') for j,r in enumerate((.072,.053,.034,.016))]+[cone(.004,.02,.06,(.0,.1,-.0),'#b98a4c',seg=6),path([(-.02,-.085,0),(-.03,-.105,.01)],.004,.004,'#b99a6a'),path([(.01,-.087,0),(.015,-.108,.01)],.004,.004,'#b99a6a')]
ONI=(FX+.0,SY[1]+.115,FZ+.12);T['onion']=dict(center=list(ONI),glow=1.,touch=dict(type='sway',amp=.03,dur=1.4),parts=[lathe([(.01,0),(.1,.0),(.14,.018),(.145,.026),(.1,.01),(.01,.01)],(ONI[0],SY[1]+.012,ONI[2]),'#8fb4cc',seg=18),group('half',ONI,on_)])
# Kevin
k=kevin();k[0]['pos']=[BX+.42,.6,BZ];k[0]['rot']=[0,1.5,1.571]
k[0]['children']+=[arc('khum-r',.34,1.02,.12,1,'#f6d9a0'),arc('khum-l',-.34,1.02,.12,-1,'#f6d9a0')]
T['kevin']=dict(center=[BX-.1,.62,BZ],idle=dict(type='breathe',amp=.006,speed=1.1),touch=dict(type='nod',amp=.03,dur=1.1),parts=k)
T['hat']=dict(center=[BX+.4,1.3,BZ],attachTo='kevin',attachPart='head',revealOnInvite=True,touch=dict(type='nod',amp=.12,dur=1.),parts=[group('crown',(0,.185,-.03),crown(),rot=(-.1,0,0))])
T['wool']=dict(center=[FX,1.2,.3],attachTo='kevin',attachPart='head',revealOnInvite=True,glow=.8,touch=dict(type='pulse'),parts=[group('tuft',(.1,.3,.09),[ball((.04,.034,.036),(a,b,c_),'#efe6d2',seg=9,emissive=.22) for a,b,c_ in((0,0,0),(.03,.012,.0),(-.026,.01,.006),(.006,.028,.0),(.004,-.004,.02))])])
def go(n,p,ry,dur,hop,extra=()):AC[n]=dict(dur=dur,hop=hop,targets=[mv('kevin',p,(0,ry,0))]+list(extra))
D=(0,.98,.03);UP=[mv('head',D,(0,0,0))]
go('sit-up',(BX+.35,.06,.92),.15,2.2,1,UP);C(at('He put his hat on',-1.6),'kevin','sit-up');AC['throw-back']=dict(dur=1.6,targets=[mv('blanket',(BX+.5,.4,BZ),None,(.58,.8,1))]);C(at('He put his hat on',-2.2),'house','throw-back')
h0=end('He put his hat on',.25);go('to-the-door',(-1.6,.0,.5),1.45,2.,5);C(h0,'kevin','to-the-door');go('on-the-floor',(-.35,.0,.42),.35,2.4,5);C(at('The kitchen floor',.1),'kevin','on-the-floor')
AC['one-foot']=dict(dur=.55,targets=[mv('kevin',(-.35,.035,.42),(0,.35,.13)),mv('head',D,(.4,0,0))]);AC['other-foot']=dict(dur=.55,targets=[mv('kevin',(-.35,.035,.42),(0,.35,-.13))]);AC['both']=dict(dur=.5,targets=[mv('kevin',(-.35,0,.42),(0,.35,0)),mv('head',D,(0,0,0))])
f0=at('It was so cold',3.6);C(f0,'kevin','one-foot');C(f0+.8,'kevin','other-foot');C(f0+1.6,'kevin','both')
go('in-front',(FX-.08,0,.34),pi,2.3,4);C(at('He stood in front',-.4),'kevin','in-front');go('listen',(FX-.06,0,-.045),pi,2.2,1,[mv('head',(0,.97,.09),(0,1.15,.16)),mv('wing-one',None,(0,0,1.3)),mv('wing-other',None,(0,0,-1.3))]);C(at('He put his head on'),'kevin','listen')
WN=[mv('wing-one',None,(0,0,.75)),mv('wing-other',None,(0,0,-.75))];go('step-back',(-.12,0,.42),2.35,2.,3,UP+WN);C(at('He opened it',-1.9),'kevin','step-back');AC['look-in']=dict(dur=2.,targets=[mv('head',(0,.97,.09),(.16,.1,.1))]);C(at('There was half an onion'),'kevin','look-in')
SIT=(FX-.1,-.135,.0);AC['sit']=dict(dur=2.8,hop=2,targets=[mv('kevin',SIT,(0,.0,0))]+UP);C(at('So Kevin sat',.2),'kevin','sit');AC['ponder']=dict(dur=1.8,targets=[mv('head',D,(-.14,.25,.1))]);C(at('And he thought about'),'kevin','ponder')
AC['hum']=dict(dur=1.6,byThing=dict(kevin=[mv('head',(0,1.0,.03),(-.2,0,0))],fridge=[dict(part=None,idleScale=1.)]))
AC['k-out']=dict(dur=.75,targets=[mv('khum-r',None,None,(1.1,)*3),mv('khum-l',None,None,(1.1,)*3)]);AC['k-in']=dict(dur=.75,targets=[mv('khum-r',None,None,(.4,)*3),mv('khum-l',None,None,(.4,)*3)]);AC['k-off']=dict(dur=.8,targets=[mv('khum-r',None,None,(.02,)*3),mv('khum-l',None,None,(.02,)*3)])
AC['f-out']=dict(dur=1.2,targets=[mv('fhum-r',None,None,(1.35,)*3),mv('fhum-l',None,None,(1.35,)*3)]);AC['f-in']=dict(dur=1.2,targets=[mv('fhum-r',None,None,(.6,)*3),mv('fhum-l',None,None,(.6,)*3)])
t=end('And he hummed',.6)
while t<at('Kevin stopped')-.4:C(t,'kevin','k-out');C(t+.95,'kevin','k-in');t+=1.9
AC['stop-humming']=dict(dur=1.6,targets=[mv('head',D,(0,.3,.08)),mv('khum-r',None,None,(.02,)*3),mv('khum-l',None,None,(.02,)*3)])
t=end('And it joined in',.6)
while t<J['length']-4:C(t,'fridge','f-out');C(t+1.5,'fridge','f-in');t+=3.
AC['lean']=dict(dur=4.,targets=[mv('kevin',(SIT[0],SIT[1],SIT[2]-.03),(-.07,0,0)),mv('head',(0,.965,-.0),(-.05,-.12,-.12))])
AC['shut-one-eye']=dict(dur=2.2,targets=[mv('lid-one',None,None,(1,1,1))]);AC['shut-other-eye']=dict(dur=2.6,targets=[mv('lid-other',None,None,(1,1,1)),mv('head',(0,.95,.04),(.12,-.1,-.14))])
HOLD=[mv('wing-one',(-.24,.5,.12),(0,1.25,.1)),mv('wing-other',(.24,.5,.12),(0,-1.25,-.1))];AC['hold']=dict(dur=3.,targets=HOLD);C(at('In the morning',-2.6),'kevin','hold')
AC['let-go']=dict(dur=.6,targets=[mv('moon-mag',None,None,(.02,)*3)]);C(at('In the morning',-.6),'fridge','let-go')
MG=(SIT[0]+.0,.42,.43);T['fridge-magnet']=dict(center=list(MG),revealOnInvite=True,keepsake=True,touch=dict(type='pulse'),sound=dict(kind='chime',cooldown=4.,freq=784.),parts=[group('magnet',MG,[dict(q) for q in moonmag],rot=(-.25,0,0),scale=(1.5,1.5,1.5))])
# what's outside
H=[dict(x=-.5,z=-15,r=7,h=2.1),dict(x=5,z=-24,r=9,h=2.6)];g=lambda x,z:height(H,x,z)-.3
wn=[box((WW+.2,.06,.24),(WX,WY-.03,ZB+.04),WOOD),box((WW+.16,.06,.14),(WX,WY+WH+.03,ZB+.02),WOOD)]+[box((.06,WH,.14),(WX+s*(WW/2+.03),WY+WH/2,ZB+.02),WOOD) for s in(-1,1)]+[box((.03,WH,.04),(WX,WY+WH/2,ZB),WOOD),box((WW,.03,.04),(WX,WY+WH/2+.04,ZB),WOOD)]
wn+=[path([(WX-WW/2-.02,WY+WH-.02,ZB+.11),(WX+WW/2+.02,WY+WH-.02,ZB+.11)],.02,.02,'#d9c08a')]+[box((.12-.01*k,.34+.05*(k%2),.02),(WX+s*(WW/2-.05-.085*k),WY+WH-.2,ZB+.11),('#d98aa8','#cf7d9c')[k%2]) for s in(-1,1) for k in range(2)]
hill=[dict(type='ground',size=[26,26],segments=[26,26],pos=[0,-.3,-15],hills=H,color='#5f8a62'),lathe([(.34,-.1),(.2,.1),(.15,.5),(.17,.95),(.1,1.2)],(.55,g(.55,-13.6),-13.6),'#6d5343',seg=10)]+[ball((a,a*.72,a),(.55+x,g(.55,-13.6)+y,-13.6+z),c,seg=11) for x,y,z,a,c in((0,1.7,0,.62,'#7a9a5a'),(-.55,1.5,.1,.46,'#6b8d55'),(.55,1.55,.05,.48,'#86a561'),(0,2.0,0,.45,'#7a9a5a'))]
fl=[]
for x,z in((-1.6,-12.4),(-.9,-11.8),(-.4,-12.6),(-2.2,-13.2),(-1.2,-13.4),(.1,-11.7),(1.5,-12.6),(-1.9,-11.5)):fl+=[ball((.3,.2,.22),(x,g(x,z)+.18,z),'#c9c0b0',seg=9),ball((.1,.08,.08),(x+.3,g(x,z)+.2,z),'#3a3338',seg=6),cone(.1,.075,.09,(x+.28,g(x,z)+.33,z),'#d9447f',seg=6)]
moon=[ball((.85,.85,.3),(-2.5,4.75,-26),'#e2cd94',seg=24,emissive=.45)]+[ball((r*.85,r*.85,.05),(-2.5+x*.8,4.75+y*.8,-25.72),'#c9b075',seg=9,emissive=.3) for x,y,r in((-.35,.3,.22),(.3,-.25,.2),(.35,.4,.12))]
T['window']=dict(dimTo=.4,center=[WX,WY+WH/2,ZB],glow=.45,idle=dict(type='glow',amp=.02,speed=.4),touch=dict(type='pulse'),parts=wn+hill+fl+moon)
st=dict(type='copies',maxBatchTriangles=9000,template=[ball(.055,(0,0,0),'#cbbd98',seg=5,emissive=.8)],instances=[dict(pos=r3((R.uniform(-11,9),R.uniform(3.5,13),-29)),scale=[q:=round(R.uniform(.5,1.3),2),q,q]) for _ in range(120)])
out_=[dict(type='copies',maxBatchTriangles=9000,template=[ball(.05,(0,0,0),'#cbbd98',seg=5,emissive=.7)],instances=[dict(pos=r3((R.uniform(-9,7),R.uniform(3.2,9),-1.6-R.random()*3)),scale=[q:=round(R.uniform(.4,1.),2),q,q]) for _ in range(70)])]
scenery=[dict(parts=[st]),dict(parts=out_,dim=.8)]
n=lambda p,k:[p+str(i) for i in range(k)]
PLAY={no('It was very quiet'):dict(type='touch'),no('Kevin lay there'):dict(type='touch'),no('The clock was'):dict(type='touch'),no('The tap was'):dict(type='touch'),no('It was the fridge'):dict(type='touch'),no('He put his hat on'):dict(type='carry',pieces=[dict(part='crown',**{'from':[.24,.3]},big=1.35)]),no('The kitchen floor'):dict(type='paint',size=.62,dabs=8),
 no('He opened it'):dict(type='touch',do='open-fridge'),no('It was all still'):dict(type='touch'),no('There was the butter'):dict(type='touch'),no('There was a bowl'):dict(type='touch'),no('There was half'):dict(type='touch'),no('He shut the door'):dict(type='touch',do='shut-fridge'),no('And he hummed'):dict(type='touch')}
K=lambda t,dur,pos,target,fov=46:dict(at=round(t,2),dur=dur,pos=r3(pos),target=r3(target),fov=fov)
KIT=((.1,1.62,6.1),(.08,1.18,0),46);FR=((FX-.15,1.35,3.0),(FX-.02,1.02,-.6),44);SITC=((FX-.4,1.05,3.3),(FX-.12,.72,.0),42)
CAM=[K(0,0,(BX,1.75,5.6),(BX,1.12,0),46),K(at('Kevin lay there',-1.),5,(BX-.25,1.55,3.5),(BX-.3,.72,.1),44),K(at('The clock was',-1.8),5.5,(-.75,1.75,2.7),(-.98,1.62,-1),42),K(at('The tap was',-1.8),4.,(WX+.35,1.5,1.35),(WX,1.08,-1),42),K(at('It was the fridge',-1.6),4.5,*KIT),
 K(at('He put his hat on',-2.6),4.4,(BX+.45,1.45,4.3),(BX+.3,.95,.4),44),K(end('He put his hat on',.4),4.4,(-1.1,1.6,4.9),(-.85,.95,.2),46),K(at('It was so cold',.4),5,(-.2,1.25,3.6),(-.32,.55,.35),44),K(at('He stood in front',-.8),5,(-.45,1.6,4.9),(.45,1.08,-.2),44),K(at('He put his head on',-.2),6,(-.75,1.35,2.6),(FX-.1,1.05,-.2),42),K(at('He opened it',-2.),4.4,(.15,1.55,4.5),(.5,1.05,-.4),44),
 K(at('It was all still',.2),5,(FX-.2,1.4,2.05),(FX,1.05,-.7),44),K(at('There was the butter',-.6),4,(FX-.12,1.32,.95),(FX-.03,1.0,-.62),46),K(at('There was half',-1.2),4,(FX-.04,1.05,.75),(FX,.7,-.6),44),K(at('Somebody else',2.5),6,(.1,1.55,4.5),(.45,1.05,-.4),44),K(at('So Kevin sat',-1.),6,(FX-.55,1.2,3.9),(FX-.18,.85,-.1),44),K(at('And he hummed',-1.2),6,*SITC),
 K(at('The clock listened',-1.6),4.6,(-.35,1.7,3.1),(-.75,1.55,-1),42),K(at('And after a bit',-1.),6,(.1,1.5,4.6),(.35,1.08,-.3),44),K(at("They weren't in tune"),12,*KIT),K(at('Outside the window',-1.4),7,(WX+.12,1.62,1.35),(WX+.0,1.62,-4),44),K(at("He'd still got a bit",-1.8),5.5,(FX-.3,1.35,2.1),(FX-.07,1.0,.05),42),K(at('Kevin stopped',-1.),6,*SITC),K(at("It didn't need him"),12,(.05,1.5,5.2),(.2,1.05,-.2),45),
 K(at('A fridge is warm',-1.),8,(FX-.85,.95,2.8),(FX-.1,.72,-.1),42),K(at("It was still two",-1.4),6,(-.2,1.6,4.6),(-.2,1.25,-.5),45),K(at('He shut the one',-1.4),6,(FX-.35,1.08,2.5),(FX-.1,.82,.05),40),K(at('The hill went',-1.4),7,*KIT),K(at('In the morning',-2.),8,(FX-.3,1.1,2.2),(FX-.1,.68,.1),40),K(at('You can stop',-1.),22,(.05,1.75,7.6),(.05,1.25,0),46)]
if __name__=='__main__':out(dict(format='scene-format/1',sky='#15131c',fog=dict(color='#17151f',near=30.,far=60.),light=dict(dir=[-.25,.6,.8],color='#e6c892',ambient='#48465a'),camera=dict(keyframes=CAM),things=T,actions=AC,cues=sorted(CU,key=lambda c:c['at']),waitsUntil=at("He hasn't got any"),play={str(k):v for k,v in PLAY.items()},scenery=scenery,keepsakes={}),os.path.join(HERE,ID+'.json'))
