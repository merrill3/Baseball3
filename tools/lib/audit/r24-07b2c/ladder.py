# 7b2c, part 1.2: the mends, each alone and together, fitted on MLB 2024-25 and read on 2026, told on the game's own balls.   python3 ladder.py N NAME .. (OURS=file,file)
from replay import *; from scipy.optimize import least_squares; import time
o=ours(*os.environ.get('OURS','/root/w/rec/e-201.f32,/root/w/rec/e-202.f32').split(',')); TOL=[5,5,2,2,2,2,3]
def ref(y):
    m=mlb(y); m=m[m.fair&m.la.notna()&m.ev.notna()]; b=m[m.aa.notna()&m.bat_speed.notna()&m.release_speed.notna()]; w=np.ones(len(m)); return dict(R=rows(m.la,m.ev),L=lah(m.la),E=H(m.ev)/len(m),hard=hard(m.la.values,m.ev.values,w),pk=peak(b.la.values,b.aa.values,b.ev.values,b.bat_speed.values,b.release_speed.values))
def wfit(L,A,v,w0,t=.85):   # hardtest's own fit, with weights
    F=np.array([np.ones(len(L)),L,L*L,A,A*A,A*L]).T; w=np.ones(len(L))
    for _ in range(25): Y=F*(w*w0)[:,None]; b=np.linalg.solve(Y.T@F,Y.T@v); r=v-F@b; w=np.where(r>0,t,1-t)/np.maximum(abs(r),.004)
    return -b[1]/2/b[2],-b[5]/2/b[2]
def top(p):
    k=(p.bat_speed.between(64,84)&p.aa.between(-10,28)&((p.la-p.aa).abs()<25)&(p.w>.02)).values; q=p[k]; return wfit(q.la.values,q.aa.values-8,(q.ev/(1.2242*q.bat_speed+.2242*.9*q.release_speed)).values,q.w.values)
def get(p): w=p.w.values; return dict(R=rows(p.la,p.ev,w),L=lah(p.la,w),E=H(p.ev,w)/w.sum(),hard=hard(p.la.values,p.ev.values,w),pk=top(p),fair=w.mean(),hr=homers(TAB,p.la.values,p.ev.values,w))
TAB=table(o)
def resid(g,M,F0): 
    r=np.concatenate([(np.array(a[1])-b[1])/t for a,b,t in zip(g['R'],M['R'],TOL)]); return np.r_[r,(g['E']-M['E'])*100*.8,(g['L']-M['L'])*100*.8,(g['hard']-M['hard'])/.4,(g['pk'][0]-M['pk'][0])/.6,(g['pk'][1]-M['pk'][1])/.15,(g['fair']-F0)*100/.4]
def say(n,g,M,N): 
    print('%-10s'%n+' | '.join('%4.1f:%s'%(s,' '.join('%+3.0f'%(x-y) for x,y in zip(q,M['R'][i][1]))) for i,(s,q) in enumerate(g['R'])))
    bad=sum((np.abs(np.array(a[1])-b[1])>t).sum() for a,b,t in zip(g['R'],M['R'],TOL)); f=lambda g,M:'speed wrong %.2f launch %.2f'%(50*np.abs(g['E']-M['E']).sum(),50*np.abs(g['L']-M['L']).sum())
    print('          %s (2026 %s) | 98 up at 15-40 %.2f (MLB %.2f, %.2f) | top %.1f, %.2f a degree | fair a touched %.3f | homers of 100 %.2f | quantiles out of their gate %d of 42'%(f(g,M),f(g,N),g['hard'],M['hard'],N['hard'],*g['pk'],g['fair'],g['hr'],bad),flush=True)
