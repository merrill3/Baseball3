import pandas as pd,glob
from concurrent.futures import ProcessPoolExecutor as P
C=['game_date','pitch_type','inplay','bunt','launch_speed','launch_angle','delta_run_exp','events','woba_value','woba_denom']
def f(p):
    d=pd.read_csv(p,sep='\t',usecols=C); d['t']=d.pitch_type.replace({'KC':'CU'}); g=[d.game_date.str[:4],d.t]
    b=(d.inplay==1)&(d.bunt!=1)&d.launch_speed.notna()&d.launch_angle.notna(); la=d.launch_angle.where(b)
    ab=d.events.isin(['single','double','triple','home_run','field_out','strikeout','grounded_into_double_play','force_out','double_play','fielders_choice','fielders_choice_out','field_error','strikeout_double_play','triple_play'])
    h=d.events.isin(['single','double','triple','home_run'])
    o=pd.DataFrame({'n':1,'rv':d.delta_run_exp.fillna(0),'b':b*1,'ev':d.launch_speed.where(b,0),'hard':(b&(d.launch_speed>=95))*1,'gb':(la<10)*1,'ld':((la>=10)&(la<=25))*1,'fb':((la>25)&(la<=50))*1,'pu':(la>50)*1,'ab':ab*1,'h':h*1})
    return o.groupby(g).sum()
if __name__=='__main__':
    with P(4) as e: a=pd.concat(e.map(f,glob.glob('/root/b3-audit/cache/pitches-20*.tsv.gz')))
    a=a.groupby(level=[0,1]).sum().astype(float); a=a[(a.b>1000)]
    r=pd.DataFrame({'rv100':a.rv/a.n*100,'ev':a.ev/a.b,'hard':a.hard/a.b*100,'gb':a.gb/a.b*100,'ld':a.ld/a.b*100,'fb':a.fb/a.b*100,'pu':a.pu/a.b*100,'avg':a.h/a.ab*1000})
    for t in ['FF','SI','FC','SL','ST','CU','CH','FS']: print(t,'| '.join(f"{k} "+' '.join('%.2f'%v if k=='rv100' else '%.1f'%v for v in r.xs(t,level=1)[k]) for k in r))
