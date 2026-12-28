# 7b2g1k job 2, items 3 and 5: exit speed kept at a given place along the bat, ours beside MLB's, in the corner and out; and what carries the squared-up gap (place, the inches off center, the price at both given).   python3 -W ignore price.py
from jamlib import *
import itertools
BE=[-20,18,22,26,30,34,37.7,42,46,50,99]; ME=[-9,-1.6,-.9,-.3,.3,.9,1.6,9]; qs=[.1,.5,.9]
def cell(x): return np.clip(np.digitize(x.al,BE)-1,0,9)*7+np.clip(np.digitize(x.mi,ME)-1,0,6)
def split(m,o):   # share of fair balls squared up: ours less MLB, in place / inches given the place / price given both; every order, averaged
    P={}
    for n,x in (('m',m),('o',o)):
        c=cell(x); N=np.bincount(c,minlength=70).reshape(10,7).astype(float); S=np.bincount(c,weights=(x.sq>=.8)*1.,minlength=70).reshape(10,7); P[n]=(N.sum(1)/N.sum(),(N+1e-9)/(N+1e-9).sum(1)[:,None],N,S)
    tot=P['m'][3].sum()/P['m'][2].sum(),P['o'][3].sum()/P['o'][2].sum(); R={}
    for n in 'mo': _,_,N,S=P[n]; oth=P['o' if n=='m' else 'm']; r=np.where(N>=5,S/np.maximum(N,1),np.nan); r2=np.where(oth[2]>=5,oth[3]/np.maximum(oth[2],1),np.nan); R[n]=np.where(np.isnan(r),np.where(np.isnan(r2),.5,r2),r)
    v=lambda a,b,c:float((P[a][0][:,None]*P[b][1]*R[c]).sum()); out=np.zeros(3)
    for order in itertools.permutations(range(3)):
        s=['m','m','m']; 
        for k in order: a=v(*s); s[k]='o'; out[k]+=(v(*s)-a)/6
    return 100*np.array([*tot,*out])
for Y in ((2024,2025),(2026,)):
    d=get(Y); rel_=pd.read_pickle('/root/w/rel.pkl')[['game_pk','at_bat_number','pitch_number','vaa']]; k3=['game_pk','at_bat_number','pitch_number']; rel_[k3]=rel_[k3].astype(d.game_pk.dtype); d['vaa']=d[k3].merge(rel_,on=k3,how='left').vaa.fillna(-5.5).values
    keep=np.flatnonzero(d.corner|(np.arange(len(d))%4==0)); d=d.iloc[keep].reset_index(drop=True); write(d)
    A={'m8':[ours(d,{**M8,'seed':s},'jp') for s in (1,2,3)],'js':[ours(d,{'levers':{},'seed':s},'jq',True) for s in (1,2)]}
    for x in [d]+A['m8']+A['js']:
        for c in ('vaa','v','pitch_type','batter','pitcher'): x[c]=d[c].values
        bat=x.bat_speed if 'bat_speed' in x else x.bat; x['mi']=np.nan; x['kept']=np.nan; j=((x.c==2)&x.la.notna()&x.aa.notna()&x.ev.notna()&x.al.notna()).values; mi,ec=missin(x.v.values[j],bat.values[j],x.aa.values[j],x.la.values[j],x.vaa.values[j],x.pitch_type.values[j]); x.loc[j,'mi']=mi; x.loc[j,'kept']=x.ev.values[j]/ec
    e=A['m8'][0]; j=e.mi.notna()&(e.xin.abs()<2.5); print('##',Y,'our inches read back against those drawn: r %.2f, spread of the gap %.2f'%(np.corrcoef(e.mi[j],e.xin[j])[0,1],(e.mi[j]-e.xin[j]).std()))
    F=lambda x,m:x[m&x.mi.notna()]
    for lab,m in (('corner sinker',d.corner&(d.pt==0)),('corner sinker, own hand',d.corner&(d.pt==0)&d.p.isin([0,2])),('corner sinker LvL',d.corner&(d.pt==0)&(d.p==2)),('corner four-seam',d.corner&(d.pt==1)),('corner, the rest',d.corner&(d.pt==2)),('sinker not in it',~d.corner&(d.pt==0)),('four-seam not in it',~d.corner&(d.pt==1)),('the rest not in it',~d.corner&(d.pt==2))):
        m=m.values; M=F(d,m); O={n:[F(x,m) for x in E] for n,E in A.items()}
        print('#### %s: MLB %d fair balls. Of the most a swing can give, 10 50 90: MLB %s'%(lab,len(M),T(M.sq.quantile(qs),'%.2f')),' '.join('%s %s'%(n,T(np.mean([x.sq.quantile(qs) for x in E],0),'%.2f')) for n,E in O.items()),'| inches off center (+ under) MLB %s'%T(M.mi.quantile(qs),'%+.1f'),' '.join('%s %s'%(n,T(np.mean([x.mi.quantile(qs) for x in E],0),'%+.1f')) for n,E in O.items()))
        for i in range(10):
            a=M[(M.al>=BE[i])&(M.al<BE[i+1])]; R=['MLB n %5d %4.1f%% | %s | sq up %3.0f | near center %s'%(len(a),100*len(a)/len(M),T(a.sq.quantile(qs),'%.2f') if len(a)>40 else '-',100*(a.sq>=.8).mean() if len(a) else np.nan,T(a.kept[a.mi.abs()<1.2].quantile(qs),'%.2f') if (a.mi.abs()<1.2).sum()>40 else '  .    .    . ')]
            for n,E in O.items(): b=pd.concat([x[(x.al>=BE[i])&(x.al<BE[i+1])] for x in E]); R.append('%s %4.1f%% | %s | %3.0f | %s'%(n,100*len(b)/sum(len(x) for x in E),T(b.sq.quantile(qs),'%.2f') if len(b)>40 else '-',100*(b.sq>=.8).mean() if len(b) else np.nan,T(b.kept[b.mi.abs()<1.2].quantile(qs),'%.2f') if (b.mi.abs()<1.2).sum()>40 else '.'))
            print('   %3d-%-3d in  %s'%(BE[i],BE[i+1],'  ||  '.join(R)))
        for n,E in O.items():
            r=np.mean([split(M,x) for x in E],0); V=0
            for g in ('pitcher','batter'): G=[ix for ix in M.reset_index(drop=True).groupby(g).indices.values()]; MM=M.reset_index(drop=True); V=V+np.var([split(MM.iloc[np.concatenate([G[t] for t in rng.integers(0,len(G),len(G))])],E[0]) for _ in range(40)],0)
            print('   squared up of 100 fair: MLB %.1f %s %.1f; the gap: place %+.1f, inches off center %+.1f, price %+.1f (%s)'%(r[0],n,*r[1:],T(np.sqrt(V)[2:],'%.1f')))
