# 7b2f6f (583), 1: the balls alone: where low balls go, MLB's pitch files (an infielder's ball read off his mark put right, prep43) against our seasons on g4, by side, pitcher's hand and speed; no Savant point; and how far batters differ.   python3 -W ignore balls.py [YEARS=2026]
from lib66 import *; import glob
m=real(YR); c=pd.read_pickle('/root/w/ctx.pkl').set_index('ab'); m['ph']=m.ab.map(c.p_throws); o=season43('g4',(545,546,547))
P=[]
for s in (545,546,547): d=pd.concat([pd.read_csv(p,sep='\t',usecols=['p_throws','inplay','launch_speed','launch_angle','spray'],low_memory=False) for p in sorted(glob.glob('/root/w/r8/g4-%d/pitches-*'%s))]); d=d[pd.to_numeric(d.inplay,errors='coerce')==1]; k=[(pd.to_numeric(d[x],errors='coerce')*10).round() for x in ('launch_speed','launch_angle','spray')]; P.append(pd.DataFrame(dict(seed=s,e=k[0],l=k[1],s=k[2],ph=d.p_throws)).drop_duplicates(['seed','e','l','s'],keep=False))
P=pd.concat(P); o=o.merge(P,on=['seed','e','l','s'],how='left') if 'e' in o else o; print(YR,'low balls: MLB %d (Denver out), ours %d, pitcher known %.0f of 100'%(len(m),len(o),100*o.ph.notna().mean()))
q=[5,10,25,50,75,90,95]; E=np.arange(-45,46,5)
def two(t,a,b):
    if min(len(a),len(b))<800: return
    A,B_=np.percentile(a.q,q),np.percentile(b.q,q); print('  %-26s MLB %s | ours less MLB %s | n %d %d'%(t,f5(A,'%+5.1f'),f5(B_-A,'%+4.1f'),len(a),len(b)))
    h=lambda d:np.histogram(np.clip(d.q,-44.9,44.9),E)[0]/len(d)*100
    if 'every' in t: print('     share by 5 degrees from -45: MLB %s\n                             ours %s'%(f5(h(a),'%4.1f'),f5(h(b),'%4.1f')))
for R in (True,False):
    for t,k in (('every ball',lambda d:d.ev>0),('every ball 85 up',lambda d:d.ev>=85),('98 up',lambda d:d.ev>=98),('85 up v R',lambda d:(d.ev>=85)&(d.ph=='R')),('85 up v L',lambda d:(d.ev>=85)&(d.ph=='L'))): two('%s bat, %s'%('LR'[R],t),m[(m.R==R)&k(m)],o[(o.R==R)&k(o)])
print('batters: sd of their true mean direction, degrees (100 low balls up; split by odd and even balls), and 10 50 90 of the pull')
for n,d in (('MLB',m),('ours',o)):
    d=d[d.batter.notna()].copy(); d['pl']=np.where(d.R,-d.q,d.q); d['key']=d.batter.astype(int)*10+d.R+(d.seed*1e9 if 'seed' in d else d.y*1e9); d['h']=d.groupby('key').cumcount()%2; g=d.groupby('key').pl.agg(['mean','size']); g=g[g['size']>=100]; u=d[d.key.isin(g.index)].groupby(['key','h']).pl.mean().unstack(); cv=np.cov(u[0],u[1])[0,1]; print('  %-4s %d batter seasons: %.1f | means %s'%(n,len(g),max(cv,0)**.5,f5(np.percentile(g['mean'],[10,50,90]),'%+.1f')))
