#!/usr/bin/env python3
"""The place for "One window on": a house at the edge of the wood, and the two people in it. python3 scenes/woods-3.py
The times come from audio/one-window-on.json, so if the voice changes, run this again."""
from parts import *
import os,random
S=Story('one-window-on',os.path.dirname(os.path.abspath(__file__)));T,AC,C,at,end,no=S.T,S.A,S.C,S.at,S.end,S.no
R=random.Random(4);pi=math.pi;TINY=(.02,.02,.02)
WALL,WALL2,WOOD,WOOD2,ROOF='#a08a70','#8b765f','#b08560','#7d5a43','#7a4650'
X,ZF,ZB,F,H=1.9,1.1,-1.3,.12,2.65                           # half as wide, front, back, floor, how high
# the house, with nothing on the front
hs=[box((2*X,H,.1),(0,F+H/2,ZB),WALL),box((.1,H,ZF-ZB),(-X,F+H/2,(ZF+ZB)/2),WALL2),box((.1,H,ZF-ZB),(X,F+H/2,(ZF+ZB)/2),WALL2),box((2*X+.1,.1,ZF-ZB+.1),(0,F-.05,(ZF+ZB)/2),WOOD2),box((2*X+.1,.1,ZF-ZB+.1),(0,F+H,(ZF+ZB)/2),WOOD2)]
hs+=[box((.27,.012,2.3),(-1.72+i*.285,F+.006,-.1),['#8f6a4c','#987152','#866246'][i%3]) for i in range(13)]
RY=F+H+.05;rl=math.hypot(X+.35,1.5);ra=math.atan2(1.5,X+.35)
hs+=[box((rl+.06,.12,ZF-ZB+.7),(s*(X+.35)/2,RY+.75,(ZF+ZB)/2),ROOF if s<0 else '#6d3e49',rot=(0,0,-s*ra)) for s in(-1,1)]
hs+=[box((2*(X+.1)*(1-(j+.5)/8),.2,.08),(0,RY+.08+j*.185,ZF-.02),WALL if j%2 else '#a6906f') for j in range(8)]+[box((.42,1.2,.42),(1.05,RY+1.15,-.5),'#8f5f55'),box((.52,.1,.52),(1.05,RY+1.78,-.5),'#7a4e48')]
hs+=[box((.74,2.0,.05),(1.43,F+1.0,ZB+.07),'#6f8f7a'),box((.86,.07,.07),(1.43,F+2.04,ZB+.07),WOOD2),box((.06,2.0,.07),(1.03,F+1.0,ZB+.07),WOOD2),box((.06,2.0,.07),(1.83,F+1.0,ZB+.07),WOOD2),ball(.035,(1.16,F+1.0,ZB+.12),'#d9c08a',seg=8),box((1.5,.014,.9),(-.1,F+.016,.55),'#7d4f62'),box((1.34,.016,.76),(-.1,F+.018,.55),'#94617a')]
WW,WH,WY=1.24,1.1,F+1.52
# the front of it's on a hinge, on the left
def hung(name,ch):
    for q in ch:
        if q['type']=='path':q['points']=[[a+X,b,c-ZF] for a,b,c in q['points']]
        else:q['pos']=[q['pos'][0]+X,q['pos'][1],q['pos'][2]-ZF]
    return group(name,(-X,0,ZF),ch)
