# 7b2r5g: the catch made coming in.   python3 -W ignore coming.py > out/coming.txt
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2r5f']
import two; from two import *; from dist import inside
from multiprocessing import Pool
M=frame(); U=ours(); g=U[U.spare==U.pos]; f_=lambda d:np.c_[np.ones(len(d)),d.h,d.la/10,d.h*d.la/10]; co=np.linalg.lstsq(f_(g),g.tp.values,rcond=None)[0]
T_=np.maximum(f_(M)@co-.5,.5); a_=20.; M['vc']=np.minimum(a_*T_-np.sqrt(np.maximum((a_*T_)**2-2*a_*M.ran,0)),28.); M['vh']=M.vc*np.cos(np.radians(M.ang)); M['vin']=np.maximum(M.vh,0); M['fin']=np.maximum(M.ran*np.cos(np.radians(M.ang)),0)
fps=(thrown(np.array([270.]),88.)-thrown(np.array([250.]),88.))[0]/20; VB=M[(M.ang>=120)&M.s.between(-.6,.8)].vc.median()
def phys(d,k): # k 0 low, .5 middle, 1 high
    v=d.vin.values; let=v*.95*(.5 if k<1 else 1.)*fps; D=d.D3.values; gain=k*v; a=d.arm.values; thr=thrown(D,a)-thrown(D,a+gain/1.46667); stop=k*np.minimum(.45*v/VB,.45); return let,thr,stop
for n,k in (('low',0.),('mid',.5),('high',1.)): M['p_'+n]=sum(phys(M,k))
E=(-9,-.2,.2,.4,.8,9); BAND=lambda x:np.array([((x>=a)&(x<b)) for a,b in zip(E[:-1],E[1:])])
A=M[M.year<2026].reset_index(drop=True); B=M[M.year==2026].reset_index(drop=True); DS=dict(a=A,b=B,m=M); LOG=[]; SAT={}
def put(d,sv): e=d.copy(); e['rest']=e.rest-sv; e['s']=e.s-sv; return e
sat=lambda d,c,sc:-(1-np.exp(-d[c].values/sc))
def sfit(d,c,hold={},grid=None):
    b=None
    for sc in ((3,6,10,15,25,60) if c=='vin' else (10,20,35,60,100,250)):
        e=d.copy(); e['sat']=sat(d,c,sc); v,l=read(e,tuple(x for x in ('home','S','a') if x not in hold),X=('sat',),hold=hold)
        if b is None or l>b[1]: b=(v,l,sc)
        LOG.append((sc,v['sat'],l))
    return b
def fits(a):
    w,c,h,s=a; globals()['LOG']=[]; d=DS[w]; d=d if s is None else redraw(d,0,s); r=sfit(d,c,dict(S=.35) if h else {}); return r,list(LOG)
def line(a): w,c,h=a; return read(DS[w].assign(ln=-DS[w][c]/(15 if c=='vin' else 90)),('home','a') if h else ('home','S','a'),X=('ln',),hold=dict(S=.35) if h else {})
def clockd(w,n): # the data with a clock put in
    d=DS[w]; return d if n=='none' else put(d,d['p_'+n].values) if n in ('low','mid','high') else put(d,-SAT[n][0]*sat(d,SAT[n][1],SAT[n][2]))
def full(a):
    w,n,k,s=a; d=clockd(w,n); d=d if s is None else redraw(d,0,s); return read(d,('home','S','a')+(('U',) if 'U' in k else ()),X=tuple(x for x in ('fast','len') if x in k))
def outs(d,p,by,X=()):
    G,O=probs(d,p,X,()); o=np.array([O[b].sum() for b in BAND(by)]); return G,O,100*o/o.sum()
