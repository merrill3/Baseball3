# 4b15c's gates that gates18b.py doesn't read, one screen: launch by height, balls at 50+ by height, soft contact, side fouled, exit speed, whole spreads.   SCR=.. PIT=.. python3 score15c.py ARM:901-904[,ARM..] [full]
#   MLB 2024 to 2026 (prep15c.py's sw.pkl). In play over the plate (within .9 ft of the middle) as heightslope.py and highcurve.py. Side fouled: score21.py's reading (by type and eight height bands, over the plate: fouls hit at over 30 degrees against under 0; weighted by our swings); an arm with .s16 is read by launch as MLB's is, an older one by the bat's side (its fouls have no launch).
import sys,os,json,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); S=os.environ['SCR']; sys.path[:0]=[H+'/../r24-04b19']
from lib19 import ours,PIT; T='FF SI FC SL ST CU CH FS'.split(); HB=[1.5,2,2.5,2.9,3.2,3.6]; HC=HB+[4.2]; QS=[10,25,50,75,90]; RB=1.45/12
def band(z,bot,top): v=np.maximum(bot-z,z-top); k=np.where(v>.3,0,np.where(v>0,1,np.where(v>-.3,2,3))); return np.where(z>(bot+top)/2,k,7-k)
def mlb():
    d=pd.read_pickle(S+'/m/sw.pkl'); d=d[d.plate_x.notna()&d.plate_z.notna()&d.sz_top.notna()]; la=d.launch_angle.values; f=d.foul.values==1
    return pd.DataFrame(dict(t=d.t.map({k:i for i,k in enumerate(T)}).values,z=d.plate_z.values,px=d.plate_x.values,s=d.strikes.values,wh=d.whiff.values==1,foul=f,ip=d.inplay.values==1,ev=d.launch_speed.values,la=la,up=f&(la>30),dn=f&(la<0),k=band(d.plate_z.values,d.sz_bot.values-RB,d.sz_top.values+RB),y=d.y.values))
def arm(n,r):
    a,b=map(int,r.split('-')); K=list(range(a,b+1)); d=ours(n,K); f=d.foul.values; off=d.raw.values; up,dn=f&(off<0),f&(off>0)
    if os.path.exists(f'{PIT}/{n}-{a}.s16'):
        L=np.full(len(d),np.nan); o=0
        for s in K: q=np.fromfile(f'{PIT}/{n}-{s}.s16','<f4').reshape(-1,8); L[o+q[:,0].astype(int)]=q[:,3]; o+=int((d.seed==s).sum())
        up,dn=f&(L>30),f&(L<0)
    return pd.DataFrame(dict(t=d.t.values,z=d.z.values,px=d.px.values,s=d.k.values,wh=d.whiff.values,foul=f,ip=d.inplay.values,ev=d.ev.values,la=d.la.values,up=up,dn=dn,k=band(d.z.values,1.6,3.5),y=d.seed.values))
def read(d):
    r={}; b=d[d.ip&d.la.notna()&d.ev.notna()]; p=b[b.px.abs()<.9]; q=p[p.z.between(1.5,3.6)]; r['slope']=np.array([np.polyfit(x.z,x.la,1)[0] for _,x in q.groupby('t')]); r['pop']=100*(b.la>=50).mean(); r['soft']=100*(b.ev<60).mean(); r['ev']=b.ev.mean(); r['hard']=100*(b.ev>=95).mean(); r['110']=100*(b.ev>=110).mean(); r['gb']=100*(b.la<10).mean(); r['evq']=np.percentile(b.ev,[1,5,10,25,50,75,90,95,99])
    r['poph']=100*np.array([[(x.la>=50).mean() for x in [p[(p.t==i)&(p.z>=u)&(p.z<v)]]][0] for i in(0,3,5,6) for u,v in zip(HC,HC[1:])]).reshape(4,6)
    r['Q']=np.array([np.percentile(x.la,QS) if len(x)>20 else [np.nan]*5 for i in range(8) for u,v in zip(HB,HB[1:]) for x in [p[(p.t==i)&(p.z>=u)&(p.z<v)]]]); r['n']=np.array([((p.t==i)&(p.z>=u)&(p.z<v)).sum() for i in range(8) for u,v in zip(HB,HB[1:])])
    g=b.groupby('t'); r['la']=g.la.mean().values; r['lsd']=g.la.std().values; r['evt']=g.ev.mean().values-b.ev.mean(); r['popt']=100*g.la.apply(lambda x:(x>=50).mean()).values; r['softt']=100*g.ev.apply(lambda x:(x<60).mean()).values; r['hardt']=100*g.ev.apply(lambda x:(x>=95).mean()).values
    c=d[~d.wh]; r['miss']=100*d.groupby('t').wh.mean().values; r['foul']=100*c.groupby('t').foul.mean().values; r['missall']=100*d.wh.mean(); r['foulall']=100*c.foul.mean(); r['fouls']=100*c.groupby('s').foul.mean().values
    o=d[d.px.abs()<=.83]; i=o.t.values*8+o.k.values; B=lambda m:np.bincount(i[m.values],minlength=64); r['N']=B(o.wh|True); u,w=B(o.up),B(o.dn); r['side']=np.where(u+w>=60,100*u/np.maximum(1,u+w),np.nan); r['mk']=100*B(o.wh)/np.maximum(1,r['N']); r['fk']=100*B(o.foul)/np.maximum(1,B(~o.wh)); return r
