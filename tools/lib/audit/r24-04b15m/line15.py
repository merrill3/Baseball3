# Where doubles come from: by the ball's direction, how many balls and what they become, MLB's and ours.   SCR=.. python3 line15.py ARM FROM-TO
import sys; from lib15 import *
A=sys.argv[1]; a,b=map(int,sys.argv[2].split('-')); K=np.array([0]*8+[1,2,3,4]); m=mlb([2024,2025,2026]); m=m[m.la.notna()&m.ev.notna()&(m.pull.abs()<=48)]; ev={'single':1,'double':2,'triple':3,'home_run':4}
q=np.concatenate([np.fromfile(f'{S}/pit/{A}-{s}.bip','<f4').reshape(-1,17) for s in range(a,b+1)]); P=np.where(q[:,4]>0,q[:,2],-q[:,2])
D=[('MLB',m.ev.values,m.la.values,m.pull.clip(-45,45).values,m.events.map(ev).fillna(0).values),(A,q[:,0],q[:,1],P,K[q[:,5].astype(int)])]; B=[-46,-40,-35,-30,-20,-10,0,10,20,30,35,40,46]
for t,lo,hi in (('grounders',-91,10),('liners',10,25),('flies',25,50)):
    print(f'{t}: direction, pull side last       '+' '.join('%4d'%x for x in B[:-1]))
    for n,e,l,p,k in D:
        g=(l>=lo)&(l<hi); c=np.digitize(p,B)-1
        for w,f in (('% of balls there',lambda z:100*z.sum()/g.sum()),('mean exit speed',lambda z:e[z].mean()),('hits in 1,000',lambda z:1000*(k[z]>0).mean()),('doubles in 1,000',lambda z:1000*(k[z]==2).mean())): print('  %-6s%-24s'%(n,w),' '.join('%4.0f'%f(g&(c==i)) if 'balls' not in w else '%4.1f'%f(g&(c==i)) for i in range(12)))
