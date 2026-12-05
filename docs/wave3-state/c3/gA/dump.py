import json,sys,re
p=sys.argv[1]
d=json.load(open(p))
out=[]
def w(s): return len(re.findall(r"\S+",s or ""))
total=0
for k in ['title','description','intro','answer','duration','base','season']:
    if k in d: out.append(f"[{k}] {d[k]}")
body=w(d.get('intro',''))+w(d.get('answer',''))
for i,s in enumerate(d.get('sections',[])):
    out.append(f"\n== S{i} {s.get('title')} (asOf {s.get('asOf')})")
    for para in s.get('paragraphs',[]):
        out.append(para); body+=w(para)
    for k,v in s.items():
        if k not in ('title','paragraphs','asOf'): out.append(f"  <{k}> {json.dumps(v,ensure_ascii=False)[:600]}")
out.append("\n== FAQS")
for f in d.get('faqs',[]):
    out.append(f"Q: {f['q']}\nA: {f['a']}"); body+=w(f['a'])+w(f['q'])
for k in ['food','hotelBases','foodSection','staySection','stayProfile','stayText']:
    if k in d: out.append(f"[{k}] {json.dumps(d[k],ensure_ascii=False)}")
secw=sum(w(p) for s in d.get('sections',[]) for p in s.get('paragraphs',[]))
out.append(f"\nWORDS intro+answer+sections+faqs={body} sections-only={secw} nsources={len(d.get('sources',[]))}")
print("\n".join(out))
