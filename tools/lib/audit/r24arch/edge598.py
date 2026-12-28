import sys,glob,gzip,pandas as pd,numpy as np
D=sys.argv[1]; f0=sorted(glob.glob(D+'/pitches-*.tsv.gz'))[0]
cols=gzip.open(f0,'rt').readline().rstrip('\n').split('\t'); print('has launch_speed_angle:', 'launch_speed_angle' in cols, '| estimated cols:', [c for c in cols if 'estimated' in c or 'barrel' in c][:8])
use=['game_date','type','launch_speed','launch_angle','launch_speed_angle','bb_type','estimated_ba_using_speedangle']
d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in use,low_memory=False) for f in sorted(glob.glob(D+'/pitches-*.tsv.gz'))])
x=d[(d.type=='X')&d.launch_angle.notna()&d.launch_speed.notna()]
print('launch_angle whole numbers: %.4f of balls'%((x.launch_angle==x.launch_angle.round()).mean()))
if 'launch_speed_angle' in x:
    for lo,hi,rng in ((98.0,98.95,'26 to 30'),(99.0,99.95,'25 to 31'),(100.0,100.95,'24 to 33')):
        g=x[(x.launch_speed>=lo)&(x.launch_speed<=hi)]
        t=g.assign(b=(g.launch_speed_angle==6)).groupby('launch_angle').b.agg(['mean','size'])
        print('exit %.0f (barrel %s): share called a barrel by written launch'%(lo,rng)); print(' '.join('%d:%.2f(%d)'%(a,r['mean'],r['size']) for a,r in t.loc[21:36].iterrows()))
t=x.assign(gb=x.bb_type=='ground_ball').groupby('launch_angle').gb.agg(['mean','size']); print('share scored a ground ball by written launch:'); print(' '.join('%d:%.2f'%(a,r['mean']) for a,r in t.loc[4:16].iterrows()))
