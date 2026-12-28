# 7b2g2a 2: the jam's price fitted with the place along the bat, on even games of 2024-25: the share of speed kept by side x height x kind (10 25 50 75 90, squared up). The bench of g8's bat; each swing its own luck.   N=150000 python3 -W ignore fit.py NAME WORD,WORD.. [WORD=START ..]   -> out/fit-NAME.json
from g3 import *; import time
YY=(2024,2025); M=real((2024,2025)); M=M[M.game_pk.values%2==0]; N=int(os.environ.get('N','150000')); d=M.sample(N,random_state=11).reset_index(drop=True); write(d); q0=m9q(); L0=q0['levers']
if os.environ.get('PLACE'): L0={**L0,'SWING.slow.place':json.load(open(ME3+'/out/place.json'))}   # the bat's speed by place too (jam.patch)
B0={'at':L0['SWING.along.at'],'per':L0['SWING.along.per'],'foot':L0['SWING.along.foot'],'up':.63,'sd':5.9263,'size':.1174,'from':37.6641,'pow':1.82,'lose':.3844,'endat':46.56,'endw':2.9868,'over':.191,'top':L0['SWING.hit.top'],'off':L0['SWING.hit.off'],'elose':L0['SWING.hit.edge.lose']}
def lev(p):
    o={'SWING.along.'+k:p[k] for k in ('at','per','foot','up','sd','lose','over')}; o['SWING.along.hand']={'size':p['size'],'from':p['from'],'pow':p['pow']}; o['SWING.along.end']=[p['endat'],p['endw']]
    for k,w_ in (('top','SWING.hit.top'),('off','SWING.hit.off'),('elose','SWING.hit.edge.lose')):
        if k in p: o[w_]=p[k]
    return o
def bench(p,name='f',seed=2000): return told(d,run({**q0,'levers':{**L0,**lev(p)},'seed':seed},name)).assign(t=d.t.values,pr=d.pr.values)
#S2
S2=[-2,-.6,-.2,.2,.5,.8,2]; H2=[.5,2.0,2.6,4.4]; CI=lambda x:(CL(x.t)*100+np.digitize(x.ins,S2)*10+np.digitize(x.z,H2)); QQ=[.1,.25,.5,.75,.9]
def rows(x): x=fair(x); x=x[x.ins.between(-2,2)&x.z.between(.5,4.4)]; g=x.kp.groupby(CI(x)); r=g.quantile(QQ).unstack(); r['s']=.35*(x.kp>=.8).groupby(CI(x)).mean(); return r,g.size()
MF=real((2024,2025)); MF=MF[MF.game_pk.values%2==0]; R0,n0=rows(MF); C0=n0.index[n0>=400]; w=np.sqrt(n0[C0].values/n0[C0].sum())
def res(p,name='f'): r=rows(bench(p,name))[0].reindex(C0).fillna(0); return ((r-R0.loc[C0]).values*w[:,None]*100).ravel()
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x!='x']; a=AR3[1:]; nm,ks=a[0],a[1].split(','); p=dict(B0); p.update({k:float(v) for k,v in (z.split('=') for z in a[2:])}); st=dict(at=.8,per=.08,foot=1.2,up=.8,sd=.6,size=.02,**{'from':1.},pow=.15,lose=.06,endat=1.,endw=.4,over=.1,top=.006,off=.06,elose=.06); lo=dict(per=0,sd=1,size=.01,pow=.7,lose=0,endw=.8,up=-3)
    t=time.time(); f=res(p); S=(f**2).sum(); print('start %.3f'%S,'%.0f s a run'%(time.time()-t),flush=True); mu=.05
    for it in range(int(os.environ.get('IT','7'))):
        J=np.column_stack([(res({**p,k:p[k]+st[k]*.5})-f)/(.5) for k in ks]); A=J.T@J; g=J.T@f; ok=False
        for _ in range(4):
            s=-np.linalg.solve(A+mu*np.diag(np.diag(A))+1e-9*np.eye(len(ks)),g); s=np.clip(s,-3,3); n=dict(p); [n.__setitem__(k,max(lo.get(k,-99),p[k]+st[k]*v)) for k,v in zip(ks,s)]; fn=res(n); Sn=(fn**2).sum()
            if Sn<S: ok=True; break
            mu=mu*6+.02
        if not ok: break
        dS=S-Sn; p,f,S=n,fn,Sn; mu/=4; print(it,'%.3f'%S,{k:round(p[k],3) for k in ks},flush=True)
        if dS<.004*S: break
    json.dump(p,open(ME3+'/out/fit-%s.json'%nm,'w')); print('left by row (10 25 50 75 90, squared up x .35), of 100',T((f.reshape(len(C0),6)*w[:,None]).sum(0),'%+.2f'),'rms %.2f'%np.sqrt(S/6),'mu %.3f'%mu)
