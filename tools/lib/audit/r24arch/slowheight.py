# Slow pitches by height for the second outside question: where thrown by strikes, how spread, and swings at high ones by drop and count (state.md 520g).   python3 -I slowheight.py DIR..
import pandas as pd,numpy as np,glob,sys
C='pitch_type plate_x plate_z swing whiff bunt strikes balls stand p_throws ivb pfx_z release_speed vaa az vz0 zone sz_top sz_bot'.split()
def load(ps):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False) for p in ps])
    for c in C:
        if c in d and c not in('pitch_type','stand','p_throws'): d[c]=pd.to_numeric(d[c],errors='coerce').astype('float32')
    d=d[(d.bunt!=1)&d.plate_z.notna()].copy(); d['t']=d.pitch_type.replace({'KC':'CU','CS':'CU'}); return d[d.t.isin(['SL','ST','CU','CH','FF'])]
M=load([p for y in (2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)]); O=load([p for x in sys.argv[1:] for p in glob.glob(x+'/pitches-*')])
for t in ('SL','ST','CU','CH','FF'):
    for n,d in (('MLB',M),('ours',O)):
        q=d[d.t==t]; z=q.plate_z; s=q[q.swing==1]; zs=(z-z.mean())/z.std()
        print(t,n,'height mean %.2f sd %.2f skew %.2f, 5 25 50 75 95 %s | swings mean %.2f | misses mean %.2f | in the dirt (<0.5) %.1f, in zone %.1f, middle third of height (2-3) %.1f'%(z.mean(),z.std(),(zs**3).mean(),z.quantile([.05,.25,.5,.75,.95]).round(1).tolist(),s.plate_z.mean(),s[s.whiff==1].plate_z.mean(),100*(z<.5).mean(),100*((z.between(1.55,3.4))&(q.plate_x.abs()<.83)).mean(),100*z.between(2,3).mean()))
        print('    by strikes 0 1 2: mean height',[round(q[q.strikes==k].plate_z.mean(),2) for k in range(3)],'sd',[round(q[q.strikes==k].plate_z.std(),2) for k in range(3)],'under 1.5 ft',[round(100*(q[q.strikes==k].plate_z<1.5).mean(),1) for k in range(3)],'| swung at when 3-3.5 ft high',[round(100*q[(q.strikes==k)&z.between(3,3.5)].swing.mean(),1) for k in range(3)],'| at 1-1.5 ft',[round(100*q[(q.strikes==k)&z.between(1,1.5)].swing.mean(),1) for k in range(3)])
