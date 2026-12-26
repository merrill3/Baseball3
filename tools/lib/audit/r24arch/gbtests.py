# An outside reader's tests on where grounders go, on MLB 2024 to 2026 (state.md 520h).   python3 -I gbtests.py CACHE.pkl
import pandas as pd,numpy as np,glob,sys,os; from multiprocessing import Pool
C='game_pk events description stand p_throws launch_speed launch_angle hc_x hc_y inplay bunt attack_direction attack_angle swing_path_tilt pitch_type plate_x plate_z strikes home_team intercept_ball_minus_batter_pos_y_inches bat_speed release_speed'.split()
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=C,low_memory=False)
    for c in ('inplay','bunt','launch_angle'): d[c]=pd.to_numeric(d[c],errors='coerce')
    d=d[(d.inplay==1)&(d.bunt!=1)&(d.launch_angle<10)].copy(); d['y']=int(os.path.basename(p).split('-')[1])
    for c in C:
        if c not in('events','description','stand','p_throws','pitch_type','home_team'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    return d
if __name__=='__main__':
    if not os.path.exists(sys.argv[1]):
        with Pool(4) as P: pd.concat(P.map(one,[p for y in (2024,2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)])).reset_index(drop=True).to_pickle(sys.argv[1])
    d=pd.read_pickle(sys.argv[1]); d['dx'],d['dy']=d.hc_x-126,205-d.hc_y; a=np.degrees(np.arctan2(d.dx,d.dy)); R=d.stand=='R'; d['f']=a; d['p']=np.where(R,-a,a); d=d[d.p.abs()<=48].copy(); d['r']=2.375*np.hypot(d.dx,d.dy)
    d['ad']=-d.attack_direction; d['aa']=d.attack_angle; d['turn']=d.aa-d.launch_angle; d['tt']=d.turn*np.tan(np.radians(d.swing_path_tilt)); d['inside']=np.where(d.stand=='R',-d.plate_x,d.plate_x); d['hit']=d.events.isin(['single','double','triple'])
    q=d[d.plate_x.notna()&d.plate_z.notna()&d.ad.between(-40,40)&d.aa.between(-30,50)&d.swing_path_tilt.between(10,60)].copy(); print('grounders',len(d),'with sane bat readings',len(q))
    ls=lambda X,y:np.linalg.lstsq(np.c_[np.ones(len(X)),X],y,rcond=None)[0]
    def fit(n,cols,z=q): b=ls(z[cols].values,z.p.values); e=z.p-np.c_[np.ones(len(z)),z[cols].values]@b; print('  %-36s'%n,dict(zip(['const']+cols,b.round(3).tolist())),'left over sd %.1f'%e.std()); return e
    print('1. what tells the direction'); fit('bat direction',['ad']); fit('+ turn x tan tilt',['ad','tt']); fit('+ inside, ft',['ad','tt','inside']); fit('inside alone',['inside']); fit('inside + bat direction',['ad','inside'])
    for n,m in (('16 to 40',q.p.between(16,40)),('-16 to 8',q.p.between(-16,8)),('past 40',q.p>40)): u=q[m]; print('   ',n,'attack angle %.1f turn %.1f bat direction %.1f'%(u.aa.mean(),u.turn.mean(),u.ad.mean()))
    print('   sd of direction at bat direction -4..4, turn 15..25, by exit speed:',[(lo,round(u.p.std(),1),round(u.p.mean(),1),len(u)) for lo,hi in ((40,70),(70,85),(85,95),(95,105),(105,125)) for u in [q[q.ad.between(-4,4)&q.turn.between(15,25)&q.launch_speed.between(lo,hi,inclusive='left')]]])
    print('   mean direction by bat direction (rows, -20 to 20 by 5) and turn (0-10 10-20 20-30 30-45), sd in brackets')
    for lo in range(-25,25,5): print('    %4d'%lo,' '.join('%6.1f (%4.1f, %5d)'%(u.p.mean(),u.p.std(),len(u)) for t in ((0,10),(10,20),(20,30),(30,45)) for u in [q[q.ad.between(lo,lo+5)&q.turn.between(*t)]]))
    print('2. inside slope at bat direction -2..2: %.1f a ft; without holding it %.1f'%(ls(q[q.ad.abs()<2][['inside']].values,q[q.ad.abs()<2].p.values)[1],ls(q[['inside']].values,q.p.values)[1]))
    z=(q.ad-q.ad.mean())/q.ad.std(); print('   bat direction on fair grounders: mean %.1f sd %.1f skew %.2f'%(q.ad.mean(),q.ad.std(),(z**3).mean()),q.ad.quantile([.1,.5,.9]).round(1).tolist())
    print('   mean direction by bat and arm:',{(s,h):round(d[(d.stand==s)&(d.p_throws==h)].p.mean(),1) for s in 'RL' for h in 'RL'})
    print('3. how points are marked'); t=d.description.fillna(''); xy=d.hc_x.round(2).astype(str)+','+d.hc_y.round(2).astype(str); print('   sample',xy.head(6).tolist()); o=d[~d.hit]
    for n,w in (('shortstop','shortstop'),('second baseman','second baseman'),('third baseman','third baseman'),('first baseman','first baseman')):
        u=o[t[o.index].str.contains(r'(?:grounds|ground ball|force|double play|out)[^.]*?,? '+w,regex=True)&(t[o.index].str.find(w)<t[o.index].str.replace(w,'',regex=False).apply(lambda s:min([i for i in (s.find('shortstop'),s.find('second baseman'),s.find('third baseman'),s.find('first baseman'),s.find('pitcher')) if i>=0] or [9999])))]
        for s in 'RL': v=u[u.stand==s]; k=v.groupby('home_team').f.agg(['mean','std','size']); print('   first fielder',n,s,'n %d mean %.1f sd %.1f, feet out %.0f | parks: sd of means %.2f (luck %.2f), of spreads %.2f (luck %.2f) | same exact spot twice %.3f'%(len(v),v.f.mean(),v.f.std(),v.r.mean(),k['mean'].std(),np.sqrt((k['std']**2/k['size']).mean()),k['std'].std(),(k['std']/np.sqrt(2*k['size'])).mean(),xy[v.index].duplicated().mean()))
    k=d.groupby('home_team').apply(lambda u:pd.Series({'peak':100*u.p.between(16,32).mean(),'mid':100*u.p.between(-8,8).mean(),'line':100*(u.p>40).mean(),'n':len(u)}),include_groups=False); print('   parks: 16-32 share min max sd',k.peak.min().round(1),k.peak.max().round(1),k.peak.std().round(2),'luck %.2f'%np.sqrt((k.peak*(100-k.peak)/k.n).mean()),'| line',k.line.min().round(1),k.line.max().round(1),k.line.std().round(2),'luck %.2f'%np.sqrt((k.line*(100-k.line)/k.n).mean()))
    u=pd.read_pickle(sys.argv[1]); u=u[u.description.fillna('').str.contains('grounds out softly, catcher|grounds out, catcher|catcher .{3,40} to first baseman',regex=True)]; print('   catcher fielded: n',len(u),'hc_x hc_y quantiles',u.hc_x.quantile([.1,.5,.9]).round(1).tolist(),u.hc_y.quantile([.1,.5,.9]).round(1).tolist())
