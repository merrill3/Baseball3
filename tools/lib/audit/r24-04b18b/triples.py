# Triples (and doubles) by direction, kind and exit speed, in 1,000 balls: MLB (home moved) beside arms.   SCR=.. python3 triples.py ARM:901-904,..
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); import holes as H
m,G=H.mlb(); D=[('MLB',m[m.pull.abs()<60])]+[H.load('+'+a)[:2] for a in sys.argv[1].split(',')]
P=[-60,-30,-15,0,15,30,60]
for k,t in((3,'triples'),(2,'doubles')):
    print(t,'in 1,000 balls: other line, gap, middle, middle, gap, pull line | grounders, liners, flies | under 90, 90 to 100, 100+ mph')
    for n,d in D: x=1000*(d.k==k); w=lambda c:(x*c).mean(); print('  %-5s'%n,' '.join('%5.2f'%w((d.pull>=a)&(d.pull<b)) for a,b in zip(P,P[1:])),'|',' '.join('%5.2f'%w((d.la>=a)&(d.la<b)) for a,b in((-91,10),(10,25),(25,91))),'|',' '.join('%5.2f'%w((d.ev>=a)&(d.ev<b)) for a,b in((0,90),(90,100),(100,130))))
