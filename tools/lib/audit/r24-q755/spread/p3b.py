import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v755/spread'); from common import *
M=pd.read_pickle(D+'M3.pkl'); U=pd.read_pickle(D+'U3.pkl'); m=mlb()
def slope(q,cell,x='d',lim=6,y='miss'):
    xv=q[x].values; i=(np.abs(xv)<=lim)&np.isfinite(q[y].values); xv=xv[i]; yv=q[y].values[i]; f=pd.factorize(cell[i])[0]; n=np.bincount(f)
    a=xv-(np.bincount(f,xv)/n)[f]; b=yv-(np.bincount(f,yv)/n)[f]; return (a*b).sum()/(a*a).sum()
def resid(v,cell):
    f=pd.factorize(cell)[0]; n=np.bincount(f); return v-(np.bincount(f,v)/n)[f]
pc=lambda v:' '.join('%.1f'%x for x in np.nanpercentile(v,[5,10,25,50,75,90,95]))
print('MLB all swings (before any filter): direction present of 100: miss %.1f foul %.1f fair %.1f ; among swings with bat speed: %.2f %.2f %.2f ; depth present on misses %.1f'%(*[100*m.adraw[m.res==r].notna().mean() for r in (0,1,2)],*[100*m.adraw[(m.res==r)&m.bs.notna()].notna().mean() for r in (0,1,2)],100*m.dep[m.res==0].notna().mean()))
for nm,q in (('MLB',M),('ours',U)):
    print('=====',nm,'(direction in Savant sign: negative = pull; ours on misses is MADE)')
    for kn,kf in (('fastballs',q.kind==0),('slow',q.kind>0)):
        z=q[kf.values].reset_index(drop=True); g=z.g.values
        for lab,s in (('missed',z.res==0),('foul',z.res==1),('fair',z.res==2),('touched',z.res>0)):
            v=z.raw[s.values]; dp=z.dep[s.values]; ok=dp.notna().values; print('  %-9s %-8s n %7d | direction mean %+6.1f SD %5.1f pct 5..95: %s | depth mean %5.1f SD %4.1f (has depth %.1f of 100) | bat speed d mean %+.2f | slope of direction on depth %.2f deg/in, corr %+.2f'%(kn,lab,s.sum(),v.mean(),v.std(),pc(v),dp.mean(),dp.std(),100*ok.mean(),z.d[s.values].mean(),np.polyfit(dp[ok],v[ok],1)[0],np.corrcoef(dp[ok],v[ok])[0,1]))
        # at the same pitch: residual inside grid cells
        rr=resid(z.raw.values,g); 
        for lab,s in (('missed',z.res==0),('touched',z.res>0)): print('  %-9s %-8s inside the pitch cell: direction less cell mean: mean %+.2f SD %.2f pct %s'%(kn,lab,rr[s.values].mean(),rr[s.values].std(),pc(rr[s.values])))
        # given depth: does a miss point elsewhere than a touched ball met at the same depth and pitch?
        ok=z.dep.notna().values; zz=z[ok].reset_index(drop=True); c=zz.g.values//100*100*20+np.clip(np.round(zz.dep.values/2),-5,30).astype(np.int64); r2=resid(zz.raw.values,c); ms=(zz.res==0).values
        f=pd.factorize(c)[0]; nmis=np.bincount(f,ms); nt=np.bincount(f,~ms); both=(nmis[f]>=3)&(nt[f]>=3)
        dm=pd.Series(zz.raw.values[both&ms]).groupby(f[both&ms]).mean(); dt=pd.Series(zz.raw.values[both&~ms]).groupby(f[both&~ms]).mean(); wgt=pd.Series(nmis[dm.index.values],index=dm.index)
        print('  %-9s same place, speed class and 2-inch depth: missed less touched direction %+.2f deg (cells %d, misses %d); SD of direction inside: missed %.2f touched %.2f'%(kn,((dm-dt)*wgt).sum()/wgt.sum(),len(dm),int(wgt.sum()),r2[ms].std(),r2[~ms].std()))
    z=q[(q.kind==0).values].reset_index(drop=True); g=z.g.values; b9=z.b9.values
    print('  fastballs by direction band (pull to other way): share, missed of 100, mean d, SD d, mean depth')
    for j in range(9):
        s=b9==j; print('    band %d: %5.1f %5.1f %+5.2f %4.2f %5.1f'%(j,100*s.mean(),z.miss[s].mean(),z.d[s].mean(),z.d[s].std(),z.dep[s].mean()))
    # inside pitch cell: band means of d and miss -> between-band slope
    rd=resid(z.d.values,g); rm=resid(z.miss.values,g); i=np.abs(z.d.values)<=6
    bd=pd.Series(rd[i]).groupby(b9[i]).mean(); bm=pd.Series(rm[i]).groupby(b9[i]).mean(); nb=pd.Series(rd[i]).groupby(b9[i]).size()
    print('  inside the pitch cell, band means (d, miss pts): ',' '.join('%+.2f/%+.1f'%(a,b) for a,b in zip(bd,bm)))
    print('  slope of miss on d: across band means only %+.2f ; pooled %.2f ; inside bands %.2f ; share of d variance (inside cells) that lies between bands %.1f of 100'%((nb*bd*bm).sum()/(nb*bd*bd).sum(),slope(z,g),slope(z,g*9+b9),100*(nb*bd*bd).sum()/(rd[i]**2).sum()))
    zz=z[z.dep.notna().values].reset_index(drop=True); g=zz.g.values; b9=zz.b9.values; ds=zz.ds.values; d1=np.clip(np.round(zz.dep.values),0,60).astype(np.int64); f5=np.clip(np.floor(zz.raw.values/5),-12,12).astype(np.int64)+12
    print('  fastballs with a depth (n %d, missed %.1f): 752 holds %+.2f | + direction bands %+.2f | + 3-inch depth %+.2f | + 1-inch depth %+.2f | + direction and 3-inch depth %+.2f | + 5-degree direction %+.2f | + 5-degree direction and 1-inch depth %+.2f'%(len(zz),zz.miss.mean(),slope(zz,g),slope(zz,g*9+b9),slope(zz,g*20+ds),slope(zz,g*100+d1),slope(zz,(g*9+b9)*20+ds),slope(zz,g*30+f5),slope(zz,(g*30+f5)*100+d1)))
    zs=q[(q.kind>0).values&q.dep.notna().values].reset_index(drop=True); g=zs.g.values
    print('  slow pitches with a depth: 752 holds %+.2f | + direction %+.2f | + 3-inch depth %+.2f | both %+.2f'%(slope(zs,g),slope(zs,g*9+zs.b9.values),slope(zs,g*20+zs.ds.values),slope(zs,(g*9+zs.b9.values)*20+zs.ds.values)))
    # how bat speed and misses run with direction and with depth inside the pitch cell (fastballs)
    g=zz.g.values
    print('  fastballs inside the pitch cell: mph of d a 10 degrees toward pull %+.2f ; mph a 3 inches farther out %+.2f ; corr(d, direction) %+.2f, corr(d, depth) %+.2f'%(-10*slope(zz,g,x='raw',lim=1e9,y='d'),3*slope(zz,g,x='dep',lim=1e9,y='d'),np.corrcoef(resid(zz.d.values,g),resid(zz.raw.values,g))[0,1],np.corrcoef(resid(zz.d.values,g),resid(zz.dep.values,g))[0,1]))
    if nm=='ours':
        print('  ours, would-be timing held instead (2 ms steps): fastballs %+.2f ; with dvT... see p1e'%slope(z,z.g.values*200+np.clip(np.round(U.tm.values[(U.kind==0).values]/2),-60,60).astype(np.int64)+60) if 'tm' in U else '')
