import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v749/ours'); from lib import *
d=load(); rng=np.random.default_rng(20270102); n=len(d['y'])
gs=np.where(np.isnan(d['gs']),np.log((1-rng.random(n))*(1-rng.random(n))),d['gs'])
P=physics(d,gs); r=d['route']; keep=d['high']==0; y=d['y']; ED=np.arange(12,49,3)
paid=np.where(r>=3,d['ev'],np.maximum(20,P['ev'])); k=np.digitize(d['dep'],ED)-1; side=np.digitize(d['ins'],SC); inr=(k>=0)&(k<12)&keep
def fe(v,m,w=(3,4)):   # depth curve with bat- and pitch-speed cells held: demean within cell, least squares
    kk=k[m]; vv=v[m].astype(float)
    if w is None: return np.array([vv[kk==j].mean() if (kk==j).any() else np.nan for j in range(12)])
    c=np.unique(np.column_stack([np.round(d['bs'][m]/w[0]),np.round(d['mph'][m]/w[1])]),axis=0,return_inverse=True)[1].ravel(); nc=c.max()+1; cnt=np.bincount(c,minlength=nc)
    D=np.zeros((len(kk),12)); D[np.arange(len(kk)),kk]=1
    for j in range(12): D[:,j]-=(np.bincount(c,weights=D[:,j],minlength=nc)/cnt)[c]
    vd=vv-(np.bincount(c,weights=vv,minlength=nc)/cnt)[c]; return np.linalg.pinv(D.T@D)@(D.T@vd)
def peak(g):
    z=np.convolve(g,[.25,.5,.25],'same'); z[0],z[-1]=g[0],g[-1]; p=int(np.argmax(z)); x=ED[p]+1.5
    if 0<p<11:
        a,b,c=z[p-1:p+2]
        if a-2*b+c<0: x+=3*.5*(a-c)/(a-2*b+c)
    return x
def pk(v,m,w=(3,4)):
    a=peak(fe(v,m,w)); e=np.std([peak(fe(v,m&(y==s),w)) for s in (631,632,633,634)],ddof=1)/2; return '%.1f (%.1f)'%(a,e)
gbar=np.log(1-P['lossBar']); goff=np.log(1-P['lossOff']); gslip=np.log(P['slip']); gtop=np.log(P['top']); lev=np.log(np.maximum(20,paid))
hard=100.*(paid>=95); hardw=100.*(d['ev']>=95)
SN={2:'inside',1:'middle',0:'outside'}
print('feet inside, mean by side:',{SN[s]:round(float(d['ins'][inr&(side==s)].mean()),3) for s in SN},'| depth mean, sd by side',{SN[s]:(round(float(d['dep'][keep&(side==s)].mean()),1),round(float(d['dep'][keep&(side==s)].std()),1)) for s in SN},'| timing ms mean by side',{SN[s]:round(float(d['tm'][keep&(side==s)].mean()),1) for s in SN})
for s in (2,1,0):
    m=inr&(side==s); print('\n==',SN[s],'n',int(m.sum()))
    print(' best depth, hard share (report form): paid',pk(hard,m),'| as written',pk(hardw,m),'| cells 1 mph x 2 mph',pk(hard,m,(1,2)),'| nothing held',pk(hard,m,None))
    print(' best depth, struck balls only (no glanced): all',pk(hard,m&(r>=3)),'| fair only',pk(hard,m&(r>=6)))
    print(' best depth by parts of log exit speed (held): bar loss alone',pk(gbar,m),'| + off-center',pk(gbar+goff,m),'| + slip',pk(gbar+goff+gslip,m),'| + top = log ev',pk(lev,m),'| off-center alone',pk(goff,m),'| slip alone',pk(gslip,m),'| off+slip',pk(goff+gslip,m),'| top alone, nothing held',pk(gtop,m,None))
    print(' best depth, hard share with one part taken out: no bar loss',pk(100.*(paid/(1-P['lossBar'])>=95),m),'| no off-center, no slip (bar and top only)',pk(100.*(P['top']*(1-P['lossBar'])>=95),m),'| bar only at the mean top (lossBar<=9.5%)',pk(100.*(P['lossBar']<=.095),m))
    f=lambda v: ' '.join('%.1f'%x for x in v)
    print(' curves by 3-inch step 12..48 (held; 100 x log points, each less its best):')
    for nm,v in (('bar',gbar),('off',goff),('slip',gslip),('log ev',lev)): c=100*fe(v,m); print('   %-7s'%nm,f(c-np.nanmax(c)))
    c=fe(hard,m); print('   hard   ',f(c-c.max())); c=fe(hard,m,None); print('   hard raw',f(c))
    print('   top raw (mph)',f(np.exp(fe(gtop,m,None))),' bat speed raw',f(fe(d['bs'],m,None)))
    print('   mean feet inside by step',' '.join('%.2f'%x for x in fe(d['ins'],m,None)),'| mean place',f(fe(d['spot'],m,None)),'| glanced share',f(100*fe((r==1)*1.,m,None)),'| mean x*R',' '.join('%.2f'%x for x in fe(d['x']*H['R'],m,None)),'| n',' '.join('%d'%(k[m]==j).sum() for j in range(12)))
