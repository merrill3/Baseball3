# The architect's own check of 554's finding (the pitch's rise turns the bat), on Statcast's touched swings; + is pull. The files stay outside the repository.
# Place first (how far out front, inside or out, height: a full second-order fit by the hitter's side), then: how far apart the 24 cells (kind, hitter's hand,
# pitcher's hand) still are, before and after a slope on rise that is learned only inside the cells.
import glob,pandas as pd,numpy as np
c=['game_date','pitch_type','stand','p_throws','description','vy0','ay','az','attack_direction','intercept_ball_minus_batter_pos_y_inches','intercept_ball_minus_batter_pos_x_inches','plate_z','release_speed','pitcher','hc_x','hc_y','launch_angle']
m=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz'))]).reset_index(drop=True); m['yr']=pd.to_datetime(m.game_date).dt.year
m=m.rename(columns={'intercept_ball_minus_batter_pos_y_inches':'y','intercept_ball_minus_batter_pos_x_inches':'ix','attack_direction':'dir'})
for k in ('vy0','ay','az','dir','y','ix','plate_z','release_speed','hc_x','hc_y','launch_angle'): m[k]=pd.to_numeric(m[k],errors='coerce').astype(float)
m['dir']=-m.dir; K={'FF':'FF','SI':'SI','FC':'FC','SL':'SL','ST':'SL','SV':'SL','CU':'CU','KC':'CU','CH':'CH','FS':'CH'}; m['k']=m.pitch_type.map(K)
t=(-m.vy0-np.sqrt(m.vy0**2-2*m.ay*(50-17/12)))/m.ay; m['rise']=(m.az+32.174)*.5*t*t*12
m=m[m.description.isin(['foul','hit_into_play','foul_tip'])&m.k.notna()].dropna(subset=['dir','y','ix','plate_z','rise']).copy(); m['cell']=m.k+m.stand+m.p_throws
def place(d):
    X=np.c_[np.ones(len(d)),d.y,d.ix,d.plate_z,d.y**2,d.ix**2,d.plate_z**2,d.y*d.ix,d.y*d.plate_z,d.ix*d.plate_z]; return X
def apart(d,col):
    g=d.groupby('cell')[col].agg(['mean','size']); g['st']=g.index.str[2]; g['mean']-=g.st.map(lambda s:np.average(g[g.st==s]['mean'],weights=g[g.st==s]['size'])); return np.sqrt(np.average(g['mean']**2,weights=g['size']))
