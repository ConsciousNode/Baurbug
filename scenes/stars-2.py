#!/usr/bin/env python3
"""The place for "The light who looked for the edge": all of it. python3 scenes/stars-2.py
The times come from audio/the-light-who-looked-for-the-edge.json, so if the voice changes, run this again."""
from parts import *
import os,random
S=Story('the-light-who-looked-for-the-edge',os.path.dirname(os.path.abspath(__file__)));T,AC,C,at,end,no=S.T,S.A,S.C,S.at,S.end,S.no
R=random.Random(21);pi=math.pi;TINY=(.02,.02,.02);cos,sin=math.cos,math.sin
GOLD='#eebf6a';LR=.24
# the dark, in folds
folds=[ball((R.uniform(15,22),R.uniform(3.4,5.),2.),((-1)**i*R.uniform(2,8),-26+i*5.2,-62-(i%3)*1.4),['#2c2347','#251f40','#33274a','#22233f','#2d2141'][i%5],seg=22,rot=(0,0,R.uniform(-.16,.16)),emissive=.22) for i in range(15)]
T['dark']=dict(center=[0,6,-60],glow=.2,touch=dict(type='pulse'),parts=[box((90,110,1),(0,8,-67),'#1b162c',emissive=.25)]+folds)
# the little light, and everywhere it goes
L0,LM,LG,LC,LD,LE,LF,LW,LZ=(0,0,0),(-.55,.7,-4.7),(.52,3.35,-10.2),(.1,6.9,-16.6),(-.3,9.2,-22.),(.35,10.2,-25.),(-.2,11.,-28.),(-.9,11.6,-31.),(-1.7,11.7,-31.)
T['light']=dict(center=list(L0),glow=.7,idle=dict(type='bob',amp=.02,speed=1.3),touch=dict(type='hop',amp=.06,dur=.9),parts=[group('light',L0,star('spark',LR,GOLD,points=6,seg=20,halo=2))])
def go(name,p,t,d,hop=0,face=(0,0),extra=()):AC[name]=dict(dur=d,**({'hop':hop} if hop else {}),targets=[mv('light',p),look('spark',LR,*face)]+list(extra));C(t,'light',name)
def see(name,t,x,y,d=1.2):AC[name]=dict(dur=d,targets=[look('spark',LR,x,y)]);C(t,'light',name)
AC['shut']=dict(dur=.16,targets=blink('spark',0));AC['open']=dict(dur=.2,targets=blink('spark',1))
def wink(t):C(t,'light','shut');C(t+.24,'light','open')
see('up',at("Everything's got an edge"),.2,.7);see('left',at("A table's got one"),-.9,-.2,.8);see('right',at("A table's got one",1.7),.9,-.2,.8);see('out',at('So all of this'),.1,.2)
AC['set-off']=dict(dur=2.6,targets=[mv('light',(.2,.45,-1.6)),look('spark',LR,.2,.5)])
go('to-moon',LM,at('It went past a moon',-1.),4.,0,(.9,.1));wink(at('It said, is this the edge',.2));go('to-rings',LG,at('It went past a world',-1.4),4.6,0,(-.9,.1));wink(at("And the world said",2.));go('to-cloud',(.6,6.0,-14.6),at('It went through a big',-1.),4.,0,(-.2,.4))
go('tiptoe',(-.45,9.15,-15.6),at('It went through on tiptoe',-.2),5.2,9,(0,.4));go('on',LE,at('And it went on, and it went on',.3),4.4,0,(.3,.3));go('and-on',(.35,10.5,-26.3),at('And every time'),2.,0,(-.2,.2));go('got-there',LF,at('And it got there'),2.,0,(0,.1));see('oh',at('And there was some more',.3),0,.6,1.6);wink(at('And there was some more',2.4))
# a moon that's quite happy
MN=(1.05,.95,-6.4);MR=.95;PALE='#d8ccb0'
def lids(name,pts,r):                                          # eyes that are already mostly shut
    return [path([(x-r,y+r*.28,z-r*.2),(x-r*.5,y-r*.1,z+r*.05),(x,y-r*.25,z+r*.1),(x+r*.5,y-r*.1,z+r*.05),(x+r,y+r*.28,z-r*.2)],r*.26,r*.2,INK) for x,y,z in pts]
