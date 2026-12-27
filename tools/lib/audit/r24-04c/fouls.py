# 4c: fouls a ball touched, opposite less same (hitters, type, place and strikes held), with none or one strike and with two.   python3 -I fouls.py NAME=DIRS[@years] ..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib4c import *; from contact import adj
for a in sys.argv[1:]:
    n,x=a.split('='); x,_,y=x.partition('@'); D=load(x,[int(k) for k in y.split(',')] if y else None); D=D[(D.t>=0)&~D.switch&D.z.notna()&D.in_.notna()]
    for L in (True,False):
        q=D[D.L==L]; w,_=hold(q); i=(w>0)&q.sw.values&~q.miss.values; q=q[i]; w=w[i]; key=(q.t.values*49+cell(q))*3+q.s.values; v=q.foul.values*100.
        print('%-5s %-5s fouls a ball touched %.1f%%, opposite less same: '%(n,'left' if L else 'right',v.mean())+' | '.join('%s %+.2f±%.2f'%(l,*adj(q[j],w[j],v[j],key[j])) for l,j in (('all',q.s.values>=0),('0, 1 strikes',q.s.values<2),('2',q.s.values==2),('fast',q.t.values<3),('slow',q.t.values>2))))
