# Question 1: the shape of the miss, MLB beside ours, by year, by batter's side, and its tails.   python3 q1.py MLB.pkl OURS.pkl
import sys; from base10a import *
M,O=[resid(pd.read_pickle(p)) for p in sys.argv[1:3]]
f=lambda q:'%4.0f %.2f %.2f %.2f'%shape(q.ea,q.ez) if len(q)>500 else '   -'
def tails(q):
    g=q.groupby(['y','pitcher'],observed=True); q=q[g.ea.transform('size')>=100]; th=np.radians(shape(q.ea,q.ez)[0]); u=q.ea*np.cos(th)+q.ez*np.sin(th); v=-q.ea*np.sin(th)+q.ez*np.cos(th); K=[q.y,q.pitcher]; o=[]
    for w in (u,v): r=w/np.sqrt((w*w).groupby(K,observed=True).transform('mean')); o+=[100*(r.abs()>2).mean(),100*(r.abs()>3).mean()]
    s=u/np.sqrt((u*u).groupby(K,observed=True).transform('mean')); return '%.1f %.2f | %.1f %.2f | up %.1f down %.1f'%(*o,100*(s>2).mean(),100*(s<-2).mean())
print('angle, spread along, across, r'); 
for t in T:
    m,o=M[M.t==t],O[O.t==t]; print(t,'MLB',f(m),'n%d'%len(m),'| ours',f(o),'n%d'%len(o)); print('    years',' / '.join(f(m[m.y==y]) for y in sorted(M.y.unique())),'|| same, other side: MLB',f(m[m.same]),'/',f(m[~m.same]),' ours',f(o[o.same]),'/',f(o[~o.same]))
    print('    past 2, 3 spreads %, along | across | past 2 each way along:  MLB',tails(m),'  ours',tails(o) if len(o)>500 else '-')
