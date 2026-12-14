# Fills in missing album covers (NPO has none for ~70 songs) from the iTunes API. Cached in data/covers_apple.json.
import json,os,re,time,urllib.request,urllib.parse,unicodedata
ch=json.load(open('data/chart26.json',encoding='utf8'))['positions']
out='data/covers_apple.json'
cache=json.load(open(out,encoding='utf8')) if os.path.exists(out) else {}
ap=json.load(open('data/apple.json',encoding='utf8')) if os.path.exists('data/apple.json') else {}
miss=[x for x in ch if not (x['track'].get('coverUrl') or '') and str(x['position']['current']) not in cache]
def get(u):
    for i in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20))
        except Exception as e: time.sleep(15 if getattr(e,'code',0) in(403,429) else 3)
def art(c): return re.sub(r'/\d+x\d+bb','/200x200bb',c['artworkUrl100'])
ids={str(ap[str(x['position']['current'])][0]):str(x['position']['current']) for x in miss if ap.get(str(x['position']['current']))}
if ids:
    d=get('https://itunes.apple.com/lookup?country=NL&id='+','.join(ids)) or {}
    for c in d.get('results',[]):
        r=ids.get(str(c.get('trackId')))
        if r and c.get('artworkUrl100'): cache[r]=art(c)
def norm(s): return ' '.join(re.sub(r'[^a-z0-9 ]',' ',unicodedata.normalize('NFKD',s.lower()).encode('ascii','ignore').decode()).split())
for x in miss:
    r=str(x['position']['current'])
    if r in cache: continue
    t=x['track'];d=get('https://itunes.apple.com/search?'+urllib.parse.urlencode({'term':t['artist']+' '+re.sub(r'\(.*?\)','',t['title']),'entity':'song','country':'NL','limit':5})) or {}
    for c in d.get('results',[]):
        if norm(c.get('artistName',''))[:6] in norm(t['artist']) or norm(t['artist'])[:6] in norm(c.get('artistName','')):
            if c.get('artworkUrl100'): cache[r]=art(c);break
    time.sleep(1.5)
json.dump(cache,open(out,'w',encoding='utf8'))
print('covers filled',len(cache),'still missing',sum(1 for x in ch if not (x['track'].get('coverUrl') or '') and str(x['position']['current']) not in cache))
