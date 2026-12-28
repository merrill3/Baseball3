# 547d part 2 and 3: spreads between pitchers and inside one, each kind's step under his fastball, age, months, survivors.   python3 -W ignore spread.py t1 [2026]
import sys,numpy as np,pandas as pd
from split import load,table,KD
P=[10,25,50,75,90]; f=lambda a,m='%6.1f':' '.join(m%v for v in np.percentile(a,P))
def wq(x,w): i=np.argsort(x); c=(np.cumsum(w[i])-w[i]/2)/w.sum(); return np.interp(np.array(P)/100,c,x[i])
def go(w,ys,nm):
    d=load(w,ys); a,gap,G=table(d); T=a.groupby('id').n.sum(); t=lambda s,W=None:s; print('\n#### %s'%nm)
    ff=d[d.k==0]; u=ff.groupby(['yr','pitcher','sp']).v.agg(['mean','size']).reset_index(); u=u[u['size']>=50]
    for sp,l in ((True,'starters'),(False,'relievers')):
        x=u[u.sp==sp]; print('  four-seam average, %-9s by pitcher %s sd %.2f (n %d) | by pitches %s'%(l,f(x['mean']),x['mean'].std(),len(x),' '.join('%6.1f'%v for v in wq(x['mean'].values,x['size'].values))))
    x=ff.copy(); g=['yr','pitcher']; n=x.groupby(g).v.transform('size'); x=x[n>=200]; gm=x.groupby(g+['game_pk']).v.agg(['mean','size','var']); gm=gm[gm['size']>=5]; wv=(gm['var']*(gm['size']-1)).sum()/(gm['size']-1).sum(); m=gm.groupby(level=[0,1])['mean']; day=((gm['mean']-m.transform('mean'))**2).sum()/(len(gm)-gm.groupby(level=[0,1]).ngroups)-(wv/gm['size']).mean(); s=x.v-x.groupby(g).v.transform('mean')
    own=x.groupby(g+['game_pk']).v.std()[x.groupby(g+['game_pk']).size()>=15]; print('  his own four-seamers around his average %s sd %.2f: inside a game %.2f, day to day %.2f'%(f(s),s.std(),wv**.5,max(day,0)**.5)); z=x.assign(w=x.v-x.groupby(g+['game_pk']).v.transform('mean')); ps=z.groupby(g).w.std(); print('    inside-a-game sd by pitcher %s'%f(ps,'%.2f'))
    print('    by strikes, less his game average: %s'%' '.join('%d: %+.2f'%(k,z[z.strikes==k].w.mean()) for k in (0,1,2)))
    fa=a.groupby('id').A0.first(); S=a.assign(st=a.r-a.n*a.A).groupby(['id','k'])[['st','n']].sum(); S=S[S.n>=50]; S['s']=S.st/S.n; S=S.reset_index(); S['A']=S.id.map(fa); S['who']=S.id.map(0*fa)
    print('  step under his own fastball, mph, by pitcher (50 up): 10 25 50 75 90, sd | by pitches, middle | inside-a-game sd | mph a mph of his fastball')
    y=d[d.k>=2].copy(); y['w']=y.v-y.groupby(['yr','game_pk','pitcher','k']).v.transform('mean'); yn=y.groupby(['yr','game_pk','pitcher','k']).v.transform('size')
    W=S.pivot(index='id',columns='k',values='s')
    for k in range(1,8):
        x=S[S.k==k]; q=y[(y.k==k)&(yn>1)]; b=np.polyfit(x.A,x.s,1,w=np.sqrt(np.minimum(x.n,400))); e=x.s-np.polyval(b,x.A); se=e.std()/x.A.std()/len(x)**.5
        dfw=q.groupby(['yr','game_pk','pitcher']).ngroups; print('   %-10s %s sd %.2f (n %d) | %.2f | %s | %+.2f (%.2f), sd beside it %.2f'%(KD[k],f(x.s),x.s.std(),len(x),(x.s*x.n).sum()/x.n.sum(),'%.2f'%((q.w**2).sum()/(len(q)-dfw))**.5 if len(q) else '   .',b[0],se,e.std()))
    print('  steps go together in one pitcher, r:',' '.join('%s-%s %.2f(%d)'%(KD[i][:3],KD[j][:3],W[[i,j]].dropna().corr().iloc[0,1],len(W[[i,j]].dropna())) for i,j in ((2,3),(3,4),(3,5),(4,5),(2,6),(3,6),(5,6),(6,7),(2,5)) if len(W[[i,j]].dropna())>25))
    return a,d
if __name__=='__main__':
    ys=(2026,) if '2026' in sys.argv else None
    M,dm=go('mlb',ys,'MLB %s'%(ys or '2024-26')); O,do=go(sys.argv[1],None,'ours')
    print('\n#### season: four-seam by month, inside a pitcher and season'); 
    for d,n in ((dm,'MLB '),(do,'ours')): x=d[d.k==0]; w=x.v-x.groupby(['yr','pitcher']).v.transform('mean'); r=w.groupby(x.mo.clip(4,9)).mean(); print('  ',n,' '.join('%d: %+.2f'%(i,v) for i,v in r.items()))
    print('#### survivors: rest speed of the fastball by how much he threw that season (pitches), mean and share of all pitches')
    for a,n in ((M,'MLB '),(O,'ours')):
        t=a.groupby('id').agg(n=('n','sum'),A=('A0','first')); b=pd.cut(t.n,[0,100,300,800,1500,2500,9999]); print('  ',n,' | '.join('%s %.2f (%d, %.0f%%)'%(i,z.A.mean(),len(z),100*z.n.sum()/t.n.sum()) for i,z in t.groupby(b,observed=True)),'| equal %.2f by pitches %.2f'%(t.A.mean(),(t.A*t.n).sum()/t.n.sum()))
    p=pd.read_pickle('/root/w/v/p-%s.pkl'%sys.argv[1]); ag=dm.groupby(['pitcher','yr']).age_pit.first(); 
    print('#### age: rest speed by age, by pitcher (100 pitches up)')
    for a,n,A in ((M,'MLB ',{i*10000+y:v for (i,y),v in ag.items()}),(O,'ours',{int(i)*10000+int(y):v for i,y,v in zip(p.pitcher,p.yr,p.age)})):
        t=a.groupby('id').agg(n=('n','sum'),A=('A0','first')); t['age']=t.index.map(A); t=t[t.n>=100]; b=pd.cut(t.age,[0,24,26,28,30,32,34,99]); print('  ',n,' | '.join('%s %.2f (%d)'%(i,z.A.mean(),len(z)) for i,z in t.groupby(b,observed=True)),'| mean age %.1f'%t.age.mean())