fr=[box((X-WW/2,H,.12),(s*(X+WW/2)/2,F+H/2,ZF),WALL) for s in(-1,1)]+[box((WW,WY-WH/2-F,.12),(0,(F+WY-WH/2)/2,ZF),WALL),box((WW,F+H-WY-WH/2,.12),(0,(F+H+WY+WH/2)/2,ZF),WALL)]
fr+=[box((.1,H,.14),(s*(X-.03),F+H/2,ZF),WOOD2) for s in(-1,1)]+[ball((.1,.07,.02),(R.uniform(-1.75,1.75),R.uniform(.3,.85),ZF+.06),'#8f7a62',seg=7) for _ in range(9)]
hs.append(hung('front',fr));T['house']=dict(center=[0,1.6,0],glow=.3,touch=dict(type='pulse'),parts=hs)
fw=[box((WW+.24,.07,.3),(0,WY-WH/2-.03,ZF+.06),WOOD2),box((WW+.2,.09,.18),(0,WY+WH/2+.04,ZF),WOOD2)]+[box((.09,WH,.18),(s*(WW/2+.04),WY,ZF),WOOD2) for s in(-1,1)]+[box((.04,WH,.05),(0,WY,ZF+.03),WOOD2),box((WW,.04,.05),(0,WY+.1,ZF+.03),WOOD2)]
fw+=[box((.4,WH+.06,.05),(s*(WW/2+.29),WY,ZF+.09),'#5f8272') for s in(-1,1)]+[box((.3,.03,.02),(s*(WW/2+.29),WY+y,ZF+.125),'#4e6d5f') for s in(-1,1) for y in(-.36,-.12,.12,.36)]
blind=group('blind',(X,WY+WH/2-ZF*0,-.03),[box((WW,WH,.02),(0,-WH/2,0),'#d9a75c',emissive=.42)]+[box((WW,.012,.024),(0,-WH*k/6,0),'#c28f4a',emissive=.35) for k in range(1,6)]+[box((WW-.1,.04,.035),(0,-WH+.02,.004),'#c08f52',emissive=.3)])
w=hung('win',fw);w['children'].append(blind);T['window']=dict(center=[0,WY,ZF],glow=.7,dimTo=.5,idle=dict(type='glow',amp=.04,speed=.45),touch=dict(type='pulse'),parts=[w])
OPEN=-1.72;UP=mv('blind',None,None,(1,.05,1))
AC['open-up']=dict(dur=4.6,targets=[mv('front',None,(0,OPEN,0))],also=dict(window=[mv('win',None,(0,OPEN,0)),UP]))
AC['close-up']=dict(dur=6.,targets=[mv('front',None,(0,0,0))],also=dict(window=[mv('win',None,(0,0,0))]));C(end('And the other one says, yes',.4),'house','close-up')
AC['blind-down']=dict(dur=5.,targets=[mv('blind',None,None,(1,1,1))]);C(end('And the other one says, yes',2.2),'window','blind-down')
# the desk
DY=F+.8;DZ=-.18;desk=[box((1.9,.07,.86),(0,DY-.035,DZ),WOOD),box((1.8,.1,.05),(0,DY-.12,DZ-.36),WOOD2)]+[box((.08,.74,.08),(s*.87,F+.37,DZ+z),WOOD2) for s in(-1,1) for z in(-.35,.35)]
desk+=[box((.2,.05,.27),(-.8,DY+.025,-.4),'#6f93b8',rot=(0,.2,0)),box((.19,.045,.25),(-.79,DY+.072,-.4),'#c9826b',rot=(0,-.1,0)),box((.17,.04,.23),(-.8,DY+.115,-.41),'#d9c48a',rot=(0,.35,0)),cone(.055,.05,.12,(-.62,DY+.06,-.5),'#8a7fae',seg=12)]+[cone(.008,.008,.17,(-.62+a,DY+.13,-.5+b),c,seg=5,rot=(b*6,0,-a*8)) for a,b,c in((-.02,.01,'#d98a55'),(.015,-.01,'#6fa58f'),(.02,.02,'#c2607c'))]
desk+=[box((.07,.012,.1),(-.55+i*.13,DY+.006,.18+(i%2)*.03),c,rot=(0,i*.7,0)) for i,c in enumerate(('#e6dcc2','#d9b0a0'))]
T['desk']=dict(center=[0,DY,DZ],glow=.6,touch=dict(type='pulse'),parts=desk)
# the one with the hands. That's a coat with a bird's head on it, and it's nobody's business
BR,BR2='#77543c','#664632'
def arm(n,s):return group(n,(-.46+s*.24,DY+.27,-.6),[cone(.075,.1,.36,(s*.03,-.1,.13),BR,seg=10,rot=(1.05,0,s*.2)),cone(.07,.08,.12,(s*.05,-.19,.29),BR2,seg=10,rot=(1.2,0,0)),ball((.055,.04,.07),(s*.045,-.225,.375),'#dcae90',seg=10)]+[ball((.016,.016,.04),(s*.045+q*.032,-.235,.43),'#dcae90',seg=6) for q in(-1,0,1)])
one=[lathe([(.3,0),(.34,.15),(.32,.4),(.25,.62),(.13,.74),(.01,.76)],(-.46,F+.5,-.72),BR,seg=18)]+[ball((.06,.09,.02),(-.46+math.sin(a)*.3,F+.74+j*.14,-.72+math.cos(a)*.3),BR2 if (i+j)%2 else '#86603f',seg=7,rot=(-.1,a,0)) for j in range(3) for i,a in enumerate((-.8,-.27,.27,.8))]
one+=[group('one-head',(-.46,F+1.38,-.7),[ball((.25,.25,.24),(0,.03,-.03),'#ece4d2',seg=20),ball((.18,.175,.1),(0,-.02,.145),'#dcae90',seg=16),cone(.005,.075,.17,(0,.16,.25),'#e0ac44',seg=10,rot=(1.95,0,0))]+[q for s in(-1,1) for q in(ball((.045,.045,.03),(s*.13,.15,.165),'#f4eede',seg=9),ball((.022,.024,.02),(s*.135,.15,.19),INK,seg=8),cone(.005,.03,.13,(s*.1,.25,-.03),'#ece4d2',seg=5,rot=(-.5,0,-s*.5)))]+
     [group('one-awake',(0,-.02,.24),[ball((.02,.024,.014),(s*.065,.015,0),INK,seg=8) for s in(-1,1)]),group('one-shut',(0,-.02,.243),[path([(s*.065-.026,.012,0),(s*.065,0,.004),(s*.065+.026,.012,0)],.009,.008,INK) for s in(-1,1)],scale=TINY),path([(-.05,-.07,.238),(-.02,-.09,.243),(.02,-.09,.243),(.05,-.07,.238)],.011,.008,'#8a4c42')]+[ball((.03,.018,.01),(s*.115,-.055,.215),'#d98f80',seg=7) for s in(-1,1)]),arm('one-arm',-1),arm('one-hand',1)]
