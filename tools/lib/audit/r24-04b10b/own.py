# How far pitchers' own places lie from the league's (type, side, count), in parts, luck out by cross products; and what they go with.   python3 own.py MLB.pkl PLACES.json [MIN a cell]
from lib10b import *; MIN=int(sys.argv[3]) if len(sys.argv)>3 else 12
def comps(M,C,nm):
    idx={(t,s,c):(C[t][0 if s else 1][0][i],C[t][0 if s else 1][1][i]) for t in T for s in (True,False) for i,c in enumerate(CS)}; q=np.array([idx[k] for k in zip(M.t,M.same,M.c)]); M=M.assign(da=M.a-q[:,0],dz=M.z-q[:,1],ca=q[:,0],cz=q[:,1],g2=GRP(M.c)); M['p']=M.y+'|'+M.pitcher.astype(str)
    g=M.groupby(['p','t','same','g2']).agg(n=('a','size'),a=('da','mean'),z=('dz','mean'),va=('da','var'),vz=('dz','var'),cc=('da',lambda x:0)).reset_index(); g=g[g.n>=MIN]; print(nm,'cells',len(g))
    def cross(on,off,c,d=None):
        "mean product of two cells of one pitcher that agree on `on` and differ on `off`"
        d=d or c; h=g.merge(g,on=['p']+on,suffixes=('','_2'))
        for o in off: h=h[h[o]!=h[o+'_2']]
        w=np.sqrt(h.n*h.n_2); return (w*h[c]*h[d+'_2']).sum()/w.sum(),len(h)
    for c in ('a','z'):
        allv=cross(['same','g2'],['t'],c)[0]; ty=cross(['t','g2'],['same'],c)[0]; ts=cross(['t','same'],['g2'],c)[0]; tot=np.average(g[c]**2-g['v'+c]/g.n,weights=g.n); r=lambda v:np.sign(v)*abs(v)**.5
        print('  %s: whole %.3f ft; all his pitches %.3f, + the type %.3f, + the side %.3f, + the count group %.3f'%('side  ' if c=='a' else 'height',r(tot),r(allv),r(ty-allv),r(ts-ty),r(tot-ts)))
        print('     by type, whole:',' '.join('%s %.2f'%(t,r(np.average(x[c]**2-x['v'+c]/x.n,weights=x.n))) for t in T for x in [g[g.t==t]]),'| by count group (even, behind, two strikes)',' '.join('%.2f'%r(np.average(x[c]**2-x['v'+c]/x.n,weights=x.n)) for k in (0,1,2) for x in [g[g.g2==k]]))
    print('  side with height, one type and side, across count groups: covariance %.4f'%cross(['t','same'],['g2'],'a','z')[0]); return M
if __name__=='__main__':
    M=armfill(fast(pd.read_pickle(sys.argv[1]))); C=json.load(open(sys.argv[2]))['at']; M=comps(M,C,'MLB')
