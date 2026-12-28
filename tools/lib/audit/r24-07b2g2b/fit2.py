# 7b2g2b 2: the price on both rulers at once, even games: speed kept by where the pitch is (18 cells of each kind) and by where it is met (inches in front, 8 bands of each kind). Runs where jam.patch is (PLACE=1: the bat's speed by place).   N=200000 PLACE=1 python3 -W ignore fit2.py NAME WORD,WORD.. [WORD=START ..]
import sys,os; HB_=os.path.dirname(os.path.abspath(__file__)); ARG_=list(sys.argv); src=open(HB_+'/../r24-07b2g2a/fit.py').read(); sys.argv=['x']; g={'__name__':'f','__file__':HB_+'/../r24-07b2g2a/fit.py'}; sys.path.insert(0,HB_+'/../r24-07b2g2a'); exec(compile(src,'fit','exec'),g); globals().update({k:v for k,v in g.items() if not k.startswith('__')})
F2=[8,18,23,28,33,38,43,48,60]; CF=lambda x:1000+CL(x.t)*10+np.digitize(x.front,F2); W2=float(os.environ.get('W2','1'))
def qs(x,c): r=x.kp.groupby(c).quantile(QQ).unstack(); r['s']=.35*(x.kp>=.8).groupby(c).mean(); return r
def rows2(x):
    x=fair(x); x=x[x.ins.between(-2,2)&x.z.between(.5,4.4)]; y=x[x.front.between(8,60)]; a,b=CI(x),CF(y); 
    if not os.environ.get('W3'): return pd.concat([qs(x,a),qs(y,b)]),pd.concat([x.kp.groupby(a).size(),y.kp.groupby(b).size()])
    c,e=2000+np.digitize(x.bat,[60,65,68,70,72,74,76,78,81]),2100+np.digitize(x.v,[76,80,83,86,89,92,94,96,98]); return pd.concat([qs(x,a),qs(y,b),qs(x,c),qs(x,e)]),pd.concat([x.kp.groupby(k).size() for k in (a,)]+[y.kp.groupby(b).size()]+[x.kp.groupby(k).size() for k in (c,e)])
lev0=lev
def lev(p):
    o=lev0(p)
    if p.get('met'): o['SWING.along.where']=1
    if p.get('turn'): o['SWING.along.swing']=[p.get('tfrom',15.),p['turn']]
    for k,w_ in (('rate','SWING.hard.rate'),('hfrom','SWING.hard.from'),('cost','SWING.barrelCost'),('slip','SWING.barrelSlip'),('pshare','SWING.plateShare')):
        if k in p: o[w_]=p[k]
    return o
g['lev']=lev
RM,nM=rows2(MF); CC=nM.index[nM>=400]; wt=nM[CC].values.astype(float); l_=CC.values<1000; wt[l_]/=wt[l_].sum(); l2=(CC.values>=1000)&(CC.values<2000); l3=CC.values>=2000; wt[l2]*=W2/wt[l2].sum(); wt[l3]*=float(os.environ.get('W3') or 0)/max(wt[l3].sum(),1); wt=np.sqrt(wt)
def res2(p,name='g'): r=rows2(bench(p,name))[0].reindex(CC).fillna(0); return ((r-RM.loc[CC]).values*wt[:,None]*100).ravel()
def parts(f): q=(f.reshape(len(CC),6)**2).sum(1); return 'where the pitch is %.2f, where it is met %.2f, bat and pitch %.2f'%(q[l_].sum(),q[l2].sum(),q[l3].sum())
ST=dict(at=.8,per=.08,foot=1.2,up=.6,sd=.6,size=.02,**{'from':1.},pow=.15,lose=.05,endat=1.,endw=.4,over=.05,top=.006,off=.06,elose=.06,turn=.1,tfrom=2.,rate=.06,hfrom=.4,cost=.0006,slip=.004,pshare=.02); LO=dict(turn=.0,rate=0,cost=-.02,pshare=.3,per=0,sd=.5,size=.005,pow=.7,lose=0,endw=.8,up=-3,off=.05,elose=.2)
if __name__=='__main__':
    nm,ks=ARG_[1],ARG_[2].split(','); p=dict(B0); p.update({k:float(v) for k,v in (z.split('=') for z in ARG_[3:])}); f=res2(p); S=(f**2).sum(); print('start %.2f'%S,parts(f),flush=True); mu=.05
    for it in range(int(os.environ.get('IT','10'))):
        J=np.column_stack([(res2({**p,k:p[k]+ST[k]*.5})-f)/.5 for k in ks]); A=J.T@J; gr=J.T@f; ok=False
        for _ in range(5):
            s=np.clip(-np.linalg.solve(A+mu*np.diag(np.diag(A))+1e-9*np.eye(len(ks)),gr),-3,3); n=dict(p); [n.__setitem__(k,float(max(LO.get(k,-99),p[k]+ST[k]*v))) for k,v in zip(ks,s)]; fn=res2(n); Sn=(fn**2).sum()
            if Sn<S: ok=True; break
            mu=mu*6+.02
        if not ok: break
        dS=S-Sn; p,f,S=n,fn,Sn; mu/=4
        if dS<.003*S: break
    json.dump(p,open(HB_+'/out/fit-%s.json'%nm,'w')); print(nm,'%.2f'%S,parts(f),{k:round(p[k],3) for k in ks},flush=True)