# and the one with the light
LX,LZ=.44,-.42;LG,LG2='#8fb56e','#8fbb74'
light=[cone(.09,.15,.05,(0,.025,0),'#b9975a',seg=16),cone(.028,.045,.12,(0,.1,0),'#b9975a',seg=10),group('glow',(0,.3,0),[ball((.21,.17,.18),(0,0,0),LG,seg=20,emissive=.42),ball((.075,.075,.07),(-.105,.145,.03),LG,seg=12,emissive=.42),ball((.075,.075,.07),(.105,.145,.03),LG,seg=12,emissive=.42),path([(-.1,-.02,.158),(-.05,-.05,.172),(0,-.058,.178),(.05,-.05,.172),(.1,-.02,.158)],.012,.01,'#4e7a45')]+
    [group('l-awake',(0,.15,.09),[ball((.026,.03,.018),(s*.105,0,0),'#2f4a33',seg=9) for s in(-1,1)]),group('l-shut',(0,.15,.096),[path([(s*.105-.03,.01,0),(s*.105,-.004,.006),(s*.105+.03,.01,0)],.011,.008,'#3d5f3c') for s in(-1,1)],scale=TINY)])]
T['two']=dict(center=[0,F+1.3,-.5],glow=.6,idle=dict(type='breathe',amp=.004,speed=.9),touch=dict(type='nod',amp=.015,dur=1.2),crowd=['one','other'],parts=[group('one',(0,0,0),one),group('other',(LX,DY,LZ),light)])
h0=(-.46,F+1.38,-.7);head=lambda x,y,z:mv('one-head',h0,(x,y,z));gl=lambda k,x=0,z=0:mv('glow',(0,.3,0),(x,0,z),k)
AC['one-says']=dict(dur=.7,targets=[head(.05,.55,.06)]);AC['one-looks']=dict(dur=1.6,targets=[head(.32,.12,0)]);AC['one-up']=dict(dur=1.4,targets=[head(0,.3,-.05)])
AC['other-says']=dict(dur=.45,targets=[gl(1.09,-.06,.05)]);AC['other-said']=dict(dur=.8,targets=[gl(1.)]);AC['other-looks']=dict(dur=1.2,targets=[gl(1.,.14,.1)])
def one(t):C(t,'two','one-says')
def oth(t,d=1.):C(t,'two','other-says');C(t+d,'two','other-said')
C(at("They've got a big piece"),'two','one-looks');C(at("They've got a big piece",1.6),'two','other-looks')
one(at('One of them says, what if'));oth(at('And the other one says, oh'));C(at('And then neither'),'two','one-looks');one(at('And one of them says, well'));oth(at('And the other one says, no, look'),2.6);C(at("We didn't know"),'two','one-looks');C(at('So they rub it out'),'two','other-looks')
C(at('One of them says something',.2),'two','one-up');oth(end("And it's a while",-1.),1.4);C(at("It doesn't mind"),'two','one-looks')
AC['goodnight']=dict(dur=2.4,targets=[head(.05,.6,.08),mv('one-awake',None,None,TINY),mv('one-shut',None,None,(1,1,1))])
AC['say-yes']=dict(dur=1.,targets=[gl(1.1,-.04,.08)]);AC['light-low']=dict(dur=4.,targets=[gl(.96,.1,.04),mv('l-awake',None,None,TINY),mv('l-shut',None,None,(1,1,1))])
C(at('And the other one says, yes'),'two','say-yes');C(at('And the other one says, yes',1.6),'two','light-low')
# the paper
PX,PZ,PW,PD=-.02,-.02,1.0,.56;PY=DY+.012
pp=[box((PW,.012,PD),(0,0,0),'#e9e2ce')]+[box((.004,.004,PD-.02),(-PW/2+PW*i/16,.007,0),'#a9c3cf') for i in range(1,16)]+[box((PW-.02,.004,.004),(0,.007,-PD/2+PD*i/9),'#a9c3cf') for i in range(1,9)]
T['paper']=dict(center=[PX,PY,PZ],glow=.9,touch=dict(type='pulse'),dimTo=.4,parts=[group('sheet',(PX,PY,PZ),pp+[cone(.022,.022,PD,(-PW/2,.018,0),'#e0d8c2',seg=8,rot=(pi/2,0,0))],rot=(0,.04,0))])
Q=lambda *p:[(a,.0,b) for a,b in p];lin=lambda p,c='#3f5f8a',w=.011:path(Q(*p),w,.006,c);circ=lambda x,z,r,c='#3f5f8a',n=13:lin([(x+math.cos(i*2*pi/(n-1))*r,z+math.sin(i*2*pi/(n-1))*r) for i in range(n)],c,.009)
# from where we're sat, down the page is towards us
dr=[lin([(-.3,.06),(-.24,.13),(-.12,.17),(.04,.165),(.13,.12),(.18,.05),(-.3,.06)]),lin([(-.07,.055),(-.065,-.21)]),lin([(-.05,-.2),(.13,.03),(-.05,.03),(-.05,-.2)]),lin([(-.085,-.16),(-.22,.03),(-.085,.03)]),lin([(-.36,.215),(-.3,.2),(-.24,.215),(-.18,.2),(-.12,.215),(-.06,.2),(0,.215),(.06,.2),(.12,.215),(.18,.2)],'#5a86a4',.008)]
dr+=[circ(.29,-.18,.032),circ(.29,-.07,.032),circ(.41,-.125,.036),lin([(.32,-.17),(.375,-.135)],w=.008),lin([(.32,-.08),(.375,-.115)],w=.008),lin([(.41,-.085),(.41,.02),(.2,.05)],w=.008),lin([(.41,-.143),(.41,-.107)],w=.008),lin([(.392,-.125),(.428,-.125)],w=.008)]
leaf=lambda i,x,z,a:group('leaf-'+str(i),(x,.004,z),[ball((.034,.006,.018),(0,0,0),['#6fa85a','#87b75f','#5d974f'][i%3],seg=9),box((.066,.004,.004),(0,.006,0),'#467a3e')],rot=(0,a,0),scale=TINY)
LV=[(-.01,-.09,1.1),(.03,-.03,.7),(-.02,.0,.2),(.07,.005,2.6),(-.02,-.145,1.3),(-.12,-.06,2.2),(-.15,-.01,1.9),(-.115,.005,.5),(-.19,.012,2.7)]
wrong=[(-.04,-.12),(.03,-.04),(-.02,.03),(.09,.08),(.06,.14),(.17,.15),(.21,.21),(.33,.2),(.44,.255)]
seg=lambda i:group('oops-'+str(i),(wrong[i][0],.01,wrong[i][1]),[path([(0,0,0),(wrong[i+1][0]-wrong[i][0],0,wrong[i+1][1]-wrong[i][1])],.017,.007,'#c2473f')],scale=TINY)
T['drawing']=dict(center=[PX,PY+.02,PZ],glow=1.,litWith=None,touch=dict(type='pulse'),parts=[group('lines',(PX,PY+.011,PZ),dr+[leaf(i,*l) for i,l in enumerate(LV)]+[seg(i) for i in range(8)],rot=(0,.04,0))]);T['drawing'].pop('litWith')
for i in range(len(LV)):AC[f'leaf-{i}']=dict(dur=.7,targets=[mv(f'leaf-{i}',None,None,(1,1,1))]);C(end('And the other one says, oh',.1)+i*.32,'drawing',f'leaf-{i}')
for i in range(8):AC[f'oops-{i}']=dict(dur=.3,targets=[mv(f'oops-{i}',None,None,(1,1,1))]);C(at('And then something in the drawing',1.2)+i*.3,'drawing',f'oops-{i}')
# rubbing it out
RB=(.62,DY+.03,.12);def_=lambda i:(PX+wrong[i][0],PY+.04,PZ+wrong[i][1])
T['rubber']=dict(center=list(RB),glow=1.,touch=dict(type='hop',amp=.04,dur=.7),parts=[group('rub',RB,[box((.11,.045,.06),(.02,0,0),'#d9849c'),box((.05,.046,.061),(-.055,0,0),'#7fa0c0')],rot=(0,.4,0))])
r0=end('So they rub it out',.35)
for k,i in enumerate((7,6,5,4,3)):
    AC[f'rub-{i}']=dict(dur=.42,hop=1,targets=[mv('rub',def_(i),(0,.4+(k%2)*.5,0))]);C(r0+k*.44,'rubber',f'rub-{i}');AC[f'gone-{i}']=dict(dur=.35,targets=[mv(f'oops-{i}',None,None,TINY)]);C(r0+k*.44+.15,'drawing',f'gone-{i}')
