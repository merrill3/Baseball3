# Gemini's two tests of miss against aim (gemini/slanted-misses.md's answer), MLB beside ours (true miss known: .48 a side).   python3 -I missaim.py SLANT.pkl DIR..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import pandas as pd,numpy as np,glob; from multiprocessing import Pool; import slant as Z
def go(D,name):
    D=D.copy(); ar=D.groupby(['y','pitcher']).arm_angle.transform('median') if 'arm_angle' in D and D.arm_angle.notna().any() else 38.; D['ph']=np.radians(ar+15); D['L']=D.a*np.cos(D.ph)+D.v*np.sin(D.ph); D['X']=-D.a*np.sin(D.ph)+D.v*np.cos(D.ph); q=D[D.n>=15]; o=[name+' test 1, tie and axis: same side | other side']
    for t in ('FF','SI','SL','ST','CU','CH'):
        k=[Z.ax(q[(q.t==t)&((q.stand==q.p_throws)==s)]) for s in (True,False)]; o.append('  %s %.2f %3.0f, along %.2f across %.2f | %.2f %3.0f, along %.2f across %.2f'%((t,)+tuple(x for z in k for x in (z[0],z[3],z[4],z[5]))))
    o.append(name+' test 2, spread by count, same pitchers (weights from the count at the left), groups of 6 or more; along / across, side / height')
    q=D[D.n>=6]; q=q.assign(c=q.balls.astype(int).astype(str)+'-'+q.strikes.astype(int).astype(str)); q=q[q.c.isin(['%d-%d'%(b,s) for b in range(4) for s in range(3)])]
    for t in ('FF','SI','SL','CU','CH'):
        g=q[q.t==t].assign(L2=lambda d:d.L**2,X2=lambda d:d.X**2,A2=lambda d:d.a**2,V2=lambda d:d.v**2).groupby(['y','pitcher','stand','c'])[['L2','X2','A2','V2']].agg(['mean','size']); r=[]
        W=g['L2']['size'].unstack(); V={k:g[k]['mean'].unstack() for k in ('L2','X2','A2','V2')}
        for ref in (['3-0'] if t in ('FF','SI') else [])+['2-0','0-2']:
            for c in ([ '0-0','1-1',ref] if ref!='0-2' else ['0-0','0-2']):
                m=W[ref].notna()&V['L2'][c].notna()&V['L2']['0-0'].notna()
                if m.sum()>25: w=W[ref][m]; f=lambda k:np.sqrt((V[k][c][m]*w).sum()/w.sum()); r.append('%s@%s %.2f/%.2f, %.2f/%.2f (%d)'%(c,ref,f('L2'),f('X2'),f('A2'),f('V2'),w.sum()))
        o.append('  '+t+' '+' | '.join(r))
    return '\n'.join(o)
if __name__=='__main__':
    M=pd.read_pickle(sys.argv[1]); print(go(M,'MLB'),flush=True)
    with Pool(3) as P: print(go(Z.prep(pd.concat(P.map(Z.one,[p for x in sys.argv[2:] for p in glob.glob(x+'/pitches-*')]))),'Ours'))
