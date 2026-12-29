"""Little helpers for building places out of Neon's eight shapes. What they turn into is described in SCENES.md. MIT."""
import math,json
def box(size,pos,color,rot=None,**k):return dict(type='box',size=list(size),pos=list(pos),color=color,**({'rot':list(rot)} if rot else {}),**k)
def ball(size,pos,color,seg=12,rot=None,**k):return dict(type='ball',size=list(size) if hasattr(size,'__len__') else [size]*3,seg=seg,pos=list(pos),color=color,**({'rot':list(rot)} if rot else {}),**k)
def cone(top,bot,h,pos,color,seg=10,rot=None,**k):return dict(type='cone',rTop=top,rBot=bot,h=h,seg=seg,pos=list(pos),color=color,**({'rot':list(rot)} if rot else {}),**k)
def lathe(points,pos,color,seg=16,rot=None,**k):return dict(type='lathe',points=[list(p) for p in points],seg=seg,pos=list(pos),color=color,**({'rot':list(rot)} if rot else {}),**k)
def path(points,w,h,color,**k):return dict(type='path',points=[list(p) for p in points],width=w,height=h,color=color,**k)
def group(name,pos,children,rot=(0,0,0),scale=(1,1,1)):return dict(type='group',name=name,pos=list(pos),rot=list(rot),scale=list(scale),children=children)
def height(hills,x,z):                       # the same sum the engine does, so things can be stood on the ground
    y=0
    for m in hills:
        d2=(x-m['x'])**2+(z-m['z'])**2;r2=m['r']**2
        if d2<r2*2.2:y+=m['h']*math.exp(-d2/(r2*.52))
    return y
def crown(r=.17,h=.15,color='#d9447f',points=5):
    out=[cone(r*1.02,r*.94,h*.5,(0,h*.25,0),color,seg=15)]
    for i in range(points):
        a=i/points*2*math.pi+.3;out.append(cone(.004,r*.5,h*.8,(math.sin(a)*r*.93,h*.78,math.cos(a)*r*.93),color,seg=4,rot=(0,a,0),scale=[1,1,.3]))
    return out
SKIN,SKIN2,GREEN,GREEN2,BONE,INK='#e3a9b0','#cf8b97','#3f9a68','#2f7d54','#ded6c0','#17151d'
def kevin():
    """Kevin, facing +z, standing with his feet at 0. About 1.36 tall with his hat off."""
    body=[lathe([(.01,0),(.17,.03),(.275,.13),(.315,.27),(.29,.42),(.215,.55),(.135,.63),(.01,.65)],(0,.17,0),SKIN,seg=20),
          path([(0,.27,.268),(0,.38,.312),(0,.5,.305),(0,.62,.246)],.018,.02,SKIN2)]
    for s in(-1,1):
        body+=[cone(.095,.05,.2,(s*.13,.13,0),SKIN,seg=10),ball((.05,.045,.06),(s*.13-.035,.035,.02),BONE,seg=9),ball((.05,.045,.06),(s*.13+.035,.035,.02),BONE,seg=9)]
    for i,(x,y) in enumerate(((-.14,.42),(.12,.36),(-.1,.56),(.17,.52),(-.19,.3),(.07,.68),(.2,.4),(-.06,.33))):
        prof=((0,.01),(.03,.17),(.13,.275),(.27,.315),(.42,.29),(.55,.215),(.63,.135));h=y-.17
        r=next(a[1]+(b[1]-a[1])*(h-a[0])/(b[0]-a[0]) for a,b in zip(prof,prof[1:]) if h<=b[0]);body.append(ball(.011,(x,y,math.sqrt(max(0,r*r-x*x))-.003),SKIN2,seg=5))
    head=[ball((.225,.215,.27),(0,0,0),GREEN,seg=20),                                                   # the front of him
          ball((.232,.222,.2),(0,-.004,-.075),GREEN2,seg=18),                                              # the scaly bit
          cone(.045,.17,.2,(0,.03,.27),GREEN,seg=16,rot=(1.571,0,0)),cone(.03,.14,.17,(0,-.075,.235),GREEN,seg=14,rot=(1.72,0,0)),
          ball((.115,.02,.12),(0,-.032,.255),'#4a2430',seg=12),
          cone(.004,.1,.26,(0,.16,-.27),GREEN2,seg=4,rot=(-.75,0,0)),cone(.004,.085,.2,(0,.02,-.32),GREEN2,seg=4,rot=(-1.9,0,0))]
    for row in range(3):
        for i in range(7):
            a=(i-3+(row%2)*.5)*.33;ph=-.35+row*.0;z=-.1-row*.055;rr=.236*math.sqrt(max(0,1-((z+.075)/.2)**2))
            if rr>.05:head.append(ball((.034,.034,.012),(math.sin(a)*rr*.98,math.cos(a)*rr*.93-.004,z),'#28694a',seg=7,rot=(-.5,0,-a)))
    for s in(-1,1):
        head+=[ball((.05,.098,.098),(s*.205,.055,.09),'#e4dfcd',seg=16,rot=(0,s*-.42,0)),ball((.024,.052,.052),(s*.246,.055,.118),INK,seg=12,rot=(0,s*-.42,0)),ball((.01,.013,.013),(s*.262,.077,.137),'#e4dfcd',seg=6)]
    lids=[group('lid-'+n,(s*.205,.055,.09),[ball((.092,.118,.118),(0,0,0),GREEN,seg=14,rot=(0,s*-.42,0))],scale=(.02,.02,.02)) for s,n in((-1,'one'),(1,'other'))]
    wing=lambda s:[cone(.05,.075,.26,(s*.1,-.02,0),SKIN,seg=10,rot=(0,0,s*-1.25)),ball((.055,.055,.055),(s*.225,.02,0),SKIN,seg=9)]
    return [group('kevin',(0,0,0),body+[group('wing-one',(-.23,.62,0),wing(-1),rot=(0,0,.75)),group('wing-other',(.23,.62,0),wing(1),rot=(0,0,-.75)),group('head',(0,.98,.03),head+lids)])]
