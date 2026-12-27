# 7b2c: does the replay give the played base back? And MLB beside it.   python3 base.py OURS.f32 ..
from replay import *
if __name__=='__main__':
    m=mlb(); m=m[m.fair&m.la.notna()&m.ev.notna()]; m6=mlb((2026,)); m6=m6[m6.fair&m6.la.notna()&m6.ev.notna()]; o=ours(*sys.argv[1:]); f=o[o.r==2]; R=rows(m.la,m.ev); tab=table(o)
    print('launch: '+' | '.join(ROW)+'   (share; mph at 5 20 40 60 80 95 %)'); tell('MLB 2024-25',R); tell('MLB 2026',rows(m6.la,m6.ev)); tell('ours, played',rows(f.la,f.ev)); p=play(o); tell('ours, replayed',rows(p.la,p.ev,p.w)); w1=np.ones(len(m))
    b=lambda q:q[q.aa.notna()&q.bat_speed.notna()]; M=b(m); pk=lambda q:'top %.1f, a degree %.2f'%peak(q.la.values,q.aa.values,q.ev.values,q.bat_speed.values,q.release_speed.values)
    s=p[np.random.default_rng(2).random(len(p))<p.w]; L0=lah(m.la)
    for n,l,e,w,k in (('MLB 24-25',m.la.values,m.ev.values,w1,pk(M)),('MLB 2026',m6.la.values,m6.ev.values,np.ones(len(m6)),pk(b(m6))),('played',f.la.values,f.ev.values,np.ones(len(f)),pk(f)),('replayed',p.la.values,p.ev.values,p.w.values,pk(s))):
        print('%-10s speed wrong %.2f, launch wrong %.2f | 98 up at 15 to 40: %.2f of 100 | homers of 100 %.2f | %s | mean %.1f mph'%(n,wrong(e,w,m.ev.values),50*np.abs(lah(l,w)-L0).sum(),hard(l,e,w),homers(tab,l,e,w),k,(e*w).sum()/w.sum()))
    print('fair a touched: played %.3f, replayed %.3f; glanced %.3f, %.3f; homers of 100 fair played %.2f'%(len(f)/len(o),p.w.mean(),((o.glanced==1)|(o.mla.abs()>=90)).mean(),1-p.kept.mean(),100*(f.hit==4).mean()))
