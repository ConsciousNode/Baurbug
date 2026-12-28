#!/usr/bin/env python3
"""The place for "Taking the bell back": the same hill as last night, still lit. python3 scenes/kevin-2.py"""
from parts import *
import os,random,runpy,copy
HERE=os.path.dirname(os.path.abspath(__file__));N1=runpy.run_path(os.path.join(HERE,'kevin-1.py'));O=copy.deepcopy(N1['T']);HILLS=N1['HILLS']
R=random.Random(5);g=lambda x,z:height(HILLS,x,z);on=lambda x,z,up=0:(x,g(x,z)+up,z);r3=lambda v:[round(q,3) for q in v]
GX,GZ,PX,PZ,TX,TZ,WX,WY=(N1[k] for k in('GX','GZ','PX','PZ','TX','TZ','WX','WY'));WOOD,ROOF='#7d5a43','#5c3a40'
def mv(part,pos=None,rot=None,scale=None):return dict(part=part,**({'pos':r3(pos)} if pos else {}),**({'rot':r3(rot)} if rot else {}),**({'scale':r3(scale)} if scale else {}))
T={};AC={};CU=[]
C=lambda at,thing,do:CU.append(dict(at=at,thing=thing,do=do))
SX=WX+.42;bell0=(SX,WY+.12,-1.13)
T['bell']=dict(center=list(bell0),touch=dict(type='pulse'),sound=dict(kind='chime',cooldown=4.,freq=1046.5),parts=[group('bell',bell0,[path([(-.05,.07,0),(-.02,.1,.02),(.03,.1,.02),(.06,.06,0)],.014,.014,'#a8524f'),cone(.032,.075,.115,(0,0,0),'#e8c46a',seg=16,emissive=.3),ball(.022,(0,.065,0),'#e8c46a',seg=8,emissive=.3),ball(.02,(0,-.066,0),'#8a6a35',seg=7)])])
# Kevin, and everywhere he goes. The bell's in his hand, so it goes too
k=kevin();k[0]['pos']=[WX-.12,.2,-.62];k[0]['rot']=[0,3.14,0]
T['kevin']=dict(center=[WX-.12,1.1,-.62],idle=dict(type='breathe',amp=.004,speed=1.1),touch=dict(type='hop',amp=.07,dur=1.1),parts=k)
T['hat']=dict(center=[WX-.12,1.5,-.62],attachTo='kevin',attachPart='head',touch=dict(type='nod',amp=.12,dur=1.),parts=[group('crown',(0,.185,-.03),crown(),rot=(-.1,0,0))])
def hand(p,ry):x,y,z=.25,.6,.36;return(p[0]+x*math.cos(ry)+z*math.sin(ry),p[1]+y,p[2]-x*math.sin(ry)+z*math.cos(ry))
def walk(name,p,ry,dur,hop,at=None,carry=True,extra=()):
    AC[name]=dict(dur=dur,hop=hop,targets=[mv('kevin',p,(0,ry,0))]+list(extra));
    if carry:AC[name]['also']={'bell':[mv('bell',hand(p,ry),(0,ry,0))]}
    if at is not None:C(at,'kevin',name)
DX=-1.27
walk('to-the-door',(DX,.05,-.75),3.14,2.0,3,32.5,False);walk('out-he-comes',on(DX,-1.75,-.02),3.14,2.4,3,39.8,extra=[mv('wing-other',None,(-.9,0,-.3))])
STONES=[(-.35,-3.0),(-.72,-3.75),(-.72,-4.6),(-.3,-5.3),(.3,-5.85),(.55,-6.6),(.2,-7.4),(-.35,-7.95),(-.55,-8.65),(-.1,-9.25),(.4,-9.8)]
S=lambda i,up=.05:on(*STONES[i],up)
walk('to-the-path',S(0),3.0,3.6,6,45.0);walk('up-a-bit',S(1),3.3,2.6,3,49.);walk('up-more',S(2),2.9,3.6,3,53.4);walk('one',S(3),2.4,1.3,1,59.5);walk('two',S(4),2.4,1.3,1,63.1)
walk('go-round',on(-.45,-6.85,-.02),3.3,3.6,4);walk('and-on',S(7),3.0,2.6,3,77.6);walk('to-the-wall',on(.3,-9.75,-.02),4.35,4.2,5,80.2)
walk('to-the-gate',on(-.2,GZ+.75,-.02),2.5,2.6,3,98.2);walk('through',on(.42,-11.45,-.02),3.5,3.6,4,106.6);walk('tiptoe',on(-.12,-11.3,-.02),3.0,5.2,10)
walk('look-at-one',on(-.12,-11.3,-.02),3.5,1.4,0,148.8);walk('look-at-two',on(-.12,-11.3,-.02),2.55,1.6,0,156.);walk('look-again',on(-.12,-11.3,-.02),3.1,1.6,0,163.7)
# the door, and the light behind it
T['door']=dict(center=[DX,.7,-1.13],touch=dict(type='pulse'),parts=[box((.56,1.42,.02),(DX,.68,-1.112),'#f0b45e',emissive=.62),box((.07,1.5,.08),(DX-.31,.72,-1.13),WOOD),box((.07,1.5,.08),(DX+.31,.72,-1.13),WOOD),box((.72,.08,.09),(DX,1.45,-1.13),WOOD),box((.8,.08,.4),(DX,-.07,-1.3),'#8b8791'),
    group('door-leaf',(DX+.27,.68,-1.15),[box((.54,1.4,.04),(-.27,0,0),'#5f8f7d'),box((.38,.5,.05),(-.27,.32,0),'#6f9f8b'),box((.38,.5,.05),(-.27,-.34,0),'#6f9f8b'),ball(.03,(-.47,0,-.04),'#e8c46a',seg=9)])])
