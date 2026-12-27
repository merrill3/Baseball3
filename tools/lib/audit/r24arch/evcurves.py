# Whole curves of exit speed by launch, MLB beside today and arm e (state.md 535a).   python3 -I evcurves.py SCRATCH
import sys,glob,pandas as pd,numpy as np
S=sys.argv[1]; C=['launch_speed','launch_angle','inplay','bunt','bat_speed','attack_angle']
def rd(ps):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False) for p in ps])
    for c in d: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    return d[(d.inplay==1)&(d.bunt!=1)&d.launch_angle.notna()&d.launch_speed.notna()]
M=rd(sorted(glob.glob('/root/b3-audit/ruled/pitches-2025-*.gz'))); E=rd(glob.glob(S+'/ec/d7e-10[45]/*.gz')); T=rd(glob.glob(S+'/ec/d7n-104/*.gz'))
Z=[-90,-40,-25,-10,0,10,20,30,40,50,90]; Q=[.05,.2,.4,.6,.8,.95]
for n,d in (('MLB',M),('today',T),('e',E)):
    print(n,len(d),'have bat speed %.2f'%d.bat_speed.notna().mean() if 'bat_speed' in d else '')
    for k,g in d.groupby(pd.cut(d.launch_angle,Z),observed=False):
        r=(g.launch_speed/g.bat_speed).dropna() if 'bat_speed' in g else pd.Series(dtype=float)
        print('  %-11s %5.1f of 100 | mph %s | sd %.1f | speed over bat speed %s'%(k,100*len(g)/len(d),g.launch_speed.quantile(Q).round(0).astype(int).tolist(),g.launch_speed.std(),r.quantile(Q).round(2).tolist() if len(r) else '-'))
