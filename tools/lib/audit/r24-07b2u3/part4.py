# 7b2u3 part 4: MLB's runners and ours by the same code. Ours: arm `when`, seeds 667 to 670 (ours661.py's O.pkl). No names.   python3 -I -W ignore part4.py > out/part4.txt
#   Ours has no lead or gain written: both come from the engine's own numbers. Baserunning's step u from the jump (.12 x .8^u); the lead 12 + u ft (18 + u off second); on a try he has STEAL.secondLead (3, 7 ft) more and starts `jump` seconds after the pitcher's first
#   move, so by release (1.05 s) he has gained secondLead + what he runs in 1.05 - jump s (20 ft/s/s up to his speed). The defense's `adapt` acts on time, not on feet, so it isn't in these.
import sys,os,pickle; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib661 import *; import part2; rng=np.random.default_rng(6614)
def run(t,v): tA=v/20; return np.where(t<=tA,10*t*t,v*v/40+v*(t-tA))
O=pickle.load(open('/root/w/O.pkl','rb')); YO=(667,668,669,670)
def ours(q):
    P=O['P']; occ=(1,) if q==1 else (2,3); p=P[P.occ.isin(occ)]; r='r%d'%q; g=p.groupby([r,'y']).agg(n_init=('b','size'),v=('v%d'%q,'mean'),j=('j%d'%q,'mean')).reset_index().rename(columns={r:'id'}); T=O['T']; t=T[(T.base==q)&T.occ.isin(occ)&(T.onpitch==1)].groupby(['who','y']).agg(t=('out','size'),n_cs=('out','sum')).reset_index().rename(columns=dict(who='id'))
    g=g.merge(t,on=['id','y'],how='left').fillna(dict(t=0,n_cs=0)); u=np.log(g.j/.12)/np.log(.8); g['H1']=(12,18)[q-1]+u; g['T1']=g.H1; g['HG']=0.; g['TG']=(3,7)[q-1]+run(1.05-g.j,g.v); g['nh']=g.n_init; g['id']=g.id.astype(str)+'/'+g.y.astype(str); return g   # every season is its own league here
def iv(d,x,z,rngn=300):
    """men caught, points of 100, a foot of x, speed held, x read from z (another season's x): two-stage least squares, tries as weights; error by resampling runners"""
    d=d.reset_index(drop=True); y=100*d.n_cs/d.t
    def one(e,y,w): V=np.column_stack([np.ones(len(e)),e.v-27.5]); res=lambda a:a-V@np.linalg.lstsq(V*w[:,None]**.5,a*w**.5,rcond=None)[0]; zz=res(e[z].values); return (w*zz*y).sum()/(w*zz*e[x].values).sum()
    w=d.t.values.astype(float); b=one(d,y.values,w); ids=d.id.unique(); ix={i:np.flatnonzero(d.id.values==i) for i in ids}; r=[]
    for _ in range(rngn): k=np.concatenate([ix[i] for i in rng.choice(ids,len(ids))]); r.append(one(d.iloc[k],y.values[k],w[k]))
    return b,np.std(r)
