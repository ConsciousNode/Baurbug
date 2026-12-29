#!/usr/bin/env python3
"""The place for "The only star": mostly dark. python3 scenes/stars-1.py
The times come from audio/the-only-star.json, so if the voice changes, run this again."""
from parts import *
import os,random
HERE=os.path.dirname(os.path.abspath(__file__));ID='the-only-star';J=json.load(open(f'{HERE}/../audio/{ID}.json'));LN=J['lines']
def ln(w,k=0):return [l for l in LN if l['words'].startswith(w)][k]
at=lambda w,d=0,k=0:round(ln(w,k)['at']+d,2);end=lambda w,d=0,k=0:round(ln(w,k)['until']+d,2);no=lambda w,k=0:ln(w,k)['n']
R=random.Random(4);r3=lambda v:[round(q,3) for q in v];pi=math.pi
def mv(part,pos=None,rot=None,scale=None):return dict(part=part,**({'pos':r3(pos)} if pos else {}),**({'rot':r3(rot)} if rot else {}),**({'scale':r3(scale)} if scale else {}))
T={};AC={};CU=[]
C=lambda t,thing,do:CU.append(dict(at=round(t,2),thing=thing,do=do))
def mix(a,b,f):
    p=lambda h:[int(h[i:i+2],16) for i in(1,3,5)]
    return '#%02x%02x%02x'%tuple(round(x+(y-x)*f) for x,y in zip(p(a),p(b)))
NIGHT='#1b1626'
def star(name,r,color,eyes=True,points=7,seg=22,turn=0,halo=3):
    """A star, facing +z, with its middle at 0. The way you'd draw one if you were four: a round light, and lines coming off it, not touching. The rings behind are cut felt, for the glow."""
    b=[ball((r*(1.5+.4*i),r*(1.5+.4*i),.012),(0,0,-r*(.5+.12*i)),mix(color,NIGHT,(.6,.79,.9)[i]),seg=28,emissive=.55) for i in range(halo)]
    for i in range(points*2):                                # long, short, long, short
        a=turn+i/points*pi;L=.4 if i%2==0 else .2;m=1.42+L/2;b.append(ball((r*.05,r*L/2,r*.05),(math.sin(a)*r*m,math.cos(a)*r*m,-r*.22),mix(color,'#fff3d8',.3),seg=8,rot=(0,0,-a),emissive=.55))
    b.append(ball(r,(0,0,0),color,seg=seg,emissive=.52));k=[]
    if eyes:                                                 # the face goes round on her like a hat would, so it's never inside
        on=lambda x,y,q=1.:(x*r,y*r,math.sqrt(max(0,q*q-x*x-y*y))*r)
        e=lambda s:group(name+('-one' if s<0 else '-other'),on(s*.36,.03,.985),[ball((r*.07,r*.076,r*.05),(0,0,0),INK,seg=10,rot=(0,s*.36,0))])
        z=lambda s:group(name+('-shut-one' if s<0 else '-shut-other'),on(s*.36,.0,1.),[path([(q*r,h*r,-abs(q)*r*.25+(.012-s*q*.38)*r) for q,h in((-.12,.045),(-.06,-.01),(0,-.028),(.06,-.01),(.12,.045))],r*.036,r*.036,INK)],scale=(.02,.02,.02))
        ch=[ball((r*.13,r*.085,r*.03),on(s*.53,-.19,.985),mix(color,'#d8574a',.42),seg=10,rot=(0,s*.56,0),emissive=.4) for s in(-1,1)]
        k=[group(name+'-face',(0,0,0),[e(-1),e(1),z(-1),z(1)]+ch+[path([on(q,h,1.005) for q,h in((-.075,-.14),(-.035,-.168),(0,-.176),(.035,-.168),(.075,-.14))],r*.03,r*.03,mix(color,INK,.75))])]
    return b+k
def look(name,r,x=0,y=0):return mv(name+'-face',None,(-y*.36,x*.5,0))
def blink(name,a):return [mv(name+q,None,None,(1,max(a,.02),1) if a>.05 else (.02,)*3) for q in('-one','-other')]+[mv(name+q,None,None,(1.02-a,)*3) for q in('-shut-one','-shut-other')]
GOLD,BLUE='#e8a640','#5f90cb';ST=(-.55,.9,0);SR=.5;FAR=(7.7,17.8,-30.);FR=.42
# all that dark, in folds
folds=[]
for i in range(13):
    y=-30+i*4.9;x=(-1)**i*R.uniform(2,8);folds.append(ball((R.uniform(15,20),R.uniform(3.6,5.2),2.),(x,y,-47-(i%3)*1.4),['#2c2347','#251f40','#33274a','#22233f','#2d2141'][i%5],seg=22,rot=(0,0,R.uniform(-.16,.16)),emissive=.22))
