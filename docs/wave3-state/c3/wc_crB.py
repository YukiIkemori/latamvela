import json,sys,re
def wc(s): return len(re.findall(r"[A-Za-z0-9][\w'’.,–-]*",s))
for p in sys.argv[1:]:
    d=json.load(open(p))
    parts=[d.get('intro',''),d.get('answer','')]
    for s in d.get('sections',[]):
        parts.append(s.get('title',''))
        for x in s.get('paragraphs',[]): parts.append(x)
        for k,v in s.items():
            if k not in('title','paragraphs','asOf'): parts.append(json.dumps(v,ensure_ascii=False))
    for f in d.get('faqs',[]): parts+= [f['q'],f['a']]
    body=sum(wc(x) for x in parts)
    extra=0
    for k in ('food','foodSection'):
        if k in d: extra+=wc(json.dumps(d[k],ensure_ascii=False))
    print(p.split('/')[-1], 'body+faq',body,'foodbox',extra)
