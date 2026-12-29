# 7b2h9 part 5: who is left out for having no sprint speed or few runs; and whether slow chops by fast batters are bunts or half swings in disguise.   python3 -I -W ignore left9.py   -> out/left.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib9 import *
print('balls without a speed',int(Q.v.isna().sum()),'of',len(Q),'| hits of 100: without %.1f, with %.1f; infield hits %.1f %.1f'%(100*Q[Q.v.isna()].hit.mean(),100*Q[Q.v.notna()].hit.mean(),100*Q[Q.v.isna()].inh.mean(),100*Q[Q.v.notna()].inh.mean()))
print('runs behind a batter\'s speed, by ball, 10 25 50 75 90:',pc(Q.runs.dropna()),'| balls by batters of under 10, 30, 50 runs, of 100:',*['%.1f'%(100*(Q.runs<k).mean()) for k in (10,30,50)])
s=pd.read_pickle('/root/w/r9-MLB.pkl')
for k in (0,30,100,150): print('slope, batters of %d runs or more: hits %s infield %s n %d'%(k,sl(s[s.runs>=k],'hit'),sl(s[s.runs>=k],'inh'),(s.runs>=k).sum()))
z=s.assign(c=(s.la<-30)&(s.ev<70)); qs=np.quantile(s.v,[.2,.8]); c=z[z.c]
print('\nslow chops (under -30, under 70 mph): bat speed read of 100, and 10 25 50 75 90 of it; under 50 mph of 100')
for n,q in (('slowest fifth',c.v<qs[0]),('middle',(c.v>=qs[0])&(c.v<qs[1])),('fastest fifth',c.v>=qs[1])):
    e=c[q]; print('  %-14s n %d, read %.1f, %s, under 50 mph %.1f; by year'%(n,len(e),100*e.bat_speed.notna().mean(),pc(e.bat_speed.dropna(),'%.0f'),100*(e.bat_speed<50).mean()),*['%.1f'%(100*(e[e.y==y].bat_speed<50).mean()) for y in YS])
a=c[c.bat_speed>=55]; print('  the slope on them: all %s; swings of 55 mph or more %s (n %d); by year'%(sl(c,'hit'),sl(a,'hit'),len(a)),*[sl(a[a.y==y],'hit') for y in YS]); a=c[c.v>=qs[1]]; print('  hits of 100 for the fastest fifth: all %.1f, swings of 55 up %.1f, slower or unread %.1f'%(100*a.hit.mean(),100*a[a.bat_speed>=55].hit.mean(),100*a[~(a.bat_speed>=55)].hit.mean()))
b=pd.read_pickle('/root/w/bb.pkl'); b=b[b.bunt&(b.home_team!='COL')].merge(Q[['y','batter','v']].dropna().drop_duplicates(['y','batter']),on=['y','batter']); print('\nbunts left out by the text: %d a season; hits of 100 %.0f; of the fastest fifth %d a season'%(len(b)/3,100*b.hit.mean(),(b.v>=qs[1]).sum()/3))
# more speed, same man: the years of one batter against each other
w=s.groupby(['batter','y']).agg(v=('v','first'),r=('r_inh','mean'),rh=('r_hit','mean'),n=('hit','size')).reset_index(); w=w[w.n>=60]; g=w.groupby('batter'); w=w[g.y.transform('size')>=2].copy(); g=w.groupby('batter')
for c,nm in (('r','infield hits'),('rh','all hits')): dv=w.v-g.v.transform('mean'); dr=100*(w[c]-g[c].transform('mean')); b1=(w.n*dv*dr).sum()/(w.n*dv*dv).sum(); e=np.sqrt((w.n**2*dv**2*(dr-b1*dv)**2).sum())/(w.n*dv*dv).sum(); print('the same batter, a faster year against a slower one: %s %.2f (%.2f) a ft/s (%d batter-seasons; his speed moves %.2f sd)'%(nm,b1,e,len(w),dv.std()))
