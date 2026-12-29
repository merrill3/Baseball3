# 7b2g9 part 5: inside against outside at one depth and direction (the taper), and the hang asked by early inside fair balls.   python -I -W ignore side9.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib9 import *; from speed9 import wq; from model9 import replay,leds; from multiprocessing import Pool
def cells(q):
    k=np.zeros(len(q),int)
    for c,b in (('z',[1.9,2.4,2.9]),('front',[20,26,31,36,41]),('ad',[-10,0,7,14,22]),('aa',[3,9,15]),('h',[27,31,35,39])): k=k*(len(b)+1)+np.digitize(q[c],b)
    return k*2+q.kind.isin(KN[:3]).values
CG=(.55,.7,.85,1.,1.15); LG=(0.,5.,10.,15.,20.)
def one(a): q,c,L=a; return solve9(q,q.laj.values,ti=np.clip(c*q.h.values,3,75),lead=L)[0]
def ask(q,g):   # hang asked: a middle of ours; or a lead and no middle
    o=[fit9(q,lambda p,i=i:p[0]+g[i,0],[10.])[1] for i in range(len(CG))]; o2=[]
    for i in range(len(CG)):
        def m(p,i=i): L=np.clip(p[0],0,20); j=min(int(L//5),3); w=(L-LG[j])/5; return g[i,j]*(1-w)+g[i,j+1]*w
        o2.append(fit9(q,m,[8.])[1])
    r=[]
    for v in (o,o2): p=np.polyfit(CG,v,2); r.append(np.clip(-p[1]/2/p[0],.3,1.6) if p[0]>0 else np.nan)
    return r
if __name__=='__main__':
    D=swings(); A=D[D.la.notna()&D.ev.notna()].reset_index(drop=True); k=np.unique(cells(A),return_inverse=True)[1]; A['keep']=A.ev/(1.2*A.bat+.2*A.vbp); m=int(k.max())+1; u=A.la-A.aa; sq=u.between(-8,18).values; un=(u>30).values; print('like depth, height, pointing, climb, tilt, hard or soft; inside = %s against %s. Each pair inside ; other'%('.35 ft in and more','-.05 and further out'))
    part=np.array_split(np.random.default_rng(1).permutation(len(A)),4); MM=[('MLB',A.la.values,A.keep.values)]
    with Pool(4) as P:
        for n_,kw in [('square to its travel',{})]+leds():
            la,kp=np.zeros(len(A)),A.keep.values.copy()
            for p_,(x,_,d) in zip(part,P.map(replay,[(A.iloc[p_].reset_index(drop=True),kw,5,0) for p_ in part])): la[p_]=x; kp[p_]=A.keep.values[p_][d]
            MM.append((n_,la,kp))
    for who,la_,kp_ in MM:
        A['la']=la_; A['ex']=la_-A.ceil; A['keep']=kp_; u=A.la-A.aa; sq=u.between(-8,18).values; un=(u>30).values; print(who)
        for n,lo in (('against the middle, -.35 to .05',(-.35,.05)),('against the outside, past -.35',(-9,-.35))):
            I=(A.ins>.35).values; B=A.ins.between(*lo).values; by=[]
            for y in Y:
                j=(A.yr==y).values; o=[]
                for f,v in (('o0',(A.ex>0)*100.),('o5',(A.ex>5)*100.),('near',(A.ex>-15)*100.),('o5near',(A.ex>5)*100.),('keepsq',A.keep*100),('keepun',A.keep*100),('q99',None)):
                    s=j&((A.ex>-15).values if f=='o5near' else sq if f=='keepsq' else un if f=='keepun' else True); a,b=np.bincount(k[s&I],minlength=m),np.bincount(k[s&B],minlength=m); w=np.where((a>0)&(b>0),a*b/np.maximum(a+b,1),0.); wa,wb=(w/np.maximum(a,1))[k[s&I]],(w/np.maximum(b,1))[k[s&B]]
                    if v is None: o+=[wq(A.ex.values[s&I],wa,[.99])[0],wq(A.ex.values[s&B],wb,[.99])[0]]
                    else: v=v.values; o+=[np.average(v[s&I],weights=wa),np.average(v[s&B],weights=wb)]
                by.append(o+[wa.sum()])
            by=np.array(by); d=by[:,0:14:2]-by[:,1:14:2]; p=by.mean(0); print('  %-34s over 0 %s | over 5 %s | near the ceiling or over %s | of those over 5 %s | exit speed over (1.2 bat + .2 pitch), x100: square balls %s, undercut %s | 99th less ceiling %s (weight %d a year)'%(n,*('%.1f ; %.1f'%(p[2*i],p[2*i+1]) for i in range(7)),p[14])); print('     inside less other by year: over 0 %s (%.2f), over 5 %s (%.2f), of the near %s (%.2f), square balls\' speed %s (%.2f), undercut\'s %s (%.2f)'%sum(((T(d[:,i],'%+.2f'),se3(d[:,i])) for i in (0,1,3,4,5)),()))
    if len(sys.argv)>1: sys.exit()
    F=fair9(D); F=F[F.haa.abs()<12]; G=[('all',np.ones(len(F),bool)),('early (30 in up) and inside (.25 up)',(F.front>=30)&(F.ins>.25)),('very early (34 up) and inside',(F.front>=34)&(F.ins>.25)),('early, not inside',(F.front>=30)&(F.ins<=0)),('not early, inside',(F.front<27)&(F.ins>.25)),('not early, not inside',(F.front<27)&(F.ins<=0))]; print('### hang asked, of Savant\'s, by fair balls\' direction: with a middle of ours by year (error) ; with a lead and no middle')
    from dir9 import world
    with Pool(4) as P:
        for n,s in G:
            Q_=[]; 
            for y in Y: q=F[s&(F.yr==y)]; Q_.append(q.sample(min(len(q),9000),random_state=3).reset_index(drop=True))
            w=pd.concat(Q_,ignore_index=True); W=[world(w,(0,0,0),13.),world(w,(8,0,0),0.)]; W=[x.sample(min(len(x),15000),random_state=1).reset_index(drop=True) for x in W]; R=[]
            H=[(q,P.map_async(one,[(q,c,L) for c in CG for L in LG])) for q in Q_+W]
            for q,h in H: g=np.array(h.get()).reshape(len(CG),len(LG),len(q)); kk=np.all(abs(g[1:4,:3]-q.ad.values)<85,(0,1)); R.append(ask(q[kk].reset_index(drop=True),g[:,:,kk]))
            R=np.array(R); print('  %-38s n %s: %s (%.2f) ; %s (%.2f) | made-up world, truth 1 with a middle reads %.2f, with a lead of 8 reads %.2f'%(n,T([len(q) for q in Q_],'%.0f'),T(R[:3,0],'%.2f'),se3(R[:3,0]),T(R[:3,1],'%.2f'),se3(R[:3,1]),R[3,0],R[4,1]))
