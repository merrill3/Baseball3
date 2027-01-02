import json,glob,math,sys,random
R='/tmp/claude-0/s/436410762147/scratchpad/v751/code/'
Y=json.load(open(R+'lite/tools/lib/audit/r24-07b2y3d3/arms/y8.json')); B=Y['ERR.bases']; SE=Y['ERR.steal']
def chi2_sf(x,df):
    # regularized upper incomplete gamma Q(df/2, x/2)
    if df<=0: return float('nan')
    a=df/2.0; x=x/2.0
    if x<=0: return 1.0
    if x<a+1:
        s=1.0/a; t=s; n=a
        for _ in range(2000):
            n+=1; t*=x/n; s+=t
            if abs(t)<abs(s)*1e-14: break
        return 1-s*math.exp(-x+a*math.log(x)-math.lgamma(a))
    b=x+1-a; c=1e300; d=1/b; h=d
    for i in range(1,2000):
        an=-i*(i-a); b+=2; d=an*d+b; d=1e-300 if abs(d)<1e-300 else d; c=b+an/c; c=1e-300 if abs(c)<1e-300 else c; d=1/d; de=d*c; h*=de
        if abs(de-1)<1e-14: break
    return math.exp(-x+a*math.log(x)-math.lgamma(a))*h
def chi2_q95(df):
    lo,hi=0.0,df*5+50
    for _ in range(80):
        m=(lo+hi)/2
        if chi2_sf(m,df)>0.05: lo=m
        else: hi=m
    return lo
def load(files):
    d={}
    for f in files:
        for k,v in json.load(open(f))['draws'].items(): d[k]=d.get(k,0)+v
    st={}
    for k,v in d.items():
        kind,o,s,i=k.split('|'); st.setdefault((kind,int(o),int(s)),{})[int(i)]=v
    return st
def stat(st,kinds=None):
    # A: cells with expected >= 5 only.  B: also the rest of each list pooled, when its expected >= 5.
    A=0;cA=0;fullA=0;Bv=0;cB=0;fullB=0
    for (kind,o,s),c in st.items():
        if kinds and kind not in kinds: continue
        L=B[kind][o][s]; n=sum(c.values()); kept=0;rx=0;re=0
        for i,e in enumerate(L):
            ex=n*e[0]; x=c.get(i,0)
            if ex>=5: A+=(x-ex)**2/ex; Bv+=(x-ex)**2/ex; kept+=1
            else: rx+=x; re+=ex
        cA+=kept; cB+=kept
        if kept and kept==len(L): fullA+=1; fullB+=1
        elif re>=5: Bv+=(rx-re)**2/re; cB+=1; fullB+=1
    return A,cA,cA-fullA,Bv,cB,cB-fullB
def sim(st,rng):
    out={}
    for key,c in st.items():
        L=B[key[0]][key[1]][key[2]]; n=sum(c.values()); w=[e[0] for e in L]
        cc={}
        for i in rng.choices(range(len(L)),weights=w,k=n): cc[i]=cc.get(i,0)+1
        out[key]=cc
    return out
def report(name,st,kinds=None,reps=3000,seed=1):
    A,cA,dA,Bv,cB,dB=stat(st,kinds); n=sum(sum(c.values()) for k,c in st.items() if not kinds or k[0] in kinds)
    rng=random.Random(seed); sa=[];sb=[]
    sub={k:c for k,c in st.items() if not kinds or k[0] in kinds}
    for _ in range(reps):
        s=sim(sub,rng); a,_,_,b,_,_=stat(s); sa.append(a); sb.append(b)
    sa.sort(); sb.sort()
    pa=sum(1 for x in sa if x>=A)/reps; pb=sum(1 for x in sb if x>=Bv)/reps
    qa=chi2_q95(dA) if dA>0 else float('nan'); qb=chi2_q95(dB) if dB>0 else float('nan')
    fa=sum(1 for x in sa if x>qa)/reps if dA>0 else float('nan'); fb=sum(1 for x in sb if x>qb)/reps if dB>0 else float('nan')
    print('%-14s draws %5d | A (cells>=5 only): chi2 %6.1f on %3d cells, naive df %3d, naive p %.3f, simulated p %.3f; sound build past the naive 95th pct %.3f (mean of sound %.1f) | B (rest pooled): chi2 %6.1f, df %3d, naive p %.3f, simulated p %.3f; sound past naive 95th %.3f'%(name,n,A,cA,dA,chi2_sf(A,dA) if dA>0 else float('nan'),pa,fa,sum(sa)/reps,Bv,dB,chi2_sf(Bv,dB) if dB>0 else float('nan'),pb,fb))
    return pa,pb,(chi2_sf(A,dA) if dA>0 else None),(chi2_sf(Bv,dB) if dB>0 else None)
