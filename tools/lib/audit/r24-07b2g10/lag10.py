# 7b2g10 part 3: the lag, tried on MLB's swings. The squarest balls' launch against a square hit's, their direction and all fair balls', by climb, tilt, bat speed and depth; beside Driveline's own balls on an unlagged bat.   python -I -W ignore lag10.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib10 import *
CUT=dict(climb='aa',tilt='h',bat='bat',depth='front',side='ins')
sq0=lambda q:hit(np.zeros(len(q)),**args(q))
def solveT(q,y,base,which):   # the lag at which the mean left over equals the base
    f=lambda T:(y-sq0(later(q,T))[which]).mean()-base; a,b=f(0.),f(4.); return 4*a/(a-b) if abs(a-b)>1e-6 else np.nan
if __name__=='__main__':
    D=swings(); D=D[(D.r==3)&D.la.notna()&D.ev.notna()&(D.haa.abs()<12)].reset_index(drop=True); D['rel']=D.ev/(1.23*D.bat+.2116*D.v); D['cut']=D.groupby('yr').rel.transform(lambda v:v.quantile(.95)); D['cut5']=D.groupby('yr').rel.transform(lambda v:v.quantile(.8)); print('balls in play with the bat read, by year',D.groupby('yr').size().tolist())
    D['e']=D.la-sq0(D)[0]; DB=float(sys.argv[1]) if len(sys.argv)>1 else 2.4
    for n,s in (('squarest twentieth',D.rel>=D.cut),('squarest fifth',D.rel>=D.cut5)):
        q=D[s]; print('### %s: launch less a square hit\'s: by year mean %s, middle %s; n %s; launch less climb, 10 25 50 75 90: %s'%(n,T(q.groupby('yr').e.mean(),'%+.2f'),T(q.groupby('yr').e.median(),'%+.2f'),q.groupby('yr').size().tolist(),T((q.la-q.aa).quantile([.1,.25,.5,.75,.9]))))
        print('   as a lag alone, thousandths, by year: from nothing %s ; from Driveline\'s own %+.1f (its squarest fifth on a bat with no lag) %s'%(T([solveT(g,g.la,0,0) for _,g in q.groupby('yr')],'%.2f'),DB,T([solveT(g,g.la,DB,0) for _,g in q.groupby('yr')],'%.2f')))
        for c,col in CUT.items():
            k=pd.qcut(q[col],5,labels=False); by=np.array([[q.e[(k==i)&(q.yr==y)].mean() for y in Y] for i in range(5)]); g=[q[k==i] for i in range(5)]; pr=[[(sq0(later(x,t))[0]-sq0(x)[0]).mean() for t in (1,3,5)] for x in g]
            print('   by %-6s at %s: %s (%s) | a lag of 1 3 5 would add: %s'%(c,T([x[col].mean() for x in g]),T(by.mean(1),'%+.1f'),T([se3(b) for b in by]),' ; '.join(T(z) for z in np.array(pr).T)))
    F=fair9(D.assign(land=D.land)); F['rel']=F.ev/(1.23*F.bat+.2116*F.v); F['d0']=F.off0-F.ad; q=F[F.rel>=F.cut5].copy(); print('\n### direction (hc is a person\'s mark; low balls tracked, the bend in flight taken off): ball less where the tracker points')
    from scipy.stats import norm
    for n,q in (('squarest fifth, launch -5 to 30',F[(F.rel>=F.cut5)&F.la.between(-5,30)]),('squarest twentieth, launch -5 to 30',F[(F.rel>=F.cut)&F.la.between(-5,30)]),('all fair -30 to 50',F)):
        q=q.reset_index(drop=True); m=[]; tl=[]
        for y in Y:
            z=q[q.yr==y].reset_index(drop=True); z=z.sample(min(len(z),12000),random_state=1).reset_index(drop=True); di=solve9(z,z.laj.values)[0]; p,_=fit9(z,lambda p:p[0]+di,[12.]); p2,_=fit9(z,lambda p:p[0]+z.ad.values,[8.]); p3,_=fit9(z,lambda p:p[0]+p[1]*z.ad.values,[8.,1.]); rT=[fit9(z,lambda p,d_=solve9(later(z,t),z.laj.values)[0]:p[0]+d_,[12.])[0][0] for t in (4.,8.)]; m.append((z.d0.mean(),z.d0.median(),p2[0],p3[0],p3[1],p[0])); a,b,c=p[0],rT[0],rT[1]; tl.append([np.interp(-w,[-a,-b,-c],[0,4,8]) if c<w else 8+(c-w)/((b-c)/4) for w in (0.,-4.4)])
        m=np.array(m); tl=np.array(tl); print('  %-36s n %s | mean %s middle %s | with the foul lines allowed for %s | sized %s at %s | against the square bat %s | as a lag alone, from nothing %s, from Driveline\'s -4.4 %s'%(n,q.groupby('yr').size().tolist(),*(T(m[:,i],'%+.1f') for i in (0,1,2,3)),T(m[:,4],'%.2f'),T(m[:,5],'%+.1f'),T(tl[:,0]),T(tl[:,1])))
    z=pd.concat([F[F.yr==y].sample(15000,random_state=2) for y in Y],ignore_index=True); di=solve9(z,z.laj.values)[0]; dT=[solve9(later(z,t),z.laj.values)[0]-di for t in (1.,3.,5.)]
    for c,col in CUT.items():
        k=pd.qcut(z[col],5,labels=False); o=[]
        for i in range(5):
            j=(k==i).values; o.append([])
            for y in Y: jj=j&(z.yr==y).values; w=z[jj].reset_index(drop=True); o[-1].append(fit9(w,lambda p:p[0]+di[jj],[12.])[0][0])
        o=np.array(o); print('   fair balls\' middle against the square bat, by %-6s at %s: %s (%s) | a lag of 1 3 5 would add: %s'%(c,T(z.groupby(k)[col].mean()),T(o.mean(1),'%+.1f'),T([se3(b) for b in o]),' ; '.join(T([d_[(k==i).values].mean() for i in range(5)]) for d_ in dT)))
    print('\n### at one depth: tracker\'s climb and pointing against Driveline\'s (/root/obp/d1.pkl), depth from the body\'s middle'); d=pd.read_pickle('/root/obp/d1.pkl')
    A=D[(D.yr>0)]; print('  depth 10 50 90: MLB in play %s, Driveline %s'%(T(A.front.quantile([.1,.5,.9])),T(d.front.quantile([.1,.5,.9]))))
    for lo,hi in ((12,17),(17,21),(21,25),(25,30),(30,36),(36,44)): a=A[A.front.between(lo,hi)]; b=d[d.front.between(lo,hi)]; print('  %d to %d in: MLB pointing %+.1f climb %.1f tilt %.1f (n %d) | Driveline %s (n %d)'%(lo,hi,a.ad.mean(),a.aa.mean(),a.h.mean(),len(a),T([b.ad.mean(),b.climb.mean(),b.tilt.mean()],'%+.1f') if len(b)>9 else '-',len(b)))
    for n,x,cols in (('MLB',A.assign(f=A.front/10,s=A.bat/10),('ad','aa','h')),('Driveline',d.assign(f=d.front/10,s=d.speed/10,ins=(d.py+np.where(d.side=='R',1,-1)*np.median(np.where(d.side=='R',-d.py,d.py)))/12),('ad','climb','tilt'))): X=np.column_stack([np.ones(len(x)),x.f,x.ins,x.z,x.s]); print('  %-10s slopes for 10 in in front, a foot inside, a foot up, 10 mph: pointing %s | climb %s | tilt %s'%(n,*(T(np.linalg.lstsq(X,x[c],rcond=None)[0][1:],'%+.1f') for c in cols)))
    print('  bat speed 10 50 90, touched balls: MLB %s, Driveline %s | climb %s ; %s | tilt %s ; %s'%tuple(T(v.quantile([.1,.5,.9])) for v in (A.bat,d.speed,A.aa,d.climb,A.h,d.tilt)))
