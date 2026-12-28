# 7b2g1h step 1, the winner as the engine can have it: the angle with the ball's own side taken out (the release's line + what the break adds), and the line x mph under the fastball. The break's degrees an inch; does the sideways term (558) or the hand add anything.   python3 -W ignore form2.py
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from forms import *
print('the break\'s part of the angle, degrees an inch it breaks toward the hitter (Savant\'s pfx):',np.round(np.polyfit(A.tow,A.brk,1),4),'r %.3f'%np.corrcoef(A.tow,A.brk)[0,1]); A['a0']=A.line+A.brk
t='%+.3f'
def run(S,l):
    print('##',l)
    for c in (['a0'],['a0','lslow'],['a0','lslow','dt'],['a0','lslow','own'],['a0','lslow','ofast','osl'],['own','dt']):
        o=[]; w,er=fit(S[0][0],[S[0][0].ins]+[S[0][0].ins*S[0][0][x] for x in c]); w6,e6=fit(S[1][0],[S[1][0].ins]+[S[1][0].ins*S[1][0][x] for x in c])
        for d,cs,b,e in S: g=d.groupby('cell')[c].mean(); r=pd.Series(b-np.array([w[0]+sum(w[j+1]*g.loc[q,x] for j,x in enumerate(c)) for q in cs]),index=cs); o.append(r)
        print('  %-22s %.2f | %.2f, most %.1f %.1f | %s (%s) | fitted on 2026 alone %s (%s)'%(' '.join(c),*[np.sqrt((r**2).mean()) for r in o],*[r.abs().max() for r in o],T(w,t),T(er,'%.3f'),T(w6,t),T(e6,'%.3f')))
        if c==['a0','lslow']: [print('        %s '%l2,' | '.join('%s %s'%(KD[k][:6],T([r.get(k*4+p,np.nan) for p in range(4)],'%+.1f')) for k in range(6))) for l2,r in zip(('24-25','2026 '),o)]
S2=[]
for d,cs,b,e in S:
    D=60.5-d.release_extension-17/12; d=d.assign(a0=np.degrees(np.arctan(-d.release_pos_x*np.where(d.R,-1.,1.)/D))+d.brk); S2.append((d,cs,b,e))
run(S2,'touched'); print('swing by swing, right- and left-handed hitters apart:'); 
for l,m in (('right',True),('left',False)): d=S2[0][0]; d=d[d.R.astype(bool)==m].reset_index(drop=True); w,e=fit(d,[d.ins,d.ins*d.a0,d.ins*d.lslow]); print('  ',l,T(w,t),T(e,'%.3f'))