T['dark']=dict(center=[0,3,-45],glow=.22,touch=dict(type='pulse'),parts=[box((70,80,1),(0,0,-52),'#1d1830',emissive=.25)]+folds)
# her
hello=lambda n,c:group(n,(0,0,0),[ball(.075,(0,0,0),c,seg=10,emissive=.95),ball((.15,.15,.01),(0,0,-.05),mix(c,NIGHT,.62),seg=14,emissive=.6)],scale=(.02,.02,.02))
T['star']=dict(center=list(ST),glow=.55,idle=dict(type='glow',amp=.05,speed=.7),touch=dict(type='sway',amp=.03,dur=1.4),parts=[group('gold',ST,star('gold',SR,GOLD)+[hello('hello','#ffdf92')])])
AC['left']=dict(dur=1.3,targets=[look('gold',SR,-1)]);AC['right']=dict(dur=1.6,targets=[look('gold',SR,1)]);AC['ahead']=dict(dur=1.5,targets=[look('gold',SR)]);AC['up']=dict(dur=1.8,targets=[look('gold',SR,.35,1)]);AC['down']=dict(dur=1.6,targets=[look('gold',SR,.3,-1)])
AC['to-her']=dict(dur=1.2,targets=[look('gold',SR,.75,.85)]);AC['shine']=dict(dur=2.6,targets=[mv('gold',None,None,(1.1,1.1,1.1))]);AC['ease']=dict(dur=4.,targets=[mv('gold',None,None,(1,1,1))])
AC['shut']=dict(dur=.16,targets=blink('gold',0));AC['open']=dict(dur=.2,targets=blink('gold',1));AC['doze']=dict(dur=5.,targets=blink('gold',0)+[look('gold',SR,-.1,-.4)])
def wink(t):C(t,'star','shut');C(t+.24,'star','open')
C(at('She looked one way'),'star','left');C(at('And she looked the other way'),'star','right');C(at('So that was that',.2),'star','ahead');wink(at('So that was that',1.4))
C(at('She shone, anyway'),'star','shine');C(at("She didn't know who"),'star','ease');wink(at("It was just what she did",2.));C(at('She used to watch'),'star','up');C(at('And she thought, I wonder',.4),'star','ahead');wink(at('And there wasn',1.));C(at("You can't say if you",.3),'star','down');C(at("You can't even",.4),'star','ahead')
wink(at('That went on',1.));wink(at("I can't tell you",2.6))
C(at('And then one night',.5),'star','to-her');wink(at('It was so small',2.4));C(at('She looked away'),'star','left');C(at('And she looked back'),'star','to-her')
AC['call']=dict(dur=46.,targets=[mv('hello',tuple((f-s) for f,s in zip(FAR,ST)),None,(1,1,1))]);C(at('So while she was waiting'),'star','up');C(at('And she thought, that'),'star','ahead');wink(at('So it must have set off',1.2));C(at('So I never was'),'star','to-her')
C(at('And there, down there',.3),'star','down');C(at("They weren't new"),'star','ahead');C(at('And one by one'),'star','up');wink(at('And every one of them had',2.));C(at('And now she knew'),'star','ahead');C(at('She was the small gold one',4.),'star','right');C(at('She was the small gold one',7.),'star','down');C(at("That's what she was"),'star','ahead');wink(at("That's what she was",2.6))
C(at('And then, ever so faint'),'star','to-her');wink(end('Hello.',.8));C(at("And there's a little round"),'star','down')
C(at("It's all still shining",3.),'star','doze')
# her light, going off in every direction
ring=lambda n,tilt,c:group(n,ST,[path([(math.cos(a)*.6,math.sin(a)*.6,0) for a in [i*2*pi/64 for i in range(65)]],.011,.011,c,emissive=.7)],rot=tilt)
T['light']=dict(center=list(ST),revealOnInvite=True,glow=.8,touch=dict(type='pulse'),parts=[ring('ring-0',(.0,.0,0),'#e8bd62'),ring('ring-1',(.5,.25,0),'#d6a657'),ring('ring-2',(-.45,-.35,0),'#c79a58')])
AC['off']=dict(dur=15.,targets=[mv('ring-0',None,None,(19,19,19)),mv('ring-1',None,None,(12,12,12)),mv('ring-2',None,None,(6.5,6.5,6.5))]);AC['gone']=dict(dur=9.,targets=[mv('ring-'+str(i),None,None,(40,40,40)) for i in range(3)]);C(at('And she thought, I wonder',-1.),'light','gone');AC['put-away']=dict(dur=.1,targets=[mv('ring-'+str(i),None,None,(.01,)*3) for i in range(3)]);C(at('And she thought, I wonder',8.5),'light','put-away')
# the first other one, and it really is a long way off
T['second']=dict(center=list(FAR),revealOnInvite=True,glow=.6,idle=dict(type='glow',amp=.06,speed=.5),touch=dict(type='pulse'),parts=[group('lilac',FAR,star('lilac',FR,'#b79be0',turn=.3)+[hello('back','#dcc8ff')])])
AC['l-left']=dict(dur=1.8,targets=[look('lilac',FR,-1,-.2)]);AC['l-right']=dict(dur=1.8,targets=[look('lilac',FR,1,.1)]);AC['l-her']=dict(dur=2.,targets=[look('lilac',FR,-.6,-.9)]);AC['l-shut']=dict(dur=.16,targets=blink('lilac',0));AC['l-open']=dict(dur=.2,targets=blink('lilac',1))
C(at('It was a very long way',1.),'second','l-left');C(at('It was a very long way',4.),'second','l-right');C(at('It was a very long way',6.6),'second','l-shut');C(at('It was a very long way',6.86),'second','l-open');C(at('It was already on its way.'),'second','l-her')
AC['call-back']=dict(dur=round(at('Hello.')-at('And every one of them had')+.4,2),targets=[mv('back',tuple(s-f for f,s in zip(FAR,(ST[0]+.42,ST[1]+.42,.45))),None,(1,1,1))]);C(at('And every one of them had'),'second','call-back')
AC['got-it']=dict(dur=2.2,targets=[mv('back',tuple(s-f for f,s in zip(FAR,ST)),None,(.02,.02,.02))]);C(end('Hello.',.9),'second','got-it');C(end('Hello.',1.4),'star','shine');C(end('Hello.',4.2),'star','ease')
# the blue one, and the two that are close together
BL=(1.2,1.1,-.3);T['third']=dict(center=list(BL),revealOnInvite=True,glow=.6,idle=dict(type='glow',amp=.05,speed=.6),touch=dict(type='sway',amp=.03,dur=1.4),parts=[group('blue',BL,star('blue',.38,BLUE,turn=.2))])
P1,P2=(-.62,-1.0,-.1),(.06,-1.22,-.3);T['fourth']=dict(center=list(P1),revealOnInvite=True,glow=.6,idle=dict(type='glow',amp=.05,speed=.8),touch=dict(type='sway',amp=.03,dur=1.4),parts=[group('rose',P1,star('rose',.24,'#e08fa8',turn=.5,halo=2,seg=18))])
# and all the rest
many=[((.15,3.1,-1.),.27,'#e9dcb2'),((-1.55,2.75,-1.6),.22,'#86c0a2'),((1.5,2.85,-2.2),.25,'#e39a62'),((-1.75,-.1,-1.4),.2,'#7fb6d8'),((1.6,-.45,-1.2),.24,'#c9a0dc'),((-1.35,-2.35,-1.5),.24,'#e9b06a'),((1.25,-2.5,-1.8),.26,'#94c98c')]
parts=[group('m-0',P2,star('m0',.21,'#f0dfae',halo=2,seg=18,turn=.1))]+[group(f'm-{i+1}',p,star(f'm{i+1}',r,c,eyes=False,halo=2,seg=16,turn=R.random())) for i,(p,r,c) in enumerate(many)]
def specks(n,spot,size,color,em=.8):return dict(type='copies',maxBatchTriangles=15000,template=[box((.15,.15,.15),(0,0,0),color,rot=(.6,.5,.78),emissive=em)],instances=[dict(pos=r3(spot()),scale=[q:=round(R.uniform(*size)**1.5,2),q,q],rot=[0,round(R.uniform(0,6),1),0]) for _ in range(n)])
def anywhere():
    z=R.uniform(-40,-6);h=(14-z)*.62;return (R.uniform(-.62,.62)*h,R.uniform(-1.15,1.25)*h,z)
