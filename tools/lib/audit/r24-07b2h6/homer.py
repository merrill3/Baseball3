# 7b2h6 (602), 1c: does Savant's distance read the same on a homer and on the same ball that stays in? Park against park at one direction and one expected distance; the expected distance is our flight's, which knows no outcome. Controls: made worlds in our parks: nothing put in; balls that stay in read 5 ft up; homers written 4 ft long.   python3 -W ignore homer.py
from lib6 import *
def iv(x,parts=6):
    x=x.reset_index(drop=True); x['b']=(x.f//7.5).astype(int); gp=np.random.default_rng(4).integers(0,parts,len(x)); z=np.full(len(x),np.nan); gr=np.arange(300,460,2.); sg=lambda t:1/(1+np.exp(-t/9.))
    for q in range(parts):
        o=x[gp!=q]; i=x[gp==q]; L={}
        for k,v in o.groupby(['k','b']):
            if len(v)>=25: pr=sg(v.e.values[None,:]-gr[:,None]).clip(1e-3,1-1e-3); L[k]=gr[np.argmax((np.log(pr)*v.h.values+np.log(1-pr)*(1-v.h.values)).sum(1)-((gr-385)/60)**2)]
        F=np.array([L.get(t,np.nan) for t in zip(i.k,i.b)]); z[gp==q]=sg(i.e.values-F)
    x['z']=z; x=x[np.isfinite(z)]; fe=x.k.astype(str)+(x.f//30).astype(str); dm=lambda v:v-v.groupby(fe).transform('mean'); s=pd.concat([pd.get_dummies((x.e//5).astype(int),dtype=float),pd.get_dummies(x.b*1000+(x.e//10).astype(int),dtype=float),pd.get_dummies((x.la0//3).astype(int)*100+(x.p//15).astype(int),dtype=float),pd.get_dummies((x.ev0//3).astype(int),dtype=float),pd.get_dummies(x.y*10+x.L,dtype=float)],axis=1); s=s.loc[:,(s.sum()>30).values]; W=dm(s).values if False else np.column_stack([dm(s.iloc[:,i]).values for i in range(s.shape[1])]); P=lambda a:a-W@np.linalg.lstsq(W,a,rcond=None)[0]
    Y,E,Z=P(dm(x.r).values),P(dm(x.h).values),P(dm(x.z).values); b=(Z@Y)/(Z@E); u=Y-b*E; put=np.nan
    if 'del' in x: put=(Z@P(dm(x['del']).values))/(Z@E)
    return b,np.sqrt(((Z*u)**2).sum())/abs(Z@E),len(x),put
d=pd.read_pickle(TMP+'/pair.pkl'); d=d[(d.park!='COL')&(d.ev0>=90)&d.la0.between(18,42)&d.yard.between(320,430)].reset_index(drop=True); d['e']=d.yard; R={'nothing put in':[],'balls that stay in read 5 ft up':[],'homers written 4 ft long':[]}
for s in range(6):
    o=fly(draws(d,60+s),'ho',parks=1,seed=60+s); x=d.assign(k=o.k1,h=o.hr1); base=(o.r-d.yard).clip(-60,60)
    for n,t in (('nothing put in',0*o.r),('balls that stay in read 5 ft up',(o.r5-o.r)*(1-o.hr1)),('homers written 4 ft long',4*o.hr1)): R[n].append(iv(x.assign(r=base+t,**{'del':t})))
print('feet a homer reads longer than the same ball that stays in (error)'); [print('  made world, %-34s %+5.2f (%.2f, six worlds) | true at these fences %+5.2f'%(n,np.mean([a[0] for a in v]),np.std([a[0] for a in v],ddof=1)/np.sqrt(6),np.mean([a[3] for a in v]))) for n,v in R.items()]
x=d.assign(k=d.park,h=d.hr*1.,r=d.B.clip(-60,60))
for n,m in (('all',x.y>0),('2024',x.y==2024),('2025',x.y==2025),('2026',x.y==2026),('launch 18 to 27',x.la0<28),('launch 28 to 42',x.la0>=28)): b=iv(x[m]); print('  MLB %-20s %+5.2f (%.2f) | %d balls'%(n,*b[:3]))
