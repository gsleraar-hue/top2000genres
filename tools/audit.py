import json,glob,collections,openpyxl
L=lambda p:json.load(open(p,encoding='utf8'))
g={x['id']:x for x in L('data/genres.json')['genres']}
fam={x['id']:x['nl'] for x in L('data/genres.json')['families']}
raw=L('data/raw.json');cls={}
for f in glob.glob('data/classified/part*.json'): cls.update(L(f))
yrs={r[0]:r[3] for r in openpyxl.load_workbook('data/top2000-2026.xlsx').active.iter_rows(min_row=3,values_only=True)}
flags=collections.defaultdict(list)
byart=collections.defaultdict(list)
for r in range(1,2001):
    gid,y0,cc=cls[str(r)];y=yrs[r];t,a=raw[str(r)];G=g[gid]
    byart[a].append((r,gid))
    if y<G['y']-2: flags[r].append(f"zang uit {y} maar genre ontstaat pas {G['y']}")
    if G['f']=='nl' and cc not in('NL','BE'): flags[r].append(f"NL-genre maar land {cc}")
    if cc in('NL','BE') and G['f']!='nl' and gid not in('rocknroll','beat','psych','prog','hardrock','metal','alt','grunge','stadium00','synthpop','dancepop','house','techno','eurodance','edm','hiphop','trap','pop','classicrock','aor','balladpop','powerpop','newwave','postpunk','punk','poppunk','revival','folk','songwriter','soul','rnb','jazz','crooner','blues','nu','thrash','heartland','celtic','schlager','soundtrack','klassiek','electropop','triphop','latin','reggae','funk','disco','rap90','indiefolk','country','brit00','glam','glammetal','folkrock','swing','bubblegum','surf','jazzpop'): pass
    if abs(y-y0)>5: flags[r].append(f"agent-jaar {y0} vs officieel {y} (genre kan mis zijn)")
# artists with inconsistent families
for a,l in byart.items():
    fams={g[x[1]]['f'] for x in l}
    if len(l)>=3 and len(fams)>=4:
        for r,gid in l: flags[r].append(f"artiest {a} in {len(fams)} families")
print('flagged',len(flags))
c=collections.Counter(cls[str(r)][0] for r in range(1,2001));print(c.most_common(12))
import itertools
json.dump({str(r):[raw[str(r)][0],raw[str(r)][1],cls[str(r)][0],yrs[r],cls[str(r)][2],v] for r,v in sorted(flags.items())},open('data/flags.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
for r,v in list(sorted(flags.items()))[:25]: print(r,raw[str(r)],cls[str(r)][0],yrs[r],v[:2])
