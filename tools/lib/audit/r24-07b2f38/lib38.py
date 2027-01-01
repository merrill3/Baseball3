# 7b2f38 (707): shared. 706's MLB and ours, with the man charged by the plays' words (flags only, never the words) and rec38.js's rows. Counts only.
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f37')); from lib37 import *
GONE=['fielders_choice','fielders_choice_out','force_out','grounded_into_double_play','double_play']; POSW={'pitcher':1,'catcher':2,'first baseman':3,'second baseman':4,'third baseman':5,'shortstop':6,'left fielder':7,'center fielder':8,'right fielder':9}
def mlb38():
    p=W+'m38.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    m=mlb36(); L=[]
    for f in sorted(glob.glob(W+'bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols='launch_angle launch_speed des home_team events game_pk at_bat_number'.split()); s=d.des.fillna('').str.lower(); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~s.str.contains('bunt')&(d.home_team!='COL')]; s=d.des.fillna('').str.lower()
        x=s.str.extract(r'(throwing|fielding|missed catch|catching)?\s*error by ('+'|'.join(POSW)+')')
        L.append(pd.DataFrame(dict(gp=d.game_pk,ab=d.at_bat_number,ev5=d.launch_speed,ch=x[1].map(POSW).fillna(0).astype(int),thrw=x[0]=='throwing',anyE2=s.str.contains(r'\berror\b'),f3=s.str.contains('to 3rd'),home=s.str.contains(r'\bscores?\b'),b2=s.str.contains('to 2nd'))))
    x=pd.concat(L,ignore_index=True).drop_duplicates(['gp','ab'],keep='last').reset_index(drop=True).drop(columns=['gp','ab']); assert len(x)==len(m) and (x.ev5==m.ev).all(),'rows differ'; m=m.join(x)
    c=m.ch>0; m['cls']=np.select([c&(m.ch==m.man)&m.thrw,c&(m.ch==m.man),c&m.ch.isin([4,6])&~m.thrw,c|m.anyE2],[1,2,3,4],0)   # his throw, his own glove, a glove at the bag, other
    m['far']=m.f3|m.home; first=(m.bases%2==1)&(m.outs<2); sec=m.e.isin(['force_out','grounded_into_double_play','double_play'])
    m['kind']=np.select([~m.anyE2|m.err,first&(m.e=='fielders_choice'),first&sec,m.hit],[0,1,2,3],4); m.to_pickle(p); return m
