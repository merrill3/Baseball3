# Pop-ups on high curves and medium-hard contact off slow pitches, ours beside MLB (state.md 506e).   python3 -I medium.py SEASONDIR ..
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
W='pitch_type launch_speed launch_angle inplay bunt plate_z events'.split(); V={'single':.9,'double':1.25,'triple':1.6,'home_run':2.,'field_error':.9,'fielders_choice':.9}
def load(p):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in W,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    for c in W:
        if c not in('pitch_type','events'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d['pitch_type']=d.pitch_type.replace({'KC':'CU'}); d['w']=d.events.map(V).fillna(0.); return d[(d.inplay==1)&(d.bunt!=1)].dropna(subset=['launch_speed','launch_angle'])
with Pool(4) as p: A=p.map(load,['/root/b3-audit/ruled/pitches-%d-*'%y for y in(2024,2025,2026)]+[a+'/pitches-*' for a in sys.argv[1:]])
M,O=pd.concat(A[:3]),pd.concat(A[3:])
print('85-95 mph by type: wOBA, MLB | ours; launch mix under 10, 10-25, 25-40, 40+ and wOBA in each')
for t in('FF','SI','SL','ST','CU','CH','FS'):
    r=[]
    for d in(M,O):
        x=d[(d.pitch_type==t)&d.launch_speed.between(85,95)]; r.append('%.3f  '%x.w.mean()+' '.join('%2.0f%%/%.3f'%(100*x.launch_angle.between(a,b,inclusive='left').mean(),x[x.launch_angle.between(a,b,inclusive='left')].w.mean()) for a,b in((-91,10),(10,25),(25,40),(40,91))))
    print(t,' | '.join(r))
print('curves up (2.9 ft+): n, launch 10/50/90th, exit median, pop-ups by strikes unread')
for d in(M,O):
    x=d[(d.pitch_type=='CU')&(d.plate_z>2.9)]; print(len(x),np.percentile(x.launch_angle,[10,25,50,75,90]).round(),x.launch_speed.median())
for a,b in((2.5,2.9),(2.9,3.2),(3.2,3.6),(3.6,5)): print(a,b,' '.join('%5d %.1f%%'%(len(x),100*(x.launch_angle>=50).mean()) for d in(M,O) for x in[d[(d.pitch_type=='CU')&d.plate_z.between(a,b)]]))
