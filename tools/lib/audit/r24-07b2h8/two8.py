# 7b2h8, part 1 again: the catcher and pitcher with bands joined, each year alone, with errors of the count; the batter's speed in thirds; and what MLB's record is made of.   python3 -I -W ignore two8.py ARM ..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib8 import *; import glob
A=['MLB']+sys.argv[1:]; D={n:(real() if n=='MLB' else toss(n+'-v')) for n in A}; W=(('30-50',(0,1)),('50-70',(2,3)),('70-95',(4,5))); G3=(('C',(2,)),('P',(1,)),('3B',(5,)),('1B',(3,)),('2B SS',(4,6)))
def one(x,p): h=x[x.pos.isin(p)]; n=len(h); m=h.hit.mean() if n else np.nan; return '%3.0f %3.0f (%2.0f)'%(100*n/max(1,len(x)),100*m,100*np.sqrt(m*(1-m)/n)) if n>=12 else '%3.0f   . (%2d)'%(100*n/max(1,len(x)),n)
print('A. SHARE, HITS of 100 when he has it (its error, from the balls\' number; ours three draws a ball): 2024 | 2025 | 2026')
for lo in (-30,-45):
    for wn,w in W:
        for g,p in G3:
            for n in A: d=D[n]; d=d[(d.la<lo)&d.band.isin(w)]; print('under %d %s %-6s %-4s '%(lo,wn,g,n)+' | '.join(one(d[d.y==y],p) for y in YS))
v=D['MLB'].v.dropna(); c=np.quantile(v,[1/3,2/3]); print('\nB. BY THE BATTER\'S SPEED in thirds (cut at %.1f %.1f ft/s), under -30, under 70 mph: hits of 100; the slope, hits a ft/s (error)'%tuple(c))
def slope(x): 
    x=x.dropna(subset=['v']); 
    if len(x)<60: return '    .'
    a=x.v-x.v.mean(); b=(a*x.hit).sum()/(a*a).sum(); return '%5.2f (%.2f)'%(100*b,100*np.sqrt(((x.hit-x.hit.mean()-b*a)**2).mean()/(a*a).sum()))
for g,p in (('all',range(1,10)),)+G3:
    for n in A:
        d=D[n]; d=d[(d.band<4)&d.pos.isin(p)]; t=pd.cut(d.v,[0,*c,99],labels=False); print('%-6s %-4s %s | slope %s | by year %s'%(g,n,f0([100*d.hit[t==k].mean() for k in range(3)],'%4.1f'),slope(d),' '.join(slope(d[d.y==y]) for y in YS)))
m=D['MLB']; print('\nC. WHAT MLB\'S COUNT IS MADE OF')
b=pd.concat([pd.read_csv(f,low_memory=False,usecols='game_pk at_bat_number events des hit_location launch_angle launch_speed hc_x home_team'.split()) for f in glob.glob('/root/w/bip/*.csv')]).drop_duplicates(['game_pk','at_bat_number']); b=b[~b.des.fillna('').str.contains(r'\bbunt')&(b.launch_angle<-30)]
k=b[b.launch_speed.between(30,94.99)&(b.home_team!='COL')]; print('   balls under -30, 30 to 95 mph, no bunt, not Denver: %d; no fielder %d; no mark %d; in the tables %d. Slower than 30 mph %d, 95 up %d'%(len(k),k.hit_location.isna().sum(),k.hc_x.isna().sum(),len(m),(b.launch_speed<30).sum(),(b.launch_speed>=95).sum()))
N={'pitcher':1,'catcher':2,'first baseman':3,'second baseman':4,'third baseman':5,'shortstop':6}; t=k.des.fillna('').str.extract(r'(pitcher|catcher|first baseman|second baseman|third baseman|shortstop)')[0].map(N); j=t.notna()&k.hit_location.notna(); h=k.events.eq('single')
for nm,s in (('hits',j&h),('the rest',j&~h)): print('   the play\'s text names the same fielder first as the file, %s: %.1f of 100 of %d'%(nm,100*(t[s]==k.hit_location[s]).mean(),s.sum())+' | by the file\'s fielder P C 1B 2B 3B SS '+f0([100*(t[s&(k.hit_location==q)]==q).mean() for q in range(1,7)]))
for q,g in ((5,'3B'),(3,'1B'),(4,'2B'),(6,'SS')):
    x=m[(m.pos==q)&(m.how==1)]; a,c_=np.hypot(x.cx,x.cy),x.r_; print('   %s, plays joined alone to Savant\'s tracked list %d of %d: feet from home tracked %s, by the mark %s; mark less track %s'%(g,len(x),(m.pos==q).sum(),pc(a),pc(c_),pc(c_-a)))
