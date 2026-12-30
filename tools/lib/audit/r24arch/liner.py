import glob, pandas as pd
c=['events','hit_location','bb_type','game_year','launch_speed','launch_angle','home_team','description']
d=pd.concat([pd.read_csv(f,usecols=c,low_memory=False) for f in sorted(glob.glob('/root/w/bip/bip-*.csv'))])
d=d[(d.home_team!='COL')&d.launch_speed.notna()&d.launch_angle.notna()]
d=d[~d.events.fillna('').str.contains('sac_bunt')]
low=d[d.launch_angle<10]; n=len(low); print('low balls',n)
p=low[(low.hit_location==1)]
def row(q,lab):
    k=len(q); 
    if k==0: print(lab,0); return
    out=q.events.isin(['field_out','force_out','grounded_into_double_play','double_play','fielders_choice_out','sac_fly','triple_play'])
    air=out&(q.bb_type=='line_drive'); hit=q.events.isin(['single','double','triple']); err=q.events=='field_error'
    print(lab,'n',k,'of 1000 low %.2f'%(1000*k/n),'| caught as a liner of 100: %.1f'%(100*air.mean()),'| other outs %.1f'%(100*(out&~air).mean()),'| hits %.1f'%(100*hit.mean()),'| errors %.1f'%(100*err.mean()), '| bb_type line_drive share %.1f'%(100*(q.bb_type=="line_drive").mean()))
for lo,hi in [(-90,-35),(-35,-15),(-15,0),(0,5),(5,10)]:
    for a,b in [(0,70),(70,90),(90,200)]:
        q=p[(p.launch_angle>=lo)&(p.launch_angle<hi)&(p.launch_speed>=a)&(p.launch_speed<b)]
        row(q,'launch %d to %d, mph %d-%d:'%(lo,hi,a,b))
q=p[(p.launch_angle>=0)&(p.launch_speed>=70)]
for y in (2024,2025,2026): row(q[q.game_year==y],'0 to 10, 70 up, %d:'%y)
row(q,'0 to 10, 70 up, all:')
