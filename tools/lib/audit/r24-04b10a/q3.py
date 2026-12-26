# Question 3: how much pitchers truly differ in slant and spread (halves by odd and even game), and the tie to walks.   python3 q3.py MLB.pkl OURS.pkl
import sys; from base10a import *
for nm,p in zip(('MLB','ours'),sys.argv[1:3]):
    R=pd.read_pickle(p); bf=R.groupby(['y','pitcher'],observed=True).agg(pa=('pa','sum'),bb=('bb','sum')); bf['w']=100*bf.bb/bf.pa; D=resid(R); D['h']=D.groupby(['y','pitcher'],observed=True).game_pk.rank(method='dense').astype(int)%2
    print(nm,': pitcher-seasons with 80+ of a type in each half; mean, true sd (luck removed), how well a half repeats; then tie to walks (true-ish: over the root of the repeat)')
    for t in T:
        q=D[D.t==t]; th=np.radians(shape(q.ea,q.ez)[0]) if nm=='MLB' else np.pi/4; q=q.assign(u=q.ea*np.cos(th)+q.ez*np.sin(th),v=-q.ea*np.sin(th)+q.ez*np.cos(th),x=q.ea*q.ez,A=q.ea**2,Z=q.ez**2); q['U']=q.u**2; q['V']=q.v**2
        g=q.groupby(['y','pitcher','h'],observed=True)[['x','A','Z','U','V']].agg('mean'); g['n']=q.groupby(['y','pitcher','h'],observed=True).size(); s=pd.DataFrame({'r':g.x/np.sqrt(g.A*g.Z),'side':np.sqrt(g.A),'height':np.sqrt(g.Z),'along':np.sqrt(g.U),'across':np.sqrt(g.V),'all':np.sqrt(g.A+g.Z),'n':g.n}).unstack(); s=s[(s.n>=80).all(axis=1)]
        if len(s)<40: continue
        w=bf.loc[s.index]; k=w.pa>=150; o=[]
        for c in ('r','side','height','along','across','all'):
            a,b=s[c][0],s[c][1]; cv=np.cov(a,b)[0,1]; rp=np.corrcoef(a,b)[0,1]; m=(a+b)/2; full=2*rp/(1+rp) if rp>0 else np.nan; tie=np.corrcoef(m[k],w.w[k])[0,1]/np.sqrt(full); o.append('%s %.2f sd %.3f rep %.2f bb %+.2f'%(c,m.mean(),np.sqrt(max(cv,0)),rp,tie))
        print(' ',t,'n%d'%len(s),' | '.join(o))
