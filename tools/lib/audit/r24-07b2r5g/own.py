# 7b2r5g, after seeing coming.txt: physics without the "no stop" part (its yardstick failed: men running back near the price move 4 ft/s), and the outs cut on each clock's OWN seconds (its own `home` too).   python3 -W ignore own.py > out/own.txt
import coming; from coming import *
let,thr,stop=phys(M,.5); h1,h2,h3=phys(M,1.); q=pd.DataFrame(dict(vin=[6.,12.,21.],D3=260.,arm=88.)); z=phys(q,.5); y=phys(q,1.)
C={'none':np.zeros(len(M)),'lets go nearer (half)':let,'+ throw at half his speed':let+thr,'+ throw at all of it, runs on':h1+h2,'free, levels off':.46*(1-np.exp(-M.vin.values/15))}
print('saved at 6, 12, 21 ft/s: half %s | whole %s'%(' '.join('%.2f'%x for x in z[0]+z[1]),' '.join('%.2f'%x for x in y[0]+y[1])))
o=M.o.values.astype(bool); a=(M.year<2026).values; r0=None
for n,sv in C.items():
    d=put(M,sv); A_,B_=d[a].reset_index(drop=True),d[~a].reset_index(drop=True); v,l=read(A_); f,lf=read(A_,X=('fast',)); g_,lg=read(A_,X=('ln2',)) if 0 else (None,0); r0=r0 or (l,score(B_,v)); u,lu=read(A_,('home','S','U','a')); t=''
    for nm,p in (('one',v),('two',u)):
        s=d.s.values+p['home']-HOME; G,O,e=outs(d,p,s); ob=np.array([(o&b).sum() for b in BAND(s)]); f_m=lambda t_:((t_-.85*e)**2/(.85*e)).sum(-1); t+=' | %s: MLB %s, read %s, misfit by luck %.4f'%(nm,' '.join('%.0f'%(x/.85) for x in ob),' '.join('%.0f'%x for x in e),(f_m(np.random.default_rng(3).multinomial(85,e/e.sum(),100000))>=f_m(ob)).mean())
    d['s']=d.s; print('  %-30s %+.1f; on 2026 %+.1f | home %.2f luck %.2f asks %+.2f; speed worth %.3f | width %.2f, inside distance %.2f\n      outs on its own seconds%s'%(n,l-r0[0],score(B_,v)-r0[1],v['home'],v['S'],v['a'],.124+f['fast'],inside(d,np.zeros(len(d))),inside(d,np.digitize(d.D3,(220,240,260,280,300))),t))