if __name__=='__main__':
    rg=np.random.default_rng(1); G1_,O1_=probs(M,dict(home=.324,share=1.,S=.375,U=0.,K=0.,a=.035),(),())
    print('PART 1. Where the outs are. Each cell: outs of tries (what one luck, 585, expects); share of the outs and of the tries in that band'); sb=BAND(M.s.values); w=M.went.values.astype(bool); o=M.o.values.astype(bool)
    for t,c,cut in (('his speed toward home at the catch, ft/s (a guess)','vh',((-99,0),(0,5),(5,10),(10,15),(15,99))),('feet run in','rin',((-999,0),(0,20),(20,40),(40,60),(60,90),(90,999)))):
        M['rin']=M.ran*np.cos(np.radians(M.ang)); print(' '+t+' | under -.2 | -.2 to .2 | .2 to .4 | .4 to .8 | over .8')
        for l,h in cut:
            k=((M[c]>=l)&(M[c]<h)).values; print('  %5s to %-4s '%(l if l>-99 else 'back',h if h<99 else 'up')+' | '.join('%2d of %4d (%4.1f)'%((o&k&b).sum(),(w&k&b).sum(),O1_[k&b].sum()) for b in sb))
    for n,yk in (('all',M.year.values>0),('24-25',M.year.values<2026),('2026',M.year.values==2026)):
        for t,k in (('10 ft/s up toward home',M.vh.values>=10),('ran in 40 ft up',M.rin.values>=40)):
            b=sb[2]&yk; z=[(o&w&k&x&yk).sum()/max(1,(w&k&x&yk).sum()) for x in sb]; to,tt=(o&b).sum(),(w&b).sum(); kk=(w&b&k).sum(); x=(o&b&k).sum(); H=rg.hypergeometric(kk,tt-kk,to,100000); nb=yk&w&((M.s>=.4)&(M.s<.8)).values
            print('  %-6s %-24s .2 to .4 s: %d of %d outs, %.0f of 100 tries; as many by luck %.2f | outs of tries there %.0f, the others %.0f | .4 to .8 s: %.1f, the others %.1f'%(n,t,x,to,100*kk/tt,(H>=x).mean(),100*x/max(1,kk),100*(to-x)/max(1,tt-kk),100*(o&nb&k).sum()/max(1,(nb&k).sum()),100*(o&nb&~k).sum()/max(1,(nb&~k).sum())))
    print('\nPART 2. A clock that levels off (seconds saved = most x (1 - e^(-x / scale))); points over no term')
    J=[(w_,c,h,s) for w_ in 'ab' for c in ('vin','fin') for h in (0,1) for s in [None]+(list(range(8)) if w_=='a' and not h else [])]
    with Pool(4) as p: R=dict(zip(J,p.map(fits,J,1))); LN={k:line(k) for k in [(w_,c,h) for w_ in 'ab' for c in ('vin','fin') for h in (0,1)]}
    base={(w_,h):read(DS[w_],('home','a') if h else ('home','S','a'),hold=dict(S=.35) if h else {}) for w_ in 'ab' for h in (0,1)}; SAT.clear()
    for c,at in (('vin',(6,12,21)),('fin',(20,50,90))):
        for h in (0,1):
            (v,l,sc),lg=R[('a',c,h,None)]; (v2,l2,s2),_=R[('b',c,h,None)]; L=LN[('a',c,h)]; e=B.copy(); e['sat']=sat(B,c,sc); on=score(e,v,('sat',))-score(B,base[('a',h)][0]); eb=[R[('a',c,0,s)][0] for s in range(8)]
            sv=lambda v,sc:' '.join('%.2f'%(v['sat']*(1-np.exp(-x/sc))) for x in at); print('  %s, luck %s: most %.2f, scale %g, home %.2f luck %.2f asks %+.2f | saved at %s: %s%s | %+.1f (a line %+.1f, %.2f at %s); on 2026 %+.1f | 2026 its own: scale %g, saved %s, %+.1f\n      by scale: %s'%(c,'.35' if h else 'free',v['sat'],sc,v['home'],v['S'],v['a'],at,sv(v,sc),'' if h else ' (errors %s; scales drawn %s)'%(' '.join('%.2f'%np.std([q[0]['sat']*(1-np.exp(-x/q[2])) for q in eb]) for x in at),' '.join('%g'%q[2] for q in eb)),l-base[('a',h)][1],L[1]-base[('a',h)][1],L[0]['ln'],15 if c=='vin' else 90,on,s2,sv(v2,s2),l2-base[('b',h)][1],'; '.join('%g: %.2f %+.1f'%(x,y,z-base[('a',h)][1]) for x,y,z in lg)))
    SAT['free']=(R[('a','vin',0,None)][0][0]['sat'],'vin',R[('a','vin',0,None)][0][2]); SAT['held luck']=(R[('a','vin',1,None)][0][0]['sat'],'vin',R[('a','vin',1,None)][0][2])
    print(' physics, not fitted (a man running straight back moves %.0f ft/s at the middle: that costs .45): seconds saved at 260 ft, arm 88, by his speed toward home 6, 12, 21 ft/s'%VB); q=pd.DataFrame(dict(vin=[6.,12.,21.],D3=260.,arm=88.))
    for n,k in (('low',0.),('mid',.5),('high',1.)):
        z=phys(q,k); d=put(A,A['p_'+n].values); r=read(d); d3=put(B,B['p_'+n].values); print('  %-5s lets go nearer %s + the throw %s + no stop %s = %s | %+.1f; on 2026 %+.1f | what a free term still wants (24-25): '%(n,*[' '.join('%.2f'%x for x in y) for y in z],' '.join('%.2f'%x for x in sum(z)),r[1]-base[('a',0)][1],score(d3,r[0])-score(B,base[('a',0)][0])),end=''); r2=read(d.assign(ln=-d.vin/15),X=('ln',)); print('%.2f more at 15 ft/s, %+.1f'%(r2[0]['ln'],r2[1]-r[1]))
    NM=('none','low','mid','high','held luck','free'); KS=((),('U',),('fast',),('len',),('fast','len')); J=[(w_,n,k,s) for w_ in 'ab' for n in NM for k in KS for s in [None]+(list(range(6)) if w_=='a' and k!=('fast','len') else [])]
    with Pool(4) as p: Q=dict(zip(J,p.map(full,J,2)))
    er=lambda n,k,x:np.std([Q[('a',n,k,s)][0][x] for s in range(6)])
    print('\nPART 3. With it in (24-25 fitted; outs over all three years). MLB 9 22 41 24 4 on part A\'s clock')
    for n in NM:
        d=clockd('m',n); a=Q[('a',n,(),None)][0]; b=Q[('b',n,(),None)][0]; r=lambda k,x:'%.3f (%.3f; 2026 %.3f)'%(Q[('a',n,k,None)][0][x],er(n,k,x),Q[('b',n,k,None)][0][x]); u=Q[('a',n,('U',),None)]; mb=BAND(d.s.values)
        G,O,o1=outs(d,a,M.s.values); _,_,o2=outs(d,u[0],M.s.values,()); _,_,o3=outs(d,u[0],d.s.values); z=np.array([(o&x).sum() for x in mb]); pq=lambda s:np.random.default_rng(3).multinomial(85,s/s.sum(),100000); mis=lambda ob,q:(lambda f:(f(pq(q))>=f(ob)).mean())(lambda t:((t-.85*q)**2/(.85*q)).sum(-1)); obs=np.array([(o&x).sum() for x in sb])
        W=lambda e:'%.2f / %.2f'%(inside(e,np.zeros(len(e))),inside(e,np.digitize(e.D3,(220,240,260,280,300))))
        f=Q[('a',n,('fast',),None)][0]['fast']; print('  %-9s home %.2f (%.2f) [2026 %.2f] luck %.2f (%.2f) asks %+.2f | tries %.1f outs of tries %.1f | two lucks: seen %.2f unseen %.2f home %.2f asks %+.2f %+.1f\n     outs, one luck %s (misfit by luck %.4f), two %s (%.4f) | on the new clock\'s own seconds: MLB %s, two lucks %s (%.4f)\n     width pooled / inside distance: 24-25 %s, 2026 %s | speed, change on the clock %s, so worth %.3f; with length %.3f; 2026 %.3f | length each 100 ft %s, %+.1f points'%(n,a['home'],er(n,(),'home'),b['home'],a['S'],er(n,(),'S'),a['a'],100*G.mean(),100*O.sum()/G.sum(),u[0]['S'],u[0]['U'],u[0]['home'],u[0]['a'],u[1]-Q[('a',n,(),None)][1],' '.join('%.0f'%x for x in o1),mis(obs,o1),' '.join('%.0f'%x for x in o2),mis(obs,o2),' '.join('%.0f'%(x/.85) for x in z),' '.join('%.0f'%x for x in o3),mis(z,o3),W(clockd('a',n)),W(clockd('b',n)),r(('fast',),'fast'),.124+f,.124+Q[('a',n,('fast','len'),None)][0]['fast'],.124+Q[('b',n,('fast','len'),None)][0]['fast'],r(('len',),'len'),Q[('a',n,('len',),None)][1]-Q[('a',n,(),None)][1]))
    print('\nPART 4. By the turn\'s angle (0 = ran toward home), flies within .6 s of the price: MLB against one luck (24-25\'s numbers) on part A\'s clock, then with physics\' middle in')
    m_=clockd('m','mid'); gm,om=probs(m_,Q[('a','mid',(),None)][0],(),()); near=M.s.between(-.6,.6).values
    for l,h in ((0,30),(30,60),(60,90),(90,120),(120,181)):
        k=near&((M.ang>=l)&(M.ang<h)).values; se=100*np.sqrt((G1_*(1-G1_))[k].sum())/k.sum(); y=k&(M.year==2026).values
        print('  %3d to %3d: %4d flies, tries %.1f, expected %.1f (%.1f), with it in %.1f | 2026 %.1f, %.1f | outs %d, expected %.1f, with it in %.1f'%(l,min(h,180),k.sum(),100*M.went[k].mean(),100*G1_[k].mean(),se,100*gm[k].mean(),100*M.went[y].mean(),100*G1_[y].mean(),M.o[k].sum(),O1_[k].sum(),om[k].sum()))
    for w_,d in (('24-25',A),('2026',B)):
        for n in ('none','mid'):
            e=clockd('a' if d is A else 'b',n).copy(); e['tk']=np.clip((e.ang-30)/90,0,1); v,l=read(e,X=('tk',)); print('  %-6s clock %-4s: the turn wants %+.2f on its .45 s, %+.1f points'%(w_,n,v['tk'],l-read(e)[1]))
