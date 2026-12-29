# 7b2t: the bench. MLB's plays, the game's clocks, the two-stage throw.   from bench import *
#   p: X E C D T (plan.md). fly(p, F), hit(p, S) give, a play: the chance he goes, the chance he goes and is put out, and the lead's chances. One draw of how cleanly it was had is shared by all (9 nodes).
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../r24-07b2r5b']
from hits import *
P9=dict(P0,one=True,ramp=(30.,120.,.45),tau=.74,eff=1.,turn=.33,rel=0.); IF={'1B':(74.7,.65),'3B':(84.,.75),'SS':(83.5,.67),'C':(80.,.72)}; POSA={7:86.6,8:87.,9:89.}; TAG=.12; ERR=.2; DZ=np.hypot(.2,.12)
# switches for sens.py, all off in the told form: lk3 luck on a caught fly's throw to second or third; cmp the outfielder gives the lead up when the throw behind is the closer by X; nowt the lead's going doesn't weigh how cleanly it was had; hask C is over the game's own ask on hits, by outs
OPT=dict(lk3=0.,cmp=False,nowt=False,hask=False,cutlead=True)   # cutlead: the cut man cuts when the lead beats the throw; False: the first rule, when the play behind is the closer (never so, lead5.txt)
G9=np.linspace(-2.4,2.4,9); W9=np.exp(-G9*G9/2); W9/=W9.sum(); SDL=.07
_m=np.linspace(-9,9,3601); O_={u:(1/(1+np.exp(np.clip((_m[:,None]+u*G2[None])/SDL,-60,60))))@W2 for u in (0.,.34,.72)}
def outp(m,u): return np.interp(m,_m,O_[u])   # the chance a runner with m seconds to spare is put out, luck u unseen
B4=np.array([0.,0.]); BP={2:np.array([0,127.28]),3:np.array([-63.64,63.64]),4:B4}
def geom(d,b):   # from where he has it (x yy; stood sx sy) to base b: feet, share of the turn
    h=BP[b]-d[['x','yy']].values; g=d[['x','yy']].values-d[['sx','sy']].values; D=np.hypot(*h.T); a=np.degrees(np.arccos(np.clip((g*h).sum(1)/np.maximum(1e-6,np.hypot(*g.T)*D),-1,1))); return D,.45*np.clip((a-30)/90,0,1)
def cutgeo(d,lb,b,at):   # the cut `at` feet short of the lead's base: feet from fielder to cut, feet cut to base b, the cut man's arm
    xy=d[['x','yy']].values; h=BP[lb]-xy; D=np.hypot(*h.T); q=BP[lb]-h/D[:,None]*at; who=np.where(lb==4,np.where(d.pos.values==7,'3B','1B'),'SS') if not isinstance(lb,np.ndarray) else None; return D-at,np.hypot(*(BP[b]-q).T),np.array([IF[w][0] for w in who])
def flies(F1,at=50.,noise=0.,rg=None):   # precomputed seconds to spare (his own arm: true; seen: half the arm's edge), clean at 0, nothing of the unknowns in
    f=F1.reset_index(drop=True).copy(); a=np.radians(f.p.values); R0=f.far.values.astype(float); g=GAPF(f.la.values); R=np.where(np.isfinite(f.hd.values)&(np.abs(R0-f.hd.values)<25),f.hd.values-g,R0-g)
    f['x'],f['yy']=R*np.sin(a),R*np.cos(a)
    if noise: f['x']+=rg.normal(0,noise,len(f)); f['yy']+=rg.normal(0,noise,len(f))
    gr=np.where(f.occ==1,1,2); s=[SPOT[i]['L' if l else 'R'][int(p)] for i,l,p in zip(gr,f.L,f.pos)]; r=np.array([z[0] for z in s]); b=np.radians([z[1] for z in s]); f['sx'],f['sy']=r*np.sin(b),r*np.cos(b); xf=f.pos.map(XF).values; seen=(f.arm.values+f.pos.map(POSA).values)/2
    run=lambda v:.1+runT(np.full(len(f),90.),v,np.zeros(len(f)),P9); rl,rb=run(f.vl.values),run(f.v.values); z=lambda:np.full(len(f),np.nan); c={k:z() for k in ('ml','mls','md','mds','k','ks','th','ths','rel')}
    for lb,bb in ((4,3),(4,2),(3,2)):
        # the pair: lead's base lb, his base bb
        i=((f.st.isin(['2nd & 3rd','full, from 2nd']))&(lb==4)&(bb==3))|((f.st=='1st & 3rd')&(lb==4)&(bb==2))|((f.st.isin(['1st & 2nd','full, from 1st']))&(lb==3)&(bb==2)); i=i.values
        if not i.any(): continue
        d=f[i]; Dl,tl=geom(d,lb); Db,tb=geom(d,bb); c1,c2,ca=cutgeo(d,lb,bb,at); hm=.53 if lb==4 else 0.; rel=xf[i]+tl+hm
        for A,sfx in ((d.arm.values,''),(seen[i],'s')):
            hl=rel+thrown(Dl,A); c['ml'+sfx][i]=hl+TAG-rl[i]; c['md'+sfx][i]=xf[i]+tb+thrown(Db,A)+TAG-rb[i]; c['k'+sfx][i]=rel+thrown(c1,A)+thrown(c2,ca)+TAG-rb[i]
            w='C' if lb==4 else '3B'; c['th'+sfx][i]=hl+TAG+IF[w][1]+thrown(np.full(i.sum(),np.hypot(*(BP[lb]-BP[bb]))),IF[w][0])+TAG-rb[i]
    for k,v in c.items(): f[k]=v
    f['far_']=R; f['sc']=np.where(f.st.isin(['1st & 2nd','full, from 1st']),0.,.33); f['ul']=np.where(f.sc>0,.34,0.)
    far=((f['diff']<=-3)&(f.inning>=4)).values*.18; home=f.sc.values>0; z0=np.where(f.outs==0,.674,-.202); z3=np.where(f.outs==0,.613,1.282); f['askl']=np.where(home,DZ*z0+.23+far,DZ*z3+.15+.17*(f.outs==1)); return f
