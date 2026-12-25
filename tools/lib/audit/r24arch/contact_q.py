import pandas as pd,numpy as np,glob
exec(open('contact_r.py').read().split("b,s=ols([C,P,C*P]")[0])
F=['misses_z','batspeed_z','squared_z','la_sd_z','chase_z','lift_z']
cols='game_pk at_bat_number pitch_number inning inning_topbot batter outs_when_up on_3b on_1b on_2b events bunt whiff swing bat_speed strikes plate_x plate_z pitch_type'.split(); R=[]; S=[]
for y in (2024,2025,2026):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=cols,low_memory=False) for f in glob.glob(f'/root/b3-audit/cache/pitches-{y}-*.tsv.gz')],ignore_index=True)
    for c in cols:
        if c not in('events','inning_topbot','pitch_type'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d=d.sort_values(['game_pk','at_bat_number','pitch_number']); d['on']=d.on_1b.notna()*1+d.on_2b.notna()*1+d.on_3b.notna()*1
    a=d.groupby(['game_pk','at_bat_number']).agg(batter=('batter','last'),inn=('inning','first'),tb=('inning_topbot','first'),outs=('outs_when_up','first'),on=('on','first'),t=('on_3b',lambda x:x.iloc[0]==x.iloc[0]),ev=('events','last')).reset_index()
    n=a.shift(-1); same=(n.game_pk==a.game_pk)&(n.inn==a.inn)&(n.tb==a.tb); last=n.game_pk!=a.game_pk
    a['runs']=np.where(same,1+a.on-(n.outs-a.outs)-n.on,np.where(last&a.ev.isin(['single','double','triple','home_run','sac_fly','walk','hit_by_pitch','field_error']),1,0)); a['K']=a.ev.astype(str).str.startswith('strikeout'); a['y']=y; R.append(a)
    w=d[(d.swing==1)&(d.bunt!=1)].copy(); w['s3']=w.on_3b.notna()&(w.outs_when_up<2); w['none']=w.on==0; w['bs']=w.bat_speed.where(w.bat_speed>=50); w['y']=y; S.append(w[['batter','y','s3','none','strikes','bs','whiff']])
a=pd.concat(R); q=a[a.t&(a.outs<2)].merge(T[['id','y']+F],left_on=['batter','y'],right_on=['id','y']).dropna(subset=F); q['sc']=(q.runs>=1)*1.
print('n',len(q),'scores',q.sc.mean(),'K',q.K.mean(),'runs range',q.runs.min(),q.runs.max(),'after K',q[q.K].sc.mean(),'after not K',q[~q.K].sc.mean())
X=[(-q[c] if c=='misses_z' else q[c]).values/T[c].std() for c in F]; b,s=ols(X,100*q.sc.values,q.batter.values); print('points of scoring chance per SD: contact %.2f (%.2f) power %.2f (%.2f)'%(b[1],s[1],b[2],s[2]))
hc=X[0]>.8; lp=X[1]<-.5; hp=X[1]>.8; lc=X[0]<-.5; print('contact type',(hc&lp).sum(),q.sc[hc&lp].mean(),q.runs[hc&lp].mean(),' slugger type',(hp&lc).sum(),q.sc[hp&lc].mean(),q.runs[hp&lc].mean())
w=pd.concat(S); 
for st in (0,1,2):
    k=w[(w.strikes==st)&(w.s3|w.none)]; g=k.groupby(['batter','s3']).agg(bs=('bs','mean'),wh=('whiff','mean'),n=('whiff','size')).unstack(); g=g.dropna(); wt=np.minimum(g['n'][True],g['n'][False]); print('strikes',st,'3rd<2 less empty: bat speed %.2f, misses %.2f pts'%(np.average(g['bs'][True]-g['bs'][False],weights=wt),100*np.average(g['wh'][True]-g['wh'][False],weights=wt)))
b2=T.copy(); b2['y']+=1; W=T.merge(b2,on=['id','y'],suffixes=('','_0')); D=lambda c:(W[c+'_z']-W[c+'_z_0']).values
b,s=ols([D('batspeed')],D('misses'),W.id.values); print('n',len(W),'same hitter, +1 mph: misses %+.2f (%.2f)'%(b[1],s[1]))
b,s=ols([D('batspeed')],1000*D('wOBA'),W.id.values); print('  wOBA all in %+.1f (%.1f) thousandths'%(b[1],s[1]))
b,s=ols([D('batspeed')],1000*D('xwOBA'),W.id.values); print('  xwOBA all in %+.1f (%.1f)'%(b[1],s[1])); print('sd of change in bat speed',D('batspeed').std())
