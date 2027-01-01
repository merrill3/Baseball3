# 7b2g4c (734): shared. 731's lib and bench called as they are; MLB's fouls put beside the balls in play; the rule as a mix of its own two branches (all bell, all stray), never redrawn. Writes only under /root/w.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2g4b')); import lib731; from lib731 import *
S=json.load(open(lib731.H+'/../r24-07b2pt1/arms/joined.json'))['SWING.steer']; Y=S['stray']; TODAY=dict(at=Y['at'],lost=Y['lost'],turned=Y['turned'],top=1.,mid=Y['mid'],sd=Y['sd'])
F=['ad','aa','bs','ins','lost','la','ev','dep']; B7=[(-99,55,'under 55')]+[(a,a+10,'%d to %d'%(a,a+10)) for a in range(55,105,10)]+[(105,199,'105 up')]; B5=((-99,55),(55,65),(65,75),(75,95),(95,199)); M3=[10,50,90]
CF=[c for c in C if c not in('des','events','hit_location','hc_x','hc_y')]+['pitch_number','description']
def onef(f): return pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=CF)
def fouls():
    p=W+'/f734.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    with Pool(4) as P: d=pd.concat(P.map(onef,sorted(glob.glob(W+'/foul/foul-*.csv'))),ignore_index=True).drop_duplicates(['game_pk','at_bat_number','pitch_number'])
    print('MLB fouls by label:',d.description.value_counts().to_dict()); d=d[d.description=='foul']; s=np.where(d.stand=='R',-1.,1.)
    m=pd.DataFrame(dict(y=d.game_year,game=d.game_pk,ab=d.at_bat_number,who=d.batter,R=d.stand=='R',mph=d.release_speed,ins=d.plate_x*s,z=d.plate_z,bs=d.bat_speed,aa=d.attack_angle,ad=-d.attack_direction,dep=d.intercept_ball_minus_batter_pos_y_inches,tl=d.swing_path_tilt,la=d.launch_angle,ev=d.launch_speed,high=d.home_team=='COL')).reset_index(drop=True)
    m['u']=m.la-m.aa; m['lost']=(1-m.ev/(1.23*m.bs+.2116*m.mph)).clip(0,.7); m.to_pickle(p); return m
def touched(): # MLB: fair and foul, tracked, Colorado out
    a,b=mlb(),fouls(); a=a[a.p.notna()].assign(fair=True); b=b.assign(fair=False,p=np.nan,man=0,hit=0,err=0); d=pd.concat([a,b],ignore_index=True); d=d[~d.high&d[F].notna().all(axis=1)].reset_index(drop=True); d['off']=-d.u; return d
def ourtouched():
    a=ours(True); a=a[((a.game>=0)|(a.off.abs()>89))&~a.high].reset_index(drop=True); a['fair']=a.res==2; a['away']=a.off; a['off']=-a.u; return a
def places(d): # fair low balls on tracked places, each half of the games from its own half's tracked balls; 4 draws; the rest written marks
    out=np.tile(d.p.values,(4,1)); rp=pd.read_pickle; J=rp(W+'/j.pkl')
    for h in (0,1):
        i=(d.fair&(d.la<10)&(d.game%2==h)).values; lib731.pd.read_pickle=lambda p,h=h: J[J.game_pk%2==h]; out[:,i]=tracked(d[i].reset_index(drop=True))[0]; lib731.pd.read_pickle=rp
    return out
def two(d,K,own=False): # the engine's two branches: bell draws, unit stray draws
    k={} if not own else dict(path=d.path.values,wild=d.wild.values); d=d.copy()
    r=bench(d,[dict(set=dict(stray=dict(Y,at=-99))),dict(set=dict(stray=dict(Y,at=99,turned=0,lost=0,mid=0,sd=1)))],K,False,**k)[0]; return r[0].astype('f4'),r[1].astype('f4')
turn=lambda d:np.clip(-d.u.values,0,40)/20
def chance(d,c): return c['top']/(1+np.exp(-(c['at']+c['turned']*turn(d)+c['lost']*d.lost.values)))
def mix(d,bz,c,seed=7): b,z=bz; return np.where(np.random.default_rng(seed).random(b.shape)<chance(d,c),c['mid']+c['sd']*z,b)
def fm(a,y,q=Q): # the mixed aims' fair draws: mean of the years' marks
    return np.mean([np.percentile(x[np.abs(x)<=45],q) for x in (a[:,y==k] for k in np.unique(y))],0)
fs=lambda a:100*(np.abs(a)<=45).mean()
aimmid=lambda d:S['A']+S['bat']*d.ad+S['inside']*d.ins-S['topped']*d.u-(S['under']-S['topped'])*3*np.log1p(np.exp(d.u/3))
def backs(): # every ball our bats touched in the 1,000 spent games, glanced back or not; launch and exit speed as Savant would read them
    b=pd.DataFrame(np.fromfile(W+'/back734.f32','f4').reshape(-1,10).astype(float),columns='back R mph ins bs aa ad dep la ev'.split()); b['R']=b.R==1; b['u']=b.la-b.aa; b['lost']=(1-b.ev/(1.23*b.bs+.2116*b.mph)).clip(0,.7); return b
