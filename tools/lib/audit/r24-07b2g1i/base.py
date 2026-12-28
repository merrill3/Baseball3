# 7b2g1i: the place's base, inches a foot inside, of each form by itself; MLB alone, touched and every swing apart, 2024-25 and 2026 alone (errors by pitchers).   python3 -W ignore base.py [all]
import io,contextlib,sys; sys.path.insert(0,'../r24-07b2g1h')
with contextlib.redirect_stdout(io.StringIO()): from forms import *
A['a0']=A.line+A.brk
for (d,cs,_,_),y in zip(S,('2024-25','2026')):
    D=60.5-d.release_extension-17/12; d['a0']=np.degrees(np.arctan(-d.release_pos_x*np.where(d.R,-1.,1.)/D))+d.brk
    for n,c in (('m8: base, a degree, a degree of line x mph under',['a0','lslow']),('m8b: base',[])): w,e=fit(d,[d.ins]+[d.ins*d[x] for x in c]); k=1+len(c); print(' ',y,n,T(w[:k],'%+.3f'),'(%s)'%T(e[:k],'%.3f'))
