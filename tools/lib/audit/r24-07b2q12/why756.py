# 7b2q12, written AFTER the rows were seen: did the lever deliver its inputs, and where do the misses come from. Nothing is sized here.   python3 -I -W ignore why756.py > out/why.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2q11')
from lib738 import *
C='outs occ inn diff ev la spray d3 d4 d5 d6 hit park a3 a4 a5 a6 f'.split()
z=pd.concat([pd.DataFrame(np.fromfile('/root/w/n738/home-%d.l3'%s,'f4').reshape(-1,18).astype('f8'),columns=C) for s in SEEDS]); s=pd.read_pickle('/root/w/s639.pkl'); s['ang']=np.degrees(np.arctan2(s.sx+7,s.sy-6.5)); t=s[(s.occ>=4)&(s.outs<2)]; m=t[t.pos.isin((4,6))]
print('1. IN and HALF delivered, of 100 low balls (short and second averaged; in under 118 ft; the spread blurs the edges)')
for o in (4,5,6,7):
    for u in (0,1):
        x=z[(z.occ==o)&(z.outs==u)]; d=np.r_[x.d4,x.d6]; q=m[(m.occ==o)&(m.outs==u)]; print('  bases %d outs %d: in %.0f (MLB %.0f), 118 to 138 ft %.0f (MLB %.0f)'%(o,u,100*(d<118).mean(),100*(q.d<118).mean(),100*((d>=118)&(d<138)).mean(),100*((q.d>=118)&(q.d<138)).mean()))
print('2. THE FIRST BASEMAN with a runner on first: tracked start (depth, degrees) beside the game\'s own spot, which comes from the positioning pages')
for n,x in (('first only, MLB squares',s[(s.occ==1)&(s.pos==3)]),('first and third, MLB squares',t[(t.occ==5)&(t.pos==3)])):
    for h in 'RL': y=x[x.stand==h]; print('  %-30s %s %5d plays %5.1f %5.1f'%(n,h,len(y),y.d.mean(),y.ang.mean()))
print('   the game with a runner on first only: R 87.8 40.6, L 89.3 41.0; with any runner on second or third (today) R 108.1 30.5, L 116.5 37.9')
def fix(q): i=(q.ch==4)&(q.code==1)&(q.e3!=0); q.loc[i,'n']=0; return kind(q)
M=mlb(); O=fix(ours('home')); J=fix(ours('joined4')); M=M[M.occ==7]; O=O[O.occ==7]; J=J[J.occ==7]
print('3. TWO ELSEWHERE, points of 100 loaded plays by who has the ball: MLB | joined4 | the candidate; and of 100 first throws to second, two')
for u in (0,1):
    for g in ('pitcher','first','second','third','short'): print('  %d out %-8s'%(u,g)+' | '.join('%5.1f (%3.0f of %d)'%(100*((x.grp==g)&(x.k=='D2')).sum()/len(x),100*(y.k=='D2').mean() if len(y) else 0,len(y)) for d in (M,J,O) for x in [d[d.outs==u]] for y in [x[(x.grp==g)&(x.to==2)]]))
    print('  %d out all      '%u+' | '.join('%5.1f (%3.0f of %d)'%(100*(x.k=='D2').mean(),100*(y.k=='D2').mean(),len(y)) for d in (M,J,O) for x in [d[d.outs==u]] for y in [x[x.to==2]]))
h=O[O.to==4]; n=len(h); g=h.hout.mean(); print('4. OUTS AT HOME: loaded plays a season MLB %.0f, ours %.0f; thrown home %.1f of 100 (MLB %.1f with .44 of the choices), out %.1f (%.1f) of 100 thrown (the lever .903 less our own wild throws; MLB 89.2)'%(len(M)*30/87,len(O)*30/112,100*n/len(O),100*((M.to==4).sum()+.44*(M.to==-1).sum())/len(M),100*g,100*(g*(1-g)/n)**.5)); print('   code of the throws home that got nobody:',h[~h.hout].code.map(dict(enumerate(['GO','FC','DP','1B','E']))).value_counts().to_dict())
x=O[(O.outs==1)&(O.ev>=95)]; y=M[(M.outs==1)&(M.ev>=95)]; a=((x.to==4)&~((x.code==1)&~x.hout)).mean(); b=(y.to==4).mean(); print('5. ONE OUT, 95 UP TOGETHER: home first, named, %.1f against %.1f, %+.1f errors; two elsewhere %.1f against %.1f'%(100*a,100*b,(a-b)/(a*(1-a)/len(x)+b*(1-b)/len(y))**.5,100*(x.k=='D2').mean(),100*(y.k=='D2').mean()))
