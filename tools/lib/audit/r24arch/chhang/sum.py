import json,glob,numpy as np,sys
W='/tmp/claude-0/s/436410762147/scratchpad/hang'
a=json.load(open(W+'/M/tools/lib/audit/r21f-targets.json'))['hanger']; b=json.load(open('/home/user/Baseball3/tools/lib/audit/r21f-targets.json'))['hanger']; H={**a,**b}
for t in ('all','FF','SI','FC','SL','CU','CH','FS'):
  o=[]
  for k in ('rvHeld','rv'):
    x=[(H[y][t][k],(H[y][t][k+'Ci'][1]-H[y][t][k+'Ci'][0])/3.92) for y in sorted(H) if t in H[y]]
    w=np.array([1/s**2 for _,s in x]); v=np.array([m for m,_ in x]); m=(w*v).sum()/w.sum(); s=w.sum()**-.5
    o.append(f"{k} {len(x)} seasons {m:.2f} [{m-1.96*s:.2f}, {m+1.96*s:.2f}] ("+' '.join(f'{i:.2f}' for i in v)+')')
  print(t,' | '.join(o))
for w in ('1','0.5','0'):
  f=sorted(glob.glob(f'{W}/out/w{w}-*.json')); 
  if not f: continue
  J=[json.load(open(x)) for x in f]; g=lambda fn:np.array([fn(j) for j in J]); r=lambda x:f"{x.mean():.3f}±{x.std(ddof=1)/len(x)**.5 if len(x)>1 else 0:.3f}"
  ch=g(lambda j:100*sum(u['wh'] for u in j['units'] if u['t']=='CH')/sum(u['sw'] for u in j['units'] if u['t']=='CH'))
  print('dial',w,len(J),'CH hang',r(g(lambda j:j['hanger']['CH'])),'all',r(g(lambda j:j['hanger']['all'])),'CH whiff',r(ch),'runs',r(g(lambda j:j['line']['league.runs'])),'K',r(g(lambda j:j['line']['league.k_pct'])),'whiff',r(g(lambda j:j['line']['whiff'])), 'CH mix',r(g(lambda j:j['line']['mix']['CH'])))