def craters(r,q,c):return [ball((r*a,r*a,r*.06),(x*r,y*r,math.sqrt(max(0,1-x*x-y*y))*r*.975),c,seg=12,rot=(-math.asin(y),math.atan2(x,math.sqrt(max(.01,1-x*x-y*y))),0),emissive=.16) for x,y,a in q]
T['moon']=dict(center=list(MN),glow=.7,dimTo=.35,idle=dict(type='bob',amp=.02,speed=.5),touch=dict(type='nod',amp=.05,dur=1.6),parts=[group('moon',MN,[ball(MR,(0,0,0),PALE,seg=30,emissive=.3)]+craters(MR,((.55,.52,.17),(-.62,.45,.12),(.2,.75,.11),(.72,-.18,.12),(-.3,-.72,.17),(-.78,-.15,.09),(.42,-.66,.1)),'#bfb193')+
    [group('moon-face',(0,0,0),lids('m',[(-.3*MR,.12*MR,.955*MR),(.3*MR,.12*MR,.955*MR)],.13)+[ball((.085,.055,.02),(s*.5*MR,-.1*MR,.86*MR),'#cf9480',seg=10,rot=(0,s*.5,0),emissive=.15) for s in(-1,1)]+[path([(-.12,-.13,.935),(-.05,-.175,.945),(.05,-.175,.945),(.12,-.13,.935)],.028,.02,'#6d5748')])],rot=(0,-.4,.06))])
AC['moon-looks']=dict(dur=2.,targets=[mv('moon',None,(.0,-.55,.14))]);C(at('And the moon said'),'moon','moon-looks')
# a world with a hat brim on
WR=(-1.0,4.0,-12.4);RR=1.0;bands=[(.62,'#c98a5a'),(.3,'#d9a774'),(.02,'#cf9464'),(-.3,'#dcb07e'),(-.6,'#c4825a')]
wr=[ball(RR,(0,0,0),'#d39d6c',seg=30,emissive=.2)]+[lathe([(math.sqrt(1-(y-.075)**2)*RR*1.004,(y-.075)*RR),(math.sqrt(1-y*y)*RR*1.008,y*RR),(math.sqrt(1-(y+.075)**2)*RR*1.004,(y+.075)*RR)],(0,0,0),c,seg=34,emissive=.2) for y,c in bands]
brim=[path([(cos(a)*r,0,sin(a)*r) for a in [k*2*pi/56 for k in range(57)]],w,.02,c,emissive=.3) for r,w,c in((1.35,.12,'#a98bb8'),(1.52,.12,'#c5a6cc'),(1.7,.13,'#8f77a8'),(1.86,.08,'#b99ac6'))]
T['rings']=dict(center=list(WR),glow=.7,dimTo=.35,idle=dict(type='bob',amp=.02,speed=.45),touch=dict(type='nod',amp=.05,dur=1.6),parts=[group('world',WR,wr+[group('brim',(0,.34,0),brim,rot=(.2,0,.0))]+[ball((.075,.082,.03),(s*.27,.0,.965),INK,seg=11) for s in(-1,1)]+[ball((.02,.02,.01),(s*.27+.02,.028,.995),'#f2ead8',seg=6) for s in(-1,1)]+[ball((.09,.055,.02),(s*.5,-.2,.84),'#c06a5a',seg=10,rot=(0,s*.5,0)) for s in(-1,1)]+[path([(-.1,-.22,.965),(-.04,-.255,.965),(.04,-.255,.965),(.1,-.22,.965)],.028,.02,'#6b3f35')],rot=(.04,.35,-.16))])
AC['go-round']=dict(dur=26.,targets=[mv('brim',None,(.2,pi*1.4,0))]);C(at('It went past a world'),'rings','go-round');AC['world-looks']=dict(dur=2.2,targets=[mv('world',None,(.0,.6,-.1))]);C(at('And the world said'),'rings','world-looks')
AC['and-round']=dict(dur=60.,targets=[mv('brim',None,(.2,pi*4,0))]);C(at('And the world went round'),'rings','and-round')
# where the stars get made
CL=(.1,7.1,-18.6);cl=[]
for i in range(26):
    a=i*2.399;d=math.sqrt((i+.5)/26);x,y=cos(a)*d*3.0,sin(a)*d*1.9;r=.95-.42*d+R.uniform(-.1,.12);cl.append(ball((r*1.15,r*.85,r*.7),(CL[0]+x,CL[1]+y,CL[2]-1.1+.9*d*d+R.uniform(-.2,.2)),mix(mix('#8a5a92','#b8748c',R.random()),'#4a4080',d*.75),seg=13,emissive=.24))
