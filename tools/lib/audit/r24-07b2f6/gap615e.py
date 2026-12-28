# 7b2f6j (615): the bat that matches MLB, made by weighting our own balls, read four ways: weights found on exact directions or on Savant's writing; through as played in the season, tossed exactly, tossed as written. The control: a known bat (our balls weighted to it) read by its Savant's writing only.   python3 -W ignore gap615e.py
from gap615b import *
DS={a:pd.read_pickle('/root/w/s6/%sS.pkl'%a) for a in ('g8','cA')}; X4=['R','g','ev','la']
def ball(d,seed=3): r=np.random.default_rng(seed); return pd.DataFrame(dict(i=np.arange(len(d)),ev=d.ev.values,la=d.la.values+r.uniform(-.05,.05,len(d)),g=d.g.values,R=(d.L.values==0)*1,y=d.seed.values,t=d.had.between(6,8).values*1.))
def T2(f,n): i,t=T(f); return np.bincount(i,t,n),np.bincount(i,minlength=n)
def pr(w,t,n): return 1000*np.sum(w*t)/np.sum(w*n)
if __name__=='__main__':
  for a in ('g8','cA'):
      E,Sv=ball(D[a]),ball(DS[a]); n=len(E); tt={'as played':(E.t.values,np.ones(n))}; 
      for nm,f in (('tossed exactly','v0-%sO'%a if a=='g8' else 'v0-%sF'%a),('tossed as written','v0-%sSO'%a)): tt[nm]=T2(f,n)
      sh=lambda w:' | '.join('%s %.1f'%(k,pr(w,*v)) for k,v in tt.items()); print(a,'(tossed exactly with %s starts) as it is:'%('our' if a=='g8' else 'MLB\'s'),sh(np.ones(n)))
      for y in ((2024,2025),(2026,)):
          A=mlb('v0-O',y).drop_duplicates('i'); we,ws=wt(E,A,X4),wt(Sv,A,X4); print('  bat matched to MLB\'s',y,'on exact directions (610\'s way):',sh(we)); print('  bat matched on Savant\'s writing, both lists alike:',sh(ws),flush=True)
          if a=='g8' and len(y)==2:   # known bat: K = our balls drawn by ws; its written list only is shown; weights found again from it
              r=np.random.default_rng(4); h=E.y.values<547; p=np.where(h,ws,0); k=r.choice(n,60000,p=p/p.sum()); K=Sv.iloc[k].assign(i=np.arange(60000)); KE=E.iloc[k]; o=Sv[~h].reset_index(drop=True); oE=E[~h].reset_index(drop=True); o['i']=oE['i']=np.arange(len(o)); w1=wt(o,K,X4); w2=wt(oE,K,X4); print('  control, a known bat: as played it lets %.1f (its half as it is %.1f); the other half %.1f, laid on its written list, written alike %.1f, exact against written %.1f'%(1000*KE.t.mean(),1000*E.t[h].mean(),1000*oE.t.mean(),1000*np.average(oE.t,weights=w1),1000*np.average(oE.t,weights=w2)),flush=True)
