import json,sys
R=[json.loads(l) for l in open(sys.argv[1])]
for d in range(1,6):
  print('=== DM',d)
  for r in sorted([r for r in R if r['dm']==d],key=lambda r:r['seed']):
    print(r['seed'],'|',r['reply'].replace('\n',' ')[:int(sys.argv[2]) if len(sys.argv)>2 else 9999])
