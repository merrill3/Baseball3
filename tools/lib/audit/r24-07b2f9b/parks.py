# 7b2f9 (651), part 1: written less tracked, park by park and year by year; beside it each record less the bat's prediction.   python3 -I -W ignore parks.py
import pandas as pd,numpy as np
j=pd.read_pickle('/root/w/jb.pkl'); q=j[(j.pos<7)&(j.launch_angle<10)&(j.mph>=60)&~j.bunt&j.wp.notna()&((j.wp-j.tp).abs()<=25)].copy(); q['d']=q.wp-q.tp; q['thru']=(q.hit==1)&(q.pos_>=7); q=q[(q.hit==0)|q.thru]; N={3:'1B',4:'2B',5:'3B',6:'SS'}
q['cell']=q.pos.astype(str)+q.stand+q.thru.astype(int).astype(str); q['mid']=(q.wp+q.tp)/2
def res(z,c,by):   # less a line in the mean of the two readings, cell by cell, year by year (so a year's level doesn't make a park's)
    o=pd.Series(0.,z.index)
    for _,g in z.groupby(['cell','y']):
        X=np.c_[np.ones(len(g)),g.mid/10,(g.mid/10)**2] if by else np.ones((len(g),1)); o[g.index]=g[c]-X@np.linalg.lstsq(X,g[c],rcond=None)[0]
    return o
q['e']=res(q,'d',1); r=np.random.default_rng(1)
b=q[q.attack_direction.notna()&q.plate_x.notna()&q.release_speed.notna()&(q.mph>=75)&(q.launch_angle>-20)].copy()
def F(z): la,ev,ad,px=z.launch_angle/10,(z.mph-90)/10,z.attack_direction/10,z.plate_x; return np.c_[np.ones(len(z)),la,la**2,ev,ev**2,la*ev,px,z.plate_z,z.release_speed/10,px*la,ad,ad**2,ad*px,ad*la,ad*ev]
b['B']=0.
for _,g in b.groupby('cell'): b.loc[g.index,'B']=F(g)@np.linalg.lstsq(F(g),g.mid,rcond=None)[0]   # foretells the mean of the two, so it leans to neither
b['tb'],b['wb']=b.tp-b.B,b.wp-b.B; b['eT'],b['eW']=res(b,'tb',0),res(b,'wb',0); b['eD']=res(b,'d',0)
def spread(z,c,D=200):   # the true spread of park means: by games (sum and count), chance = the parks' names dealt again among the year's games
    g=z.groupby(['y','game_pk','home_team'])[c].agg(['sum','size']).reset_index(); o=[]
    for y,h in list(g.groupby('y'))+[('all',g)]:
        k,nm=pd.factorize(h.home_team); f=lambda k:(np.bincount(k,h['sum'])/np.bincount(k,h['size'])); w=np.bincount(k,h['size']); v=lambda m:np.average((m-np.average(m,weights=w))**2,weights=w)
        a=v(f(k)); s=np.array([v(f(r.permutation(k))) for _ in range(D)]); o.append((y,a**.5,s.mean()**.5,max(0,a-s.mean())**.5,(s<a).mean()*100,f(k),nm))
    return o
def carry(z,c):   # a park's lean the next year, clubs whose park stayed
    p=z.groupby(['home_team','y'])[c].mean().unstack().dropna(); n=[(a,b_) for a,b_ in ((2024,2025),(2025,2026))]; return ' '.join('%.2f'%p[a].corr(p[b_]) for a,b_ in n)
def line(n,z,c):
    if len(z)<1500: print('  %-34s n %d, too few'%(n,len(z))); return
    s=spread(z,c); print('  %-34s n %6d | %s | r to the next year %s'%(n,len(z),'  '.join('%s: %.2f, chance %.2f, true %.2f (%.0f)'%(y,a,ch,t,p) for y,a,ch,t,p,_,_ in s),carry(z,c)))
print('spread between the 30 home parks of the mean, degrees: as counted, by chance, true (share of 200 deals below it)')
print('WRITTEN LESS TRACKED, less its level for infielder, side, result and direction')
line('everything',q,'e'); line('outs and errors',q[~q.thru],'e'); line('hits through',q[q.thru],'e')
for p in (5,6,4,3):
    for s in 'RL': line('outs %s v %s'%(N[p],s),q[~q.thru&(q.pos==p)&(q.stand==s)],'e')
print('AGAINST THE BAT, the same balls (75 mph up, bat read)')
for n,z in (('outs and errors',b[~b.thru]),('hits through',b[b.thru]),('all',b)):
    for c,t in (('eD','written less tracked'),('eT','tracked less the bat'),('eW','written less the bat')): line(n+': '+t,z,c)
p=b.groupby('home_team')[['eT','eW','eD']].mean(); print('park means over three years: written-less-tracked with written-less-bat r %.2f; with tracked-less-bat r %.2f'%(p.eD.corr(p.eW),p.eD.corr(p.eT)))
P=q.groupby('home_team').e.agg(['mean','std','size']); P=P.join(q.pivot_table(index='home_team',columns='y',values='e')).join(b.groupby('home_team')[['eT','eW']].mean()).sort_values('mean'); print('park by park: mean of written less tracked (less its level), sd, balls, 2024 2025 2026, tracked less bat, written less bat'); print(P.round(2).to_string())
print('mean by infielder and side, outs (degrees; the park spread, 10th to 90th):')
for p_ in (5,6,4,3): print('  ',N[p_],'  '.join('%s %+.1f (sd %.1f; 10 25 50 75 90: %s; parks %+.1f to %+.1f)'%(s,z.d.mean(),z.d.std(),' '.join('%+.0f'%v for v in np.percentile(z.d,[10,25,50,75,90])),*np.percentile(z.groupby('home_team').d.mean(),[10,90])) for s in 'RL' for z in [q[~q.thru&(q.pos==p_)&(q.stand==s)]]))
