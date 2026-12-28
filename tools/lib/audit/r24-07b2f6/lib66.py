# 7b2f6 (567): shared parts: every infielder's ball, MLB's (Savant's play joined to the search file) and MLB's balls through our field, with the seconds on g4's own clock: when it is met, what his legs needed, what he had to spare.   from lib66 import *
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../r24-07b2f-reach']; from lib43 import *; from scipy.interpolate import RegularGridInterpolator as I
YR=next((tuple(map(int,a[6:].split(','))) for a in sys.argv if a[:6]=='YEARS='),(2024,2025)); ARM=[a for a in sys.argv[1:] if '=' not in a and a[0]!='-']
T_=pd.read_pickle(os.environ.get('CLOCK','/root/w/time.pkl')); tt=I((T_['ev'],T_['la'],T_['r']),T_['t'],bounds_error=False,fill_value=None); RC={3:.28,4:.29,5:.24,6:.27}   # g4's first steps (POS.2B, POS.SS)
def legs(d,react,v=27.5,a=20.,glove=4.4): d=np.maximum(np.asarray(d,float)-glove,0); k=v*v/(2*a); return np.asarray(react)+np.where(d<=k,np.sqrt(2*d/a),v/a+(d-k)/v)
def clock(a):   # a: ev la deep pd ds dp feet pos -> seconds to where he has it, feet run, feet in, seconds to spare
    a=a.copy(); a['t']=tt(np.c_[a.ev,a.la,a.pd]); g=np.radians(a.dp-a.ds); a['in']=a.deep*np.cos(g)-a.pd; a['ran']=np.hypot(a.deep*np.cos(g)-a.pd,a.deep*np.sin(g)); a['tline']=tt(np.c_[a.ev,a.la,a.deep*np.cos(g)]); a['need']=legs(a.ran,a.pos.map(RC)); a['spare']=a.t-a.need; return a
def mlbplays(y=YR,wt=True):   # weights as bytime.py: the joined plays stand for all of Savant's
    j=pd.read_pickle('/root/w/j.pkl'); j=j[j.y.isin(y)&(j.launch_angle<10)&(j.pos>=3)].reset_index(drop=True); j['ev']=j.launch_speed; j['la']=j.launch_angle; j['out']=j.out==1; j['R']=j.stand=='R'; j=feet(j,[j.sx+7,j.sy-6.5,j.ix+7,j.iy-6.5]); j['thru']=(j.hit==1)&(j.hit_location>=7)
    A=sav(y); K=lambda d:d.pos*1000+np.clip(d.ev//5,0,24)+100*(d.hit>0); j['w']=K(j).map(K(A).value_counts()/K(j).value_counts()).fillna(0) if wt else 1.; b=pd.read_pickle('/root/w/b.pkl').drop_duplicates('ab').set_index('ab'); ab=(j.game_pk*1000+j.at_bat_number); j['v']=ab.map(b.v) if 'v' in b else np.nan; j['b']=ab.map(b.b); j['mtl']=ab.map(b.home_team).eq('COL'); return clock(j[~j.mtl])
def ourplays(n,y=YR): o=toss(n,y); b=pd.read_pickle('/root/w/b.pkl').drop_duplicates('ab').set_index('ab'); o['v']=o.ab.map(b.v); o=asked(o); o['w']=1.; return clock(o)
def wq(x,w,q):   # weighted percentiles
    x=np.asarray(x,float); w=np.asarray(w,float); k=~np.isnan(x); x,w=x[k],w[k]
    if len(x)<30: return [np.nan]*len(q)
    s=np.argsort(x); c=np.cumsum(w[s]); return list(np.interp(np.array(q)*c[-1],c,x[s]))
P5=[.1,.25,.5,.75,.9]; f5=lambda v,k='%4.0f':' '.join(k%x if x==x else '   .' for x in v)
wm=lambda x,w:np.average(x,weights=w) if len(x) and np.sum(w)>0 else np.nan
_op=ourplays
def ourplays(n,y=YR): d=_op(n,y); return d[d.who>=2].copy()   # without the balls the pitcher or the catcher had (whose.py): Savant charges those to no infielder
