# What is missing on balls in the air: our balls, or our fielders?  MLB's hits, what MLB's hitters would get on OUR balls (like exit speed, launch and direction), and what we get.   python3 -I airsplit.py NAME=DIR,DIR..
# Fair balls hit 8 degrees and up; a landing side is needed, so MLB balls without a plotted spot are left out.
import sys,glob,numpy as np,pandas as pd; from scipy.spatial import cKDTree
W='inplay stand events launch_speed launch_angle hc_x hc_y home_team'.split(); K=['single','double','triple','home_run']
def load(ps):
    o=[]
    for p in ps:
        d=pd.read_csv(p,sep='\t',usecols=lambda c:c in W+['spray','bunt'],low_memory=False); d=d[pd.to_numeric(d.bunt,errors='coerce')!=1]
        for c in W[3:7]: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
        o.append(d[pd.to_numeric(d.inplay,errors='coerce')==1].dropna(subset=W[3:5]))
    d=pd.concat(o,ignore_index=True); g=pd.to_numeric(d.spray,errors='coerce').astype(float) if 'spray' in d else np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y)); d['pull']=np.where(d.stand=='L',g,-g); d['ev']=d.launch_speed; d['la']=d.launch_angle
    return d
M=load(sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*'))); M=M[M.home_team!='COL']; m=M[M.la.between(8,85)].dropna(subset=['pull']); T=cKDTree(np.c_[m.ev,m.la*1.2,m.pull*.4]); H=np.column_stack([m.events.eq(k) for k in K]).astype(float)
B=(8,15,20,25,30,35,40,50,85)
for x in sys.argv[1:]:
    n,_,f=x.partition('='); d=load([p for q in f.split(',') for p in sorted(glob.glob(q+'/pitches-*'))]); print(n,'fair balls',len(d),'MLB',len(M)); d0=d; d=d[d.la.between(8,85)].dropna(subset=['pull']); i=T.query(np.c_[d.ev,d.la*1.2,d.pull*.4],k=12)[1]; E=H[i].mean(1); O=np.column_stack([d.events.eq(k) for k in K]).astype(float)
    print('launch    share MLB ours | singles: MLB, MLB on our balls, ours | homers: the same | doubles: the same | exit speed 10 25 50 75 90: MLB / ours')
    for a,b in zip(B,B[1:]):
        k=((m.la>=a)&(m.la<b)).values; j=((d.la>=a)&(d.la<b)).values; f=lambda c:'%5.1f %5.1f %5.1f'%(100*H[k,c].mean(),100*E[j,c].mean(),100*O[j,c].mean()); q=lambda v:' '.join('%3.0f'%t for t in np.percentile(v,[10,25,50,75,90]))
        print('%2d to %2d   %4.1f %4.1f | %s | %s | %s | %s / %s'%(a,b,100*k.sum()/len(M),100*j.sum()/len(d0),f(0),f(3),f(1),q(m.ev[k]),q(d.ev[j])))
    # per 100 fair balls: the balls' part and the field's part, 20 degrees up
    k=(m.la>=20).values; j=(d.la>=20).values
    for c,t in((0,'singles'),(1,'doubles'),(3,'homers')): u,v,w=100*H[k,c].sum()/len(M),100*E[j,c].sum()/len(d0),100*O[j,c].sum()/len(d0); print('20 up, for 100 fair balls, %-8s MLB %.2f | MLB on our balls %.2f | ours %.2f | the balls %+.2f, the field %+.2f'%(t,u,v,w,v-u,w-v))
