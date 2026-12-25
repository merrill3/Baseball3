# Part 1b: how far under or over the ball MLB's bats were on every ball hit, fair and foul, read back through the collision (coll.py, 2/7), beside Savant's own over / under by 2 in (data/timing). Writes SCR/m/con.pkl (hit balls with D, inches, + under).   SCR=.. python3 offs.py
import sys,os,numpy as np,pandas as pd; from multiprocessing import Pool; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from coll import hit
R=2.70; SP={'FF':19,'SI':14,'FC':8,'SL':2,'ST':-4,'CU':-17,'CH':10,'FS':7}; K=dict(ES=.00091)
G=np.radians(np.arange(-88,88.1,2.))   # the angle must be unwrapped at glancing hits, or everything over the ball reads as the farthest (r24arch/offset.py has that fault)
def back(q):   # D from launch
    L=np.stack([hit(t,q.release_speed.values*.915,q.bat_speed.values,-q.vaa.values,q.attack_angle.values,q.t.map(SP).values,**K)[0]-q.attack_angle.values for t in G],1); L=np.where((G<0)&(L>90),L-360,np.where((G>0)&(L<-90),L+360,L)); L=np.maximum.accumulate(L,1); rel=(q.launch_angle-q.attack_angle).values
    i=(L<rel[:,None]).sum(1).clip(1,len(G)-1); r=np.arange(len(q)); a,b=L[r,i-1],L[r,i]; return R*np.sin(G[i-1]+(G[1]-G[0])*np.clip((rel-a)/np.maximum(b-a,1e-6),0,1))
if __name__=='__main__':
    d=pd.read_pickle(os.environ['SCR']+'/m/sw.pkl'); c=d[(d.whiff!=1)&d.launch_angle.notna()&d.launch_speed.notna()&(d.bat_speed>50)&d.attack_angle.notna()&d.vaa.notna()].copy(); c['fair']=c.inplay==1; P=Pool(4); c['D']=np.concatenate(P.map(back,[c.iloc[i:i+50000] for i in range(0,len(c),50000)])); c.to_pickle(os.environ['SCR']+'/m/con.pkl')
    m=np.array([hit(0.,85,72,6,8,10,**K)[1]]); print('best hit 85 in, 72 bat:',m)
    print("share of fouls and of balls in play past 2 in over | under: Savant's page (2025-26) beside the collision's reading"); y=c[c.y>=2025]; dd=d[(d.y>=2025)]
    for t in SP:
        n=[pd.concat([pd.read_csv(f'{H}/../r24arch/data/timing/h-{t}-{yy}-{k}.csv',encoding='utf-8-sig') for yy in(2025,2026)]) for k in('4','2')]; h=(dd.plate_z-dd.sz_bot)/(dd.sz_top-dd.sz_bot); a=pd.concat([pd.read_csv(f'{H}/../r24arch/data/timing/h-{t}-{yy}-all.csv',encoding='utf-8-sig') for yy in(2025,2026)]).groupby('pitchzone_height_code').n_swings.sum(); hh=h[(dd.t==t)]; lo,hi=hh.quantile(a['Low']/a.sum()),hh.quantile(1-a['High']/a.sum())
        x=y[y.t==t]; hx=(x.plate_z-x.sz_bot)/(x.sz_top-x.sz_bot)
        for z,w in(('Low',hx<=lo),('Middle',(hx>lo)&(hx<=hi)),('High',hx>hi)):
            s=[]
            for q,f in zip(n,(False,True)): g=q[q.pitchzone_height_code==z]; v=x[w&(x.fair==f)].D; s.append('Savant %.2f|%.2f ours %.2f|%.2f, 1.5 in %.2f|%.2f'%(np.average(g.over_percent,weights=g.n_swings),np.average(g.under_percent,weights=g.n_swings),(v<-2).mean(),(v>2).mean(),(v<-1.5).mean(),(v>1.5).mean()))
            print(t,'%-6s'%z,'foul',s[0],' in play',s[1])
