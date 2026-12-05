import json,sys,re
def wc(s): return len(re.findall(r"\S+",s))
for p in sys.argv[1:]:
    d=json.load(open(p))
    out=[]
    out.append("# "+d.get('title',''))
    out.append("DESC: "+d.get('description',''))
    out.append("INTRO: "+str(d.get('intro','')))
    a=d.get('answer','');out.append("ANSWER: "+(a if isinstance(a,str) else json.dumps(a,ensure_ascii=False)))
    for i,s in enumerate(d.get('sections',[])):
        out.append(f"\n## [{i}] {s.get('title')}  asOf={s.get('asOf','')}")
        for k,v in s.items():
            if k in('title','asOf'):continue
            if k=='paragraphs':
                for x in v: out.append(x)
            else: out.append(f"<{k}> "+json.dumps(v,ensure_ascii=False))
    out.append("\nFAQS:")
    for f in d.get('faqs',[]): out.append("Q: "+f['q']+"\nA: "+f['a'])
    for k in ('food','hotelBases','staySection','foodSection','tripNeeds','calendar','events'):
        if k in d: out.append(f"\n{k.upper()}: "+json.dumps(d[k],ensure_ascii=False))
    text="\n".join(out)
    # body word count: intro+answer+sections paragraphs + faqs
    body=" ".join([str(d.get('intro','')),a if isinstance(a,str) else ''] + [x for s in d.get('sections',[]) for x in s.get('paragraphs',[])])
    secs=" ".join([x for s in d.get('sections',[]) for x in s.get('paragraphs',[])] + [json.dumps(s.get(k),ensure_ascii=False) for s in d.get('sections',[]) for k in s if k not in('title','paragraphs','asOf')])
    print(f"=== {p}\nWORDS intro+answer+paras={wc(body)} sections-all={wc(secs)} faqs={wc(' '.join(f['q']+' '+f['a'] for f in d.get('faqs',[])))} keys={list(d.keys())}")
    print(text)
