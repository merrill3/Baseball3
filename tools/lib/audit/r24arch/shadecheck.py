# Does positioning explain hits on hard grounders near an infielder's average spot? MLB 2025 by Savant's own alignment label (Gemini's idea, state.md 507b).   python3 -I shadecheck.py 'bip-*.csv'
import pandas as pd,numpy as np,glob,sys
C=['game_pk','at_bat_number','events','des','stand','launch_speed','launch_angle','hc_x','hc_y','if_fielding_alignment','on_1b','on_2b','on_3b','outs_when_up','hit_location']
d=pd.concat([pd.read_csv(f,usecols=C) for f in sorted(glob.glob(sys.argv[1]))]).drop_duplicates(['game_pk','at_bat_number']); d=d[~d.des.fillna('').str.contains('bunt')].dropna(subset=['launch_speed','launch_angle','hc_x'])
d['sp']=np.degrees(np.arctan2(d.hc_x-125.96,204.0-d.hc_y)); d['hit']=d.events.isin(['single','double','triple']); d['err']=d.events.eq('field_error'); g=d[(d.launch_angle<10)].copy()
A={'L':[38.45,19.55,-25.67,-4.71],'R':[31.84,6.24,-36.65,-18.21]}; g['far']=[min(abs(s-a) for a in A[b]) for s,b in zip(g.sp,g.stand)]; E=[0,2,4,6,8,10,60]
print('alignment share:',g.groupby('stand').if_fielding_alignment.value_counts(normalize=True).round(3).to_dict())
def row(n,x): h=x[x.launch_speed>=100]; print('%-44s'%n,' '.join('%.3f'%h[(h.far>=a)&(h.far<b)].hit.mean() for a,b in zip(E,E[1:])),' %.3f (%d) | errors near %.3f'%(h.hit.mean(),len(h),h[h.far<4].err.mean()))
print('hits on 100+ mph grounders by degrees from the nearest average spot: 0-2 2-4 4-6 6-8 8-10 10+, all'); row('all',g); st=g.if_fielding_alignment.eq('Standard'); row('standard only',g[st]); e=g.on_1b.isna()&g.on_2b.isna()&g.on_3b.isna(); row('standard, nobody on',g[st&e]); row('   right-handed',g[st&e&(g.stand=='R')]); row('   left-handed',g[st&e&(g.stand=='L')]); row('shaded',g[g.if_fielding_alignment.str.contains('hade',na=False)]); row('strategic',g[g.if_fielding_alignment.eq('Strategic')]); row('runner on first only',g[~g.on_1b.isna()&g.on_2b.isna()&g.on_3b.isna()])
# straight at the plate-side truth: the valley itself. In the cleanest group, hits by 2 degrees near the shortstop's spot against a right-handed batter
x=g[st&e&(g.stand=='R')&(g.launch_speed>=95)]; b=np.arange(-44,2,3); print('right-handed, standard, nobody on, 95+ mph, by direction:',' '.join('%d:%.2f'%(a+1.5,x[x.sp.between(a,a+3)].hit.mean()) for a in b))
if len(sys.argv)>2:
    q=np.fromfile(sys.argv[2],'<f4').reshape(-1,18); q=q[q[:,0]==0,1:]; K=np.array([0]*8+[1,2,3,4])[q[:,5].astype(int)]
    for b_,n in((0,'R'),(1,'L')):
        o=(q[:,4]>0)==bool(b_); o=o&(q[:,1]<10)&(q[:,0]>=95); y=g[st&e&(g.stand==n)&(g.launch_speed>=95)]; z=g[(g.stand==n)&(g.launch_speed>=95)]; sh=g[e&g.if_fielding_alignment.eq('Infield shade')&(g.stand==n)&(g.launch_speed>=95)]
        print(n,'95+ mph by direction (minus: left field): MLB standard with nobody on | MLB shaded, nobody on | MLB all | ours (one toss, nobody on), n of ours'); 
        for a in range(-45,45,3): f=lambda v:v[v.sp.between(a,a+3,inclusive='left')].hit.mean(); p=o&(q[:,2]>=a)&(q[:,2]<a+3); print('%4d %.2f | %.2f | %.2f | %.2f %d'%(a,f(y),f(sh),f(z),(K[p]>0).mean(),p.sum()))
    # one average line-up of the infield against the mix: the share of the near gap that standing elsewhere explains
