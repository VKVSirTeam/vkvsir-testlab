"""Description layout pass. Run after any generator; it is safe to run repeatedly.
- Removes the separate ⏮/⏭ line. Instead, the series list marks the current video with ▶ … 👈 you are here.
- Adds the series' own playlist link to the series header line.
- Adds a short "More free courses" block (the other playlists) just above the brand block.
  python youtube/fix_layout.py ae|ws|hev|md|pdl|ps|all
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from yt import client
HERE = os.path.dirname(os.path.abspath(__file__))
PL = 'https://youtube.com/playlist?list='
COURSES = {
 'ae': ('Automobile Engineering', 'PLSJZETVyEssmc2CMU4E4c7TlA0gvwhS10', '🚗'),
 'hev': ('Hybrid & Electric Vehicles', 'PLSJZETVyEssniyF9TXc4uhcRaxOyKlmb9', '⚡'),
 'ws': ('Workshop Practice (1st year)', 'PLSJZETVyEssnFkPRaHcRFMmp6bsxvKl48', '🛠️'),
 'md': ('Machine Drawing', 'PLSJZETVyEssmTDDNU98ylH6VYM7JURI8D', '📐'),
 'pdl': ('Product Development & Launching', 'PLSJZETVyEssmsmsqELbp_uVeav1sEloTb', '💡'),
 'ps': ('Student Projects & Seminars', 'PLSJZETVyEssnb1Kzhnxo4qhQD9atYAsa-', '🔬'),
}
SERIES_HEAD = {'ae': '🚗 Automobile Engineering Full Course by VKV Sir', 'ws': '🛠️ Workshop Practice series by VKV Sir', 'hev': '⚡ Hybrid & Electric Vehicles course by VKV Sir', 'md': '📐 Machine Drawing & AutoCAD series by VKV Sir', 'pdl': '💡 Product Development & Launching course by VKV Sir', 'ps': '🔬 Student Projects & Seminars by VKV Sir'}

def ids_of(f): return [v['id'] for v in json.load(open(os.path.join(HERE, f), encoding='utf-8'))]
GROUPS = {
 'ae': ids_of('ae_batch3.json') + 'SScGrICJorU THeRzzkcors BMuf1vBN8WU s5zSFQzOIIk 3ycmBBXG3WE tpDPlVveAYo -s1YiicC_9o pu86SRaehME Tn32XSCqu4A vQ0uIKxgsf0 _R3-A3f-FZ8 FAglO5XxUq4 FnY0j5ZeB60 xfCl06kjWMM 8XHTFEK5C6g JuqK4yOF2CY -IjdrYlalfU ouIAl0uhczE'.split(),
 'ws': ids_of('ws_batch.json'), 'hev': ids_of('hev_batch.json'), 'md': ids_of('md_batch.json'), 'pdl': ids_of('pdl_batch.json'), 'ps': ids_of('ps_batch.json'),
}

def more_block(own):
    return '📺 More free courses by VKV Sir\n' + '\n'.join(f"{e} {n} 👉 {PL}{p}" for k, (n, p, e) in COURSES.items() if k != own)

def fix(d, vid, own):
    d = re.sub(r'\n📺 More free courses by VKV Sir\n(?:.*👉 https://youtube\.com/playlist\?list=\S+\n?)+', '\n', d)
    d = '\n'.join(l for l in d.split('\n') if not l.startswith(('⏮', '⏭')))
    out = []
    for l in d.split('\n'):
        if l.startswith('▶ '): l = l[2:].replace(' 👈 you are here', '')
        if l.endswith('youtu.be/' + vid): l = '▶ ' + l + ' 👈 you are here'
        out.append(l)
    d = '\n'.join(out)
    head = SERIES_HEAD[own]
    if head in d and PL not in d.split(head, 1)[1].split('\n', 1)[0]:
        d = d.replace(head, f"{head} (full playlist 👉 {PL}{COURSES[own][1]})", 1)
    d = re.sub(r'\n{3,}', '\n\n', d)
    i = d.find('\nVinod Kumar Verma (')
    if i >= 0: d = d[:i] + '\n' + more_block(own) + '\n' + d[i:]
    return d

if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    yt = client()
    for own in (GROUPS if which == 'all' else [which]):
        ids = GROUPS[own]
        for k in range(0, len(ids), 50):
            for v in yt.videos().list(part='snippet', id=','.join(ids[k:k + 50])).execute()['items']:
                s = v['snippet']; d2 = fix(s['description'], v['id'], own)
                assert len(d2) <= 5000, v['id']
                if d2 == s['description']: print('same', v['id']); continue
                body = {'id': v['id'], 'snippet': {'categoryId': s['categoryId'], 'title': s['title'], 'description': d2, 'tags': s.get('tags', [])}}
                for f in ('defaultLanguage', 'defaultAudioLanguage'):
                    if s.get(f): body['snippet'][f] = s[f]
                yt.videos().update(part='snippet', body=body).execute()
                print('updated', own, v['id'])
