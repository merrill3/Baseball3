# 7b2f54, 1d: does he come in by need? Low balls had and tracked; Savant's own mark; the same mix of speed (5 mph), side and launch in each sprint band.   python3 -I -W ignore part1d.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib54 import *; import csv
Q={(y,int(r['player_id'])):float(r['sprint_speed']) for y in (2024,2025,2026) for r in csv.DictReader(open(W+'sprint-%d.csv'%y,encoding='utf-8-sig')) if r['sprint_speed']}
b=pd.concat([pd.read_csv(f,encoding='utf-8-sig',usecols='game_pk at_bat_number batter launch_speed launch_angle hit_location stand game_year on_1b on_2b on_3b outs_when_up'.split()) for f in sorted(glob.glob(W+'bip/bip-*.csv'))]).drop_duplicates(['game_pk','at_bat_number'],keep='last')
t=pd.read_pickle(W+'j52.pkl').merge(b,on=['game_pk','at_bat_number']); t=t[t.hit_location==t.pos].copy(); t['y']=t.game_year; t['bs']=[Q.get((y,i),np.nan) for y,i in zip(t.y,t.batter)]; n0=len(t); t=t[t.bs.notna()]; print('had and tracked %d, with a sprint %d'%(n0,len(t)))
t['f']=(t.way=='In')*1.; t['sb']=np.digitize(t.bs,[26.5,28]); _,t['i_'],t['a_'],_=geo(t.sx+7,t.sy-6.5,t.ix+7,t.iy-6.5); t['ab_']=np.digitize(np.abs(t.a_),[8,16]); t['sp_']=np.digitize(t.launch_speed,[75,95]); t['c']=(np.floor(t.launch_speed/5).clip(8,22)*100+(t.stand=='L')*10+np.digitize(t.launch_angle,[-15,0])).astype(int)
def std(d,v,col):   # mean of v in each of col's three bands at the common mix of c
    g=d.groupby(['c',col])[v].agg(['mean','size']).unstack(col); ok=(g['size'].fillna(0)>=5).all(axis=1); g=g[ok]; w=g['size'].sum(axis=1); return [np.average(g['mean'][k],weights=w) for k in (0,1,2)]
with open(OUT+'part1d.txt','w') as F:
    for cap,col,v in (('in front by sprint under 26.5, 26.5-28, 28 up','sb','f'),('feet in (squares), mean, by sprint','sb','i_'),('feet in, those in front, by sprint','sb','i2'),('in front by feet to the side 0-8, 8-16, 16 up','ab_','f'),('feet in by feet to the side','ab_','i_')):
        for p,n in FOUR+[(0,'all four')]:
            for s in (None,0,1,2):
                d=t[(t.pos>0)&((t.pos==p) if p else True)&((t.sp_==s) if s is not None else True)&((t.f==1) if v=='i2' else True)].copy(); d['i2']=d.i_
                if p==0: d['c']=d.c+d.pos*10000
                r=std(d,v,col); y=[std(d[d.y==q],v,col) for q in (2024,2025,2026)]; e=[z[2]-z[0] for z in y]; l='%s | %s %s n %d: %s | last less first %+.3f (by year %s)'%(cap,n,'all' if s is None else SP[s][0],len(d),' '.join('%.3f'%z for z in r),r[2]-r[0],' '.join('%+.3f'%z for z in e)); print(l,file=F)
                if p==0 or (p==5 and v=='f'): print(l)