AC['open-door']=dict(dur=2.4,targets=[mv('door-leaf',None,(0,-1.9,0))])
T['path']=dict(center=list(S(4)),touch=dict(type='pulse'),parts=[group('step-'+str(i),on(x,z,.0),[ball((.25+.03*(i%3),.055,.19),(0,0,0),R.choice(['#a39c9c','#958f99','#aca393']),seg=11,rot=(.12,i*.7,0))]) for i,(x,z) in enumerate(STONES)])
UX,UZ=.42,-6.75
T['puddle']=dict(center=list(on(UX,UZ,.03)),idle=dict(type='shimmer',amp=.08,speed=.9),touch=dict(type='pulse'),parts=[ball((.42,.03,.3),on(UX,UZ,.03),'#54788f',seg=22,rot=(.16,0,0),emissive=.1),ball((.24,.028,.16),on(UX+.34,UZ+.16,.02),'#54788f',seg=16,rot=(.16,0,0),emissive=.1),
    group('star',on(UX,UZ,.075),[ball((.055,.022,.055),(0,0,0),'#ffe2a0',seg=8,emissive=.95)]+[box((.17,.014,.022),(0,.002,0),'#ffe2a0',rot=(0,a,0),emissive=.95) for a in(0,.785,1.571,2.356)])])
STONES2=[];rest=[]
for st in O['wall']['parts']:
    if st['type']!='box':continue
    (STONES2 if -1.25<st['pos'][0]<.0 else rest).append(st)
STONES2+=[dict(st,pos=N1['PLAY'][26]['pieces'][i]['home'],rot=N1['PLAY'][26]['pieces'][i]['rot']) for i,st in enumerate(N1['FALLEN'])]
T['wall']=dict(center=list(on(-.6,GZ,.2)),touch=dict(type='pulse'),parts=[group('brick-'+str(i),st['pos'],[dict(st,pos=[0,0,0],rot=[0,0,0],color=R.choice(['#9a93a0','#857f8f','#a59a94','#8e9a90']))],rot=st.get('rot',(0,0,0))) for i,st in enumerate(STONES2)])
NX=-.42;nz=GZ+.22*math.sin(NX*1.1+.6)-.2*math.sin(GX*1.1+.6);NY=g(NX,nz)+.335
whorl=[];pal=['#d98aa8','#e8c46a','#c9789a','#d9b25a','#b96a8c','#e8c46a']
for i in range(6):
    a=-.5+i*1.12;q=.105*(1-i*.155);rad=.078*(1-i*.15);whorl.append(group('whorl-'+str(i),(.03+math.cos(a)*q*.62,.125+math.sin(a)*q*.62,.012*i),[ball((rad,rad,.05),(0,0,0),pal[i],seg=12)]))
