# How hard fair balls are hit by how far out front they are met (fifths of a season's own, by pitch kind), middle of the plate; MLB beside ours.   python3 -I evbydepth.py NAME=DIR,DIR..
import sys,glob,numpy as np,pandas as pd
W='inplay bunt pitch_type plate_x plate_z launch_speed launch_angle bat_speed intercept_ball_minus_batter_pos_y_inches'.split(); SIGN=1; K={'FF':'fast','SI':'fast','FC':'fast','SL':'breaking','ST':'breaking','CU':'breaking','KC':'breaking','CH':'slow','FS':'slow'}
def load(ps):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=lambda c:c in W+['timing'],low_memory=False) for p in ps]); Y='intercept_ball_minus_batter_pos_y_inches'
    if 'timing' in d: d[Y]=-pd.to_numeric(d.timing,errors='coerce').astype(float)*SIGN; d=d.drop(columns='timing')   # ours: milliseconds, early first turned to 'out front'
    for c in W:
        if c!='pitch_type': d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d=d[(d.inplay==1)&(d.bunt!=1)&(d.plate_x.abs()<.6)&d.plate_z.between(1.9,3.1)].dropna(); d['k']=d.pitch_type.map(K); return d
A={'MLB':[load(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)) for y in(2024,2025,2026)]}
for x in sys.argv[1:]: n,_,f=x.partition('='); A[n]=[load(glob.glob(q+'/pitches-*')) for q in f.split(',')]
for k in('fast','breaking','slow'):
    print(k,'| deepest tenth, fifths 1 to 5, farthest tenth: exit speed mean; share 95+ %; bat speed')
    for n,L in A.items():
        R=[]
        for d in L:
            q=d[d.k==k]; y=q.intercept_ball_minus_batter_pos_y_inches; e=np.percentile(y,[0,20,40,60,80,100]); m=[y<=np.percentile(y,10)]+[(y>=a)&(y<=b) for a,b in zip(e,e[1:])]+[y>=np.percentile(y,90)]; R.append([[q.launch_speed[i].mean(),100*(q.launch_speed[i]>=95).mean(),q.bat_speed[i].mean(),y[i].median()] for i in m])
        r=np.mean(R,0); print('  %-4s'%n,' '.join('%5.1f'%v for v in r[:,0]),'|',' '.join('%3.0f'%v for v in r[:,1]),'|',' '.join('%4.1f'%v for v in r[:,2]),'| inches',' '.join('%3.0f'%v for v in r[:,3]))
