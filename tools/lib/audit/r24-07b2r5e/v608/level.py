# 608, after the seasons (nothing played again): E4's +1.25: the habit, or the flies each arm happened to get? Every fly of both arms asked with both arms' asks (each man's own seconds and error as recorded; how cleanly it was caught, which the recorder misses, averaged over).  Then who is asked on an infielder's catch.   python3 -W ignore level.py > out/level.txt
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../r24-07b2r']
from both import *
z=np.linspace(-4,4,81); W=np.exp(-z*z/2); W/=W.sum(); Z=.33*z
A={k:json.load(open(H+'/out/asks-%s.json'%k)) for k in ('a8','h8')}
def ask(d,k): return np.array([A[k]['%d,%d,%d'%(min(int(i),9),max(-10,min(10,int(-x))),int(o))] for i,x,o in zip(d.inn,d['diff'],d.outs)])
for nm,S,D,AR in (('579 to 584',(579,580,581,582,583,584),'/root/w/r86',('a8','h8')),('104 to 107',(104,105,106,107),'/root/w/r83',('a8','h8'))):
    print('seasons',nm); T={}; X={}
    for a in AR:
        d=runs(a,S,D); d=d[(d.err==0)&~d.park.isin(OUT)&(d.kind==1)&(d.frm==3)]; X[a]=d; o=d[(d.pos>=7)].copy(); went=((o.end>=4)|(o.end==0))*1.
        P={k:(((o.est.values[:,None]+Z)>=ask(o,k)[:,None])*W).sum(1) for k in A}; b=((o['diff']<=-3)&(o.inn>=4)).values; T[a]=(went.values,P,o.seed.values,b)
        f=lambda v:'%.2f (behind 3+ %.1f, others %.1f)'%(100*v.mean(),100*v[b].mean(),100*v[~b].mean()); print('  flies of %s [%d]: went %s | told with a8\'s ask %s | with h8\'s %s | h8\'s ask less a8\'s, same flies %+.2f'%(a,len(o),f(went.values),f(P['a8']),f(P['h8']),100*(P['h8']-P['a8']).mean()))
    by=lambda v:np.array([100*(v['h8'][2]==s).mean()*0+100*v['h8'][1]['a8'][v['h8'][2]==s].mean()-100*v['a8'][1]['a8'][v['a8'][2]==s].mean() for s in S]); m=by(T); r=np.array([100*(T['h8'][0]-T['h8'][1]['h8'])[T['h8'][2]==s].mean()-100*(T['a8'][0]-T['a8'][1]['a8'])[T['a8'][2]==s].mean() for s in S])
    print('  h8 less a8: %+.2f = other flies and runners %+.2f (%.2f) + the habit on its own flies %+.2f + the draws %+.2f (%.2f); by counting two arms\' tries differ by luck %.2f'%(100*T['h8'][0].mean()-100*T['a8'][0].mean(),m.mean(),m.std(ddof=1)/len(S)**.5,100*(T['h8'][1]['h8']-T['h8'][1]['a8']).mean(),r.mean(),r.std(ddof=1)/len(S)**.5,100*np.sqrt(2*.82*.18/len(T['a8'][0]))))
    if S[0]>500:
        for a in AR: i=X[a][X[a].pos<7]; q=i.thr>0; s=i.est-ask(i,a); print('  %s, infielder\'s catches, third: %d; asked %d (%.0f of 100); never asked, a pop-up %d; seconds to spare past the ask, of those asked: middle %.1f, most %.2f; went %d | caught 180 ft up: %d, asked %d'%(a,len(i),q.sum(),100*q.mean(),(i.sk==7).sum(),s[q].median(),s[q].max(),((i.end>=4)|(i.end==0)).sum(),(i.dist>=180).sum(),(q&(i.dist>=180)).sum()))
        for a in AR: i=X[a][(X[a].pos<7)&(X[a].sk==7)&(X[a].thr==0)]; s=i.est-ask(i,a); print('  %s, pop-ups he is never asked on: %d; would have gone by the clock: %d (%.0f a league season, before his error and the catch\'s luck)'%(a,len(i),(s>0).sum(),(s>0).sum()/len(S)))
R=pd.read_pickle('/root/w9/m.pkl'); m=R[(R.frm==3)&(R.outs<2)&(R.pos<7)&R.y.isin([2024,2025,2026])&(R.la>=10)&R.events.isin(['double_play','sac_fly_double_play'])&(R.end==0)]; h=m.des.str.contains('out at home',case=False,na=False); print('\nMLB, infielder\'s catch, the runner on third out in a double play: %d; thrown out at home %d'%(len(m),h.sum())); print('\n'.join('   '+str(x)[:200] for x in m[h].des.head(6)))