def nearby(n,color):                                     # the ones you can see the shape of
    I=[]
    for _ in range(n):
        q=anywhere();k=round(R.uniform(.35,1.05)*(14-q[2])/40,2);I.append(dict(pos=r3(q),scale=[k,k,k]))
    return dict(type='copies',maxBatchTriangles=15000,template=[ball(.1,(0,0,0),color,seg=5,emissive=.8)],instances=I)
def river():                                                 # and a great long drift of them, from one side to the other
    z=R.uniform(-41,-34);t=R.gauss(0,.55);w=R.gauss(0,.16);return (t*17-w*20,t*24+6+w*13,z)
parts+=[nearby(210,'#e6d9ae'),nearby(110,'#b9c8e6'),nearby(80,'#e2b2a0'),specks(1000,river,(.35,1.1),'#a99fd0',.6),specks(700,river,(.35,1.0),'#d9c596',.6),specks(260,river,(.5,1.3),'#e8dfca',.75)]
T['many']=dict(center=[0,.6,0],revealOnInvite=True,glow=.5,idle=dict(type='shimmer',amp=.09,speed=.8),touch=dict(type='pulse'),parts=parts)
# the little round world
W=(.1,-11.2,0);WR=1.5
def on(lat,lon,h=0):                                        # a place on the world, and which way is up there. lat from the top, lon from the front
    u=(math.sin(lat)*math.sin(lon),math.cos(lat),math.sin(lat)*math.cos(lon));return (W[0]+u[0]*(WR+h),W[1]+u[1]*(WR+h),W[2]+u[2]*(WR+h)),(math.sin(lat)*math.cos(lon),0,-math.sin(lat)*math.sin(lon))
