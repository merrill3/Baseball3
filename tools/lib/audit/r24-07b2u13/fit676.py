# 7b2u13 part 2: 674's fit with the handed start in it and who goes on an ordinary jump among the aims (plan.md).   python3 -u -W ignore fit676.py ARM OUT ROWS.json KAPPA SEED ..   -> arms/lOUT.json, arms/OUT.json     ONLY=1: ARM's misses, and stop
from emu676 import *; from scipy.optimize import least_squares; from multiprocessing import get_context; from read668 import slow as slowtab
arm,out,rj,kap=sys.argv[1:5]; kap=float(kap); S=[int(x) for x in sys.argv[5:]]; l0=lev5(arm); B=json.load(open(rj)); c,t=load(DD,arm,S); t=E0.tries(DD,arm,S,l0,t); C={b:c[c.base==b].reset_index(drop=True) for b in (1,2)}; n0={1:'second',2:'third'}; new=json.loads(json.dumps(l0)); new['handed']=rates(kap); C1=C[1]; H,A=prep(C1); A.attrs['nc']=len(C1)
W2=E0.emu(C[2],l0,2)['g0']*mult(l0['when'],C[2],1); e0,wa0,w0=both(C1,H,A,l0); W0={1:w0,2:W2}; TG={1:{},2:{}}; hq=hw(H,l0.get('handed')); hn=hw(H,new['handed']); full=lambda c:~((c.b==3)&(c.s==2)&(c.outs<2)).values
for b in C:                     # a cell's goes: what was gone x MLB's rate over the played one, less those handed a start
    nf=full(C[b]); T=lambda k:B['cells'][n0[b]+'|'+k]
    for n,i,nm,f in cells(b):
        m,o=T(nm); g=f(C[b]).values&nf; x=W0[b][g].sum(); y=0.
        if b==1: k=f(H).values&full(H); x+=hq[k].sum(); y=hn[k].sum()
        if b==1 and n=='score' and i[0]==0: q=f(C[b]).sum()/((C[b].sc==i[1]).sum()); m7,o7=T('7th on, '+SC[i[1]]); m=(m-(1-q)*m7)/q; o=(o-(1-q)*o7)/q
        TG[b][nm]=max(x*m/o-y,.1*x*m/o)
TOT=sum(TG[1]['outs %d'%i] for i in range(3))+hn[full(H)].sum(); TOT+=(w0[~full(C1)].sum()+hq[~full(H)].sum())*TOT/(w0[full(C1)].sum()+hq[full(H)].sum())
pw,nc,_=played_who(arm,S)
def allrows(l,total=None): e,w,_=both(C1,H,A,l,total); r=erows(A,e,w,1); r.update(shape(e['d'],w)); r.update(who_goes(A,w,kap,nc)); return r
from emu670 import erows
BK=['band %d'%i for i in range(5)]; RK=['runner '+z for z in CUR[1:]]; MB=[x[0] for x in OM['bands']['all tries']]
MLB={1:dict(out=21.4,tenth=10.9,gain=10.9,width=OM['width'][0],far6=OM['far6'],slow=1.6,dpop=.52,hold=.94,sf=5.4,**dict(zip(BK,MB)),**{'runner '+z:x[0] for z,x in zip(CUR[1:],OM['curve'][1:])}),2:dict(out=19.1,tenth=5.0,gain=15.65)}
SCL=dict(out=.3,tenth=.4,gain=.05,width=.16,far6=.2,slow=.1,dpop=.04,hold=.03,sf=.4,**dict(zip(BK,[.41,.35,.5,1.8,1.3])),**{'runner '+z:x[1] for z,x in zip(CUR[1:],OM['curve'][1:])}); AIM={}
for b in C:
    k=t[t.base==b]; m=allrows(l0) if b==1 else erows(C[2],E0.emu(C[2],l0,2),W2,2); O=B['out'][str(b)]; coin=100*k.pout.mean(); p=dict(out=O[0]-O[1]+coin,gain=k.gain.mean()); q=played(t,b,'pout'); p.update(tenth=q['tenth'][0],dpop=q['dpop'][0])
    if b==1: s=slowtab(k.groupby(['y','r']).agg(n=('out','size'),TG=('gain','mean'),v=('v','mean')).reset_index()); p['slow']=s[0]-s[2]; p.update(shape(k.d.values,np.ones(len(k)))); z=k.groupby(['y','p']).gain.agg(['size','mean']); p['hold']=noise(z['mean'],z['size'])[0]; th=thirds(k.v.values,np.ones(len(k))); p['sf']=100*(k.pout.values[th==0].mean()-k.pout.values[th==2].mean()); p.update(pw)
    AIM[b]={x:MLB[b][x]*m[x]/p[x] if x[:4] in('band','runn') and x!='runner never' else MLB[b][x]-p[x]+m[x] for x in MLB[b]}; print(' %s on %s (tries %d): '%(n0[b],arm,len(k))+' | '.join('%s played %.2f, emulated %.2f, MLB %.2f'%(x,p[x],m[x],MLB[b][x]) for x in MLB[b]),flush=True)
