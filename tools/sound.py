"""The sound half of make-story.py: the voice, where its sentences land, and the music. MIT."""
import os,sys,glob,hashlib,subprocess
import numpy as np
FS=24000
def kokoro(voice,folder):
    keep=os.path.join(folder,'said-already');os.makedirs(keep,exist_ok=True);K=[None]
    def get(k,s,sp):
        p=os.path.join(keep,hashlib.md5(f'{voice}{s}{sp:.3f}'.encode()).hexdigest()+'.npy')   # so mending one line only says one line again
        if os.path.exists(p):return np.load(p)
        if K[0] is None:
            m,v=(os.path.join(folder,f) for f in('kokoro-v1.0.onnx','voices-v1.0.bin'))
            if not(os.path.exists(m) and os.path.exists(v)):sys.exit(f"The voices aren't in {folder} yet. MAKE-A-STORY.md says where to get them.")
            from kokoro_onnx import Kokoro
            K[0]=Kokoro(m,v)
        x=np.trim_zeros(np.asarray(K[0].create(s,voice=voice,speed=sp,lang='en-gb' if voice[0]=='b' else 'en-us')[0],float));np.save(p,x);return x
    return get
def recordings(folder,n):
    F=[]
    for k in range(1,n+1):
        g=glob.glob(os.path.join(folder,f'{k:03d}.*'))
        if not g:sys.exit(f"There's no recording for line {k}. I was looking for {k:03d}.wav (or .mp3, .m4a, .ogg) in {folder}")
        F.append(g[0])
    def get(k,s,sp):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F[k],'-ac','1','-ar',str(FS),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype(float)
        w=int(FS*.02);e=np.sqrt(np.convolve(x*x,np.ones(w)/w,'same'));on=np.where(e>max(e.max()*.03,1e-4))[0]      # trim the quiet off both ends
        if not len(on):sys.exit(f'{F[k]} sounds empty')
        return x[max(0,on[0]-int(.05*FS)):on[-1]+int(.12*FS)]
    return get
