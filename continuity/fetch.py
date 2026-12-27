#!/usr/bin/env python3
"""Rebuild the full audio set from any mix of sources and verify every file.
  python3 fetch.py OUTDIR                  download from the URLs in manifest.json
  python3 fetch.py OUTDIR --from FOLDER    use a local copy first (e.g. a downloaded backup folder; .partNN pieces are rejoined)
Standard library only. Safe to re-run: verified files are skipped."""
import json,sys,os,glob,hashlib,urllib.request
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(1<<20),b''): h.update(c)
    return h.hexdigest()
out=sys.argv[1]; local=sys.argv[sys.argv.index('--from')+1] if '--from' in sys.argv else None
os.makedirs(out,exist_ok=True); eps=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'manifest.json')))['episodes']; failed=[]
for e in eps:
    dst=os.path.join(out,e['file'])
    if os.path.exists(dst) and sha(dst)==e['sha256']: continue
    sources=[]
    if local:
        whole=os.path.join(local,e['file']); parts=sorted(glob.glob(glob.escape(whole)+'.part*'))
        if os.path.exists(whole): sources.append([whole])
        if parts: sources.append(parts)
    sources+=e['urls']
    for s in sources:
        try:
            with open(dst,'wb') as w:
                for piece in (s if isinstance(s,list) else [s]):
                    with (open(piece,'rb') if isinstance(s,list) else urllib.request.urlopen(piece,timeout=60)) as r:
                        for c in iter(lambda:r.read(1<<20),b''): w.write(c)
            if sha(dst)==e['sha256']: break
        except Exception as x: print('  source failed',e['file'],x)
    else:
        failed.append(e['file']); os.path.exists(dst) and os.remove(dst)
print(len(eps)-len(failed),'of',len(eps),'verified;',len(failed),'failed',failed[:10])
sys.exit(bool(failed))
