import json,sys
d=json.load(open(sys.argv[1]))
for k in ('title','description','intro','answer','duration','base','season'):
    if d.get(k): print(k.upper()+":",d.get(k))
for i,s in enumerate(d['sections']):
    print(f"\n## [{i}] {s['title']}")
    for p in s.get('paragraphs',[]): print(p,"\n")
    for b in s.get('bullets',[]): print("-",b)
for f in d.get('faqs',[]): print("Q:",f['q'],"\nA:",f['a'])
for k in ('hotelBases','food','tripNeeds','staySection','foodSection'):
    if k in d: print(k, json.dumps(d[k],ensure_ascii=False)[:1500])
