#!/usr/bin/env python3
"""The place for "Work in the morning": a hollow tree that opens like a doll's house. python3 scenes/woods-4.py
The times come from audio/work-in-the-morning.json, so if the voice changes, run this again."""
from parts import *
import os,random
HERE=os.path.dirname(os.path.abspath(__file__));ID='work-in-the-morning';J=json.load(open(f'{HERE}/../audio/{ID}.json'));LN=J['lines']
def ln(w):return next(l for l in LN if l['words'].startswith(w))
at=lambda w,d=0:round(ln(w)['at']+d,2);end=lambda w,d=0:round(ln(w)['until']+d,2);no=lambda w:ln(w)['n']
R=random.Random(9);r3=lambda v:[round(q,3) for q in v];pi=math.pi
def mv(part,pos=None,rot=None,scale=None):return dict(part=part,**({'pos':r3(pos)} if pos else {}),**({'rot':r3(rot)} if rot else {}),**({'scale':r3(scale)} if scale else {}))
T={};AC={};CU=[]
C=lambda t,thing,do:CU.append(dict(at=t,thing=thing,do=do))
Y=1.2;H=3.45;RO=1.6;RI=1.46                               # the floor of his room, how high it is, and the tree outside and in
BARK=['#7d6552','#74604f','#876d58'];WOOD='#b98f63';TW='#8f6f4f'
def strip(a,r,w,h,d,y,c,**k):return box((w,h,d),(math.sin(a)*r,y,math.cos(a)*r),c,rot=(0,a,0),**k)
N=30;GAP=4                                                 # nine strips of bark are the door
leaves=[(0,9.3,0,1.9),(-1.6,8.4,.3,1.45),(1.65,8.5,.2,1.5),(-.8,8.0,1.1,1.25),(.95,7.9,1.1,1.2),(0,10.6,-.3,1.35),(-1.2,10.0,-.2,1.2),(1.25,10.1,-.2,1.2),(.1,8.1,1.5,1.1)]
T['tree']=dict(center=[0,5.2,0],glow=.55,idle=dict(type='sway',amp=.002,speed=.4),touch=dict(type='sway',amp=.006,dur=1.6),parts=
    [strip(i*2*pi/N,RO,.36,H+.1,.16,Y+H/2,BARK[i%3]) for i in range(N) if min(i,N-i)>GAP]+
    [lathe([(2.5,-.1),(2.0,.25),(1.75,.65),(1.67,Y+.01),(1.5,Y+.02)],(0,0,0),BARK[0],seg=26),lathe([(1.5,Y+H-.02),(1.67,Y+H),(1.45,5.6),(1.2,6.6),(1.0,8.2),(.2,9)],(0,0,0),BARK[0],seg=24)]+
    [cone(.12,.3,1.5,(s*1.35,7.1,.2),BARK[1],seg=8,rot=(0,0,s*-.85)) for s in(-1,1)]+[cone(.02,.34,1.1,(s*1.9,.12,z),BARK[1],seg=7,rot=(z*.5,0,s*-1.35)) for s,z in((-1,.5),(1,.3),(-1,-.7),(1,-.9))]+
    [ball((r,r*.8,r*.9),(x,y,z),R.choice(['#6f8f57','#7b9a5e','#64844f','#87a266']),seg=13) for x,y,z,r in leaves])
# the front of the tree, on a hinge
HA=-(GAP+.5)*2*pi/N;HX,HZ=math.sin(HA)*RO,math.cos(HA)*RO
def hung(name,ch):
    for q in ch:
        if 'pos' in q:q['pos']=[q['pos'][0]-HX,q['pos'][1],q['pos'][2]-HZ]
        else:q['points']=[[x-HX,y,z-HZ] for x,y,z in q['points']]
    return group(name,(HX,0,HZ),ch)
