# 7b2f6b (573), 1 and 5: how the 15 ft cells sit: Savant's own whole-foot distance against the one worked from the cells, for every slip of the centering; the spots against the positioning pages; and why plays drop out of the join.   python3 -W ignore cells.py [YEARS=2026]
import sys,json,glob,numpy as np,pandas as pd; from scipy.optimize import minimize
YR=next((tuple(map(int,a[6:].split(','))) for a in sys.argv if a[:6]=='YEARS='),(2024,2025)); P=[10,25,50,75,90]; f=lambda v:' '.join('%+5.1f'%x for x in v)
d=pd.read_pickle('/root/w/oaa.pkl'); d=d[d.y.isin(YR)].dropna(subset=['sx','sy','ix','iy','ft']); r=np.random.default_rng(1); print(YR,'plays',len(d),'| share of distances by last digit',np.bincount(d.ft.astype(int)%10,minlength=10)*100//len(d))
# the distance only sees point less start, so a slip shared by both cancels: read the difference d = (slip of the point) - (slip of the start), by the way he went
X,Y=(d.ix-d.sx).values,(d.iy-d.sy).values; U=r.uniform(-7.5,7.5,(4,len(d))); 
def loss(p,k): return np.abs(np.quantile(np.hypot(X[k]+p[0]+U[0][k]-U[1][k],Y[k]+p[1]+U[2][k]-U[3][k]),np.linspace(.02,.98,49))-np.quantile(d.ft.values[k],np.linspace(.02,.98,49))).mean()
for t,k in (('all but Back',d.way.values!='Back'),('In',d.way.values=='In'),('Lateral-1B',d.way.values=='Lateral-1B'),('Lateral-3B',d.way.values=='Lateral-3B'),('Back',d.way.values=='Back')):
    c=np.hypot(X[k]+U[0][k]-U[1][k],Y[k]+U[2][k]-U[3][k])-d.ft.values[k]; print('%-12s n %6d cells spread out less the file, ft %s mean %+.2f'%(t,k.sum(),f(np.percentile(c,P)),c.mean()))
# regression: ft against X, Y directions when the move is mostly one way: slip along that way
for t,k in (('straight in  (|dx|<=0, dy<=-30)',(X==0)&(Y<=-30)),('straight back(|dx|<=0, dy>=30)',(X==0)&(Y>=30)),('to +x        (dy=0, dx>=30)',(Y==0)&(X>=30)),('to -x        (dy=0, dx<=-30)',(Y==0)&(X<=-30))):
    q=np.hypot(X[k],Y[k])-d.ft.values[k]; print('  %-34s n %5d cell middles less the file %s mean %+.2f'%(t,k.sum(),f(np.percentile(q,P)),q.mean()))
# absolute slip: starts against the positioning pages (averages weighted by n), by position and batter's side
L=[]
for y in YR:
    for g in glob.glob('/root/w/pos/p-%d-*.json'%y):
        _,_,b,fb,sh=g.split('/')[-1][:-5].split('-')
        for x in json.load(open(g))['positionData']: L.append((y,b,int(fb),x['pos_id'],float(x['n']),float(x['avg_norm_start_pos_x']),float(x['avg_norm_start_pos_y'])))
q=pd.DataFrame(L,columns='y b fb pos n x y_'.split()); q=q[q.pos.astype(str).isin(list('3456'))]; q['pos']=q.pos.astype(int); print('spots: cell value less the page, x and y, ft (plays: every infield play, page: every pitch or plate appearance)'); T=[]
for p in (3,5,6,4):
    for b in 'RL':
        z=q[(q.pos==p)&(q.b==b)]; a=d[(d.pos==p)&(d.side==b)]; w=z.n; T.append((a.sx.mean()-np.average(z.x,weights=w),a.sy.mean()-np.average(z.y_,weights=w),len(a))); print('  %d %s page %.1f %.1f | cells as written %.1f %.1f | less %+.1f %+.1f'%(p,b,np.average(z.x,weights=w),np.average(z.y_,weights=w),a.sx.mean(),a.sy.mean(),*T[-1][:2]))
T=np.array(T); print('  so the middle of a cell is its number plus x %+.1f y %+.1f (plain mean of the eight; ours +7, -6.5)'%(-T[:,0].mean(),-T[:,1].mean()))
