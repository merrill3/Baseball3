# 7b2h3 (563): is "one size of hands" true, and does the race's clock read right? The clock (clock.py's: the share who beat the throw at each batter's speed) on our own field, where the answer is known.   python3 -W ignore race.py ARM ..
import sys,subprocess,os,numpy as np,pandas as pd; from scipy.stats import norm
H=os.path.dirname(os.path.abspath(__file__)); q=pd.read_pickle('/root/w/q.pkl'); q=q[q.y.isin((2024,2025))&(q.how==1)&q.pos.between(4,6)&(q.b==0)&(q.err==0)&(q.ev>=40)].reset_index(drop=True)
CE=[(40,60,-91,-30),(60,70,-91,-30),(70,80,-91,-30),(80,90,-91,-30),(60,70,-30,-15),(70,80,-30,-15),(80,90,-30,-15),(90,100,-91,-15)]; q=q[(q.la<=-30)|(q.la<-15)&(q.ev>=60)].reset_index(drop=True)
q[['ev','lj','q','aa','R','b','far']].assign(R=lambda x:1.-x.R).values.astype('f4').tofile('/root/w/t/race.in')
def H_(off,T1,h,s=.5,b0=.05):
    a=off-T1; y=h.astype(bool); G=np.arange(-3,3.01,.02); p=b0+(1-b0)*norm.cdf((a[:,None]+G)/s); v=-np.where(y[:,None],np.log(p),np.log1p(-p+1e-12)).sum(0); return G[v.argmin()]
print('mph, launch | arm: plays, hits of 100; the clock\'s ball + hands, the truth, the lean | our hands: catch to release (middle), and all of it past the ball (with what the throw takes over 110 ft/s)')
for n in sys.argv[1:]:
    J=[subprocess.Popen(['node',H+'/race.js','/root/w/c65-race',n,'/root/w/t/race.in','/root/w/t/race.%d'%i,str(i),'4']) for i in range(4)]; assert not any(p.wait() for p in J)
    o=np.concatenate([np.fromfile('/root/w/t/race.%d'%i,'f4').reshape(-1,9) for i in range(4)]).astype(float); o=pd.DataFrame(o,columns='i pos bat tb hit d t hands thr'.split()); o['T1']=o.groupby('bat').tb.transform('median'); j=o.i.astype(int).values; o['ev']=q.ev.values[j]; o['la']=q.la.values[j]; o=o[o.pos.between(4,6)]
    for c in CE:
        d=o[(o.ev>=c[0])&(o.ev<c[1])&(o.la>=c[2])&(o.la<c[3])]
        if len(d)<60: print('  %d-%d %d to %d: %d plays'%(*c,len(d))); continue
        e=H_(d.thr.values/110,d.T1.values,d.hit.values); tr=(d.t+d.hands).median(); print('  %-5s %3d-%3d, %3d to %3d: %5d %4.1f | %.2f %.2f %+.2f | %.2f; ball %.2f, hands by the clock %.2f'%(n,*c,len(d),100*d.hit.mean(),e,tr,e-tr,d.hands.median(),d.t.median(),e-d.t.median()))