def stood(lat,lon,children):
    """stands something up on the round of it"""
    p,_=on(lat,lon,-.02);u=[(a-b)/(WR-.02) for a,b in zip(p,W)];rz=-math.asin(max(-1,min(1,u[0])));rx=math.atan2(u[2],u[1]);return dict(group('at-%d-%d'%(round(lat*100),round(lon*100)),p,children,rot=(rx,0,rz)),fixed=True)
land=[ball((.62,.62,.12),(0,0,0),'#6f9a63',seg=16)]
world=[ball(WR,W,'#4d7fa6',seg=30)]
for la,lo,a,b,c in((.0,0,1.02,.95,'#6c9660'),(1.05,.7,.5,.42,'#7aa36a'),(1.2,-.75,.42,.55,'#648d5a'),(1.75,.1,.5,.36,'#789f66'),(.85,2.6,.8,.7,'#6c9660'),(1.5,1.6,.5,.4,'#7aa36a'),(1.6,-1.8,.5,.5,'#648d5a')):
    p,_=on(la,lo,-.055);u=[(q-w) for q,w in zip(p,W)];n=math.hypot(*u);u=[q/n for q in u];world.append(ball((a,.1,b),p,c,seg=18,rot=(math.atan2(u[2],u[1]),0,-math.asin(max(-1,min(1,u[0]))))))