def sheep(name,wool='#cfc6b4',face='#3a3338',flip=1):
    """A sheep, facing +x, with its feet at 0. About .62 tall."""
    b=[ball((.27,.2,.19),(0,.33,0),wool,seg=12)]
    for x,y,z,r in((-.17,.38,.08,.12),(.02,.45,.1,.12),(.17,.4,.07,.11),(-.1,.45,-.07,.12),(.1,.44,-.08,.12),(-.24,.33,-.04,.1),(-.05,.3,.15,.12),(.14,.3,.13,.11),(-.18,.27,.1,.1),(.05,.3,-.15,.12),(-.16,.29,-.13,.11)):b.append(ball((r,r*.92,r),(x,y,z),wool,seg=8))
    legs=group(name+'-legs',(0,.2,0),[cone(.025,.02,.2,(x,-.1,z),face,seg=6) for x in(-.13,.13) for z in(-.08,.08)])
    head=group(name+'-head',(.27,.44,0),[ball((.12,.085,.075),(.07,0,0),face,seg=10,rot=(0,0,-.35)),ball((.075,.06,.08),(-.01,.07,0),wool,seg=8),
        ball((.05,.018,.026),(0,.03,.095),face,seg=7,rot=(.4,0,0)),ball((.05,.018,.026),(0,.03,-.095),face,seg=7,rot=(-.4,0,0)),
        group(name+'-awake',(0,0,0),[ball(.016,(.1,.035,.062),'#ddd5c2',seg=6),ball(.016,(.1,.035,-.062),'#ddd5c2',seg=6)])])
    return [group(name,(0,0,0),b+[legs,head])]
TIN,TIN2='#8d9a9c','#6f7c80'
def lantern(name,pos,rot=(0,0,0),scale=1.):
    """The tin lantern. Not lit. Its bottom's at pos, and it's about .5 tall with the handle up."""
    q=[cone(.12,.14,.05,(0,.025,0),TIN,seg=14),cone(.11,.11,.03,(0,.31,0),TIN,seg=14),lathe([(.13,0),(.1,.05),(.05,.09),(.045,.12),(.055,.125),(.01,.14)],(0,.32,0),TIN,seg=14),cone(.03,.035,.1,(0,.1,0),'#d9cfb4',seg=8),box((.006,.03,.006),(0,.16,0),'#3a3338')]
    q+=[cone(.008,.008,.25,(math.cos(a)*.105,.18,math.sin(a)*.105),TIN2,seg=5) for a in [i*math.pi/3 for i in range(6)]]
    q+=[path([(math.cos(a)*.13,.32+math.sin(a)*.2,0) for a in [math.pi*i/9 for i in range(10)]],.012,.012,TIN2)]
    return group(name,pos,q,rot=rot,scale=(scale,)*3)
