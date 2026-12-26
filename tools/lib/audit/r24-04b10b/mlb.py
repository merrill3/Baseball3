# MLB measured for 4b10b: places by type, side and count (fit 2024-25, test 2026), spreads, how pitchers' own places and distances differ, ties to miss, walks and zone share.   python3 mlb.py MLB.pkl PLACES.json
from lib10b import *; NMIN=int(os.environ.get('NMIN',600))
M=armfill(fast(pd.read_pickle(sys.argv[1]))); F=M[M.y!='2026']; C=centers(F); N=centers(M[M.y=='2026']) if (M.y=='2026').sum()>1e5 else None; WH=wholes(F); json.dump({'at':C,'whole':WH},open(sys.argv[2],'w')); print('whole spread along [else, behind, two strikes], across:',WH); n=M[M.y=='2026'].groupby(['t','same','c']).size() if N else None
if N: d=[(k,abs(C[k[0]][0 if k[1] else 1][x][CS.index(k[2])]-N[k[0]][0 if k[1] else 1][x][CS.index(k[2])]),x) for k in n[n>=300].index for x in (0,1)]; print('2026 against 2024-25: cells off by over .1 ft, side %d height %d of %d; median %.3f'%(sum(v>.1 for _,v,x in d if x==0),sum(v>.1 for _,v,x in d if x==1),len(d)//2,np.median([v for _,v,_ in d])))
R=resid(M); print('spread along, across on arm angle + 15; tie left on that axis')
for t in T: q=R[R.t==t]; u,v=uv(q); print('  %s %.3f %.3f %+.2f'%(t,np.sqrt((u*u).mean()),np.sqrt((v*v).mean()),np.corrcoef(u,v)[0,1]),end='')
print()
