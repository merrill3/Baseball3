# 7b2f6i (605), part 3: the one point on both rulers (598a's gates: 1.1 of 100, 4 cells of 66; Savant's shares). MLB's plays run again (Kd), by feet aside and by speed; then the 66 cells on Savant's ruler.   python3 -W ignore gate605.py RUN|CELLS [YEARS=2026]
import sys; what=sys.argv[1]; Y=[a for a in sys.argv[2:] if '=' in a]
if what=='RUN':
    sys.argv=['man.py','READ']; exec(open('man.py').read().split("if __name__")[0]); m=rows('Kd'); f3=lambda o:s4([x[0] for x in o],'%+.1f')
    for yr in ((2024,2025),(2026,)):
        print(yr,'rows',int(m.y.isin(yr).sum()),'ours through of 100 less MLB\'s, third short second (error)')
        for a in ('Q0','P0','v0'):
            print('  %s %s'%(a,sh(read('Kd',a,'d',yr,m=m)))); 
            b=m.own.abs().values; fw=m.own.values
            print('     feet aside 0 5 10 15 20 up:',' / '.join(f3(read('Kd',a,'d',yr,(b>=l)&(b<h),m)) for l,h in ((0,5),(5,10),(10,15),(15,20),(20,99))),'| backhand past 4 ft',f3(read('Kd',a,'d',yr,fw<-4,m)),'the other',f3(read('Kd',a,'d',yr,fw>4,m)),'| 85 95 102 up:',' / '.join(f3(read('Kd',a,'d',yr,((m.ev>=l)&(m.ev<h)).values,m)) for l,h in ((85,95),(95,102),(102,140))),'| R, L',f3(read('Kd',a,'d',yr,(m.R==True).values,m)),'/',f3(read('Kd',a,'d',yr,(m.R==False).values,m)))
else:
    sys.argv=['x','P0-F']+Y
    from sec import *; import ruler
    for a in ('Q0-F','P0-F','v0-F'):
        g=oursown(a,near=False); V=[]
        for j in range(1,9): d=ruler.our(g,j); d=d[d.way!='Back']; V.append(past(cellsof(mlb(j),'own'),cellsof(d,'own')))
        z=[sum(int((np.abs(x)>8).sum()) for x in v) for v in V]; M=np.nanmean(np.array(V),0); print(YR,a,'cells past 8 of 66: %.1f (%d to %d)'%(np.mean(z),min(z),max(z)))
        [print('    %s %d up %s'%(PN[p],e[0],s4(M[k],'%+4.0f'))) for k,(p,e) in enumerate((p,e) for p in (5,6,4) for e in MPH)]
