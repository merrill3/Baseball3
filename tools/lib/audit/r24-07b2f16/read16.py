# 7b2f16 (679), part 1: the three reads: infield hits by sprint speed, double plays by the batter's seconds, hits on all low balls by his seconds; MLB beside our arms. Counts only.   python3 -I -W ignore read16.py ARM ..   (rows: rec16.js through play16.sh)
import sys; sys.path.insert(0,'../r24-07b2f15'); exec(open('../r24-07b2f15/read15.py').read())
def mlball():
    p='/root/w/mlb16.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    H={}
    for y in (2024,2025,2026):
        for r in csv.DictReader(open('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig')): H[y,int(r['player_id'])]=tuple(float(r[k]) if r[k] else np.nan for k in ('sprint_speed','hp_to_1b'))
    L=[]
    for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols=['launch_angle','hit_location','des','home_team','game_year','batter','events','on_1b','outs_when_up','bb_type','stand']); t=d.des.fillna('').str.lower(); d=d.assign(t=t)[~t.str.contains('bunt')&(d.home_team!='COL')&(d.events!='home_run')]
        w=d.t.str.extract(r'to (pitcher|catcher|first baseman|second baseman|third baseman|shortstop|left fielder|center fielder|right fielder)',expand=False); k=[H.get((a,b),(np.nan,np.nan)) for a,b in zip(d.game_year,d.batter)]
        L.append(pd.DataFrame(dict(la=d.launch_angle,man=d.hit_location.fillna(0).astype(int),y=d.game_year,bat=d.batter,v=[x[0] for x in k],h2f=[x[1] for x in k],hit=d.events.isin(['single','double','triple']),inn=w.notna()&~w.fillna('').str.contains('fielder'),said=w.notna(),dp=d.events=='grounded_into_double_play',adp=d.events.isin(['grounded_into_double_play','double_play']),on1=d.on_1b.notna(),outs=d.outs_when_up,gb=d.bb_type=='ground_ball',L=d.stand=='L')))
    m=pd.concat(L,ignore_index=True); m.to_pickle(p); return m
def line(d,what,x='h2f'):   # hits of 100 for one more of x, its error (the larger of the balls' and the years'), the level
    w=d.w.values if 'w' in d else np.ones(len(d)); X=d[x].values; Y=100*d[what].values.astype(float)
    def f(k): a,b,c=X[k],Y[k],w[k]; mx=(c*a).sum()/c.sum(); my=(c*b).sum()/c.sum(); s=(c*(a-mx)**2).sum(); z=(c*(a-mx)*(b-my)).sum()/s; return z,np.sqrt((c*c*(a-mx)**2*(b-my-z*(a-mx))**2).sum())/s,my
    q=f(np.ones(len(d),bool)); ys=[f(d.y.values==i)[0] for i in d.y.unique()]; return q[0],max(q[1],np.std(ys,ddof=1)/np.sqrt(len(ys)) if len(ys)>2 else 0),q[2]
def oursall(arm):
    L=[]
    for s in SEEDS: a=np.fromfile('/root/w/s15/%s-%d.f32.y'%(arm,s),'f4').reshape(-1,7).astype(float); d=pd.DataFrame(a,columns='la v h2f code who past L'.split()); d['y']=s; L.append(d)
    o=pd.concat(L,ignore_index=True); o=o[o.code<11].copy(); o['hit']=o.code>=8; o['inn']=o.who<6; o['w']=1.0; return o