tree=lambda s,c='#4f7d57':[cone(.02*s,.03*s,.16*s,(0,.07*s,0),'#7a5b41',seg=6),cone(.005,.13*s,.26*s,(0,.24*s,0),c,seg=9),cone(.004,.1*s,.2*s,(0,.36*s,0),c,seg=9)]
for la,lo,s,c in((.62,-1.0,1.1,'#4f7d57'),(.78,-.72,.85,'#5b8a60'),(.72,-1.35,.95,'#466f50'),(.95,.62,.9,'#4f7d57'),(1.12,.85,.75,'#5b8a60'),(.6,2.4,1.1,'#466f50'),(.55,3.4,1.2,'#4f7d57'),(1.25,-.7,.7,'#4f7d57')):world.append(stood(la,lo,tree(s,c)))
world.append(stood(.5,.5,[box((.3,.2,.24),(0,.1,0),'#d8c6a4'),cone(.02,.27,.18,(0,.29,0),'#b2574a',seg=4,rot=(0,pi/4,0)),box((.06,.1,.08),(.09,.36,0),'#94473e'),box((.07,.11,.02),(-.07,.075,.12),'#6e4c3a'),box((.075,.07,.02),(.07,.12,.122),'#ffd27a',emissive=.9)]))
# somebody's bed, out on top of it
B=(W[0]-.06,W[1]+WR+.02,.2);QU=['#8a5a9c','#97689f','#7d5191']
bed=[box((.98,.08,.52),(0,.14,0),'#a27a52'),box((.05,.46,.54),(-.5,.25,0),'#8f6844'),box((.05,.28,.54),(.5,.17,0),'#8f6844')]+[box((.05,.16,.05),(x,.05,z),'#7a5738') for x in(-.45,.45) for z in(-.22,.22)]
bed+=[ball((.5,.09,.27),(.0,.2,0),'#e6dcc6',seg=16),ball((.17,.09,.2),(-.34,.285,0),'#f0e7d3',seg=14,rot=(0,0,.25))]
bed+=[ball((.4,.13,.27),(.12,.25,0),QU[0],seg=18),ball((.24,.14,.17),(.0,.29,.0),QU[1],seg=14),ball((.15,.1,.11),(.33,.29,-.03),QU[2],seg=12),path([(-.22,.31,-.2),(-.235,.365,-.1),(-.24,.385,0),(-.235,.365,.1),(-.22,.31,.2)],.07,.05,'#e9d9bd')]
who=group('who',(B[0]-.31,B[1]+.385,B[2]+.02),[ball((.105,.1,.1),(0,0,0),'#c99a7c',seg=16),ball((.115,.1,.112),(-.028,.022,-.004),'#5f8f6c',seg=16),lathe([(.118,-.03),(.13,0),(.118,.03)],(-.0,.03,0),'#4f7d5c',seg=16,rot=(0,0,1.05)),ball(.036,(-.128,.085,0),'#e9d9bd',seg=8),ball((.022,.02,.02),(.09,.015,.04),'#bf8c6e',seg=7),
    group('up-one',(.062,.055,.052),[ball((.016,.017,.014),(0,0,0),INK,seg=8)]),group('up-other',(.095,.052,-.012),[ball((.014,.017,.014),(0,0,0),INK,seg=8)]),
    group('off-one',(.066,.056,.06),[path([(-.02,.004,0),(0,-.004,.005),(.02,.002,0)],.008,.008,INK)],scale=(.02,.02,.02))],rot=(.12,-.75,.35))
cat=[ball((.12,.055,.095),(.38,.385,.03),'#9b9aa6',seg=14),ball((.05,.042,.045),(.3,.4,.085),'#d9c3a2',seg=10)]+[cone(.003,.02,.04,(.3+s*.028,.44,.078),'#8d8c98',seg=5) for s in(-1,1)]+[path([(.48,.38,.05),(.45,.375,.12),(.37,.37,.14),(.31,.37,.13)],.03,.03,'#8d8c98')]
world+=[group('bed',B,[])]
T['earth']=dict(center=[W[0],W[1]+WR,W[2]],revealOnInvite=True,glow=.42,touch=dict(type='sway',amp=.004,dur=1.8),parts=[q for q in world if q.get('name')!='bed']+[dict(group('bed',B,bed),fixed=True),group('cat',B,cat),who])
for q in T['earth']['parts']:
    for u in ([q] if 'children' not in q else q['children']):
        if u['type'] not in('group',) and 'emissive' not in u:u['emissive']=.2
