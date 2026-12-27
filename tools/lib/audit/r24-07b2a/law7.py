# 7b2a: the rule free7.py's shape asks for, one part after another. Fitted on 2024-25, read on 2026.   python3 law7.py [--save=F.json]
import fit7 as F; from fit7 import *
soft=lambda x,w:w*J.logaddexp(0,x/w)
F.P0=P0=dict(A=15.5,bat=1.3,kt=.65,ku=.65,c=7.7,s0=2.5,  kk=0.,uu=.6,  bend=0.,far=0.,  sa=0.,sf=0.,sL=0.,  w=-9.,wt=0.,wa=0.,wk=0.,m2=-10.,s2=3.3,  side=0.,sidet=0.,  hin=0.,hint=0.,  z=0.,mix=0.,  gk=0.,gt=0.,g2=0.,to=24.,  gg=0.,gh=12.,gc=27.,gu=0.)
F.PART=PART=dict(sizes='A bat kt c s0 kk uu',topped='ku',bend='bend far',spread='sa sf sL',stray='w wt wa m2 s2',side='side sidet',cross='hin hint',height='z mix',weak='gk gt g2 to',gather='gg gh gc gu')
def law(x,d):
    u=d['u']; ad=d['ad']; top=J.clip(-u,0,40)/20; kt=x['kt']; ku=x['ku']
    t=kt*J.clip(u,-70,70)+(ku-kt)*soft(J.clip(u,-70,70),3.)                                          # degrees the other way a degree of turn: kt topped, ku undercut
    b=x['bat']*ad-x['bend']*soft(ad-5,3.)-x['far']*soft(-20-ad,3.)*-1
    mu=x['A']-t+b+x['c']*d['ins']+x['side']*d['L']+x['sidet']*d['L']*top+x['hin']*d['hin']+x['hint']*d['hin']*top+x['z']*d['z']+x['mix']*top*ad/20
    g=1-J.exp(-J.abs(x['gk'])*d['kept']-J.abs(x['g2'])*d['kept']**2-J.abs(x['gt'])*top); mu=mu+g*(x['to']-mu)      # a weak ball follows the bat less: it moves toward `to`
    v=(mu-x['gc'])/x['gh']; mu=mu-x['gg']*x['gh']*jax.nn.sigmoid((x['gu']-u)/5)*v/(1+v*v)*2                     # topped balls gather around gc and spread out again past it
    s=J.exp(x['s0']+J.abs(x['kk'])*d['kept']+x['uu']*(u/40)**2/(1+(u/40)**2)+x['sa']*soft(ad-10,3.)/20+x['sf']*soft(-5-ad,3.)/20+x['sL']*d['L'])
    w=jax.nn.sigmoid(x['w']+x['wt']*top+x['wa']*ad/20+x['wk']*d['kept']); return mu,s,w,x['m2']*J.ones_like(mu),J.exp(x['s2'])*J.ones_like(mu),0.*mu
_law=law
F.law=lambda x,d:_law(x,d)
if __name__=='__main__':
    tr=m[m.y<2026]; te=m[m.y==2026]; D,E=data(tr),data(te); on=[]; X=K=None; out={}
    P0T=dict(P0,s0=1.6,uu=1.2,kk=0.); L=[('sizes',)]+[(p,) for p in (sys.argv[1:] or 'topped gather spread stray side cross height weak'.split())]
    for (p,) in L:
        on+=PART[p].split()
        if p=='gather': X=dict(X,gg=.3)
        if p=='topped' and X: X=dict(X,ku=X['kt'])
        if p=='stray': X=dict(X,w=-2.5,s2=3.3)
        if p=='sizes': X=dict(P0,ku=.65)
        if p=='weak': X=dict(X,gk=.3,g2=.3,gt=.05)
        X,K,l=fit(D,on,X,K)
        if p=='sizes': X['ku']=.65
        out[p]=(X,np.asarray(K).tolist()); read(X,K,te,E,'+ %s (%.4f)'%(p,l),p==L[-1][0])
    print({n:round(v,3) for n,v in X.items()}); print('front',np.asarray(jax.nn.sigmoid(J.array(K))).round(2).tolist()); json.dump(out,open('/root/w/law7.json','w'))
