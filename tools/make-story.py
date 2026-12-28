#!/usr/bin/env python3
"""Turns a story you've written into a story Baurbug can tell. MIT. How to use it: MAKE-A-STORY.md

  python3 tools/make-story.py check stories/my-story.txt            is it all right? how long is it?
  python3 tools/make-story.py quiet stories/my-story.txt            no voice: just words, with guessed times
  python3 tools/make-story.py voice stories/my-story.txt            a free computer voice reads it
  python3 tools/make-story.py mine  stories/my-story.txt FOLDER     you read it (001.wav, 002.wav ...)

What comes out goes in out/: the .json, the voice, the music, and the two mixed together to listen to."""
import sys,os,re,json,subprocess,hashlib,zlib
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOICES={'george':'bm_george','emma':'bf_emma','nicole':'af_nicole','heart':'af_heart'}   # nicknames; any Kokoro voice name works too
UP={'One.','Up.','In.','Pull.'};DOWN={'Two.','And down.','And out.','And rest.'}          # counting and breathing: one goes up, because there's another coming
ROADS=('kevin','woods','coast','snow','stars')
def read(path):
    head={'things':{}};lines=[];bad=[];body=False
    for no,raw in enumerate(open(path,encoding='utf-8').read().split('\n'),1):
        s=raw.strip()
        if not s or s[0]=='#':continue
        if s=='---':body=True;continue
        p=[q.strip() for q in s.split('|')]
        if not body:
            k,_,v=s.partition(':');v=v.strip()
            if k=='thing':
                t=[q.strip() for q in v.split('|')];head['things'][t[0]]=(t+[t[0],t[0]])[1:3] if len(t)>1 else [t[0].replace('-',' ')]*2
            else:head[k.strip()]=v
            continue
        if len(p)<3:bad.append(f'line {no}: needs three parts, "thing | words | seconds of quiet"');continue
        m=re.fullmatch(r'(\.|[a-z0-9-]*[a-z0-9])(\+|-|\*|>[a-z-]+)?',p[0])
        if not m:bad.append(f'line {no}: I can\'t read "{p[0]}". Try hill, hill+, hill-, hill* or hill>do-this');continue
        try:q=float(p[2])
        except ValueError:bad.append(f'line {no}: "{p[2]}" isn\'t a number of seconds');q=1.
        a=m[2] or '';lines.append(dict(no=no,thing=None if m[1]=='.' else m[1],what=None if m[1]=='.' else {'':'colour','+':'again','-':'dim','*':'leave'}.get(a,'do'),do=a[1:] if a[:1]=='>' else None,words=p[1],quiet=q,flags=p[3].split() if len(p)>3 else []))
    road,_,place=head.get('road','').partition(' ');head['road']=road;head['place']=int(place) if place.isdigit() else 0
    head['id']=head.get('id') or re.sub(r'^[a-z]+-\d+-','',os.path.basename(path)[:-4])
    lv=[q.strip() for q in head.get('leaves','').split('|')];head['leaves']=None if lv[0] in('','-') else dict(zip(('id','name','look'),(lv+[lv[0]]*2)[:3]))
    head['finds']=None if head.get('finds','-') in('','-') else head['finds']
    for k in('title','voice'):
        if not head.get(k):bad.append(f'the top needs a "{k}:"')
    if road not in ROADS:bad.append(f'road is "{road}", and there are only these: '+', '.join(ROADS))
    if not head['place']:bad.append('road needs a number after it, like "road: woods 4"')
    lit=set([head['finds']] if head['finds'] else []);left=0
    for l in lines:
        t,w=l['thing'],l['what']
        if w=='colour':
            if t in lit and t!=head['finds']:bad.append(f'line {l["no"]}: {t} has already been coloured in. Use {t}+ to make it stir')
        elif w in('again','dim') and t not in lit:bad.append(f'line {l["no"]}: {t} hasn\'t been coloured in yet, so it can\'t do that')
        elif w=='leave':
            left+=1
            if not head['leaves'] or head['leaves']['id']!=t:bad.append(f'line {l["no"]}: {t}* is left behind, but "leaves:" at the top doesn\'t say {t}')
        if t:lit.add(t)
        for f in l['flags']:
            if f not in('up','down','level','ring'):bad.append(f'line {l["no"]}: I don\'t know "{f}". It can be up, down, level or ring')
    if head['leaves'] and left!=1:bad.append(f'something should be left behind once, and it\'s left {left} times')
    if not lines:bad.append('there\'s no story under the ---')
    return head,lines,bad
