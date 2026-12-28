# 7b2g1e: where a point misses by kind and hand pair: the place (what the timing gives) beside the direction (what the gates read), ours less MLB, 10 50 90, 200,000 swings; and the direction told by the place's miss alone (1.8 degrees an inch would be the bat's own .per; here read as the slope over the 24 cells).   MEAS=.. python3 -W ignore placepair.py POINT.. [2026]
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); d=swings(200000,Y,seed=21).reset_index(drop=True); write(d); PR=['RvR','RvL','LvL','LvR']; pr=((~d.R)*2+(~d.same.astype(bool))*1).values; i=(d.bat_speed>=50).values; Q=[.1,.5,.9]
for nm in [a for a in sys.argv[1:] if a!='2026']:
    e=told(d,run(setup(json.load(open('out/door-%s.json'%nm))),'pp')); A=np.full((2,6,4,3),np.nan); w=np.zeros((6,4))
    for k in range(6):
        for p in range(4):
            u,v=i&(e.c>0).values&(d.k==k).values&(pr==p),i&(d.c>0).values&d.ad.notna().values&(d.k==k).values&(pr==p); w[k,p]=v.sum()
            A[0,k,p]=e.front[u].quantile(Q).values-d.front[v].quantile(Q).values; A[1,k,p]=e.ad[u].quantile(Q).values-d.ad[v].quantile(Q).values
    print('##',nm,Y,'| place less MLB, in; direction less MLB, degrees; 10 50 90 (cells of 300)'); 
    for k in range(6): print('   %-10s'%KD[k],' | '.join('%s %s ; %s'%(PR[p],T(A[0,k,p],'%+4.1f'),T(A[1,k,p],'%+4.1f')) if w[k,p]>=300 else '%s  .'%PR[p] for p in range(4)))
    x,y,z=A[0,:,:,1].ravel(),A[1,:,:,1].ravel(),w.ravel(); b=np.polyfit(x,y,1,w=np.sqrt(z)); r=np.corrcoef(x*np.sqrt(z),y*np.sqrt(z))[0,1]; print('   middles over the 24 cells: %+.2f degrees an inch, r %.2f; left over for the bat %.2f of %.2f'%(b[0],r,np.sqrt(np.average((y-np.polyval(b,x))**2,weights=z)),np.sqrt(np.average(y**2,weights=z))))
    print('   pair as a whole, weighted: place',' '.join('%s %+.2f'%(PR[p],np.average(A[0,:,p,1],weights=w[:,p])) for p in range(4)),'| direction',' '.join('%s %+.2f'%(PR[p],np.average(A[1,:,p,1],weights=w[:,p])) for p in range(4)))
