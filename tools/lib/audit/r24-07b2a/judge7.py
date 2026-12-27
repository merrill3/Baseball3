# 7b2a's marks read from season folders, each beside MLB 2024 to 2026 (whole.py's cells): balls in the wrong place by kind, left less right, hits per 100 by launch at the last arm's speeds with one season's error, infield hits, pulled homers.   python3 judge7.py NAME=DIR,DIR ..
from sum7 import *; from lib7 import tv,H,KIND
def table(d):
    b=d[(d.inplay==1)&(d.bunt!=1)&d.launch_angle.notna()].copy()
    for c in('hc_x','hc_y'): b[c]=pd.to_numeric(b[c],errors='coerce').astype(float)
    r=np.where(b.spray.notna(),b.spray,np.degrees(np.arctan2(b.hc_x-126,205-b.hc_y))); b['p']=np.where(b.stand=='R',-r,r); b['far']=2.375*np.hypot(b.hc_x-126,205-b.hc_y); return b[np.isfinite(b.p)]
if __name__=='__main__':
    R=[go(a) for a in sys.argv[1:]]; M=go('MLB=/root/b3-audit/ruled')[1]; F=sorted(glob.glob('/root/b3-audit/ruled/pitches-*')); yr=[os.path.basename(f).split('-')[1] for f in F] if 0 else [f.split('pitches-')[1][:4] for f in F]; m=table(M); m['y']=np.array(yr)[m.index.get_level_values(0)]; T=[(n,table(d)) for n,d in R]
    k=lambda b,lo,hi:b[(b.launch_angle>=lo)&(b.launch_angle<hi)]
    for kind,lo,hi in KIND:
        q=k(m,lo,hi); h=H(q.p); ys=[max(tv(H(q.p[q.y==y]),H(q.p[q.y!=y])) for y in ('2024','2025','2026'))]; lr=lambda b:b.p[b.stand=='L'].mean()-b.p[b.stand=='R'].mean(); print('%-9s wrong %%: MLB year to year %.1f; '%(kind,ys[0])+'; '.join('%s %.1f'%(n,tv(H(k(b,lo,hi).p),h)) for n,b in T)+' | left less right: MLB %+.1f; '%lr(q)+'; '.join('%s %+.1f'%(n,lr(k(b,lo,hi))) for n,b in T))
    W=rate(R[-1][1])[1]; f=lambda h:' '.join('%6.1f'%x for x in h); print('hits per 100 from  '+' '.join('%6d'%x for x in B[:-1])); hm,_,bm=rate(M,W); print('MLB               ',f(hm))
    for n,d in R: h,_,b=rate(d,W); g=b.groupby('l').h; print('%-18s '%n+f(h)); print('  less MLB         '+f(h-hm)+'   error '+f(np.hypot(g.std()/np.sqrt(g.size()),0)))
    print('\n%-8s infield hits a team-game (singles taken within 155 ft) | homers pulled past 20 degrees, %% : right, left | hits per 100 grounders by side R, L'%'')
    for n,b in [('MLB',m)]+T:
        G=2*(m.game_pk.nunique() if n=="MLB" else sum(x.game_pk.nunique() for _,x in b.groupby(b.index.get_level_values(0)))); hr=b[b.events=="home_run"]; gr=k(b,-91,10); print("%-8s %s | %.1f, %.1f | %.1f, %.1f"%(n,"%.3f"%(((b.events=="single")&(b.far<155)).sum()/G) if b.far.notna().any() else "(ours say no place: lowwho.js)",*[100*(hr.p[hr.stand==s]>20).mean() for s in "RL"],*[100*gr.events[gr.stand==s].isin(HIT).mean() for s in "RL"]))
