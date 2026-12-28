# 571, part 4b made again: Savant's chance on every play it has (/root/w9/pp.pkl, read back in 7b2f2b), not only those in /root/w/br, which lacks thousands of tries.   python3 -W ignore full71.py
from lib71 import *
p=pd.read_pickle('/root/w9/pp.pkl'); p=p[p.kind=='b2'].drop_duplicates('ab').set_index('ab'); q=get('g4x'); x=b2(q); x['pr']=x.ab.map(p.pr); x['pf']=x.ab.map(p.pf); x['has']=x.pr.notna()
d=x.groupby('id')[['tried','out','pr','pf','has','la','p','y']].first(); print('plays %d, with a chance %d; went, with %.1f, without %.1f of 100'%(len(d),d.has.sum(),100*d.tried[d.has].mean(),100*d.tried[~d.has].mean()))
h=d[d.has]; print('is it a chance? '+' | '.join('%.0f: went %.0f, made it %.0f (%d)'%(10*a,100*z.tried.mean(),100*(z.tried-z.out).mean(),len(z)) for a,z in h.groupby((h.pr*10).round())))
def to(z,t0):
    D=Data(z.sort_values('id')); a,c=-2.5,2.5
    for _ in range(15): m=(a+c)/2; a,c=(m,c) if rate(D,m)<t0 else (a,m)
    return a
for y,ys in Y:
    for l,a,b in (('under 10',-90,10),('10 to 20',10,20),('20 up',20,90)):
        for s,k in (('left line',x.p<=-38),('right line',x.p>=38),('gaps',x.p.abs().between(12,38)),('center',x.p.abs()<12)):
            al=x[k&x.y.isin(ys)&x.la.between(a,b,inclusive='left')]; z=al[al.has]; g=z.groupby('id')[['tried','pr','pf','out']].first(); D=Data(z)
            print('%-6s %-9s %-10s %5d of %5d | went %3.0f, Savant %3.0f (fielder\'s %3.0f), ours %3.0f | missing by Savant %+.2f, by what they did %+.2f | outs of 100 tries %.1f'%(y,l,s,D.n,al.id.nunique(),100*g.tried.mean(),100*g.pr.mean(),100*g.pf.mean(),rate(D,0),to(z,100*g.pr.mean()),to(z,100*g.tried.mean()),100*g.out.sum()/g.tried.sum()))
