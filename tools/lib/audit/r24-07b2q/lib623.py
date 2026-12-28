# 7b2q: MLB's plays (mlbq.py) and ours (rec623.js) in one shape.
import pandas as pd,numpy as np,glob
C='play outs occ pos x y T0 ev la sp L inning diff m1 m2 m3 m4 two2 two3 two4 choice fout nout code e1 e2 e3 vb v1 v2 v3 ran dive c2 c3 c4 c1 park ready tb arm spare'.split()
MTL=None
def ours(a,S,D='/root/w/r623'):
    o=[]
    for s in S: d=pd.DataFrame(np.fromfile('%s/%s-%d.gb'%(D,a,s),'f4').reshape(-1,42).astype('f8'),columns=C); d['seed']=s; o.append(d)
    d=pd.concat(o,ignore_index=True); d=d[d.la<9.5].copy(); import json,os; d=d[~d.park.isin(PK)]
    d['who']=d.occ.map({1:'1',3:'12',5:'13',7:'123'}); d['nout']=d.nout.astype(int); d['pos']=d.pos.astype(int); d['two']=d.nout>1
    # as MLB's words have it: errors out; safe with no out on a throw to first an infield hit (out), on a throw elsewhere a fielder's choice with none out
    d['first']=np.where(d.nout==0,0,np.where((d.fout==0)&(d.nout>0),1,d.choice)).astype(int); d=d[(d.code!=4)&~((d.nout==0)&(d.choice==1))]
    r=np.random.default_rng(5); g=d.pos.between(3,6); X=np.round(d.x/15)*15+r.uniform(-7.5,7.5,len(d)); Y=np.round((d.y-.5)/15)*15+.5+r.uniform(-7.5,7.5,len(d)); d['wx']=np.where(g,X,d.x); d['wy']=np.where(g,Y,d.y); d['b']=d.L; return d.reset_index(drop=True)
def mlb():
    q=pd.read_pickle('/root/w9/q623.pkl').reset_index(); c=pd.read_pickle('/root/w9/lowc623.pkl').drop_duplicates('ab').set_index('ab'); j=q.ab.map(c.how).fillna(0); r=np.random.default_rng(6)
    k=q.ab.isin(c.index)&(j>0)&(j<3); wx,wy=(q.hc_x-126)*2.375,(205-q.hc_y)*2.375; q['px'],q['py']=wx,wy; q['how']=j; q['wx']=np.where(k,q.ab.map(c.cx)+r.uniform(-7.5,7.5,len(q)),wx); q['wy']=np.where(k,q.ab.map(c.cy)+r.uniform(-7.5,7.5,len(q)),wy)
    q['b']=(q.stand=='L')*1.; V=pd.concat([pd.read_csv(f,encoding='utf-8-sig').assign(y=int(f[-8:-4])) for f in glob.glob('/root/w/sprint-*.csv')]).drop_duplicates(['player_id','y']).set_index(['player_id','y']).sprint_speed
    f=lambda c:V.reindex(pd.MultiIndex.from_arrays([q[c],q.y])).values
    q['vb']=f('batter'); q['v1']=f('on_1b'); q['v2']=f('on_2b'); q['v3']=f('on_3b'); q['two']=q.nout>1; q['pos']=q.pos.astype(int); return q
PK=[]
def parks():
    import subprocess; t=subprocess.run(['node','-e',"const {loadCore}=require('/root/w/copy623/tools/lib/load.js');const B=loadCore();console.log(B.teams.list.findIndex(t=>t.city==='Montreal'))"],capture_output=True,text=True).stdout; PK.append(int(t))
parks()
S4=('1','12','13','123')
def row(x): n=max(len(x),1); return [100*(x['first']==b).mean() for b in (4,3,2,1,0)]+[100*x.two.mean()]
