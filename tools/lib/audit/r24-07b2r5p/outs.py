# 7b2r5n: outs of 100 tries, first to third, by kind of ball (not a gate; read after the seasons).   python3 -W ignore outs.py > out/outs.txt
import sys; sys.path[:0]=['../r24-07b2r']; import both,numpy as np
S=[120,121,122,123,124,125,126,127]; M=both.mlb(); X={'MLB':M,'MLB 2026':M[M.y==2026],'hb10':both.ours('hb10',S,'/root/w/r620'),'hb13':both.ours('hb13',S,'/root/w/r620')}
for n,f in (('air, under two out',lambda d:(d.outs<2)&(d.la>=10)),('ground, under two out',lambda d:(d.outs<2)&(d.la<10)),('both, under two out',lambda d:d.outs<2),('two out',lambda d:d.outs==2)):
    print(n)
    for k,d in X.items():
        d=d[d.kind=='s13']; d=d[f(d)]; t=d.tried.sum(); p=d.out.sum()/t; e=100*np.sqrt(p*(1-p)/t); s=''
        if k[:2]=='hb': v=[d[(d.seed==q)&(d.tried>0)].out.mean()*100 for q in S]; e=max(e,np.std(v,ddof=1)/8**.5); s=' | by season '+' '.join('%.1f'%x for x in v)
        E_=globals().setdefault('E_',{}); E_[k]=(100*p,e)
        if k=='hb13': s+=' | %.2f errors from MLB'%(abs(100*p-E_['MLB'][0])/np.hypot(e,E_['MLB'][1]))
        print('   %-9s tries %5.1f of 100 | outs %4.1f of 100 tries (%.1f), %d outs%s'%(k,100*d.tried.mean(),100*p,e,d.out.sum(),s))
