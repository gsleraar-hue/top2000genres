import pymupdf, json, sys, re
d=pymupdf.open(sys.argv[1]); rows={}; hdr=None
for pi,p in enumerate(d):
    spans=[]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']:
                spans.append((s['text'],s['bbox'][0],s['bbox'][1],s['font']))
    ranks=[s for s in spans if 'Condensed' in s[3] and s[0].strip().isdigit()]
    for t,x,y,f in ranks:
        r=int(t)
        same=[s for s in spans if 'DMSans' in s[3] and abs(s[2]-y-1)<2.5 and s[1]>=x+5 and s[1]<x+190]
        title=[s for s in same if s[1]<x+75]; art=[s for s in same if s[1]>=x+75]
        # title could be long and artist start earlier: use x gap
        rows[r]=(' '.join(s[0] for s in sorted(title,key=lambda s:s[1])).strip(),' '.join(s[0] for s in sorted(art,key=lambda s:s[1])).strip())
print(len(rows), [i for i in range(1,2001) if i not in rows][:20])
bad=[(r,v) for r,v in rows.items() if not v[0] or not v[1] or '�' in v[0]+v[1] or v[1].endswith('...')]
print(len(bad))
json.dump({r:rows[r] for r in sorted(rows)},open(sys.argv[2],'w',encoding='utf8'),ensure_ascii=False)
for b in bad[:80]: print(b)
