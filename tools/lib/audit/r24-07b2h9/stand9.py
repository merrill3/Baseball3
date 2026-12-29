# 7b2h9 part 4: where MLB's infielders stand by the batter's sprint speed (every plate appearance on the positioning pages, 10 ft squares; batter-seasons of 100 balls in play from a side), by side and men on; and by outs, from the starts listed with fielded balls; and where they pick a ball up.   python3 -I -W ignore stand9.py   -> out/stand.txt
import sys,os,json,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib9 import *; from multiprocessing import Pool
def one(f): y,b,s=os.path.basename(f)[:-5].split('-'); return [(int(y),int(b),s,int(z['pos_id']),int(z['group_runners_on_cd']),float(z['start_pos_x']),float(z['start_pos_y'])) for z in json.load(open(f))['positionData'] or [] if z['pos_id'] in '3456' and z.get('start_pos_x') not in (None,'')]
if __name__=='__main__':
    with Pool(3) as P: d=pd.DataFrame(sum(P.map(one,sorted(glob.glob('/root/w/hp/*.json')),chunksize=20),[]),columns='y batter stand pos on x yy'.split())
    d['r']=np.hypot(d.x,d.yy); d['a']=np.degrees(np.arctan2(d.x,d.yy))   # a square's number is its middle here (the pages' own averages: third, nobody on, -72.9 98.0 and -50.3 113.2 against the squares' -72.8 98.0 and -50.2 113.1)
    bb=pd.read_pickle('/root/w/bb.pkl'); bb['g']=(bb.launch_angle<10)&~bb.bunt; k=['y','batter','stand']; bb['bu']=bb.bunt*1.; sd=np.where(bb.stand=='R',-1,1); bb['pull']=np.where(bb.g,bb.wp*sd,np.nan); bb['ge']=bb.launch_speed.where(bb.g)
    F=bb[~bb.bunt].groupby(k).agg(ev=('launch_speed','mean'),e90=('launch_speed',lambda v:v.quantile(.9)),ge=('ge','mean'),pull=('pull','mean'),gb=('g','mean'),n=('g','size')).join(bb.groupby(k).agg(bu=('bu','mean'),bn=('bu','sum'))).reset_index(); V=Q[['y','batter','v']].dropna().drop_duplicates(['y','batter'])
    g=d.groupby(k+['pos','on']).agg(r=('r','mean'),a=('a','mean'),near=('r',lambda v:(v<100).mean()),m=('r','size')).reset_index().merge(V,on=['y','batter']).merge(F,on=k); print('batter-seasons from a side',g.drop_duplicates(k).shape[0],'plate appearances',int(g[g.pos==5].m.sum()))
    qs=np.quantile(g.drop_duplicates(k).v,[.2,.4,.6,.8]); print('fifths of speed cut at',np.round(qs,1)); g['f']=np.digitize(g.v,qs)
    w=lambda z,c:np.average(z[c],weights=z.m)
    def reg(z,cols,c):
        X=np.c_[np.ones(len(z)),z.v,z[cols].values if cols else np.zeros((len(z),0))]; W=np.sqrt(z.m.values)[:,None]; r=np.random.default_rng(1); ids=pd.factorize(z.batter)[0]; f=lambda i:np.linalg.lstsq(X[i]*W[i],z[c].values[i]*W[i,0],rcond=None)[0][1]; idx=[np.flatnonzero(ids==j) for j in range(ids.max()+1)]; return f(np.arange(len(z))),np.std([f(np.concatenate([idx[j] for j in r.integers(0,len(idx),len(idx))])) for _ in range(100)])
    KC=['e90','ge','pull','gb']
    print('\n## Feet from home (middle of each man-average), by fifth of batter speed, slow to fast; slope in ft a ft/s raw; and with how he hits taken out (hard-hit speed, grounders\' speed, pull, grounder share)')
    for p in (5,3,6,4):
        for s in 'RL':
            for on in (0,1,27):
                for y in ((YS,)+tuple((q,) for q in YS) if p==5 else (YS,)):
                    z=g[(g.pos==p)&(g.stand==s)&(g.on==on)&g.y.isin(y)]; print('%s v %s men on %-2d %s'%(PN[p],s,on,'all ' if len(y)>1 else y[0]),' '.join('%.1f'%w(z[z.f==i],'r') for i in range(5)),'| slope %.2f (%.2f), how he hits out %.2f (%.2f)'%(*reg(z,[],'r'),*reg(z,KC,'r')),'| degrees',' '.join('%.1f'%w(z[z.f==i],'a') for i in range(5)),'| nearer than 100 ft, of 100',' '.join('%.0f'%(100*w(z[z.f==i],'near')) for i in range(5)))
    print('\n## Third base: 10 25 50 75 90 of feet from home, every plate appearance, nobody on'); D=d.merge(V,on=['y','batter']); D['f']=np.digitize(D.v,qs)
    for s in 'RL':
        for f in (0,4): z=D[(D.pos==5)&(D.stand==s)&(D.on==0)&(D.f==f)]; print(s,'slowest fifth' if f==0 else 'fastest fifth',pc(z.r),*[pc(z[z.y==y].r) for y in YS])
    # who bunts: third by the batter's bunts
    z=g[(g.pos==5)&(g.on==0)]; z=z.assign(h=np.digitize(z.bn,[1,3,6])); print('\nthird, nobody on, by bunts put in play that season (0, 1-2, 3-5, 6 up):',*['%s '%s+' '.join('%.1f'%w(z[(z.stand==s)&(z.h==i)],'r') for i in range(4)) for s in 'RL']); z['lb']=np.log1p(z.bn)
    for s in 'RL': q=z[z.stand==s]; print(s,'slope on speed with how he hits and his bunts out %.2f (%.2f)'%reg(q,KC+['lb'],'r'))
    print('\n## By outs (starts listed with balls he had, 15 ft squares, third): feet, slow fifth and fast fifth; slope')
    j=pd.read_pickle('/root/w/jb.pkl'); j=j[(j.home_team!='COL')&(j.pos==5)&~j.bunt].merge(V,on=['y','batter']); j['r']=np.hypot(j.stx,j.sty); j['f']=np.digitize(j.v,qs)
    for o in (0,1,2):
        for b,nm in ((0,'nobody on'),(1,'first only')): z=j[(j.outs_when_up==o)&(j.bases==b)]; print(o,'out',nm,len(z),'%.1f %.1f'%(z[z.f==0].r.mean(),z[z.f==4].r.mean()),'slope %.2f'%np.polyfit(z.v,z.r,1)[0])
    print('\n## Where a man has the ball, feet from home, by the batter\'s speed: slope one kind of ball, ft a ft/s (balls he had, outs and hits alike); MLB, and ours')
    m=real(); m=m[m.trk]
    for n,d in (('MLB',m),('ours',toss('w0'))):
        d=d[d.pos.between(3,6)&(d.err==0)&(np.hypot(d.x,d.yy)<170)].copy(); d['rr']=np.hypot(d.x,d.yy)/100; resid(d,('rr',)); print(n,*['%s %s'%(PN[p],sl(d[d.pos==p],'rr')) for p in (3,4,5,6)],'| under 80 mph',*['%s %s'%(PN[p],sl(d[(d.pos==p)&(d.ev<80)],'rr')) for p in (3,4,5,6)])
