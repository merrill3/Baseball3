# 7b2u15: round 2's fit, 678's with the hand's aim taken out (plan.md): feet .435, lead, path, the state table and third's tables held; Savant's chances set the level; the hand on tries .78 only.   python3 -u -W ignore fit680.py FROM OUT SEED ..   -> arms/lOUT.json, arms/OUT.json
from lib680 import *; from scipy.optimize import least_squares; from multiprocessing import get_context; from read668 import slow as slowtab
from emu670 import erows
arm,out=sys.argv[1:3]; kap=.602; S=[int(x) for x in sys.argv[3:]]; l0=lev5(arm); c,t=load(DD,arm,S); t=E0.tries(DD,arm,S,l0,t); C={b:c[c.base==b].reset_index(drop=True) for b in (1,2)}; n0={1:'second',2:'third'}
new=json.loads(json.dumps(l0)); new['handed']=rates(kap); new['feet']=.435; new['path']=87.75; C1=C[1]; H,A=prep(C1); A.attrs['nc']=len(C1); pk=pd.factorize(A.p.astype(str)+'/'+A.y.astype(str))[0]; W2=E0.emu(C[2],l0,2)['g0']*mult(l0['when'],C[2],1)
pw,nc,_=played_who(arm,S); BK=['band %d'%i for i in range(5)]; RK=['runner '+z for z in CUR[1:]]; HK=['relsd']+['rel %d'%q for q in PQ]+['holdT2']
def allrows(l):
    e,w,o=both(C1,H,A,l); r=erows(A,e,w,1); r.update(shape(e['d'],w)); r.update(who_goes(A,w,kap,nc)); r.update(hrows(e['T2'],e['d'],A.left,pk,w)); n=np.bincount(C1.left.values.astype(int)); a=np.bincount(A.left.values.astype(int),w); r['LR']=a[1]/n[1]/(a[0]/n[0]); return r
MLB={1:dict(out=21.4,tenth=10.9,gain=10.89,far6=OM['far6'],slow=1.6,dpop=.52,hold=.94,holdT2=1.12,sf=5.4,relsd=2.45,LR=.78,**{'rel %d'%q:v for q,v in zip(PQ,MREL)},**dict(zip(BK,[x[0] for x in OM['bands']['all tries']])),**{'runner '+z:x[0] for z,x in zip(CUR[1:],OM['curve'][1:])}),2:dict(out=19.1,tenth=5.0,gain=15.65)}
SCL=dict(out=.3,tenth=.4,gain=.05,far6=.2,slow=.1,dpop=.04,hold=.05,holdT2=.05,sf=.4,relsd=.05,LR=.03,**{'rel %d'%q:.15 for q in PQ},**dict(zip(BK,[.41,.29,.38,2.03,1.11])),**{'runner '+z:x[1] for z,x in zip(CUR[1:],OM['curve'][1:])}); AIM={}
lf=C1.groupby(['y','p']).left.first()
for b in C:
    k=t[t.base==b]; m=allrows(l0) if b==1 else erows(C[2],E0.emu(C[2],l0,2),W2,2); q=played(t,b,'pout'); p=dict(out=100*k.pout.mean(),gain=k.gain.mean(),tenth=q['tenth'][0],dpop=q['dpop'][0])
    if b==1:
        s=slowtab(k.groupby(['y','r']).agg(n=('out','size'),TG=('gain','mean'),v=('v','mean')).reset_index()); p['slow']=s[0]-s[2]; p.update(shape(k.d.values,np.ones(len(k)))); z=k.groupby(['y','p']).gain.agg(['size','mean']); p['hold']=noise(z['mean'],z['size'])[0]; th=thirds(k.v.values,np.ones(len(k))); p['sf']=100*(k.pout.values[th==0].mean()-k.pout.values[th==2].mean()); p.update(pw)
        h=np.array([lf.get((y,x),np.nan) for y,x in zip(k.y,k.p)]); q=~np.isnan(h); g=k[q]; h=h[q]; p.update(hrows(g.T2,g.d,h,pd.factorize(g.p.astype(str)+'/'+g.y.astype(str))[0],np.ones(len(g)))); a=np.bincount(h.astype(int)); n=np.bincount(C1.left.values.astype(int)); p['LR']=a[1]/n[1]/(a[0]/n[0])
    AIM[b]={x:MLB[b][x]*m[x]/p[x] if x[:4] in('band','runn') and x!='runner never' or x=='LR' else MLB[b][x]-p[x]+m[x] for x in MLB[b]}; print(' %s on %s (tries %d): '%(n0[b],arm,len(k))+' | '.join('%s played %.2f, emulated %.2f, MLB %.2f'%(x,p[x],m[x],MLB[b][x]) for x in MLB[b]),flush=True)
