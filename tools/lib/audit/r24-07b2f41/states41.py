# 7b2f41 (710): the other states with first taken, as read41.py 3: what counting our doubled-off runners moves, and the gap with catches out. Counts only. Chosen after part 3's rows were seen.   python3 -I -W ignore states41.py
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f37')); from lib37 import *
AR=['t11','t12b']; proof(AR); m0=mlb36(); O={}
for a in AR: o=ours37(None,a); x=np.concatenate([np.fromfile(W+'s31/%s-%d.f32.p'%(a,s),'f4').reshape(-1,2) for s in SE]); o['d41']=x[:,1]>0; O[a]=o
for b,n in ((3,'first and second'),(5,'first and third'),(7,'full')):
    for p in (3,4,5,6,1): f=lambda d:d[(d.bases==b)&(d.outs<2)&(d.end==p)]; M=f(m0); q=lambda d:100*d.turn.mean(); print('%-17s %-8s'%(n,nm[p]),'MLB in %.1f out %.1f'%(q(M),q(M[~M.air])),' '.join('| %s in %.1f, alike %.1f, out %.1f'%(a,q(z),100*(z.turn|z.d41).mean(),q(z[~z.air])) for a in AR for z in [f(O[a])]))
