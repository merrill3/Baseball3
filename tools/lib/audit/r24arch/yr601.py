import sys,glob,pandas as pd,numpy as np
D=sys.argv[1]; use=['game_date','type','description','launch_speed','launch_angle','bat_speed','plate_x','plate_z','stand','events']
R=[]
for f in sorted(glob.glob(D+'/pitches-*.tsv.gz')):
    d=pd.read_csv(f,sep='\t',usecols=lambda c:c in use,low_memory=False); d['yr']=d.game_date.str[:4]; R.append(d)
d=pd.concat(R)
x=d[(d.type=='X')&d.launch_speed.notna()]
print('fair balls: year, n, exit 10 25 50 75 90, 95 up of 100, homers of 100')
for y,g in x.groupby('yr'):
    q=np.percentile(g.launch_speed,[10,25,50,75,90]); print(y,len(g),' '.join('%.1f'%v for v in q),'%.1f'%(100*(g.launch_speed>=95).mean()),'%.2f'%(100*(g.events=='home_run').mean()))
# by month, 95 up
x=x.assign(mo=x.game_date.str[5:7])
print('95 up by month:'); print((100*x.assign(h=x.launch_speed>=95).pivot_table(index='mo',columns='yr',values='h',aggfunc='mean')).round(1).to_string())
s=d[d.bat_speed.notna()&d.plate_x.notna()&(d.bat_speed>50)]
s=s.assign(side=np.where(s.stand=='R',-s.plate_x,s.plate_x))  # plus = inside
s=s.assign(sb=pd.cut(s.side,[-9,-.5,.5,9],labels=['away','mid','in']),hb=pd.cut(s.plate_z,[-9,1.9,2.9,9],labels=['low','mid','high']))
print('bat speed, mean of swings over 50 mph, by height (rows) and side (cols), all years:'); print(s.pivot_table(index='hb',columns='sb',values='bat_speed',aggfunc='mean',observed=True).round(1).to_string())
print('bat speed by year, all swings / fair balls:', {y:(round(g.bat_speed.mean(),2), round(g[g.type=='X'].bat_speed.mean(),2)) for y,g in s.groupby('yr')})