T['tree']['parts'].append(hung('front',[strip(i*2*pi/N,RO,.36,H,.14,Y+H/2,BARK[i%3]) for i in range(-GAP,GAP+1)]+[strip(i*2*pi/N,RI,.32,H,.03,Y+H/2,WOOD) for i in range(-GAP,GAP+1)]))
WY=Y+2.0;ring=[path([(math.cos(a)*.52,WY+math.sin(a)*.52,RO+.13) for a in [i*pi/14 for i in range(29)]],.11,.1,TW)]
T['window']=dict(center=[0,WY,RO],idle=dict(type='glow',amp=.05,speed=.5),touch=dict(type='pulse'),parts=[hung('win',[ball((.5,.5,.06),(0,WY,RO+.07),'#f0b45e',seg=22,emissive=.72)]+ring+[box((.05,.98,.05),(0,WY,RO+.14),TW),box((.98,.05,.05),(0,WY,RO+.14),TW),
    ball((.24,.42,.03),(-.3,WY+.08,RO+.17),'#7fa05e',seg=12,rot=(0,0,-.35)),box((.012,.66,.02),(-.3,WY+.08,RO+.2),'#56763f',rot=(0,0,-.35))])])
AC['open-up']=dict(dur=4.2,targets=[mv('win',None,(0,-2.5,0))],also=dict(tree=[mv('front',None,(0,-2.5,0))]))
AC['close-up']=dict(dur=6.,targets=[mv('win',None,(0,0,0))],also=dict(tree=[mv('front',None,(0,0,0))]))
room=[strip(i*2*pi/N,RI,.33,H,.04,Y+H/2,[WOOD,'#b1885d','#c0976b'][i%3]) for i in range(N) if min(i,N-i)>GAP]+[cone(1.5,1.5,.08,(0,Y+.0,0),'#a57f57',seg=26),cone(1.5,1.5,.06,(0,Y+H-.02,0),'#a57f57',seg=26)]
SH=Y+1.62                                                  # the shelf
room+=[box((2.3,.09,.52),(0,SH,-.98),'#c79f70'),box((.08,.3,.3),(-.85,SH-.18,-1.1),TW),box((.08,.3,.3),(.85,SH-.18,-1.1),TW)]
BY=Y+.12;BED=Y+.55                                        # his bed's a nest
room+=[lathe([(.3,0),(.85,.08),(1.12,.3),(1.16,.42),(1.02,.4),(.8,.24),(.01,.2)],(0,Y+.04,.12),'#8a6c4c',seg=22)]+[path([(math.cos(a)*1.1,Y+.36+R.random()*.1,.12+math.sin(a)*1.1),(math.cos(a+.35)*1.17,Y+.42+R.random()*.06,.12+math.sin(a+.35)*1.17),(math.cos(a+.7)*1.1,Y+.34+R.random()*.1,.12+math.sin(a+.7)*1.1)],.04,.04,R.choice(['#9b7b57','#7a5e42','#aa8a63'])) for a in [i*2*pi/16 for i in range(16)]]
# the squirrel, lying with his feet to the right
FUR,FUR2,CREAM='#c0713f','#a85c33','#ead9bd'
def face(big=1,awake=True,scarf=None):
    h=[ball((.2,.185,.19),(0,0,0),FUR,seg=16),ball((.115,.09,.1),(0,-.055,.125),CREAM,seg=12),ball((.028,.022,.02),(0,-.025,.222),INK,seg=8),ball((.075,.06,.05),(-.095,-.05,.1),FUR,seg=9),ball((.075,.06,.05),(.095,-.05,.1),FUR,seg=9)]
    for s in(-1,1):h+=[cone(.02,.07,.16,(s*.115,.19,-.03),FUR2,seg=7,rot=(0,0,s*-.22)),cone(.002,.024,.13,(s*.142,.3,-.03),'#6d3b22',seg=5,rot=(0,0,s*-.22)),ball((.032,.05,.02),(s*.115,.18,.012),'#e2a98a',seg=7,rot=(0,0,s*-.22))]
    for s,n in((-1,'one'),(1,'other')):
        h.append(group('eye-'+n,(s*.088,.03,.158),[ball((.034,.038,.026),(0,0,0),INK,seg=10),ball(.01,(s*.004+.008,.016,.022),'#f2ead8',seg=6)],rot=(0,s*.45,0)))
        h.append(group('shut-'+n,(s*.088,.02,.166),[path([(-.036,.012,-.002),(-.018,-.004,.008),(0,-.01,.012),(.018,-.004,.008),(.036,.012,-.002)],.011,.011,INK)],rot=(0,s*.45,0),scale=(.02,.02,.02)))
    return h
