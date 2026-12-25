# Where our fair balls leave at the wrong angles: launch shares, exit speed and direction by how far out front they are met (fifths, by pitch kind), whole plate; MLB beside ours (swing's time for depth).   python3 -I laevdepth.py NAME=DIR,DIR..
import sys,glob,numpy as np,pandas as pd
Y='intercept_ball_minus_batter_pos_y_inches'; W=['inplay','bunt','stand','pitch_type','plate_x','plate_z','launch_speed','launch_angle','hc_x','hc_y','miss_distance',Y]; K={'FF':'fast','SI':'fast','FC':'fast','SL':'breaking','ST':'breaking','CU':'breaking','KC':'breaking','CH':'slow','FS':'slow'}
def load(ps):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=lambda c:c in W+['timing','spray'],low_memory=False) for p in ps])
    for c in d.columns:
        if c not in('pitch_type','stand'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    if 'timing' in d: d[Y]=-d.timing; r=d.spray
    else: r=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y))
    d['pull']=np.where(d.stand=='L',r,-r); d=d[(d.inplay==1)&(d.bunt!=1)].dropna(subset=['launch_speed','launch_angle',Y]); d['k']=d.pitch_type.map(K); return d
A={'MLB':load(sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*')))}
for x in sys.argv[1:]: n,_,f=x.partition('='); A[n]=pd.concat([load(glob.glob(q+'/pitches-*')) for q in f.split(',')])
E=[-91,-10,0,10,20,30,40,50,91]; sh=lambda v:' '.join('%4.1f'%t for t in 100*np.histogram(v,E)[0]/len(v))
print('launch shares, %: under -10, to 0, 10, 20, 30, 40, 50, up')
for n,d in A.items(): print('%-4s all     '%n,sh(d.launch_angle),'|',' | '.join('%s %s'%(k,sh(d.launch_angle[d.k==k])) for k in('fast','breaking','slow')))
for k in('fast','breaking','slow'):
    for n,d in A.items():
        q=d[d.k==k]; e=np.percentile(q[Y],[0,20,40,60,80,90,100])
        for i,(a,b) in enumerate(zip(e,e[1:])): g=q[(q[Y]>=a)&(q[Y]<=b)]; s=g.launch_speed; print('%-8s %-4s %s | launch %s | median %3.0f | exit speed 10 50 90: %s | at 10 to 30 deg: %3.0f | pulled past 15: %2.0f %%'%(k,n,'fifth '+str(i+1) if i<4 else ('tenth 9' if i==4 else 'tenth 10'),sh(g.launch_angle),g.launch_angle.median(),' '.join('%3.0f'%t for t in np.percentile(s,[10,50,90])),s[g.launch_angle.between(10,30)].median(),100*(g.pull>15).mean()))
