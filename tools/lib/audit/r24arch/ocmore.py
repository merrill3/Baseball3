# More from Open Command's targets: how pitchers differ, walks, tiredness, targets by count (state.md 523c).   python3 -I ocmore.py CACHE.pkl
import pandas as pd,numpy as np,sys
M=pd.read_pickle(sys.argv[1]); q0=M[M.n>=15].copy(); q0['eL']=np.nan; q0['eX']=np.nan
for t,i in q0.groupby('t').groups.items(): # the miss: place less what the glove explains
    q=q0.loc[i]; D=np.c_[q.gL,q.gX]
    for a in 'LX': q0.loc[i,'e'+a]=q['p'+a]-D@np.linalg.lstsq(D,q['p'+a],rcond=None)[0]
W=M.assign(e=M.events.notna()&(M.events!='')&(M.events!=' '),w=M.events=='walk').groupby(['y','pitcher'])[['e','w']].sum(); print('walk rate check %.3f'%(W.w.sum()/W.e.sum()))
print('pitchers (250+ of a type a year): log miss, true SD along / across, tie between the two, year to year; 5 20 50 80 95 % ft; walks with each (luck out)')
P={}
for t in ('FF','SI','SL','CU','CH'):
    g=q0[q0.t==t].groupby(['y','pitcher']).agg(L=('eL',lambda v:(v**2).mean()**.5),X=('eX',lambda v:(v**2).mean()**.5),n=('eL','size')); g=g[g.n>=250].join(W); g=g[g.e>=150]; g['r']=g.w/g.e; lu=(1/(2*g.n)).mean(); l,x=np.log(g.L),np.log(g.X); sl,sx=max(1e-9,l.var()-lu)**.5,max(1e-9,x.var()-lu)**.5; rel=max(.05,1-(g.r*(1-g.r)/g.e).mean()/g.r.var())**.5; cr=lambda a,sa:a.cov(g.r)/sa/g.r.std()/rel; u=l.unstack(0); v=x.unstack(0); yy=lambda z:np.mean([z[2024].corr(z[2025]),z[2025].corr(z[2026])]); P[t]=l
    print(t,len(g),'%.3f / %.3f, tie %.2f, years %.2f %.2f'%(sl,sx,l.cov(x)/sl/sx,yy(u),yy(v)),'| along',' '.join('%.2f'%z for z in g.L.quantile([.05,.2,.5,.8,.95])),'across',' '.join('%.2f'%z for z in g.X.quantile([.05,.2,.5,.8,.95])),'| walks %.2f %.2f'%(cr(l,sl),cr(x,sx)))
print('one pitcher, two types: tie of his long misses:',' '.join('%s-%s %.2f (%d)'%(a,b,P[a].corr(P[b]),len(P[a].index.intersection(P[b].index))) for a,b in (('FF','SL'),('FF','CU'),('FF','CH'),('FF','SI'))))
print('tiredness, same pitcher and game type: miss along / across by his pitch number, 1-15, 16-30, 31-50, 51-70, 71-85, 86+, pitchers with 70+ that day, against his own')
q0['mx']=q0.groupby(['game_pk','pitcher']).pc.transform('max'); d=q0[q0.mx>=80]
for t in ('FF','SL','CH'):
    q=d[d.t==t]; b=pd.cut(q.pc,[0,15,30,50,70,85,200]); b2=q.groupby(b,observed=True); print(t,' '.join('%.2f/%.2f'%((z.eL**2).mean()**.5,(z.eX**2).mean()**.5) for _,z in b2))
print('catcher targets by count, ft against his own 0-0 for that type and side: side (+ arm side), height; and the ball')
A=M.groupby(['y','pitcher','t','stand','p_throws','balls','strikes'])[['fx','fz','gx','gz','px','pz']].agg('mean'); N=M.groupby(['y','pitcher','t','stand','p_throws','balls','strikes']).size()
for t in ('FF','SI','SL','ST','CU','CH'):
    for same in (True,False):
        r=[]
        for b,s in ((1,1),(0,2),(2,0),(3,1),(3,2)):
            a=A.xs((t,b,s),level=('t','balls','strikes')); z=A.xs((t,0,0),level=('t','balls','strikes')); n=np.minimum(N.xs((t,b,s),level=('t','balls','strikes')),N.xs((t,0,0),level=('t','balls','strikes')).reindex(a.index).fillna(0)); k=a-z; ok=k.fx.notna()&((k.index.get_level_values('stand')==k.index.get_level_values('p_throws'))==same); k,n=k[ok],n[ok]; w=lambda c:(k[c]*n).sum()/n.sum(); r.append('%d-%d glove %+.2f %+.2f ball %+.2f %+.2f'%(b,s,w('gx'),w('gz'),w('px'),w('pz')))
        print(t,'same ' if same else 'other',' | '.join(r))
