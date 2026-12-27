# 7b2f, 1.4 (cause A, and the chosen few): where MLB's infielders stand by the hitter, plate appearance by plate appearance (Savant, nobody on; 540 hitters' seasons): the spread within a hitter and between hitters, sideways and in depth, and what the engine draws; and the map by thirds of how much a hitter pulls his grounders.   python3 -W ignore spots.py
from lib import *; import json,glob; from multiprocessing import Pool
def one(f):
    y,i,h=os.path.basename(f)[:-5].split('-'); o=[]
    for q in json.load(open(f))['positionData'] or []:
        if q['pos_id'] in '3456' and q['group_runners_on_cd']=='0' and q.get('start_pos_x') not in (None,''): o.append((y,int(i),h,int(q['pos_id']),float(q['start_pos_x']),float(q['start_pos_y'])))
    return o
if __name__=='__main__':
    with Pool(4) as P: d=pd.DataFrame(sum(P.map(one,sorted(glob.glob('/root/w/hp/*.json')),chunksize=8),[]),columns='y i R pos x yy'.split())
    print('rows',len(d),'grid',sorted(d.x.unique())[:5]); d['a']=np.degrees(np.arctan2(d.x,d.yy)); d['r']=np.hypot(d.x,d.yy); L=pd.read_pickle('/root/w/lowT.pkl'); g=L[(L.la<10)&(L.y<2026)].copy(); g['pull']=np.where(g.R,-g.p,g.p); g['R']=g.stand; pl=g.groupby(['batter','R']).pull.agg(['mean','size']); pl=pl[pl['size']>=60]['mean']
    print('side pos | mean degrees, feet | one SD sideways in feet: all; within a hitter (10 ft rounding taken out); between hitters | in depth: all; within; between | degrees a degree of pull, r'); N={3:'1B',4:'2B',5:'3B',6:'SS'}
    for R in 'RL':
        for p in (3,4,5,6):
            q=d[(d.R==R)&(d.pos==p)].copy(); m=q.a.mean(); rm=q.r.mean(); q['t']=rm*np.radians(q.a-m); q['e']=q.r-rm; k=q.groupby(['y','i']); w=lambda c:max(0,(k[c].var()*(k.size()-1)).sum()/(k.size()-1).sum()-8.33)**.5; b=lambda c:np.average((k[c].mean()-q[c].mean())**2,weights=k.size())**.5; al=lambda c:max(0,q[c].var()-8.33)**.5
            h=k.a.mean().reset_index(); h['pull']=[pl.get((i,R),np.nan) for i in h.i]; h=h.dropna(); s=np.polyfit(h.pull,h.a,1)[0]
            print(R,N[p],'| %6.1f %5.0f | %4.1f %4.1f %4.1f | %4.1f %4.1f %4.1f | %+.2f, %+.2f'%(m,rm,al('t'),w('t'),b('t'),al('e'),w('e'),b('e'),s,np.corrcoef(h.pull,h.a)[0,1]))
    print('\nouts of 100 by tracked direction, bases empty, 80 mph up, launch -15 to 10, by thirds of how much the hitter pulls his grounders (even balls only for the ranking, odd ones read)'); g=g[(g.b==0)&(g.ev>=80)&(g.la>=-15)]; ev=np.arange(len(g))%2==0; r=g[ev].groupby(['batter','R']).pull.mean(); n=g[ev].groupby(['batter','R']).size(); r=r[n>=25]
    z=g[~ev].copy(); z['t']=[r.get(k,np.nan) for k in zip(z.batter,z.R)]; z=z.dropna(subset=['t']); f=lambda v:' '.join('%4.0f'%x if x==x else '   .' for x in v)
    for R in 'RL':
        q=z[z.R==R]; c=pd.qcut(q.t,3,labels=False,duplicates='drop'); print(R,'      from',f(D[:-1]))
        for i,n in enumerate(('pulls least','middle','pulls most')): u=q[c==i]; k=pd.cut(u.p,D,labels=False); e=(100.*u.out).groupby(k).mean().reindex(range(16)); print('  %-11s'%n,f(e.where(u.groupby(k).size().reindex(range(16))>=30)),'| all %.1f'%(100*u.out.mean()))
