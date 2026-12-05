import json,sys
d=json.load(open(sys.argv[1]))
out=[]
for k,v in d.items():
  if k in ('review','photos','keywords'): continue
  if k=='sections':
    for i,s in enumerate(v):
      out.append(f"\n## [{i}] {s.get('title')}" + (f"  (asOf: {s.get('asOf')})" if s.get('asOf') else ''))
      for kk,vv in s.items():
        if kk in('title','paragraphs','asOf'):continue
        out.append(f"  <{kk}>: {json.dumps(vv,ensure_ascii=False)}")
      for p in s.get('paragraphs',[]): out.append(p if isinstance(p,str) else json.dumps(p,ensure_ascii=False)); out.append('')
  elif k=='sources':
    out.append(f"\n# sources ({len(v)})")
    for s in v: out.append(' - '+json.dumps(s,ensure_ascii=False)[:250])
  else:
    out.append(f"\n# {k}: "+(v if isinstance(v,str) else json.dumps(v,ensure_ascii=False,indent=1)))
print('\n'.join(out))
