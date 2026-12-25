# Direction where balls are fielded, by kind and exit speed: mean, spread, % pulled 30+ and 30+ the other way. MLB (home moved) beside arms.   SCR=.. python3 pull.py ARM:901-904,..
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); import holes as H
m,G=H.mlb(); D=[('MLB',m[m.pull.abs()<60])]+[H.load('+'+a)[:2] for a in sys.argv[1].split(',')]
for n,a,b,u,v in (('grounders',-91,10,0,130),('  under 75 mph',-91,10,0,75),('  75 to 95',-91,10,75,95),('  95+',-91,10,95,130),('liners',10,25,0,130),('  95+',10,25,95,130),('flies',25,50,0,130),('  95+',25,50,95,130)):
    print('%-15s'%n,' | '.join('%s %5.1f %4.1f %4.1f %4.1f'%(k,q.pull.mean(),q.pull.std(),100*(q.pull>=30).mean(),100*(q.pull<=-30).mean()) for k,d in D for q in [d[(d.la>=a)&(d.la<b)&(d.ev>=u)&(d.ev<v)]]))
