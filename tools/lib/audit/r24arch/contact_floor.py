import pandas as pd,numpy as np,glob
cols='game_pk batter pitch_type release_speed plate_x plate_z sz_top sz_bot stand p_throws events woba_value woba_denom estimated_woba_using_speedangle bat_speed swing whiff inplay bunt strikes miss_distance ivb'.split(); P=[];W=[]
for y in (2024,2025,2026):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=cols,low_memory=False) for f in glob.glob(f'/root/b3-audit/cache/pitches-{y}-*.tsv.gz')],ignore_index=True)
    for c in cols:
        if c not in('events','pitch_type','stand','p_throws'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d=d[d.bunt!=1]; ev=d.events.fillna('').astype(str); pa=d.woba_denom.eq(1)&ev.ne(''); w=d.woba_value.fillna(0).where(pa,0.); xw=np.where(pa,np.where((d.inplay==1)&d.estimated_woba_using_speedangle.notna(),d.estimated_woba_using_speedangle,w),0.)
    g=pd.DataFrame(dict(id=d.batter,pa=pa*1.,w=w,xw=xw,K=ev.str.startswith('strikeout')*1.)).groupby('id').sum(); g['y']=y; P.append(g.reset_index())
    s=d[(d.swing==1)&d.plate_x.notna()&d.release_speed.notna()].copy(); s['y']=y; s['s']=np.where(s.stand=='R',-1,1)*s.plate_x; s['h']=(s.plate_z-s.sz_bot)/(s.sz_top-s.sz_bot); s['zn']=(s.plate_x.abs()<=.83)&s.h.between(-.07,1.07); W.append(s)
P=pd.concat(P); W=pd.concat(W,ignore_index=True); W['whiff']=(W.whiff==1)*1.
key=[W.pitch_type,pd.cut(W.s,[-9,-1.2,-.7,-.23,.23,.7,1.2,9]),pd.cut(W.h,[-9,-.3,0,.33,.66,1,1.3,9]),pd.cut(W.release_speed,[0,78,84,88,92,95,98,120]),W.strikes==2]
e=W.groupby(key,observed=True).whiff.transform('mean'); n=W.groupby(key,observed=True).whiff.transform('size'); W=W[n>=40]; W['r']=W.whiff-e
W['half']=W.game_pk%2; W['bs']=W.bat_speed.where(W.bat_speed>=50); W['md']=W.miss_distance.where(W.whiff==1)
G=W.groupby(['batter','y']); a=pd.DataFrame(dict(n=G.size(),miss=100*G.whiff.mean(),adj=100*G.r.mean(),bs=G.bs.mean(),md=G.md.mean(),zc=100*(1-W[W.zn].groupby(['batter','y']).whiff.mean()))).reset_index()
for h in (0,1): a=a.merge(100*W[W.half==h].groupby(['batter','y'])[['whiff','r']].mean().rename(columns={'whiff':f'm{h}','r':f'a{h}'}).reset_index() if False else (100*W[W.half==h].groupby(['batter','y'])[['whiff','r']].mean()).rename(columns={'whiff':f'm{h}','r':f'a{h}'}).reset_index(),on=['batter','y'])
a=a.merge(P,left_on=['batter','y'],right_on=['id','y']); a['wOBA']=a.w/a.pa; a['xwOBA']=a.xw/a.pa; a['Kp']=100*a.K/a.pa; F=a[a.pa>=350].dropna().copy()
sb=lambda x,z:2*x.corr(z)/(1+x.corr(z)); print(len(F),'split-half misses',round(sb(F.m0,F.m1),2),'adjusted',round(sb(F.a0,F.a1),2))
b=np.polyfit(F.bs,F.adj,1); F['pure']=F.adj-np.polyval(b,F.bs); print('adj misses per mph',b[0].round(2))
b2=F.copy(); b2['y']+=1; M=F.merge(b2,on=['batter','y'],suffixes=('','0')); print('year to year',{c:round(M[c].corr(M[c+'0']),2) for c in ('Kp','miss','zc','adj','pure','md','bs')}, len(M))
print(F[['Kp','miss','zc','adj','pure','md','bs','wOBA','xwOBA']].corr().round(2))
print('misses percentiles, 350+',F.miss.quantile([0,.01,.05,.5,.95,.99,1]).round(1).to_dict(),'zone contact',F.zc.quantile([0,.01,.05,.5,.95,1]).round(1).to_dict())
a['g']=pd.cut(a.miss,[0,15,20,25,30,35,40,70]); 
A=a[a.pa>=50]; print(A.groupby('g',observed=True).agg(hitters=('pa','size'),reg=('pa',lambda x:(x>=350).sum()),regshare=('pa',lambda x:(x>=350).mean()),bs=('bs','mean'),w=('w','sum'),pa=('pa','sum')).assign(wOBA=lambda t:t.w/t.pa).round(3))
print(F.groupby(pd.cut(F.miss,[0,15,20,25,30,35,60]),observed=True).agg(n=('pa','size'),bs=('bs','mean'),minbs=('bs','min'),wOBA=('wOBA','mean'),xw=('xwOBA','mean'),K=('Kp','mean'),under=('wOBA',lambda x:(x<.310).mean())).round(3))
A=a[a.pa>=50].dropna(); 
for n,l,h in (('under 25',0,25),('25-30',25,30),('30-35',30,35),('over 35',35,99)):
    for m,k in (('slow',A.bs<71),('mid',A.bs.between(71,74)),('fast',A.bs>=74)):
        q=A[k&A.miss.between(l,h)]; print(n,m,len(q),'wOBA %.3f xwOBA %.3f'%(q.w.sum()/q.pa.sum(),q.xw.sum()/q.pa.sum()),'regular %.2f'%(q.pa>=350).mean())
X=np.column_stack([np.ones(len(F)),F.bs-71,F.miss-24,(F.miss-24)**2]); c=np.linalg.lstsq(X,1000*F.xwOBA,rcond=None)[0]; r=1000*F.xwOBA-X@c; s=np.sqrt(np.diag(np.linalg.inv(X.T@X))*r.var()); print('xwOBA on bat, misses, misses^2',c.round(2),s.round(2))
