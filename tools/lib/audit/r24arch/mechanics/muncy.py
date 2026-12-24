import pandas as pd,numpy as np,glob
C=['batter','game_date','events','description','estimated_woba_using_speedangle','woba_value','woba_denom','launch_speed','release_speed']
W={'swinging_strike','swinging_strike_blocked','foul_tip'}; S=W|{'foul','hit_into_play'}
L=[]
for y in range(2021,2027):
    c='cache-v3' if y<2024 else 'cache'
    for p in sorted(glob.glob(f'/root/b3-audit/{c}/pitches-{y}*.tsv.gz')):
        h=pd.read_csv(p,sep='\t',nrows=0).columns; d=pd.read_csv(p,sep='\t',usecols=[x for x in C if x in h]); L.append(d[d.batter==571970])
d=pd.concat(L); d['date']=pd.to_datetime(d.game_date); d['y']=d.date.dt.year
def show(n,q):
    s=q[q.description.isin(S)]; pa=q[q.woba_denom>0]; x=pa.estimated_woba_using_speedangle.fillna(pa.woba_value) if 'estimated_woba_using_speedangle' in q else pa.woba_value
    print(f'{n:28} PA {len(pa):4} wOBA {pa.woba_value.mean():.3f} expected {x.mean():.3f} (se {x.std()/max(1,len(pa))**.5:.3f}) whiffs/swing {100*s.description.isin(W).mean():.1f} K% {100*pa.events.astype(str).str.startswith("strikeout").mean():.1f} EV {q[q.description=="hit_into_play"].launch_speed.mean():.1f}')
for y in range(2021,2027): show(str(y),d[d.y==y])
show('2022 to Jul 27',d[(d.y==2022)&(d.date<'2022-07-28')]); show('2022 from Jul 28',d[(d.y==2022)&(d.date>='2022-07-28')]); show('2022 from Aug 2',d[(d.y==2022)&(d.date>='2022-08-02')])
for a,b in [('04','05'),('06','07'),('08','10')]: show(f'2025 months {a}-{b}',d[(d.y==2025)&d.date.dt.strftime('%m').between(a,b)])