AC['rub-rest']=dict(dur=1.4,targets=[mv('rub',RB,(0,.9,0))]);C(r0+2.5,'rubber','rub-rest')
# the mug, and him
MG=(.86,DY,.1);mug=[lathe([(.01,.005),(.055,.0),(.06,.01),(.063,.13),(.055,.13),(.052,.03),(.01,.02)],(0,0,0),'#5f86b0',seg=16),cone(.052,.052,.01,(0,.1,0),'#6b4632',seg=14),path([(.06,.105,0),(.1,.09,0),(.1,.045,0),(.06,.03,0)],.016,.016,'#5f86b0')]
T['mug']=dict(center=[MG[0],DY+.08,MG[2]],glow=1.,touch=dict(type='nod',amp=.05,dur=.9),parts=[group('mug',MG,mug,rot=(0,-.6,0))]);AC['on-the-corner']=dict(dur=2.6,targets=[mv('mug',(PX+PW/2-.07,PY+.01,PZ+PD/2-.08),(0,-.6,0))]);C(at('So they put the paper flat',2.4),'mug','on-the-corner')
TAN,TAN2='#c29a68','#a88152';DG=(.08,F,.12)
dog=[ball((.44,.19,.26),(0,.18,0),TAN,seg=18),ball((.2,.18,.2),(.27,.17,.05),TAN,seg=14),ball((.17,.08,.11),(.22,.07,.2),TAN2,seg=11),ball((.13,.05,.06),(-.12,.05,.27),TAN,seg=9),ball((.13,.05,.06),(-.2,.045,.2),TAN2,seg=9),path([(.42,.12,-.02),(.52,.07,.12),(.45,.05,.27),(.3,.05,.34)],.07,.06,TAN2),
     group('dog-head',(-.36,.17,.14),[ball((.155,.13,.14),(0,0,0),TAN,seg=16),ball((.105,.075,.08),(-.11,-.035,.05),'#d8b98a',seg=12),ball((.035,.028,.03),(-.2,-.015,.08),INK,seg=8),ball((.06,.1,.03),(.06,.02,.13),TAN2,seg=9,rot=(.2,.2,.5)),ball((.06,.1,.03),(.05,.05,-.12),TAN2,seg=9,rot=(-.3,0,.4)),path([(-.07,.035,.125),(-.045,.022,.134),(-.02,.032,.137)],.012,.01,INK)])]
