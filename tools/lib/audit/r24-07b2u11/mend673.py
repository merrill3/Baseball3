# 7b2u11, added after rows were seen: what each possible mend would move, caught held by the level. On paper, NOT an arm, nothing chosen.   python3 -W ignore mend673.py > out/mend673.txt
from emu673 import *; from mlb673 import used,onto; from scipy.optimize import brentq
MV={'as played':{},'jump sd -10%':dict(sd=.9),'jump sd -20%':dict(sd=.8),'seen .7':dict(seen=.7),'answer all by release':dict(at=1.),'flight the same':'fl','lead and jump x1.5':dict(feet=1.5),'after -10%':dict(after=.9),'after +10%':dict(after=1.1)}
def go(nm):
    c=chances(); l=copy.deepcopy(L0); ch=MV[nm]
    if ch=='fl': c['fl']=c.fl.mean(); c['dfl']=0.
    else:
        for k,v in ch.items(): l[k]=[l[k][0]*v,l[k][1]] if k=='after' else v if k in ('seen','at') else l[k]*v
    lv=L0['level'][0]; mu=mult(l['when'],c,0)
    def ev(x): l['level'][0]=x; e=E0.emu(c,l,1); return e,e['g0']*mu
    f=lambda x:(lambda e,w:(w*e['pout']).sum()/w.sum())(*ev(x))-.2266
    x=brentq(f,lv-.12,lv+.12,xtol=1e-3); e,w=ev(x); n=w.sum(); w=np.clip(w*28900/n,0,1); d=e['d']; wm_=lambda z:(w*z).sum()/w.sum(); sd=lambda z:wm_((z-wm_(z))**2)**.5; far=wm_((d-wm_(d))>=6); i=c.occ.values==1; th=np.digitize(c.v,np.quantile(c.v,[1/3,2/3])); T=[100*w[i&(th==j)].sum()/w[i].sum() for j in range(3)]; rng=np.random.default_rng(3); o=[]
    for r in range(40): j=np.flatnonzero(rng.random(len(w))<w); k=pd.DataFrame(dict(g=pd.factorize(c.g.values[j])[0],pout=e['pout'][j],pop=e['pop'][j],d=d[j],sp=c.v.values[j])); z=row(k,'pout'); o.append([z[0],z[2],within(k,'pout')[0]])
    return nm,np.mean(o,0),n,sd(e['gain']),sd(d),100*far,T,x
if __name__=='__main__':
    chances(); print('caught held at 22.7 by the level; the tries\' tables not refitted. MLB: gain sd 3.77 by 661\'s target; feet at the catch sd 4.40 (no delayed 4.12); 6 ft or more behind 4.5 of 100 (3.0)')
    with Pool(4) as p:
        for q in p.map(go,MV): print('%-22s a foot %.2f, tenth %.2f, between tries %.2f | tries x%.2f | sd of gain %.2f, of feet at the catch %.2f; 6 ft behind %.1f of 100 | tries by thirds of speed %s | level %.3f'%(q[0],*q[1],q[2]/46834,q[3],q[4],q[5],' '.join('%.0f'%v for v in q[6]),q[7]))
    k=used(mlbtries()); O=ourtries(); f=O.vc*0+(87.75-O.T2-O.d); print('MLB between tries by year: '+' | '.join('%d %.2f (%.2f), no delayed %.2f (%.2f)'%(y,*within(onto(k[k.y==y])),*within(onto(k[(k.y==y)&(k.is_sba_delayed==0)]))) for y in (2024,2025,2026)))
    print('ours by season: '+' '.join('%.2f'%within(O[O.y==s].assign(g=lambda q:pd.factorize(q.g)[0]))[0] for s in ALL)); print('feet run from release to the catch: ours mean %.2f, 10 50 90 %s'%(f.mean(),pcs(f,(10,50,90))))
