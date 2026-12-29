#!/usr/bin/env python3
"""The place all the other places are in: one small island, with everybody on it. python3 app/world.py puts it into app/shell.html.
It's tall and thin, because phones are."""
import sys,os,re,json,math,random
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,H+'/scenes')
from parts import *
pi=math.pi;R=random.Random(12)
def mix(a,b,f):
    p=lambda h:[int(h[i:i+2],16) for i in(1,3,5)]
    return '#%02x%02x%02x'%tuple(round(x+(y-x)*f) for x,y in zip(p(a),p(b)))
def terrace(x,y,z,r,h,side,top,seg=30):
    """a round bit of land with a soft edge, and lumps round the bottom of it"""
    b=[lathe([(r*1.02,0),(r*1.0,h*.55),(r*.965,h*.88),(r*.9,h*.985),(r*.8,h)],(x,y,z),side,seg=seg),lathe([(r*.975,h*.84),(r*.915,h*.99),(r*.6,h*1.012),(.01,h*1.02)],(x,y+.012,z),top,seg=seg)]
    for i in range(int(r*7)):
        a=i/int(r*7)*2*pi+R.uniform(-.1,.1);q=R.uniform(.16,.34);b.append(ball((q*1.3,q,q),(x+math.sin(a)*r*1.0,y+R.uniform(.02,.12)*h,z+math.cos(a)*r*1.0),mix(side,'#2c2634',R.uniform(.05,.3)),seg=8))
    return b
def tuft(x,y,z,c='#6b8f5a'):return [cone(.002,.02,.13,(x+d,y+.05,z),c,seg=4,rot=(0,0,-d*6)) for d in(-.03,0,.03)]
def pine(x,y,z,s,c='#4c7a5c',snow=None):
    b=[cone(.03*s,.045*s,.2*s,(x,y+.08*s,z),'#6b4f3c',seg=6)]
    for k in range(3):b.append(cone(.008,(.3-.07*k)*s,.36*s,(x,y+(.3+.2*k)*s,z),mix(c,'#ffffff',.05*k),seg=8));snow and b.append(cone(.006,(.19-.045*k)*s,.22*s,(x,y+(.375+.2*k)*s,z),snow,seg=8))
    return b
def oak(x,y,z,s,c='#6f9a5c'):return [cone(.035*s,.06*s,.4*s,(x,y+.18*s,z),'#6b4f3c',seg=7)]+[ball((.2*s,.17*s,.19*s),(x+a*s,y+b*s,z+e*s),mix(c,'#3f6a4a',f),seg=9) for a,b,e,f in((0,.5,0,0),(-.16,.42,.05,.25),(.16,.43,.02,.15),(0,.44,.14,.1))]
def stairs(x0,y0,z0,x1,y1,z1,n,c,w=.3):return [box((w,.055,.34),(x0+(x1-x0)*i/(n-1),y0+(y1-y0)*i/(n-1),z0+(z1-z0)*i/(n-1)),mix(c,'#ffffff',.06*(i%2)),rot=(0,math.atan2(x1-x0,abs(z1-z0)+.6)*-.5,0)) for i in range(n)]
SAND,GRASS,WOODS,SNOW='#b39a72','#6d9a68','#557f56','#b9c2da'
A={}
# the sea, and the sand
A['coast']=[cone(6.4,6.6,.12,(0,-.12,0),'#2f5f7c',seg=44)]+terrace(0,-.06,.5,3.15,.42,'#8a7558',SAND,34)
for r,w in((3.42,.07),(3.85,.045),(4.5,.035)):
    A['coast'].append(path([(math.sin(a)*(r+.09*math.sin(a*7+r)),-.045,.5+math.cos(a)*(r+.09*math.sin(a*7+r))) for a in [i*2*pi/60 for i in range(61)]],w,.02,mix('#cfe0de','#2f5f7c',(r-3.42)*.55)))
