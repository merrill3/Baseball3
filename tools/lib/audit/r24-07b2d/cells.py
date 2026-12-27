# Why do our season's rates on MLB's balls (hrdir.py: 4.62) give more than those balls flown (4.50)? The same reading with narrower cells.   python3 cells.py OURS.fly ..
from lib7d import *; from fork import reps
o=ours(*sys.argv[1:]); o=o[o.foul==0]; NO=len(o); o=o[o.la.between(12,62)&(o.ev>=80)].reset_index(drop=True); o['h']=(o.hit==4)*1.
G=dict(hrdir=(3,2,[-91,-30,-15,0,15,30,91]),dir_only=(3,2,[-91,-40,-35,-30,-22.5,-15,-7.5,0,7.5,15,22.5,30,35,40,91]),narrow=(2,1.5,[-91,-40,-35,-30,-22.5,-15,-7.5,0,7.5,15,22.5,30,35,40,91]))
for y in ((2024,2025,2026),(2024,2025),(2026,)):
    m,N=mlb(y); m=aim(m); m['h']=np.mean([(x.clear>=0).values for x in reps(m)],0); s=[]
    for n,(a,b,D) in G.items():
        c=lambda d:[np.floor((d.la-1)/a),np.floor(d.ev/b),pd.cut(d.p,D,labels=False)]; r=o.groupby(c(o)).h.mean(); k=m.groupby(c(m)); z=k.size().to_frame('n').assign(hr=k.hr.sum(),h=k.h.sum()).join(r.rename('r')); z=z[z.r.notna()]; s.append('%s %.2f'%(n,(z.r*z.n).sum()/N*100)); 
        if n=='hrdir': u=((z.r*z.n)-z.h).groupby(level=2).sum()/N*100
    print(y,'MLB %.2f, flown %.2f |'%(m.hr.sum()/N*100,m.h.sum()/N*100),', '.join(s),'| rates less flown by direction',u.round(3).tolist())
# where inside the outer opposite cell do ours sit?
q=o[(o.ev>=98)&o.la.between(20,40)&(o.p<-30)]; m,N=mlb((2024,2025,2026)); w=m[(m.ev>=98)&m.la.between(20,40)&(m.p<-30)]; B=[-91,-45,-42,-39,-36,-33,-30]; print('opposite past 30, share at -45 -42 -39 -36 -33 -30: ours',(np.histogram(q.p,B)[0]/len(q)*100).round(0),'MLB',(np.histogram(w.p,B)[0]/len(w)*100).round(0)); B=[98,100,102,104,106,120]; print('   speed 98 100 102 104 106: ours',(np.histogram(q.ev,B)[0]/len(q)*100).round(0),'MLB',(np.histogram(w.ev,B)[0]/len(w)*100).round(0))