if __name__=='__main__':
    files=sorted(glob.glob(R+'runs/y8_*.json')); print('files',len(files))
    allst=load(files)
    print('lists drawn from',len(allst),'of 80; endings seen',sum(len(c) for c in allst.values()),'of 464')
    report('ALL',allst)
    for k in ['fumble','wild','catch','dropOut','dropIn']: report(k,allst,[k],reps=2000)
    two={k:c for k,c in allst.items() if k[1]==1}; report('two out',two,reps=2000); report('under two',{k:c for k,c in allst.items() if k[1]==0},reps=2000)
    print('per seed (1,000 games each):'); ins=[0,0,0,0]
    for f in files:
        r=report(f.split('y8_')[1][:-5],load([f]),reps=1500)
        for i,p in enumerate(r):
            if p is not None and p>=0.05: ins[i]+=1
    print('seeds inside the 95th percentile: A simulated %d, B simulated %d, A naive %d, B naive %d of %d'%(ins[0],ins[1],ins[2],ins[3],len(files)))
    # halves of 8 seeds
    for h in (files[:8],files[8:]): report('8 seeds',load(h),reps=2000)
    # steal
    den={};err={};who={};nb={};mis={};tot={'games':0,'draws':0,'walk':0,'pasE':0}
    for f in files:
        j=json.load(open(f))
        for a,b in ((den,'den'),(err,'err'),(who,'who'),(nb,'nb'),(mis,'mis')):
            for k,v in j[b].items(): a[k]=a.get(k,0)+v
        tot['draws']+=j['n']; tot['walk']+=j['walk']; tot['pasE']+=j['pasE']
    print('draws',tot,'mismatches',mis)
    print('steal chances asked, by class|bar|live:',den); print('errors:',err)
    for c in (0,1,2):
        n=den.get('%d|bar0|live1'%c,0); x=err.get('%d|bar0|live1'%c,0); p=SE['p'][c]
        print(' class %d: %d of %d = %.4f for %.4f, z %+.2f'%(c,x,n,x/n if n else 0,p,(x-n*p)/math.sqrt(n*p*(1-p)) if n else 0))
    n=sum(den.get('%d|bar0|live1'%c,0) for c in (0,1,2)); x=sum(err.get('%d|bar0|live1'%c,0) for c in (0,1,2)); ex=sum(den.get('%d|bar0|live1'%c,0)*SE['p'][c] for c in (0,1,2))
    print(' all: %d for %.1f expected, z %+.2f; barred or dead chances that erred: %d'%(x,ex,(x-ex)/math.sqrt(ex),sum(v for k,v in err.items() if 'bar0|live1' not in k)))
    print(' who',who); print(' bases',nb)
    for i in (0,1):
        n=sum(v for k,v in who.items() if k.startswith('%d|'%i)); c=0
        for pos,p in SE['who'][i].items():
            x=who.get('%d|%s'%(i,pos),0); print('  who[%d] %s %d for %.1f'%(i,pos,x,n*p))
    for q,key in (('alone','alone'),('third','third')):
        n=sum(v for k,v in nb.items() if k.split('|')[0]==key)
        for i,p in enumerate(SE[q]):
            lab=i+1 if q=='alone' else i; print('  %s n=%d: %d for %.1f'%(q,lab,nb.get('%s|%d'%(key,lab),0),n*p))
