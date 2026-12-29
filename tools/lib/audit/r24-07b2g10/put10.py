# 7b2g10 part 5: the measured bat, the lag and the sliding ball together, against what no bat could reach, fair balls' direction, and the two hangs' gap.   python -I -W ignore put10.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib10 import *; from left9 import world; from model9 import take,LJ,words; from multiprocessing import Pool
FL=np.array([-6.,-3.,0.,3.,6.,9.,12.,15.]); TURN,FLAT=-8.5,5.9
def kw(f,q): 
    k={}; 
    if 'words' in f: k['lead']=words(f['words'],q)
    if 'turn' in f: k['lead']=np.full(len(q),float(f['turn'])); k['how']='up'
    if 'how' in f: k['how']=f['how']
    if 'bk' in f: k['bk']=f['bk']
    if f.get('point'): k['ad']=q.ad.values+f['point']
    if f.get('lag'): w=later(q,f['lag'],point=not f.get('climbonly')); k['aa'],k['ad'],k['ti']=w.aa.values,w.ad.values+f.get('point',0),w.h.values
    k['flat']=np.full(len(q),f.get('flat',0.)+1e-9); return k
def cant(a): q,la,f=a; return 100*(la>solve9(q,la,**kw(f,q))[2]+5).mean()
def made(a):   # the form's own balls, the tracker's errors put on, read by the form: what errors alone put out of reach
    q,f,sd=a; k=kw(f,q); r=np.random.default_rng(sd); o=solve9(q,q.la.values+r.uniform(-.5,.5,len(q)),**k); la=np.round(run9(q,o[1],**k)[0]); w=q.copy(); n=len(q); w['aa']+=r.normal(0,3.6,n); w['ad']+=r.normal(0,3.8,n); return cant((w,la,f))
def dr(a): q,f=a; return solve9(q,q.laj.values,**kw(f,q))[0]
def zero(x,y): 
    s=np.sign(y); i=np.flatnonzero(s[:-1]*s[1:]<0); return np.nan if not len(i) else x[i[-1]]+(x[i[-1]+1]-x[i[-1]])*y[i[-1]]/(y[i[-1]]-y[i[-1]+1])
if __name__=='__main__':
    LG=float(sys.argv[1]) if len(sys.argv)>1 else 0.; S=[q.sample(15000,random_state=3).reset_index(drop=True) for q in take()]; F=fair9(swings()); F=F[F.haa.abs()<12]; G=[F[F.yr==y].sample(9000,random_state=5).reset_index(drop=True) for y in Y]
    z=np.zeros(1); v,n,a=axes(np.array([13.7]),np.array([39.5])); 
    fm=[('1 square, .714',{}),('2 647\'s fitted lead, in the plane',dict(words=LJ['plane|a b c, no middle'])),('3 the measured turn (-8.5; lead -5.3)',dict(turn=TURN)),('4 the measured flatness alone (5.9)',dict(flat=FLAT)),('5 the measured bat: 3 and 4',dict(turn=TURN,flat=FLAT)),('6 5, the ball sliding (.60 rising)',dict(turn=TURN,flat=FLAT,bk='rise')),('7 5, .60',dict(turn=TURN,flat=FLAT,bk=.6)),('8 square, sliding',dict(bk='rise'))]
    if LG: fm+=[('9 6, a lag of %.1f'%LG,dict(turn=TURN,flat=FLAT,bk='rise',lag=LG))]
    def table(P,fm):
        C=P.map(cant,[(q,q.la.values,{**f,'flat':f.get('flat',0)+x}) for n,f in fm for x in (0,*FL) for q in S],chunksize=1); E=P.map(made,[(q,{**f,'flat':f.get('flat',0)+x},7) for n,f in fm for x in (0,*FL) for q in S],chunksize=1); Dd=P.map(dr,[(q,{**f,'flat':f.get('flat',0)+x}) for n,f in fm for x in FL for q in G],chunksize=1); C,E=[np.array(x).reshape(len(fm),9,3) for x in (C,E)]; B=[fit9(q,lambda p:np.full(len(q),p[0]),[8.])[1] for q in G]; mid={}
        for i,(n,f) in enumerate(fm):
            g=[Dd[(i*len(FL)+j)*3+y] for j in range(len(FL)) for y in range(3)]; o=np.zeros((3,len(FL))); m=np.zeros((3,len(FL))); r=np.zeros(3); f0=f.get('flat',0)
            for y in range(3):
                gg=[g[j*3+y] for j in range(len(FL))]; ok=np.all([abs(x-G[y].ad.values-f.get('point',0))<85 for x in gg],0); q=G[y][ok].reset_index(drop=True)
                for j,x in enumerate(gg): p,v=fit9(q,lambda p,x=x[ok]:p[0]+x,[13.]); o[y,j]=v; m[y,j]=p[0]; r[y]=np.corrcoef(tmean9(q,p[0]+x[ok],*np.exp(p[-2:])),q.off0)[0,1] if FL[j]==0 else r[y]
            j0=int(np.flatnonzero(FL==0)[0]); best=[f0+(lambda p:-p[1]/2/p[0])(np.polyfit(FL[max(0,b-2):b+3],o[y][max(0,b-2):b+3],2)) for y in range(3) for b in [int(np.clip(o[y].argmin(),1,len(FL)-2))]]; hi=[f0+zero(FL,C[i,1:,y]-E[i,1:].mean(1)) for y in range(3)]; mid[n]=m[:,j0]
            print('  %-44s out of reach %s (%.2f), errors alone %.2f | middle %s, r %s, gain on square %s | flatter than the tilt\'s own hang: high balls ask %s, direction %s, apart %.0f'%(n,T(C[i,0],'%.2f'),se3(C[i,0]),E[i,0].mean(),T(m[:,j0],'%+.1f'),T(r,'%.3f'),T(1000*(mid.setdefault('b',o[:,j0].copy())-o[:,j0]),'%+.0f'),T(hi,'%+.1f'),T(best,'%+.1f'),np.nanmean(hi)-np.mean(best)))
        return mid
    with Pool(4) as P:
        mid=table(P,fm); X=np.mean(mid[fm[4][0]])-3.8; X1=np.mean(mid[fm[0][0]]); X6=np.mean(mid[fm[5][0]])-3.8; print('--- the leftover in direction read as the TRACKER\'S POINTING being off by that much (fitted on direction, then asked of the high balls, which the fit never saw); 3.8 is what Driveline\'s own balls leave on a measured bat')
        mid2=table(P,[('10 the measured bat, pointing %+.1f'%X,dict(turn=TURN,flat=FLAT,point=X)),('11 10, the ball sliding, pointing %+.1f'%X6,dict(turn=TURN,flat=FLAT,point=X6,bk='rise')),('12 square, pointing %+.1f'%X1,dict(point=X1)),('13 10 with .60',dict(turn=TURN,flat=FLAT,point=X,bk=.6)),('14 the measured bat, half of that pointing',dict(turn=TURN,flat=FLAT,point=X/2))])