def firs(R,xs,zs,n,skip=1.5,lo=6,hi=11,round_=.5):
    """Some trees, a good way back."""
    o=[]
    for i in range(n):
        x,z,h=R.uniform(*xs),R.uniform(*zs),R.uniform(lo,hi)
        if abs(x)<skip:x+=2*skip*(1 if x>0 else -1)
        o.append(cone(.12,.3,h*.7,(x,h*.35-.1,z),R.choice(['#3f3a44','#46404a','#393641']),seg=7));c=R.choice(['#3e5347','#465b49','#394c44'])
        if R.random()<round_:o.append(ball((h*.17,h*.16,h*.15),(x,h*.8,z),c,seg=9))
        else:o+=[cone(.02,h*.17-j*.25,h*.3,(x,h*(.45+.19*j),z),c,seg=8) for j in range(3)]
    return o
def sky_stars(R,xs,ys,zs,n,size=.05,lo=.5,hi=1.4):
    return dict(type='copies',maxBatchTriangles=9000,template=[ball(size,(0,0,0),'#cbbd98',seg=5,emissive=.75)],instances=[dict(pos=[round(R.uniform(*xs),2),round(R.uniform(*ys),2),round(R.uniform(*zs),2)],scale=[q:=round(R.uniform(lo,hi),2),q,q]) for _ in range(n)])
class Story:
    """The bits every place needs: when the lines are, and somewhere to put things."""
    def __init__(s,id,here):
        s.id,s.here=id,here;s.J=json.load(open(f'{here}/../audio/{id}.json'));s.L=s.J['lines'];s.T={};s.A={};s.CU=[]
    def ln(s,w,k=0):
        q=[l for l in s.L if l['words'].startswith(w)]
        if len(q)<=k:raise SystemExit(f'no line starts "{w}"')
        return q[k]
    def at(s,w,d=0,k=0):return round(s.ln(w,k)['at']+d,2)
    def end(s,w,d=0,k=0):return round(s.ln(w,k)['until']+d,2)
    def no(s,w,k=0):return s.ln(w,k)['n']
    def C(s,t,thing,do):s.CU.append(dict(at=round(t,2),thing=thing,do=do))
    def save(s,cam,play,scenery,waits,sky='#15121c',fog=('#191522',20.,52.),light=((.3,.7,.65),'#e8c46a','#4a4152')):
        out(dict(format='scene-format/1',sky=sky,fog=dict(color=fog[0],near=fog[1],far=fog[2]),light=dict(dir=list(light[0]),color=light[1],ambient=light[2]),camera=dict(keyframes=sorted(cam,key=lambda c:c['at'])),things=s.T,actions=s.A,cues=sorted(s.CU,key=lambda c:c['at']),waitsUntil=waits,play={str(k):v for k,v in play.items()},scenery=scenery,keepsakes={}),f'{s.here}/{s.id}.json')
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
pi=math.pi
def r3(v):return [round(q,3) for q in v]
def mv(part,pos=None,rot=None,scale=None):return dict(part=part,**({'pos':r3(pos)} if pos else {}),**({'rot':r3(rot)} if rot else {}),**({'scale':r3([scale]*3 if not hasattr(scale,'__len__') else scale)} if scale is not None else {}))
def K(t,dur,pos,target,fov=46):return dict(at=round(t,2),dur=dur,pos=r3(pos),target=r3(target),fov=fov)
FU,FU2,CR,DK='#c9703a','#b05f33','#e8dcc4','#4a332c';TINY=(.02,.02,.02)
def fox():
    """A fox, facing +x, stood with his feet at 0. About .8 tall to the ears."""
    hd_=[ball((.15,.13,.14),(0,0,0),FU,seg=16),cone(.02,.1,.2,(.17,-.035,0),FU,seg=12,rot=(0,0,-1.62)),ball((.1,.05,.09),(.1,-.075,0),CR,seg=11),ball((.028,.026,.028),(.272,-.028,0),INK,seg=8),ball((.09,.075,.05),(.0,-.045,.105),CR,seg=9),ball((.09,.075,.05),(.0,-.045,-.105),CR,seg=9)]
    for s in(-1,1):hd_+=[cone(.006,.065,.19,(-.045,.165,s*.085),FU2,seg=5,rot=(s*.18,0,.12)),cone(.004,.04,.12,(-.02,.155,s*.09),DK,seg=5,rot=(s*.18,0,.12))]
    hd_+=[group('awake',(0,0,0),[ball((.02,.026,.018),(.112,.03,s*.088),INK,seg=8) for s in(-1,1)]+[ball(.006,(.124,.042,s*.098),'#f2ead8',seg=5) for s in(-1,1)]),group('asleep',(0,0,0),[path([(.085,.03,s*.108),(.108,.018,s*.103),(.134,.024,s*.088)],.011,.009,DK) for s in(-1,1)],scale=TINY)]
    tail_=[ball((.075+.05*math.sin(min(1,i/6)*pi*.72),)*3,(-.085*i,.012*i*i*.25,0),mix(FU,FU2,i/8) if i<6 else CR,seg=10) for i in range(7)]+[ball(.075,(-.6,.6*.25-.04,0),CR,seg=9),ball(.045,(-.665,.17-.04,0),CR,seg=8)]
    leg=lambda n,x,z:group(n,(x,.3,z),[cone(.045,.03,.3,(0,-.15,0),FU2 if x<0 else FU,seg=8),cone(.032,.03,.12,(0,-.25,0),DK,seg=8),ball((.045,.025,.035),(.02,-.3,0),DK,seg=8)])
    return [group('body',(0,.42,0),[ball((.33,.155,.15),(0,0,0),FU,seg=18),ball((.17,.165,.155),(.2,.02,0),FU,seg=14),ball((.1,.12,.11),(.3,-.02,0),CR,seg=11),ball((.17,.15,.155),(-.2,.0,0),FU2,seg=13)]),group('head',(.38,.62,0),hd_),group('tail',(-.34,.46,0),tail_,rot=(0,0,.35)),leg('la',.22,.08),leg('lb',.24,-.08),leg('lc',-.2,.08),leg('ld',-.22,-.08)]
