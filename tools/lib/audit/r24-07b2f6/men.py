# 7b2f6f (583), 2: what an MLB infielder's start goes with: from Savant's plays joined to the pitch files (the man the ball went to). His angle and depth against the batter's own pull (his low balls of OTHER games that season, shrunk), pitcher's hand, two strikes, outs and bases, the batter as such, the man as such; the cells' blur kept apart.   python3 -W ignore men.py [YEARS=2026]
from lib66 import *
def spray(y=YR):   # per ball: the batter's mean pull (degrees toward his pull side) on his low balls of other games that season and side, shrunk to his side's middle: n/(n+k)
    q=pd.read_pickle('/root/w/q.pkl'); q=q[q.y.isin(y)&q.batter.notna()].copy(); q['pl']=np.where(q.R,-q.q,q.q); q['key']=q.batter.astype(int)*100+(q.y-2000)*2+q.R; g=q.groupby('key').pl.agg(['sum','size']); w=q.groupby(['key','game_pk']).pl.agg(['sum','size']); mu=q.groupby('R').pl.mean(); q['mu']=q.R.map(mu); q['v']=(q.pl-q.mu); wv=q.v.var(); big=g[g['size']>=60]; tb=12.  # true variance between batters about 3.5 squared
    k=wv/tb; return q,g,w,mu,k
def pull(ab,batter,y,R,game,S):   # expected pull of that batter without that game
    q,g,w,mu,k=S; key=batter.astype(int)*100+(y-2000)*2+R.astype(int); s=key.map(g['sum']).fillna(0).values; n=key.map(g['size']).fillna(0).values; ix=pd.MultiIndex.from_arrays([key.values,game.values]); s0=w['sum'].reindex(ix).fillna(0).values; n0=w['size'].reindex(ix).fillna(0).values; n=n-n0; m=R.map(mu).values; return (s-s0-n*m)/(n+k),n   # degrees over his side's middle, already shrunk
def load(y=YR):
    c=pd.read_pickle('/root/w/ctx.pkl').set_index('ab'); b=pd.read_pickle('/root/w/b.pkl').drop_duplicates('ab').set_index('ab'); j=pd.read_pickle('/root/w/j.pkl'); j=j[j.y.isin(y)&j.pos.isin([3,4,5,6])&(j.home!=9)].copy(); j['ab']=j.game_pk*1000+j.at_bat_number; j['R']=j.stand=='R'; j['batter']=j.ab.map(b.batter); j['ph']=j.ab.map(c.p_throws); j['k2']=j.ab.map(c.strikes)==2; j['bs']=j.on_1b.notna()*1+j.on_2b.notna()*2+j.on_3b.notna()*4; j['al']=j.ab.map(c.if_fielding_alignment); j=j[j.batter.notna()]
    X,Y=j.sx+7.,j.sy-6.5; j['a']=np.degrees(np.arctan2(X,Y)); j['d']=np.hypot(X,Y); S=spray(y); j['pu'],j['nb']=pull(j.ab,j.batter,j.y,j.R,j.game_pk,S); j['tp_']=np.where(j.R,-1.,1.)*j.pu   # toward right field, degrees
    j['sp']=j.ab.map(b.v); return j
def comp(r,g,game):   # variance that goes with g: products of residuals across its different games
    d=pd.DataFrame(dict(r=np.asarray(r),g=np.asarray(g),m=np.asarray(game))); t=d.groupby(['g','m']).r.agg(['sum','size']).reset_index(); a=t.groupby('g').agg(s=('sum','sum'),n=('size','sum')); u=t.assign(s2=t['sum']**2,n2=t['size']**2).groupby('g')[['s2','n2']].sum(); return ((a.s**2-u.s2).sum())/((a.n**2-u.n2).sum())
if __name__=='__main__':
    j=load(); PV={(5,1):1.8,(5,0):4.5,(6,1):2.4,(6,0):2.4,(4,1):2.6,(4,0):2.5}; DV={(5,1):10.1,(5,0):17.9,(6,1):7.1,(6,0):4.3,(4,1):4.4,(4,0):6.0}; rg=np.random.default_rng(3); print(YR,'plays',len(j),'| slopes (error, by batters drawn again); shares of the true variance (579\'s, cells out), of 100')
    for p in (5,6,4):
        for R in (True,False):
            x=j[(j.pos==p)&(j.R==R)&j.ph.notna()].copy(); st=pd.get_dummies(x.bs.astype(str)+'/'+x.outs_when_up.astype(str)).astype(float).iloc[:,1:]
            for c,PVx,u in (('a',PV,'deg'),('d',DV,'ft')):
                V=PVx[(p,int(R))]**2; y=x[c].values; A=np.c_[np.ones(len(x)),x.tp_,(x.ph=='R')*1.,x.k2*1.,st.values]; f=lambda i:np.linalg.lstsq(A[i],y[i],rcond=None)[0]; b0=f(np.arange(len(x))); un,k=np.unique(x.batter,return_inverse=True); ix=[np.where(k==i)[0] for i in range(len(un))]; e=np.std([f(np.concatenate([ix[i] for i in rg.integers(0,len(un),len(un))]))[:4] for _ in range(40)],0)
                r=y-A@b0; ss=lambda z:np.var(z)/V*100; stp=A[:,4:]@b0[4:]; rb=y-A@np.r_[b0[0],0,b0[2:]]; r0=y-np.c_[A[:,0],A[:,4:]]@np.linalg.lstsq(np.c_[A[:,0],A[:,4:]],y,rcond=None)[0]
                sh=dict(batter_pull=ss(x.tp_*b0[1]),batter_all=100*comp(r0-r0.mean(),x.batter,x.game_pk)/V,hand=ss(A[:,2]*b0[2]),two_strikes=ss(A[:,3]*b0[3]),outs_bases=ss(stp),man=100*comp(r-r.mean(),x.id,x.game_pk)/V)
                qd=np.quantile(x.pu,[.25,.75]); lo,hi=r0[x.pu<=qd[0]].mean(),r0[x.pu>=qd[1]].mean()
                print('  %s v %s %-5s n %5d | a degree of his pull %+.2f (%.2f) %s; pitcher right-handed %+.1f (%.1f); two strikes %+.1f (%.1f) | most-pull quarter less least, toward right field or deeper %+.1f | of 100: %s'%(PN[p],'LR'[R],{'a':'angle','d':'depth'}[c],len(x),b0[1]*(1 if c=='a' else 1),e[1],u,b0[2],e[2],b0[3],e[3],(hi-lo),', '.join('%s %.0f'%kv for kv in sh.items())))
