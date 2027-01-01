# part 4: how far the ball turns sideways (feet off its starting line where it lands), and the spin's drag and lift in coefficients.   python -W ignore hook.py NAME..
import sys; A=sys.argv[1:]; sys.argv=['x','none']; src=open(__file__.replace('hook.py','part3.py')).read().split("DF,SF=")[0]; exec(src,globals())
K=.0740*np.pi*(1.45/12)**2/(2*5.125/16); q0=D.ev0.between(95,105)&D.la0.between(25,35); print('K = air .0740 lb/ft3 x area (radius 1.45 in) / 2 x 5.125 oz = %.5f a foot'%K)
for n in A:
    q=dict(T0) if n=='today' else dict(T0,drag=.9424,lift=.9089,powD=.2814) if n=='steep' else json.load(open(OUT7+'fit-%s.json'%n))['x']; u=f7(wD[q0],**kn(q)); d=D[q0]; h=u.r*np.sin(np.radians(d.p-u.s0))
    print('%-9s turn, ft, landing -45 -35 -5 5 35 45:'%n,'-45/-35 %.0f | -5/5 %.0f | 35/45 %.0f'%tuple(h[(d.p>=a)&(d.p<b)].mean() for a,b in ((-45,-35),(-5,5),(35,45.1))))
    bk=d.la0-10.89+q['c']-.5169*(d.aa-9)-q['by']*u.s0; cu=q['k']*(u.s0-q['at']); g=np.sqrt(bk**2+cu**2+27.68**2); lv=np.where(bk>0,1/np.sqrt(1+.6807**2*bk**2/900),1); cd=.001524*q['drag']/K*(1+q['bdrag']*np.sqrt(bk**2+(q['m']*cu)**2)/g); cl=.002626*q['lift']/K*lv*bk/g; cs=.002626*q['lift']/K*abs(cu)/g; o=lambda x:T([x[(d.d==j)].mean() for j in range(6)],'%.3f')
    print('   no-spin Cd %.3f, all sidespin adds up to %.3f, all backspin %.3f | by side: Cd'%(.001524*q['drag']/K,.001524*q['drag']/K*q['bdrag']*q['m'],.001524*q['drag']/K*q['bdrag']),o(cd),'| Cl up',o(pd.Series(cl,index=d.index)),'| side',o(cs),'| back',T([bk[d.d==j].mean() for j in range(6)],'%4.1f'))
