# 7b2y2, the verdict's judge (650b): the gates as the architect set them in state.md 650a, written and pushed before seeds 663 to 666 were played. Nothing of the arm, the patch or the readers is changed; G1 to G9 are read650.py's own lines.
#   python3 -W ignore judge650b.py DIR READ.txt READ-G11.txt SEED ..
# G10, at MLB's number of chances (650a, 3): our rate over all infielders together, times MLB's count.
#   fumbles: of grounders had (G1's count, balls knocked down among them), times MLB's grounders had by pitcher, catcher and infield.
#   wild throws: of throws to any base that got an out or lost one, times MLB's. missed catches: of such throws not thrown away, times MLB's.
#   Passes within 10 of 100 of 675, 447, 87. The raw count is read beside it; so is each kind at MLB's chances by who (and base), which judges nothing.
# G11 (650a, 1): of read-g11.txt's judged rows no more than four past two errors, none past three, none of the choice's own rows past two.
import sys,re; A=sys.argv[:]; D,RT,GT=A[1:4]; S=[int(s) for s in A[4:]]; sys.argv=[A[0],D]+A[4:]
from read650 import *
one_=[one(('err',s)) for s in S]; N={s:w[1] for s,w in zip(S,one_)}; d=pd.concat([w[0] for w in one_],ignore_index=True)
e=d.code.eq('E')&d.k0.eq('g'); d['E']=None; d.loc[e&d.b.isna(),'E']='F'; d.loc[e&d.b.notna()&(d.fl==d.pos),'E']='T'; d.loc[e&d.b.notna()&(d.fl!=d.pos),'E']='C'; d['low']=d.la<10
lead=np.select([d.b==2,d.b==3,d.b==4],[d.r1.eq(0),d.r2.eq(0),d.r3.eq(0)],False); made=((d.b==1)&d.code.isin(['GO','DP'])&d.bt.eq(0))|lead; d['thr']=d.k0.eq('g')&(d.car==0)&(made|d.E.isin(['T','C']))   # read650.py's own lines
g=pd.read_pickle('/root/w/g.pkl'); g['E1']=np.where(g.k.eq('first'),g.E,None); f0=2430/7288; mt=g.tb.notna()&(g.tt==g.pos)
K=(('fumbles',675,'F',d.k0.isin(['g','k'])&d.low,pd.Series(True,g.index)),('wild throws',447,'T',d.thr&d.low,mt),('missed catches',87,'C',d.thr&d.low&d.E.ne('T'),mt&(g.E1!='T')))
print('\nG10 AT MLB\'S CHANCES (650a): kind | MLB | within | ours at MLB\'s chances (one error) | lowest to highest season | verdict | raw count, its seasons | chances a season ours, MLB'); bad=[]
for k,m,c,had_,mh in K:
    h=(d.E==c)&had_; r=[h[d.y==s].sum()/had_[d.y==s].sum() for s in S]; M=mh.sum()*f0; v=h.sum()/had_.sum()*M; q=np.array(r)*M; raw=np.array([((d.E==c)&d.low&(d.y==s)).sum()*2430/N[s] for s in S]); er=max(q.std(ddof=1)/len(S)**.5 if len(S)>1 else 0,h.sum()**.5/had_.sum()*M); ok=abs(v-m)<=.1*m; ok or bad.append('G10 '+k)
    print('  %-15s| %d | %.1f | %.1f (%.1f) | %.0f to %.0f | %s | %.1f, %.0f to %.0f | %.0f, %.0f'%(k,m,.1*m,v,er,q.min(),q.max(),'pass' if ok else '**MISS**',raw.mean(),raw.min(),raw.max(),had_.sum()*2430/sum(N.values()),M))
    cells=[('b',b) for b in (1,2,3,4)] if c!='F' else [(None,None)]; w=0
    for p in range(1,7):
        for _,b in cells:
            a=had_&(d.pos==p)&((d.b==b) if b else True); z=mh&(g.pos==p)&((g.tb==b) if b else True)
            if a.sum(): w+=(h&a).sum()/a.sum()*z.sum()*f0
    print('      read: at MLB\'s chances by who%s %.0f; MLB\'s own rows with this count %.0f'%(' and base' if c!='F' else '',w,((g.E1==c)&mh).sum()*f0))
OWN=('first out at third, on 12','first out at third, on 123','first out at home, on 123','on 12: double plays','on 123: double plays','on 1: double plays','infield'); R=[]
for l in open(GT):
    m=re.match(r'  (.{34}) +(-?[\d.]+) +(-?[\d.]+)  ([+-][\d.]+) \(([\d.]+)\)  ([\d.]+) (.*)',l)
    if m: R.append((m[1].strip(),abs(float(m[4]))/max(float(m[5]),1e-9),m[7].startswith('read')))
J=[(n,z) for n,z,f in R if not f]; assert len(J)==37 and all(o in dict(J) for o in OWN),len(J)
two=[(n,z) for n,z in J if z>2]; three=[n for n,z in J if z>3]; own=[n for n,z in two if n in OWN]; ok=len(two)<=4 and not three and not own; ok or bad.append('G11')
print('G11 (650a): %d rows, past two errors %d (four allowed): %s; past three: %s; the choice\'s own rows past two: %s | %s'%(len(J),len(two),', '.join('%s %.1f'%t for t in two) or 'none',', '.join(three) or 'none',', '.join(own) or 'none','pass' if ok else '**MISS**'))
L=[l for l in open(RT) if re.match(r'  G[1-9] ',l) and re.search(r'\| (pass|\*\*MISS\*\*) \|',l)]; assert len(L)==33,len(L); ms=[' '.join(l.split('|')[0].split()) for l in L if '**MISS**' in l]
print('G1 to G9: %d of %d pass; missed: %s'%(len(L)-len(ms),len(L),', '.join(ms) or 'none')); print('VERDICT: '+('every gate passes: a sheet' if not ms+bad else 'NO SHEET; missed: '+', '.join(ms+bad)))