UPH,DNH=(-.38,.36,.14),(-.47,.1,.2);SQ=(.02,BED+.17,.22)
sq=[ball((.46,.32,.3),(0,0,0),FUR,seg=18),ball((.26,.2,.12),(-.1,-.08,.215),CREAM,seg=12),ball((.24,.23,.17),(.24,-.05,.14),FUR2,seg=13),ball((.15,.05,.075),(.1,-.24,.27),FUR2,seg=9),
    group('paws',(-.33,-.05,.3),[ball((.055,.045,.05),(-.05,0,0),FUR2,seg=8),ball((.055,.045,.05),(.06,.01,0),FUR2,seg=8)]),group('head',UPH,face(),rot=(-.05,-.35,0))]
T['squirrel']=dict(center=[SQ[0],SQ[1]+.1,SQ[2]],glow=.6,idle=dict(type='breathe',amp=.006,speed=.95),touch=dict(type='nod',amp=.03,dur=1.1),parts=[group('sq',SQ,sq)])
shut=lambda a,b:[mv('eye-one',None,None,(a,)*3),mv('eye-other',None,None,(b,)*3),mv('shut-one',None,None,(1.02-a,)*3),mv('shut-other',None,None,(1.02-b,)*3)]
AC['curl-up']=dict(dur=3.4,targets=[mv('head',DNH,(.28,-.5,.2)),mv('paws',(-.3,-.12,.33))]+shut(.02,.02))
AC['one-eye']=dict(dur=1.1,targets=[mv('head',(-.47,.13,.2),(.12,-.35,.12))]+shut(.02,1))
AC['turn-over']=dict(dur=2.8,hop=1,targets=[mv('sq',(.0,SQ[1],SQ[2]),(0,pi,0)),mv('head',(-.47,.1,-.2),(.28,pi+.5,-.2)),mv('paws',(-.3,-.12,-.33))]+shut(.02,.02),also=dict(tail=[mv('tail',(0,-.24,-.2),(-1.72,0,0))]))
AC['listen']=dict(dur=1.6,targets=[mv('head',(-.44,.17,-.2),(.02,pi+.3,-.08))]+shut(.6,.6));AC['down-again']=dict(dur=3.5,targets=[mv('head',(-.47,.1,-.2),(.28,pi+.5,-.2))]+shut(.02,.02))
AC['remember']=dict(dur=1.2,targets=[mv('head',(-.44,.2,-.2),(-.08,pi+.25,-.05))]+shut(1,1));AC['breathe']=dict(dur=4.,targets=[dict(part=None,idleScale=2.2)])
# the tail goes from his bottom to his nose, one way or another
tl=[]
for i in range(22):
    f=i/21;a=-.35+f*3.75;r=.1+.165*math.sin(min(1,f*1.35)*pi*.62)-(.08*max(0,f-.85)/.15);p=(math.cos(a)*.55,.02+math.sin(a)*.22,-.2*f*f)
    c0,c1=(0x8f,0x4d,0x2c),(0x93,0x84,0x80);tl.append(ball((r*1.1,r,r*1.1),p,'#%02x%02x%02x'%tuple(round(x+(y-x)*f) for x,y in zip(c0,c1)),seg=10))
