# The same reading, ours beside MLB, by launch angle (state.md 506g).   python3 -I glance2.py SEASONDIR ..
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
W='pitch_type stand launch_speed launch_angle hc_x hc_y spray inplay bunt release_speed bat_speed attack_angle attack_direction'.split()
def load(p):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in W,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    if 'spray' not in d: d['spray']=np.degrees(np.arctan2(pd.to_numeric(d.hc_x,errors='coerce')-125.42,198.27-pd.to_numeric(d.hc_y,errors='coerce')))
    for c in W:
        if c not in('pitch_type','stand'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d['pitch_type']=d.pitch_type.replace({'KC':'CU'}); return d[(d.inplay==1)&(d.bunt!=1)].dropna(subset=['launch_speed','launch_angle','spray'])
with Pool(4) as p: A=p.map(load,['/root/b3-audit/ruled/pitches-%d-*'%y for y in(2024,2025,2026)]+[a+'/pitches-*' for a in sys.argv[1:]])
D={}
for n,x in(('MLB',pd.concat(A[:3])),('ours',pd.concat(A[3:]))):
    print(n,len(x),x[['bat_speed','attack_angle','attack_direction']].notna().mean().round(2).to_dict()); 
    x=x[(x.bat_speed>=50)].copy(); x['sq']=x.launch_speed/(1.2277*x.bat_speed+.2277*.9*x.release_speed); x['pull']=x.spray*np.where(x.stand=='R',-1,1); D[n]=x
def tab(k,b):
    print('by',k,': share of the most, median|90th, and % of balls; MLB / ours')
    for lo,hi in zip(b,b[1:]):
        o=[]
        for t in('FF','SL','CU','CH'):
            r=[]
            for n in D:
                x=D[n]; x=x[x.pitch_type==t]; y=x[x[k].between(lo,hi,inclusive='left')]; r.append('%.2f|%.2f %4.1f'%(y.sq.median(),y.sq.quantile(.9),100*len(y)/len(x)))
            o.append(t+' '+' / '.join(r))
        print('%4d to %3d'%(lo,hi),'   '.join(o))
tab('launch_angle',[-90,-50,-30,-10,5,15,25,35,50,65,90])
for n in D: D[n]['off']=D[n].launch_angle-D[n].attack_angle
if D['ours'].off.notna().mean()>.5: tab('off',[-90,-60,-45,-30,-15,0,15,30,45,60,90])
print('grounders, pull by exit speed: MLB / ours, % of grounders and degrees')
for lo,hi in((20,60),(60,75),(75,85),(85,95),(95,105),(105,125)): print(lo,hi,' / '.join('%4.1f%% %.1f'%(100*len(y)/len(x),y.pull.mean()) for x in[D[n][D[n].launch_angle<10] for n in D] for y in[x[x.launch_speed.between(lo,hi,inclusive='left')]]))
