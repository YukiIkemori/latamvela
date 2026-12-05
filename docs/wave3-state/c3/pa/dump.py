import json,sys,re
def txt(x):
    if isinstance(x,str): return x
    if isinstance(x,list): return "\n".join(txt(i) for i in x)
    if isinstance(x,dict): return "\n".join(f"[{k}] "+txt(v) for k,v in x.items())
    return str(x)
for p in sys.argv[1:]:
    d=json.load(open(p))
    out=[]
    for k in ['title','description','intro','answer','duration','base']:
        if k in d: out.append(f"## {k}: "+txt(d[k]))
    for i,s in enumerate(d.get('sections',[])):
        out.append(f"\n### S{i}: {s.get('title')}")
        for k,v in s.items():
            if k=='title': continue
            out.append(f"[{k}] "+txt(v))
    if 'faqs' in d: out.append("\n### FAQS\n"+txt(d['faqs']))
    for k in ['hotelBases','food','stayText','staySection','foodSection']:
        if k in d: out.append(f"## {k}: "+json.dumps(d[k],ensure_ascii=False)[:3000])
    body="\n".join(out)
    wc=len(re.findall(r"\b\w[\w'’-]*\b",re.sub(r'\[[a-zA-Z]+\]','',body)))
    print(f"===== {p} words~{wc}\n"+body)
