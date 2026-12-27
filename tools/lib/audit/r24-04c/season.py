# 4c's season table: the edge (hitters held) and its parts, exit speed by type and side, league totals, by count, by role, chosen hands.   python3 -I season.py MLB=ruled NAME=DIR,DIR .. [--more]
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib4c import *; from survive4c import edge
def go(n,D,more):
    P=D[D.pa]; tg=2*P.game.astype(str).add(P.y.astype(str)).nunique() if 'ruled' not in n else 0; tg=2*P.groupby(['y','game']).ngroups if P.game.nunique()>9000 else 2*P.game.nunique()*max(1,round(len(P)/P.game.nunique()/76)); print('== %s: homers a team-game %.3f, strikeouts %.2f walks %.2f, wOBA %.4f on contact %.4f, exit speed %.2f, 95+ %.1f, misses %.2f'%(n,P.hr.sum()/tg,100*P.k.mean(),100*P.bb.mean(),P.w.mean(),P.w[P.X].mean(),D.ev.mean(),100*(D.ev>=95).sum()/D.X.sum(),100*D.miss.sum()/D.sw.sum()))
    for L in (True,False):
        q=D[(D.L==L)&~D.switch]; r,k,W,s=edge(q); print('  %-5s (%d, same hand %.0f%%) wOBA %+.1f±%.1f K %+.2f±%.2f BB %+.2f±%.2f HR %+.2f±%.2f contact %+.1f±%.1f'%('left' if L else 'right',k,s,*sum(r[:5],())))
        p=q[q.pa]; g=p.groupby(['u','same']).w.mean().unstack(); m=p.groupby(['u','same']).size().unstack(fill_value=0).reindex(g.index); ok=(m[True]>=30)&(m[False]>=30)&(m[True]*m[False]/(m[True]+m[False])>60); d=(g[False]-g[True])[ok]; v=(p.w.var()/m[True]+p.w.var()/m[False])[ok]; x=1e3*np.sign(d.var()-v.mean())*abs(d.var()-v.mean())**.5
        se=1e6*d.var()*(2/len(d))**.5; print('        true sd of the edge %.0f (squared %.0f ± %.0f)'%(x,1e6*(d.var()-v.mean()),se))
        print('        exit speed, all balls hit, opposite/same: '+' '.join('%s %.1f/%.1f %+.1f'%(T[t],a,b,a-b) for t in range(7) for a,b in [(q.fev[(q.t==t)&~q.same].mean(),q.fev[(q.t==t)&q.same].mean())]))
        if more:
            o=q[~q.same],q[q.same]; print('        homers a ball in play opp/same %.2f/%.2f | launch %.1f/%.1f | wOBA by last count: '%(*(100*z.hr.sum()/z.X.sum() for z in o),*(z.la.mean() for z in o))+' '.join('%d-%d %+.0f'%(b,s,1e3*(p.w[(p.b==b)&(p.s==s)&~p.same].mean()-p.w[(p.b==b)&(p.s==s)&p.same].mean())) for b in range(4) for s in range(3)))
            f=p.sort_values(['game','ab']); f['tm']=f.game.astype(str)+f.y.astype(str); 
            st=D[D.pa].sort_values(['y','game','ab']); first=st.groupby(['y','game','PL','pit']).ab.min()
            sp=set(zip(*[st.drop_duplicates(['y','game','pit']).groupby(['y','game']).head(2)[c] for c in ('y','game','pit')])); i=np.array([x in sp for x in zip(p.y,p.game,p.pit)]); 
            for l,j in (('starters',i),('relievers',~i)): a=p[j]; r=edge(a,8)[0]; print('        %s: same hand %.1f%%, wOBA %+.1f±%.1f K %+.1f BB %+.1f'%(l,100*a.same.mean(),*r[0],r[1][0],r[2][0]))
    p=P[~P.switch]; print('  all plate appearances against the opposite hand: %.1f%% (switch hitters %.1f%% of all)'%(100*(~P.same).mean(),100*P.switch.mean()))
if __name__=='__main__':
    more='--more' in sys.argv
    for a in sys.argv[1:]:
        if '=' in a: n,x=a.split('='); go(n,load(x),more)