if b and os.environ.get('ONLY'): sys.exit()
new['path']=87.75; P1=[('level',0,.1,-.6,.6),('after',0,.1,.03,.6),('sd',None,.1,.05,.5),('seen',None,.3,.001,.999),('run',0,.1,.5,1.3),('at',None,.3,0,1.5),('adapt',None,.2,0,1.2),('hold',None,.03,0,.3),('green',None,.2,-.2,1.),('feet',None,.3,.1,1.3)]
def setx(l,x):
    for (n,i,*_),v in zip(P1,x):
        if i is None: l[n]=float(v)
        else: l[n][i]=float(v)
    return l
getx=lambda l:[l[n] if i is None else l[n][i] for n,i,*_ in P1]
# the bands on their shape: the total is the cells'
def miss(a): x,w=a; l=setx(json.loads(json.dumps(new)),x); l['when']=w; r=allrows(l,TOT); g=sum(r[k]*n for k,n in zip(BK,nc))/sum(AIM[1][k]*n for k,n in zip(BK,nc)); return np.array([(r[k]-AIM[1][k]*(g if k in BK+RK[:4] else 1))/SCL[k] for k in AIM[1]])
if __name__=='__main__':
    lo=np.array([p[3] for p in P1]); hi=np.array([p[4] for p in P1]); xs=np.array([p[2] for p in P1])
    with get_context('fork').Pool(4) as pool:
        for it in range(int(os.environ.get('PASS',3))):
            x=np.clip(getx(new),lo+1e-6,hi-1e-6); w=new['when']; f=lambda x:miss((x,w))
            def J(x): st=.1*xs*np.where(x+.1*xs>hi,-1,1); X=[x+st*(np.arange(len(x))==i) for i in range(len(x))]; F=pool.map(miss,[(x,w)]+[(y,w) for y in X],chunksize=1); return np.array([(a-F[0])/s for a,s in zip(F[1:],st)]).T
            q=least_squares(f,x,jac=J,bounds=(lo,hi),x_scale=xs,ftol=1e-3,xtol=1e-3,max_nfev=8); setx(new,q.x)
            def h(x): new['level'][1],new['after'][1],new['run'][1]=map(float,x); r=erows(C[2],E0.emu(C[2],new,2),W2,2); return [(r[k]-AIM[2][k])/SCL[k] for k in AIM[2]]
            q2=least_squares(h,[new['level'][1],new['after'][1],new['run'][1]],bounds=([-.6,.03,.5],[.9,1.2,1.6]),x_scale=[.1,.1,.1],diff_step=.02,ftol=1e-4,xtol=1e-3,max_nfev=8); h(q2.x)
            for b in C: C[b].attrs.pop('K10',None); tables(new,C,E0.emu(C[b],new,b),TG,b)
            r=allrows(new); g=sum(r[k]*n for k,n in zip(BK,nc))/sum(AIM[1][k]*n for k,n in zip(BK,nc)); print('  bands and runners 25 to 90 below: aims x%.3f, their shape'%g); print(' pass %d, cost %.1f: %s\n     '%(it,q.cost,' '.join('%s %.4f'%(p[0],v) for p,v in zip(P1,getx(new))))+' | '.join('%s %.2f for %.2f (%+.1f)'%(k,r[k],AIM[1][k]*(g if k in BK+RK[:4] else 1),(r[k]-AIM[1][k]*(g if k in BK+RK[:4] else 1))/SCL[k]) for k in AIM[1]),flush=True)
    rd=lambda x:[rd(y) for y in x] if isinstance(x,(list,tuple,np.ndarray)) else {k:rd(y) for k,y in x.items()} if isinstance(x,dict) else round(float(x),4)
    hd=new.pop('handed'); new=rd(new); new['handed']=hd; print('jacobian at the end (rows: aims; a step of',dict(zip([p[0] for p in P1],xs)),')'); print('  '+'\n  '.join('%-13s %s'%(k,' '.join('%6.1f'%v for v in row)) for k,row in zip(AIM[1],q.jac*xs)))
    a=json.load(open(H5+'/../r24-07b2u4/arms/who.json')); a['STEAL.luck']=None; a.update({'CPU.steal.when':new['when'],'CPU.steal.green':new['green'],'STEAL.clock':True,'STEAL.run':new['run'],'STEAL.try':dict(sd=new['sd'],seen=new['seen']),'STEAL.after':new['after'],'STEAL.level':new['level'],'STEAL.path':new['path'],'STEAL.adaptAt':new['at'],'STEAL.adapt':new['adapt'],'STEAL.hold':dict(sd=new['hold']),'STEAL.lead':new['lead'],'STEAL.feet':new['feet'],'STEAL.handed':hd,'STEAL.handedFeet':{k:list(map(float,v)) for k,v in FT.items()}})
    json.dump(a,open(H5+'/arms/%s.json'%out,'w')); json.dump(new,open(H5+'/arms/l%s.json'%out,'w')); print({k:v for k,v in new.items() if k!='when'})
