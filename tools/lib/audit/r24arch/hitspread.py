# Hitters' averages and hits on balls in play (400 plate appearances and up): level, spread, and the spread left after luck, beside MLB.   python3 -I hitspread.py NAME=DIR,DIR..
import pandas as pd,numpy as np,glob,sys
H={'single','double','triple','home_run'}; O=H|{'field_out','strikeout','grounded_into_double_play','force_out','double_play','field_error','fielders_choice','fielders_choice_out','strikeout_double_play','triple_play'}
def load(ps):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=['batter','events','game_date'],low_memory=False) for p in ps]); d=d[d.events.isin(O|{'walk','hit_by_pitch','sac_fly'})]; d['y']=d.game_date.astype(str).str[:4]; return d
def rd(n,d,grp):
    r=[]
    for _,x in d.groupby(grp):
        g=x.groupby('batter').events; pa=g.size(); ab=g.apply(lambda e:e.isin(O).sum()); h=g.apply(lambda e:e.isin(H).sum()); hr=g.apply(lambda e:(e=='home_run').sum()); k=g.apply(lambda e:e.str.startswith('strikeout').sum()); q=pa>=400; a=(h/ab)[q]; b=((h-hr)/(ab-hr-k))[q]; nv=(a*(1-a)/ab[q]).mean(); nb=(b*(1-b)/(ab-hr-k)[q]).mean(); r.append([q.sum(),a.mean(),a.std(),max(a.var()-nv,0)**.5,b.mean(),b.std(),max(b.var()-nb,0)**.5,*np.percentile(a,[5,25,50,75,95])])
    print(n,'hitters %d | average %.4f sd %.4f skill %.4f | on balls in play %.4f sd %.4f skill %.4f | average 5 25 50 75 95: %.3f %.3f %.3f %.3f %.3f'%tuple(np.mean(r,0)))
rd('MLB',load(sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*'))),'y')
for x in sys.argv[1:]:
    n,_,f=x.partition('='); L=[]
    for i,q in enumerate(f.split(',')): d=load(sorted(glob.glob(q+'/pitches-*'))); d['y']=str(i); L.append(d)
    rd(n,pd.concat(L),'y')
