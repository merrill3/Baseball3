# 7b2r6b part 3, end: at the same chance, are there more tries in left; and what the runner's reading would need of ours.   python3 -W ignore lasta.py > out/lasta.txt
from savant import *
j,q,E=joined(); B=[-1,.02,.05,.08,.12,.16,.2,.25,.3,.4,.5,.6,.75,2]
def ex(l,o,c):
    b,k=np.digitize(l.pp,B),np.digitize(o.pp,B); r=np.bincount(k,o[c],len(B)+1)/np.maximum(1,np.bincount(k,minlength=len(B)+1)); return r[b].sum()
print("LEFT AT THE OTHER FIELDS' RATES FOR THE SAME CHANCE: got / told by the others, of the same plays (the difference, its error)")
for kd,n,k in (('s13','first to third, air, under two out',lambda d:(d.la>=9.5)&(d.outs<2)),('s13','first to third, ground, under two out',lambda d:(d.la<9.5)&(d.outs<2)),('s13','first to third, two out',lambda d:d.outs==2),('s2h','second to home',lambda d:d.outs>=0)):
    x=j[(j.kind==kd)&k(j)]
    for y in (2024,2025,2026,0):
        z=x[(x.y==y)|(y==0)]; L,R=z[z.pos==7],z[z.pos!=7]; s=[]
        for c in ('tried','made','out'):
            v=ex(L,R,c); bs=[a[c].sum()-ex(a,b,c) for i in range(150) for a,b in [(L.sample(len(L),replace=True,random_state=i),R.sample(len(R),replace=True,random_state=i+999))]]; s.append('%s %d / %.0f (%+.0f, %.0f)'%({'tried':'tries','made':'made it','out':'out'}[c],L[c].sum(),v,L[c].sum()-v,np.std(bs)))
        print('  %-38s %-5s '%(n,y or 'all')+' ; '.join(s))
a=O[(O.kind=='s13')&(O.tried==1)&(O.true<.5)]; e=np.arange(-.5,.55,.1); r=np.array([a[(a.true>=u-.05)&(a.true<u+.05)].out.mean() for u in e]); r=np.where(np.isnan(r),1,r); F=lambda s:np.interp(s,e,r,left=1,right=0)
h=O[(O.kind=='s13')&(O.la>=9.5)&(O.outs<2)&(O.pos==7)]; print('\nOURS in left, air, under two out: '+str(len(h))+' plays; he thought and his line, tries: least 1 5 50 of 100: est %s, line %s'%(' '.join('%.2f'%v for v in h[h.tried==1].est.quantile([.01,.05,.5])),' '.join('%.2f'%v for v in h[h.tried==1].dare.quantile([.01,.05,.5]))))
rg=np.random.default_rng(3); mis=(h[h.tried==1].est-h[h.tried==1].true).std(); print('  his misjudgment now, s: %.3f'%mis)
line=np.median(h[(h.tried==0)].est.quantile(.97)); need=h.dare if h.dare.notna().all() else line
G=lambda z:'%.1f/%.1f'%(100*z.mean(),100*F(h.true.values[z]).mean()); base=((h.est>=h.dare)&(h.tried==1)).sum()/max(1,(h.tried==1).sum()); print('  of tries, est at or over his line: %.3f; of holds, under it: %.3f'%(base,(h[h.tried==0].est<h[h.tried==0].dare).mean()))
print('  tries/outs of 100 if his line is lower by s: '+' '.join('%.1f: %s'%(c,G(((h.tried==1)|(h.est>=h.dare-c)).values)) for c in (0,.1,.2,.3,.4,.5)))
print('  tries/outs of 100 if he misjudges by this much more (sd, s): '+' '.join('%.1f: %s'%(c,G((h.est+rg.normal(0,1,len(h))*c>=h.dare).values)) for c in (0,.1,.2,.3,.4,.5)))
print('  MLB: tries 14.5, outs 9.2 (1.9)')
