# 7b2c's own gates on played seasons (rec.js's rows): exit speed by launch, the hard balls, where the hardest contact tops out.   python3 gate7c.py NAME=F32,F32 ..   (MLB: all three years)
from ladder import *
def one(fs):
    a=ours(*fs); f=a[a.r==2]; p=pd.DataFrame(dict(la=f.la,ev=f.ev,aa=f.aa,w=1.,bat_speed=f.bat_speed,release_speed=f.release_speed)); r=(lambda w:dict(R=rows(p.la,p.ev),L=lah(p.la),E=H(p.ev)/len(p),hard=hard(p.la.values,p.ev.values,w),pk=top(p)))(np.ones(len(p))); r.update(mph=f.ev.mean(),fouls=100*(1-(a.r==2).mean()),hr=100*(f.hit==4).mean(),glanced=100*((a.glanced==1)|(a.mla.abs()>=90)).mean(),x=a.x.mean(),xs=a.x.std(),pull=np.histogram(f.p[(f.la<10)],np.arange(-48,49,16))[0]/(f.la<10).sum()*100); return r
if __name__=='__main__':
    M=ref((2024,2025,2026)); M2=ref((2024,2025)); print('MLB 24-26 '+' | '.join('%4.1f: %s'%(s,' '.join('%3.0f'%x for x in q)) for s,q in M['R'])); print('hard %.2f (24-25 %.2f), top %.1f, %.2f a degree'%(M['hard'],M2['hard'],*M['pk']))
    for a in sys.argv[1:]:
        n,x=a.split('='); g=one(x.split(',')); print('%-10s'%n+' | '.join('%4.1f: %s'%(s,' '.join('%+3.0f'%(u-v) for u,v in zip(q,M['R'][i][1]))) for i,(s,q) in enumerate(g['R'])))
        o_=['%s %d%%: %+.1f'%(ROW[i],100*Q[j],g['R'][i][1][j]-M['R'][i][1][j]) for i in range(7) for j in range(6) if abs(g['R'][i][1][j]-M['R'][i][1][j])>TOL[i]]
        print('           out: %d %s\n           speed wrong %.2f | launch wrong %.2f | hard %.2f (%+.2f) | top %.1f, %.2f a degree | mean %.1f | not fair %.2f | glanced %.2f | place %.3f sd %.3f | homers of 100 %.2f'%(len(o_),o_ if len(o_)<7 else '',50*np.abs(g['E']-M['E']).sum(),50*np.abs(g['L']-M['L']).sum(),g['hard'],g['hard']-M['hard'],*g['pk'],g['mph'],g['fouls'],g['glanced'],g['x'],g['xs'],g['hr']),flush=True)
