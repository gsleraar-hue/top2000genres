import json,glob,sys
L=lambda p:json.load(open(p,encoding='utf8'))
raw=L('data/raw.json');g=L('data/genres.json');desc=L('data/desc.json')
cls={}
for f in sorted(glob.glob('data/classified/part*.json')): cls.update(L(f))
ids={x['id'] for x in g['genres']}
songs=[];miss=[]
for r in range(1,2001):
    c=cls.get(str(r))
    if not c or c[0] not in ids: miss.append(r);continue
    t,a=raw[str(r)];songs.append([r,t,a,c[0],int(c[1]),c[2]])
print('songs',len(songs),'missing',len(miss),miss[:20])
for x in g['genres']: x['d']=desc[x['id']]
data={'families':g['families'],'genres':g['genres'],'songs':songs}
tpl=open('src/index.html',encoding='utf8').read()
open('index.html','w',encoding='utf8').write(tpl.replace('/*DATA*/null',json.dumps(data,ensure_ascii=False,separators=(',',':'))))