T['snail']=dict(center=[NX,NY+.12,nz],touch=dict(type='pulse'),parts=[group('snail',(NX,NY,nz+.05),[ball((.2,.035,.05),(-.03,.02,0),'#c9b48c',seg=12),ball((.05,.07,.045),(-.2,.075,0),'#c9b48c',seg=10),cone(.006,.009,.09,(-.225,.16,.018),'#c9b48c',seg=5,rot=(0,0,.25)),cone(.006,.009,.09,(-.2,.16,-.018),'#c9b48c',seg=5,rot=(0,0,-.1)),ball(.014,(-.238,.206,.018),INK,seg=6),ball(.014,(-.196,.206,-.018),INK,seg=6)]+whorl)])
AC['crawl']=dict(dur=46.,targets=[mv('snail',(NX-.62,NY-.01,nz-.02))]);C(88.5,'snail','crawl')
T['gate']=O['gate'];T['gate']['parts'][2]['rot']=[0,-1.05,0];T['gate']['parts']=[group('post-l',(0,0,0),[T['gate']['parts'][0]]),group('post-r',(0,0,0),[T['gate']['parts'][1]]),T['gate']['parts'][2]]
AC['wider']=dict(dur=2.6,targets=[mv('gate-leaf',None,(0,-1.75,0))])
pp=O['pond']['parts'];rim=pp[2:17];T['pond']=dict(center=O['pond']['center'],idle=dict(type='shimmer',amp=.08,speed=.6),touch=dict(type='pulse'),parts=pp[:2]+pp[17:]+[group('rim-'+str(i),q['pos'],[dict(q,pos=[0,0,0])]) for i,q in enumerate(rim)])
AF=N1['AC']['chin-on-chin']['targets'];fr=O['frogs']['parts']
for f,a in zip(fr,AF):f['pos']=a['pos'];f['rot']=a['rot']
T['frogs']=dict(center=O['frogs']['center'],idle=dict(type='breathe',amp=.003,speed=1.),touch=dict(type='hop',amp=.03,dur=.9),parts=fr)
tp=O['tree']['parts'];lumps=tp[3:];ty=g(TX,TZ);lumps+=[ball((.3,.24,.3),(TX-.5,ty+1.98,TZ+.28),'#86a561',seg=13),ball((.32,.25,.3),(TX+.12,ty+1.85,TZ+.5),'#7a9a5a',seg=13),ball((.28,.22,.28),(TX+.66,ty+1.9,TZ+.3),'#6b8d55',seg=13)]
T['tree']=dict(center=[TX,ty+1.6,TZ],glow=.7,idle=dict(type='sway',amp=.004,speed=.5),touch=dict(type='sway',amp=.012,dur=1.6),parts=tp[:3]+[group('lump-'+str(i),l['pos'],[dict(l,pos=[0,0,0],color=R.choice(['#7f9f5c','#6f9257','#8cab66','#93a85a']))]) for i,l in enumerate(lumps)])
# the sheep. five of them nearly are her
def asleep(name,x,z,ry,wool='#cfc6b4',face='#3a3338',hat=True,fixed=False):
    s=sheep(name,wool,face)[0];s['pos']=r3(on(x,z,-.2));s['rot']=[0,ry,0]
    for c in s['children']:
        if c.get('name')==name+'-legs':c['scale']=[1,.1,1];c['fixed']=True
        if c.get('name')==name+'-head':
            c['pos']=[.27,.34,.03];c['rot']=[.2,-.3 if math.cos(ry)>0 else .3,-.35]
            for d in c['children']:
                if d.get('name')==name+'-awake':d['scale']=[1,.08,1]
            c['fixed']=fixed
            if hat:c['children'].append(group(name+'-hat',(-.01,.125,0),crown(r=.085,h=.085),rot=(0,0,-.1)))
    return s
SL=[(-.72,-13.5,.3),(-.62,-12.78,2.9),(1.3,-12.15,2.7),(.58,-11.8,.4),(1.42,-13.62,3.3)]
inst=[q for q in N1['I'] if not(-1.3<q['pos'][0]<2.5 and -14.6<q['pos'][2]<-9.) and not any(math.hypot(q['pos'][0]-x,q['pos'][2]-z)<.5 for x,z in STONES)][:200]
cr=[cone(.1,.075,.09,(.31,.44,0),'#d9447f',seg=5)]+[cone(.003,.045,.07,(.31+math.cos(a)*.07,.51,math.sin(a)*.07),'#d9447f',seg=4) for a in(0,2.1,4.2)]
T['flock']=dict(center=list(on(.4,-12.8,.3)),glow=.6,crowd=['sleeper-'+str(i) for i in range(5)],idle=dict(type='breathe',amp=.0035,speed=.9),touch=dict(type='pulse'),parts=[asleep('sleeper-'+str(i),x,z,ry,R.choice(['#cfc6b4','#c4bcae','#d3cbbd']),fixed=True) for i,(x,z,ry) in enumerate(SL)]+
    [dict(type='copies',maxBatchTriangles=14000,template=[ball((.3,.21,.22),(0,.2,0),'#c9c0b0',seg=8),ball((.1,.08,.08),(.33,.28,0),'#3a3338',seg=5)]+cr,instances=inst)])
