import json,sys,re
def text(d):
    out=[]
    for k in ('title','description','intro','answer'):
        if d.get(k): out.append(d[k])
    for s in d.get('sections',[]):
        out.append(s.get('title',''))
        out+=s.get('paragraphs',[]); out+=s.get('bullets',[])
    for f in d.get('faqs',[]): out+=[f['q'],f['a']]
    return out
for p in sys.argv[2:]:
    d=json.load(open(p)); t=text(d)
    # body only words: intro, answer, sections, faqs
    body=[d.get('intro',''),d.get('answer','')]
    for s in d.get('sections',[]): body+= [s.get('title','')]+s.get('paragraphs',[])+s.get('bullets',[])
    for f in d.get('faqs',[]): body+=[f['q'],f['a']]
    wc=len(re.findall(r"\S+"," ".join(body)))
    print("=====",p, "words:",wc, "sections:",len(d.get('sections',[])), "hotelBases" in d, "food" in d)
    if sys.argv[1]=='full':
        print("\n\n".join(t))
