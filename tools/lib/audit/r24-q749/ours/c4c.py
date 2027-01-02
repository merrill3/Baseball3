import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v749/ours'); from lib import *
d=load(); rng=np.random.default_rng(20270102); n=len(d['y'])
gs=np.where(np.isnan(d['gs']),np.log((1-rng.random(n))*(1-rng.random(n))),d['gs'])
P=physics(d,gs); r=d['route']; keep=d['high']==0; y=d['y']; ED=np.arange(12,49,3)
paid=np.where(r>=3,d['ev'],np.maximum(20,P['ev'])); k=np.digitize(d['dep'],ED)-1; side=np.digitize(d['ins'],SC); inr=(k>=0)&(k<12)&keep
tc=np.where(d['type']<=1,0,np.where(d['type']==2,1,np.where(d['type']>=6,3,2)))
def fe(v,m,cols):
    kk=k[m]; vv=v[m].astype(float); c=np.unique(np.column_stack([q[m] for q in cols]),axis=0,return_inverse=True)[1].ravel(); nc=c.max()+1; cnt=np.bincount(c,minlength=nc)
    D=np.zeros((len(kk),12)); D[np.arange(len(kk)),kk]=1
    for j in range(12): D[:,j]-=(np.bincount(c,weights=D[:,j],minlength=nc)/cnt)[c]
    vd=vv-(np.bincount(c,weights=vv,minlength=nc)/cnt)[c]; return np.linalg.pinv(D.T@D)@(D.T@vd)
def peak(g):
    z=np.convolve(g,[.25,.5,.25],'same'); z[0],z[-1]=g[0],g[-1]; p=int(np.argmax(z)); x=ED[p]+1.5
    if 0<p<11:
        a,b,c=z[p-1:p+2]
        if a-2*b+c<0: x+=3*.5*(a-c)/(a-2*b+c)
    return x
def pk(v,m,cols): return '%.1f (%.1f)'%(peak(fe(v,m,cols)),np.std([peak(fe(v,m&(y==s),cols)) for s in (631,632,633,634)],ddof=1)/2)
base=[np.round(d['bs']/3),np.round(d['mph']/4)]; pit=base+[tc,np.round(d['z']/.4)]; pit2=pit+[np.round(d['ins']/.15)]
hard=100.*(paid>=95); goff=np.log(1-P['lossOff']); gslip=np.log(P['slip']); gbar=np.log(1-P['lossBar']); lev=np.log(np.maximum(20,paid))
for s,nm in ((2,'inside'),(1,'middle'),(0,'outside')):
    m=inr&(side==s)
    print(nm,'hard share best depth: report cells',pk(hard,m,base),'| + pitch type (4) and height (0.4 ft)',pk(hard,m,pit),'| + feet inside (0.15 ft)',pk(hard,m,pit2))
    print('    off-center alone: report cells',pk(goff,m,base),'| + type, height',pk(goff,m,pit),' ; off+slip: ',pk(goff+gslip,m,base),'|',pk(goff+gslip,m,pit),' ; bar alone:',pk(gbar,m,base),'|',pk(gbar,m,pit2),' ; log ev:',pk(lev,m,base),'|',pk(lev,m,pit2))
    c=100*fe(goff+gslip,m,pit); print('    off+slip curve, type and height held (100 x log, less best):',' '.join('%.1f'%x for x in c-c.max()))
    c=fe(hard,m,pit2); print('    hard curve, all held:',' '.join('%.1f'%x for x in c-c.max()))
