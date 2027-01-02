# own check of gate (c): drawn endings against y8's table; steal classes against the lever
import json, math, sys
import numpy as np
R='/root/w/r753/'; SEEDS=[699,700,701,702]
A='/home/user/Baseball3/tools/lib/audit/r24-07b2y3d3/arms/'
def load(arm): return json.load(open(A+arm+'.json'))
def counts(arm,seeds):
    c={}
    for s in seeds:
        g=json.load(open(R+'%s-%d.g3'%(arm,s)))
        for k,v in g['draws'].items(): c[k]=c.get(k,0)+v
    return c
def build(EB,c,filt=None):
    # returns per list: n, shares (full), obs per ending
    L=[]
    for kind in EB:
        for o in range(2):
            for s in range(8):
                if filt and not filt(kind,o,s): continue
                lst=EB[kind][o][s]; sh=np.array([e[0] for e in lst],float)
                obs=np.array([c.get('%s|%d|%d|%d'%(kind,o,s,k),0) for k in range(len(lst))],float)
                L.append((kind,o,s,int(obs.sum()),sh,obs))
    return L
def chi(L):
    x=0; cells=0; lists=0; mean=0
    for kind,o,s,n,sh,obs in L:
        if n==0: continue
        lists+=1; e=n*sh; m=e>=5
        x+=(((obs-e)**2/e)[m]).sum(); cells+=int(m.sum()); mean+=((1-sh)[m]).sum()
    return x,cells,lists,mean
def simulate(L,N,rng):
    tot=np.zeros(N)
    for kind,o,s,n,sh,obs in L:
        if n==0: continue
        e=n*sh; m=e>=5
        if not m.any(): continue
        p=sh/sh.sum()
        d=rng.multinomial(n,p,size=N)
        tot+=(((d-e)**2/e)[:,m]).sum(axis=1)
    return tot
def run(arm,seeds,label,N=40000,seed=75317,filt=None,cdict=None):
    EB=load(arm)['ERR.bases']; c=cdict if cdict is not None else counts(arm,seeds)
    known=set('%s|%d|%d|%d'%(kind,o,s,k) for kind in EB for o in range(2) for s in range(8) for k in range(len(EB[kind][o][s])))
    stray=[k for k in c if k not in known]
    L=build(EB,c,filt); x,cells,lists,mean=chi(L); n=sum(l[3] for l in L)
    rng=np.random.default_rng(seed); t=simulate(L,N,rng)
    print('%-34s drawn %5d lists with draws %2d cells>=5 %3d chi2 %6.2f  exact mean %.2f sim mean %.2f  chance %.4f (+-%.4f) N %d stray keys %d'%(label,n,lists,cells,x,mean,t.mean(),(t>=x-1e-9).mean(),math.sqrt(max((t>=x).mean()*(1-(t>=x).mean()),1e-9)/N),N,len(stray)))
    return x,(t>=x-1e-9).mean()