T['dog']=dict(center=[DG[0],F+.25,DG[2]],glow=.9,idle=dict(type='breathe',amp=.012,speed=.7),touch=dict(type='nod',amp=.02,dur=1.),parts=[group('dog',DG,dog)])
AC['sigh']=dict(dur=3.,targets=[mv('dog',DG,(0,0,0),(1.02,.86,1.03)),mv('dog-head',(-.37,.13,.16),(0,0,.1))])
# the shelf, and what's on it
SY=F+1.86;SZ=ZB+.2;sh=[box((1.75,.06,.36),(-.72,SY-.03,SZ),WOOD)]+[box((.05,.2,.24),(x,SY-.14,SZ-.04),WOOD2) for x in(-1.4,-.05)]
hand=lambda l,wd,a:group('h'+str(l),(0,.15,.075),[box((wd,l,.008),(0,l*.42,0),INK)],rot=(0,0,a))
ck=group('two-clock',(-1.36,SY,SZ+.03),[cone(.14,.14,.1,(0,.15,0),'#c2607c',seg=20,rot=(pi/2,0,0)),cone(.115,.115,.11,(0,.15,.0),'#efe6d2',seg=20,rot=(pi/2,0,0)),hand(.07,.016,-pi/3),hand(.1,.011,0),ball(.014,(0,.15,.075),INK,seg=6),cone(.012,.02,.05,(-.08,.02,0),'#c2607c',seg=6),cone(.012,.02,.05,(.08,.02,0),'#c2607c',seg=6),ball((.05,.035,.05),(-.08,.29,0),'#d9b25a',seg=9),ball((.05,.035,.05),(.08,.29,0),'#d9b25a',seg=9)])
pn=group('piano',(-.93,SY,SZ+.02),[box((.34,.24,.12),(0,.13,-.05),'#7a4c3a'),box((.38,.03,.15),(0,.26,-.045),'#8c5a44'),box((.34,.035,.12),(0,.11,.06),'#7a4c3a'),box((.3,.016,.075),(0,.135,.07),'#efe8d6')]+[box((.012,.014,.042),(-.125+i*.042,.148,.055),INK) for i in range(7) if i not in(2,6)]+[box((.03,.1,.03),(s*.14,.05,.1),'#6b4232') for s in(-1,1)])
fg=group('frogger',(-.42,SY,SZ+.02),[box((.28,.2,.2),(0,.11,0),'#6f8f9f'),box((.16,.09,.012),(-.03,.13,.102),'#26332f'),path([(-.095,.115,.111),(-.06,.115,.111),(-.045,.15,.111),(-.03,.1,.111),(-.015,.115,.111),(.035,.115,.111)],.007,.004,'#8fd07a',emissive=.7),ball(.022,(.09,.15,.1),'#8fd07a',seg=8,emissive=.8),cone(.016,.016,.02,(.09,.08,.105),'#d9c08a',seg=8,rot=(pi/2,0,0)),cone(.005,.008,.2,(.09,.3,0),'#9fb0b0',seg=5,rot=(0,0,-.2)),lathe([(.01,0),(.05,.015),(.075,.045),(.065,.04),(.01,.02)],(.11,.4,0),'#9fb0b0',seg=12,rot=(.9,0,-.3))])
T['shelf']=dict(center=[-.72,SY+.1,SZ],glow=.8,touch=dict(type='pulse'),parts=sh+[ck,pn,fg])
BX=.56;bw,bh=.84,.62
let=lambda s,x,y:[path([(x+a*.052,y+b*.052,0) for a,b in st],.014,.006,'#5a4030') for st in {'n':[[(0,0),(0,1.2)],[(0,.8),(.4,1.2),(.8,.9),(.8,0)]],'o':[[(.4,0),(0,.5),(.4,1.2),(.85,.6),(.4,0)]],'t':[[(.35,1.8),(.35,.2),(.7,0)],[(0,1.2),(.75,1.2)]],'y':[[(0,1.2),(.4,.3)],[(.85,1.2),(.2,-.7)]],'e':[[(0,.6),(.8,.65),(.4,1.2),(0,.6),(.3,0),(.8,.15)]],',':[[(.2,.2),(0,-.3)]]}[s]]
lt=[];lx=-.27
for ch in 'not yet':
    if ch!=' ':lt+=let(ch,lx,0)
    lx+=.052*(1.35 if ch!=' ' else .9)
