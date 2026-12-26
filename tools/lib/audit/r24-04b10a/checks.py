# Checks on questions 3 and 5: MLB's zone share by year; walks' own repeat (luck); slant left after the arm angle; the least the arm and the most the aim can be.   python3 checks.py MLB.pkl OURS.pkl ARMS.tsv
import sys; from base10a import *
M,O=[pd.read_pickle(p) for p in sys.argv[1:3]]; X=pd.read_csv(sys.argv[3],sep='\t'); X['y']=X.y.astype(str)
z=lambda D:(D.plate_x.abs()<=.83)&D.z.between(1.6,3.4)
print('zone share by year',{y:round(100*z(M[M.y==y]).mean(),1) for y in sorted(M.y.unique())},'ours',round(100*z(O).mean(),1),'| height, width sd by year',{y:(round(q.z.mean(),3),round(q.plate_x.abs().mean(),3)) for y in sorted(M.y.unique()) for q in [M[M.y==y]]},'ours',round(O.z.mean(),3),round(O.plate_x.abs().mean(),3))
for n,D in (('MLB',M),('ours',O)):
    D['h']=D.groupby(['y','pitcher'],observed=True).game_pk.rank(method='dense').astype(int)%2; g=D.groupby(['y','pitcher','h'],observed=True).agg(pa=('pa','sum'),bb=('bb','sum')); w=(g.bb/g.pa).unstack(); p=g.pa.unstack().sum(axis=1); w=w[p>=150]; r=w.corr().iloc[0,1]; rel=2*r/(1+r)
    E=resid(D); q=E[E.t=='FF']; L=shape(q.ea,q.ez)[0] if n=='MLB' else 45; th=np.radians(L); q=q.assign(U=(q.ea*np.cos(th)+q.ez*np.sin(th))**2,V=(q.ez*np.cos(th)-q.ea*np.sin(th))**2,C=q.ea*q.ez,A=q.ea**2,Z=q.ez**2); s=q.groupby(['y','pitcher'],observed=True).agg(U=('U','mean'),V=('V','mean'),C=('C','mean'),A=('A','mean'),Z=('Z','mean'),k=('U','size'),arm=('arm_angle','mean')); s=s[s.k>=160].join(w.mean(axis=1).rename('w'),how='inner')
    print(n,'walk rate repeats (whole sample) %.2f, pitchers %d; four-seamers: walks with along %+.2f, across %+.2f, of which luck in walks taken out %+.2f %+.2f'%(rel,len(s),*[np.corrcoef(np.sqrt(s[c]),s.w)[0,1]/k for k in (1,np.sqrt(rel)) for c in ('U','V')]))
    if n=='MLB':
        for t in ('FF','SI','SL','CU','CH'):
            u=E[(E.t==t)&E.arm_angle.notna()]; u=u.assign(C=u.ea*u.ez,A=u.ea**2,Z=u.ez**2); f=u.groupby(['y','pitcher'],observed=True).agg(C=('C','mean'),A=('A','mean'),Z=('Z','mean'),k=('C','size'),arm=('arm_angle','mean')); f=f[f.k>=200]; ax=np.degrees(.5*np.arctan2(2*f.C,f.A-f.Z)); ax=(ax+45)%180-45; c=np.polyfit(f.arm,ax,1,w=np.sqrt(f.k)); e=ax-np.polyval(c,f.arm); h=np.hypot((f.A-f.Z)/2,f.C); lam=((f.A+f.Z)/2+h)/((f.A+f.Z)/2-h); se=np.degrees(np.sqrt(lam/(lam-1)**2/f.k)); print('  ',t,'n%d axis on arm angle: r %.2f, slope %.2f; off the line sd %.1f degrees, luck alone about %.1f (median)'%(len(f),np.corrcoef(f.arm,ax)[0,1],c[0],1.4826*np.median(np.abs(e-np.median(e))),se.median()))
R,U=resid(M),resid(O); O2=U.merge(X[['y','pitcher','sd']].assign(y=X.y.astype(str)),on=['y','pitcher']) if U.y.dtype==object else U.assign(y=U.y.astype(str)).merge(X[['y','pitcher','sd']],on=['y','pitcher'])
print('spread each way, ft: the least MLB\'s arm can be if aims have no slant; the most MLB\'s aim can be (its whole spread across); ours: arm, aim')
for t in T:
    q,o=R[R.t==t],O2[O2.t==t]; _,L,A,_=shape(q.ea,q.ez); v=(o.sd**2).mean(); print('  ',t,'%.2f  %.2f | %.2f  %.2f'%(np.sqrt((L*L-A*A)/2),A,np.sqrt(v),np.sqrt((o.ea**2+o.ez**2).mean()/2-v)))
