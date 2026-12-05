import json,sys
SKIP=('review','photos','sources','related','keywords','searchIntent','slug','modifiedAt','publishedAt','region','province','kind','hotelBases')
def walk(o,path,out):
    if isinstance(o,str): out.append((path,o))
    elif isinstance(o,dict):
        for k,v in o.items():
            if path=='' and k in SKIP: continue
            walk(v,path+'.'+k,out)
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,path+'[%d]'%i,out)
for f in sys.argv[1:]:
    d=json.load(open(f))
    out=[];walk(d,'',out)
    if '-c' in sys.argv[0:1]: pass
    print('=====',f,'words',sum(len(s.split()) for p,s in out))
    for p,s in out: print(p,'::',s)