# and what he can do: stand, sit, and lie down
STAND=[mv('body',(0,.42,0),(0,0,0)),mv('tail',(-.34,.46,0),(0,0,.35)),mv('la',(.22,.3,.08),(0,0,0),1),mv('lb',(.24,.3,-.08),(0,0,0),1),mv('lc',(-.2,.3,.08),(0,0,0),1),mv('ld',(-.22,.3,-.08),(0,0,0),1)]
HU=lambda x=0,y=0,z=0:mv('head',(.38,.62,0),(x,y,z))
SITP=[mv('body',(-.03,.36,0),(0,0,.75)),mv('tail',(-.3,.12,0),(0,.9,.1)),mv('la',(.16,.3,.08),(0,0,0),1),mv('lb',(.18,.3,-.08),(0,0,0),1),mv('lc',(-.12,.12,.13),(0,0,1.2),(.9,.8,1)),mv('ld',(-.12,.12,-.13),(0,0,1.2),(.9,.8,1))]
HS=lambda x=0,y=0,z=0:mv('head',(.24,.74,0),(x,y,z))
LIE=[mv('body',(0,.17,0),(0,0,0),(1.08,.95,1.1)),mv('la',(.36,.09,.1),(0,-.1,1.45),(1,.9,1)),mv('lb',(.38,.09,-.06),(0,.1,1.45),(1,.9,1)),mv('lc',(-.18,.1,.16),(0,0,1.3),(1,.7,1)),mv('ld',(-.2,.1,-.14),(0,0,1.3),(1,.7,1)),mv('tail',(-.34,.12,.12),(0,2.62,.02))]
HD=lambda x=0,y=0,z=0:mv('head',(.45,.2,.03),(x,y,z))
SH=[mv('awake',None,None,TINY),mv('asleep',None,None,1)];OP=[mv('awake',None,None,1),mv('asleep',None,None,TINY)]
def star_field(n,seed,box_,size=(.6,1.4),color='#cbbd98'):
    return dict(type='copies',maxBatchTriangles=15000,template=[ball(.035,(0,0,0),color,seg=5,emissive=.75)],instances=None)
def out(scene,to):json.dump(scene,open(to,'w'),indent=1);print(to,len(json.dumps(scene)))
