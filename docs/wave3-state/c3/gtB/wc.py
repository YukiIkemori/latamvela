import json,sys,re
def wc(s): return len(re.findall(r"\S+",s))
def coll(x,acc):
    if isinstance(x,str): acc.append(x)
    elif isinstance(x,list): [coll(y,acc) for y in x]
    elif isinstance(x,dict): [coll(v,acc) for k,v in x.items() if k not in ('src','url','license','link','address','id','asOf')]
for p in sys.argv[1:]:
    d=json.load(open(p))
    a=[d.get('intro',''),d.get('answer','')]; coll([s.get('paragraphs',[]) for s in d['sections']]+[s.get('title') for s in d['sections']],a)
    body=sum(wc(x) for x in a)
    tbl=sum(wc(x) for x in a if x.startswith('|'))
    f=[];coll(d.get('faqs',[]),f); fq=sum(wc(x) for x in f)
    fb=[];coll(d.get('food',[]),fb); fo=sum(wc(x) for x in fb)
    print(p.split('/')[-1], 'intro+answer+sections',body,'(tables',tbl,') faqs',fq,'foodbox',fo, 'keys-other', [k for k in d['sections'][0].keys()])
