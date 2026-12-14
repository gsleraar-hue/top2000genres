# Resolves Apple Music track links + 30 s previews via the iTunes Search API (no key). Resumable, throttled.
import json,re,time,urllib.request,urllib.parse,os,sys,unicodedata
chart=json.load(open('data/chart26.json',encoding='utf8'))['positions']
out='data/apple.json'
res=json.load(open(out,encoding='utf8')) if os.path.exists(out) else {}
def norm(s):
    s=unicodedata.normalize('NFKD',s.lower());s=''.join(c for c in s if not unicodedata.combining(c))
    s=re.sub(r'\(.*?\)|\[.*?\]','',s);s=re.sub(r'[^a-z0-9 ]',' ',s.replace('&',' and '));return ' '.join(s.split())
def get(url):
    for i in range(6):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=20))
        except Exception as e:
            code=getattr(e,'code',0);time.sleep(20 if code in(403,429) else 4)
    return None
for x in chart:
    r=str(x['position']['current'])
    if r in res: continue
    t=x['track'];ti=norm(t['title']);ar=norm(t['artist'].split(' ft')[0].split(',')[0])
    d=get('https://itunes.apple.com/search?'+urllib.parse.urlencode({'term':f"{t['artist']} {re.sub(r'\(.*?\)','',t['title'])}",'entity':'song','country':'NL','limit':8}))
    best=None
    for c in (d or {}).get('results',[]):
        ct=norm(c.get('trackName',''));ca=norm(c.get('artistName',''))
        if (ct==ti or ct.startswith(ti) or ti.startswith(ct) and len(ct)>3) and (ar in ca or ca in ar or ar.split(' ')[0] in ca):
            best=c;break
    res[r]=[best['trackId'],best['collectionId'],best.get('previewUrl','')] if best else 0
    if int(r)%25==0:
        json.dump(res,open(out,'w',encoding='utf8'));print(r,sum(1 for v in res.values() if v),flush=True)
    time.sleep(1.3)
json.dump(res,open(out,'w',encoding='utf8'))
print('done')
