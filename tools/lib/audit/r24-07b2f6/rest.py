# 7b2f6f (583), 4: what is left once the starts are MLB's: the SAME MLB plays (85 up) measured three ways: Savant's own distance and side, the cells of start and point (blurred 15 ft), and the written direction the bench throws along, past the same start; then ours by the same written direction.   python3 -W ignore rest.py ARM-3 [YEARS=2026]
from sec import *; W=[.25,.5,.75,.9]; m=mlbj(); q=pd.read_pickle('/root/w/q.pkl').drop_duplicates('ab').set_index('ab'); print(YR)
if 'ab' not in m: m['ab']=m.game_pk*1000+m.at_bat_number
m['y']=m.ab.map(q.q); print('plays',len(m),'with a direction',m.y.notna().sum()); m=m[m.y.notna()].copy(); r=np.random.default_rng(4); jx,jy=r.uniform(-7.5,7.5,(2,len(m))); sx,sy=m.sx+7+jx,m.sy-6.5+jy
m['wr']=np.hypot(sx,sy)*np.sin(np.radians(m.y)-np.arctan2(sx,sy)); m['pt']=np.hypot(sx,sy)*np.sin(np.arctan2(m.ix+7,m.iy-6.5)-np.arctan2(sx,sy))
sd=lambda x:1.4826*np.median(np.abs(x-np.median(x)))
for p in (5,6,4):
    for t,k in (('all',m.st>=0),('stopped',m.st==1),('got by',m.st==0)):
        x=m[(m.pos==p)&k]; d=np.degrees(np.arctan2(x.ix+7,x.iy-6.5))-x.y; print('%s %-8s n %5d aside 25 50 75 90: Savant %s | point cells %s | written %s | written less point, degrees: middle %+.1f, sd (middle half) %.1f, 10 90 %s'%(PN[p],t,len(x),f5(wq(x.own.abs(),x.w,W)),f5(wq(x.pt.abs(),x.w,W)),f5(wq(x.wr.abs(),x.w,W)),d.median(),sd(d),f5(np.percentile(d,[10,90]),'%+.1f')))
for a in ('v0','v0-S','v0-F','v0-T'):
    if 1:
        o=ourj(oursown(a,near=True)); print('ours',a,' || '.join('%s all %s stopped %s got by %s'%(PN[p],*[f5(wq(o[(o.pos==p)&k].true.abs(),o[(o.pos==p)&k].w,W)) for k in (o.st>=0,o.st==1,o.st==0)]) for p in (5,6,4)))
# the same balls, ours v0-T (the charged man on his Savant cell): what does ours have by the point he meets it, against the direction it was thrown
o=toss('v0-T',YR); x=m.merge(o[['ab','r','sx','sy','ix','iy','thru','hit','out']].rename(columns={k:'o'+k for k in ('sx','sy','ix','iy','thru','hit','out','r')}),on='ab'); print('same balls in both, v0-T',len(x))
for p in (5,6,4):
    z=x[x.pos==p]; own=(z.or_ if 'or_' in z else z['or'])+1==p; T=z.othru.values.astype(bool)
    print(PN[p],'MLB stopped, ours of 100: same man has it %.0f, another %.0f, through %.0f | MLB got by, ours: same man %.0f, another %.0f, through %.0f'%(*[100*np.average(v[z.st==1],weights=z.w[z.st==1]) for v in ((~T&own),(~T&~own),T)],*[100*np.average(v[z.st==0],weights=z.w[z.st==0]) for v in ((~T&own),(~T&~own),T)]))
    for t,k in (('MLB stopped, ours through',(z.st==1)&T),('MLB got by, ours has it',(z.st==0)&~T)):
        print('   %-26s n %5d of 1,000 plays %3.0f: feet aside 25 50 75 90 by Savant %s, by the written direction %s'%(t,k.sum(),1000*k.mean(),f5(wq(z[k].own.abs(),z[k].w,W)),f5(wq(z[k].wr.abs(),z[k].w,W))))