def resid(d,c,w): V=np.column_stack([np.ones(len(d)),d.v-27.5]); s=w.values.astype(float)**.5; return d[c].values-V@np.linalg.lstsq(V*s[:,None],d[c].values*s,rcond=None)[0]
for q,b in ((1,'2B'),(2,'3B')):
    A=part2.build(b); B=ours(q); mt=5 if q==1 else 3; print('\n==== TARGET',b)
    k=A[(A.t>=mt)&A.TG.notna()][['id','y','T1','TG']]; o=pd.concat([k.assign(y=k.y+d) for d in (-1,1)]).groupby(['id','y']).mean().add_prefix('o').reset_index(); B['oTG'],B['oT1']=B.TG,B.T1
    for nm,a,S in (('MLB',A,3),('ours',B,4)):
        Q=a[(a.n_init>=162)&a.H1.notna()&a.HG.notna()]; e=a[(a.t>0)&a.TG.notna()]; z=Q[Q.t>=mt]; z=z[z.TG.notna()]; n=len(Q); print(' --',nm,'runner-seasons of 162 opportunities or more %d; a season: opportunities %.0f, tries %.0f; out of 100 %.1f'%(n,a.n_init.sum()/S,a.t.sum()/S,100*a.n_cs.sum()/a.t.sum()))
        print('   first lead on pitches he stayed on, 10 50 90: %s, per ft/s %+.2f | on tries: %s'%(pc(Q.H1),np.polyfit(Q.v,Q.H1,1,w=Q.n_init**.5)[0],pc(z.T1)))
        be,_=noise(resid(z,'TG',z.t),z.t) if nm=='MLB' else (resid(z,'TG',z.t).std(),0); print('   gain by release on tries (%d or more), 10 50 90: %s, per ft/s %+.2f, true sd beyond speed %.2f ft | at release: %s ft off the base'%(mt,pc(z.TG),np.polyfit(z.v,z.TG,1,w=z.t**.5)[0],be,pc(z.T1+z.TG)))
        r=100*Q.t/Q.n_init; print('   tries of 100 opportunities, 10 50 90: %s; thirds of speed, slow to fast: %s'%(pc(r,'%.2f'),' '.join('%.2f'%(100*Q.t[m].sum()/Q.n_init[m].sum()) for m in (pd.qcut(Q.v,3,labels=False)==i for i in range(3)))))
        V=spd(Q.v); c,s0,_,se=bn(Q.t,Q.n_init,V); h=(Q.H1-Q.H1.mean()).values[:,None]; X=[V,h]+([(Q.HG-Q.HG.mean()).values[:,None]] if nm=='MLB' else []); c,s1,_,s1e=bn(Q.t,Q.n_init,np.hstack(X)); print('   habit beyond speed %.2f (%.2f); lead%s in, %.2f (%.2f): %.0f of 100 of its square; lead %+.2f (%.2f) log odds a ft'%(s0,se[-1],' and gain' if nm=='MLB' else ' (and with it the jump: one rating)',s1,s1e[-1],100*(1-s1*s1/s0/s0),c[5],s1e[5]))
        V=np.column_stack([np.ones(len(e)),e.v-27.5]); c,s,_,se=bn(e.n_cs,e.t,V,.2); print('   men caught: per ft/s %+.3f (%.3f) log odds; beyond speed and chance %.2f (%.2f) log odds, %.1f points (sd)'%(c[1],se[1],s,se[-1],100*s*(m0:=e.n_cs.sum()/e.t.sum())*(1-m0)))
        t3=pd.qcut(e.v.repeat(e.t.astype(int)),3,labels=False,duplicates='drop'); cu=np.quantile(e.v.repeat(e.t.astype(int)),[1/3,2/3]); i3=np.digitize(e.v,cu); print('   out of 100 tries by thirds of speed: '+' '.join('%.1f (%.1f)'%(100*(p:=e.n_cs[i3==i].sum()/e.t[i3==i].sum()),100*(p*(1-p)/e.t[i3==i].sum())**.5) for i in range(3)))
        g=e.assign(x=resid(e,'TG',e.t)); g=g[g.t>=mt].sort_values('x'); cz=np.minimum((g.t.cumsum()/g.t.sum()*3).astype(int),2); V=np.column_stack([np.ones(len(g)),g.v-27.5]); c,_,_,_=bn(g.n_cs,g.t,V,.2,False); pr=1/(1+np.exp(-V@c)); print('   out of 100 by thirds of the gain beyond speed, same tries, low to high: '+' | '.join('%.1f (%.1f) gain %+.1f ft, less speed %+.1f'%(100*(p:=g.n_cs[m].sum()/g.t[m].sum()),100*(p*(1-p)/g.t[m].sum())**.5,np.average(g.x[m],weights=g.t[m]),100*(p-(pr[m]*g.t[m]).sum()/g.t[m].sum())) for m in ((cz==i).values for i in range(3))))
        u=e.merge(o,on=['id','y']) if nm=='MLB' else e; i,ie=iv(u,'TG','oTG'); j,je=iv(u.assign(a=u.T1+0),'a','oT1'); print('   what a LASTING foot of gain is worth, speed held%s: %+.2f points (%.2f) [%d runner-seasons, %d tries]; of lead %+.2f (%.2f)'%(' (read from the season beside it)' if nm=='MLB' else '',i,ie,len(u),u.t.sum(),j,je)); print('     so the gain (sd %.2f ft beyond speed) makes %.1f points sd (%.1f)'%(be,abs(i)*be,ie*be))
        # feet off the base at release, lead and gain together: the one unit both sides share
        e2=e.assign(T2=e.T1+e.TG); u2=u.assign(T2=u.T1+u.TG,oT2=u.oT1+u.oTG); z2=z.assign(T2=z.T1+z.TG); rr=resid(z2,'T2',z2.t); br=noise(rr,z2.t)[0] if nm=='MLB' else rr.std(); k2,ke=iv(u2,'T2','oT2'); V=np.column_stack([np.ones(len(e2)),e2.v-27.5,e2.T2-np.average(e2.T2,weights=e2.t)]); c2,s2,_,s2e=bn(e2.n_cs,e2.t,V,.2)
        print('   AT RELEASE, feet off the base (lead and gain): true sd between runners beyond speed %.2f ft; a foot, on the same tries %+.3f (%.3f) log odds = %+.1f points, spread left %.2f; a LASTING foot %+.2f points (%.2f): makes %.1f points sd (%.1f)'%(br,c2[2],s2e[2],100*c2[2]*m0*(1-m0),s2,k2,ke,abs(k2)*br,ke*br))
        if nm=='MLB':
            V=np.column_stack([np.ones(len(u)),u.v-27.5]); _,x0,_,xe=bn(u.n_cs,u.t,V,.2); _,x1,_,_=bn(u.n_cs,u.t,np.column_stack([V,u.oTG,u.oT1]),.2); print('     spread in men caught beyond speed on these: %.2f (%.2f) log odds; with the season beside\'s gain and lead in, %.2f'%(x0,xe[-1],x1)); lr=np.log((e.t+.5)/e.n_init); m=e.t>=mt; Z=np.column_stack([np.ones(m.sum()),e.v[m]-27.5,lr[m]-lr[m].mean()]); s=e.t[m].values**.5; co=np.linalg.lstsq(Z*s[:,None],e.TG[m].values*s,rcond=None)[0]; print('   SELECTION: gain on tries, a ft/s %+.2f with how often he tries held; per doubling of how often he tries %+.2f ft'%(co[1],co[2]*np.log(2)))
            w=e[e.H1.notna()]; print('   the same runners, on tries less on the pitches they stayed on (weighted by tries): first lead %+.2f ft, gain %+.2f ft; tie of last-season habit with outs is in 658'%(np.average(w.T1-w.H1,weights=w.t),np.average(w.TG-w.HG,weights=w.t))); x=e[(e.t>=mt)&(e.n_init>=162)]; cc=np.digitize(x.v,np.quantile(x.v,[1/3,2/3])); print('   gain on tries by thirds of speed, slow to fast: '+' '.join('%.1f'%np.average(x.TG[cc==i],weights=x.t[cc==i]) for i in range(3))+'; first lead on tries '+' '.join('%.1f'%np.average(x.T1[cc==i],weights=x.t[cc==i]) for i in range(3)))
        else: x=e[(e.t>=mt)&(e.n_init>=162)]; cc=np.digitize(x.v,np.quantile(x.v,[1/3,2/3])); print('   gain on tries by thirds of speed: '+' '.join('%.1f'%np.average(x.TG[cc==i],weights=x.t[cc==i]) for i in range(3))+'; Baserunning\'s part alone, sd of the jump %.3f s, of the lead %.2f ft'%(Q.j.std(),Q.H1.std()))
