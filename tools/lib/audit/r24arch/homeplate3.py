# Which home plate: by how steep the caught ball came down, and by what lies foul (state.md 507c).   python3 -I homeplate3.py 'bip-*.csv'
import pandas as pd,numpy as np,glob,sys
d=pd.concat([pd.read_csv(f,usecols=['game_pk','at_bat_number','events','des','launch_speed','launch_angle','hc_x','hc_y','hit_location','hit_distance_sc']) for f in sorted(glob.glob(sys.argv[1]))]).drop_duplicates(['game_pk','at_bat_number']).dropna(subset=['hc_x','hc_y','launch_angle'])
def fit(f):
    x,y,D=f.hc_x.values,f.hc_y.values,f.hit_distance_sc.values.astype(float); p=np.array([126.,204.,2.39])
    for _ in range(80):
        dx,dy=x-p[0],p[1]-y; r=np.hypot(dx,dy); e=D-r*p[2]; w=1/np.maximum(abs(e),.3); J=np.c_[-dx/r*p[2],dy/r*p[2],r]; p=p+np.linalg.lstsq(J*w[:,None]**.5,e*w**.5,rcond=None)[0]
    return p,np.median(abs(e))
c=d[d.events.isin(['field_out','sac_fly'])&d.hit_location.isin([7,8,9])]
for lo,hi in((10,20),(20,25),(25,30),(30,35),(35,40),(40,50),(50,65)):
    f=c[c.launch_angle.between(lo,hi)&(c.hit_distance_sc>150)]; p,m=fit(f); print('caught at launch %d-%d: home x %.2f y %.2f, %.4f ft a unit, miss %.2f (%d)'%(lo,hi,*p,m,len(f)))
for lo,hi in((150,250),(250,300),(300,350),(350,430)): f=c[c.launch_angle.between(35,60)&c.hit_distance_sc.between(lo,hi)]; p,m=fit(f); print('steep, %d-%d ft: x %.2f y %.2f %.4f miss %.2f (%d)'%(lo,hi,*p,m,len(f)))
g=d[(d.launch_angle<10)&d.events.isin(['field_out','force_out','grounded_into_double_play'])]
for n,(x,y) in {'mine 204.0':(125.96,204.0),'session 205.7':(126.0,205.7),"Savant's page 203.4":(125.2,203.4)}.items(): s=np.degrees(np.arctan2(g.hc_x-x,y-g.hc_y)); print(n,'outs past 45: first baseman %.3f, third baseman %.3f'%((s[g.hit_location==3]>45).mean(),(s[g.hit_location==5]<-45).mean()),'spread of all fair grounders',end=' '); a=d[d.launch_angle<10]; print('%.1f'%np.degrees(np.arctan2(a.hc_x-x,y-a.hc_y)).std())
