# 7b2g2: our own season's pitches through the bench: does the bench give the season's misses? Then one column at a time given MLB's.
from g2 import *; import subprocess
C='t v ff x z hx vz balls strikes R tR ext seen gap rx sw usual day fade move shape dvaa perc pext lean tsd ttop bs csd em esd own tm hit off batter pitcher relief soft read'.split()
D=pd.concat([pd.DataFrame(np.fromfile('/root/w/ours/in-m9-%d.f32'%s,'f4').reshape(-1,40).astype('f8'),columns=C).assign(yr=s) for s in (104,105)],ignore_index=True); D.to_pickle('/root/w/g2-in.pkl'); print(len(D))
MEAS.clear(); MEAS.update(json.load(open(ME+'/../r24-07b2g1l/out/meas-m9.json'))); Q0=setup(json.load(open('out/door-m8.json'))); Q0={**Q0,'levers':{**B1,**Q0['levers']}}
Q0['time']['hand']=.13
def go(a,seed=3,q=Q0):
    os.makedirs(W,exist_ok=True)
    for i,x in enumerate(np.array_split(a[C[:16]].values.astype('f4'),4)): x.tofile('%s/in%d.f32'%(W,i))
    return run({**q,'seed':seed},'own')
row=lambda n,m,t:print('%-44s %s all %.2f'%(n,T([100*(m[t==j]).mean() for j in range(8)],'%6.2f'),100*m.mean()))
t=D.t.values.astype(int); row('the seasons themselves',(D.hit==0).values,t); e=go(D); row('the bench on those pitches',(e.r==0).values,t)
print('timing 10 50 90, four-seam: season %s bench %s | change %s %s'%tuple(T(np.quantile(v,[.1,.5,.9]),'%.1f') for v in (D.tm[t==0],e.tm[t==0],D.tm[t==6],e.tm[t==6]))); print(Q0['time'])
M=real(); m=M.sample(len(D),random_state=3).reset_index(drop=True)
print('ours | MLB, by kind: means'); 
mm=dict(ext=m.ext,rx=m.release_pos_x*np.where(m.p_throws=='R',1,-1),ff=m.ff.fillna(m.fb),gap=m.gap,seen=m.seen); oo=dict(ext=D.ext,rx=D.rx*np.where(D.tR==1,1,-1),ff=D.ff,gap=D.gap,seen=D.seen)
for k in mm: print('  %-5s %s | %s'%(k,T([oo[k][t==j].mean() for j in range(8)],'%7.3f'),T([mm[k][(m.t==j).values].mean() for j in range(8)],'%7.3f')))
