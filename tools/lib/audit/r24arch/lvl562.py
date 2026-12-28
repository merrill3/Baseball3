# The architect's tests of the outside answer on left against left (outside question 7; state.md 558c). Statcast swings with bat tracking, 2024 to 2026; the files stay
# outside the repository. y = inches out in front of the hitter's body where bat meets ball (+ = farther out). "Own less other" is always inside the same hitter.
import glob,sys,pandas as pd,numpy as np
c=['game_date','batter','pitcher','stand','p_throws','pitch_type','release_speed','plate_x','plate_z','ivb','hb','description','bat_speed','swing_length','attack_direction','launch_speed',
   'intercept_ball_minus_batter_pos_x_inches','intercept_ball_minus_batter_pos_y_inches','strikes','n_thruorder_pitcher']
m=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz'))]).reset_index(drop=True)
m=m.rename(columns={'intercept_ball_minus_batter_pos_y_inches':'y','intercept_ball_minus_batter_pos_x_inches':'ix','attack_direction':'dir'}); m['yr']=pd.to_datetime(m.game_date).dt.year
for k in ('release_speed','plate_x','plate_z','ivb','hb','bat_speed','swing_length','dir','y','ix','launch_speed'): m[k]=pd.to_numeric(m[k],errors='coerce').astype(float)
K={'FF':'FF','SI':'SI','FC':'FC','SL':'SL','ST':'SL','SV':'SL','CU':'CU','KC':'CU','CH':'CH','FS':'CH'}; m['k']=m.pitch_type.map(K)
allp=m[m.k.notna()].copy()                                  # every pitch, for a pitcher's mix
m=m[m.k.notna()&m.y.notna()&(m.bat_speed>=60)].copy(); m['own']=(m.stand==m.p_throws)*1; m['touch']=m.description.isin(['foul','hit_into_play','foul_tip'])
sg=np.where(m.stand=='R',-1.,1.); m['ins']=m.plate_x*sg; m['brk']=m.hb*sg; m['dirp']=-m.dir   # ins: feet toward the hitter; brk: inches of break toward the hitter; dirp: + pull
print('swings with a contact point: %d (touched %d); sign check, mean y: touched %.1f missed %.1f'%(len(m),m.touch.sum(),m[m.touch].y.mean(),m[~m.touch].y.mean()))
def oo(d,col='y',minn=12):
    """own less other inside each hitter: weighted mean, its error, hitters, own-hand swings; and the 10th/50th/90th of each hitter's own-hand values less his other-hand mean"""
    g=d.groupby(['batter','own'])[col].agg(['mean','size']).unstack(); g=g.dropna(); g=g[(g['size'][0]>=minn)&(g['size'][1]>=minn)]
    if len(g)<8: return None
    df=g['mean'][1]-g['mean'][0]; w=1/(1/g['size'][0]+1/g['size'][1]); mu=np.average(df,weights=w); se=np.sqrt(np.average((df-mu)**2,weights=w)/len(g))*np.sqrt(len(g)*(w**2).sum()/w.sum()**2)
    return mu,se,len(g),int(g['size'][1].sum())
def row(lab,d,col='y'):
    out=[]
    for s in 'RL':
        r=oo(d[d.stand==s],col); out.append('%s %s'%({'R':'RIGHT','L':'LEFT'}[s],'too few' if r is None else '%+.2f (%.2f; %d hitters, %d)'%r))
    r=[oo(d[d.stand==s],col) for s in 'RL']; gap='' if None in r else ' | gap %+.2f (%.2f)'%(r[0][0]-r[1][0],np.hypot(r[0][1],r[1][1]))
    print('  %-46s %s | %s%s'%(lab,out[0],out[1],gap))
T=m[m.touch]
print('\n1. Own less other, raw (nothing held but the hitter), touched swings, by kind; then with missed swings put back')
for k in ('FF','SI','FC','SL','CU','CH'):
    row(k+' touched',T[T.k==k]); row(k+' touched and missed',m[m.k==k])
print('\n2. Matched sinkers, nothing regressed: over the middle (0.3 ft each side), 91 to 94 mph, rise 6 to 10 in, 13 to 17 in of run')
box=T[(T.k=='SI')&(T.plate_x.abs()<=.3)&T.release_speed.between(91,94)&T.ivb.between(6,10)&T.hb.abs().between(13,17)]; row('sinkers in the box',box)
box2=T[(T.k=='SI')&(T.plate_x.abs()<=.5)&T.release_speed.between(90,95)&T.ivb.between(4,12)&T.hb.abs().between(11,19)]; row('a wider box',box2)
for k,lo,hi in (('FF',-99,99),('SI',-99,99)):
    for a,b in ((-3,-.5),(-.5,-.17),(-.17,.17),(.17,.5),(.5,3)): row('%s, %+.2f to %+.2f ft toward the hitter'%(k,a,b),T[(T.k==k)&T.ins.between(a,b)])