GAPF=lambda la:np.interp(la,[20,25,30,35,40,50],[7,5,4,4,3,3])
def core(p,f,ulead,ubeh,sc,wz):   # f: ml mls md mds k ks th ths; arrays n x nodes. wz: weight of each node (the lead went). Returns joint chances given the node
    X,E,C,D,T=p; z=sc[:,None]*G9[None]; ml=f['ml'][:,None]+z; k=f['k'][:,None]+z+T; ks=f['ks'][:,None]+z+T; th=f['th'][:,None]+z; md=f['md'][:,None]+f['zd'][:,None]*G9[None]; mds=f['mds'][:,None]+f['zd'][:,None]*G9[None]
    up=F((ml-X-(np.maximum(md,-9) if OPT['cmp'] else 0.))/max(E,1e-3)); C=C+f['ca'][:,None] if 'ca' in f and OPT['hask'] else C; ga=F((mds-C)/ERR); gh=np.maximum(ga,F((ks-D-C)/ERR)); cut=(ml>0) if OPT['cutlead'] else k<ml; u=.34
    od=lambda m:np.where(ubeh[:,None]>0,outp(m,.34),outp(m,OPT['lk3'])); ol=np.where(ulead[:,None]>0,outp(ml,.34),outp(ml,0.))
    j=lambda d:np.where(cut,outp(k-d,u),outp(th-d,u)); oh=ga*j(0.)+(gh-ga)*j(D)
    return dict(up=up,ga=ga,gh=gh,cut=cut,ol=np.where(cut,0.,ol),o3=ga*od(md),oh=oh,raw=ol)
def fly(p,f,cond=True):   # given the lead went and made it: he goes; he goes and is out; and the lead's own (went; out if thrown at always; out under the rule)
    a={k:f[k].values for k in ('ml','mls','md','mds','k','ks','th','ths')}; a['zd']=np.zeros(len(f)); wl=F((f.mls.values[:,None]+f.sc.values[:,None]*G9[None]-f.askl.values[:,None])/ERR); wl=np.ones_like(wl) if OPT['nowt'] else wl; c=core(p,a,f.ul.values,np.zeros(len(f)),f.sc.values,None); w=W9[None]*wl; sf=(1-c['up'])*(1-c['ol']); den=(w*(c['up']+sf)).sum(1)
    go=(w*(c['up']*c['ga']+sf*c['gh'])).sum(1)/den; o=(w*(c['up']*c['o3']+sf*c['oh'])).sum(1)/den; L=w.sum(1); return dict(go=go,o=o,lead=L,lo0=(w*c['raw']).sum(1),lo=(w*(1-c['up'])*c['ol']).sum(1),up=(w*c['up']).sum(1)/L,cut=(w*(1-c['up'])*c['cut']).sum(1)/L)
