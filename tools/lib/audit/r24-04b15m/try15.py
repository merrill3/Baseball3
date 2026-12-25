# One or more rules refitted with some numbers held:   SCR=.. python3 try15.py ARM-SEED[,..] FREE_LETTERS 'W=.6,Z=0' [FREE 'HELD' ..]    LOOK=1 prints the last one's tables
import fits15 as F; from fits15 import *; import look15,io,contextlib
if __name__=='__main__':
    names=sys.argv[1].split(','); a=sys.argv[2:]; J=[(f'{x} | {y}',list(x),dict(START,**{k:float(v) for k,v in (z.split('=') for z in y.split(',') if z)}) if 'Z=' not in y else dict(START,**{k:float(v) for k,v in (z.split('=') for z in y.split(',') if z)}),(45,45)) for x,y in zip(a[::2],a[1::2])]
    with Pool(4,init,(names,3)) as P: L=list(P.imap(job2,J,chunksize=1)); [show2(*r) for r in L]
    if os.environ.get('LOOK'): d=ready(names); q=L[-1][1]; P0={k:d[k].values.astype(float) for k in 'la0 path depth inn z ev u own lift v'.split()}; mu,sg=mean(P0,q,(45,45)); p=mu-d.n15.values/d.noise.values*sg; look15.hardtab(d,p); look15.inner(d,p); look15.table(d,p,True); print('past the lines %.1f %%'%(100*(np.abs(p)>45).mean()))
