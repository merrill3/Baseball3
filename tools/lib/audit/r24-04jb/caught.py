# Is Savant's distance of a caught ball where it was caught, or where it would have landed? The plotted spot (hc_x, hc_y) is where it was fielded. At one distance, flat balls and steep ones: the plotted spot less the distance. If the distance ran on to the ground, flat balls would read short by 5 ft / tan(the fall): 5 ft at 45 degrees, 15 at 18.   SCR=.. python3 caught.py
from law import *; W=['launch_speed','launch_angle','hc_x','hc_y','hit_distance_sc','events','stand','home_team','inplay']
import glob
def load(p): d=pd.read_csv(p,sep='\t',usecols=W,low_memory=False); d=d[(pd.to_numeric(d.inplay,errors='coerce')==1)&d.events.isin(['field_out','sac_fly','double_play','sac_fly_double_play'])&(d.home_team!='COL')]; return d
with Pool(4) as P: d=pd.concat(P.map(load,sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*'))))
for c in W[:5]: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
d=d.dropna(subset=W[:5]); d=d[d.launch_angle.between(10,55)]; r=2.375*np.hypot(d.hc_x-126.,205.-d.hc_y); q=json.load(open(sys.argv[1]))['dp .3']; o=np.ones(len(d)); g=r-d.hit_distance_sc
a=np.degrees(np.arctan2(d.hc_x-126.,205.-d.hc_y)); p=np.where(d.stand=='L',a,-a); aa=.3*d.launch_angle.values+4; f=lambda top:fly(d.launch_speed.values,d.launch_angle.values,p,aa,q,top)[0]; short=f(0.)-f(6.); ok=(abs(g)<40)&(short>0)&(short<40)
print('caught balls',ok.sum(),'| by distance: launch, spot less distance (median, balls), and how much a catch at 6 ft falls short of the ground by our flight')
for u,v in((220,250),(250,280),(280,310),(310,340),(340,370)):
    print('%d-%d '%(u,v),' | '.join('%d-%d: %+.1f (%d) %.0f'%(x,y,np.median(g[m]),m.sum(),np.median(short[m])) for x,y in((12,16),(16,20),(20,25),(25,30),(30,36),(36,45),(45,55)) for m in[ok&(d.hit_distance_sc>=u)&(d.hit_distance_sc<v)&(d.launch_angle>=x)&(d.launch_angle<y)] if m.sum()>40))
X=np.column_stack([np.ones(ok.sum()),(d.hit_distance_sc[ok]-300)/100,((d.hit_distance_sc[ok]-300)/100)**2,short[ok]]); b=np.linalg.lstsq(X,g[ok],rcond=None)[0]; e=g[ok]-X@b; se=e.std()*np.sqrt(np.linalg.inv(X.T@X)[3,3]); print('for each foot the catch falls short: %.3f +- %.3f (0: the distance is where it was caught; -1: where it would have landed)'%(b[3],se))