ONE=(1.0,-12.95);TWO=(.42,-13.0);TWO2=(-.02,-13.3);NEST=(.45,-12.88)
s1=asleep('sheep-one',*ONE,2.95);s1['children'].append(group('collar',(.2,.36,.0),[path([(-.0,.1,-.12),(.03,-.03,-.12),(.05,-.1,0),(.03,-.03,.12),(-.0,.1,.12)],.03,.03,'#b8483f')]))
for n,q in(('sheep-one',s1),('sheep-two',asleep('sheep-two',*TWO,.25,wool='#bdb8b4',face='#4a4038'))):T[n]=dict(center=q['pos'],litWith='flock',idle=dict(type='breathe',amp=.0035,speed=.9),touch=dict(type='nod',amp=.03,dur=1.),parts=[q])
AC['open-one-eye']=dict(dur=1.4,targets=[mv('sheep-one-awake',None,None,(1,1,1)),mv('sheep-one-head',(.27,.4,.03),(.1,.15,-.1))]);C(180.3,'sheep-one','open-one-eye')
AC['down-again']=dict(dur=3.,targets=[mv('sheep-one-awake',None,None,(1,.08,1)),mv('sheep-one-head',(.27,.34,.03),(.2,.3,-.35))]);C(200.2,'sheep-one','down-again')
AC['budge-up']=dict(dur=3.4,targets=[mv('sheep-two',on(*TWO2,-.2),(0,.45,0))])
a=2.95;cx,cz=.27,.16;COLL=(ONE[0]+cx*math.cos(a)+cz*math.sin(a),g(*ONE)+.09,ONE[1]-cx*math.sin(a)+cz*math.cos(a)+.12)
gp=on(.2,-12.42,-.02);walk('give-bell',gp,2.2,2.6,3,extra=[mv('wing-other',None,(-1.4,0,-.2))]);AC['back-on']=dict(dur=1.6,targets=[mv('bell',COLL,(.1,0,.1))])
AC['sit-down']=dict(dur=3.4,hop=2,targets=[mv('kevin',on(*NEST,-.25),(0,.1,0)),mv('wing-other',None,(0,0,-.75))]);C(240.5,'kevin','nod-off');C(262.,'kevin','quite-off')
AC['nod-off']=dict(dur=6.,targets=[mv('lid-one',None,None,(1,.62,1)),mv('lid-other',None,None,(1,.62,1)),mv('head',(0,.95,.05),(.12,0,.1))])
AC['quite-off']=dict(dur=6.,targets=[mv('kevin',on(*NEST,-.25),(0,.05,-.2)),mv('lid-one',None,None,(1,1,1)),mv('lid-other',None,None,(1,1,1)),mv('head',(-.02,.93,.05),(.15,0,.3))])
mp=O['moon']['parts'];M0=(1.75,7.3,-26);rel=lambda q:dict(q,pos=[q['pos'][0]+1.75,q['pos'][1]-8.3,q['pos'][2]+26])
T['moon']=dict(center=list(M0),idle=dict(type='glow',amp=.05,speed=.45),touch=dict(type='pulse'),parts=[group('moon',M0,[rel(q) for q in mp])])
AC['come-round']=dict(dur=11.,targets=[mv('moon',(-1.6,8.7,-26))]);C(228.6,'moon','come-round');AC['other-side']=dict(dur=1.,targets=[mv('moon',(-3.2,9.2,20),(0,3.14,0))]);C(262.,'moon','other-side')
AC['breathe']=dict(dur=4.,targets=[dict(part=None,idleScale=2.4)])
T['bit-of-wool']=dict(center=list(on(*NEST,1.)),attachTo='kevin',attachPart='head',revealOnInvite=True,keepsake=True,touch=dict(type='pulse'),parts=[group('wool',(-.07,.3,.13),[ball((.036,.032,.036),(x,y,z),'#a89e88',seg=8) for x,y,z in((0,0,0),(.05,.01,0),(-.03,.03,.02),(.02,.04,-.02),(.01,-.01,.04))])])
# what was lit last night
H=O['house']['parts'];
for q in H:
    if q.get('name')=='front':q['scale']=[1,1,1]
W=O['window']['parts']
for q in W:
    if q.get('name')=='shutter-l':q['rot']=[0,-.22,0]
    if q.get('name')=='shutter-r':q['rot']=[0,.22,0]
