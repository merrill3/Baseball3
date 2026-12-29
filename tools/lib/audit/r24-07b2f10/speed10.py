# 7b2f10 (654), part 4, a column the architect asked for after the report (652's fact): what a low ball becomes by the batter's speed, in thirds of the balls (MLB: Savant's sprint speed that year; ours: the batter's top speed, from rec654.js's .v), every group put on MLB's one mix of side, first held, speed and launch; then MLB's and our outs on balls the infield picked up past the dirt (95 ft from the rubber).   python3 -I -W ignore speed10.py ARM ..   (from here; the .v files: hbfw's 631 to 634 replayed with OUT in /root/w/s654v, the .f32 the same to the byte)
import sys; ARG=sys.argv[1:]; sys.path.insert(0,'.'); sys.argv=['glove10.py','NONE']; exec(open('glove10.py').read())
sp=pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig')[['player_id','sprint_speed']].assign(y=y) for y in (2024,2025,2026)]).drop_duplicates(['player_id','y']); n0=len(b)
b=b.merge(sp.rename(columns={'player_id':'batter','sprint_speed':'v'}),on=['batter','y'],how='left'); assert len(b)==n0
print('MLB balls whose batter has no sprint speed that year: %.1f of 100, left out'%(100*b.v.isna().mean())); b=b[b.v.notna()]; pc=b.pos_<3
M=mine(1); UM=usual(None,True); M['f'],M['near']=aside_(M,UM); base=MIX(M).value_counts(normalize=True)
COL=(('out','an out'),('H','infield hit'),('E','infield error'),('thru',"an outfielder's"))
def third(v): r=pd.Series(v).rank(method='average',pct=True).values; return np.digitize(r,(1/3,2/3))
def wt(z): k=MIX(z); return k.map(base/k.value_counts(normalize=True)).fillna(0).values
def tab(name,z,v):
    z=z.assign(v_=np.asarray(v,float)); z['g3']=third(z.v_); print('== %s: thirds by speed, mean %s, of 1,000 low balls'%(name,' '.join('%.1f'%z.v_[z.g3==i].mean() for i in range(3))))
    for nm,f in (('all',lambda q:q),('0 to 10 ft',lambda q:q[q.f<10]),('10 ft up',lambda q:q[q.f>=10]),('under 80 mph',lambda q:q[q.ev<80]),('80 to 98 mph',lambda q:q[(q.ev>=80)&(q.ev<98)]),('98 up',lambda q:q[q.ev>=98])):
        T=[]
        for c,t in COL:
            r=[]; e=[]
            for i in range(3): q=f(z[z.g3==i]); w=wt(q); p=np.average(q[c].values,weights=w); r.append(1000*p); e.append(1000*np.sqrt(p*(1-p)*(w**2).sum())/w.sum())
            T.append('%s %.0f %.0f %.0f (%.1f), fast less slow %+.1f'%(t,*r,max(e),r[2]-r[0]))
        print('  %-13s'%nm,' | '.join(T))
    g=[[1000*np.average(q.H.values,weights=wt(q)) for q in (z[z.g3==i],)][0] for i in range(3)]; return g
tab('MLB',M,M.v); [tab('MLB %d'%y,M[M.y==y],M.v[M.y==y]) for y in (2024,2025,2026)]
def dirt(z,x,y,n):
    k=~z.thru&(z.pos_>=3 if 'pos_' in z else z.who>=2); r=np.hypot(x,np.asarray(y)-60.5); a=k&(r>95)
    print('  %s: picked up by first to short past the dirt %.1f of 1,000 low balls; of 100 of them an out %.0f, a hit %.0f; by thirds of batters, an out %s'%(n,1000*a.mean(),100*z.out[a].mean(),100*z.H[a].mean(),' '.join('%.0f'%(100*z.out[a&(z.g3==i)].mean()) for i in range(3))))
M['g3']=third(M.v); dirt(M,M.wx,M.wy,'MLB (written place, its own error 10 ft or so)')
for a in ARG:
    raw=np.concatenate([(lambda x:x[(x[:,1].astype(float)<9.5)&(x[:,5]!=-1)&(x[:,5]!=-3)&(x[:,23]==0)][:,102])(np.c_[np.fromfile('/root/w/s651/%s-%d.f32'%(a,q),'f4').reshape(-1,102),np.fromfile('/root/w/s654v/%s-%d.f32.v'%(a,q),'f4')]) for q in SEEDS])
    o=oursat(a,10); assert len(o)==len(raw),(len(o),len(raw)); o['f'],o['near']=aside_(o,usual(o,False)); tab(a,o,raw); o['g3']=third(raw); dirt(o,o.x,o.y,a)
