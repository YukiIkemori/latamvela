import json,sys,re
def wc(s): return len(re.findall(r"\S+",s))
for p in sys.argv[1:]:
    d=json.load(open(p))
    out=[]; words=0
    for k in ('title','description','intro','answer','duration','base','season'):
        if k in d: out.append(f"[{k}] {d[k]}"); 
    for k in ('intro','answer'):
        words+=wc(d.get(k,''))
    for i,s in enumerate(d.get('sections',[])):
        out.append(f"\n## S{i} {s.get('title')}  (asOf {s.get('asOf')})")
        words+=wc(s.get('title',''))
        for para in s.get('paragraphs',[]):
            out.append(para); words+=wc(para)
        for k,v in s.items():
            if k not in ('title','paragraphs','asOf'): out.append(f"  <{k}> {json.dumps(v,ensure_ascii=False)}")
    for f in d.get('faqs',[]):
        out.append(f"Q: {f['q']}\nA: {f['a']}"); words+=wc(f['q'])+wc(f['a'])
    for k in ('food','foodSection','hotelBases','staySection','related','tripNeeds'):
        if k in d: out.append(f"[{k}] {json.dumps(d[k],ensure_ascii=False)}")
    print(f"===== {p}  WORDS(intro+answer+sections+faqs)={words}")
    print("\n".join(out))