scen=copy.deepcopy(N1['scenery'])
for q in scen:q.pop('with',None)
bush=scen[2]['parts'];scen[2]['parts']=[q for q in bush if not(q['pos'][2]<-1.2 and q['pos'][0]<-1)]
gr=scen[1]['parts'][0];gr['instances']=[q for q in gr['instances'] if all(math.hypot(q['pos'][0]-x,q['pos'][2]-z)>.35 for x,z in STONES)]
scenery=[scen[0],dict(parts=scen[1]['parts']),dict(parts=scen[2]['parts']),dict(parts=O['hill']['parts']),dict(parts=H+[q for q in W if q.get('name')!='shutter-l']),dict(parts=rest),dict(parts=O['lily-pad']['parts'])]
n=lambda p,k:[p+str(i) for i in range(k)]
PLAY={1:dict(type='touch'),5:dict(type='carry',pieces=[dict(part='crown',**{'from':[.3,.44]},big=1.25)]),6:dict(type='touch',do='open-door'),7:dict(type='each',parts=n('step-',len(STONES))),
 12:dict(type='carry',pieces=[dict(part='star',**{'from':[.8,.22]},big=1.3)]),13:dict(type='touch'),14:dict(type='each',parts=n('brick-',len(STONES2))),15:dict(type='each',parts=n('whorl-',6)),18:dict(type='touch',do='wider'),
 20:dict(type='each',parts=n('rim-',len(rim))),21:dict(type='each',parts=['frog-one','frog-two']),22:dict(type='touch'),23:dict(type='each',parts=n('lump-',len(lumps))),24:dict(type='each',parts=n('sleeper-',5)),
 31:dict(type='find',parts=['sheep-one'],size=.6,quiet=True),34:dict(type='touch'),35:dict(type='carry',pieces=[dict(part='bell',home=r3(COLL),rot=[.1,0,.1])]),37:dict(type='touch',do='budge-up'),39:dict(type='touch'),42:dict(type='paint',size=.62,dabs=6)}
K=lambda at,dur,pos,target,fov=52:dict(at=at,dur=dur,pos=r3(pos),target=r3(target),fov=fov)
up=lambda x,z,u:(x,g(x,z)+u,z)
CAM=[K(0,0,(-.12,1.7,-4.9),(-.12,1.42,-1),44),K(32.4,7,(-.5,1.95,-7.4),(-.5,1.45,-1),46),K(40.2,5.5,(-.1,6.6,-.3),(-.1,1.1,-6.1),58),
 K(52.4,7,(-.1,3.9,-1.6),(-.15,1.5,-6.4),54),K(65.6,6.5,(.1,3.7,-3.4),(.25,1.25,-7.2),52),K(77.8,6,up(-.6,-7.0,1.75),(-.58,NY-.05,-10.6),52),K(82.6,6,(NX-.22,NY+.62,nz+2.0),(NX-.1,NY+.05,nz),44),K(88.8,5,(-.32,NY+.95,nz+3.7),(-.16,NY+.1,nz+.3),46),
 K(97.2,6,up(.6,-6.3,2.1),(.42,g(GX,GZ)+.3,GZ),54),K(106.6,7,(-.95,g(PX,PZ)+2.2,-8.2),(-1.02,g(PX,PZ)+.0,-12.),50),K(118.2,7,(.45,4.9,-6.1),(.85,4.1,-14),57),K(132.6,7,(.4,5.7,-8.3),(.36,3.0,-12.9),56),
 K(182.4,7,(1.15,4.5,-10.2),(.6,3.1,-12.85),48),K(226.8,8,(.3,4.3,-8.6),(.05,4.75,-14),56),K(255.5,9,(-4.6,5.0,-12.3),(.2,2.8,-12.7),54),K(265.6,9,(-1.9,6.7,-17.2),(-.75,.9,-3.6),50),K(290.8,8,(-4.6,4.9,-12.6),(.3,3.0,-12.8),54),K(297.,8.5,(.45,4.45,-10.1),(.58,3.18,-12.9),46)]
if __name__=='__main__':out(dict(format='scene-format/1',sky='#15121c',fog=dict(color='#191522',near=22.,far=60.),light=dict(dir=[-.35,.8,.5],color='#e8c46a',ambient='#4a4152'),camera=dict(keyframes=CAM),things=T,actions=AC,cues=CU,waitsUntil=240,play=PLAY,scenery=scenery,keepsakes={}),os.path.join(HERE,'taking-the-bell-back.json'))