NEW=[(-1.15,.75,.25,'#d98a5a',.23),(1.25,.35,.35,'#d9a25a',.27),(-.55,-.85,.5,'#c9786a',.21),(.55,-.7,.6,'#d9955f',.18)]
def newstar(i,x,y,z,c,r):return group(f'new-{i}',(CL[0]+x,CL[1]+y,CL[2]+z),[ball((r*1.45,r*1.45,.02),(0,0,-r*.4),mix(c,'#4a3050',.55),seg=18,emissive=.4),ball(r,(0,0,0),c,seg=14,emissive=.42)]+[ball((r*.42,r*.38,r*.34),(a*r*.62,b*r*.62,r*.5),mix(c,'#f3dcae',.3),seg=8,emissive=.4) for a,b in((.4,.5),(-.55,.1),(.1,-.6))]+([path([(-.35*r,.05*r,r*.99),(-.2*r,-.02*r,r*1.01),(-.05*r,.05*r,r*1.0)],r*.07,r*.05,INK)] if i%2==0 else []))
T['cloud']=dict(center=list(CL),glow=.5,dimTo=.35,touch=dict(type='pulse'),idle=dict(type='glow',amp=.05,speed=.4),parts=cl+[newstar(i,*q) for i,q in enumerate(NEW)])
# and some more
def swirl(p,s,c,tilt):
    k=[ball((.16,.16,.08),(0,0,0),mix(c,'#f3dcae',.5),seg=9,emissive=.6)]
    for arm in(0,pi):
        for i in range(9):a=arm+i*.42;d=.18+.1*i;k.append(ball((.085-.005*i,)*2+(.04,),(cos(a)*d,sin(a)*d,0),mix(c,'#5a4a80',i/12),seg=6,emissive=.5))
    return group('sw'+str(abs(hash(p))%999),p,k,rot=tilt,scale=(s,)*3)