CB,CB2='#b99468','#a27f56'
bxp=[box((bw,bh,.02),(0,bh/2,.2),CB),box((bw,bh,.02),(0,bh/2,-.2),CB2),box((.02,bh,.4),(-bw/2,bh/2,0),CB2),box((.02,bh,.4),(bw/2,bh/2,0),CB2),box((bw,.02,.4),(0,.01,0),CB2),box((bw,.012,.2),(0,bh+.06,.27),CB,rot=(-.75,0,0)),box((.2,.012,.4),(-bw/2-.08,bh+.05,0),CB2,rot=(0,0,-.7)),box((.2,.012,.4),(bw/2+.08,bh+.05,0),CB2,rot=(0,0,.7)),box((.1,bh,.024),(.3,bh/2,.2),'#c9a87e'),group('says',(.0,bh*.44,.214),lt,scale=(1.12,1.12,1))]
bxp+=[cone(.03,.03,.5,(-.22,bh+.08,-.02),'#e6dcc2',seg=8,rot=(.1,0,.2)),cone(.025,.025,.42,(-.12,bh+.07,.05),'#d8e0dc',seg=8,rot=(-.1,0,-.12)),ball((.12,.12,.12),(.12,bh+.05,.0),'#8a7fae',seg=12),path([(.24,bh-.05,0),(.27,bh+.2,.02),(.21,bh+.27,.03),(.28,bh+.31,.02)],.02,.02,'#d98a55'),box((.16,.2,.02),(.02,bh+.03,-.1),'#7fa58f',rot=(0,.3,.3))]
T['shelf']['parts'][0]=box((2.45,.06,.42),(-.37,SY-.03,SZ),WOOD);T['shelf']['parts'][2]=box((.05,.2,.24),(.72,SY-.14,SZ-.04),WOOD2)
T['box']=dict(center=[BX,SY+.3,SZ],glow=.8,touch=dict(type='sway',amp=.02,dur=1.2),parts=[group('box',(BX,SY-.0,SZ+.02),bxp,scale=(.98,.98,.98))])
NL=(.86,F+1.42,ZB+.1);T['lantern']=dict(center=[NL[0],NL[1]-.2,NL[2]+.1],glow=1.,touch=dict(type='sway',amp=.09,dur=1.8),parts=[cone(.012,.012,.12,(NL[0],NL[1],NL[2]+.03),INK,seg=6,rot=(pi/2,0,0)),lantern('lamp',(NL[0],NL[1]-.5,NL[2]+.09),scale=.94)])
# the moth's on the outside of the window, and the window's round on our left by now
def opened(x,y,z):                                          # where a bit of the front goes when it swings
    a=OPEN;dx,dz=x+X,z-ZF;return(-X+math.cos(a)*dx+math.sin(a)*dz,y,ZF-math.sin(a)*dx+math.cos(a)*dz)
