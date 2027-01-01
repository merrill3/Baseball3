# 7b2g4d (737) part 3: bat speed by depth, and depth's effect on exit speed at held bat speed, pitch speed and turn.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib737 import *
d=them(); o=us(); bips(o,d); c=cuts(d); o=o[~o.high].reset_index(drop=True)
for q in (d,o): q['b']=band(q,c); q['M']=1.23*q.bs+.2116*q.mph; q['keep1']=1-q.lost
def slope(q,v='bs',inside=True):
    m=q[(q.dep>c[1])&(q.dep<c[4])]; f=lambda m:np.polyfit(m.dep,m[v],1)[0]
    if inside: n=m.groupby('who')[v].transform('size'); m=m[n>=150].copy(); g=m.groupby('who'); m['dep']-=g.dep.transform('mean'); m[v]-=g[v].transform('mean')
    y=[f(m[m.y==k]) for k in sorted(m.y.unique())]; return '%+.3f (%.3f)'%(f(m),np.std(y,ddof=1)/np.sqrt(len(y)))
for nm,sel in (('all touched',lambda q:q.la>-99),('in play',lambda q:q.fair),('in play, under 10',lambda q:q.fair&(q.la<10)),('in play, 95 up',lambda q:q.fair&(q.ev>=95)),('90 mph up, within .5 foot',lambda q:(q.mph>=90)&q.ins.abs().lt(.5))):
    print('\n%s: bat speed 10 50 90 by band, deepest first; mph an inch over the middle bands'%nm)
    for w,q in (('MLB',d),('ours',o)): q=q[sel(q)]; print('  %-5s'%w,' | '.join(T(np.percentile(q.bs[q.b==j],[10,50,90]),'%.1f') for j in range(6)),'| all %s, inside hitters %s'%(slope(q,inside=False),slope(q)))
print('\nexit speed by band, in play: move from band 4, in all = the bat and pitch + how squarely')
for lo,hi,n in LG:
    for w,q in (('MLB',d),('ours',o)):
        q=q[q.fair&(q.la>=lo)&(q.la<hi)]; g=q.groupby('b'); M,K=g.M.mean(),g.keep1.mean(); e=g.ev.mean(); k0=K.mean(); print('  %-9s %-5s ev'%(n,w),T(e,'%.1f'),'| bat and pitch',T((M-M[3])*k0,'%+.1f'),'| squarely',T((K-K[3])*M.mean(),'%+.1f'))
def held(q,y,turn=True): # band effects at held cells, band 4 as zero
    k=pd.MultiIndex.from_arrays([np.round(q.bs/3),np.round(q.mph/4)]+([np.round(q.u/5)] if turn else [])); k=pd.factorize(k)[0]; X=np.column_stack([(q.b==j)*1. for j in (0,1,2,4,5)]+[q[y].values.astype(float)]); m=pd.DataFrame(X).groupby(k).transform('mean').values; X=X-m; r=np.linalg.lstsq(X[:,:5],X[:,5],rcond=None)[0]; return np.insert(r,3,0)
print('\nshare 95 up (of 100) and speed lost by band against band 4, in play: raw | bat and pitch speed held | and the turn held')
for lo,hi,n in LG:
    for w,q in (('MLB',d),('ours',o)):
        q=q[q.fair&(q.la>=lo)&(q.la<hi)].copy(); q['h']=100.*(q.ev>=95); r=q.groupby('b')[['h','lost']].mean(); 
        for v,f in (('h','%+.1f'),('lost','%+.3f')): print('  %-9s %-5s %-5s'%(n,w,v),T(r[v]-r[v][3],f),'|',T(held(q,v,False),f),'|',T(held(q,v),f))
print('\nturn (attack less launch), spread about its cell of depth band, and mean, in play under 10')
for w,q in (('MLB',d),('ours',o)): q=q[q.fair&(q.la<10)]; print('  %-5s'%w,' | '.join('%.1f %.1f'%(-q.u[q.b==j].mean(),q.u[q.b==j].std()) for j in range(6)),'| climb',T([q.aa[q.b==j].mean() for j in range(6)]))
