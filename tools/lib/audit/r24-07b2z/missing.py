# 7b2z part 5: who isn't in it, and which way that bends the links.   python3 -I -W ignore missing.py > out/missing.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from links import *; from factor import G4,Q,NQ
if __name__=='__main__':
    d=pd.read_pickle('/root/w/ex.pkl'); o=meas(); lean.NM.update(zip(Q,NQ)); d['g']=d.kind.map(G4); ix=pd.MultiIndex.from_arrays([d.who,d.y]); d['times']=o.times.reindex(ix).values; T=o[o.times.notna()]
    print('WHO GETS THE CHANCES: runner-seasons by times on base, in five; their speed, age; chances a season on each play; and the lean (log-odds, on what is known)')
    d['q']=pd.cut(d.times,[0,20,60,110,160,999],labels=False); 
    for a,l in enumerate(('up to 20','to 60','to 110','to 160','over')): x=d[d.q==a]; n=x[['who','y']].drop_duplicates().shape[0]; m=T[pd.cut(T.times,[0,20,60,110,160,999],labels=False)==a]; print('  %-9s %4d seasons | speed %.1f age %.1f | chances '%(l,n,m.speed.mean(),m.age.mean())+' '.join('%s %.1f'%(b,(x.g==k).sum()/n) for k,b in zip(Q,NQ))+' | lean '+' '.join('%+.2f (%.2f)'%((lambda z:((z.go-z.p).sum()/(z.p*(1-z.p)).sum(),1/(z.p*(1-z.p)).sum()**.5))(x[x.g==k])) for k in Q)+' | speed out '+' '.join('%+.2f'%((lambda z:(z.go-z.pv).sum()/(z.pv*(1-z.pv)).sum())(x[(x.g==k)&x.pv.notna()])) for k in Q))
    print('BY SPEED, thirds of runner-seasons: share of all chances, of 100'); V=o.speed.reindex(ix).values; c=T.speed.quantile([1/3,2/3]).values; s=np.digitize(V,c); print('  slow, middle, fast: runner-seasons 33 33 33; '+'; '.join('%s %s'%(b,' '.join('%.0f'%(100*((s==a)&(d.g==k)&~np.isnan(V)).sum()/((d.g==k)&~np.isnan(V)).sum()) for a in range(3))) for k,b in zip(Q,NQ)))
    print('\nTHE LINKS IN PARTS OF THE LEAGUE (corrected)'); med=np.nanmedian(V)
    for p,h in (('p','speed left in'),('pv','speed out')):
        print(' '+h); 
        for l,m,k2 in (('everyone',d.g==d.g,.4),('everyone, weight by chances alone',d.g==d.g,.02),('everyone, flat weights',d.g==d.g,4.),('on base over 110 times',d.times>110,.4),('110 or fewer',d.times<=110,.4),('fast half',V>=med,.4),('slow half',V<med,.4)):
            t=R(d[m].assign(kind=d.g[m]),p,k2=np.full(4,k2),kinds=Q); C,c,_,cb=link(*t.parts(),boot(t.who.max()+1,400)); e=err(cb); print('  %-36s sd '%l+' '.join('%.2f'%(max(v,0)**.5) for v in np.diag(C))+' | '+', '.join('%s-%s %s'%(NQ[j][:6],NQ[i][:6],'-' if e[i,j]>.45 else '%+.2f (%.2f)'%(c[i,j],e[i,j])) for i in range(4) for j in range(i)))
    print('\nAFTER BEING PUT OUT: his next chances of the same kind, tries less expected (his speed and his own other games in the expectation), of 100; after a try that worked, beside it'); x=d[d.pv.notna()&(d.kind!='mark')].copy(); import glob; DT=pd.concat([pd.read_csv(f,usecols=['game_pk','game_date']) for f in glob.glob('/root/w/bip/*.csv')]).drop_duplicates('game_pk').set_index('game_pk').game_date; x['date']=x.gid.astype(int).map(DT)+x.gid
    for k,n,K_ in (('grounder','grounder',2),('hits','hits',4),('tags','tagging up',2),('steal','steal',10)):
        z=x[(x.kind.map(G)==k)].copy(); z['ord']=z.row; z=z.sort_values(['who','y','date','ord']); z['e']=z.go-z.pv; z['f']=z.pv*(1-z.pv); r=[]; v={'grounder':.6,'hits':.15,'tags':.4,'steal':.6}[k]
        for _,g in z.groupby(['who','y']):
            e,f,go,ou,gm,pv=[g[c].values for c in ('e','f','go','out','gid','pv')]; E,F=e.sum(),f.sum()
            for i in np.flatnonzero(go):
                j=np.arange(i+1,min(i+1+K_,len(e))); j=j[gm[j]!=gm[i]]
                if len(j): th=(E-e[i]-e[j].sum())/(F-f[i]-f[j].sum()+1/v); r.append((ou[i],(e[j]-th*f[j]).sum(),len(j),g.who.iloc[0]))
        r=pd.DataFrame(r,columns='o s n w'.split()); q=[(100*a.s.sum()/a.n.sum(),100*((a.groupby('w').s.sum()**2).sum())**.5/a.n.sum(),len(a)) for a in (r[r.o==1],r[r.o==0])]; print('  %-11s next %2d: after an out %+.1f (%.1f) on %d outs | after a safe try %+.1f (%.1f) | less %+.1f (%.1f)'%(n,K_,*q[0],*q[1][:2],q[0][0]-q[1][0],np.hypot(q[0][1],q[1][1])))
    print('\nBY POSITION: the lean, log-odds (error); speed out after'); P=o.position.reindex(ix).values; gp={'C':'catcher','1B':'first','2B':'second, short','SS':'second, short','3B':'third','LF':'left, right','RF':'left, right','CF':'center','DH':'DH'}; d['pos']=pd.Series(P,index=d.index).map(gp)
    for a in ('catcher','first','DH','third','left, right','second, short','center'): x=d[d.pos==a]; f=lambda p,k:(lambda z:(lambda u:((u.e.sum()/u.f.sum()),(u.e**2).sum()**.5/u.f.sum()))(z.assign(e=z.go-z[p],f=z[p]*(1-z[p])).groupby('who')[['e','f']].sum()))(x[(x.g==k)&x[p].notna()]); print('  %-14s speed %.1f | '%(a,o[o.position.map(gp)==a].speed.mean())+' '.join('%s %+.2f (%.2f)'%(b,*f('p',k)) for k,b in zip(Q,NQ))+' | speed out '+' '.join('%+.2f (%.2f)'%f('pv',k) for k in Q))
    print('BY AGE, speed out: '); A=o.age.reindex(ix).values
    for lo_,hi in ((0,24),(25,27),(28,30),(31,33),(34,50)): x=d[(A>=lo_)&(A<=hi)&d.pv.notna()]; print('  %d to %d: '%(lo_,hi)+' '.join('%s %+.2f (%.2f)'%(b,*(lambda z:(lambda u:((u.e.sum()/u.f.sum()),(u.e**2).sum()**.5/u.f.sum()))(z.assign(e=z.go-z.pv,f=z.pv*(1-z.pv)).groupby('who')[['e','f']].sum()))(x[x.g==k])) for k,b in zip(Q,NQ)))
