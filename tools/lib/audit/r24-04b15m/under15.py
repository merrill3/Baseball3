# (506d) Of fouls with a side, how many were hit under the centre: by type and height, MLB and arms.   SCR=.. python3 under15.py ARM:FROM-TO ..   (reads SCR/ls/*.sj.json)
import os,sys,json,numpy as np; S=os.environ['SCR']; F=lambda x:np.array(x,float); H=os.path.dirname(os.path.abspath(__file__)); M={k:F(v) for k,v in json.load(open(H+'/../r24-04b9j/mlbj.json'))['swings'].items()}; D={'MLB':M}
for a in sys.argv[1:]:
    n,s=a.split(':'); x,y=map(int,s.split('-')); J=[json.load(open(f'{S}/ls/{n}-{i}.sj.json'))['swings'] for i in range(x,y+1)]; D[a]={k:sum(F(j[k]) for j in J) for k in M}
r=lambda s,ax:np.round(100*s['under'].reshape(2,8,8).sum(ax)/s['sided'].reshape(2,8,8).sum(ax),1)
for n,s in D.items():
    z=(s['sided']>60)&(M['sided']>200); g=100*(s['under'][z]/s['sided'][z]-M['under'][z]/M['sided'][z]); w=M['sided'][z]; print('%-13s all %4.1f | gap %.1f | types FF..FS'%(n,100*s['under'].sum()/s['sided'].sum(),abs(g)@w/w.sum()),r(s,(0,2)),'| heights',r(s,(0,1)))
