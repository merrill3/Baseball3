# Our balls' directions beside MLB's, with the parts.   SCR=.. python3 ours15.py ARM-SEED ..
from lib15 import *
F='sw t b s L v inn z offq u lift la ev top depth tm path n15 noise pull'.split(); TY=np.array('FF SI FC SL ST CU CH FS'.split())
def ours(names,every=False):
    o=[]
    for n in names:
        a=np.fromfile(f'{S}/pit/{n}.s15','<f4').reshape(-1,20); d=pd.DataFrame(a,columns=F); d['pull']=-d.pull; d['t']=TY[d.t.astype(int)]; d['la0']=d.la; d['la']=d.la.clip(-80,89); d['ev']=d.ev.clip(20); d['nm']=n; o.append(d)
    d=pd.concat(o,ignore_index=True); return parts(d if every else d[d.pull.abs()<=45].reset_index(drop=True))
def pitches(n):   # every pitch of a season's recorder
    return np.fromfile(f'{S}/pit/{n}.rec',np.dtype([(k,'<f4') for k in 'px z ev la sd jl'.split()]+[('p','<u4'),('bt','<u4'),('g','<u2')]+[(k,'u1') for k in 't b s L pL st fl cs ev2 inn'.split()]))
if __name__=='__main__':
    O=ours(sys.argv[1:]); M=parts(mlb([2024,2025,2026])); print('OURS',sys.argv[1:],len(O))
    print('THE PARTS, MLB then ours')
    for n,c in (('launch',['lm']),('no depth',['lm','e','el','v9','inn']),('depth',['depth','lm','e','el','v9','inn']),('depth, plain',['depth','lm','e','inn'])): show('MLB '+n,M,c); show('ours '+n,O,c)
    show('MLB depth on pitch',M,['v9','inn','z'],'depth'); show('ours depth on pitch',O,['v9','inn','z'],'depth')
    print('depth: 10th 50th 90th, MLB and ours; mean by type'); print(np.nanpercentile(M.depth,[1,10,25,50,75,90,99]).round(1),np.percentile(O.depth,[1,10,25,50,75,90,99]).round(1)); print('  '+'  '.join('%s %.1f %.1f'%(t,M.depth[M.t==t].mean(),O.depth[O.t==t].mean()) for t in TY))
    print('launch: MLB, ours; depth mean MLB, ours; degrees an inch in the band; spread left; exit speed 10 mph')
    for a,z in LB:
        m,o=M[(M.la>=a)&(M.la<z)],O[(O.la>=a)&(O.la<z)]; f,g=fit(m,['depth','inn','e']),fit(o,['depth','inn','e']); print('  %4d to %-4d %6.1f %6.1f | %5.1f %5.1f | %5.2f %5.2f | %5.1f %5.1f | %5.1f %5.1f | inn %5.1f %5.1f'%(a,z,m.pull.mean(),o.pull.mean(),m.depth.mean(),o.depth.mean(),f[0]['depth'],g[0]['depth'],f[2],g[2],f[0]['e'],g[0]['e'],f[0]['inn'],g[0]['inn']))
