# Scans NPO's per-track statistics (ids 1..~4400) and keeps the position per edition for every song in the 2026 list.
import json,urllib.request,concurrent.futures as cf,os,time
out='data/history_raw2.json'
cache=json.load(open(out)) if os.path.exists(out) else {}
def get(i):
    for t in range(4):
        try:
            r=urllib.request.urlopen(urllib.request.Request(f'https://www.nporadio2.nl/api/statistics/positions/track/{i}',headers={'User-Agent':'Mozilla/5.0'}),timeout=20)
            return i,json.load(r)
        except Exception as e:
            if getattr(e,'code',0)==404: return i,[]
            time.sleep(2*(t+1))
    return i,None
todo=[i for i in range(1,12000) if str(i) not in cache]
with cf.ThreadPoolExecutor(8) as ex:
    for n,(i,d) in enumerate(ex.map(get,todo)):
        if d is not None: cache[str(i)]={'a':(d[0].get('artist') or '') if d else '','t':(d[0].get('title') or '') if d else '','h':[[x['name'],x['position']] for x in d if x.get('position')]}
        if n%500==0: print(n,flush=True)
json.dump(cache,open(out,'w'))
print('ids',len(cache))
