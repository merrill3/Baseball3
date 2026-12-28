# 7b2f (543): where infielders start, against right-handers and left-handers, as shares of plays by degrees: MLB's plays and ours tossed. Is one spot the right picture?   python3 -W ignore where2b.py ARM
from lib43 import *
A=sav(); O=asked(toss(sys.argv[1])); C=np.arange(-45,46,5.)
for p in (4,6):
    for R in (True,False):
        for n,d in (('MLB',A),('ours',O)): q=d[(d.pos==p)&(d.R==R)]; h=np.histogram(q.ds,C)[0]; print('%s against %s %-4s mean %+5.1f middle %+5.1f spread %.1f | from %s: %s'%(PN[p],'RL'[not R],n,q.ds.mean(),q.ds.median(),q.ds.std(),s4(C[:-1]) if n=='MLB' else ' '*89,s4(100*h/len(q))))
