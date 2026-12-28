# 558's correction of rise558.py, checked by the architect: the same fit (second-order place, a level for each cell, the rise in ten steps) with each hitter held
# (every column taken around the hitter's own mean). The files stay outside the repository.
import glob,pandas as pd,numpy as np
c=['game_date','pitch_type','stand','p_throws','description','vy0','ay','az','attack_direction','intercept_ball_minus_batter_pos_y_inches','intercept_ball_minus_batter_pos_x_inches','plate_z','release_speed','batter']
m=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz'))]).reset_index(drop=True); m['yr']=pd.to_datetime(m.game_date).dt.year
m=m.rename(columns={'intercept_ball_minus_batter_pos_y_inches':'y','intercept_ball_minus_batter_pos_x_inches':'ix','attack_direction':'dir'})
for k in ('vy0','ay','az','dir','y','ix','plate_z','release_speed'): m[k]=pd.to_numeric(m[k],errors='coerce').astype(float)
m['dir']=-m.dir; K={'FF':'FF','SI':'SI','FC':'FC','SL':'SL','ST':'SL','SV':'SL','CU':'CU','KC':'CU','CH':'CH','FS':'CH'}; m['k']=m.pitch_type.map(K)
t=(-m.vy0-np.sqrt(m.vy0**2-2*m.ay*(50-17/12)))/m.ay; m['rise']=(m.az+32.174)*.5*t*t*12
m=m[m.description.isin(['foul','hit_into_play','foul_tip'])&m.k.notna()].dropna(subset=['dir','y','ix','plate_z','rise','release_speed']).copy(); m['cell']=m.k+m.stand+m.p_throws
def place(d): return np.c_[d.y,d.ix,d.plate_z,d.y**2,d.ix**2,d.plate_z**2,d.y*d.ix,d.y*d.plate_z,d.ix*d.plate_z]
def within(X,g): X=np.asarray(X,float); return X-pd.DataFrame(X).groupby(g).transform('mean').values
for lab,yrs in (('2024 and 2025',(2024,2025)),('2026',(2026,))):
    d=m[m.yr.isin(yrs)].copy(); cells=sorted(d.cell.unique()); bins=np.percentile(d.rise,np.arange(5,100,10)); B=np.zeros((len(d),len(bins)-1)); out=[]
    for i in range(1,len(bins)): B[:,i-1]=np.clip((d.rise.values-bins[i-1])/(bins[i]-bins[i-1]),0,1)
    for s_ in 'RL':
        q=(d.stand==s_).values; dd=d[q]; cs=[c_ for c_ in cells if c_[2]==s_]; D=np.column_stack([(dd.cell==c_).values*1. for c_ in cs]); P=place(dd); n=D.sum(0); g=dd.batter.values
        for held in (0,1):
            for nm,X in (('place',np.c_[D,P]),('place and speed',np.c_[D,P,dd.release_speed]),('place and rise',np.c_[D,P,B[q]]),('place, speed and rise',np.c_[D,P,B[q],dd.release_speed])):
                y=dd.dir.values
                if held: X=within(X,g); y=within(y[:,None],g)[:,0]
                b=np.linalg.lstsq(X,y,rcond=None)[0][:len(cs)]; b=b-np.average(b,weights=n); out.append((held,nm,b,n,cs))
    for held in (0,1):
        for nm in ('place','place and speed','place and rise','place, speed and rise'):
            v=np.concatenate([o[2] for o in out if o[0]==held and o[1]==nm]); w=np.concatenate([o[3] for o in out if o[0]==held and o[1]==nm]); ks=[c_ for o in out if o[0]==held and o[1]==nm for c_ in o[4]]
            bk={k:np.average([x for c_,x in zip(ks,v) if c_[:2]==k],weights=[x for c_,x in zip(ks,w) if c_[:2]==k]) for k in ('FF','SI','FC','SL','CU','CH')}
            print('%s | hitter %s | %-22s cells apart %.2f | by kind %s'%(lab,'held' if held else 'not held',nm,np.sqrt(np.average(v*v,weights=w)),' '.join('%s %+.1f'%(k,x) for k,x in bk.items())))
