# High curves, ours (n11) beside MLB: what a hitter does with them by height, and other pitches at the same height (for Gemini's question; state.md 507e).   python3 -I highcurve.py SEASONDIR ..
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
W='pitch_type release_speed launch_speed launch_angle inplay bunt swing whiff contact plate_z plate_x pfx_z strikes balls bat_speed attack_angle stand p_throws'.split()
def load(p):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in W,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    for c in d.columns:
        if c not in('pitch_type','stand','p_throws'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d['pitch_type']=d.pitch_type.replace({'KC':'CU'}); return d[d.pitch_type.isin(['FF','SL','CU','CH','ST'])&(d.bunt!=1)]
with Pool(4) as p: A=p.map(load,['/root/b3-audit/ruled/pitches-%d-*'%y for y in(2025,2026)]+[a+'/pitches-*' for a in sys.argv[1:]])
D={'MLB':pd.concat(A[:2]),'ours':pd.concat(A[2:])}; H=[1.5,2,2.5,2.9,3.2,3.6,4.2]
for t in('CU','SL','CH','FF'):
    print('\n'+t); 
    for n,d in D.items():
        q=d[(d.pitch_type==t)&(d.plate_x.abs()<.9)]; print(' ',n,'mph %.1f'%q.release_speed.mean(), 'pfx_z %.2f'%q.pfx_z.mean() if 'pfx_z' in q else '')
        for a,b in zip(H,H[1:]):
            x=q[q.plate_z.between(a,b,inclusive='left')]; s=x[x.swing==1]; i=x[(x.inplay==1)].dropna(subset=['launch_angle','launch_speed']); la=i.launch_angle; k=s[s.whiff!=1]
            print('    %.1f-%.1f n %6d swing %.2f miss %.2f fouls of contact %.2f | in play %5d: launch %s | under 0 %.2f, 10-25 %.2f, 25-50 %.2f, 50+ %.3f | exit %.1f, 95+ %.2f | 2 strikes %.2f, bat %.1f attack %.1f'%(a,b,len(x),x.swing.mean(),s.whiff.mean(),1-k.inplay.mean(),len(i),'/'.join('%.0f'%v for v in np.percentile(la,[10,25,50,75,90])) if len(i)>20 else '-',(la<0).mean(),la.between(10,25).mean(),la.between(25,50,inclusive='left').mean(),(la>=50).mean(),i.launch_speed.mean(),(i.launch_speed>=95).mean(),(s.strikes==2).mean() if 'strikes' in s else np.nan,s.bat_speed.mean() if 'bat_speed' in s else np.nan,s.attack_angle.mean() if 'attack_angle' in s else np.nan))