if __name__=='__main__':
    EB=load('y8')['ERR.bases']
    nl=sum(1 for k in EB for o in EB[k] for s in o); ne=sum(len(s) for k in EB for o in EB[k] for s in o)
    dev=max(abs(sum(e[0] for e in s)-1) for k in EB for o in EB[k] for s in o)
    print('y8 table: lists',nl,'endings',ne,'largest |sum of shares - 1|',dev, 'y8n same ERR.bases as y8:',load('y8n')['ERR.bases']==EB, 'same ERR.steal:',load('y8n')['ERR.steal']==load('y8')['ERR.steal'])
    print('joined3 has ERR.bases:', 'ERR.bases' in load_j if False else '')
    run('y8',SEEDS,'y8 699-702, all')
    run('y8',SEEDS,'y8 699-702, all, other seed',N=100000,seed=20270102)
    for s in SEEDS: run('y8',[s],'y8 season %d'%s,N=20000,seed=900+s)
    for kind in EB: run('y8',SEEDS,'y8 kind %s'%kind,N=20000,seed=31,filt=lambda k,o,st,kind=kind:k==kind)
    run('y8',SEEDS,'y8 under two out',N=20000,seed=32,filt=lambda k,o,st:o==0)
    run('y8',SEEDS,'y8 two out',N=20000,seed=33,filt=lambda k,o,st:o==1)
    run('y8n',SEEDS,'y8n 699-702 (its own table)',N=20000,seed=34)
    # pooled variant: cells under 5 pooled into one 'rest' cell per list (my own extra form)
    c=counts('y8',SEEDS); L=build(EB,c)
    def chip(L,draw=None):
        x=0; cells=0
        for i,(kind,o,s,n,sh,obs) in enumerate(L):
            if n==0: continue
            e=n*sh; m=e>=5; ob=obs if draw is None else draw[i]
            x=x+(((ob-e)**2/e)[...,m]).sum(axis=-1); cells+=int(m.sum())
            er=e[~m].sum()
            if er>=5: x=x+(ob[...,~m].sum(axis=-1)-er)**2/er; cells+=1
        return x,cells
    x,cells=chip(L); rng=np.random.default_rng(4242); N=40000
    draw=[rng.multinomial(n,sh/sh.sum(),size=N) if n else None for kind,o,s,n,sh,obs in L]
    t,_=chip(L,draw)
    print('pooled-rest variant (mine): cells %d chi2 %.2f sim mean %.2f chance %.4f'%(cells,x,t.mean(),(t>=x).mean()))
    # endings checked in the log
    tot=0; walk=0; mis=0
    for s in SEEDS:
        g=json.load(open(R+'y8-%d.g3'%s)); tot+=g['n']; walk+=g['walk']; mis+=sum(g['mis'].values())
    print('y8 draws n',tot,'ended the game (not compared)',walk,'compared',tot-walk,'not as drawn',mis)
    print('== steal ==')
    for arm in ['y8','y8n']:
        P=load(arm)['ERR.steal']['p']
        den={};err={};allk={}
        per={}
        for s in SEEDS:
            g=json.load(open(R+'%s-%d.g3'%(arm,s)))
            for k,v in g['den'].items():
                allk[k]=allk.get(k,0)+v
            for cls in range(3):
                k='%d|bar0|live1'%cls; n=g['den'].get(k,0); e=g['err'].get(k,0)
                den[cls]=den.get(cls,0)+n; err[cls]=err.get(cls,0)+e
                per.setdefault(cls,[]).append((e-n*P[cls])/math.sqrt(n*P[cls]*(1-P[cls])))
            for k,v in g['err'].items():
                if 'bar0|live1' not in k: print('  error outside the counted chances',arm,s,k,v)
        print(arm,'all chance keys',allk)
        for cls,name in enumerate(['second, third empty','second, third taken','third']):
            n=den[cls]; e=err[cls]; p=P[cls]; z=(e-n*p)/math.sqrt(n*p*(1-p))
            # exact binomial two-sided-ish tail
            from math import comb
            lo=sum(math.exp(math.lgamma(n+1)-math.lgamma(i+1)-math.lgamma(n-i+1)+i*math.log(p)+(n-i)*math.log(1-p)) for i in range(0,e+1))
            hi=sum(math.exp(math.lgamma(n+1)-math.lgamma(i+1)-math.lgamma(n-i+1)+i*math.log(p)+(n-i)*math.log(1-p)) for i in range(e,n+1))
            # with the error from the observed rate instead (Wald)
            ph=e/n; zw=(ph-p)/math.sqrt(ph*(1-ph)/n)
            print('  %-20s %4d of %5d  of 100: %.2f for %.2f  gap %+5.2f (observed-rate error: %+5.2f)  exact tail below %.4f above %.4f  by season %s'%(name,e,n,100*ph,100*p,z,zw,lo,hi,' '.join('%+.1f'%v for v in per[cls])))
