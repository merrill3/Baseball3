# 4c's shared loader: every pitch, MLB's (ruled) or ours, small columns as one npz a source; switch hitters (batter-years seen on both sides) marked.   from lib4c import load
import pandas as pd,numpy as np,glob,os; from multiprocessing import Pool
T='FF SI FC SL ST CU CH FS'.split(); GR=np.array([0,0,0,1,1,1,2,2]); GN=['fast','break','change']
W={'walk':.69,'hit_by_pitch':.72,'single':.88,'double':1.25,'triple':1.58,'home_run':2.03}
NOPA=['','truncated_pa','pickoff_caught_stealing_2b','caught_stealing_2b','caught_stealing_3b','caught_stealing_home','pickoff_1b','pickoff_2b','other_out','stolen_base_2b','wild_pitch','intent_walk']
C='intercept_ball_minus_batter_pos_x_inches game_pk game_date at_bat_number inning batter pitcher stand p_throws balls strikes pitch_type release_speed pfx_x pfx_z release_pos_x arm_angle plate_x plate_z description events bb_type launch_speed launch_angle hc_x hc_y spray bat_speed attack_direction attack_angle miss_distance swing_length swing_path_tilt intercept_ball_minus_batter_pos_y_inches swing whiff bunt timing'.split()
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
    if not len(d): return None
    f=lambda c:pd.to_numeric(d[c],errors='coerce').values.astype('f8') if c in d else np.full(len(d),np.nan)
    L=(d.stand=='L').values; PL=(d.p_throws=='L').values; st=np.where(L,-1.,1.); pt=np.where(PL,-1.,1.); de=d.description.fillna('').astype(str); ev=d.events.fillna('').astype(str).str.strip(); bunt=de.str.contains('bunt').values|(f('bunt')==1)
    t=d.pitch_type.replace({'KC':'CU','CS':'CU','SV':'ST'}).map({k:i for i,k in enumerate(T)}).fillna(-1).values.astype(int); sp=f('spray') if 'spray' in d and d.spray.notna().any() else np.degrees(np.arctan2(f('hc_x')-126.,205.-f('hc_y')))
    sw=(f('swing')==1)&~bunt; miss=sw&((f('whiff')==1)|(de=='foul_tip').values); X=sw&de.str.startswith('hit_into').values
    return pd.DataFrame(dict(y=int(str(d.game_date.iloc[0])[:4]),game=f('game_pk'),ab=f('at_bat_number'),bat=f('batter').astype(int),pit=f('pitcher').astype(int),L=L,PL=PL,same=L==PL,b=np.minimum(f('balls'),3).astype(int),s=np.minimum(f('strikes'),2).astype(int),t=t,v=f('release_speed'),
        arm=f('pfx_x')*-pt*12,rise=f('pfx_z')*12,relx=f('release_pos_x')*st,slot=f('arm_angle'),in_=-f('plate_x')*st,z=f('plate_z'),bunt=bunt,sw=sw,miss=miss,foul=sw&~miss&~X,X=X,cs=(de=='called_strike').values,hbp=(de=='hit_by_pitch').values,
        pa=~ev.isin(NOPA).values,w=ev.map(W).fillna(0.).values,k=ev.str.startswith('strikeout').values,bb=(ev=='walk').values,hr=(ev=='home_run').values,ev=np.where(X,f('launch_speed'),np.nan),fev=np.where(sw&~miss,f('launch_speed'),np.nan),la=np.where(X,f('launch_angle'),np.nan),pull=np.where(X,-sp*st,np.nan),bs=np.where(sw,f('bat_speed'),np.nan),ad=f('attack_direction'),aa=f('attack_angle'),md=f('miss_distance'),sl=f('swing_length'),tilt=f('swing_path_tilt'),iy=f('intercept_ball_minus_batter_pos_y_inches'),ix=f('intercept_ball_minus_batter_pos_x_inches'),tm=f('timing')))
def load(x,years=None):
    "x: DIR,DIR..; cached beside the first folder"
    out=[]
    with Pool(4) as P:
        for i,p in enumerate(x.split(',')):
            c=p.rstrip('/')+('.4c.pkl')
            if os.path.exists(c): d=pd.read_pickle(c)
            else: d=pd.concat([q for q in P.map(one,sorted(glob.glob(p+'/pitches-202[4-9]-*.gz')),chunksize=1) if q is not None],ignore_index=True); d.to_pickle(c)
            if years: d=d[d.y.isin(years)]
            else: d['y']=d.y+0
            d['u']=d.bat.astype('i8')*100+(d.y-2000 if years or 'ruled' in p else i); out.append(d)
    D=pd.concat(out,ignore_index=True); s=D.groupby('u').L.nunique(); D['switch']=D.u.isin(s.index[s==2]); return D
XB=[-1.2,-.83,-.3,.3,.83,1.2]; ZB=[.6,1.2,1.6,2.2,2.9,3.5]
def cell(d): return np.digitize(d.z.values,ZB)*7+np.digitize(d.in_.values,XB)
def hold(d,lo=30):
    "weights that hold the hitters: each batter-year counts m0*m1/(m0+m1) plate appearances against both hands (platoon.py's way); d: one side's hitters, all pitches"
    m=d[d.pa].groupby(['u','same']).size().unstack(fill_value=0).astype(float); ok=(m[True]>=lo)&(m[False]>=lo); m=m[ok]; h=m[True]*m[False]/(m[True]+m[False]); wt=np.where(d.same,d.u.map(h/m[True]),d.u.map(h/m[False])); return np.nan_to_num(wt.astype(float)),h
