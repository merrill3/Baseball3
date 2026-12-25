# Where home plate is in Savant's hc_x, hc_y: caught flies' tracked distance, all 30 parks (state.md 507b). The edges check in it proves nothing.   python3 -I homeplate.py 'bip-*.csv'
import pandas as pd,numpy as np,glob,sys
C=['game_pk','at_bat_number','events','des','stand','launch_speed','launch_angle','hc_x','hc_y','hit_location','hit_distance_sc','home_team']
d=pd.concat([pd.read_csv(f,usecols=C) for f in sorted(glob.glob(sys.argv[1]))]).drop_duplicates(['game_pk','at_bat_number']).dropna(subset=['hc_x','hc_y','launch_angle'])
f=d[d.events.eq('field_out')&d.launch_angle.between(25,50)&d.hit_distance_sc.between(200,420)&d.hit_location.isin([7,8,9])]
def fit(f):
    x,y,D=f.hc_x.values,f.hc_y.values,f.hit_distance_sc.values.astype(float); p=np.array([125.3,203.,2.41])
    for _ in range(60):
        dx,dy=x-p[0],p[1]-y; r=np.hypot(dx,dy); e=D-r*p[2]; w=1/np.maximum(abs(e),.5); J=np.c_[-dx/r*p[2],dy/r*p[2],r]; p=p+np.linalg.lstsq(J*w[:,None]**.5,e*w**.5,rcond=None)[0]
    return p,np.median(abs(e))
p,m=fit(f); print('caught flies, all free: home x %.2f y %.2f scale %.4f miss %.2f'%(*p,m)); 
T=[fit(g)[0] for _,g in f.groupby('home_team') if len(g)>300]; T=np.array(T); print('by park (%d): x %.2f to %.2f, y %.2f to %.2f'%(len(T),T[:,0].min(),T[:,0].max(),T[:,1].min(),T[:,1].max()))
# where fair balls stop: 1st and 99th percentile of x by depth, on balls that land or are fielded 90+ ft out; the two lines meet at home
q=d[(d.launch_angle<25)&d.events.isin(['single','double','triple'])]; S=[]
for a in range(60,175,8):
    z=q[q.hc_y.between(a,a+8)]
    if len(z)>400: S.append((z.hc_y.mean(),*np.percentile(z.hc_x,[1,99])))
S=np.array(S); l=np.polyfit(S[:,0],S[:,1],1); r=np.polyfit(S[:,0],S[:,2],1); y=(r[1]-l[1])/(l[0]-r[0]); print('edges of fair hits meet at x %.1f y %.1f; slopes %.2f %.2f (45 degrees = 1)'%(l[0]*y+l[1],y,l[0],r[0]))
# size on what we use: pull share and hits by direction with each home
A=lambda x0,y0:np.degrees(np.arctan2(d.hc_x-x0,y0-d.hc_y)); s0,s1=A(125.42,198.27),A(125.2,203.4); si=np.where(d.stand=='L',1,-1); 
for n,m in(('grounders',d.launch_angle<10),('soft -20..10 60-75',d.launch_angle.between(-20,10)&d.launch_speed.between(60,75)),('firm -20..10 95+',d.launch_angle.between(-20,10)&(d.launch_speed>=95)),('liners',d.launch_angle.between(10,25)),('flies',d.launch_angle.between(25,50)),('homers',d.events=='home_run'),('doubles',d.events=='double')):
    a,b=(s0*si)[m],(s1*si)[m]; print('%-20s old/new: mean %.1f/%.1f spread %.1f/%.1f pulled 15+ %.3f/%.3f oppo 15+ %.3f/%.3f'%(n,a.mean(),b.mean(),a.std(),b.std(),(a>15).mean(),(b>15).mean(),(a<-15).mean(),(b<-15).mean()))
db=d.events.eq('double')
for n,s in(('old',s0),('new',s1)): print('doubles within 10 of the lines, share of doubles',n,'L line %.3f R line %.3f'%((s[db]<-35).mean(),(s[db]>35).mean()))