MO=opened(.2,WY+.22,ZF+.1);PALE='#e6decb';wing=lambda s:group('mw-'+('l' if s<0 else 'r'),(0,.01,0),[ball((.085,.012,.06),(s*.085,0,-.015),PALE,seg=10,rot=(0,s*.35,0),emissive=.4),ball((.055,.01,.045),(s*.06,-.004,.05),'#d6cbb2',seg=9,emissive=.35)],rot=(0,0,s*.3))
MR=(1.45,0,-pi/2+.13);M0=(MO[0]-1.2,MO[1]+.7,MO[2]+.6);T['moth']=dict(center=list(MO),glow=1.,revealOnInvite=True,idle=dict(type='bob',amp=.012,speed=3.),touch=dict(type='hop',amp=.06,dur=.8),parts=[group('moth',M0,[group('m2',(0,0,0),[ball((.022,.024,.07),(0,.012,0),'#cbbf9f',seg=9,emissive=.25),ball(.022,(0,.018,-.068),'#b9ac8b',seg=8),path([(-.006,.03,-.08),(-.03,.05,-.12)],.005,.005,'#9c8f70'),path([(.006,.03,-.08),(.03,.05,-.12)],.005,.005,'#9c8f70'),wing(-1),wing(1)],rot=(1.4,0,0),scale=(1.3,)*3)],rot=(0,pi/2,0))])
AC['to-the-window']=dict(dur=2.2,hop=2,targets=[mv('moth',MO)]);C(at("There's a moth",.0),'moth','to-the-window')
for k in range(9):
    AC['mw-in']=dict(dur=.35,targets=[mv('mw-l',None,(0,0,-.95)),mv('mw-r',None,(0,0,.95))]);AC['mw-out']=dict(dur=.5,targets=[mv('mw-l',None,(0,0,-.3)),mv('mw-r',None,(0,0,.3))]);t=at("There's a moth",2.4)+k*1.35;C(t,'moth','mw-in');C(t+.4,'moth','mw-out')
AC['moth-round']=dict(dur=.1,targets=[mv('moth',(.75,WY+.3,ZF+.35),(0,0,0))]);AC['moth-home']=dict(dur=7.,hop=4,targets=[mv('moth',(-1.5,5.2,3.),(0,.6,0))]);C(end('And the window goes down',-.5),'moth','moth-round');C(at('The moth goes home',.2),'moth','moth-home')
# the pencil's on the window sill
PC=(.02,WY-WH/2+.03,ZF+.16);T['pencil']=dict(center=list(PC),revealOnInvite=True,keepsake=True,touch=dict(type='hop',amp=.04,dur=.8),parts=[group('pencil',PC,[cone(.017,.017,.2,(0,0,0),'#5a9a5f',seg=7,rot=(0,0,pi/2)),cone(.002,.017,.045,(-.122,0,0),'#e0c08e',seg=7,rot=(0,0,pi/2)),cone(.001,.006,.014,(-.14,0,0),INK,seg=5,rot=(0,0,pi/2)),cone(.018,.018,.03,(.112,0,0),'#467c4c',seg=7,rot=(0,0,pi/2)),ball((.007,.006,.006),(.09,.014,.006),'#3c6b42',seg=5),ball((.007,.006,.006),(.1,.012,.01),'#3c6b42',seg=5)],rot=(0,.22,0),scale=(1.3,1.3,1.3))])
# outside
wd=[dict(type='ground',size=[40,40],segments=[10,10],pos=[0,-.02,-6],hills=[],color='#46604c')]+firs(R,(-7,7),(-12,-3.2),17,skip=1.2,lo=5.5,hi=11)+firs(R,(-9,-4.5),(-1,6),7,skip=1,lo=5,hi=9)+[cone(.12,.2,4.4,(2.75,2.2,.9),'#5a4c48',seg=9)]+[ball((r,r*.8,r),(2.75+x,y,.9+z),c,seg=11) for x,y,z,r,c in((0,4.7,0,1.15,'#526f50'),(-.75,4.3,.3,.75,'#5d7a57'),(.7,4.2,.2,.85,'#4a6549'))]
T['wood']=dict(center=[0,3,-4],glow=.25,touch=dict(type='pulse'),parts=wd)
gr=dict(type='copies',maxBatchTriangles=9000,template=[cone(.002,.03,.3,(0,.13,0),'#5e7d52',seg=4,rot=(.12,0,.1)),cone(.002,.025,.22,(.05,.1,.02),'#6b8a5a',seg=4,rot=(-.1,0,-.25))],instances=[dict(pos=r3((x,-.02,z)),rot=[0,round(R.uniform(0,6),2),0]) for x,z in [(R.uniform(-4.5,4.5),R.uniform(1.3,6.5)) for _ in range(120)] if abs(x-.25*math.sin(z))>.55])
steps=[ball((.32,.04,.22),(.25*math.sin(z)+R.uniform(-.05,.05),0,z),'#8b8890',seg=9,rot=(0,R.uniform(0,3),0)) for z in(1.55,2.15,2.8,3.5,4.2,5.,5.9)]
smoke=[ball((.16+.05*i,.13+.04*i,.14),(1.05+.12*i,RY+2.05+.34*i,-.5),'#5a5460',seg=8) for i in range(4)]
st=[sky_stars(R,(-13,13),(2,22),(-26,-20),130),sky_stars(R,(-26,-20),(1,14),(-3,10),60)]
PLAY={no("There's a house at"):dict(type='touch'),no("It isn't a big house"):dict(type='touch',do='open-up'),no("There are two people"):dict(type='each',parts=['one','other'],notes=[392,587]),no("There's a drawing"):dict(type='paint',size=.17,dabs=7),no('On the shelf'):dict(type='each',parts=['two-clock','piano','frogger'],notes=[523,659,784]),
 no('So they rub it out'):dict(type='carry',pieces=[dict(part='rub',home=r3(def_(7)),rot=[0,.4,0])])}