MEND=dict(whole=1,grip=.35,fric=9.); BAR=['hs','hf','hp','el','ea','ew']; NO=dict(over=0.)
X0=dict(spr=(.05,.03),sprp=(2.,.3),gam=(1.5,.3),wide=(1,.03),shift=(0,.05),off=(.798,.1),lose=(.7465,.1),over=(.1222,.03),pow=(2.595,.3),top=(1.0275,.004),hs=(.1174,.01),hf=(37.66,.4),hp=(1.82,.15),el=(.3844,.04),ea=(46.56,.4),ew=(2.99,.3),tieO=(.3,.15),tieU=(.1,.1),tiep=(2.,.3),grip=(.2857,.03),qs=(.00091,.0005),up=(0,.4),sprO=(.03,.02),sprU=(.01,.01),fric=(.3,.05))
one_=NO; G2=dict(NO,gam=2.); SW=dict(G2,off=.693,lose=.831,sprO=.055,sprp=1.74); V={ 'w1':(dict(G2,gam=1.,whole=1),'off lose top sprO sprp'),'w15':(dict(G2,gam=1.5,whole=1),'off lose top sprO sprp'),'topped+whole':(dict(G2,whole=1),'off lose top sprO sprp'),'topped+grip':(dict(G2,grip=.35,fric=9.),'off lose top sprO sprp'),'topped+mend0':(dict(G2,**MEND),'off lose top sprO sprp'),'topped+qs':(G2,'off lose top sprO sprp qs'),'topped+gr':(G2,'off lose top sprO sprp grip wide shift'),'topped+1':(dict(G2,gam=1.),'off lose top sprO sprp'),'topped+p2':(dict(G2,sprp=2.),'off lose top sprO'),'topped+w+p':(dict(G2,whole=1),'off lose top sprO sprp wide shift'),'swings':(SW,''),'swings+top':(SW,'top'),'topped':(G2,'off lose top sprO sprp'),'topped+place':(G2,'off lose top sprO sprp wide shift'),'topped+bar':(G2,'off lose top sprO sprp hs hf hp el ea ew'),'topped+placebar':(G2,'off lose top sprO sprp wide shift hs hf hp el'),'topped+mend':(dict(G2,**MEND),'off lose top sprO sprp wide shift'),'topped+all':(dict(G2,**MEND,up=2.),'off lose top sprO sprp wide shift'),'sw+place':(SW,'top wide shift'),'sw+bar':(SW,'top hs hf hp el ea ew'), 'spr1':(NO,'off lose top wide shift spr'),'sprp':(NO,'off lose top wide shift sprO sprU sprp'),'gam':(NO,'off lose top wide shift sprO sprU gam'),'gam2':(dict(NO,gam=2.),'off lose top wide shift sprO sprU sprp'),'gamp':(NO,'off lose top wide shift sprO sprU sprp gam'),'spr+whole':(dict(NO,whole=1),'off lose top wide shift sprO sprU'),'spr+grip':(dict(NO,grip=.35,fric=9.),'off lose top wide shift sprO sprU'),'spr+mend':(dict(NO,**MEND),'off lose top wide shift sprO sprU'),'spr+all':(dict(NO,**MEND,up=2.),'off lose top wide shift sprO sprU'),'spr+bar':(NO,'off lose top wide shift sprO sprU hs hf hp el ea ew'),'over+spr':({},'off lose top wide shift over pow sprO sprU'), # name: (fixed, free)
 'whole':(dict(whole=1),''),'grip':(dict(grip=.35,fric=9.),''),'both':(MEND,''),'bar':({},'hs hf hp el ea ew top'),'up2':(dict(up=2.),'shift'),
 'four':(dict(MEND,up=2.),'shift wide hs hf hp el ea ew top'),'four+':(dict(MEND,up=2.),'shift wide off lose over pow top hs hf hp el ea ew'),
 'one':(NO,'off lose top wide shift'),'onebar':(NO,'off lose top wide shift hs hf hp el ea ew'),'tie':(NO,'off lose top wide shift tieO tieU'),'tiebar':(NO,'off lose top wide shift tieO tieU hs hf hp el ea ew'),
 'tie+up':(dict(NO,up=2.),'off lose top wide shift tieO tieU'),'tie+mend':(dict(NO,**MEND),'off lose top wide shift tieO tieU'),'tie+all':(dict(NO,**MEND,up=2.),'off lose top wide shift tieO tieU'),'tie+free':(NO,'off lose top wide shift tieO tieU grip up'),
 'spr':(NO,'off lose top wide shift sprO sprU'),'spr+up':(dict(NO,up=2.),'off lose top wide shift sprO sprU'),'spr+tie':(NO,'off lose top wide shift tieO tieU sprO sprU up'),'spr+tieg':(NO,'off lose top wide shift tieO tieU sprO sprU up grip')}
if __name__=='__main__':
    n=int(sys.argv[1]); d=o.sample(n,random_state=1).reset_index(drop=True); M,N=ref((2024,2025)),ref((2026,)); f0=play(d); F0=f0.w.mean(); out={}
    for v in sys.argv[2:]:
        t=time.time()
        if v=='base': say('base',get(f0),M,N); continue
        fx,fr=V[v]; fr=fr.split(); ex=lambda p:{**{k:v for k,v in p.items() if k!='spr'},**(dict(sprO=p['spr'],sprU=p['spr']) if 'spr' in p else {})}; g=lambda q:get(play(d,**ex({**fx,**{k:X0[k][0]+X0[k][1]*z for k,z in zip(fr,q)}}))); 
        def f(q):
            try: r=resid(g(q),M,F0); return np.where(np.isfinite(r),r,50)
            except Exception: return np.full(42+20+15+4,50.)
        if fr: r=least_squares(f,np.zeros(len(fr)),diff_step=None,x_scale=1.,method='trf',jac=lambda q:np.array([(f(q+.25*e)-f(q-.25*e))/.5 for e in np.eye(len(fr))]).T,max_nfev=int(os.environ.get('IT',9))); q=r.x
        else: q=[]
        p={**fx,**{k:round(float(X0[k][0]+X0[k][1]*z),4) for k,z in zip(fr,q)}}; print(v,{k:p[k] for k in p}); say(v,g(q),M,N); print('          loss %.1f, %.0fs'%((f(q)**2).sum(),time.time()-t),flush=True); out[v]=p
    json.dump(out,open('/root/w/fit-%s.json'%'_'.join(sys.argv[2:]),'w'))