P1=[('level',0,.1,-.6,.6),('after',0,.1,.03,.6),('sd',None,.1,.03,.5),('seen',None,.3,.001,.999),('run',0,.1,.5,1.3),('at',None,.3,0,1.5),('adapt',None,.2,0,1.2),('hold',None,.03,0,.3),('green',None,.2,-.2,1.),('habit',None,.2,0,2.),('R',None,.3,.1,4.),('L',None,.3,.1,4.)]
def setx(l,x):
    for (n,i,*_),v in zip(P1,x):
        if n in 'RL': l['when']['hand'][0]['RL'.index(n)]=float(v)
        elif i is None: l[n]=float(v)
        else: l[n][i]=float(v)
    return l
getx=lambda l:[l['when']['hand'][0]['RL'.index(n)] if n in 'RL' else l[n] if i is None else l[n][i] for n,i,*_ in P1]
def miss(x): r=allrows(setx(json.loads(json.dumps(new)),x)); return np.array([(r[k]-AIM[1][k])/SCL[k] for k in AIM[1]])
if __name__=='__main__':
    lo,hi,xs=[np.array([p[i] for p in P1]) for i in (3,4,2)]; x=np.clip(getx(new),lo+1e-6,hi-1e-6)
    with get_context('fork').Pool(4) as pool:
        def J(x): st=.1*xs*np.where(x+.1*xs>hi,-1,1); F=pool.map(miss,[x]+[x+st*(np.arange(len(x))==i) for i in range(len(x))],chunksize=1); return np.array([(a-F[0])/s for a,s in zip(F[1:],st)]).T
        q=least_squares(miss,x,jac=J,bounds=(lo,hi),x_scale=xs,ftol=1e-4,xtol=1e-3,max_nfev=14); setx(new,q.x)
    def h(x): new['level'][1],new['after'][1],new['run'][1]=map(float,x); r=erows(C[2],E0.emu(C[2],new,2),W2,2); return [(r[k]-AIM[2][k])/SCL[k] for k in AIM[2]]
    q2=least_squares(h,[new['level'][1],new['after'][1],new['run'][1]],bounds=([-.6,.03,.5],[.9,1.2,1.6]),x_scale=[.1,.1,.1],diff_step=.02,ftol=1e-4,xtol=1e-3,max_nfev=8); h(q2.x)
    g=lambda l:(E0.emu(C[2],l,2)['g0']*mult(l['when'],C[2],1)).sum(); f=g(l0)/g(new); new['when']['outs'][1]=[v*f for v in new['when']['outs'][1]]   # third's total of goes kept: one factor
    r=allrows(new); print(' cost %.1f, %s; third cost %.2f, its goes x%.3f\n '%(q.cost,q.message,q2.cost,f)+' '.join('%s %.4f'%(p[0],v) for p,v in zip(P1,getx(new)))); print('\n'.join('  %-13s %7.2f for %7.2f (%+.1f scales)'%(k,r[k],AIM[1][k],(r[k]-AIM[1][k])/SCL[k]) for k in AIM[1])); print('  reads: 90th less 10th of feet to go %.2f; feet to go by hand, right %.2f, left %.2f; at release left less right %+.2f'%(r['width'],r['dR'],r['dL'],r['relhand']))
    print('jacobian (rows: aims; a step of',dict(zip([p[0] for p in P1],xs)),')'); print('  '+'\n  '.join('%-13s %s'%(k,' '.join('%6.1f'%v for v in row)) for k,row in zip(AIM[1],q.jac*xs)))
    rd=lambda x:[rd(y) for y in x] if isinstance(x,(list,tuple,np.ndarray)) else {k:rd(y) for k,y in x.items()} if isinstance(x,dict) else round(float(x),4)
    hd=new.pop('handed'); new=rd(new); new['handed']=hd
    a=json.load(open(H5+'/../r24-07b2u4/arms/who.json')); a['STEAL.luck']=None; a.update({'CPU.steal.when':new['when'],'CPU.steal.green':new['green'],'CPU.steal.habit':new['habit'],'STEAL.clock':True,'STEAL.run':new['run'],'STEAL.try':dict(sd=new['sd'],seen=new['seen']),'STEAL.after':new['after'],'STEAL.level':new['level'],'STEAL.path':new['path'],'STEAL.adaptAt':new['at'],'STEAL.adapt':new['adapt'],'STEAL.hold':dict(sd=new['hold']),'STEAL.lead':new['lead'],'STEAL.feet':new['feet'],'STEAL.handed':hd,'STEAL.handedFeet':{k:list(map(float,v)) for k,v in FT.items()}})
    json.dump(a,open(H8+'/arms/%s.json'%out,'w')); json.dump(new,open(H8+'/arms/l%s.json'%out,'w'))
