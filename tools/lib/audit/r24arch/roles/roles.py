import pandas as pd,numpy as np,glob
from concurrent.futures import ProcessPoolExecutor as P
C=['game_pk','inning_topbot','at_bat_number','pitch_number','pitcher','pitch_type','release_speed','description','inning']
W={'swinging_strike','swinging_strike_blocked','foul_tip','missed_bunt'}; S=W|{'foul','hit_into_play'}
def f(a):
    y,c=a; d=pd.concat([pd.read_csv(p,sep='\t',usecols=C) for p in glob.glob(f'/root/b3-audit/{c}/pitches-{y}*.tsv.gz')]); d=d.sort_values(['game_pk','at_bat_number','pitch_number'])
    s=d.groupby(['game_pk','inning_topbot']).pitcher.first().rename('s').reset_index(); d=d.merge(s); d['sp']=d.pitcher==d.s; d['pc']=d.groupby(['game_pk','pitcher']).cumcount()+1
    d['out']=d.groupby(['game_pk','pitcher']).pc.transform('max'); d['y']=y; d['sw']=d.description.isin(S); d['wh']=d.description.isin(W)
    # openers and long relief left out: starts of 50+ pitches, relief of 35 or fewer
    k=d[(d.sp&(d.out>=50))|(~d.sp&(d.out<=35))]; ff=k[k.pitch_type.isin(['FF','SI'])]
    a=ff.groupby(['pitcher','pitch_type','sp']).release_speed.agg(['mean','size']).unstack(); a=a.dropna(); a=a[(a['size'][True]>=40)&(a['size'][False]>=40)]
    A=pd.DataFrame({'p':[i[0] for i in a.index],'d':(a['mean'][False]-a['mean'][True]).values,'w':(1/(1/a['size'][True]+1/a['size'][False])).values,'y':y})
    w=k.groupby(['pitcher','sp']).agg(s=('sw','sum'),w=('wh','sum')).unstack().dropna(); w=w[(w.s[True]>=60)&(w.s[False]>=60)]
    B=pd.DataFrame({'p':w.index,'d':(100*(w.w[False]/w.s[False]-w.w[True]/w.s[True])).values,'w':(1/(1/w.s[True]+1/w.s[False])).values})
    t=ff[ff.sp].copy(); t['b']=pd.cut(t.pc,[0,15,45,75,90,200],labels=['1-15','16-45','46-75','76-90','91+']); m=t.groupby(['pitcher','game_pk','pitch_type']).release_speed.transform('mean'); t=t[t.out>=90]; g=(t.release_speed-m.loc[t.index]).groupby(t.b,observed=True).mean()
    L=(ff[~ff.sp].release_speed.mean(),ff[ff.sp].release_speed.mean())
    return A,B,g.rename(y),L
if __name__=='__main__':
    J=[(y,'cache-v3' if y<2024 else 'cache') for y in range(2021,2027)]
    with P(3) as e: R=list(e.map(f,J))
    rng=np.random.default_rng(1)
    def ci(D):
        G=D.assign(n=D.d*D.w).groupby('p')[['n','w']].sum().values; b=[(lambda x:x[0]/x[1])(G[rng.integers(0,len(G),len(G))].sum(0)) for _ in range(1000)]; return "%+.2f [%+.2f, %+.2f], %d pitchers"%(G[:,0].sum()/G[:,1].sum(),*np.percentile(b,[2.5,97.5]),len(G))
    print('fastball in relief less starting, same pitcher and season, mph:',ci(pd.concat([r[0] for r in R]))); print(' by season',[round(np.average(r[0].d,weights=r[0].w),2) for r in R])
    print('whiffs a swing, points:',ci(pd.concat([r[1] for r in R])))
    print('league: relievers',[round(r[3][0],1) for r in R],'starters',[round(r[3][1],1) for r in R])
    print('starters (90+ pitch starts), speed against own game mean by pitch count'); print(pd.concat([r[2] for r in R],axis=1).round(2))
