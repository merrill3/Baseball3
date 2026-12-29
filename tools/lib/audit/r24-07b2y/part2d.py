# 7b2y part 2: how far fielders differ, beside chance alone; does it last; who isn't in it; and the scorers. Ours beside.   python3 -I -W ignore part2d.py > out/part2d.txt   (after part2a.py)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib645 import *
from scipy.optimize import minimize
from scipy.special import betaln,gammaln
R=np.random.default_rng(645); g=pd.read_pickle('/root/w/g.pkl'); og=pd.read_pickle('/root/w/g645.pkl'); og['F']=og.k.eq('first')&og.E.eq('F'); og['T']=og.k.eq('first')&og.E.eq('T'); og['hands']=og.hands.astype(float)
def bb(k,n):
    """mean and true sd over mean, beta-binomial by likelihood; the rise in log likelihood over all alike"""
    k,n=k.values.astype(float),n.values.astype(float); L=lambda a,b:(betaln(k+a,n-k+b)-betaln(a,b)).sum(); p0=k.sum()/n.sum(); L0=(k*np.log(p0)+(n-k)*np.log(1-p0)).sum()
    r=minimize(lambda v:-L(np.exp(v[0])*np.exp(v[1]),np.exp(v[1])),[np.log(p0/(1-p0)),np.log(200)],method='Nelder-Mead',options=dict(maxiter=600)); a,b=np.exp(r.x[0]+r.x[1]),np.exp(r.x[1]); m=a/(a+b); return m,np.sqrt(m*(1-m)/(a+b+1))/m,max(0,-r.fun-L0)
def spread(d,c,lab,mn=100,yrs=True):
    s=d.groupby(['fid','y'])[c].agg(['sum','size']); s=s[s['size']>=mn]
    if len(s)<15: return None
    k,n=s['sum'],s['size']; m,cv,dl=bb(k,n); p=k.sum()/n.sum(); obs=((k/n-p)**2*n).sum()/n.sum(); sim=[]
    for _ in range(1000): z=R.binomial(n.values.astype(int),p); q=z.sum()/n.sum(); sim.append(((z/n.values-q)**2*n.values).sum()/n.sum())
    sim=np.array(sim); boot=[bb(*(lambda t:(t['sum'],t['size']))(s.iloc[R.integers(0,len(s),len(s))]))[1] for _ in range(30)]
    a=s.reset_index(); b=a.assign(y=a.y-1); w=a.merge(b,on=['fid','y']); rr='-'
    if yrs and len(w)>=20: x,z=w.sum_x/w.size_x if False else w['sum_x']/w['size_x'],w['sum_y']/w['size_y']; e=1/np.sqrt(len(w)-3); rr='%.2f (%.2f) on %d pairs'%(np.corrcoef(x,z)[0,1],e,len(w))
    v=(m*(1-m)/n).mean(); rel=(m*cv)**2/((m*cv)**2+v)
    print('  %-14s fielder-seasons %3d, a mean %4.0f chances; spread seen %.1f of 1,000, by chance alone %.1f (95 of 100 under %.1f)%s; true spread over the mean %.2f (%.2f); a year on: %s, the most a lasting gift could show %.2f'%(lab,len(s),n.mean(),1000*np.sqrt(obs),1000*np.sqrt(sim.mean()),1000*np.sqrt(np.quantile(sim,.95)),' **' if obs>np.quantile(sim,.95) else '',cv,np.std(boot),rr,rel)); return s
print('L. Between fielders (100 chances in a season or more); ** past what 95 of 100 leagues of equals show')
for c,lab in (('F','fumbles'),('T','wild throws')):
    print(lab,', MLB')
    for p in (3,4,5,6): spread(g[(g.pos==p)&((c=='F')|~g.F)],c,PN[p])
    print(lab,', ours')
    for p in (3,4,5,6): spread(og[(og.pos==p)&((c=='F')|~og.F)],c,PN[p],yrs=False)
print('\nwhat lasts from one season to the next, first to short together (each man\'s rate over his position\'s, less 1; the mean product over his pairs of seasons, 50 chances or more in each; its root is the lasting spread over the mean)')
for c,lab in (('F','fumbles'),('T','wild throws'),('B','both')):
    d=g[g.pos.between(3,6)].assign(B=lambda d:d.F|d['T']); s=d.groupby(['fid','pos','y'])[c].agg(['sum','size']).reset_index(); m=d.groupby('pos')[c].mean(); s=s[s['size']>=50]; s['z']=s['sum']/s['size']/s.pos.map(m)-1
    w=s.merge(s.assign(y=s.y-1),on=['fid','pos','y']); v=np.sqrt(w.size_x*w.size_y) if 'size_x' in w and not callable(w.size_x) else np.sqrt(w['size_x']*w['size_y']); x=(w.z_x*w.z_y).values; v=np.asarray(v,float); e=np.average(x,weights=v); bs=[np.average(x[i],weights=v[i]) for i in (R.integers(0,len(x),len(x)) for _ in range(500))]; q=np.quantile(bs,[.16,.84]); rt=lambda a:np.sign(a)*np.sqrt(abs(a)); print('   %-12s %.2f (between %.2f and %.2f two times of three) on %d pairs'%(lab,rt(e),rt(q[0]),rt(q[1]),len(w)))
