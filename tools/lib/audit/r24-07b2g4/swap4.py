# 7b2g4 part 2 again: today's rule on MLB's low balls and on ours, fair and foul; then ours with MLB's own inputs put in one at a time (ranks kept inside hand, kind and speed).   ERR=3.8 python3 -W ignore swap4.py
from lawd2 import *; E=float(os.environ.get('ERR','3.8')); M=mlb(); Z=M[M.yr<2026]; m=lowMLB(); m['ad']=true(m,'ad',E,3); m['aa']=true(m,'aa',E*.95,4); m=m[m.yr<2026].reset_index(drop=True); m['la']=m.la+np.random.default_rng(1).uniform(-.5,.5,len(m)); m['lost']=inp(m)['lost']; x=lowOURS(); x['lost']=inp(x)['lost']; PP=1.938*x.path.values
UK=np.array([-90,-60,-45,-30,-20,-10,0,10,25.]); 
def frontw(d): u=np.clip(d.la-d.aa,-90,25); return 1/(1+np.exp(-(np.interp(u,UK,[6,1.7,-.7,5,5,5,3.9,2.2,1.7])-2.71*(d['lost']-.2)*5)))
w=np.random.default_rng(5).random(len(m))<frontw(m)
def say(n,d,p,keep=None,show=True):
    k=(abs(p)<=45)&(True if keep is None else keep)&(d.ev>=85).values; o=[]
    for R in (True,False): i=k&(d.R==R).values; z=sel(Z,'low','85 up',R).land; o.append((off(p[i],z),H(p[i])-H(z),np.quantile(p[i],Q5)-np.quantile(z,Q5)))
    print('%-46s right %3.0f left %3.0f'%(n,o[0][0],o[1][0])+(' | R %s | L %s'%(T(o[0][1],'%+3.0f'),T(o[1][1],'%+3.0f')) if show else '')+' | 10..90 R %s L %s'%(T(o[0][2],'%+.1f'),T(o[1][2],'%+.1f')),flush=True); return o
print('of 1,000 hard low balls in the wrong 5 degrees; bins from the other way to the pull side'); say('MLB\'s swings, today\'s rule',m,law(ST0,inp(m),draws(len(m))),w); z0=draws(len(x),8); say('ours as played',x,x.land.values); say('ours, today\'s rule',x,law(ST0,inp(x),z0,PP)); say('  the same with no Swing Path part',x,law(ST0,inp(x),z0))
kd=lambda d:d.t.map({0:0,1:0,2:1,3:2,4:2,5:2,6:3,7:3}).values; mw=m[w]
def put(c,by):   # ours' column c given MLB's quantiles inside cells of `by`
    y=x[c].values.copy(); a,b=by(x),by(mw); 
    for g in np.unique(a):
        i=np.flatnonzero(a==g); s=mw[c].values[b==g]
        if len(s)>60: r=(np.argsort(np.argsort(y[i]))+.5)/len(i); y[i]=np.quantile(s,r)
    return y
ev=lambda d:np.digitize(d.ev,[70,85,95]); B1_=lambda d:d.pr.values*100+kd(d)*10+ev(d); sz=lambda d:np.digitize(d.ins,[-.5,-.1,.35])*3+np.digitize(d.z,[1.9,2.5]); B2=lambda d:d.pr.values*10000+d.t.values*1000+sz(d)*10+(d.ev>=85)
def with_(cs,by): y=x.copy(); [y.__setitem__(c,put(c,by)) for c in cs]; return y
print()
for n,cs,by in (('bat\'s direction MLB\'s, by pair, kind, speed',['ad'],B1_),('  by pair, type, place',['ad'],B2),('climb MLB\'s',['aa'],B1_),('launch MLB\'s',['la'],B1_),('launch and climb MLB\'s',['la','aa'],B1_),('speed lost MLB\'s',['lost'],B1_),('side MLB\'s',['ins'],B1_),('direction, launch, climb, lost',['ad','la','aa','lost'],B1_)):
    y=with_(cs,by); q=inp(y); q['lost']=y['lost'].values; say(n,y,law(ST0,q,z0,PP))
print('\ninputs of the hard low balls, 10 25 50 75 90, MLB (error %.1f off, fronted) | ours'%E)
for R in (True,False):
    for c in ('ad','aa','la','lost','ins','ev'): a=mw[(mw.R==R)&(mw.ev>=85)][c]; b=x[(x.R==R)&(x.ev>=85)][c]; print('  %s %-4s %s sd %.2f | %s sd %.2f'%('R' if R else 'L',c,T(a.quantile(Q5),'%.2f'),a.std(),T(b.quantile(Q5),'%.2f'),b.std()))
    a,b=mw[(mw.R==R)&(mw.ev>=85)],x[(x.R==R)&(x.ev>=85)]; cr=['ad','aa','la','lost','ins']; print('     ties (correlations) ad-aa ad-la ad-lost ad-ins aa-la: MLB',T([a[i].corr(a[j]) for i,j in (('ad','aa'),('ad','la'),('ad','lost'),('ad','ins'),('aa','la'))],'%+.2f'),'| ours',T([b[i].corr(b[j]) for i,j in (('ad','aa'),('ad','la'),('ad','lost'),('ad','ins'),('aa','la'))],'%+.2f'))
