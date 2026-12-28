# 7b2g2 part 2: homers: the balls we hit, how far they fly, the fences they meet. Fair balls of the seasons of the read against MLB's.   python3 -W ignore homers.py [2026]
from g2 import *; import glob; M=real(); m=M[(M.c==2)&M.ev.notna()&M.la.notna()].copy(); m['hr']=(m.events=='home_run')*1.; m['f']=np.where(m.R,-1,1)*m.p; m['pull']=m.p; m['dist']=pd.to_numeric(m.hit_distance_sc,errors='coerce'); nsw={'MLB':len(M)}
def pit(a):
    o=[]
    for s in SEEDS:
        for f in sorted(glob.glob('/root/w/ours/%s-%d.d/pitches*.gz'%(a,s))): d=pd.read_csv(f,sep='\t',usecols='game_pk events description launch_speed launch_angle hit_distance_sc spray home_team stand type'.split(),low_memory=False); d=d[d.home_team!='MTL']; o.append(d[(d.type=='X')&d.launch_speed.notna()].assign(yr=s))
    d=pd.concat(o,ignore_index=True); return pd.DataFrame(dict(ev=d.launch_speed,la=d.launch_angle,f=d.spray,R=d.stand=='R',pull=np.where(d.stand=='R',-1,1)*d.spray,hr=(d.events=='home_run')*1.,dist=pd.to_numeric(d.hit_distance_sc,errors='coerce'),home_team=d.home_team,yr=d.yr))
A={'MLB':m[['ev','la','f','R','pull','hr','dist','home_team','yr']],'m9':pit('m9'),'r1':pit('r1')}; [print(n,'fair balls %d, homers of 100 %.2f, distance known %.0f, homers\' distance 10 50 90 %s, sprays 10 50 90 %s'%(len(D),100*D.hr.mean(),100*D.dist.notna().mean(),T(D[D.hr==1].dist.quantile([.1,.5,.9]),'%.0f'),T(D[D.la>20].pull.quantile([.1,.5,.9]),'%.0f'))) for n,D in A.items()]
be=[0,88,92,95,97.5,100,102.5,105,107.5,110,125]; bl=[-90,16,20,24,28,32,36,40,45,90]; bp=[-90,-30,-15,0,15,30,90]
for D in A.values(): D['ce']=np.digitize(D.ev,be); D['cl']=np.digitize(D.la,bl); D['cp']=np.digitize(D.pull.clip(-60,60),bp)
C=['ce','cl','cp']; G={n:D.groupby(C).hr.agg(['mean','size']) for n,D in A.items()}
print('\n## homers of 100 fair: the balls\' part and the flight\'s and fences\' part (cells of speed, launch, direction; both orders averaged)')
for n in ('m9','r1'):
    a,b=G['MLB'].align(G[n],join='outer'); w0,w1=a['size'].fillna(0)/a['size'].sum(),b['size'].fillna(0)/b['size'].sum(); r0,r1=a['mean'],b['mean']; r0,r1=r0.fillna(r1),r1.fillna(r0); 
    print('  %s: %+.2f in all = the balls %+.2f, the rate at the same ball %+.2f'%(n,100*((w1*r1).sum()-(w0*r0).sum()),50*((w1-w0)*(r0+r1)).sum(),50*((r1-r0)*(w0+w1)).sum()))
    for c,ed in zip(C,(be,bl,bp)): x=50*((w1-w0)*(r0+r1)).groupby(level=c).sum(); y=50*((r1-r0)*(w0+w1)).groupby(level=c).sum(); print('     by %s %s: balls %s | rate %s'%({'ce':'speed','cl':'launch','cp':'direction, pull +'}[c],ed,T(x.values,'%+.2f'),T(y.values,'%+.2f')))
H=lambda D:D[(D.ev>=95)&D.la.between(20,40)]
print('\n## hard flies (95 up, 20 to 40): share of 100 fair; homers of 100 of them; distance, middle'); [print('  %s %.2f; %.1f; %.0f | by direction (pull + 30 up, 15 30, 0 15, -15 0, -30 -15, under): share %s; homers %s; distance %s'%(n,100*len(H(D))/len(D),100*H(D).hr.mean(),H(D).dist.median(),T([100*(H(D).cp==i).mean() for i in range(6,0,-1)],'%.0f'),T([100*H(D)[H(D).cp==i].hr.mean() for i in range(6,0,-1)],'%.1f'),T([H(D)[H(D).cp==i].dist.median() for i in range(6,0,-1)],'%.0f'))) for n,D in A.items()]
print('\n## the flight alone: distance at the same ball, ours less MLB\'s (ft), by speed and launch; direction within 45')
for n in ('m9',):
    for (l1,l2) in ((16,20),(20,24),(24,28),(28,32),(32,36),(36,40),(40,45)):
        o=[]
        for e1,e2 in zip(be[3:-1],be[4:]):
            q=[]
            for D in (A['MLB'],A[n]): x=D[D.ev.between(e1,e2)&D.la.between(l1,l2)&(D.pull.abs()<=45)]; q.append((x.dist.median(),x.dist.quantile(.9)-x.dist.quantile(.1),100*x.hr.mean(),len(x)))
            o.append('%+4.0f %+4.0f %+5.1f'%(q[1][0]-q[0][0],q[1][1]-q[0][1],q[1][2]-q[0][2]) if min(q[0][3],q[1][3])>60 else '     .        ')
        print('  launch %d to %d | %s'%(l1,l2,' | '.join(o)))
print('  (each: middle, 10-to-90 spread, homers of 100; speeds from %s)'%be[3:-1])
print('\n## the fences alone: homers of 100 by distance and direction in the field (left -45 to right 45)'); fd=[-45,-30,-15,0,15,30,45]; dd=[330,345,360,375,390,405,420,440]
for a,b in zip(fd,fd[1:]): print('  %+d to %+d '%(a,b)+' | '.join('%s %s'%(n,T([100*D[(D.la>20)&D.f.between(a,b)&D.dist.between(u,v)].hr.mean() for u,v in zip(dd,dd[1:])],'%5.0f')) for n,D in A.items() if n!='r1'))
print('\n## where our 95 up balls go by launch, of 100 fair'); [print('  %s %s'%(n,T([100*((D.ev>=95)&(D.cl==i)).mean() for i in range(1,10)],'%5.2f'))) for n,D in A.items()]
pk=A['m9'].groupby('home_team').hr.mean()*100; pm=A['MLB'].groupby('home_team').hr.mean()*100; print('\nparks: homers of 100 fair 0 25 50 75 100: m9 %s | MLB %s'%(T(pk.quantile([0,.25,.5,.75,1]),'%.2f'),T(pm.quantile([0,.25,.5,.75,1]),'%.2f')))