more=[sky_stars(R,(-16,16),(-4,30),(-52,-42),150,.085,.5,1.6)]+[swirl((x,y,z),s,c,t) for x,y,z,s,c,t in((-3.4,15.2,-41,1.3,'#8fa6d8',(.9,.2,.3)),(3.2,17.4,-43,1.7,'#c79ac6',(.6,-.5,1.)),(2.6,8.4,-42,1.,'#d9b27a',(1.,.3,.5)),(-4.2,9.6,-44,1.2,'#a98bc8',(.5,.6,.2)),(-.6,20.4,-46,1.1,'#8fc2c0',(.8,-.3,.1)))]
T['more']=dict(center=[0,13,-43],glow=.6,revealOnInvite=True,dimTo=.5,idle=dict(type='shimmer',amp=.03,speed=.4),touch=dict(type='pulse'),parts=more)
near=[sky_stars(R,(-9,9),(-7,19),(-40,-9),70,.045,.5,1.3),sky_stars(R,(-6,6),(-6,12),(-30,2),26,.03,.5,1.2)]
# something very old, and very slow
EV=['#2f2b58','#3b3466','#4c3f74','#6a4f80','#8f6488','#b57f84','#cf9c80']
W0=(9.5,12.9,-35.4);W1=(1.9,12.5,-33.2);W2=(.9,12.45,-33.2)
wh=[ball((2.3,1.05,1.0),(0,0,0),EV[1],seg=28,emissive=.2),ball((1.5,.98,.98),(-1.15,-.03,0),EV[2],seg=26,emissive=.2),ball((1.9,.72,.86),(-.75,-.42,.1),EV[4],seg=24,emissive=.22),ball((1.25,.5,.7),(-1.15,-.62,.14),EV[5],seg=22,emissive=.24)]
wh+=[ball((.95-.11*i,.72-.105*i,.62-.09*i),(1.75+.52*i,.06+.055*i*i*.45,0),mix(EV[1],EV[0],i/5),seg=16,emissive=.2) for i in range(5)]
wh+=[group('flukes',(4.25,.62,0),[ball((.62,.09,.34),(.32,.12,s*.36),EV[0],seg=13,rot=(s*.25,-s*.75,.2),emissive=.2) for s in(-1,1)])]
wh+=[group('flipper',(-.7,-.6,.82),[ball((.72,.09,.27),(.45,-.28,.16),EV[3],seg=14,rot=(.5,-.2,-.62),emissive=.2)])]
wh+=[path([(-2.5+.1*k,-.28-.13*k,.42+.07*k),(-1.7,-.5-.13*k,.86-.03*k),(-.7,-.6-.11*k,.9-.06*k),(.3,-.58-.08*k,.72-.07*k)],.022,.02,EV[6],emissive=.25) for k in range(4)]
wh+=[path([(-2.6,-.14,.32),(-2.2,-.22,.62),(-1.75,-.2,.83),(-1.42,-.08,.925)],.035,.03,EV[0])]
EY=(-1.42,.17,.93);wh+=[ball((.13,.13,.05),EY,EV[0],seg=14),ball((.085,.09,.04),(EY[0],EY[1],EY[2]+.03),INK,seg=12),ball(.022,(EY[0]-.02,EY[1]+.03,EY[2]+.07),'#f2ead8',seg=6),group('w-lid',(EY[0],EY[1]+.1,EY[2]+.02),[ball((.15,.12,.075),(0,-.02,0),EV[2],seg=14,emissive=.2)],scale=(1,.45,1)),path([(EY[0]-.16,EY[1]-.13,EY[2]-.0),(EY[0],EY[1]-.17,EY[2]+.02),(EY[0]+.16,EY[1]-.12,EY[2]-.0)],.016,.012,EV[0])]
for i in range(44):
    x=R.uniform(-2.2,2.6);th=R.uniform(-.15,1.25);rx=math.sqrt(max(0,1-(x/2.75)**2));sc=1. if x<1.4 else .72;wh.append(ball(R.uniform(.013,.032),(x,sin(th)*1.03*rx*sc,cos(th)*1.0*rx*sc+.0),'#efe3c4',seg=5,emissive=.85))