for lab,yrs in (('2024 and 2025',(2024,2025)),('2026',(2026,))):
    d=m[m.yr.isin(yrs)].copy(); d['res']=0.
    for s in 'RL':
        q=d.stand==s; X=place(d[q]); b=np.linalg.lstsq(X,d[q].dir.values,rcond=None)[0]; d.loc[q,'res']=d[q].dir.values-X@b
    w=d.res-d.groupby('cell').res.transform('mean'); r=d.rise-d.groupby('cell').rise.transform('mean')
    # inside cells: a line, and steps (ten equal groups of rise inside each cell's own middle taken out)
    b1=(w*r).sum()/(r*r).sum(); se=np.sqrt(((w-b1*r)**2).sum()/(len(d)-25)/(r*r).sum()); d['a1']=d.res-b1*d.rise
    bins=np.percentile(d.rise,np.arange(5,100,10)); ctr=np.interp(d.rise,bins,np.arange(len(bins)))  # piecewise through ten points, fitted inside cells
    B=np.zeros((len(d),len(bins)-1)); 
    for i in range(1,len(bins)): B[:,i-1]=np.clip((d.rise.values-bins[i-1])/(bins[i]-bins[i-1]),0,1)
    Bd=B-pd.DataFrame(B).groupby(d.cell.values).transform('mean').values; bb=np.linalg.lstsq(Bd,w.values,rcond=None)[0]; d['a2']=d.res-B@bb
    print('%s: %d touched swings | cells apart, degrees: place only %.2f | rise as a line (%.3f a degree an inch, error %.3f) %.2f | rise in ten steps %.2f'%(lab,len(d),apart(d,'res'),b1,se,apart(d,'a1'),apart(d,'a2')))
    print('   the steps, degrees to pull at rise %s: %s'%(' '.join('%.0f'%x for x in bins),' '.join('%+.2f'%x for x in np.r_[0,np.cumsum(bb)]-np.interp(8,bins,np.r_[0,np.cumsum(bb)]))))
    print('   slope inside each kind (a degree an inch): '+' | '.join('%s %.3f'%(k,(lambda q:((q.res-q.groupby('cell').res.transform('mean'))*(q.rise-q.groupby('cell').rise.transform('mean'))).sum()/((q.rise-q.groupby('cell').rise.transform('mean'))**2).sum())(d[d.k==k])) for k in ('FF','SI','FC','SL','CU','CH')))
    pm=d.groupby(['cell','pitcher']).filter(lambda q:len(q)>=150); wp=pm.res-pm.groupby(['cell','pitcher']).res.transform('mean'); rp=pm.rise-pm.groupby(['cell','pitcher']).rise.transform('mean'); print('   inside one pitcher\'s own kind, from throw to throw: %.3f (n %d)'%((wp*rp).sum()/(rp*rp).sum(),len(pm)))
    print('   left over by kind, before -> after the steps: '+' | '.join('%s %+.2f -> %+.2f'%(k,d[d.k==k].res.mean(),d[d.k==k].a2.mean()) for k in ('FF','SI','FC','SL','CU','CH')))
    f=d[(d.description=='hit_into_play')&d.hc_x.notna()&d.launch_angle.between(5,35)].copy(); f['spray']=np.degrees(np.arctan2(f.hc_x-125.42,198.27-f.hc_y))*np.where(f.stand=='R',-1,1)
    X=np.c_[place(f),f.launch_angle]; 
    for s in 'RL':
        q=(f.stand==s).values; b=np.linalg.lstsq(X[q],f.spray.values[q],rcond=None)[0]; f.loc[q,'sres']=f.spray.values[q]-X[q]@b
    ws=f.sres-f.groupby('cell').sres.transform('mean'); rs=f.rise-f.groupby('cell').rise.transform('mean'); print('   and the ball itself (fair balls launched 5 to 35, place and launch held, inside cells): %.3f a degree of spray to pull an inch of rise (n %d)'%((ws*rs).sum()/(rs*rs).sum(),len(f)))

# The same asked properly (my first cut took the rise out of a place fit that had already soaked up part of it): place and the cells' own levels fitted together,
# with and without the rise; "apart" is the spread of the cells' levels (each hand of hitter around its own middle, weighted by swings).
print('\nFitted together (place, a level for each cell, and then the rise in steps):')
for lab,yrs in (('2024 and 2025',(2024,2025)),('2026',(2026,))):
    d=m[m.yr.isin(yrs)].copy(); cells=sorted(d.cell.unique()); out=[]
    bins=np.percentile(d.rise,np.arange(5,100,10)); B=np.zeros((len(d),len(bins)-1))
    for i in range(1,len(bins)): B[:,i-1]=np.clip((d.rise.values-bins[i-1])/(bins[i]-bins[i-1]),0,1)
    for s_ in 'RL':
        q=(d.stand==s_).values; dd=d[q]; cs=[c_ for c_ in cells if c_[2]==s_]; D=np.column_stack([(dd.cell==c_).values*1. for c_ in cs]); P=place(dd)[:,1:]; n=np.array([D[:,i].sum() for i in range(len(cs))])
        for nm,X in (('place',np.c_[D,P]),('place and speed',np.c_[D,P,dd.release_speed.fillna(dd.release_speed.mean())]),('place and rise',np.c_[D,P,B[q]]),('place, speed and rise',np.c_[D,P,B[q],dd.release_speed.fillna(dd.release_speed.mean())])):
            b=np.linalg.lstsq(X,dd.dir.values,rcond=None)[0][:len(cs)]; b=b-np.average(b,weights=n); out.append((nm,s_,dict(zip(cs,b)),n))
    for nm in ('place','place and speed','place and rise','place, speed and rise'):
        v=np.concatenate([np.array(list(o[2].values())) for o in out if o[0]==nm]); w=np.concatenate([o[3] for o in out if o[0]==nm]); print('  %s | %-22s cells apart %.2f | %s'%(lab,nm,np.sqrt(np.average(v*v,weights=w)),' '.join('%s %+.1f'%(k,x) for o in out if o[0]==nm for k,x in o[2].items())))
