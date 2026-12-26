# MLB's outfielders by position: with BALL.legs held, what first step (seconds) and top speed fit each; likelihood on every chance away from the wall
import sys; sys.path.insert(0,'tools/lib/audit/r24-04b25'); from spare import *
r=mlb(); r=r[(r.wall==0)&(r.d>=5)]; g=F.side(r); c=-np.cos(np.radians(g)); far=np.minimum(1,r.d/20); w=far*np.where(c>0,.563*np.abs(c)**3.6,.184*np.abs(c)**1.7)
tm=(r.t-.427).values; d=r.d.values-4.4; y=r.out.values
def nl(m,s,v): W=w.values if hasattr(w,"values") else w; x=(tm[m]-s-F.run(d[m],20,v)-W[m]-.045)/.09; p=np.where(x>0,1,1); q=1/(1+np.exp(-x.clip(-40,40))); z=np.maximum(0,x*.09+.045); q=np.clip(q*(1-.136*np.minimum(1,z/.3)*np.exp(-z/.42)),.004,.997); return -np.mean(np.where(y[m]==1,np.log(q),np.log(1-q)))
for p,l in((7,'LF'),(8,'CF'),(9,'RF')):
    m=(r.pos==p).values; best=min((nl(m,s,v),s,v) for s in np.arange(.4,.9,.02) for v in np.arange(26.5,30.6,.4)); one=min((nl(m,s,28.14),s) for s in np.arange(.4,.9,.01)); sp=min((nl(m,.653,v),v) for v in np.arange(26,31,.1)); print(l,m.sum(),'both free: step %.2f top %.1f (%.4f) | step alone %.2f (%.4f) | speed alone %.1f (%.4f) | today %.4f'%(best[1],best[2],best[0],one[1],one[0],sp[1],sp[0],nl(m,.653,28.14)))
print('with the league\'s own run speed at each position:',' '.join('%s %.3f'%(l,min((nl((r.pos==p).values,s,v),s) for s in np.arange(.5,.8,.005))[1]) for p,l,v in((7,'LF',28.26),(8,'CF',28.61),(9,'RF',28.35))))
for u in(2024,2025,2026): print(u,' '.join('%s %.3f'%(l,min((nl(((r.pos==p)&(r.y==u)).values,s,28.14),s) for s in np.arange(.5,.8,.005))[1]) for p,l in((7,'LF'),(8,'CF'),(9,'RF'))))
