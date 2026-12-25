# Balls at 20 to 35 degrees by side: share, exit speed, homers told; MLB's own balls, the arithmetic's.   SCR=../fo RULE=.. python3 side20.py FIT.json
from simjb import *
def tab(n,la,ev,p,w,pr=None):
    s=(la>=20)&(la<=35); print(n,'fair balls at 20 to 35: %.1f %%'%(100*(w*s).sum()/w.sum()))
    for a,b in((-46,-30),(-30,-15),(-15,0),(0,15),(15,25),(25,35),(35,46)): m=s&(p>=a)&(p<b); print('  %3d %3d share %4.1f | exit'%(a,b,100*(w*m).sum()/(w*s).sum()),' '.join('%.1f'%x for x in wq(ev[m],w[m]+1e-9,[10,25,50,75,90,97])),'| 95+ %.1f 103+ %.1f'%tuple(100*(w*m*(ev>=q)).sum()/(w*m).sum() for q in(95,103)),'| told homers %.1f'%(100*(w*m*pr(ev,la,p)).sum()/(w*m).sum()))
N,r=D15.table(); 
def pr(ev,la,p): k=D15.ix(ev,la,p); return np.where(N[k]>0,r[0][k]/np.maximum(N[k],1),0)
d=pd.read_pickle(S+'/m/dir15d.pkl'); d=d[d.fair&(d.pull.abs()<45)]; tab('MLB',d.launch_angle.values,d.launch_speed.values,d.pull.values,np.ones(len(d)),pr)
p=dict(E0); p.update(json.load(open(sys.argv[1]))); v=prep(C.rows()); o=play(v,p,json.load(open(os.environ['RULE']))); tab('ours',o['la'],o['ev'],o['pull'],o['fair'],pr)
