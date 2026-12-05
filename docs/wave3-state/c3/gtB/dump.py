import json,sys,re
def wc(s): return len(re.findall(r"\S+",s))
for p in sys.argv[1:]:
    d=json.load(open(p))
    out=[]; total=0
    def add(label,txt):
        global total
        if not txt: return
        if isinstance(txt,list):
            for t in txt: add(label,t); 
            return
        if isinstance(txt,dict):
            for k,v in txt.items():
                if k in ('src','url','license','author','credit','file','id','sources','link','address','checkin','checkout'): continue
                add(label+'.'+k,v)
            return
        if not isinstance(txt,str): return
        out.append(f"[{label}] {txt}")
    for k in ('title','description','intro','answer','duration','base','season'):
        add(k,d.get(k))
    body=0
    for i,s in enumerate(d.get('sections',[])):
        out.append(f"\n=== S{i}: {s.get('title')}  (asOf: {s.get('asOf','')})")
        for k,v in s.items():
            if k in('title','asOf'):continue
            add(k,v)
    for f in d.get('faqs',[]): add('faq',f)
    if 'food' in d: add('food',d['food'])
    if 'tripNeeds' in d: add('tripNeeds',d['tripNeeds'])
    txt="\n".join(out)
    # word count: intro, answer, sections, faqs, food
    parts=[d.get('intro',''),d.get('answer','')]
    def collect(x):
        if isinstance(x,str): parts.append(x)
        elif isinstance(x,list): [collect(y) for y in x]
        elif isinstance(x,dict): [collect(v) for k,v in x.items() if k not in ('src','url','license','link','address','id')]
    collect(d.get('sections',[])); collect(d.get('faqs',[])); collect(d.get('food',[]))
    print("#####",p,"WORDS(intro+answer+sections+faqs+food)=",sum(wc(x) for x in parts), "sections-only=", sum(wc(x) for x in []) )
    print(txt)
