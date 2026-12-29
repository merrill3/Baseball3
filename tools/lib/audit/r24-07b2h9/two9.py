# 7b2h9 part 2: what else moves with adapt; how our infield hits come about; errors and double plays; the seconds to first; chops, and the control against 648.   python3 -I -W ignore two9.py ARM ..   (after one9.py: /root/w/r9-*.pkl)   -> out/two.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib9 import *
A=['MLB']+sys.argv[1:]; S={a:pd.read_pickle('/root/w/r9-%s.pkl'%a) for a in A}
ev=Q[['ab','events']].drop_duplicates('ab').set_index('ab').events
for a,d in S.items():
    if a=='MLB': d['dp']=d.events.isin(['grounded_into_double_play','double_play'])*1; d['fc']=0
    else: d['dp']=(d.code==5)*1
def line(n,f): print('| %s | '%n+' | '.join(f(S[a]) for a in A)+' |')
print('## Levels, of 100: infield hits by who | errors | double plays of chances (man on first, under two out)'); print('| | '+' | '.join(A)+' |'); print('|---'*(len(A)+1)+'|')
for y in (YS,(2024,),(2025,),(2026,)):
    k=lambda d:d.y.isin(y)
    for p in (1,2,3,4,5,6): line('%s hits of 100 of his %s'%(PN[p],y if len(y)==1 else 'all'),lambda d:'%.1f n%d'%(100*d[k(d)&(d.pos==p)].inh.mean(),(k(d)&(d.pos==p)).sum()))
    line('all hits %s'%(y,),lambda d:'%.2f'%(100*d[k(d)].hit.mean())); line('errors %s'%(y,),lambda d:'%.2f'%(100*d[k(d)].err.mean())); line('double plays %s'%(y,),lambda d:'%.2f'%(100*d[k(d)&(d.f1==1)&(d.outs<2)].dp.mean()))
print('\n## Slopes on errors and double plays, one kind of ball')
for a in A: d=S[a]; resid(d,('err',)); z=d[(d.f1==1)&(d.outs<2)].copy(); resid(z,('dp',)); print(a,'errors',sl(d,'err'),'| double plays',sl(z,'dp'),'| by year',*[sl(z[z.y==y],'dp') for y in YS])
print('\n## Ours: infield hits by how: 1 stopped it and threw, 2 knocked down (always a hit), 3 had past the infield. Of 100 low balls; slope of each')
for a in A[1:]:
    d=S[a]
    for h in (1,2,3): d['h%d'%h]=((d.inh==1)&(d.how==h))*1
    resid(d,('h1','h2','h3')); print(a,' '.join('how%d %.2f slope %s'%(h,100*d['h%d'%h].mean(),sl(d,'h%d'%h)) for h in (1,2,3)))
    for e in ((0,60),(60,70),(70,80),(80,90),(90,98),(98,125)): z=d[(d.ev>=e[0])&(d.ev<e[1])]; print('   %d-%d'%e,' '.join('how%d %.2f slope %s'%(h,100*z['h%d'%h].mean(),sl(z,'h%d'%h)) for h in (1,2,3)))
print('\n## Chops (under -30, 30 up to 95 mph): slope all hits under 70 mph raw as 648 read it, and one kind; hits a season; who has them at 30-50 mph')
for a in A:
    d=S[a]; c=d[(d.la<-30)&(d.ev>=30)&(d.ev<95)]; s=c[c.ev<70]; z=c[c.ev<50]; print(a,'raw',sl(s,'hit',True),'one kind',sl(s,'hit'),'by year',*[sl(s[s.y==y],'hit') for y in YS],'| hits a season %.0f of %.0f'%(c.hit.sum()/3,len(c)/3),'| 30-50',' '.join('%s %.0f,%.0f'%(PN[p],100*(z.pos==p).mean(),100*z[z.pos==p].hit.mean()) for p in range(1,7)))
print('\n## Seconds to first by the batter\'s speed: MLB\'s 90-ft splits (all runs home to first at full effort), by side; ours by arrive()')
s=pd.concat([pd.read_csv('/root/w/lb/split-%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in YS]); s['v']=s.merge(pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in YS])[['player_id','y','sprint_speed']],on=['player_id','y'],how='left').sprint_speed.values
for y in (YS,)+tuple((k,) for k in YS):
    z=s[s.y.isin(y)&s.v.notna()]
    for b in 'RL': q=z[z.bat_side==b]; print(y,b,len(q),'slope %.4f s a ft/s'%np.polyfit(q.v,q.seconds_since_hit_090,1)[0],'at 27.5: %.2f'%np.polyval(np.polyfit(q.v,q.seconds_since_hit_090,1),27.5),'left over sd %.3f'%np.std(q.seconds_since_hit_090-np.polyval(np.polyfit(q.v,q.seconds_since_hit_090,1),q.v)))
h=pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in YS]); h=h[h.hp_to_1b.notna()&(h.competitive_runs>=50)]; print('home to first on the sprint page (50 runs or more): slope %.4f, at 27.5 %.2f, n %d'%(*[f(np.polyfit(h.sprint_speed,h.hp_to_1b,1)) for f in (lambda p:p[0],lambda p:np.polyval(p,27.5))],len(h)))
d=S[A[1]]; w=d[(d.tb>2)&(d.tb<7)]
for b,n in ((True,'R'),(False,'L')): z=w[w.R==b]; p=np.polyfit(z.v,z.tb,1); print('ours',n,'slope %.4f at 27.5 %.2f'%(p[0],np.polyval(p,27.5)))