ROOM=((.05,F+2.15,5.6),(.0,F+1.22,-.4),46);TWO=((.0,F+1.72,3.45),(-.02,F+1.1,-.5),45);PAGE=((PX+.02,DY+1.5,1.25),(PX+.02,DY,-.02),46);SHELF=((-.88,SY+.3,2.95),(-.88,SY-.12,-1.2),45)
CAM=[K(0,0,(.5,2.0,12.5),(0,2.9,0),48),K(at("It's always the same",-.6),6,(.15,1.8,5.6),(0,1.72,1.),44),K(at("It isn't a big house",-.8),4.5,(.1,2.3,8.6),(0,1.8,0),46),K(end("It isn't a big house",-1.2),5,*ROOM),K(at("There's a desk",.2),5,(.05,F+1.75,3.6),(0,F+.95,-.3),44),
 K(at('There are two people',-.8),4.5,*TWO),K(at("They've got a big piece",-.6),4,*PAGE),K(at("Nobody asked them",-.4),6,*TWO),K(at('One of them says, what if'),4,(.0,F+1.75,3.2),(-.02,F+1.05,-.45),45),K(at('And the other one says, oh',1.),3.5,*PAGE),K(at("There's a mug",-1.),4,(.45,DY+.75,1.7),(.55,DY+.05,-.05),42),
 K(at("There's a dog",-1.),4.5,(-.02,F+1.0,3.1),(-.04,F+.42,.1),45),K(at('On the shelf',-.8),4.5,*SHELF),K(at('And next to it',-.8),4,(BX-.1,SY+.5,2.3),(BX-.04,SY+.26,-1.2),44),K(at("They're very fond",-.4),5,*TWO),K(at('And then something in the drawing',-.8),3.2,*PAGE),K(at('And one of them says, well',-.2),3.5,*TWO),K(at('So they rub it out',-1.),3.2,*PAGE),
 K(at("Somebody's hung",-.9),4.5,(NL[0]-.12,F+1.62,1.45),(NL[0]-.04,F+1.2,-1.2),40),K(at("There's a moth",-1.4),4.5,(.35,WY+.12,MO[2]-.1),(-2.1,WY+.06,MO[2]-.02),50),K(at("It isn't far wrong",.2),6,*TWO),K(at("It's going more slowly"),9,*ROOM),K(at("It's not finished",-.6),7,(PX,DY+1.4,1.5),(PX,DY+.05,-.05),44),K(at("That's a thing people",-.4),9,*ROOM),
 K(at('The dog lets',-1.2),5,(-.04,F+1.0,3.1),(-.04,F+.42,.1),45),K(at('So they put the paper',-1.),5,(PX+.1,DY+1.2,1.6),(PX+.1,DY+.05,-.05),44),K(at('And one of them says, same',-.6),5,*TWO),K(at('And the other one says, yes',.6),8,(.1,1.85,7.8),(0,1.8,0),46),K(at('The moth goes home',-.4),8,(.3,2.1,10.5),(-.1,3.1,0),48),K(at("They've left the pencil",-1.8),7,(.12,WY-.12,3.),(.02,WY-.3,1.1),40),K(at("You don't have to"),16,(.35,2.0,9.),(0,2.3,0),48)]
if __name__=='__main__':S.save(CAM,PLAY,[dict(parts=st),dict(parts=[gr]+steps),dict(parts=smoke,**{'with':'house'})],at("It's going more slowly"),light=((-.25,.62,.75),'#dcbf86','#474256'))
