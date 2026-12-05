import json,sys,re
def w(s): return len(re.findall(r"[A-Za-zÀ-ÿ0-9][^\s|]*",s))
for f in sys.argv[1:]:
    d=json.load(open(f))
    body=w(d.get('intro',''))+w(d.get('answer',''))
    secs=sum(w(p) for s in d['sections'] for p in s.get('paragraphs',[])+s.get('bullets',[])+[s.get('title','')])
    faqs=sum(w(x['q'])+w(x['a']) for x in d.get('faqs',[]))
    food=sum(w(str(v)) for x in d.get('food',[]) for v in x.values())
    print(f.split('/')[-1], 'intro+answer',body,'sections',secs,'faqs',faqs,'food',food,'TOTAL(body+faq)',body+secs+faqs)