T['tail']=dict(center=[.1,BED+.1,.5],attachTo='squirrel',attachPart='sq',idle=dict(type='breathe',amp=.006,speed=.95),touch=dict(type='pulse'),parts=[group('tail',(0,-.35,.2),tl,rot=(1.5,0,0))])
TH=(-.02,-.02,-.2);AC['over']=dict(dur=2.,targets=[mv('tail',TH,(0,0,0))])
# his things
bx,by=-.45,SH+.045;RED='#c2413c';case=[box((.86,.06,.3),(bx,by+.03,-1.02),RED),box((.86,.05,.3),(bx,by+.42,-1.02),RED),box((.92,.07,.33),(bx,by+.82,-1.02),RED),box((.06,.8,.3),(bx-.41,by+.41,-1.02),RED),box((.06,.8,.3),(bx+.41,by+.41,-1.02),RED),box((.84,.8,.03),(bx,by+.41,-1.17),'#8f2c2b')]
books=[(-.29,0,.11,.3,'#6f93b8'),(-.16,0,.09,.27,'#d9b25a'),(-.03,0,.13,.31,'#7aa06b'),(.13,0,.1,.26,'#b77aa0'),(-.28,1,.1,.27,'#d58a55'),(-.13,1,.17,.31,'#4f7d86'),(.07,1,.09,.25,'#d9cda8')]
bk=[group('book-'+str(i),(bx+x,by+.06+r*.39,-1.0),[box((w,h,.2),(0,h/2,0),c),box((w+.004,.025,.012),(0,h*.78,.098),'#eadfc4'),box((w+.004,.012,.012),(0,h*.2,.098),'#eadfc4')]) for i,(x,r,w,h,c) in enumerate(books)]
T['bookshelf']=dict(center=[bx,by+.4,-1.0],glow=.6,touch=dict(type='pulse'),parts=case+bk);NEVER='book-5'
AC['lean']=dict(dur=5.,targets=[mv('book-'+str(i),None,(0,0,-.13-.03*(i%3))) for i in(0,1,2,3,4,6)])
def picture(name,x,turn,scarf):
    f=face();small=group(name+'-face',(0,-.05,.07),[dict(q) for q in f if q.get('type')!='group'],rot=(0,turn,0),scale=(.82,.82,.35));eyes=[ball((.03,.034,.02),(s*.088,.03,.17),INK,seg=8) for s in(-1,1)];small['children']+=eyes
    return group(name,(x,Y+2.93 if name=='mother' else Y+2.98,-1.33),[ball((.36,.42,.05),(0,0,0),'#c99b45',seg=22),ball((.29,.35,.05),(0,0,.02),'#6d9a8f' if name=='mother' else '#a9b7a0',seg=20),small,ball((.17,.08,.045),(0,-.27,.07),scarf,seg=10)],rot=(.06,0,.05 if name=='mother' else -.06))