VB=[0,25,26,27,28,29,99]; ARMS=sys.argv[1:]
if __name__=='__main__':
    M=mlball(); m=M[M.v.notna()&M.said].copy(); print('MLB: %d balls in play (no bunts, home runs, Denver); sprint speed not known or no fielder named: %d left out'%(len(M),len(M)-len(m)))
    m['tif']=m.hit&m.man.between(1,6); m['eif']=m.hit&m.inn; O={a:oursall(a) for a in ARMS}
    for a,o in O.items(): g=(o.past>=0)&~o.inn&o.hit&(o.la<9.5); nl=(o.la<9.5).sum(); k=min(1,KNOCKED/(1000*g.sum()/nl)); o['tif']=(o.hit&o.inn)+k*g; o['eif']=o.hit&o.inn
    print('\n1. infield hits of 100 balls in play by sprint speed (ft/s) <25 25 26 27 28 29+ | all | for each ft/s, a line (error)')
    def bins(d,wh,x,E): return ' '.join('%5.2f'%(100*(d[wh].astype(float))[(d[x]>=lo)&(d[x]<hi)].mean()) for lo,hi in zip(E[:-1],E[1:]))
    for wh,nm in (('tif','first touched by an infielder'),('eif','ended with an infielder')):
        print(' '+nm)
        for a,d in [('MLB',m)]+list(O.items()): z=line(d,wh,'v'); print('  %-5s %s | %5.2f | %+.3f (%.3f)'%(a,bins(d,wh,'v',VB),z[2],*z[:2]))
        for a,d in [('MLB',m)]+list(O.items()):   # apart: grounders and the rest
            z=line(d[d.la<9.5 if a!='MLB' else d.la<10],wh,'v'); print('    of its low balls: %-5s %5.2f | %+.3f (%.3f)'%(a,z[2],*z[:2]))
    g=m.groupby(['y','bat']).agg(n=('tif','size'),t=('tif','mean'),e=('eif','mean'),v=('v','first')); g=g[g.n>=200]; print('  MLB, a line over %d player-seasons of 200 balls or more: first touch %+.3f, ended %+.3f; sprint speed 10 50 90: by ball MLB %s | '%(len(g),100*np.polyfit(g.v,g.t,1)[0],100*np.polyfit(g.v,g.e,1)[0],pct(m.v,f='%.1f'))+' | '.join('%s %s'%(a,pct(o.v,f='%.1f')) for a,o in O.items()))
    def show(rows,wh):
        R={}
        for a,d in rows:
            d=d.copy(); d['b']=np.digitize(d.h2f,EDGE)-1; c=curve(d,wh); z=line(d,wh); R[a]=(c,z); print('  %-5s %s | %5.1f | %+5.1f (%.1f) | %d'%(a,' '.join('%5.1f'%v for v in c[0]),z[2],z[0],z[1],len(d)))
            if a!='MLB': q=R['MLB']; print('        less MLB %s | %+.1f | %+.1f (%.1f)'%(' '.join('%+.1f(%.1f)'%(u-v,np.hypot(e,k)) for u,v,e,k in zip(c[0],q[0][0],c[1],q[0][1])),z[2]-q[1][2],z[0]-q[1][0],np.hypot(z[1],q[1][1])))
    o15={a:ours(a) for a in ARMS}
    print('\n2. double plays on the ground of 100 low balls first touched by an infielder, man on first, under two out, by seconds to first %s | all | a second | balls'%' '.join(BN))
    q=M[M.h2f.notna()&(M.la<10)&M.on1&(M.outs<2)&M.man.between(1,6)]; 
    for a,o in o15.items(): o['dp']=(o.code==5)&(o.g==1); o['adp']=o.code==5
    T={a:touch(o) for a,o in o15.items()}; ch={a:t[(t.bases.astype(int)%2==1)&(t.outs<2)] for a,t in T.items()}
    show([('MLB',q)]+list(ch.items()),'dp'); print(' all double plays (a liner and a man doubled off in)'); show([('MLB',q)]+list(ch.items()),'adp')
    for nm,s in (('left-handed batters',True),('right-handed',False)): print(' '+nm); show([('MLB',q[q.L==s])]+[(a,c[(c.L==1)==s]) for a,c in ch.items()],'dp')
    print(' the four infielders only (no pitcher, catcher)'); show([('MLB',q[q.man>2])]+[(a,c[c.man>2]) for a,c in ch.items()],'dp')
    print('\n3. hits of 100 low balls, all, by seconds to first'); lo=M[M.h2f.notna()&(M.la<10)]; show([('MLB',lo)]+list(o15.items()),'hit')
    print(' of them, through (ended with an outfielder), hits'); lo=lo.assign(th=lo.hit&~lo.inn); 
    for o in o15.values(): o['th']=o.hit&(o.man==7)
    show([('MLB',lo)]+list(o15.items()),'th')
