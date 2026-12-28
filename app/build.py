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
