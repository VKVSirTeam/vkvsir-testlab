import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from yt import client
yt = client()
for vid in sys.argv[1:]:
    items = yt.captions().list(part='snippet', videoId=vid).execute().get('items', [])
    print('==', vid, [(c['snippet']['language'], c['snippet']['trackKind']) for c in items])
    if not items: continue
    c = sorted(items, key=lambda c: c['snippet']['trackKind'] != 'standard')[0]
    try:
        t = yt.captions().download(id=c['id'], tfmt='srt').execute().decode('utf-8', 'ignore')
    except Exception as e:
        print('ERR', str(e)[:200]); continue
    txt = ' '.join(l for l in t.splitlines() if l and not l[0].isdigit())
    open(os.path.join(os.path.dirname(__file__), f'cap_{vid}.txt'), 'w', encoding='utf-8').write(txt)
    print(len(txt), txt[:1500])