def tune(x,end,wide):
    """Computer voices fall off the end of every sentence. This keeps the voice's own melody, but chooses where the line lands (in semitones from its middle)."""
    import parselmouth;from parselmouth.praat import call
    S=parselmouth.Sound(x,FS);m=call(S,'To Manipulation',.01,55,280);T=call(m,'Extract pitch tier');n=call(T,'Get number of points')
    if n<8:return x
    t=np.array([call(T,'Get time from index',i+1) for i in range(n)]);f=np.array([call(T,'Get value at index',i+1) for i in range(n)])
    md=np.median(f);s=12*np.log2(f/md);q=max(5,n//10);low=np.median(s[-q:]);K0=-1.5
    c=1. if low>=min(end,K0) else np.clip((min(end,K0)-K0)/(low-K0),0,1)
    r=np.where(s<K0,K0+(s-K0)*c,s);r=np.where(r>0,r*wide,r)
    span=min(.55,(t[-1]-t[0])*.45);w=np.clip((t-(t[-1]-span))/span,0,1);w=w*w*(3-2*w);r+=w*(end-np.median(r[-q:]))
    r=np.convolve(np.pad(r,2,'edge'),np.ones(5)/5,'valid');call(T,'Remove points between',0,S.xmax)
    for a,b in zip(t,md*2**(r/12)):call(T,'Add point',float(a),float(b))
    call([m,T],'Replace pitch tier');y=call(m,'Get resynthesis (overlap-add)').values[0];return np.pad(y,(0,max(0,len(x)-len(y))))[:len(x)]
def settle(x,g):
    f=int(FS*.02);h=int(FS*.06);x=x.copy();x[:f]*=np.linspace(0,1,f);x[-h:]*=np.linspace(1,0,h);x=x*(.085/np.sqrt((x[np.abs(x)>.01]**2).mean())*g)
    a=np.abs(x);return np.where(a>.32,np.sign(x)*(.32+.12*np.tanh((a-.32)/.12)),x)      # whispers have spikes in. Nobody wants a spike in the dark
hz=lambda m:440*2**((m-69)/12)
CH=[[53,57,60,64,67,72],[52,55,59,62,67,71],[48,55,59,62,64,74],[45,55,59,60,64,72],[53,60,64,67,69,76],[50,53,57,60,64,69]]
# each road's own air: how high the wind is, how wide, how fast it breathes, how loud, how high the notes sit, how often something small gets touched
AIR=dict(kevin=(420,.95,11.3,.0028,0,(7,15)),woods=(650,.8,9.1,.0026,0,(9,18)),coast=(330,1.25,8.2,.0062,0,(10,20)),snow=(900,.55,14.7,.0022,0,(11,22)),stars=(260,.7,19.,.0016,5,(6,13)))
LOOP=156                                                                            # seconds of music. It ebbs right away at both ends, so it can go round and round
def mix(x,name,road,seed,rings):
    n_story=len(x);N=int(FS*LOOP);M=2**int(np.ceil(np.log2(N+FS*7)));fr=np.fft.rfftfreq(M,1/FS);ctr,wid,per,lev,up,often=AIR[road]
    def room(sig,sec,sd,dark):
        r=np.random.RandomState(sd);m=int(FS*sec);ir=r.randn(m)*np.exp(-np.arange(m)/FS*6.9/sec);a=int(FS*.03*sec);ir[:a]*=np.linspace(0,1,a)
        F=np.fft.rfft(ir,M);F*=1/(1+(fr/dark)**2);ir=np.fft.irfft(F,M)[:m];F/=np.sqrt((ir**2).sum());return np.fft.irfft(np.fft.rfft(sig,M)*F,M)[:N]
    r=np.random.RandomState(seed);pad=np.zeros((2,N));mal=np.zeros((2,N));tt=0.
    while tt<N/FS-6:                                            # notes that drift in one at a time, each a little out of tune with itself
        c=CH[int(tt/19)%6];m=c[r.randint(1,6)]+(12 if r.rand()<.3 else 0)+up;d=r.uniform(8,15);i=int(tt*FS);q=np.arange(min(int(d*FS),N-i))/FS;u=q/d
        env=np.sin(np.pi*u**.75)**2;wob=1+.0022*np.sin(2*np.pi*r.uniform(.08,.2)*q+r.rand()*6);ph=np.cumsum(wob)/FS*2*np.pi*hz(m);p=r.uniform(.2,.8);o=np.zeros(len(q))
        for dt in(-.0045,-.0014,.0019,.0051):o+=np.sin(ph*(1+dt)+r.rand()*6)+.10*np.sin(2*ph*(1+dt)+r.rand()*6)*env
        o*=env*r.uniform(.5,1)*(60/m)**2;pad[0,i:i+len(q)]+=o*np.sqrt(1-p);pad[1,i:i+len(q)]+=o*np.sqrt(p);tt+=r.uniform(1.6,3.6)
    tt=3.
    while tt<N/FS-10:                                           # and now and then something small gets touched, a long way off
        c=CH[int(tt/19)%6];i=int(tt*FS);p=r.uniform(.15,.85)
        for j in range(r.randint(1,4)):
            m=c[r.randint(2,6)]+12+up;q=np.arange(min(FS*4,N-i))/FS;o=(np.sin(2*np.pi*hz(m)*q)+.18*np.sin(2*np.pi*hz(m)*3.93*q)*np.exp(-q*9))*np.exp(-q*1.5)*np.clip(q/.018,0,1)*r.uniform(.3,1)*(.62)
            mal[0,i:i+len(q)]+=o*(1-p);mal[1,i:i+len(q)]+=o*p;i+=int(FS*r.uniform(.5,1.1))
            if i>N-FS*5:break
        tt+=r.uniform(*often)
    def air(sd):
        g=np.random.RandomState(sd);F=np.fft.rfft(g.randn(M));w=np.fft.irfft(F*np.exp(-(np.log2(np.maximum(fr,1)/ctr)/wid)**2),M)[:N];w/=w.std();q=np.arange(N)/FS;s2=sd if road!='coast' else sd*.25
        return w*(.55+.3*np.sin(2*np.pi*q/per+s2)+.15*np.sin(2*np.pi*q/(per*.6283)+s2*2))
    bus=np.stack([room(pad[c]*.35+mal[c]*.5,5.5,20+c,1500)+pad[c]*.10+mal[c]*.06 for c in(0,1)],1);bus/=np.sqrt((bus**2).mean());bus=bus*.0135+np.stack([air(1),air(2)],1)*lev
    q=np.arange(N)/FS;e=np.sin(np.clip(q/9,0,1)*np.pi/2)**1.4*np.sin(np.clip((N/FS-q)/11,0,1)*np.pi/2)**1.4;bed=bus*e[:,None]
    N=n_story;M=2**int(np.ceil(np.log2(N+FS*7)));fr=np.fft.rfftfreq(M,1/FS);q=np.arange(N)/FS;e=np.clip((N/FS-q)/45,0,1)**.8;round_=np.tile(bed,(N//len(bed)+1,1))[:N]
    h=np.convolve(np.abs(x),np.ones(2400)/2400,'same')[::240];h=np.convolve(np.minimum(h/.03,1),np.ones(80)/80,'same');duck=1-.38*np.interp(np.arange(N),np.arange(len(h))*240,h)   # it leans back when somebody's talking
    under=round_*(e*duck)[:,None];wet=[room(x,1.6,c,3200) for c in(3,4)];voice=np.stack([x+wet[0]*.13,x+wet[1]*.13],1)
    for at in rings:
        qq=np.arange(FS*4)/FS;w=sum(a*np.sin(2*np.pi*1318.5*z*qq)*np.exp(-qq*k) for a,z,k in((1,1,1.6),(.45,2.76,3),(.2,5.4,6)));w[:240]*=np.linspace(0,1,240);i=int(at*FS);w=w[:N-i]*.012;voice[i:i+len(w),0]+=w;voice[i:i+len(w),1]+=w*.6
    for z,rate,what in((voice.mean(1),'48k','voice'),(bed,'64k','bed'),(voice+under,'96k','listen')):
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(FS),'-ac','1' if z.ndim==1 else '2','-i','-','-c:a','libmp3lame','-b:a',rate,f'{name}-{what}.mp3'],input=np.clip(z,-1,1).astype('<f4').tobytes(),check=True)
