# Changeups and curves: is where they land the one cause? Ours re-weighted to MLB's places (half-foot cells by two-strike or not), then chases, misses, wOBA again (state.md 505c).   python3 -I chcu.py SEASONDIR ..
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
W='pitcher stand p_throws pitch_type release_speed ivb hb plate_x plate_z launch_speed swing whiff inplay events strikes arm_angle'.split()
V={'single':.9,'double':1.25,'triple':1.6,'home_run':2.,'walk':.7,'hit_by_pitch':.7,'field_error':.9,'fielders_choice':.9,'catcher_interf':.7}
def load(p):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in W,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True); d['raw']=d.pitch_type; d['pitch_type']=d.pitch_type.replace({'KC':'CU','CS':'CU'}); d=d[d.pitch_type.isin(['CH','CU'])].dropna(subset=['plate_x','plate_z']).copy()
    for c in ('swing','whiff','inplay','strikes','ivb','hb','release_speed','arm_angle','launch_speed'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d['x']=d.plate_x*np.where(d.stand=='R',1,-1); d['off']=(d.x.abs()>.83)|(d.plate_z>3.5)|(d.plate_z<1.5); d['pa']=(d.events.notna()&~d.events.isin(['','intent_walk','sac_bunt','truncated_pa']))*1.; d['w']=d.events.map(V).fillna(0.)
    d['cell']=np.floor(d.x.clip(-2.4,2.4)*2)*1000+np.floor(d.plate_z.clip(-1,5)*2)+(d.strikes==2)*.5; return d
def row(d,k):
    s=k.sum; o=d.off; b=(d.inplay==1); return [100*(k*~o).sum()/k.sum(),100*(k*o*d.swing).sum()/(k*o).sum(),100*(k*d.whiff).sum()/(k*d.swing).sum(),(k*d.w*d.pa).sum()/(k*d.pa).sum(),(k*d.w*b).sum()/(k*b).sum(),100*((d.launch_speed<60)*b*k).sum()/(k*b).sum()]
if __name__=='__main__':
    with Pool(4) as p: A=p.map(load,['/root/b3-audit/ruled/pitches-%d-*'%y for y in(2024,2025,2026)]+[a+'/pitches-*' for a in sys.argv[1:]])
    M=pd.concat(A[:3]); O=pd.concat(A[3:]); print('%-34s%7s%7s%7s%8s%8s%8s'%('','zone','chase','miss','wOBA','contact','<60mph'))
    for t in('CH','CU'):
        m,o=M[M.pitch_type==t],O[O.pitch_type==t]; one=pd.Series(1.,m.index).values; f=m.cell.value_counts(normalize=True)/o.cell.value_counts(normalize=True)
        for n,d,k in(('MLB',m,np.ones(len(m))),('ours',o,np.ones(len(o))),('ours, at MLB\'s places',o,o.cell.map(f).fillna(0).values)): print('%s %-31s%7.1f%7.1f%7.1f%8.3f%8.3f%8.1f'%((t,n)+tuple(row(d.reset_index(drop=True),pd.Series(np.asarray(k))))))
        for n,d in(('MLB',m),('ours',o)): print('  ',n,'rise %.1f side %.1f speed %.1f arm %.0f'%(d.ivb.mean(),d.hb.mean(),d.release_speed.mean(),d.arm_angle.mean()),'| corr rise with height %.2f, within a pitcher %.2f'%(d.ivb.corr(d.plate_z),(d.ivb-d.groupby('pitcher').ivb.transform('mean')).corr(d.plate_z-d.groupby('pitcher').plate_z.transform('mean'))),'| '+' '.join('%s %d%% %.1f/%.1f %.1fmph'%(r,100*len(g)/len(d),g.ivb.mean(),g.hb.mean(),g.release_speed.mean()) for r,g in d.groupby('raw')))
