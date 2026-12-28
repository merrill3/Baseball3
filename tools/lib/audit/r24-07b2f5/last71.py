# CORRECTED: reads /root/w/br, which lacks thousands of tries; use full71.py. # 571: Savant's chance as seconds of ours on the plays it lists; the top two cuts crossed (before the wall or at it in ours; the side), and the listing.   python3 -W ignore last71.py
from lib71 import *
s=pd.read_pickle('/root/w9/sav2.pkl').drop_duplicates('ab').set_index('ab'); q=get('g4x'); x=b2(q); x=x[(x.la<20)&x.ln].copy(); x['has']=x.ab.map(s.has).fillna(False); x['sr']=x.ab.map(s.sr); x['wl']=((x.wall>0)*x.w).groupby(x.id).transform('sum'); x['side']=np.where(x.p<0,'left','right')
def to(z,t0):
    d=Data(z.sort_values('id')); a,c=-2.5,2.5
    for _ in range(15): m=(a+c)/2; a,c=(m,c) if rate(d,m)<t0 else (a,m)
    return a
for y,ys in Y+(('all',A+B),):
    for l,a,b in (('under 10',-90,10),('10 to 20',10,20)):
        for sd in ('left','right'):
            z=x[x.y.isin(ys)&(x.side==sd)&x.la.between(a,b,inclusive='left')]; h=z[z.has]; g=h.groupby('id')[['tried','sr']].first(); d=Data(h)
            print('%-6s %-9s %-5s listed %4d: went %.0f, Savant\'s chance %.0f, ours %.0f: seconds missing by Savant\'s chance %+.2f, by what they did %+.2f | listed, of those who went %.0f of 100, of those held %.0f'%(y,l,sd,d.n,100*g.tried.mean(),100*g.sr.mean(),rate(d,0),to(h,100*g.sr.mean()),to(h,100*g.tried.mean()),100*z[z.tried==1].groupby('id').has.first().mean(),100*z[z.tried==0].groupby('id').has.first().mean()))
print('\ncrossed, all years: ours before the wall (under a tenth of its tosses at it) or at it (half up)')
for l,a,b in (('under 10',-90,10),('10 to 20',10,20)):
    for sd in ('left','right'):
        z=x[(x.side==sd)&x.la.between(a,b,inclusive='left')]; print('  %-9s %-5s before %s | at the wall %s'%(l,sd,show(z[z.wl<.1]),show(z[z.wl>=.5])))
