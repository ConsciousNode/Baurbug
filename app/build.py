#!/usr/bin/env python3
"""Puts the stories in the app. python3 app/build.py kevin-counts-sheep [more ids]  ->  baurbug.html
A story needs audio/<id>.json, its two sounds, and scenes/<id>.json. The putting-in is done by Neon's add-story.py."""
import sys,os,json,subprocess,shutil,tempfile
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));ids=sys.argv[1:];to=os.path.join(H,'baurbug.html');shutil.copy(os.path.join(H,'app/shell.html'),to)
with tempfile.TemporaryDirectory() as d:
    for i in ids:
        s=json.load(open(f'{H}/audio/{i}.json'));s['scene']=json.load(open(f'{H}/scenes/{i}.json'));p=f'{d}/{i}.json';json.dump(s,open(p,'w'))
        subprocess.run([sys.executable,f'{H}/tools/add-story.py','--html',to,'--add',p,'--audio-dir',f'{H}/audio'],check=True)
print(to,round(os.path.getsize(to)/1e6,1),'MB')

# And a light one, for a website: the same thing with the sounds left outside. BAURBUG_SOUNDS=https://somewhere/ BAURBUG_LIGHT=out.html
at,light=os.environ.get('BAURBUG_SOUNDS'),os.environ.get('BAURBUG_LIGHT')
if at and light:
    import re
    s=re.sub(r'\n?<script\s+type="text/plain"\s+id="baurbug-audio-[^"]+"\s+data-mime="[^"]+">.*?</script>','',open(to).read(),flags=re.S).replace('id="baurbug-sounds">""<','id="baurbug-sounds">'+json.dumps(at)+'<')
    open(light,'w').write(s);print(light,round(os.path.getsize(light)/1e6,2),'MB, sounds at',at)