print('\n3. The four cells themselves (not inside a hitter): mean y at the same place, by kind; place = side toward the hitter, height, speed, held by a fit inside each kind')
for k in ('FF','SI','FC','SL','CU','CH'):
    d=T[T.k==k].dropna(subset=['ins','plate_z','release_speed']).copy(); X=np.c_[np.ones(len(d)),d.ins,d.plate_z,d.release_speed,d.ins**2,d.plate_z**2]; d['r']=d.y-X@np.linalg.lstsq(X,d.y.values,rcond=None)[0]
    g=d.groupby(['stand','p_throws']).r.agg(['mean','sem','size']); f=lambda s,p:'%+.2f (%.2f)'%(g.loc[(s,p),'mean'],g.loc[(s,p),'sem'])
    print('  %s  R v R %s | R v L %s | L v L %s | L v R %s || other hand: R v L less L v R %+.2f | own hand: R v R less L v L %+.2f'%(k,f('R','R'),f('R','L'),f('L','L'),f('L','R'),g.loc[('R','L'),'mean']-g.loc[('L','R'),'mean'],g.loc[('R','R'),'mean']-g.loc[('L','L'),'mean']))
print('\n4. Is the slower bat a different swing, or only a deeper meeting? Bat speed and swing length, own less other, raw; then with y held inside the hitter')
def held(d,col,by):
    d=d.dropna(subset=[col]+by).copy(); X=np.c_[[d[b]-d.groupby('batter')[b].transform('mean') for b in by]+[(d[b]**2)-(d[b]**2).groupby(d.batter).transform('mean') for b in by]].T
    yy=d[col]-d.groupby('batter')[col].transform('mean'); d[col+'_h']=d[col]-X@np.linalg.lstsq(X,yy.values,rcond=None)[0]; return d
slow=T[T.k.isin(['SL','CU','CH'])]; fast=T[T.k.isin(['FF','SI','FC'])]
for nm,d in (('slow kinds',slow),('fastballs',fast),('sinkers',T[T.k=='SI'])):
    for col in ('bat_speed','swing_length'):
        row('%s: %s raw'%(nm,col),d,col); 
        for s in 'RL':
            pass
        h=pd.concat([held(d[d.stand==s],col,['y']) for s in 'RL']); row('%s: %s, y held'%(nm,col),h,col+'_h')
print('\n5. The bat\'s direction (+ pull) and the side where met, own less other: raw, then with y held inside the hitter')
for nm,d in (('sinkers',T[T.k=='SI']),('four-seamers',T[T.k=='FF']),('sliders',T[T.k=='SL'])):
    row(nm+': direction raw',d,'dirp'); h=pd.concat([held(d[d.stand==s],'dirp',['y','ins','plate_z']) for s in 'RL']); row(nm+': direction, y and place held',h,'dirp_h')
    row(nm+': inches across (ix) raw',d,'ix')
print('\n6. Full swings only (bat speed 72 mph up), raw, by kind')
for k in ('FF','SI','SL','CU','CH'): row(k+' at 72 up',T[(T.k==k)&(T.bat_speed>=72)]); 
print('\n7. Sinkers from pitchers who throw sliders or sweepers to their own hand on 25 % of pitches or more, against under 15 %')
a=allp[allp.stand==allp.p_throws]; sh=a.groupby('pitcher').pitch_type.agg(lambda v:v.isin(['SL','ST','SV']).mean()); n=a.groupby('pitcher').size(); sh=sh[n>=200]
si=T[T.k=='SI'].copy(); si['sh']=si.pitcher.map(sh)
for lab,q in (('25 % up',si.sh>=.25),('under 15 %',si.sh<.15)):
    d=pd.concat([si[(si.own==1)&q],si[si.own==0]]); row('sinkers, own-hand pitchers with sliders '+lab,d)
print('\n8. Count and times through, sinkers and slow kinds, raw')
for nm,d in (('sinkers',T[T.k=='SI']),('slow kinds',slow)):
    for st in (0,1,2): row('%s, %d strikes'%(nm,st),d[d.strikes==st])
    for tt in (1,2,3): row('%s, time %d through the order'%(nm,tt),d[pd.to_numeric(d.n_thruorder_pitcher,errors='coerce')==tt])
print('\n9. By year, sinkers and four-seamers raw'); 
for yv in (2024,2025,2026):
    for k in ('SI','FF'): row('%s %d'%(k,yv),T[(T.k==k)&(T.yr==yv)])
print('\n10. Jammed? Exit speed on fair balls, sinkers toward the hitter (0.17 ft in or more), own less other'); row('exit speed',T[(T.k=='SI')&(T.ins>=.17)&(T.description=='hit_into_play')],'launch_speed'); row('exit speed, all sinkers',T[(T.k=='SI')&(T.description=='hit_into_play')],'launch_speed')
