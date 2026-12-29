#!/usr/bin/env python3
"""Puts the humming in "The night the fridge stopped". python3 tools/hum.py
Kevin's one note, and then the fridge's, which isn't quite the same one. It goes in with the voice, so it stops where the voice stops. Run it once, after make-story.py. MIT."""
import json,os,subprocess,numpy as np
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));FS=24000;I='the-fridge-stops';J=json.load(open(f'{H}/out/{I}.json'));L=J['lines']
at=lambda w:next(l for l in L if l['words'].startswith(w));rng=np.random.default_rng(2)
def get(p,ch=1):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac',str(ch),'-ar',str(FS),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype(float).reshape(-1,ch)
def put(x,p,br):subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(FS),'-ac',str(x.shape[1]),'-i','-','-b:a',br,p],input=x.astype('<f4').tobytes(),check=True)
v=get(f'{H}/out/{I}-voice.mp3')[:,0];n=len(v);t=np.arange(n)/FS
def env(pts):return np.interp(t,[p[0] for p in pts],[p[1] for p in pts])
slow=lambda f,s:np.convolve(rng.standard_normal(int(n/FS*f)+8),np.ones(s)/s,'same')
wob=lambda f,s:np.interp(t,np.arange(int(n/FS*f)+8)/f,slow(f,s))
# Kevin: a small round note, like somebody humming with their mouth shut. It isn't quite all there.
k0=at('And he hummed')['until']+.5;k1=at('Kevin stopped humming')['at']-.3
f=196*(1+.0035*np.sin(2*np.pi*4.6*t)+.006*wob(3,3));p=2*np.pi*np.cumsum(f)/FS
kev=(np.sin(p)+.42*np.sin(2*p)+.12*np.sin(3*p)+.05*np.sin(4*p))*(1+.16*wob(5,3))
breaths=np.ones(n);b=k0+7.
while b<k1:breaths*=1-.8*np.exp(-((t-b)/.2)**2);b+=7.2+rng.uniform(-.8,1.4)
kev*=breaths*env([(k0,0),(k0+1.4,1),(k1-1.2,1),(k1,0)])
# the fridge: lower down, with a buzz in it, and it means it
f0=at('And it joined in')['until']+.3;end=J['length'];g=np.ones(n)
p=2*np.pi*np.cumsum(93.2*(1+.0012*wob(1,2)))/FS
fr=.55*np.sin(p)+1.*np.sin(2*p+.3)+.34*np.sin(3*p+1)+.3*np.sin(4*p+.5)+.13*np.sin(6*p)+.07*np.sin(8*p+1)
fr*=1+.1*np.sin(2*np.pi*.7*t);fr*=env([(f0,0),(f0+.5,.35),(f0+.8,.15),(f0+3.6,1),(end-60,.85),(end-8,.55),(end-.5,0)])
hum=.0115*kev+.0105*fr
x=v+hum;print('voice',round(20*np.log10(np.sqrt((v[v!=0]**2).mean())),1),'hum',round(20*np.log10(np.sqrt((hum[int(200*FS):int(210*FS)]**2).mean())),1),'peak',round(abs(x).max(),3))
put(x[:,None],f'{H}/audio/{I}-voice.mp3','56k')
l=get(f'{H}/out/{I}-listen.mp3',2);m=min(len(l),n);l=l.copy();l[:m]+=hum[:m,None];put(l*min(1,.97/abs(l).max()),f'{H}/audio/{I}-listen.mp3','96k')
