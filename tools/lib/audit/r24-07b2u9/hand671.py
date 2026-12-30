# 7b2u9 part 4: why are runners caught less often off left-handers? A read of Savant's tables by the pitcher's hand (second base, 2024 to 2026). Counts only.   python3 -W ignore hand671.py > out/hand671.txt
#   No table here gives the distance at the catch or the catcher's time by hand (catchers' tables aren't split; the pitchers' have neither): said, not guessed.
from rows671 import *; Y=(2024,2025,2026)
A={h:tab('run','2B','All-'+h) for h in 'RL'}
for h,d in A.items(): d['t']=d.n_sb+d.n_cs; d['v']=[speed(i,y) for i,y in zip(d.id,d.y)]; d['T2x']=d.T1+d.TG
av=lambda d,c,w='t':(lambda q:np.average(q[c],weights=q[w]))(d[d[c].notna()&(d[w]>0)])
def boot(f,n=200):
    rng=np.random.default_rng(6714); g=list(J.groupby('id').indices.values()); return np.nanstd([f(J.iloc[np.concatenate([g[i] for i in rng.integers(0,len(g),len(g))])]) for _ in range(n)])
J=A['R'].merge(A['L'],on=['id','y'],how='outer',suffixes=('R','L')); J['v']=J.vR.fillna(J.vL)
print('off right-handers, off left-handers, left less right (error, runners redrawn)')
def row(n,f): a,b=f(J,'R'),f(J,'L'); print('  %-58s %8.2f %8.2f  %+6.2f (%.2f)'%(n,a,b,b-a,boot(lambda q:f(q,'L')-f(q,'R'))))
def W(c): return lambda q,h:(lambda z:np.average(z[c+h if c!='v' else 'v'],weights=z['t'+h]))(q[q[(c+h) if c!='v' else 'v'].notna()&(q['t'+h]>0)])
row('caught of 100 tries',lambda q,h:100*q['n_cs'+h].sum()/q['t'+h].sum()); row('tries of 100 pitches he could go on',lambda q,h:100*q['t'+h].sum()/q['n_init'+h].sum())
row("speed of those who go, ft/s",W('v')); row('first lead on tries, ft',W('T1')); row('gain on tries, ft',W('TG')); row('off the base at release, ft',W('T2x')); row('first lead, every pitch, ft',lambda q,h:(lambda z:np.average(z['L1'+h],weights=z['n_init'+h]))(q[q['L1'+h].notna()&(q['n_init'+h]>0)]))
row('picked off, of 1000 pitches he could go on',lambda q,h:1000*q['n_pk'+h].sum()/q['n_init'+h].sum()); row('balks, of 1000',lambda q,h:1000*q['n_bk'+h].sum()/q['n_init'+h].sum()); row('caught or picked off, of 100 tries and pickoffs',lambda q,h:100*(q['n_cs'+h]+q['n_pk'+h]).sum()/(q['t'+h]+q['n_pk'+h]).sum())
print('who goes: each runner counted at his own rate off RIGHT-handers, weighted by his tries off each hand (runners with a try off a right-hander)')
def own(q,h): z=q[(q.tR>0)&(q['t'+h]>0)]; return 100*(z['t'+h]*z.n_csR/z.tR).sum()/z['t'+h].sum()
row("their own caught rate off right-handers",own); row('  what those same runners were, off this hand',lambda q,h:(lambda z:100*z['n_cs'+h].sum()/z['t'+h].sum())(q[(q.tR>0)&(q['t'+h]>0)]))
# the season beside it as a second, cleaner sort: his rate off right-handers in another season
o=A['R'].groupby('id')[['t','n_cs']].sum()
def other(q,h): z=q[q['t'+h]>0]; T=z.id.map(o.t)-z.tR.fillna(0); C=z.id.map(o.n_cs)-z.n_csR.fillna(0); k=T>0; return 100*(z['t'+h]*C/T)[k].sum()/z['t'+h][k].sum()
row('  the same from his OTHER seasons off right-handers',other)
def same(q): z=q[(q.tR>0)&(q.tL>0)]; w=z.tR*z.tL/(z.tR+z.tL); return 100*(w*(z.n_csL/z.tL-z.n_csR/z.tR)).sum()/w.sum()
print('  the same runner, same season, off left less off right: %+.2f (%.2f) men of 100'%(same(J),boot(same)))
S=pd.concat([d[(d.t>0)&d.T2x.notna()&d.v.notna()].assign(left=float(h=='L')) for h,d in A.items()]); m0=S.n_cs.sum()/S.t.sum(); P=lambda x:100*x*m0*(1-m0)
for l,c in (('nothing held',[]),('speed held',['v']),('speed, and feet off the base at release, held',['v','T2x'])):
    V=np.column_stack([np.ones(len(S)),S.left]+[S[x]-np.average(S[x],weights=S.t) for x in c]); b,_,_,se=bn(S.n_cs,S.t,V,.2); print('  left less right, men caught of 100, %-46s %+.2f (%.2f)'%(l+':',P(b[1]),P(se[1])))
print('  by year, left less right: '+' '.join('%d %+.1f'%(y,100*(A['L'][A['L'].y==y].n_cs.sum()/A['L'][A['L'].y==y].t.sum()-A['R'][A['R'].y==y].n_cs.sum()/A['R'][A['R'].y==y].t.sum())) for y in Y))
i=pd.qcut(J.v,3,labels=False)
print('  by thirds of all runners\' speed (not an outcome): '+' | '.join('tries of 100, right %.2f left %.2f (x%.2f), caught %.1f, %.1f'%((a:=100*z.tR.sum()/z.n_initR.sum()),(b:=100*z.tL.sum()/z.n_initL.sum()),b/a,100*z.n_csR.sum()/z.tR.sum(),100*z.n_csL.sum()/z.tL.sum()) for z in (J[i==k] for k in range(3))))
X='/root/w/x/'; p=mtabs()['p']; c=pd.concat([pd.read_csv(X+'cust-%d.csv'%y,encoding='utf-8-sig')[['player_id','fastball_avg_speed','n_fastball_formatted']].rename(columns=dict(player_id='id',fastball_avg_speed='velo',n_fastball_formatted='fb')).assign(y=y) for y in Y]); e=pd.concat([pd.read_csv(X+'ext-%d.csv'%y,encoding='utf-8-sig')[['player_id','release_extension']].rename(columns=dict(player_id='id',release_extension='ext')).assign(y=y) for y in Y]); p=p.merge(c,on=['id','y'],how='left').merge(e,on=['id','y'],how='left')
print('  the pitchers run on (weighted by tries): '+'; '.join('%s right %.2f, left %.2f'%(n,av(p[p.left==0],k),av(p[p.left==1],k)) for n,k in (('fastball mph','velo'),('fastballs of 100','fb'),('extension ft','ext'))))
