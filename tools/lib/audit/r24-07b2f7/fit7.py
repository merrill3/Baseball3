# 7b2f7 (624): the legs fitted on 2024-25's ODD games only, both readings of the directions at equal weight, on the plays run again's own terms (his ball against his ball, one through counts by its chance of being charged to him). Per man: a later step, how much a foot aside costs (BALL.after's two words), seconds more on the backhand; the hot ball and no-outs near his limit as 588 and 594. Shapes of ours from tosses with no hot ball (n4, EASE).   run.py fit7.py ODD (writes the odd rows' worlds) | FIT
import sys; what=sys.argv[1]; sys.argv=['man.py','READ']; exec(open('man.py').read().split("if __name__")[0]); from scipy.optimize import minimize
if what=='ODD':
    for w in ('Kd','Kw'):
        m=rows(w); k=np.where((m.y<2026)&(m.ab//1000%2==1))[0]; np.save('/root/w/odd-%s.npy'%w,k); X=np.fromfile('/root/w/%s.f32'%w,'f4').reshape(-1,7)[k]; S=np.fromfile('/root/w/st%s.f32'%w,'f4').reshape(-1,16)[k]; X.tofile('/root/w/O%s.f32'%w[1]); S.tofile('/root/w/stO%s.f32'%w[1]); print(w,'odd rows',len(k))
    sys.exit()
G_e=np.arange(-1.4,1.8,.05); V0={5:(-.1,1.7),6:(0.,1.2),4:(0.,1.2)}; GL=4.4
def runt(d,v=27.5,a=20.): d=np.maximum(d,0); k=v*v/(2*a); return np.where(d<=k,np.sqrt(2*d/a),v/a+(d-k)/v)
def world(w):
    m=rows(w).iloc[np.load('/root/w/odd-%s.npy'%w)].reset_index(drop=True); O=np.fromfile('/root/w/t/n4-O%sz.f32'%w[1],'f4').reshape(-1,28); O=O[O[:,15]==0]; i=O[:,0].astype(int); p=m.pos.values.astype(int)[i]; j=np.arange(len(O)); e,te=O[j,20+2*(p-3)],O[j,21+2*(p-3)]; who=O[:,2]; thru=(who<0)|((who>=6)&(who<=8)); same=(who+1==p)&~thru; k=(same|thru)&(e>-8); late=(O[:,18]>0)&(O[:,1]!=7)&~thru
    sm=lambda x,v,wt:np.array([np.sum(np.exp(-.5*((x-g)/.03)**2)*wt*v)/max(1e-9,np.sum(np.exp(-.5*((x-g)/.03)**2)*wt)) for g in G_e]); cv={}
    for q in (5,6,4): z=k&(p==q); cv[q]=(np.maximum.accumulate(sm(e[z],same[z]*1.,1.)),sm(e[z],late[z]*1.,same[z]+1e-9))
    n=len(m); m['e']=np.bincount(i[k],e[k],n)/np.maximum(1e-9,np.bincount(i[k],minlength=n)); zz=np.bincount(i[same],minlength=n); m['tm']=np.where(zz>0,np.bincount(i[same],O[same,3],n)/np.maximum(zz,1),np.bincount(i[k],te[k],n)/np.maximum(1e-9,np.bincount(i[k],minlength=n))); m=m[(np.bincount(i[k],minlength=n)>0)&(m.w.values>0)].copy()
    m['MT']=1.-m.st; m['MH']=((m.hit>0)&(m.st==1))*1.; m['A']=m.own.abs(); m['bk']=np.where(m.own<0,np.minimum(1,m.A/4),0.); m['wt']=m.w/m.w.sum()*len(m); return m,cv
def parts(q,d,cv,F):   # q by name
    P=d.pos.values.astype(int); g=lambda n:np.select([P==5,P==6,P==4],[q[n+'5'],q[n+'6'],q[n+'4']]); sd=np.select([P==5,P==6,P==4],[1.7,1.2,1.2]); far=np.maximum(d.A.values-GL,0); dl=g('L')+runt(far*g('S'))-runt(far*sd)+g('B')*d.bk.values
    E=d.e.values-dl; S=np.zeros(len(d)); L=np.zeros(len(d))
    for p in (5,6,4): k=P==p; S[k]=np.interp(E[k],G_e,cv[p][0]); L[k]=np.interp(E[k],G_e,cv[p][1])
    h=np.minimum(.45,np.exp(g('H'))*np.exp(-q['fall']*(d.tm.values-1))); past=1/(1+np.exp(-g('P'))); u=np.minimum(.95,np.exp(g('K')*d.bk.values)*1/(1+np.exp(-q['E0']))*np.exp(-np.maximum(0,E-q['at'])/np.exp(q['sc'])))
    T=1-S+S*h*past; Hd=S*(1-h*past); hit=S*(h*(1-past)+(1-h)*(u+(1-u)*L)); c=np.maximum(d.c.values,.02); z=c*T+Hd; return np.clip(c*T/z,.002,.998),np.clip(hit/z,.002,.99)
def nll(q,W):
    s=0
    for d,cv in W: by,hit=parts(q,d,cv,None); rest=np.clip(1-by-hit,.002,1); s-=.5*np.sum(d.wt.values*(d.MT.values*np.log(by)+d.MH.values*np.log(hit)+(1-d.MT.values-d.MH.values)*np.log(rest)))
    return s+50*(min(0,q['fall'])**2+max(0,q['fall']-9)**2)
BASE=dict(L5=.057,L6=.034,L4=.034,S5=1.7,S6=1.2,S4=1.2,B5=.031,B6=.031,B4=.031,H5=-2.63,H6=-2.63,H4=-2.63,P5=0.,P6=0.,P4=0.,K5=1.03,K6=1.03,K4=1.03,fall=5.56,E0=-2.02,sc=-1.465,at=.052)
def run(W,free,q0=BASE,rep=2):   # free: tuples of names moved together (one number for all in the tuple)
    q=dict(q0); from numpy import array
    def f(x):
        z=dict(q)
        for v,t in zip(x,free):
            for n in t: z[n]=v
        return nll(z,W)
    x=array([np.mean([q[n] for n in t]) for t in free])
    for _ in range(rep): r=minimize(f,x,method='Powell',options=dict(xtol=1e-3,ftol=1e-7,maxiter=40)); x=r.x
    for v,t in zip(np.atleast_1d(x),free):
        for n in t: q[n]=float(v)
    return q,r.fun
A3=lambda n:tuple(n+c for c in '564'); HOT=[A3('H'),('fall',),A3('P'),('E0',),('sc',),('at',)]
FORMS={'Q0 as it is, hot refit':HOT+[A3('K')],
 'one later step a man':HOT+[A3('K'),('L5',),('L6',),('L4',),A3('B')],
 'and the backhand a man':HOT+[A3('K'),('L5',),('L6',),('L4',),('B5',),('B6','B4')],
 'and third\'s foot aside':HOT+[A3('K'),('L5',),('L6',),('L4',),('B5',),('B6','B4'),('S5',)],
 'and third\'s own hot ball':[('H5',),('H6','H4'),('fall',),('P5',),('P6','P4'),('E0',),('sc',),('at',),A3('K'),('L5',),('L6',),('L4',),('B5',),('B6','B4'),('S5',)],
 'and the middle\'s foot aside':[('H5',),('H6','H4'),('fall',),('P5',),('P6','P4'),('E0',),('sc',),('at',),A3('K'),('L5',),('L6',),('L4',),('B5',),('B6','B4'),('S5',),('S6','S4')]}
def show(q): return 'later 3B %.3f SS %.3f 2B %.3f | foot aside %.2f %.2f %.2f | backhand %.3f %.3f %.3f | hot at1 %.3f %.3f fall %.2f past %.2f %.2f | edge %.3f %.3f %.3f, no-outs x%.2f'%(q['L5'],q['L6'],q['L4'],q['S5'],q['S6'],q['S4'],q['B5'],q['B6'],q['B4'],np.exp(q['H5']),np.exp(q['H6']),q['fall'],1/(1+np.exp(-q['P5'])),1/(1+np.exp(-q['P6'])),1/(1+np.exp(-q['E0'])),np.exp(q['sc']),q['at'],np.exp(q['K5']))
def resid(q,W):
    for (d,cv),n in zip(W,('put right','as written')):
        by,_=parts(q,d,cv,None); o=[]
        for p in (5,6,4):
            r=[]
            for l,h in ((0,99),(0,5),(5,10),(10,15),(15,20),(20,99)): k=((d.pos==p)&(d.A>=l)&(d.A<h)).values; r.append(100*np.average(by[k]-d.MT.values[k],weights=d.wt.values[k]))
            o.append('%+.1f ('%r[0]+s4(r[1:],'%+.1f')+')')
        print('      %-10s third, short, second (by feet aside): %s'%(n,' | '.join(o)))
if __name__=='__main__':
    import json; from multiprocessing import Pool
    W=[world('Kd'),world('Kw')]; H4=lambda w,j:[(d[(d.ab//1000//2%2==j).values],cv) for d,cv in w]; names=list(FORMS); print('odd rows',[len(d) for d,_ in W],'misfit in full; and in each half of the odd games by the other half\'s fit (summed)')
    print('  Q0 itself: %.1f'%nll(BASE,W)); resid(BASE,W)
    def job(n): q,f=run(W,FORMS[n]); a=[run(H4(W,j),FORMS[n],q,1)[0] for j in (0,1)]; return n,q,f,sum(nll(a[j],H4(W,1-j)) for j in (0,1))
    globals()['job']=job
    with Pool(4) as Po: R=Po.map(job,names,chunksize=1)
    for n,q,f,cvd in R: print('  %-28s misfit %.1f, half by half %.1f (%d numbers) | %s'%(n,f,cvd,len(FORMS[n]),show(q))); resid(q,W)
    json.dump({n:q for n,q,_,_ in R},open('/root/w/fit7.json','w'))
