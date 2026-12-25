# Where infielders really stand: hard liners they catch, against Savant's tracked spots (state.md 507b). Standard alignment, nobody on.   python3 -I liners.py 'bip-*.csv'
import pandas as pd,numpy as np,glob,sys
d=pd.concat([pd.read_csv(f,usecols=['game_pk','at_bat_number','events','des','stand','launch_speed','launch_angle','hc_x','hc_y','hit_location','if_fielding_alignment','on_1b','on_2b','on_3b']) for f in glob.glob(sys.argv[1])]).drop_duplicates(['game_pk','at_bat_number']).dropna(subset=['hc_x','launch_speed','launch_angle'])
d['sp']=np.degrees(np.arctan2(d.hc_x-125.96,204.0-d.hc_y)); d['ft']=np.hypot(d.hc_x-125.96,204-d.hc_y)*2.391; e=d.on_1b.isna()&d.on_2b.isna()&d.on_3b.isna()&d.if_fielding_alignment.eq('Standard')
T={'R':{3:29.7,4:6.7,6:-18.3,5:-36.5},'L':{3:37.7,4:19.0,6:-6.1,5:-27.2}}; rng=np.random.default_rng(1)
for b in 'RL':
    al=d[e&(d.stand==b)&d.launch_angle.between(2,18)&(d.launch_speed>=90)]; q=al[al.events.eq('field_out')&al.des.str.contains('lines out')]
    for l,n in((3,'1B'),(4,'2B'),(6,'SS'),(5,'3B')):
        z=q[q.hit_location==l]; m=[np.median(rng.choice(z.sp,len(z))) for _ in range(400)]
        # share caught by direction does not depend on how many balls go there
        w=np.arange(-50,51,2.5); c=np.histogram(z.sp,w)[0]/np.maximum(np.histogram(al.sp,w)[0],15); mid=(w[:-1]+1.25); print(b,n,'caught',len(z),'median %.1f +- %.1f'%(z.sp.median(),np.std(m)),'by share caught %.1f'%((c*mid).sum()/c.sum()),'tracked',T[b][l],'feet %.0f'%z.ft.median())
