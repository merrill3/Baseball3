# 7b2g10 part 5, the follow-up: the tracker's pointing off by a constant. The size picked by fair balls' direction on odd game-days with a middle free, judged on even; then asked of the high balls and of the hang. Beside it a lag in climb and pointing together, picked the same way.   python -I -W ignore off10.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from put10 import *
OG=np.array([-4.,0.,4.,8.,12.,16.,20.,24.]); TG=np.array([0.,1.5,3.,4.5,6.,7.5,9.]); FF=np.array([-9.,-6.,-3.,0.,3.,6.,9.,12.])
FM=[('square, .714',{}),('square, .30 kept',dict(bk=.3)),('square, sliding',dict(bk='rise')),('the measured bat, .714',dict(turn=TURN,flat=FLAT)),('the measured bat, .30 kept',dict(turn=TURN,flat=FLAT,bk=.3)),('the measured bat, sliding',dict(turn=TURN,flat=FLAT,bk='rise'))]
def pick(xg,v): b=int(np.clip(np.argmin(v),1,len(v)-2)); p=np.polyfit(xg[b-1:b+2],v[b-1:b+2],2); return -p[1]/2/p[0]
def one(a):   # one form, one year: direction along a grid of one word
    q,f,key,grid=a; return np.column_stack([dr((q,{**f,key:x})) for x in grid])
def judge(q,g,grid):
    ok=np.all(abs(g-q.ad.values[:,None])<110,1); q=q[ok].reset_index(drop=True); g=g[ok]; odd=(q.day%2==1).values; o,e=q[odd].reset_index(drop=True),q[~odd].reset_index(drop=True); v=np.array([fit9(o,lambda p,j=j:p[0]+g[odd][:,j],[8.])[1] for j in range(len(grid))]); x=float(np.clip(pick(grid,v),grid[0],grid[-1])); at=lambda G:np.array([np.interp(x,grid,r) for r in G]); po,_=fit9(o,lambda p:p[0]+at(g[odd]),[4.]); j0=int(np.flatnonzero(grid==0)[0]); pb,_=fit9(o,lambda p:p[0]+g[odd][:,j0],[13.]); m=po[0]+at(g[~odd]); ga=1000*(nll9(e,pb[0]+g[~odd][:,j0],*np.exp(pb[-2:])).mean()-nll9(e,m,*np.exp(po[-2:])).mean()); return x,ga,po[0],pb[0],np.corrcoef(tmean9(e,m,*np.exp(po[-2:])),e.off0)[0,1]
if __name__=='__main__':
    F=fair9(swings()); F=F[F.haa.abs()<12]; G=[F[F.yr==y].sample(9000,random_state=6).reset_index(drop=True) for y in Y]; S=[q.sample(10000,random_state=3).reset_index(drop=True) for q in take()]
    with Pool(4) as P:
        J=[(n,f,k,g) for n,f in FM for k,g in (('point',OG),('lag',TG))]; R=P.map(one,[(q,f,k,g) for n,f,k,g in J for q in G],chunksize=1); res={}
        for i,(n,f,k,g) in enumerate(J):
            r=np.array(P.starmap(judge,[(q,R[3*i+y],g) for y,q in enumerate(G)])); res[n,k]=r[:,0].mean(); print('%-28s %-34s picked %s | gain on even days %s | middle left %s (without: %s) | r %s'%(n,dict(point='pointing off by a constant',lag='a lag, climb and pointing')[k],T(r[:,0]),T(r[:,1],'%+.0f'),T(r[:,2],'%+.1f'),T(r[:,3],'%+.1f'),T(r[:,4],'%.3f')))
        print('### at the picked size: out of reach by 5 (error), errors alone; the high balls\' and direction\'s hang'); H=[(n+', '+k,{**f,k:res[n,k]}) for n,f,k,g in J if '.30' not in n]+[('square, .714, nothing moved',{}),('the measured bat, .714, nothing moved',dict(turn=TURN,flat=FLAT))]
        C=np.array(P.map(cant,[(q,q.la.values,{**f,'flat':f.get('flat',0)+x}) for n,f in H for x in FF for q in S],chunksize=2)).reshape(len(H),len(FF),3); E=np.array(P.map(made,[(q,{**f,'flat':f.get('flat',0)+x},7) for n,f in H for x in FF for q in S],chunksize=2)).reshape(len(H),len(FF),3); W=[q.sample(6000,random_state=1).reset_index(drop=True) for q in G]; DD=P.map(dr,[(q,{**f,'flat':f.get('flat',0)+x}) for n,f in H for x in FF for q in W],chunksize=2)
        for i,(n,f) in enumerate(H):
            f0=f.get('flat',0); d=[]
            for y in range(3): v=[]; g=[DD[(i*len(FF)+j)*3+y] for j in range(len(FF))]; ok=np.all([abs(x-W[y].ad.values)<110 for x in g],0); q=W[y][ok].reset_index(drop=True); v=np.array([fit9(q,lambda p,x=x[ok]:p[0]+x,[8.])[1] for x in g]); d.append(f0+pick(FF,v))
            hi=[f0+zero(FF,C[i,:,y]-E[i].mean(1)-.3) for y in range(3)]; j=3; print('  %-52s %s (%.2f), %.2f | flatter than the tilt\'s own hang: high balls %s (to within .3 of errors alone), direction %s, apart %.0f | MLB less errors at %s more: %s'%(n,T(C[i,j],'%.2f'),se3(C[i,j]),E[i,j].mean(),T(hi,'%+.1f'),T(d,'%+.1f'),np.nanmean(hi)-np.mean(d),FF.astype(int).tolist(),T((C[i]-E[i]).mean(1),'%.1f')))
