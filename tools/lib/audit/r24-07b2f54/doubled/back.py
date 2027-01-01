# 7b2f54 (742): 721's rows given back; then the cut points of check 2 from where the ball was caught (no rate with them).   python3 -I -W ignore back.py cuts | rows
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib54d import *
m=low(rows())
if sys.argv[1]=='cuts':
    T=say('cuts.txt'); x=m[m.st.isin((1,2))&~m.full]
    for n,a,b in BANDS[1:]:
        for s in (1,2): z=x[(x.st==s)&(x.tc>=a)&(x.tc<b)]; T('CUTS %s, state %d: %d catches, no distance %d, thirds at %s ft; no exit speed %d'%(n,s,len(z),z.ft.isna().sum(),np.round(z.ft.quantile([1/3,2/3]).values,0).tolist(),z.ev.isna().sum()))
    T('steals table: runner-seasons %d, tries %d; no count %d'%(len(steals()),steals().sum(),m.balls.isna().sum()))
else:
    T=say('back.txt'); f=m[m.st==1]; T('first only',c(f,'db1'),'| second only',c(m[m.st==2],'db2'),'| third only',c(m[m.st==4],'db3')); T('first only by seconds in the air: '+' | '.join(n+' '+c(f[(f.tc>=a)&(f.tc<b)],'db1') for n,a,b in BANDS)); x=m[m.st==2]; T('second only by seconds: '+' | '.join(n+' '+c(x[(x.tc>=a)&(x.tc<b)],'db2') for n,a,b in BANDS))
