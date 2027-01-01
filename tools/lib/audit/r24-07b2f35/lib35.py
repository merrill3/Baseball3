# 7b2f35 (704): shared. 702's MLB and ours, with the batter's sprint, a flag for outs caught in the air and one for a force taken alone (from the words; flags only), and ours' batter without this ball's mishit (rec35.js). Counts only.
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f33')); from lib33 import *
AR=('t8','t8n','t9')
def mlb35():
    p=W+'m35.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    m=mlb27(); L=[]; Q={(y,int(r['player_id'])):float(r['sprint_speed']) for y in Y for r in csv.DictReader(open(W+'sprint-%d.csv'%y,encoding='utf-8-sig')) if r['sprint_speed']}
    for f in sorted(glob.glob(W+'bip/bip-*.csv')):   # mlb27's rows, its order
        d=pd.read_csv(f,encoding='utf-8-sig',usecols='launch_angle launch_speed des home_team game_year events batter bb_type game_pk at_bat_number'.split()); s=d.des.fillna(''); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~s.str.lower().str.contains('bunt')&(d.home_team!='COL')]; s=d.des.fillna('').str.lower()
        air=s.str.contains(r'\b(?:lines|flies|pops) (?:out|into)')&~d.events.isin(['single','double','triple','field_error'])
        L.append(pd.DataFrame(dict(gp=d.game_pk,ab=d.at_bat_number,ev3=d.launch_speed,air=air,lined=d.bb_type!='ground_ball',unas=s.str.contains('unassisted'),bspd=[Q.get((a,b),np.nan) for a,b in zip(d.game_year,d.batter)])))
    x=pd.concat(L,ignore_index=True).drop_duplicates(['gp','ab'],keep='last').reset_index(drop=True).drop(columns=['gp','ab']); assert len(x)==len(m) and (x.ev3==m.ev).all(); m=m.join(x); m['bt']=m.h2f; m['rs']=m.r1; m.to_pickle(p); return m
def ours35(m6,arm):
    o=ours33(m6,arm); a=np.concatenate([np.fromfile(W+'s31/%s-%d.f32.b'%(arm,s),'f4').reshape(-1,5) for s in SE]).astype(float); assert len(a)==len(o); o=o.join(pd.DataFrame(a,columns='bspd mlate bL slot half'.split())); assert (o.bL==o.L).all(),'sides differ'
    o['air']=(o.inf!=1)&(o.k==5); o['rs']=o.spd.where(o.inf==1); o['bt']=o.tbat.where(o.inf==1); o['bt0']=o.bt-o.mlate; return o
def load(f=F1):
    proof(AR); m6=mlb26(); O={a:f(ours35(m6,a)) for a in AR}; O['pooled']=pd.concat([o.assign(y=o.y+10*j) for j,o in enumerate(O[a] for a in AR)],ignore_index=True); return f(mlb35()),O
