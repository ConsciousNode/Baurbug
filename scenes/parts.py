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
def star_field(n,seed,box_,size=(.6,1.4),color='#cbbd98'):
    return dict(type='copies',maxBatchTriangles=15000,template=[ball(.035,(0,0,0),color,seg=5,emissive=.75)],instances=None)
def out(scene,to):json.dump(scene,open(to,'w'),indent=1);print(to,len(json.dumps(scene)))