T['pictures']=dict(center=[0,Y+2.95,-1.2],glow=.7,touch=dict(type='pulse'),parts=[picture('mother',-.42,.12,'#d98aa8'),picture('father',.45,.95,'#4f7d86')])
AC['look-at-him']=dict(dur=5.,targets=[mv('father-face',None,(.18,-.12,0))])
px,py=.24,by;note=lambda n:[group(n,(px,py+.19,-.93),[box((.27,.36,.012),(0,0,0),'#e6dcc2')],rot=(-.16,0,.05))]
T['paper']=dict(center=[px,py+.2,-.9],touch=dict(type='pulse'),parts=note('sheet')+[group('line-'+str(i),(px-.02+(.02 if i==2 else 0),py+.29-i*.095,-.905-i*-.012),[path([(-.085,0,0),(-.05,.018,0),(-.02,-.008,0),(.015,.016,0),(.05,-.004,0),(.08 if i<2 else .095,.01,0)],.02,.016,'#4c8f57')]) for i in range(3)]+[cone(.016,.016,.2,(px+.02,py+.022,-.79),'#4c8f57',seg=7,rot=(0,.25,1.571)),cone(.002,.016,.04,(px-.095,py+.022,-.76),'#e0c08e',seg=7,rot=(0,.25,1.571))])
T['list']=dict(center=[px,py+.2,-.88],revealOnInvite=True,keepsake=True,touch=dict(type='pulse'),parts=[group('list',(px,py+.19,-.905),[box((.27,.36,.012),(0,0,0),'#efe5cb')]+[path([(-.09,.1-i*.095,.012),(-.03,.112-i*.095,.012),(.02,.094-i*.095,.012),(.08,.106-i*.095,.012)],.02,.012,'#4c8f57') for i in range(3)],rot=(-.16,0,.05))])
lx=.72;T['lamp']=dict(center=[lx,by+.35,-.95],idle=dict(type='glow',amp=.05,speed=.6),touch=dict(type='pulse'),parts=[cone(.05,.14,.06,(lx,by+.03,-.95),'#7a5a3c',seg=12),cone(.022,.03,.3,(lx,by+.19,-.95),'#7a5a3c',seg=8),group('flame',(lx,by+.4,-.95),[ball((.12,.13,.12),(0,0,0),'#ffd98a',seg=14,emissive=.95)]),lathe([(.2,0),(.19,.07),(.12,.14),(.02,.17)],(lx,by+.43,-.95),'#8a6a45',seg=14),cone(.012,.018,.07,(lx,by+.63,-.95),'#6b4f35',seg=6)])
AC['turn-down']=dict(dur=2.,targets=[mv('flame',None,None,(.7,.7,.7))]);AC['down-more']=dict(dur=4.,targets=[mv('flame',None,None,(.4,.4,.4))])
BLU=['#5a86dc','#6a94e6','#4f79cc'];T['blanket']=dict(center=[0,BED,.2],glow=.6,idle=dict(type='breathe',amp=.002,speed=.8),touch=dict(type='pulse'),parts=[ball((a,b,c),(x,y,z),BLU[i%3],seg=13,rot=(0,ro,rz)) for i,(x,y,z,a,b,c,ro,rz) in enumerate([(0,BED-.18,.15,.98,.16,.85,0,0),(-.72,BED+.0,.05,.32,.24,.5,.2,.35),(.76,BED+.0,.05,.32,.25,.5,-.2,-.35),(-.35,BED+.1,-.35,.5,.3,.28,.1,.1),(.4,BED+.12,-.35,.5,.32,.28,-.1,-.08),(-.55,BED-.12,.72,.4,.13,.2,.3,.05),(.5,BED-.13,.75,.45,.13,.2,-.25,-.05),(0,BED-.15,.84,.35,.11,.17,0,0),(.85,BED+.14,-.2,.2,.2,.25,0,-.4),(-.85,BED+.13,-.15,.2,.18,.25,0,.4)])])
# the moth
PALE='#e6decb';wing=lambda s:group('wing-'+('l' if s<0 else 'r'),(0,.01,0),[ball((.085,.012,.06),(s*.085,0,-.015),PALE,seg=10,rot=(0,s*.35,0),emissive=.35),ball((.055,.01,.045),(s*.06,-.004,.05),'#d6cbb2',seg=9,emissive=.3)],rot=(0,0,s*.35))
M0=(1.75,Y+2.0,1.5);T['moth']=dict(center=[.4,Y+1.4,.7],revealOnInvite=True,idle=dict(type='bob',amp=.035,speed=3.4),touch=dict(type='hop',amp=.06,dur=.8),parts=[group('moth',M0,[ball((.022,.024,.07),(0,.012,0),'#cbbf9f',seg=9,emissive=.2),ball(.022,(0,.018,-.068),'#b9ac8b',seg=8),path([(-.006,.03,-.08),(-.03,.05,-.12)],.005,.005,'#9c8f70'),path([(.006,.03,-.08),(.03,.05,-.12)],.005,.005,'#9c8f70'),wing(-1),wing(1)],rot=(.9,.3,0),scale=(1.25,1.25,1.25))])
fly=lambda name,p,rot=(.9,0,0),dur=2.4,hop=2,extra=():AC.__setitem__(name,dict(dur=dur,hop=hop,targets=[mv('moth',p,rot)]+list(extra)))
fly('in',(.4,Y+1.4,.7),(.9,.5,0),2.2);C(at('And then there was a moth'),'moth','in');fly('feet',(.42,BED+.42,.62),(.9,.9,0));fly('along',(bx-.3,by+.72,-.68),(1.2,.2,0),1.4,1);fly('books',(bx+.34,by+.34,-.66),(1.2,-.3,0),2.4,3)
C(at('It went along',-1.5),'moth','along');fly('mother',(-.12,Y+2.95,-1.0),(1.25,.9,0),2.2)
NOSE=(SQ[0]+DNH[0]-.1,SQ[1]+DNH[1]+.07,SQ[2]+DNH[2]+.235);fly('nose',NOSE,(.35,.45,0),2.6);AC['hop-off']=dict(dur=1.6,hop=1,targets=[mv('moth',(-.72,BED+.62,.75),(.9,-.5,0))]);C(at('Oh, said the moth',.3),'moth','hop-off')
fly('other-side',(.66,BED+.72,.62),(.9,.5,0),3.);fly('sit-down',(bx-.13,by+.06+.39+.2,-.875),(1.45,0,.1),3.,2);C(at('And then the moth went quiet',-1.9),'moth','sit-down')
AC['wander']=dict(dur=6.,hop=4,targets=[mv('moth',(.35,Y+1.45,.6),(.9,.1,0))]);C(at('It was big',.0),'moth','wander');AC['still']=dict(dur=1.5,targets=[dict(part=None,idleScale=.02)]);C(at('And then the moth went quiet',1.),'moth','still')
AC['fold']=dict(dur=4.,targets=[mv('wing-l',None,(0,0,-1.25)),mv('wing-r',None,(0,0,1.25))]);C(at('The moth folded'),'moth','fold')
C(at('And he said, go on',.2),'squirrel','listen');C(at('But it did sound nice',2.),'squirrel','down-again');C(at('And the squirrel remembered',.3),'squirrel','remember');C(end('So he picked it up',2.8),'squirrel','down-again')
C(at('The books all'),'bookshelf','lean');C(at('And up on the wall'),'pictures','look-at-him');C(at('The lamp went down'),'lamp','down-more')
# outside
T['moon']=dict(center=[2.15,5.4,-2.8],glow=.7,idle=dict(type='glow',amp=.05,speed=.45),touch=dict(type='pulse'),parts=[group('moon',(2.4,-1.4,-2.8),[ball((.85,.85,.3),(0,0,0),'#e9dfbd',seg=26,emissive=.4)]+[ball((r*.68,r*.68,.05),(x*.68,y*.68,.28),'#d2c69f',seg=10,emissive=.2) for x,y,r in((-.35,.3,.24),(.4,-.1,.17),(-.1,-.45,.2),(.25,.55,.12))])])
AC['rise']=dict(dur=12.,targets=[mv('moon',(2.2,5.5,-2.8))]);C(at('And outside, the real one',-1.),'moon','rise')
st=dict(type='copies',maxBatchTriangles=15000,template=[ball(.05,(0,0,0),'#cbbd98',seg=5,emissive=.75)],instances=[dict(pos=r3((R.uniform(-13,13),R.uniform(1,22),R.uniform(-26,-20))),scale=[q:=R.uniform(.5,1.4),q,q]) for _ in range(150)])
far=[]
for i in range(15):
    x=R.uniform(-9,9);z=R.uniform(-13,-5);h=R.uniform(7,12)
    if abs(x)<1.8:x+=3*(1 if x>0 else -1)
    c=R.choice(['#3f3a44','#46404a','#393641']);far+=[cone(.2,.42,h,(x,h/2-.1,z),c,seg=8),ball((R.uniform(1.2,1.9),1.3,1.2),(x,h,z),R.choice(['#3e5347','#465b49','#394c44']),seg=9)]
