"""Free YouTube Data API helper for the VKV Sir channel (no vidIQ credits needed).

One-time setup: put your OAuth client file at youtube/client_secret.json (see youtube/SETUP.md).
The first run opens a browser to sign in; the token is saved to youtube/token.json.

  python youtube/yt.py list                  # all your videos with views -> youtube/videos.json
  python youtube/yt.py get ID [ID...]        # print the current title, description and tags
  python youtube/yt.py update file.json      # apply [{id, title?, description?, tags?}, ...]

Quota: 10,000 units a day free. Each update costs about 50 units, so about 200 updates a day.
"""
import json, sys, os
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

HERE = os.path.dirname(os.path.abspath(__file__))
SCOPES = ['https://www.googleapis.com/auth/youtube.force-ssl']


def client():
    tok = os.path.join(HERE, 'token.json')
    creds = Credentials.from_authorized_user_file(tok, SCOPES) if os.path.exists(tok) else None
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            creds = InstalledAppFlow.from_client_secrets_file(os.path.join(HERE, 'client_secret.json'), SCOPES).run_local_server(port=0)
        open(tok, 'w').write(creds.to_json())
    return build('youtube', 'v3', credentials=creds)


def cmd_list(yt):
    ch = yt.channels().list(part='contentDetails', mine=True).execute()['items'][0]
    up = ch['contentDetails']['relatedPlaylists']['uploads']
    ids, tok = [], None
    while True:
        r = yt.playlistItems().list(part='contentDetails', playlistId=up, maxResults=50, pageToken=tok).execute()
        ids += [i['contentDetails']['videoId'] for i in r['items']]
        tok = r.get('nextPageToken')
        if not tok: break
    out = []
    for k in range(0, len(ids), 50):
        r = yt.videos().list(part='snippet,statistics', id=','.join(ids[k:k + 50])).execute()
        out += [{'id': v['id'], 'title': v['snippet']['title'], 'views': int(v['statistics'].get('viewCount', 0))} for v in r['items']]
    out.sort(key=lambda v: -v['views'])
    json.dump(out, open(os.path.join(HERE, 'videos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for v in out: print(f"{v['views']:>8}  {v['id']}  {v['title']}")


def cmd_get(yt, ids):
    for v in yt.videos().list(part='snippet', id=','.join(ids)).execute()['items']:
        s = v['snippet']
        print(json.dumps({'id': v['id'], 'title': s['title'], 'description': s['description'], 'tags': s.get('tags', [])}, ensure_ascii=False, indent=1))


def cmd_update(yt, path):
    for u in json.load(open(path, encoding='utf-8')):
        v = yt.videos().list(part='snippet', id=u['id']).execute()['items'][0]
        s = v['snippet']
        body = {'id': u['id'], 'snippet': {'categoryId': s['categoryId'], 'title': u.get('title', s['title']),
                'description': u.get('description', s.get('description', '')), 'tags': u.get('tags', s.get('tags', [])),
                'defaultLanguage': s.get('defaultLanguage'), 'defaultAudioLanguage': s.get('defaultAudioLanguage')}}
        body['snippet'] = {k: x for k, x in body['snippet'].items() if x is not None}
        assert len(body['snippet']['title']) <= 100, u['id'] + ': title over 100 characters'
        assert sum(len(t) for t in body['snippet']['tags']) <= 500, u['id'] + ': tags over 500 characters'
        yt.videos().update(part='snippet', body=body).execute()
        print('updated', u['id'], body['snippet']['title'])


if __name__ == '__main__':
    yt = client()
    c = sys.argv[1] if len(sys.argv) > 1 else 'list'
    if c == 'list': cmd_list(yt)
    elif c == 'get': cmd_get(yt, sys.argv[2:])
    elif c == 'update': cmd_update(yt, sys.argv[2])
