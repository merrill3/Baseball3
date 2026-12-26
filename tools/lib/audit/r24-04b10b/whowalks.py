# Which habits turn MLB's places into too many balls: on one set of places (an arm's paper), the share that end as balls with our hitters and umpire, with MLB's, and with one swapped; by count and by ring round the zone.
#   python3 -I whowalks.py RULED OURDIR,.. PAPER.tsv.gz [YEARS]
import pandas as pd,numpy as np,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from season10b import read,sw
FAM={'FF':0,'SI':1,'FC':1,'SL':2,'ST':2,'CU':3,'CH':4,'FS':4}
def prep(d):
    d=d[d.plate_x.notna()&d.plate_z.notna()&(d.balls<4)&(d.strikes<3)]; d=d.assign(t=d.pitch_type.replace({'KC':'CU','CS':'CU','SV':'ST'})); d=d[d.t.isin(list(FAM))].copy(); i=np.where(d.stand=='R',-d.plate_x,d.plate_x); d['b']=np.clip(np.floor((i+2.4)/.2),0,23).astype(int)*28+np.clip(np.floor((d.plate_z+.4)/.2),0,27).astype(int); d['f']=d.t.map(FAM); d['k']=(d.balls*3+d.strikes).astype(int); return d
def tabs(d):
    s=sw(d).values.astype(float); cs=(d.description=='called_strike').values.astype(float); n=np.zeros((672,5,12)); S=n.copy(); np.add.at(n,(d.b,d.f,d.k),1); np.add.at(S,(d.b,d.f,d.k),s); p0=S.sum((1,2))/np.maximum(n.sum((1,2)),1); p1=(S.sum(1)+15*p0[:,None])/(n.sum(1)+15); p2=(S.sum(2)+15*p0[:,None])/(n.sum(2)+15); lo=lambda p:np.log(np.clip(p,.005,.995)/(1-np.clip(p,.005,.995))); pr=1/(1+np.exp(-(lo(p1)[:,None,:]+lo(p2)[:,:,None]-lo(p0)[:,None,None]))); SW=(S+15*pr)/(n+15)
    tk=1-s; m=np.zeros((672,12)); C=m.copy(); np.add.at(m,(d.b,d.k),tk); np.add.at(C,(d.b,d.k),cs); c0=C.sum(1)/np.maximum(m.sum(1),1); return SW,(C+15*c0[:,None])/(m+15)
R=read(sys.argv[1]); R=R[R.y.str[:4].isin(sys.argv[4].split(','))] if len(sys.argv)>4 else R; M,O=tabs(prep(R)),tabs(prep(read(sys.argv[2]))); q=prep(pd.read_csv(sys.argv[3],sep='\t')); f=lambda s,c:((1-s[0][q.b,q.f,q.k])*(1-c[1][q.b,q.k]))
q['oo'],q['mm'],q['mo'],q['om']=f(O,O),f(M,M),f(M,O),f(O,M); e=np.hypot((q.plate_x.abs()-.83).clip(lower=0),np.maximum(1.6-q.plate_z,q.plate_z-3.5).clip(lower=0)); i=np.maximum(q.plate_x.abs()-.83,np.maximum(1.6-q.plate_z,q.plate_z-3.5)); q['ring']=pd.cut(np.where(e>0,e,i),[-9,-.25,0,.25,.5,1,9],labels=['heart','in .25','off .25','.25-.5','.5-1','past 1']); X=['oo','mm','mo','om']
print('pitches that end as balls, %, on the same places: our hitters and umpire | MLB\'s both | MLB\'s hitters, our umpire | our hitters, MLB\'s umpire'); w=q.groupby('k')[X].mean()*100
for k,r in w.iterrows(): print('  %d-%d  '%(k//3,k%3),' '.join('%5.1f'%v for v in r))
print('  all  ',' '.join('%5.1f'%v for v in q[X].mean()*100)); print('by ring (share of pitches; balls per 100 pitches of all: ours, MLB\'s, gap from hitters, gap from the umpire)')
for k,r in q.groupby('ring',observed=True): n=len(r)/len(q)*100; a=r[X].sum()/len(q)*100; print('  %-8s %5.1f | %5.2f %5.2f | %+.2f %+.2f'%(k,n,a.oo,a.mm,(a.oo-a.mo+a.om-a.mm)/2,(a.oo-a.om+a.mo-a.mm)/2))
x,z=q.plate_x.abs(),q.plate_z; off=np.select([z<1.6,z>3.5,x>.83],['below','above','side'],'in')
for k in ('below','above','side','in'): r=q[off==k]; a=r[X].sum()/len(q)*100; print('  %-6s %5.1f | %5.2f %5.2f | %+.2f %+.2f'%(k,100*len(r)/len(q),a.oo,a.mm,(a.oo-a.mo+a.om-a.mm)/2,(a.oo-a.om+a.mo-a.mm)/2))