near=[dict(type='copies',maxBatchTriangles=9000,template=[cone(.002,.03,.34,(0,.15,0),'#5e7d52',seg=4,rot=(.12,0,.1)),cone(.002,.025,.26,(.05,.11,.02),'#6b8a5a',seg=4,rot=(-.1,0,-.25))],instances=[dict(pos=r3((x,-.02,z)),rot=[0,R.uniform(0,6),0]) for x,z in [(R.uniform(-5,5),R.uniform(-3,6)) for _ in range(150)] if math.hypot(x,z)>2.3])]
for x,z,s in((-1.9,2.3,1),(-2.15,2.05,.7),(2.2,2.0,.85)):near+=[cone(.05*s,.07*s,.26*s,(x,.12*s,z),'#ddd2bb',seg=8),lathe([(.2,0),(.17,.08),(.08,.14),(.01,.15)],(x,.23*s,z),'#b5563f',seg=12)]
ground=dict(type='ground',size=[30,30],segments=[12,12],pos=[0,0,-2],hills=[],color='#4c6650',unlitColor='#1d202c')
scenery=[dict(parts=[st]),dict(parts=[ground]),dict(parts=far,dim=.7),dict(parts=near),dict(parts=room,**{'with':'tree'})]
n=lambda p,k:[p+str(i) for i in range(k)]
PLAY={no('There\'s a tree'):dict(type='touch'),no('And if you'):dict(type='touch',do='open-up'),no("That's where"):dict(type='touch'),no("He's got a bookshelf"):dict(type='each',parts=n('book-',7)),no("He's got a picture"):dict(type='each',parts=['mother','father']),
 no("He's got a list"):dict(type='each',parts=n('line-',3)),no("And he's got a blue"):dict(type='paint',size=.45,dabs=6),no('So he turned the lamp'):dict(type='touch',do='turn-down'),no('And then there was a moth'):dict(type='touch'),no('The squirrel opened'):dict(type='touch',do='one-eye'),
 no('So he turned over'):dict(type='touch',do='turn-over'),no('And then the moth went quiet'):dict(type='find',parts=['moth'],size=.3,quiet=True),no("He'd got a tail"):dict(type='touch'),no('So he picked it up'):dict(type='carry',pieces=[dict(part='tail',home=r3(TH),rot=[0,0,0])])}