R84={'b2':[.4167,.8523],'b3':[3.0811,3.0000]}
def hits_(F2,at=50.,draws=12):   # singles with first and second taken: a row a toss
    s=F2.copy(); T_=tosses(pd.read_pickle('/root/w9/hits.pkl').ab.values,'g4x'); T_=T_[T_.draw<draws]; J={}
    for kd,frm,v in (('s2h',2,'v'),('s13',1,'v1')):
        q=s.assign(kind=kd,v=s[v],tried=0,out=0).drop(columns=['p','far','v1']); q['occ']=q.occ.astype(int); h=build(q,T_,R84); t,_,_,cs=start(h,P9); r=run(h,P9)
        r=r+(np.where((cs==2)|(cs==3),.4,np.where(cs==4,-.65,np.where(cs==5,.5,0))) if kd=='s2h' else -.15); J[kd]=(h,r)
    h,rl=J['s2h']; h2,rb=J['s13']; assert (h.id.values==h2.id.values).all() and (h.draw.values==h2.draw.values).all(); f=h[['id','ab','outs','pos','occ','full','w','x','yy','sx','sy','t','vb','L','la','arm']].copy(); f['v1']=h2.v.values; f['pos']=h.who.astype(int); pk=f.t.values+f.pos.map(XF).values+.33; seen=(f.arm.values+f.pos.map(POSA).values)/2
    Dl,tl=geom(f,4); Db,tb=geom(f,3); D2,t2=geom(f,2); c1,c2,ca=cutgeo(f,4,3,at); c22=np.hypot(*(BP[2]-(-(f[['x','yy']].values)/np.hypot(f.x,f.yy).values[:,None]*-at)).T); rel=pk+tl+.53
    for A,x in ((f.arm.values,''),(seen,'s')):
        hl=rel+thrown(Dl,A); f['ml'+x]=np.maximum(hl,h.c4.values)+TAG-rl; f['md'+x]=np.maximum(pk+tb+thrown(Db,A),h.c3.values)+TAG-rb; f['k'+x]=rel+thrown(c1,A)+thrown(c2,ca)+TAG-rb; f['th'+x]=hl+TAG+IF['C'][1]+thrown(np.full(len(f),90.),IF['C'][0])+TAG-rb
    c=h.copy(); c['kind']='b2'; c['frm']=0; c['to']=2; c['v']=c.vb; bt=run(c,P9); f['bk']=rel+thrown(c1,f.arm.values)+thrown(c22,ca)+TAG-bt; f['b3']=pk+tb+thrown(Db,f.arm.values)+TAG+IF['3B'][1]+thrown(np.full(len(f),127.28),IF['3B'][0]) +TAG-bt
    f['askl']=np.where(f.outs==2,DZ*-.202,DZ*np.where(f.outs==1,.674,1.476)+.11); f['u'],f['inv']=(None,None) if False else (0,np.unique(f.id.values,return_inverse=True)[1]); f['w']/=np.bincount(f.inv,f.w.values)[f.inv.values]; return f
def hit(p,f):   # a play: he is on third or further or was put out (go), out, the lead went, both moved up safe, and the batter took second then
    a={k:f[k].values for k in ('ml','mls','md','mds','k','ks','th','ths')}; n=len(f); sc=np.full(n,.72); a['zd']=sc; a['ca']=np.where(f.outs==2,DZ*1.282+.18,DZ*.613+.3)-.3; wl=F((f.mls.values[:,None]+sc[:,None]*G9[None]-f.askl.values[:,None])/ERR); c=core(p,a,np.ones(n),np.ones(n),sc,None); w=W9[None]*wl; X,E,C,D,T=p; sl=1-c['ol']
    go=(w*(c['up']*c['ga']+(1-c['up'])*c['gh'])).sum(1); o=(w*(c['up']*c['o3']+(1-c['up'])*c['oh'])).sum(1); z=sc[:,None]*G9[None]; gb=F((f.bk.values[:,None]+z+T-D-C)/ERR); g3=F((f.b3.values[:,None]+z-D-C)/ERR)
    both_=w*(c['up']*(c['ga']-c['o3'])+(1-c['up'])*sl*(c['gh']-c['oh'])); bs=w*(c['up']*(c['ga']-c['o3'])*g3+(1-c['up'])*sl*(c['gh']-c['oh'])*gb); inv=f.inv.values; W=f.w.values; s=lambda v:np.bincount(inv,W*v); sc_=c['up']+(1-c['up'])*sl; mg=(w*(c['up']*c['ga']+(1-c['up'])*sl*c['gh'])).sum(1); mo=(w*(c['up']*c['o3']+(1-c['up'])*sl*c['oh'])).sum(1); md_=s((w*sc_).sum(1)); return dict(cgo=s(mg)/md_,co=s(mo)/md_,cbat=s(bs.sum(1))/np.maximum(1e-9,s(both_.sum(1))),go=s(go),o=s(o),lead=s(w.sum(1)),both=s(both_.sum(1)),bat=s(bs.sum(1)),lo0=s((w*c['raw']).sum(1)),lo=s((w*(1-c['up'])*c['ol']).sum(1)),up=s((w*c['up']).sum(1)),cut=s((w*(1-c['up'])*c['cut']).sum(1)))
def rule636(f):   # 636's rule on the same bench, nothing fitted: thrown behind him at .4 s or more to spare, known exactly; else he has until it is sent on from the lead's base; his ask the game's own
    z=f.sc.values[:,None]*G9[None]; ml=f.ml.values[:,None]+z; wl=W9[None]*F((f.mls.values[:,None]+z-f.askl.values[:,None])/ERR); past=ml>=.4; b2=f.frm.values==1; ask=np.where(b2,DZ*.583,DZ*np.where(f.outs==0,.613,1.282)+.15+.17*(f.outs==1))[:,None]; g=np.where(past,F((f.mds.values[:,None]-ask)/ERR),F((f.ths.values[:,None]+z-ask)/ERR)); s=np.where(past,1.,1-outp(ml,.34)); o=np.where(past,outp(f.md.values[:,None]+0*z,0.),outp(f.th.values[:,None]+z,.34)); d=(wl*s).sum(1); return (wl*s*g).sum(1)/d,(wl*s*g*o).sum(1)/d
