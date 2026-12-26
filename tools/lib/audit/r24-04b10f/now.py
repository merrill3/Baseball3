# W2's own hitters beside part1.py: what Contact, bat speed, Swing Path and Vision cost by direction (log-odds a sd, together), and thirds by misses.   now.py REC..
from paper import *; O=read(*sys.argv[1:]); p=pmiss(O); print('swings',len(O),'missed %.2f paper %.2f'%(100*O.miss.mean(),100*p.mean()),'| true spread played %.2f (%d), paper %.2f'%(*spread(O,O.miss.values.astype(float)),spread(O,p)[0]))
h=O.groupby('id')[['con','mph','path','hl','track','brk']].agg('first'); n=O.groupby('id').size(); h=h[n>=600]; X=np.column_stack([np.log(h.con),h.mph,h.path,np.log(h.track)]); print('hitters',len(h),'sds: ln contact %.3f, mph %.2f, path %.2f, ln track %.3f'%tuple(X.std(0)),'ties',np.round(np.corrcoef(X.T),2).tolist())
Z=np.column_stack([np.log(O.con)/X[:,0].std(),O.mph/X[:,1].std(),O.path/X[:,2].std(),np.log(O.track)/X[:,3].std()])
for nm,y in (('paper',p),):
    s=slopes(O,y,Z)
    for i in range(3): print(nm,GN[i],'| missed %',' '.join('%.0f'%(100*y[(O.g==i)&(O.db==b)].mean()) for b in range(9)),*['| %s '%c+' '.join('%+.2f'%s[i,b][j] for b in range(9)) for j,c in enumerate(('contact','mph','path','vision'))])
