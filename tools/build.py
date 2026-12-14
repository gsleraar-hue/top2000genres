import json,glob,re,os,openpyxl,subprocess,sys
subprocess.run([sys.executable,'-I','tools/covers.py'],check=False)
L=lambda p:json.load(open(p,encoding='utf8'))
chart_full={x['position']['current']:x for x in L('data/chart26.json')['positions']}
chart={r:x['track'] for r,x in chart_full.items()}
years={r[0]:r[3] for r in openpyxl.load_workbook('data/top2000-2026.xlsx').active.iter_rows(min_row=3,values_only=True)}
g=L('data/genres.json');desc=L('data/desc.json');en=L('data/en.json')
apple=L('data/apple.json') if os.path.exists('data/apple.json') else {}
covers_a=L('data/covers_apple.json') if os.path.exists('data/covers_apple.json') else {}
cls={}
for f in sorted(glob.glob('data/classified/part*.json')): cls.update(L(f))
ids={x['id'] for x in g['genres']}
for f in sorted(glob.glob('data/audit/applied*.json'))+['data/overrides.json']:
    if os.path.exists(f):
        for k,v in L(f).items(): cls[k][0]=v if v in ids else cls[k][0]
songs=[];miss=[];yfix=0
for r in range(1,2001):
    c=cls.get(str(r));t=chart[r]
    if not c or c[0] not in ids: miss.append(r);continue
    y=int(years.get(r) or c[1]); yfix+=(y!=c[1])
    title=re.sub(r'\s*\((Albumversie|Single versie|Singleversie)\)','',t['title'])
    cover=(t.get('coverUrl') or '').split('?')[0].replace('https://npo-artistdb.b-cdn.net/images/','')
    pv=(t.get('previewUrl') or '').split('?')[0];pv=('S'+pv.split('/')[-1]) if 'scdn.co' in pv else pv.replace('https://assets.stemtool.npox.nl/audio/','')
    if not cover: cover=covers_a.get(str(r),'').replace('/200x200bb','/120x120bb')
    a=apple.get(str(r)) or 0
    bt=t_=None
    iso=chart_full[r]['broadcastTime'];tm=(int(iso[8:10])-25)*1440+int(iso[11:13])*60+int(iso[14:16])
    songs.append([r,title,t['artist'],c[0],y,c[2],cover,pv,a,tm,chart_full[r]['position'].get('previous') or 0])
print('songs',len(songs),'missing',len(miss),'years corrected',yfix,'previews',sum(1 for s in songs if s[7]),'apple',sum(1 for s in songs if s[8]))
for x in g['genres']:
    x['d']=desc[x['id']];e=en['g'][x['id']];x['en']={'n':e[0],'p':e[1],'d':e[2]}
for f in g['families']: f['en']=en['fam'][f['id']]
hist={}
if os.path.exists('data/history.json'):
    for r,v in json.load(open('data/history.json')).items():
        m=dict(v);hist[r]=[m.get(y,0) for y in range(1999,2027)]
who={}
if os.path.exists('data/gender/all.json'):
    wm=json.load(open('data/gender/all.json',encoding='utf8'));raw=L('data/raw.json')
    for r in range(1,2001):
        w=wm.get(raw[str(r)][1])
        if w: who[str(r)]={'solo':'s','duo':'d','groep':'g'}[w[0]]+w[1]
    print('who',len(who))
ever={}
if os.path.exists('data/history_raw2.json'):
    hr=json.load(open('data/history_raw2.json'));ne=[len(v['h']) for v in hr.values() if v['h']]
    ever={'total':len(ne)+(2000-len(hist)),'db':len(ne),'once':sum(1 for n in ne if n==1),'always':sum(1 for n in ne if n==28)}
    print('ever',ever)
data={'families':g['families'],'genres':g['genres'],'songs':songs,'hist':hist,'who':who,'ever':ever}
tpl=open('src/index.html',encoding='utf8').read()
open('index.html','w',encoding='utf8').write(tpl.replace('/*DATA*/null',json.dumps(data,ensure_ascii=False,separators=(',',':'))))

if os.path.exists('src/poster.html'):
    open('poster.html','w',encoding='utf8').write(open('src/poster.html',encoding='utf8').read().replace('/*DATA*/null',json.dumps(data,ensure_ascii=False,separators=(',',':'))))

os.makedirs('public',exist_ok=True)
open('public/index.html','w',encoding='utf8').write(open('index.html',encoding='utf8').read())