A['coast']+=[q for x,z,s,l in((-2.55,1.0,1.,.25),(2.75,1.2,.9,-.2)) for q in [path([(x+l*(k/4)**2,.35+.95*s*k/4,z) for k in range(5)],.07,.07,'#7a6046')]+[path([(x+l,.35+.95*s,z),(x+l+math.cos(a)*.3,.42+.95*s,z+math.sin(a)*.3),(x+l+math.cos(a)*.52,.2+.95*s,z+math.sin(a)*.52)],.11,.02,'#5f8f5a') for a in [j*pi/3.5 for j in range(7)]]]
A['coast']+=[ball((.05,.03,.045),(math.sin(a)*2.95,.37,.5+math.cos(a)*2.95),R.choice(['#e0cfb0','#d9a59a']),seg=6) for a in(-.9,-.25,.3,.75,1.2)]
# the green bit
A['kevin']=terrace(.25,.3,-.15,2.6,1.75,'#7d6a52',GRASS)+stairs(.75,.42,2.46,1.05,2.0,2.2,8,'#c0a881')
A['kevin']+=[q for x,z in((-1.6,1.1),(-.7,1.75),(2.2,.75),(1.0,2.05),(-1.95,.6),(.3,2.1),(1.75,1.5)) for q in tuft(x,2.08,z)]+[ball(.035,(x,2.12,z),c,seg=6) for x,z,c in((-1.2,1.55,'#d98aa8'),(-1.05,1.7,'#e8c46a'),(.55,2.0,'#d98aa8'),(2.1,1.05,'#e8c46a'))]
A['kevin']+=[path([(1.05,2.08,2.1),(.9,2.085,1.75),(.35,2.09,1.6),(-.2,2.09,1.6)],.17,.03,'#c0a881')]
# the woods
A['woods']=terrace(-.55,1.98,-.95,1.98,1.6,'#6b5b4a',WOODS)+stairs(-.55,2.12,1.02,-.25,3.62,.72,8,'#a08a66')
A['woods']+=[q for x,z,s in((-2.1,-.6,1.15),(-1.85,-1.1,1.4),(.65,-.15,1.),(.95,-.55,1.2),(-2.2,-1.5,1.3)) for q in oak(x,3.58,z,s,R.choice(['#6f9a5c','#7fa65f','#5f8a54']))]+[q for x,z,s in((-1.5,-1.7,1.6),(1.05,-1.2,1.35)) for q in pine(x,3.58,z,s)]
A['woods']+=[q for x,z,s in((-.1,.72,1),(-.95,.78,.8),(-1.95,.15,.9)) for q in [cone(.018*s,.025*s,.09*s,(x,3.63,z),'#ddd2bb',seg=7),lathe([(.07*s,0),(.055*s,.035*s),(.01,.06*s)],(x,3.66,z),'#b5563f',seg=9)]]+[path([(-.25,3.61,.68),(-.15,3.62,.4),(.15,3.62,.15),(.42,3.62,-.05)],.14,.025,'#a08a66')]
# the snow
A['snow']=terrace(.45,3.5,-1.65,1.5,1.85,'#8f97b0',SNOW)+stairs(.45,3.66,-.12,.75,5.38,-.42,9,'#a3abc4')
A['snow']+=[q for x,z,s in((-.55,-1.4,1.15),(-.3,-1.95,1.5),(1.55,-1.25,1.05),(1.5,-1.85,1.4),(.6,-2.4,1.5)) for q in pine(x,5.36,z,s,'#47705c','#c9d0e4')]+[ball((.35,.13,.25),(x,5.36,z),'#c9d0e4',seg=10) for x,z in((-.1,-.75),(1.35,-.85))]
# up
SP=[(.55-.52*math.sin(i*.62)*(.4+i*.07)-.055*i,5.62+.34*i,-1.55+.05*i) for i in range(9)]
A['stars']=[lathe([(.02,-.09),(.13,-.04),(.2,.03),(.19,.06),(.01,.07)],p,mix('#c9b487','#8f7fb0',i/9),seg=10,emissive=.12) for i,p in enumerate(SP)]
A['stars']+=[ball(s,(x,y,z),c,seg=7,emissive=.8) for x,y,z,s,c in [(R.uniform(-2.7,2.7),R.uniform(6.6,10.4),R.uniform(-3.4,-1.8),R.uniform(.022,.05),R.choice(['#e8dcb0','#c9d4f0','#efc9b0'])) for _ in range(46)]]
# ---------- everybody's own little place. Each one's round (0,0,0), about as big as your thumb
G='#e8a640'
def star_(r,c):return [ball((r*1.75,r*1.75,.01),(0,0,-r*.6),mix(c,'#1b1626',.7),seg=20,emissive=.5),ball((r*1.38,r*1.38,.012),(0,0,-r*.5),mix(c,'#1b1626',.5),seg=20,emissive=.5)]+[ball((r*.06,r*(.2 if i%2 else .12),r*.05),(math.sin(i*pi/7)*r*1.5,math.cos(i*pi/7)*r*1.5,-r*.2),mix(c,'#fff3d8',.3),seg=6,rot=(0,0,-i*pi/7),emissive=.6) for i in range(14)]+[ball(r,(0,0,0),c,seg=16,emissive=.55)]+[ball((r*.08,r*.09,r*.05),(s*r*.36,.02,r*.93),INK,seg=7) for s in(-1,1)]
def roof(w,d,h,y,c):return [box((math.hypot(w*.6,h)*1.06,.045,d*1.16),(s*w*.3,y+h/2,0),c,rot=(0,0,-s*math.atan2(h,w*.6))) for s in(-1,1)]
wn=lambda x,y,z,s=.1:[box((s,s,.015),(x,y,z),'#ffcf72',emissive=.85)]
P={}
P['kevin-counts-sheep']=[box((.5,.4,.42),(0,.2,0),'#8f7a86'),*roof(.52,.42,.3,.4,'#7a4650'),box((.08,.24,.09),(.15,.66,-.05),'#8a6a5c'),*wn(-.1,.24,.215,.15),box((.12,.22,.02),(.14,.12,.215),'#5f8f7d')]+[q for x in(-.55,-.42,.42,.55) for q in [box((.022,.16,.022),(x,.08,.32),'#b89a72')]]+[box((.17,.018,.015),(s*.485,y,.32),'#b89a72') for s in(-1,1) for y in(.06,.12)]+[ball((.075,.055,.05),(-.3,.075,.44),'#dcd3c0',seg=8),ball((.03,.026,.024),(-.215,.1,.44),'#3a3338',seg=7)]
P['taking-the-bell-back']=[box((.05,.34,.05),(s*.17,.17,0),'#8f6f4c') for s in(-1,1)]+[box((.3,.03,.02),(0,y,.0),'#b89a72') for y in(.08,.18,.26)]+[box((.03,.3,.02),(0,.16,.015),'#b89a72',rot=(0,0,.7))]+[ball((.075,.05,.06),(s*(.27+.12*k),.04+.06*j,0),R.choice(['#9b95a0','#8b8791','#aaa39f']),seg=7) for s in(-1,1) for k in range(3) for j in range(2)]+[path([(.17,.38,0),(.17,.44,0)],.012,.012,'#a8524f'),cone(.02,.05,.075,(.17,.4,.05),'#e8c46a',seg=10,emissive=.4)]
P['work-in-the-morning']=[lathe([(.26,0),(.2,.1),(.18,.45),(.2,.62),(.1,.8)],(0,0,0),'#8a6f55',seg=14),ball((.1,.1,.03),(0,.4,.175),'#ffcf72',seg=14,emissive=.85),path([(math.cos(a)*.11,.4+math.sin(a)*.11,.19) for a in [i*pi/8 for i in range(17)]],.025,.025,'#6b523c'),box((.1,.17,.02),(0,.12,.215),'#b5563f')]+[ball((r,r*.8,r*.9),(x,y,z),mix('#7fa65f','#4f7d4c',f),seg=10) for x,y,z,r,f in((0,.95,0,.27,0),(-.22,.82,.05,.2,.3),(.23,.83,.03,.21,.2),(0,.84,.16,.18,.1))]
P['counting-the-ropes']=[box((.56,.035,.5),(0,.2,.02),'#a5825b')]+[cone(.05,.05,.52,(s*.17,.13,.02),'#6d5a4a',seg=8,rot=(pi/2,0,0)) for s in(-1,1)]+[cone(.02,.025,.24,(s*.2,.06,z),'#7c5f44',seg=6) for s in(-1,1) for z in(-.16,.2)]+[box((.38,.26,.3),(0,.34,-.04),'#b8705a'),*roof(.4,.32,.3,.46,'#b79a62'),*wn(-.08,.35,.117,.1),box((.09,.17,.015),(.09,.3,.115),'#5f7f9a')]+[cone(.025,.03,.26,(-.5,.1,.32),'#8a6a4a',seg=7),path([(-.5,.2,.32),(-.4,.13,.27),(-.29,.2,.22)],.022,.022,'#d9c08a')]
P['the-only-star']=[dict(q,pos=[q['pos'][0],q['pos'][1]+.34,q['pos'][2]]) for q in star_(.26,G)]
P['a-plate-left-out']=[box((.46,.36,.4),(0,.2,0),'#8f4f42'),*roof(.5,.42,.3,.38,'#c9d0e4'),*wn(-.1,.24,.205,.13),box((.11,.22,.02),(.12,.13,.205),'#4f7f9a'),ball(.03,(.02,.31,.22),'#ffd98a',seg=8,emissive=.95),box((.3,.03,.12),(.05,.015,.26),'#b08a5f'),ball((.4,.05,.32),(0,.0,.02),'#c9d0e4',seg=12)]
P['the-fox-who-carried-the-dark']=[ball((.42,.2,.36),(0,-.02,0),'#5f7d54',seg=14),path([(.26,.1,.3),(.14,.16,.18),(.02,.185,.05)],.09,.02,'#a08a62'),ball((.14,.06,.065),(0,.23,0),'#c9703a',seg=11),ball((.058,.05,.055),(.13,.245,.02),'#c9703a',seg=10),cone(.006,.03,.07,(.195,.235,.03),'#c9703a',seg=7,rot=(0,0,-1.6)),cone(.004,.022,.06,(.115,.31,.045),'#b05f33',seg=5),cone(.004,.022,.06,(.115,.31,-.005),'#b05f33',seg=5),ball((.07,.035,.035),(-.13,.215,.05),'#b05f33',seg=8),ball(.032,(-.08,.215,.085),'#e8dcc4',seg=7)]
P['one-window-on']=[box((.5,.36,.36),(0,.2,0),'#a08a70'),*roof(.54,.38,.28,.38,'#7a4650'),box((.08,.26,.09),(.15,.64,-.05),'#8f5f55'),box((.2,.17,.02),(0,.22,.185),'#f0b45e',emissive=.8),box((.018,.17,.03),(0,.22,.19),'#7d5a43'),box((.2,.016,.03),(0,.23,.19),'#7d5a43'),*[box((.06,.18,.02),(q*.14,.22,.187),'#5f8272') for q in(-1,1)]]
P['the-bath-that-went-to-sea']=[path([(.3,h,-.17),(-.08,h,-.17),(-.28,h,-.1),(-.4,h,0),(-.28,h,.1),(-.08,h,.17),(.3,h,.17),(.3,h,-.17)],.05,.07,c) for h,c in((.09,'#8c6a4a'),(.155,'#9a7653'),(.22,'#b08d65'))]+[ball((.32,.02,.15),(-.02,.2,0),'#6fa6b8',seg=14),ball((.085,.085,.08),(.17,.31,0),'#c08a66',seg=12),ball((.09,.06,.085),(.17,.35,-.01),'#4a332c',seg=10),ball(.03,(.18,.42,-.01),'#4a332c',seg=7),ball((.07,.03,.035),(-.17,.23,0),'#c2553f',seg=9),box((.04,.1,.008),(-.16,.3,0),'#efe6d2')]
P['the-light-who-looked-for-the-edge']=[dict(q,pos=[q['pos'][0],q['pos'][1]+.1,q['pos'][2]]) for q in star_(.17,G)]+[path([(math.cos(a)*.42,.1+math.sin(a)*.1,math.sin(a)*.3) for a in [k*2*pi/30 for k in range(31)]],.02,.014,'#a98bb8',emissive=.4),ball(.045,(.4,.12,.08),'#d8ccb0',seg=9,emissive=.4)]
P['the-stone-in-the-wood']=[ball((.3,.14,.22),(0,.07,0),'#8f8c96',seg=14),ball((.24,.05,.17),(-.01,.175,0),'#9b98a2',seg=13)]+[ball((.06,.025,.05),(x,.215,z),c,seg=7) for x,z,c in((-.13,.03,'#6f9a4c'),(-.05,-.04,'#7dab55'),(-.17,-.05,'#5f8a48'),(-.07,.07,'#6f9a4c'))]+[cone(.02,.026,.11,(.3,.05,.16),'#e6dcc6',seg=7),ball((.06,.035,.06),(.3,.115,.16),'#c2553f',seg=9)]
P['the-bear-looks-out']=[ball((.36,.17,.28),(0,.06,0),'#aeb6d2',seg=15),ball((.12,.11,.11),(.03,.27,.02),'#8a5f42',seg=13),ball((.06,.048,.05),(.02,.245,.12),'#c79f78',seg=9),ball((.025,.02,.018),(.02,.26,.165),INK,seg=7)]+[ball((.042,.042,.022),(.03+q*.085,.36,.0),'#74503a',seg=8) for q in(-1,1)]+[ball(.012,(.03+q*.045,.295,.118),INK,seg=5) for q in(-1,1)]+[ball((.06,.03,.045),(x,.2,.1),'#c9cfe4',seg=7) for x in(-.12,.15)]
P['the-fridge-stops']=[box((.34,.56,.26),(0,.32,0),'#9fc0ae'),ball((.17,.05,.13),(0,.6,0),'#9fc0ae',seg=12),box((.31,.35,.02),(0,.22,.14),'#aecbba'),box((.31,.15,.02),(0,.49,.14),'#aecbba'),box((.018,.1,.02),(-.11,.34,.16),'#d9d2bd'),ball((.03,.03,.01),(.07,.47,.155),'#f0dca0',seg=9,emissive=.7),box((.045,.05,.01),(-.02,.27,.155),'#d98aa8'),ball(.012,(.11,.53,.155),'#f0cd84',seg=6,emissive=.9)]+[path([(s*(.27+.05*k)+0,.42+math.sin(a)*.0,0),(s*(.27+.05*k),.44,0)],.001,.001,'#cfe6d8') for s in(-1,1) for k in(0,) for a in(0,)][:0]+[path([(s*(.12+math.cos(a)*r),.42+math.sin(a)*r,.05) for a in [-.7+j*.35 for j in range(5)]],.014,.01,'#cfe6d8',emissive=.6) for s in(-1,1) for r in(.13,.19)]
# where they go. Any story without a place of its own gets a lantern, in the next space along its road
AT={'kevin':[(1.55,2.07,1.0),(-.72,2.08,1.5),(-1.62,2.07,.98),(2.15,2.05,.2)],'woods':[(.62,3.6,.3),(-.55,3.62,.15),(-1.95,3.6,-.25),(-1.25,3.6,.12)],'coast':[(-1.55,-.02,3.32),(1.95,-.02,3.15),(-2.9,.0,2.1),(.2,-.02,3.65)],'snow':[(.72,5.38,-.95),(-.3,5.38,-1.05),(1.35,5.38,-1.5)],'stars':[(SP[-1][0]+.02,SP[-1][1]+.12,SP[-1][2]+.1),(2.0,9.75,-1.4),(-1.3,9.4,-1.5)]}
W=dict(areas=A,places=P,at=AT,middle=[0,4.35,-.2],wide=3.55,tall=6.4,pitch=.3)
r=lambda o:[r(q) for q in o] if isinstance(o,(list,tuple)) else {k:r(v) for k,v in o.items()} if isinstance(o,dict) else round(o,3) if isinstance(o,float) else o
p=H+'/app/shell.html';s=open(p).read();tag='<script type="application/json" id="baurbug-world">';new=tag+json.dumps(r(W),separators=(',',':'))+'</script>\n'
s=re.sub(re.escape(tag)+r'.*?</script>\n',lambda m:new,s,flags=re.S) if tag in s else s.replace('<script type="application/json" id="baurbug-stories">',new+'<script type="application/json" id="baurbug-stories">',1)
open(p,'w').write(s);print(len(new))
