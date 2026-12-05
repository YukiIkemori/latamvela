import json,sys
d=json.load(open(sys.argv[1]))
skip={'review','photos','sources','coordinates','keywords','related','searchIntent'}
def show(k,v,ind=''):
    if isinstance(v,str): print(f"{ind}[{k}] {v}")
    elif isinstance(v,list):
        for i,x in enumerate(v): show(f"{k}.{i}",x,ind)
    elif isinstance(v,dict):
        for kk,vv in v.items(): show(f"{k}.{kk}",vv,ind)
    else: print(f"{ind}[{k}] {v}")
for k,v in d.items():
    if k in skip: continue
    show(k,v)