print('\nour Hands: the multiplier on every chance, over the fielder-seasons of 100 chances: mean, sd over mean, least and most')
for p in (1,3,4,5,6): s=og[og.pos==p].groupby(['fid','y']).hands.agg(['mean','size']); s=s[s['size']>=(100 if p>1 else 20)]; print('  ',PN[p],'%.2f, %.2f, %.2f to %.2f [%d]'%(s['mean'].mean(),s['mean'].std()/s['mean'].mean(),s['mean'].min(),s['mean'].max(),len(s)))
print('\nfumblers and wild throwers, are they the same men? correlation of the two rates over fielder-seasons (100 or more), each less its position\'s mean'); s=g[g.pos.between(3,6)].groupby(['fid','y','pos']).agg(F=('F','mean'),T=('T','mean'),n=('F','size')); s=s[s.n>=100]; z=s-s.groupby('pos').transform('mean'); print('   MLB %.2f (%.2f)'%(z.F.corr(z['T']),1/np.sqrt(len(z)-3)))
print('\nwho isn\'t in it: errors (fumbles and wild throws) of 1,000 grounders, by how many he had there that season')
for p in (4,5,6):
    q=g[g.pos==p]; n=q.groupby(['fid','y']).F.transform('size'); e=q.F|q['T']; print('  ',PN[p],'; '.join('%d to %d: %.1f (%.1f) [%d men]'%(a,b,1000*e[(n>=a)&(n<b)].mean(),1000*np.sqrt(e[(n>=a)&(n<b)].mean()/((n>=a)&(n<b)).sum()),q[(n>=a)&(n<b)].groupby(['fid','y']).ngroups) for a,b in ((1,30),(30,100),(100,200),(200,900))))
print('   regulars (200 or more) in 2024 and 2025: errors of 1,000 of those who kept the job the next year (100 or more) and those who lost it')
for p in (4,5,6):
    q=g[g.pos==p].assign(e=lambda d:d.F|d['T']); s=q.groupby(['fid','y']).e.agg(['sum','size']).reset_index(); nx=s.assign(y=s.y-1)[['fid','y','size']].rename(columns={'size':'next'}); s=s[(s['size']>=200)&(s.y<2026)].merge(nx,on=['fid','y'],how='left').fillna({'next':0}); k=s.next>=100; print('  ',PN[p],' '.join('%s %.1f (%.1f) [%d]'%(l,1000*s[m]['sum'].sum()/s[m]['size'].sum(),1000*np.sqrt(s[m]['sum'].sum())/s[m]['size'].sum(),m.sum()) for l,m in (('kept',k),('lost',~k))))
# --- scorers
print('\nM. Scorers: errors that lost the out, on the ground, by park (30 parks)'); g['e1']=g.k.eq('first'); g['away']=(g.h==0); 
def parks(d,c,lab,mn=300):
    s=d.groupby('home_team')[c].agg(['sum','size']); s=s[s['size']>mn]; m,cv,dl=bb(s['sum'],s['size']); print('  %-60s mean %.1f of 1,000; true spread between parks over the mean %.2f; least and most %.1f %.1f'%(lab,1000*m,cv,1000*(s['sum']/s['size']).min(),1000*(s['sum']/s['size']).max())); return s
s0=parks(g,'e1','all'); parks(g[g.away],'e1','the home club fielding'); sv=parks(g[~g.away],'e1','the visitors fielding (not the home club\'s hands)'); 
q=g[g.e1|(g.hit&(g.pos<=6))]; parks(q,'e1','the line itself: errors of errors and infield hits'); parks(q[~q.away],'e1','... the visitors fielding',50)
yy=q.groupby(['home_team','y']).e1.mean().unstack(); print('   the line, a park a year on: %.2f and %.2f'%(yy[2024].corr(yy[2025]),yy[2025].corr(yy[2026])))
r=(sv['sum']/sv['size']).rank(); lo,hi=set(r[r<=15].index),set(r[r>15].index)
print('   rows made again in the 15 parks that charge fewest and the 15 that charge most (by visitors\' errors)')
j=pd.read_pickle('/root/w/j645.pkl')
for lab,m in (('third fumbles',(g.pos==5,'F')),('short fumbles',(g.pos==6,'F')),('second fumbles',(g.pos==4,'F')),('third throws, out lost or on a hit',(g.pos==5,'T')),('short throws',(g.pos==6,'T')),('second throws',(g.pos==4,'T')),('pitcher throws',(g.pos==1,'T')),('fumbles under 80 mph',((g.ev0<80)&g.pos.between(3,6),'F')),('fumbles 95 and over',((g.ev0>=95)&g.pos.between(3,6),'F'))):
    q=g[m[0]]; print('    %-36s few %.1f   most %.1f'%(lab,1000*q[q.home_team.isin(lo)][m[1]].mean(),1000*q[q.home_team.isin(hi)][m[1]].mean()))
