"""Rewrites the study-tip line and the audience line in already-published descriptions (Automobile and Workshop series)."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from yt import client

TIP = "✍️ Watched it? Now try the free quiz. If you can answer, you've truly learnt it; if not, you know exactly what to revise."
FOR_AE = "🎯 For: B.Tech, diploma & ITI students of any university, plus GATE, SSC JE, RRB JE, state AE/JE, RTO/MVI and similar technical exams in India and abroad"
FOR_WS = "🎯 For: first-year engineering, diploma, ITI & polytechnic students of any university, technical exam aspirants and anyone learning workshop skills"
HERE = os.path.dirname(os.path.abspath(__file__))
ae = [v['id'] for v in json.load(open(os.path.join(HERE, 'ae_batch3.json'), encoding='utf-8'))] + \
     'SScGrICJorU THeRzzkcors BMuf1vBN8WU s5zSFQzOIIk 3ycmBBXG3WE tpDPlVveAYo -s1YiicC_9o pu86SRaehME Tn32XSCqu4A vQ0uIKxgsf0 _R3-A3f-FZ8 FAglO5XxUq4 FnY0j5ZeB60 xfCl06kjWMM 8XHTFEK5C6g JuqK4yOF2CY -IjdrYlalfU ouIAl0uhczE'.split()
ws = [v['id'] for v in json.load(open(os.path.join(HERE, 'ws_batch.json'), encoding='utf-8'))]
NEW_T1 = {'ilh8bnzvm8Q': 'Automobile Engineering Full Course in Hindi | Lec 1 Introduction & Syllabus | VKV Sir'}

yt = client()
for ids, who in ((ae, FOR_AE), (ws, FOR_WS)):
    for k in range(0, len(ids), 50):
        for v in yt.videos().list(part='snippet', id=','.join(ids[k:k + 50])).execute()['items']:
            s = v['snippet']; d = s['description']
            d2 = re.sub(r'^🧠 .*$', TIP, d, flags=re.M)
            d2 = re.sub(r'^🎯 For: .*$', who, d2, flags=re.M)
            title = NEW_T1.get(v['id'], s['title'])
            if d2 == d and title == s['title']:
                print('same', v['id']); continue
            body = {'id': v['id'], 'snippet': {'categoryId': s['categoryId'], 'title': title, 'description': d2, 'tags': s.get('tags', [])}}
            for f in ('defaultLanguage', 'defaultAudioLanguage'):
                if s.get(f): body['snippet'][f] = s[f]
            yt.videos().update(part='snippet', body=body).execute()
            print('updated', v['id'])