def guess(w):return .5+len(w)*.068                       # seconds to say it, near enough
def story(h,L,times,length,voice,bed):
    names={}
    for l in L:
        if l['thing']:names.setdefault(l['thing'],h['things'].get(l['thing'],[l['thing'].replace('-',' ')]*2))
    if h['leaves']:names[h['leaves']['id']]=[h['leaves']['name'],h['leaves']['look']] if h['leaves']['id'] not in h['things'] else h['things'][h['leaves']['id']]
    o=dict(format='bedtime-story/1',id=h['id'],title=h['title'],road=h['road'],place=h['place'],length=length,voice=voice,bed=bed,finds=h['finds'],leaves=h['leaves'],things=[dict(id=k,name=v[0],look=v[1]) for k,v in names.items()],lines=[])
    for i,(l,(a,b)) in enumerate(zip(L,times)):
        q=dict(n=i,at=round(a,2),until=round(b,2),words=l['words'])
        if l['thing']:q.update(thing=l['thing'],what=l['what'])
        if l['do']:q['do']=l['do']
        o['lines'].append(q)
    return o
def main():
    if len(sys.argv)<3 or sys.argv[1] not in('check','quiet','voice','mine'):sys.exit(__doc__)
    cmd,path=sys.argv[1:3];h,L,bad=read(path)
    for b in bad:print('  '+b)
    if bad:sys.exit(f'{path}: {len(bad)} to mend')
    n=sum(guess(l['words'])+l['quiet'] for l in L)+22;print(f"{h['title']}: {len(L)} lines, about {n/60:.1f} minutes, on the {h['road']} road, place {h['place']}")
    if cmd=='check':return
    out=os.path.join(HERE,'out');os.makedirs(out,exist_ok=True);t=6.;T=[]
    if cmd=='quiet':
        for l in L:T.append((t,t+guess(l['words'])));t=T[-1][1]+l['quiet']
        json.dump(story(h,L,T,round(t+16,2),None,None),open(f"{out}/{h['id']}.json",'w'),indent=1,ensure_ascii=False);print('made',f"out/{h['id']}.json");return
    import numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import sound
    v=VOICES.get(h['voice'],h['voice'])
    if cmd=='mine':
        if len(sys.argv)<4:sys.exit('which folder are your recordings in?')
        get=sound.recordings(sys.argv[3],len(L))
    else:get=sound.kokoro(v,os.environ.get('KOKORO',os.path.join(HERE,'voices')))
    b=[np.zeros(sound.FS*6)];rs=np.random.RandomState(4);N=len(L);rings=[]
    for k,l in enumerate(L):
        late=k/N;s,gap=l['words'],l['quiet'];pair=s in UP or s in DOWN;j=rs.uniform(-.6,.6) if not pair else 0
        end=(1.6 if s in UP else -2.6) if pair else (.6 if gap<1.3 else -1.6 if gap<2.5 else -3.4)+j
        for f,e in(('up',1.6),('down',-3.4),('level',0)):
            if f in l['flags']:end=e
        x=get(k,s,round((.76 if pair else .86)-.07*late**1.5,3))
        if cmd=='voice' and h.get('tune','yes')!='no':x=sound.tune(x,end,1.12-.25*late)
        x=sound.settle(x,1-.38*late**3);T.append((t,t+len(x)/sound.FS))
        if 'ring' in l['flags']:rings.append(round(t,2)-2)
        b+=[x,np.zeros(int(sound.FS*gap))];t+=len(x)/sound.FS+gap
        print(f'\r  {k+1} of {N}',end='',flush=True)
    b.append(np.zeros(sound.FS*16));x=np.concatenate(b);seed=int(h.get('music seed',zlib.crc32(h['id'].encode())%9999));name=f"{out}/{h['id']}"
    sound.mix(x,name,h['road'],seed,rings)
    json.dump(story(h,L,T,round(len(x)/sound.FS,1),h['id']+'-voice.mp3',h['id']+'-bed.mp3'),open(name+'.json','w'),indent=1,ensure_ascii=False)
    print(f"\rmade out/{h['id']}.json, -voice.mp3, -bed.mp3, and -listen.mp3 ({len(x)/sound.FS/60:.1f} minutes)")
if __name__=='__main__':main()
