# 7b2r6b part 3: the runner or the throw: left's outs at the other fields' rates for the same chance; hard throws and how many are won; ours beside.   python3 -W ignore part3.py > out/part3.txt
from savant import *
j,q,E=joined(); j['sh']=j.mph/j.armf; B=[-1,.05,.10,.15,.2,.3,.5,.75,2]; P=((7,'left'),(8,'center'),(9,'right')); rg=np.random.default_rng(4)
ks={'air, under two out':lambda d:(d.la>=9.5)&(d.outs<2),'every first to third':lambda d:d.outs>=0}
def exp_(t,o):   # t's outs at o's rate in each band
    b=np.digitize(t.pp,B); c=np.digitize(o.pp,B); r=np.bincount(c,o.out,len(B)+1)/np.maximum(1,np.bincount(c,minlength=len(B)+1)); return r[b].sum()
for kd in ('s13','s2h'):
    for n,k in ks.items():
        x=j[(j.kind==kd)&k(j)&(j.tried==1)]; L=x[x.pos==7]; R_=x[x.pos!=7]
        if kd=='s2h' and n!='every first to third': continue
        print('== %s, %s'%(kd,n)); 
        for nm,l,r in [('all years',L,R_)]+[(str(y),L[L.y==y],R_[R_.y==y]) for y in (2024,2025,2026)]:
            e=exp_(l,R_ if nm!='all years' else r); s=[exp_(l.sample(len(l),replace=True,random_state=i),R_.sample(len(R_),replace=True,random_state=i)) for i in range(200)]; f=len(l)*R_.out.mean(); print('  %-9s left: %d tries, %d outs; at the other fields\' plain rate %.1f; at their rate for the same chance %.1f (%.1f)'%(nm,len(l),l.out.sum(),f,e,np.std(s)))
print('\nHARD THROWS (.92 of his arm figure or more) on tries for third: MLB [tries with a throw listed]: contested of 100 tries, won of 100 contested | outs with no hard throw')
for n,k in ks.items():
    print(' '+n)
    for y in (2024,2025,2026,0):
        s=[]
        for p,l in P: x=j[(j.kind=='s13')&k(j)&(j.pos==p)&(j.tried==1)&j.sh.notna()&((j.y==y)|(y==0))]; c=x[x.sh>=.92]; s.append('%s [%d] %.0f (%.0f), %.0f (%.0f) | %d'%(l,len(x),100*len(c)/len(x),100*er(len(c)/len(x),len(x)),100*c.out.mean(),100*er(c.out.mean(),len(c)),x.out.sum()-c.out.sum()))
        print('   %-5s '%(y or 'all')+' ; '.join(s))
d=O[(O.kind=='s13')&(O.tried==1)]; print(' ours, thrown at (under .4 s to spare): of 100 tries, won of 100')
for n,k in ks.items(): print('   %-22s '%n+' ; '.join('%s %.0f, %.0f'%(l,100*(x.true<.4).mean(),100*x[x.true<.4].out.mean()) for p,l in P for x in [d[k(d)&(d.pos==p)]]))
print('\nCHECK of the .92 line: contested and won in left (air, under two out) at .85 .88 .92 .95 of his arm; center and right together')
for c in (.85,.88,.92,.95):
    s=[]
    for l,g in (('left',lambda d:d.pos==7),('center, right',lambda d:d.pos!=7)): x=j[(j.kind=='s13')&ks['air, under two out'](j)&g(j)&(j.tried==1)&j.sh.notna()]; z=x[x.sh>=c]; s.append('%s %.0f, %.0f (%.0f)'%(l,100*len(z)/len(x),100*z.out.mean(),100*er(z.out.mean(),len(z))))
    print('   %.2f: '%c+' ; '.join(s))