T['whale']=dict(center=[W1[0],W1[1],W1[2]],glow=.45,dimTo=.3,revealOnInvite=True,idle=dict(type='bob',amp=.05,speed=.35),touch=dict(type='nod',amp=.02,dur=2.4),parts=[group('whale',W0,wh,rot=(0,-.12,0))])
AC['here-it-is']=dict(dur=9.,targets=[mv('whale',W1,(0,.1,0))]);C(at('It met something very old',-.2),'whale','here-it-is')
AC['fl-up']=dict(dur=3.6,targets=[mv('flukes',None,(0,0,.32)),mv('flipper',None,(.18,0,.1))]);AC['fl-dn']=dict(dur=3.6,targets=[mv('flukes',None,(0,0,-.2)),mv('flipper',None,(-.12,0,-.08))])
t=at('It met something very old',1.)
k=0
while t<at('And there',0) if False else t<S.J['length']-20:C(t,'whale','fl-up' if k%2==0 else 'fl-dn');t+=3.8;k+=1
AC['w-shut']=dict(dur=1.6,targets=[mv('w-lid',None,None,(1,1.35,1))]);AC['w-open']=dict(dur=1.8,targets=[mv('w-lid',None,None,(1,.45,1))]);AC['w-wide']=dict(dur=2.,targets=[mv('w-lid',None,None,(1,.3,1))])
C(at('And it thought about that',.6),'whale','w-shut');C(at('And then it said, what',-1.4),'whale','w-open');C(at('Every time.'),'whale','w-shut');C(at('Every time.',2.4),'whale','w-open')
go('meet',LW,at('And the light said, excuse me',-1.4),2.6,0,(1.,.45));wink(at('Have you ever seen'));wink(at('And the light said, well',.3));see('think',at('Nothing, I suppose'),-.5,.6);see('back-to-it',at('And it said, and where'),1.,.45);see('hm',at('And the light opened',.4),.2,-.5);wink(at('And the light opened',1.8))
AC['along']=dict(dur=34.,targets=[mv('whale',W2,(0,.1,0))]);C(at('And they went along'),'whale','along');go('beside',LZ,at('And they went along'),20.,0,(1.,.3));wink(at("And I'll tell you",.6));wink(at('So I was always'))
go('stop',LZ,at('So the little light stopped'),1.6,0,(0,0));wink(at("It wasn't anywhere"));see('round-l',at('And it looked round'),-1.,.2,1.4);see('round-r',at('And it looked round',1.6),1.,.2,1.8);see('round-u',at('And it all went off'),0,.8,1.8);see('here',at('And it was right in'),0,-.05,2.);wink(at('And it was right in',2.2))
AC['off-it-goes']=dict(dur=22.,targets=[mv('whale',(-13.,14.4,-38.),(0,.25,.05))]);C(at('And the old thing went on',-1.),'whale','off-it-goes')
# all of it, the same in every direction
sh=[]
for j,(r,n,s) in enumerate(((2.3,14,.035),(3.8,24,.05),(6.,40,.07),(9.2,60,.095))):
    ins=[]
    for i in range(n):
        y=1-2*(i+.5)/n;a=i*2.39996;q=math.sqrt(1-y*y);u=R.uniform(.6,1.3);ins.append(dict(pos=r3((cos(a)*q*r,y*r,sin(a)*q*r*.8)),scale=[u,u,u]))
    sh.append(group(f'shell-{j}',LZ,[dict(type='copies',maxBatchTriangles=9000,template=[ball(s,(0,0,0),['#efd9a6','#cbbde0','#b9cfe4','#e0c0b0'][j],seg=6,emissive=.8)],instances=ins)],scale=TINY))
