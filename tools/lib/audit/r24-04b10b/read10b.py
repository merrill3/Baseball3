# Every location measure of the brief, MLB beside arms (paper or seasons).   python3 read10b.py MLB.pkl NAME=FILE_OR_DIR[,DIR..] ..      MLB's row is every season in the pickle
from lib10b import *; import q4lib
def load(x):
    L=[]
    for p in x.split(','):
        for f in ([p] if p.endswith('.gz') else sorted(glob.glob(p+'/pitches-*.gz'))): L.append((p.rstrip('/').split('-')[-1],f))
    if x.endswith('.gz'):
        d=pd.concat([pd.read_csv(f,sep='\t').assign(y='1') for _,f in L]); d['t']=d.pitch_type; d['a']=np.where(d.p_throws=='R',-d.plate_x,d.plate_x); d['z']=d.plate_z; d['same']=d.stand==d.p_throws; d['c']=d.balls*10+d.strikes; return d.reset_index(drop=True)
    with Pool(4) as P: d=pd.concat(P.map(one,L)).reset_index(drop=True)
    return arms(fast(d),x)
def arms(d,x):
    A=pd.concat([pd.read_csv(p+'/arms.tsv',sep='\t',dtype={'y':str}) for p in x.split(',') if os.path.exists(p+'/arms.tsv')]); return d.drop(columns='arm_angle').merge(A,on=['y','pitcher'],how='left')
def ins(D): return np.where(D.same,D.a,-D.a)
def hb(D): i=ins(D); return pd.Series(np.where(i>.83,1/(1+np.exp(10-3.52*i-1.0*(D.z<1)-2.44*(D.z>=3))),0),index=D.index)
if __name__=='__main__':
    M=armfill(fast(pd.read_pickle(sys.argv[1]))); S=[('MLB',M)]+[(a.split('=')[0],armfill(load(a.split('=')[1]))) for a in sys.argv[2:]]; print('pitches',' '.join('%s %d'%(n,len(D)) for n,D in S))
    print('tie of side and height; spread along / across the axis of arm angle + 15 (scaled to a big group)'); E={n:resid(D) for n,D in S}
    for n,D in S: r=[(shape(q.ea,q.ez)[3],*[np.sqrt((w*w).mean()) for w in uv(q)]) for t in T for q in [E[n][E[n].t==t]]]; print('  %-6s'%n,' '.join('%s %+.2f %.2f/%.2f'%(t,*v) for t,v in zip(T,r)))
    print('nine boxes, points in the wrong box:',' '.join('%s %.1f'%(n,misfit(D,M)) for n,D in S[1:]))
    m=q4lib.means(M,K)
    for n,D in S[1:]:
        o=q4lib.means(D,K); k=0; bad=[[],[]]
        for s in (True,False):
            for t in T:
                for c in CS[1:]:
                    a,b=m[(m.t==t)&(m.same==s)&(m.c==c)],o[(o.t==t)&(o.same==s)&(o.c==c)]
                    if a.n.sum()<300 or b.n.sum()<300: continue
                    k+=1; A,B=[(q.da.sum()/q.w.sum(),q.dz.sum()/q.w.sum()) for q in (a,b)]
                    for i in (0,1):
                        if abs(A[i]-B[i])>.1: bad[i].append('%s%s%d-%d %+.2f'%(t,'=' if s else 'x',c//10,c%10,B[i]-A[i]))
        print('  place by count off his 0-0,',n,': off by over .1 ft, side %d height %d of %d'%(len(bad[0]),len(bad[1]),k),'|',' '.join(bad[0][:9]),'|',' '.join(bad[1][:9]))
    z={n:[100*inz(D)[D.c==c].mean() for c in CS] for n,D in S}; print('zone share by count',' '.join('%d-%d'%(c//10,c%10) for c in CS),'all')
    for n,D in S: print('  %-6s'%n,' '.join('%.1f'%v for v in z[n]),'%.1f'%(100*inz(D).mean()))
    print('under 1 ft: all, two strikes, by type; hit batters by our chance a 1,000: all, same / other side; share of them under 2, over 3.5 ft: same | other')
    for n,D in S: h=hb(D); x=lambda k:1000*h[k].sum()/k.sum(); y=lambda k:'%.0f %.0f'%(100*h[k&(D.z<2)].sum()/h[k].sum(),100*h[k&(D.z>3.5)].sum()/h[k].sum()); print('  %-6s %.1f %.1f'%(n,100*(D.z<1).mean(),100*(D.z<1)[D.c%10==2].mean()),' '.join('%s %.1f'%(t,100*(D.z<1)[D.t==t].mean()) for t in T),'| %.2f, %.2f / %.2f = %.2f; %s | %s'%(1000*h.mean(),x(D.same),x(~D.same),x(D.same)/x(~D.same),y(D.same),y(~D.same)))
    print('pitchers (600+ pitches): true sd of zone share points, off the mix; of log miss along, across, tie of the two; miss with zone share')
    for n,D in S:
        D=D.assign(i=inz(D).astype(float)); D['x']=D.i-D.groupby(['t','same','c']).i.transform('mean'); g=D.groupby(['y','pitcher']).x.agg(['mean','size']); g=g[g['size']>=600]; R=E[n]; u,v=uv(R); R=R.assign(u=u*u,v=v*v); R['u']/=R.groupby('t').u.transform('mean'); R['v']/=R.groupby('t').v.transform('mean'); w=R.groupby(['y','pitcher'])[['u','v']].mean().loc[g.index]; lu,lv=np.log(w.u)/2,np.log(w.v)/2; e=(1/(2*g['size'])).mean()
        print('  %-6s %d: %.1f | %.3f %.3f %.2f | %+.2f'%(n,len(g),100*np.sqrt(max(0,g['mean'].var()-(.25/g['size']).mean())),np.sqrt(max(0,lu.var()-e)),np.sqrt(max(0,lv.var()-e)),lu.corr(lv),((lu+lv)/2).corr(g['mean'])))
