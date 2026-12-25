# Reads fly.js's balls: the mean gap, and MLB's spread split into the game's (weather, park, that day's ball) and the ball's own (spin, tracking), beside ours (state.md 506c).   python3 -I flyread.py FILES..
import pandas as pd,numpy as np,sys
d=pd.concat([pd.read_csv(f,sep='\t') for f in sys.argv[1:]]); print(len(d),'balls,',d.game.nunique(),'games')
def split(x):
    r=x.off-x.off.mean(); g=x.assign(r=r).groupby('game').r; k=g.size(); a=g.sum(); p=((a**2-x.assign(r=r**2).groupby('game').r.sum())[k>1]).sum()/(k*(k-1))[k>1].sum(); t=r.var(); return np.sign(p)*abs(p)**.5,max(t-p,0)**.5
print('%-30s %6s %6s %6s | 5th 95th | game part, own part (MLB) | ours: own part'%('launch, exit speed','n','mean','med'))
for a,b in((3,8),(8,12),(12,16),(16,20),(20,25),(25,30),(30,40)):
    for c,e in((60,85),(85,95),(95,120)):
        x=d[d.la.between(a,b,inclusive='left')&d.ev.between(c,e,inclusive='left')]
        if len(x)<400: continue
        G,O=split(x); print('%-30s %6d %+6.1f %+6.1f | %+4.0f %+4.0f | %5.1f %5.1f | %5.1f'%('%d to %d deg, %d to %d'%(a,b,c,e),len(x),x.off.mean(),x.off.median(),*np.percentile(x.off,[5,95]),G,O,x.own.mean()**.5))
print('\n85+ mph, by where it went'); 
for n,a,b in(('pull line 30+',30,46),('pull 10 to 30',10,30),('middle',-10,10),('other 10 to 30',-30,-10),('other line 30+',-46,-30)):
    print('%-16s'%n,'  '.join('%d-%d deg %+5.1f (%d)'%(c,e,x.off.mean(),len(x)) for c,e in((3,12),(12,20),(20,40)) for x in[d[(d.ev>=85)&d.pull.between(a,b)&d.la.between(c,e,inclusive='left')]]))
x=d[d.la.between(12,30)&(d.ev>=85)]; h=x.groupby('home').off.agg(['mean','size']); print('\nparks, 12 to 30 deg, 85+: spread of parks\' means %.1f; farthest: '%h['mean'].std(),' '.join('%s %+.0f'%(i,v) for i,v in h['mean'].sort_values().items()))
