#!/usr/bin/env python3
"""Point the whole feed at a new audio host.
  python3 move.py feed.xml https://new.host/audio/ > new-feed.xml
The new host must serve the files under the names in manifest.json (what fetch.py writes). GUIDs never change,
so podcast apps do not re-download or duplicate episodes."""
import json,sys,os,re
from urllib.parse import quote
from xml.sax.saxutils import escape,unescape
eps={e['guid']:e for e in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'manifest.json')))['episodes']}
base=sys.argv[2].rstrip('/')+'/'; text=open(sys.argv[1],encoding='utf-8').read(); moved=[]
def item(m):
    g=unescape(re.search(r'<guid[^>]*>(.*?)</guid>',m[0],re.S)[1].strip())
    if g not in eps: print('not in manifest, left as is:',g,file=sys.stderr); return m[0]
    moved.append(g)
    return re.sub(r'(<enclosure\b[^>]*?\burl=")[^"]*(")',lambda u:u[1]+escape(base+quote(eps[g]['file']))+u[2],m[0])
out=re.sub(r'<item>.*?</item>',item,text,flags=re.S)
sys.stdout.write(out); print(len(moved),'episodes repointed',file=sys.stderr)
