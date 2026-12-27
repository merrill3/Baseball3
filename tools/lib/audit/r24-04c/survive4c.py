# 4c part 1: who had to be good enough? The edge (hitters held) by how often a hitter faces the same hand, by use, in Triple-A and Single-A; switch hitters' two sides; true spread of the edge.   python3 -I survive4c.py ruled MINORSDIR [OURS]
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib4c import *
def edge(q,lo=20):
    q=q[q.pa]; q=q.assign(con=np.where(q.X,q.w,np.nan),evx=q.ev); g=q.groupby(['u','same'])[['w','k','bb','hr','con','evx']].mean().unstack(); m=q.groupby(['u','same']).size().unstack(fill_value=0); m=m.reindex(g.index); ok=(m[True]>=lo)&(m[False]>=lo); W=(m[True]*m[False]/(m[True]+m[False]))[ok]; r=[]
    for c,s in (('w',1e3),('k',100),('bb',100),('hr',100),('con',1e3),('evx',1)): d=(g[c][False]-g[c][True])[ok]; i=d.notna(); d,w=d[i]*s,W[i]; a=(d*w).sum()/w.sum(); r.append((a,((w**2*(d-a)**2).sum())**.5/w.sum()))
    return r,ok.sum(),W.sum(),100*m[True][ok].sum()/m[ok].sum().sum()
def show(n,q,lo=20):
    r,k,W,s=edge(q,lo); print('  %-34s n %4d same hand %4.1f%% | wOBA %+.1f±%.1f K %+.1f±%.1f BB %+.1f±%.1f HR %+.2f±%.2f contact %+.1f±%.1f exit speed %+.2f±%.2f'%(n,k,s,*sum(r,())))
def by(n,D):
    print(n)
    for L in (True,False):
        q=D[(D.L==L)&~D.switch&D.pa]; show(('left' if L else 'right')+', all',q); m=q.groupby('u').same.agg(['mean','size']); m=m[m['size']>=100]; e=m['mean'].quantile([1/3,2/3]).values
        for l,i in (('least same hand',m['mean']<=e[0]),('middle',(m['mean']>e[0])&(m['mean']<=e[1])),('most',m['mean']>e[1])): show('  '+l,q[q.u.isin(m.index[i])],10)
        for a,b in ((60,250),(250,450),(450,900)): x=q.groupby('u').size(); show('  %d to %d PA'%(a,b),q[q.u.isin(x.index[(x>=a)&(x<b)])],10)
    s=D[D.switch&D.pa]
    if len(s): a,b=s[s.L],s[~s.L]; print('  switch hitters: bats left (against right-handers) less right: wOBA %+.1f K %+.1f'%(1e3*(a.w.mean()-b.w.mean()),100*(a.k.mean()-b.k.mean())))
def minor(f):
    d=pd.read_csv(f,usecols=['game_date','batter','stand','p_throws','events','description','launch_speed','game_type'],low_memory=False); ev=d.events.fillna('').astype(str); return pd.DataFrame(dict(u=d.batter,L=d.stand=='L',same=d.stand==d.p_throws,pa=~ev.isin(NOPA).values,w=ev.map(W).fillna(0.).values,k=ev.str.startswith('strikeout').values,bb=(ev=='walk').values,hr=(ev=='home_run').values,X=d.description.astype(str).str.startswith('hit_into').values,ev=d.launch_speed.where(d.description.astype(str).str.startswith('hit_into'))))
if __name__=='__main__':
    by('MLB 2024 to 2026',load(sys.argv[1]))
    for l in ('AAA','A'):
        F=sorted(glob.glob(sys.argv[2]+'/%s-2025*.csv'%l))
        if len(F)<5: continue
        with Pool(4) as P: D=pd.concat(P.map(minor,F),ignore_index=True)
        s=D.groupby('u').L.nunique(); D['switch']=D.u.isin(s.index[s==2]); print(l,'2025,',len(F),'days')
        for L in (True,False): show('left' if L else 'right',D[(D.L==L)&~D.switch],8)
    if len(sys.argv)>3: by('ours',load(sys.argv[3]))
