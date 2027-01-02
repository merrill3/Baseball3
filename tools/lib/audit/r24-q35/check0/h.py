import numpy as np,pandas as pd
CUT=[17.8,24.0,28.4,32.9,39.6]
a=pd.read_pickle('slim.pkl'); a=a[~a.bunt&~a.col].copy()
need=['ad','aa','bs','ins','la','ev','dep','mph','ix']; a=a[a[need].notna().all(axis=1)&(a.hc|a.foul)].copy()
a['u']=a.la-a.aa; a['h']=100.*(a.ev>=95); a['lost']=(1-a.ev/(1.23*a.bs+.2116*a.mph)).clip(0,.7); a['b']=np.digitize(a.dep,CUT)
fair=a[~a.foul]; t=np.percentile(fair.ins,[100/3,200/3]); a['side']=np.digitize(a.ins,t); fair=a[~a.foul]
print('fair tracked',len(fair),'fouls tracked with ev',int(a.foul.sum()),'tercile cuts',t.round(3))
def reg(q,X,y,fe):
    g=pd.factorize(pd.MultiIndex.from_arrays(fe))[0]; Z=pd.DataFrame(np.column_stack([X,y])); Z=(Z-Z.groupby(g).transform('mean')).values
    X,y=Z[:,:-1],Z[:,-1]; A=np.linalg.pinv(X.T@X); b=A@X.T@y; e=y-X@b; S=pd.DataFrame(X*e[:,None]).groupby(q.who.values).sum().values; return b,np.sqrt(np.diag(A@S.T@S@A))
def cell(q): return [np.round(q.bs/3),np.round(q.mph/4),np.round(q.u/5)]
def b23(q,y='h'):
    X=np.column_stack([(q.b==0),q.b.isin([1,2]),(q.b==4),(q.b==5)]).astype(float); b,s=reg(q,X,q[y].values,cell(q)); return b[1],s[1]
SN=['out','mid','in']
for nm,f in (('low',lambda d:d[d.la<10]),('10-25',lambda d:d[(d.la>=10)&(d.la<25)])):
    for lab,d in (('FAIR',fair),('FAIR+FOUL',a)):
        q=f(d); print('H1/2 %s %s bands2+3 less 4 (h):'%(nm,lab),' | '.join('%s %+.1f (%.1f) n %d'%(SN[s],*b23(q[q.side==s]),(q.side==s).sum()) for s in (0,1,2)),'| all %+.1f (%.1f)'%b23(q))
    q=f(a); print('   foul share of touched (of 100) by band, out:',' '.join('%.0f'%(100*q[(q.side==0)&(q.b==j)].foul.mean()) for j in range(6)),'| in:',' '.join('%.0f'%(100*q[(q.side==2)&(q.b==j)].foul.mean()) for j in range(6)))
# all launches, fair+foul, no turn cell (turn depends on la): speeds held only
for lab,d in (('FAIR',fair),('FAIR+FOUL',a)):
    r=[]
    for s in (0,2):
        q=d[d.side==s]; X=np.column_stack([(q.b==0),q.b.isin([1,2]),(q.b==4),(q.b==5)]).astype(float); b,se=reg(q,X,q.h.values,[np.round(q.bs/3),np.round(q.mph/4)]); r.append('%s %+.1f (%.1f)'%(SN[s],b[1],se[1]))
    print('H2b all launches, speeds held only, %s:'%lab,' | '.join(r))
# H3 depth profile from own peak, by side; low fair; 3-inch depth bins 12..48
print('H3 low fair: hard share (held) by 3-in depth bin relative to the side\'s own best bin; and speed lost x100')
ed=np.arange(12,49,3)
for y in ('h','lost100'):
  for s in (0,1,2):
    q=fair[(fair.la<10)&(fair.side==s)&(fair.dep>=12)&(fair.dep<48)].copy(); q['lost100']=100*q.lost; k=np.digitize(q.dep,ed)-1
    X=np.column_stack([(k==j) for j in range(1,12)]).astype(float); b,_=reg(q,X,q[y].values,cell(q)); b=np.insert(b,0,0); sm=np.convolve(b,[.25,.5,.25],'same'); sm[0]=b[0]; sm[-1]=b[-1]; p=int(np.argmax(sm) if y=='h' else np.argmin(sm))
    X=np.column_stack([(k==j) for j in range(12) if j!=p]).astype(float); b,se=reg(q,X,q[y].values,cell(q)); b=np.insert(b,p,0); se=np.insert(se,p,0)
    print('  %s %-3s best bin starts %d in | rel. to best at -12 -9 -6 -3 0 +3 +6 +9:'%(y,SN[s],ed[p]),' '.join(('%+.1f(%.1f)'%(b[p+o],se[p+o]) if 0<=p+o<12 else 'na') for o in (-4,-3,-2,-1,0,1,2,3)),'| mean dep %.1f'%q.dep.mean())
# H4 ridge: per band quadratic of lost on ix in 27..48, min value; batter bootstrap
q=fair[(fair.la<10)&(fair.ix>=27)&(fair.ix<=48)]
def best(g):
    out=[]
    for j in range(6):
        x=g.ix.values[g.b.values==j]; yv=g.lost.values[g.b.values==j]; c=np.polyfit(x,yv,2); xb=np.clip(-c[1]/(2*c[0]),27,48) if c[0]>0 else 27; out+= [xb,np.polyval(c,xb)]
    return np.array(out)
base=best(q); gi=q.groupby('who').indices; ids=np.array(list(gi)); rng=np.random.default_rng(3); R=np.array([best(q.iloc[np.concatenate([gi[k] for k in rng.choice(ids,len(ids))])]) for _ in range(40)])
print('H4 low fair: best ix by band',' '.join('%.1f(%.1f)'%(base[2*j],R[:,2*j].std()) for j in range(6)),'\n   lost at own best x100',' '.join('%.1f(%.1f)'%(100*base[2*j+1],100*R[:,2*j+1].std()) for j in range(6)))
dd=lambda v:(v[...,3]+v[...,5])/2-v[...,7]; print('   bands 2+3 mean less band 4, lost at own best x100: %+.2f (%.2f); band 5 less band 4 %+.2f (%.2f)'%(100*dd(base),100*dd(R).std(),100*(base[9]-base[7]),100*(R[:,9]-R[:,7]).std()))
for lab,g in (('RHB',q[q.R]),('LHB',q[~q.R]),('2024',q[q.y==2024]),('2026',q[q.y==2026])): v=best(g); print('   %s best ix'%lab,' '.join('%.1f'%v[2*j] for j in range(6)),'| lost x100',' '.join('%.1f'%(100*v[2*j+1]) for j in range(6)))