sh=lambda a:[mv('up-one',None,None,(a,)*3),mv('up-other',None,None,(a,)*3),mv('off-one',None,None,(1.02-a,)*3)]
AC['w-shut']=dict(dur=.18,targets=sh(.02));AC['w-open']=dict(dur=.25,targets=sh(1));AC['w-off']=dict(dur=4.,targets=sh(.02)+[mv('who',None,(.12,-.55,.22))])
for t in(at("And there's somebody down",2.),at('And they might think',3.),at("They're not",2.2)):C(t,'earth','w-shut');C(t+.3,'earth','w-open')
C(end("There's one small light",2.),'earth','w-off')
# the one you can keep
S0=(ST[0]+.35,ST[1]-.6,.6);S1=(B[0]+.02,B[1]+1.02,.62)
T['speck-of-light']=dict(center=list(S1),revealOnInvite=True,keepsake=True,idle=dict(type='bob',amp=.02,speed=.9),touch=dict(type='pulse'),sound=dict(kind='chime',cooldown=4.,freq=880.),parts=[group('speck',S0,[ball(.055,(0,0,0),'#ffe2a0',seg=12,emissive=.9),ball((.1,.1,.008),(0,0,-.04),'#8f6d3c',seg=16,emissive=.4),ball((.15,.15,.008),(0,0,-.055),'#4b3b33',seg=16,emissive=.4)])])
t0=at("There's one small light",-6);AC['come']=dict(dur=round(at("There's one small light",6.)-t0,2),targets=[mv('speck',S1)]);C(t0,'speck-of-light','come')
AC['settle']=dict(dur=16.,targets=[mv('speck',(B[0]-.02,B[1]+.62,.5))]);C(at('It was already on its way.',0,1),'speck-of-light','settle')
# things to do
PLAY={no('Once, there'):dict(type='paint',size=11,dabs=5),no('And as far'):dict(type='touch'),no('She shone, anyway'):dict(type='touch'),no('And her light went'):dict(type='touch',do='off'),no('And then one night'):dict(type='find',parts=['lilac'],size=3,quiet=True),
 no('And she said, hello'):dict(type='touch',do='call'),no('And then there was another'):dict(type='touch'),no('And there, down there'):dict(type='touch'),no('And one by one'):dict(type='each',parts=['m-%d'%i for i in range(len(many)+1)]),no("And there's a little round"):dict(type='touch')}
K=lambda t,dur,pos,target,fov=46:dict(at=round(t,2),dur=dur,pos=r3(pos),target=r3(target),fov=fov)
HER=((-.55,1.0,7.),(-.55,.9,0));SKY=((0,1.9,14.6),(0,1.9,0));ALL=((0,.55,12.2),(0,.45,0))
CAM=[K(0,0,(-.2,1.6,16),(-.2,1.6,0)),K(at('And as far',-1.4),6,*HER),K(at('She shone',-.8),4,(-.55,.95,5.2),(-.55,.92,0)),K(at("She didn't know who",.5),6,*HER),K(end('And her light',.3),12,(-.55,1.2,13.),(-.55,.95,0)),K(at('And she thought, I wonder',.5),6,*HER),
 K(at("You can't say if",-1),16,(-.4,1.4,30.),(-.4,1.4,0)),K(at('And then one night',-6),7,*SKY),K(at('She looked away',-.6),3,(-.3,1.35,9.),(-.3,1.3,0)),K(at('And she looked back',.8),4,*SKY),
 K(at('It was another star',-.4),6.5,(FAR[0]-.35,FAR[1]-.5,FAR[2]+6.4),(FAR[0]-.05,FAR[1]+.05,FAR[2]),46),K(at('And she said, hello',-3.4),4.6,(-.55,1.0,6.6),(-.5,1.0,0)),K(at('But hello takes',.6),9,(-1.4,-.4,8.2),(.4,2.6,-6),50),K(at('So while she was waiting'),9,*HER),
 K(at('So I never was',-1),7,*SKY),K(at('And then there was another',-2.4),5,*ALL),K(at('And now she knew',-1.),6,(-.2,.5,8.),(.1,.35,0)),K(at("That's what she was",1.),8,*ALL),K(at('And then, ever so faint',-.8),6,(-.35,1.25,7.2),(-.15,1.35,0)),
 K(at("And there's a little round",-3.6),7,(.05,-6.6,14.),(.05,-7.2,0),48),K(at("And there's somebody",-.4),7,(.0,-9.0,4.6),(.0,-9.25,.1),44),K(at("They're not",-.6),6,(.05,-6.9,14.6),(.05,-6.9,0),48),
 K(at("There's one small light",1.),9,(.0,-8.8,4.6),(.0,-9.0,.1),44),K(at('It was already on its way.',2.,1),18,(.05,-5.2,16.),(.05,-5.6,0),48)]
if __name__=='__main__':out(dict(format='scene-format/1',sky='#120f1a',fog=dict(color='#120f1a',near=95.,far=140.),light=dict(dir=[.3,.55,.8],color='#e8c890',ambient='#554c62'),camera=dict(keyframes=CAM),things=T,actions=AC,cues=sorted(CU,key=lambda c:c['at']),waitsUntil=at("And there's somebody",-1),play={str(k):v for k,v in PLAY.items()},scenery=[],keepsakes={}),os.path.join(HERE,ID+'.json'))