def main():
    f=S+'/m/score15c.pkl'
    if not os.path.exists(f): m=mlb(); pd.to_pickle(dict(all=read(m),y25=read(m[m.y==2025])),f)
    M=pd.read_pickle(f); R={}
    for a in sys.argv[1].split(','): n,r=a.split(':'); R[n]=read(arm(n,r))
    m=M['all']; print('MLB 2025: 50+ %.2f, under 60 %.2f, exit %.2f, 95+ %.1f'%tuple(M['y25'][k] for k in('pop','soft','ev','hard'))); gap=lambda r,k:(lambda w:np.nansum(w*np.nan_to_num(abs(r[k]-m[k])))/w.sum())(np.where((r['N']>=300)&np.isfinite(m['side'])&np.isfinite(r['side']),r['N'],0))
    print('%-6s 50+ %% (9.8-10.8) | under 60 (<5) | side fouled (<8) | exit (86.9-92.3) | 95+ | 110+ | grounders | misses, by height | fouls of contact, by height; at 0, 1, 2 strikes'%'')
    for n,r in [('MLB',m)]+list(R.items()): print('%-6s %5.2f | %5.2f | %5.2f | %5.2f | %4.1f | %4.2f | %4.1f | %5.2f, %4.2f | %5.2f, %4.2f; %s'%(n,r['pop'],r['soft'],gap(r,'side'),r['ev'],r['hard'],r['110'],r['gb'],r['missall'],gap(r,'mk'),r['foulall'],gap(r,'fk'),' '.join('%.1f'%v for v in r['fouls'])))
    rows=lambda t,k,f='%6.1f':[print('%-28s'%(t if i==0 else '')+'%-5s'%n+' '.join(f%v for v in r[k])) for i,(n,r) in enumerate([('MLB',m)]+list(R.items()))]
    print(' '*33+' '.join('%6s'%t for t in T)); [rows(*x) for x in(('launch a foot (within 3)','slope'),('mean launch','la'),('launch spread','lsd'),('exit less the average','evt','%+6.2f'),('50+, %','popt'),('under 60, %','softt'),('95+, %','hardt'),('misses, %','miss'),('fouls of contact, %','foul'))]; print('exit at 1 5 10 25 50 75 90 95 99'); rows('','evq')
    print('50+ % at 1.5-2-2.5-2.9-3.2-3.6-4.2 ft (within 5 points)'); [print('  %-3s'%t+'%-5s'%n+' '.join('%5.1f%s'%(v,'*' if n!='MLB' and abs(v-w)>5 else ' ') for v,w in zip(r['poph'][i],m['poph'][i]))) for i,t in enumerate(('FF','SL','CU','CH')) for n,r in [('MLB',m)]+list(R.items())]
    print('launch at the 10 25 50 75 90th by type and height, average gap in degrees (weighted by MLB\'s balls):'); [print('  %-5s'%n+' '.join('%5.1f'%v for v in np.average(abs(r['Q']-m['Q']),axis=0,weights=m['n']))+'  worst cell of 1,500+ MLB balls: %s'%(lambda e:'%s %.1f ft, %+.0f at the %dth'%(T[e[0]//5],HB[e[0]%5],(r['Q']-m['Q'])[e],QS[e[1]]))(np.unravel_index(np.nanargmax(np.where(m['n'][:,None]>1500,abs(r['Q']-m['Q']),0)),(40,5)))) for n,r in R.items()]
    if 'full' in sys.argv:
        for n,r in R.items(): print(n,'launch at the 10 25 50 75 90th, ours / MLB'); [print('  %-3s %.1f '%(T[c//5],HB[c%5])+' '.join('%4.0f'%v for v in r['Q'][c])+' / '+' '.join('%4.0f'%v for v in m['Q'][c])) for c in range(40)]
    if 'side' in sys.argv:
        for n,r in R.items(): print(n,'fouls hit under the ball, %, MLB/ours, from over the top to under the bottom'); [print('  '+T[i]+' '+' '.join('%3.0f/%3.0f'%(a,b) for a,b in zip(m['side'][i*8:i*8+8],r['side'][i*8:i*8+8]))) for i in range(8)]
if __name__=='__main__': main()
