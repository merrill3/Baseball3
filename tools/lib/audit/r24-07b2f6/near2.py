# 7b2f6g (588), 3: the hot ball near him: MLB's plays run again (same.py), 85 up, third short second: of 100, got by | held, a hit | an error, by the seconds our ball needs to be level with him and by feet aside; MLB, then arms.   python3 -W ignore near2.py ARMS.. [YEARS=2026] [HALF=0|1 by game]
import sys; V=[a for a in sys.argv[1:] if '=' not in a]; Y=[a for a in sys.argv[1:] if 'YEARS' in a]; HF=next((int(a[5:]) for a in sys.argv if a[:5]=='HALF='),None); sys.argv=['x','v0']+Y
from sec import *
m=pd.read_pickle('/root/w/same.pkl'); C='i code who t x y tb r sx sy ft s ix iy m foul dive air bases draw x3 y3 x4 y4 x5 y5 x6 y6'.split(); ok=(m.y.isin(YR)&((m.game_pk%2==HF) if HF is not None else True)).values
m['A']=m.own.abs(); m['err_']=((m.hit==0)&~m.out.astype(bool))*1.; m['MT']=1-m.st; m['MH']=((m.hit>0)&(m.st==1))*1.
S_=((.55,.8),(.8,.9),(.9,1.),(1.,1.1),(1.1,1.25),(1.25,1.5),(.5,2.5)); A5=(0,2.5,5,10,15,20,25)
def T(a): o=pd.DataFrame(np.fromfile('/root/w/t/%s.f32'%a,'f4').reshape(-1,28),columns=C); i=o.i.astype(int).values; d=m.iloc[i].reset_index(drop=True); d['c']=o.code; d['oh']=o.who; d['ob']=o.bases; d['how']=o.air; d['dive']=o.dive; k=ok[i]&(o.foul.values==0); d=d[k].copy(); t=d.oh.isin([6,7,8])|(d.oh<0); d['MT']=t*1.; d['err_']=(d.c==7)*1.; d['MH']=((d.ob>0)&(d.c!=7)&~t)*1.; d['other']=(~t&(d.oh+1!=d.pos))*1.; return d
def cell(x): return '%2.0f %2.0f %2.0f'%tuple(100*np.average(x[c],weights=x.w) for c in ('MT','MH','err_')) if len(x)>=60 else '   .    '
if __name__=='__main__':
    print(YR,'HALF',HF,'| got by, held but a hit, error, of 100; feet aside',A5); L=[('MLB',m[ok])]+[(a,T(a)) for a in V]
    for p in (5,6,4,0):
        print(PN[p] if p else 'all three')
        for s in S_:
            for n,d in L:
                x=d[((d.pos==p)|(p==0))&(d.s_>=s[0])&(d.s_<s[1])]; print('   %.2f-%.2f s %-7s %s'%(*s,n,' | '.join(cell(x[(x.A>=a)&(x.A<b)]) for a,b in zip(A5,A5[1:]))),'| n %d'%len(x))
