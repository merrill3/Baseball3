# What happens to hard grounders hit at an MLB infielder: outs, errors, deflections, knocked down, through (state.md 507d; Gemini's idea). Nobody on, 2025.   python3 -I atfielder.py 'bip-*.csv' [TOSS.bip]
import pandas as pd,numpy as np,glob,sys
d=pd.concat([pd.read_csv(f,usecols=['game_pk','at_bat_number','events','des','stand','launch_speed','launch_angle','hc_x','hc_y','hit_location','on_1b','on_2b','on_3b']) for f in sorted(glob.glob(sys.argv[1]))]).drop_duplicates(['game_pk','at_bat_number']); d['des']=d.des.fillna(''); d=d[~d.des.str.contains('bunt')&(d.launch_angle<10)&d.on_1b.isna()&d.on_2b.isna()&d.on_3b.isna()].dropna(subset=['hc_x','launch_speed'])
d['sp']=np.degrees(np.arctan2(d.hc_x-126.0,205.0-d.hc_y)); T={'R':[32,11,-36.3,-18.3],'L':[37.7,19.7,-27.5,-6.3]}; d['far']=[min(abs(s-a) for a in T[b]) for s,b in zip(d.sp,d.stand)]
hit=d.events.isin(['single','double','triple']); de=d.des.str.contains('deflected'); inf=d.hit_location.isin([1,2,3,4,5,6]); e=d.events.eq('field_error')
K={'out':d.events.isin(['field_out','force_out','other_out']),'fielding error':e&d.des.str.contains('fielding error|missed catch'),'throwing error':e&d.des.str.contains('throwing error'),'hit, deflected':hit&de,'hit, stayed in the infield':hit&~de&inf,'hit, through':hit&~de&~inf}
print('deflected plays in all:',int(de.sum()),'of',len(d),'; example:',d.des[de].iloc[0][:140] if de.any() else '')
E=[0,1,2,3,4,6,8,10]
for lo,hi in((60,75),(85,95),(95,100),(100,105),(105,130)):
    m=(d.launch_speed>=lo)&(d.launch_speed<hi); print(f'\n{lo}-{hi} mph, per 100 balls; degrees from the nearest spot','  '.join(f'{a}-{b}' for a,b in zip(E,E[1:]))); 
    print('  %-28s'%'balls',' '.join('%5d'%(m&(d.far>=a)&(d.far<b)).sum() for a,b in zip(E,E[1:])))
    for n,k in K.items(): print('  %-28s'%n,' '.join('%5.1f'%(100*k[m&(d.far>=a)&(d.far<b)].mean()) for a,b in zip(E,E[1:])))
# by fielder: hits through and knocked down within 2 degrees at 100+
m=(d.launch_speed>=100)
for b in 'RL':
    for a,n in zip(T[b],('1B','2B','3B','SS')): x=m&(d.stand==b)&(abs(d.sp-a)<2); print(b,n,int(x.sum()),' '.join('%s %.1f'%(k,100*v[x].mean()) for k,v in K.items()))
if len(sys.argv)>2:
    q=np.fromfile(sys.argv[2],'<f4').reshape(-1,18); q=q[q[:,0]==0,1:]; k=q[:,5].astype(int); g=(q[:,1]<10)&(q[:,0]>=100); f=np.array([min(abs(s-a) for a in T['L' if l>0 else 'R']) for s,l in zip(q[:,2],q[:,4])]); print('ours 100+, outcome codes by degrees'); 
    for a,b in zip(E,E[1:]): v=k[g&(f>=a)&(f<b)]; print(a,b,len(v),{int(i):round(100*float((v==i).mean()),1) for i in np.unique(v)})
    # the same split at 100+ mph beside ours; ours by who picks it up (recorder's fielder, 0 to 5 = P C 1B 2B 3B SS; checked against ball.js's PO)
    print('\nhits per 100, 100+ mph: MLB (through, knocked down or deflected) | ours (through, infielder)')
    for a,b in zip(E,E[1:]):
        x=m&(d.far>=a)&(d.far<b); y=g&(f>=a)&(f<b); h=k>=8; o=q[:,6].astype(int); print(f'{a}-{b}','MLB %.1f %.1f | ours %.1f %.1f'%(100*K['hit, through'][x].mean(),100*(K['hit, deflected']|K['hit, stayed in the infield'])[x].mean(),100*(h&(o>5))[y].mean(),100*(h&(o<=5))[y].mean()),'| errors MLB %.1f'%(100*e[x].mean()))
