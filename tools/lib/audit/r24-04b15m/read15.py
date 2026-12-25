# One or more arms on the same loose leagues side by side: strikeouts, fouls by count, hits by kind, and direction against MLB.   SCR=.. python3 read15.py ARM,ARM.. FROM-TO     (error of the paired change beside, from two seasons up)
import sys,os,json; import numpy as np; sys.path.insert(0,os.environ['R']+'/tools/lib/audit/r24-04b8'); from lib8 import rec
S=os.environ['SCR']; A=sys.argv[1].split(','); a,b=map(int,sys.argv[2].split('-')); X=range(a,b+1)
def one(A,s):
    d=rec(S+'/pit',A,[s]); L=json.load(open(f'{S}/pit/{A}-{s}.json'))['line']; n=len(d['s']); sw=d['sw']; con=sw&~d['wh']; fo=con&~d['ip']; o={}
    o['runs']=L['league.runs']; o['strikeouts %']=L['league.k_pct']; o['walks %']=L['league.bb_pct']; o['misses, % of swings']=100*d['wh'][sw].mean(); o['fouls, % of pitches']=100*fo.mean(); o['fouls, % of contact']=100*fo[con].mean(); o['foul tip, 2 strikes']=np.nan
    for k in range(3): m=con&(d['s']==k); o[f'fouls of contact, {k} strikes']=100*fo[m].mean()
    for i,t in enumerate('FF SI FC SL ST CU CH FS'.split()): o['fouls of contact, '+t]=100*fo[con&(d['t']==i)].mean()
    r=np.where(d['sl'],-d['px'],d['px']); r=-d['u']; ins=(-d['u']); o['fouls of contact, inside half less outside']=100*(fo[con&(d['u']<0)].mean()-fo[con&(d['u']>0)].mean())
    q=np.fromfile(f'{S}/pit/{A}-{s}.bip','<f4').reshape(-1,17); ev,la,c=q[:,0],q[:,1],q[:,5].astype(int); h=c>=8; g=L.get('league.hr'); T=n and 4860; k=np.digitize(la,[10,25,50.0001])
    o['balls in play a team-game']=len(q)/4860; o['doubles']=L['league.doubles']; o['triples']=L['league.triples']; o['homers']=L['league.hr']; o['BABIP']=1000*(h&(c!=11)).sum()/(c!=11).sum()
    for i,m in enumerate(('grounders','liners','flies','pop-ups')): o['hits, '+m]=1000*h[k==i].mean(); o['share, '+m]=100*(k==i).mean()
    o['hits, choppers']=1000*h[la<-20].mean(); o['hits, grounders 75-90']=1000*h[(k==0)&(ev>=75)&(ev<90)].mean(); o['hits, grounders 90-100']=1000*h[(k==0)&(ev>=90)&(ev<100)].mean(); o['hits, flies under 75']=1000*h[(k==2)&(ev<75)].mean(); o['hits, flies 75-90']=1000*h[(k==2)&(ev>=75)&(ev<90)].mean()
    o['mean exit speed']=ev.mean(); o['95+ %']=100*(ev>=95).mean(); o['mean launch']=la.mean()
    for i,m in enumerate(('0-75','75-90','90-100','100+')): o['ground balls '+m+' %']=100*((k==0)&(np.digitize(ev,[75,90,100])==i)).mean()
    o['double plays']=L.get('league.gidp',np.nan)
    return o
ML={'fouls, % of pitches':18.1}
R={x:[one(x,s) for s in X] for x in A}
print('%-42s'%'','  '.join('%16s'%x for x in A))
for k in R[A[0]][0]:
    v={x:np.array([r[k] for r in R[x]]) for x in A}
    if np.isnan(v[A[0]]).all(): continue
    b0=v[A[0]]; print('%-42s'%k,'%9.3f       '%b0.mean(),'  '.join('%9.3f %+6.3f(%.3f)'%(v[x].mean(),(v[x]-b0).mean(),(v[x]-b0).std(ddof=1)/len(b0)**.5 if len(b0)>1 else 0) for x in A[1:]))
