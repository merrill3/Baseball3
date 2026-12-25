# What a pitch gives up when it is expected and when it isn't: by the pitch before, count and how often its pitcher throws it (state.md 506c).   python3 -I curveguess.py SEASONDIR ..
# wOBA by the same value per result on both sides; MLB 2024-26.
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
W='pitch_type events woba_value inplay swing whiff strikes balls plate_x plate_z game_pk at_bat_number pitch_number pitcher description launch_speed'.split(); V={'single':.9,'double':1.25,'triple':1.6,'home_run':2.,'walk':.7,'hit_by_pitch':.7,'field_error':.9,'fielders_choice':.9,'catcher_interf':.7}
def load(p):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in W,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    for c in W:
        if c not in('pitch_type','events','description'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d['pitch_type']=d.pitch_type.replace({'KC':'CU','CS':'CU'}); d=d.sort_values(['game_pk','at_bat_number','pitch_number']); k=(d.at_bat_number==d.at_bat_number.shift())&(d.game_pk==d.game_pk.shift()); d['prev']=d.pitch_type.shift().where(k,'first'); d['first']=~k; n=d.groupby('pitcher').pitch_type.transform('size'); d['use']=d.groupby(['pitcher','pitch_type']).pitch_type.transform('size')/n
    d['pa']=d.events.notna()&~d.events.isin(['','intent_walk','sac_bunt','truncated_pa']); d['w']=d.events.map(V).fillna(0.); d['k']=d.events.fillna('').str.startswith('strikeout'); d['bb']=d.events.isin(['walk','hit_by_pitch']); return d[d.pitch_type.isin(['CU','CH','SL','FF'])]
with Pool(4) as p: A=p.map(load,['/root/b3-audit/ruled/pitches-%d-*'%y for y in(2024,2025,2026)]+[a+'/pitches-*' for a in sys.argv[1:]])
M,O=pd.concat(A[:3]),pd.concat(A[3:])
def row(d): p=d[d.pa]; b=p[p.inplay==1]; return 'K %4.1f BB %4.1f in play %4.1f of PA ended | wOBA %.3f, on contact %.3f | swing %4.1f miss %4.1f'%(100*p.k.mean(),100*p.bb.mean(),100*(p.inplay==1).mean(),p.w.mean(),b.w.mean(),100*d.swing.mean(),100*d.whiff.sum()/d.swing.sum())
for t in('CU','CH','SL','FF'):
    for n,d in(('MLB',M),('ours',O)): print(t,n.ljust(5),row(d[d.pitch_type==t]))
print('\ncurves, by what came before and how often he throws it (the expected against the unexpected)')
F=['FF','SI','FC']
for n,f in(('first pitch',lambda d:d['first']),('after a fastball',lambda d:d.prev.isin(F)),('after a curve',lambda d:d.prev=='CU'),('two strikes',lambda d:d.strikes==2),('under two',lambda d:d.strikes<2),('rare, use under 10 %',lambda d:d.use<.1),('use 10 to 25 %',lambda d:d.use.between(.1,.25)),('use over 25 %',lambda d:d.use>.25)):
    for m,d in(('MLB',M),('ours',O)): x=d[(d.pitch_type=='CU')]; x=x[f(x)]; print('%-22s %-5s %6d'%(n,m,len(x)),row(x))