K=lambda t,dur,pos,target,fov=46:dict(at=t,dur=dur,pos=r3(pos),target=r3(target),fov=fov)
ROOM=((0,Y+2.05,6.3),(0,Y+1.65,0),46);BEDS=((-.1,Y+1.55,4.3),(0,Y+.95,.1),40)
CAM=[K(0,0,(.4,3.6,15.5),(0,4.9,0),50),K(at("It isn't a big"),7,(.1,Y+2.1,8.2),(0,Y+1.95,0),46),K(end('And if you',-.8),6,*ROOM),K(at("That's where",-.6),4.5,(-.15,Y+1.35,4.1),(-.05,Y+.85,.1),40),
 K(at("He's got a bookshelf",-1),4.5,(bx+.05,SH+.6,2.0),(bx+.02,SH+.43,-1),38),K(at("He's got a picture",-.8),4.5,(.02,Y+2.85,2.6),(.02,Y+2.9,-1.3),40),K(at("He's got a list",-1),4.5,(px+.08,SH+.42,1.0),(px+.06,SH+.25,-.95),36),
 K(at("And he's got a blue",-.9),5,*BEDS),K(at('So he turned the lamp',-.8),4,*ROOM),K(at('And he curled'),5,(-.2,Y+1.4,3.9),(-.08,Y+.85,.2),40),K(at('And then there was a moth'),5,(.05,Y+1.7,4.9),(.05,Y+1.2,.2),42),
 K(at('It went along',-1.2),4,(bx+.15,SH+.55,2.6),(bx+.05,SH+.45,-1),40),K(at('It had a look at his mother',-.6),3.6,(-.15,Y+2.75,2.5),(-.2,Y+2.88,-1.2),38),K(at('And the squirrel didn'),5,(-.42,Y+1.2,3.4),(-.36,Y+.9,.2),38),
 K(at('So he turned over',.4),6,(.3,Y+1.35,4.3),(.25,Y+.98,.2),40),K(at('So the moth told'),9,(.15,Y+1.6,4.6),(.08,Y+1.1,.2),42),K(at('And then the moth went quiet',-1.),5,(0,Y+2.0,5.7),(0,Y+1.6,0),44),K(at('It was on the book'),6,(bx+.1,SH+.6,2.4),(bx,SH+.5,-1),40),
 K(at('And the squirrel remembered',-.8),5,(.2,Y+1.4,4.4),(.14,Y+.9,.2),40),K(at('The moth folded',-.5),6,(bx+.12,SH+.6,2.6),(bx+.02,SH+.48,-1),40),K(at('And up on the wall',-.8),6,(.25,Y+2.8,2.3),(.3,Y+2.9,-1.3),38),K(at('The lamp went down',-.5),8,*ROOM),
 K(at("So we'll leave",.4),9,(.1,Y+2.3,9.),(0,Y+2.,0),46),K(at('And outside, the real one',-1.),12,(-.5,3.7,16.),(.55,4.6,0),50),K(at('The list',-.0),20,(-.3,3.9,13.),(.3,4.4,0),50)]
if __name__=='__main__':out(dict(format='scene-format/1',sky='#15121c',fog=dict(color='#191522',near=20.,far=52.),light=dict(dir=[.3,.7,.65],color='#e8c46a',ambient='#4a4152'),camera=dict(keyframes=CAM),things=T,actions=AC,cues=CU,waitsUntil=end('So he picked it up',3),play={str(k):v for k,v in PLAY.items()},scenery=scenery,keepsakes={}),os.path.join(HERE,ID+'.json'))
