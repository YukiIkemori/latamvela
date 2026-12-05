import json,sys,re
def walk(x,out):
    if isinstance(x,str): out.append(x)
    elif isinstance(x,list):
        for i in x: walk(i,out)
    elif isinstance(x,dict):
        for k,v in x.items():
            if k in ('photos','sources','review','related','keywords','url','link','href','id','image','checkedOn','source','sourceUrl'): continue
            walk(v,out)
for p in sys.argv[1:]:
    d=json.load(open(p))
    keys=[k for k in d if k not in ('photos','sources','review','related','keywords')]
    txt=[]
    for k in ('intro','answer','sections','faqs','food'):
        if k in d: walk(d[k],txt)
    wc=sum(len(re.findall(r"\S+",t)) for t in txt)
    print('=====',p,'WORDS(intro+answer+sections+faqs+food)=',wc)
    for k in keys:
        if k=='sections':
            for i,s in enumerate(d[k]):
                print(f'\n## [{i}]',s.get('title'))
                for kk,vv in s.items():
                    if kk=='title':continue
                    if kk=='paragraphs':
                        for para in vv: print('  ',para)
                    else: print('  <',kk,'>',json.dumps(vv,ensure_ascii=False))
        else:
            print(f'\n# {k}:',json.dumps(d[k],ensure_ascii=False,indent=0) if not isinstance(d[k],str) else d[k])
    print('# sources count',len(d.get('sources',[])))