# the other side, ours: 658's reader, as part 3 reads MLB
print('\n==== THE OTHER SIDE, OURS (as part 3; ours never throws over, and its delivery is one number)')
pc0=pc; exec(open(os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2u/runner.py').read().split('B={}')[0]); pc=pc0
cl=O['P'].groupby('gid').club.unique(); ot={(g,a):b for g,l in cl.items() if len(l)==2 for a,b in (l,l[::-1])}
for D in (O,):
    for base in (1,2):
        d=D['C'][(D['C'].base==base)&D['C'].v.notna()].reset_index(drop=True); d['opp']=[str(ot.get(k)) for k in zip(d.gid,d.club)]; y=d.tr.values.astype(float); A=X(d,d.v,1); d['e1']=sg(A@fit(A,y)); eta=np.log(d.e1/(1-d.e1)).values
        T=D['T'][D['T'].base==base].copy(); T['opp']=[str(ot.get(k)) for k in zip(T.gid,T.club)]
        for k,l in (('p','pitcher'),('opp','their club')):
            gr=(d[k].astype(str)+'/'+d.y.astype(str)).values; s=ml(eta,y,gr)[1]; f=T.groupby([k,'y']).out.agg(['size','sum']); _,h,_,he=bn(f['sum'],f['size'],np.ones((len(f),1)),.2); g=mom(d,[k,'y'],'e1'); big=g[g.n>=(60 if base==1 else 40)]; print('  base %d against %-10s tries: habit by season %.2f log odds; tries over expected 10 50 90 [%d]: %s | men caught: %.2f (%.2f) log odds'%(base,l,s,len(big),pc(big.O/big.E,'%.2f'),h,he[-1]))
        print('  base %d by hand: tries of 100 chances right %.2f left %.2f; out of 100 right %.1f left %.1f'%(base,*[100*d.tr[d.left==i].mean() for i in (0,1)],*[100*T.out[T.left==i].mean() for i in (0,1)]))
