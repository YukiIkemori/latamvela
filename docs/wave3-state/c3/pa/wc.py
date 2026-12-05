import json,sys,re
def strs(x):
    if isinstance(x,str): yield x
    elif isinstance(x,list):
        for i in x: yield from strs(i)
    elif isinstance(x,dict):
        for k,v in x.items():
            if k in ('url','href','id','image','src','slug','asOf','checkedOn','link'): continue
            yield from strs(v)
def wc(x): return sum(len(re.findall(r"[A-Za-z0-9][\w'’.,$%-]*",s)) for s in strs(x))
for p in sys.argv[1:]:
    d=json.load(open(p))
    sec=wc([s.get('paragraphs',[]) for s in d.get('sections',[])]) + wc([s.get('title') for s in d['sections']])
    other_sec=wc([{k:v for k,v in s.items() if k not in('paragraphs','title')} for s in d['sections']])
    print(p.split('/')[-1], 'intro+answer',wc([d.get('intro'),d.get('answer')]),'sections',sec,'sec-other',other_sec,'faqs',wc(d.get('faqs',[])),'food',wc(d.get('food',[])),'hotelBases',wc(d.get('hotelBases',[])), [k for s in d['sections'] for k in s if k not in ('title','paragraphs')][:10])
