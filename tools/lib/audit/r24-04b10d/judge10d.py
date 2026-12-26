# 4b10d's table from played seasons: nine cells (group x strikes) on the same places, types x strikes on all swings, two-strike misses by height (misscount.py's cells), misses by strikes, pulled share and hard contact by strikes on the same places.   judge10d.py RULED NAME=DIR,.. ..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from swings import *
ZB2=[.6,1.2,1.6,2.2,2.9,3.5,4.]; XB2=[.4,.83,1.2]
def nine(d,ref,v): 
    r=np.zeros(9)
    for j in range(3):
        q=d[(d.s==j)&d[v].notna()]; n=np.bincount(q.c.values,minlength=400); w=np.where(n>=5,ref/np.maximum(n,1),0)[q.c.values]; r[j::3]=[np.average(q[v].values[q.g.values==i],weights=w[q.g.values==i]) for i in range(3)]
    return 100*r
def prep(x): d=load(x); d['miss']=d.miss.astype(float); d['pl']=np.where(d.X&d['pull'].notna(),d['pull']>15,np.nan); d['hh']=np.where(d.X&d.ev.notna(),d.ev>=95,np.nan); d['h']=((d.t*3+d.s)*2+d.same)*32+np.digitize(d.z,ZB2)*4+np.digitize(d.in_.abs(),XB2); return d
def table(d,ref): return dict(n9={v:nine(d,ref[v],v) for v in ('miss','pl','hh')},t=100*np.bincount(d.t*3+d.s,d.miss,24)/np.bincount(d.t*3+d.s,minlength=24),s=100*np.bincount(d.s,d.miss,3)/np.bincount(d.s,minlength=3),hn=np.bincount(d.h,minlength=1536),hw=np.bincount(d.h,d.miss,1536),fo=[100*(~d.X[(d.s==j)&(d.miss==0)]).mean() for j in range(3)])
F=lambda a:' '.join('%.1f'%v for v in a); G2=lambda a:' | '.join(F(a[i:i+3]) for i in range(0,len(a),3))
if __name__=='__main__':
    M=prep(sys.argv[1]); ref={v:np.bincount(M.c.values[(M.s==2)&M[v].notna()],minlength=400).astype(float) for v in ('miss','pl','hh')}; m=table(M,ref); print('MLB   nine cells',G2(m['n9']['miss']),'| by strikes',F(m['s']),'| pulled 15+',G2(m['n9']['pl']),'| 95+',G2(m['n9']['hh']),'| fouls a contact',F(m['fo'])); mr=m['hw']/np.maximum(m['hn'],1)
    y=[table(M[M.y==Y],ref) for Y in (2024,2025,2026)]; print('  MLB\'s years apart from the three together, worst: nine %.1f, types %.1f'%tuple(max(abs(k(q)-k(m)).max() for q in y) for k in (lambda q:q['n9']['miss'],lambda q:q['t'])))
    for a in sys.argv[2:]:
        n,x=a.split('='); o=table(prep(x),ref); d=o['n9']['miss']-m['n9']['miss']; e=o['t']-m['t']; print('=====',n,'nine cells, ours less MLB',G2(d),'worst %.1f'%abs(d).max(),'| types worst %.1f:'%abs(e).max(),' '.join('%s %s;'%(T[i],F(e[3*i:3*i+3])) for i in range(8)),'\n   misses by strikes',F(o['s']),'| pulled 15+',G2(o['n9']['pl']),'| 95+',G2(o['n9']['hh']),'| fouls a contact',F(o['fo'])); k=(m['hn']>40)&(o['hn']>8); i=np.arange(1536); t=i//192; s=i//64%3; z=i%32//4
        for w in (0,1,2):
            L=[]
            for g in range(3):
                for r in range(8):
                    c=k&(GR[t]==g)&(s==w)&(z==r); N=o['hn'][c].sum()
                    if N>300: L.append((GN[g],([0]+ZB2)[r],100*(o['hw'][c]-mr[c]*o['hn'][c]).sum()/N,N))
            print('   by height, %d strikes: worst %.1f, over 5: %d of %d |'%(w,max(abs(l[2]) for l in L),sum(abs(l[2])>5 for l in L),len(L)),' '.join('%s%s %+.1f'%(l[0]+' ' if l[0]!=p else '',l[1],l[2]) for l,p in zip(L,['']+[l[0] for l in L])))