T['stars']=dict(center=list(LZ),glow=.8,revealOnInvite=True,idle=dict(type='shimmer',amp=.04,speed=.5),touch=dict(type='pulse'),parts=sh)
for j in range(4):AC[f'shell-{j}']=dict(dur=6.+j*1.4,targets=[mv(f'shell-{j}',None,(0,.5+.1*j,0),1)]);C(at('And it looked round',.2+j*.5),'stars',f'shell-{j}')
AC['turn-slow']=dict(dur=90.,targets=[mv(f'shell-{j}',None,(0,1.4-.1*j,0)) for j in range(4)]);C(at("You can't be"),'stars','turn-slow')
# a crumb of the dark
CR=(LZ[0]+.62,LZ[1]-.5,LZ[2]+.35);T['crumb-of-dark']=dict(center=list(CR),glow=1.,revealOnInvite=True,keepsake=True,idle=dict(type='bob',amp=.015,speed=.8),touch=dict(type='hop',amp=.05,dur=1.),parts=[group('crumb',CR,[ball((.17,.125,.13),(0,0,0),'#3a3266',seg=18,emissive=.3),ball((.12,.05,.09),(-.02,.07,.03),'#4a4080',seg=12,emissive=.3),ball((.022,.022,.012),(.045,.03,.122),'#f3e2b4',seg=8,emissive=.95)],rot=(0,0,.15))])
AC['rest']=dict(dur=4.5,targets=[mv('light',(LZ[0],LZ[1]-.16,LZ[2]),(0,0,-.22)),look('spark',LR,.1,-.35)]+blink('spark',0))
PLAY={no('There was a little light'):dict(type='touch'),no('So all of this'):dict(type='touch'),no('It went past a moon'):dict(type='touch'),no('It went past a world'):dict(type='touch'),no('It went through a big'):dict(type='each',parts=[f'new-{i}' for i in range(4)],notes=[392,494,587,784]),no('And there was some more'):dict(type='touch'),no('It met something'):dict(type='touch')}
def by(p,d,up=.25,dx=0,tx=0,ty=0,fov=46):return ((p[0]+dx,p[1]+up,p[2]+d),(p[0]+tx,p[1]+ty,p[2]),fov)
ALL=((.0,6.6,16.),(0,6.2,-16),52);MID=((LZ[0]+.2,LZ[1]+.15,LZ[2]+4.4),(LZ[0]+.2,LZ[1]-.02,LZ[2]),46);WIDE=((LZ[0]+.3,LZ[1]+.6,LZ[2]+19.),(LZ[0]+.3,LZ[1]+.1,LZ[2]),50);PAIR=((-.0,12.2,-23.6),(.15,12.05,-32.6),48)
CAM=[K(0,0,*by(L0,4.6)),K(at('So all of this',-1.2),7,(0,.9,9.),(0,2.6,-8),50),K(at('And it set off',-.8),4.5,(0,1.1,5.),(.2,1.0,-3),48),K(at('It went past a moon',-1.),5.5,(.18,1.05,.1),(.2,.9,-6),48),K(at('And the moon said',-.4),4,(.18,1.05,-.2),(.22,.92,-6),46),K(at('It went past a world',-1.4),5.5,(-.05,4.0,-5.6),(-.2,3.95,-12),50),K(at('And the world said',-.4),5,(-.05,4.0,-6.),(-.22,3.95,-12),49),
 K(at('It went through a big',-1.4),6,(.1,7.0,-9.8),(.1,7.0,-18.6),52),K(at('It went through on tiptoe',-.4),5.5,(-.0,8.0,-9.6),(-.05,8.0,-18.6),52),K(at('And it went on, and it went on'),6,(0,10.3,-19.4),(.1,10.3,-26),48),K(at('And it got there',-.2),5,(-.1,11.1,-22.8),(-.1,11.2,-29),48),K(at('And there was some more',-.6),6,(-.1,11.3,-20.),(0,12.8,-34),56),
 K(at('It met something very old',-1.),7,(.1,12.0,-21.6),(.4,12.2,-33),52),K(at('And the light said, excuse me',-1.),5,*PAIR),K(at('And it thought about that',-.6),7,(.15,12.35,-29.3),(.4,12.45,-33),46),K(at('And then it said, what',-.8),6,*PAIR),K(at('And the light opened its',-.8),5,(LW[0]+.5,LW[1]+.35,LW[2]+3.7),(LW[0]+.45,LW[1]+.2,LW[2]),46),K(at('And they went along'),9,(-.3,12.3,-22.6),(-.2,12.1,-32.6),48),K(at('So I was always',-.6),8,(-.6,12.3,-27.4),(-.1,12.3,-33),48),
 K(at('So the little light stopped',-1.),6,*MID),K(at('And it all went off',-.6),14,*WIDE),K(at('And it was right in the middle',-.4),9,(LZ[0]+.2,LZ[1]+.3,LZ[2]+10.),(LZ[0]+.2,LZ[1],LZ[2]),48),K(at('And the old thing went on',-1.),9,(-1.5,12.4,-14.),(-2.6,12.7,-34),50),K(at('And the world went round',-1.4),12,*ALL),K(at("There's a crumb",-2.4),9,(CR[0]-.2,CR[1]+.45,CR[2]+3.),(CR[0]-.22,CR[1]+.12,CR[2]),44),K(at('And the little light lay'),8,*MID),K(at('And so are you',-.2),30,*WIDE)]
if __name__=='__main__':S.save(CAM,PLAY,[dict(parts=near,dim=.8)],at('And it thought about that'),sky='#120f1a',fog=('#120f1a',95.,140.),light=((.3,.55,.8),'#dcc08c','#4c4459'))
