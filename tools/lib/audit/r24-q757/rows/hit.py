# 3(c): are the rows' shape by step the hitters' or the mix of hitters'?  hitter = a hitter's side in one season (the unit d is taken from)
import sys,numpy as np; sys.path.insert(0,__file__.rsplit('/',1)[0]); from lib2 import *
m=load(); S=Rows(m); t=S.t; st=t['st']; c=t['cell']; f=lambda a,fm='%6.2f':' '.join(fm%v for v in a); rd=np.isfinite(t['la'])&np.isfinite(t['ev'])
h=np.unique(t['hu'],return_inverse=True)[1]; nh=h.max()+1; nb=np.bincount(h,minlength=nh); tab=np.bincount(h*9+st,minlength=nh*9).reshape(nh,9)
# each hitter's own spread of d (all swings with a d), and mean bat speed
d_all=S.m.d.values; ok=np.isfinite(d_all); hu_all=S.m.hu.values[ok]; mapk=np.unique(t['hu']); pos=np.searchsorted(mapk,hu_all); good=(pos<len(mapk))&(mapk[np.minimum(pos,len(mapk)-1)]==hu_all)
n_=np.bincount(pos[good],minlength=nh); sdh=np.sqrt(np.bincount(pos[good],d_all[ok][good]**2,nh)/np.maximum(n_,1)); mbs=np.bincount(pos[good],S.m.bs.values[ok][good],nh)/np.maximum(n_,1)
print('hitter-seasons with a touched ball in the steps',nh,'| with 300 or more touched balls',int((nb>=300).sum()),'holding %.1f of 100 balls'%(100*nb[nb>=300].sum()/len(h)))
print('their own SD of d: 10th, 50th, 90th over hitter-seasons with 300 up: %.2f %.2f %.2f'%tuple(np.percentile(sdh[nb>=300],[10,50,90])))
print('\nTHE MIX OF HITTERS BY STEP (as played, all three years), steps -8 .. +8')
sh=tab/tab.sum(0); print('  hitter-seasons supplying a ball     ',f((tab>0).sum(0),'%6.0f')); print('  effective number of hitter-seasons  ',f(1/(sh**2).sum(0),'%6.0f'))
print('  balls from hitter-seasons under 300 ',f(100*tab[nb<300].sum(0)/tab.sum(0),'%6.1f'))
print('  ball-weighted own SD of d           ',f((sh*sdh[:,None]).sum(0),'%6.2f')); print('  ball-weighted mean bat speed        ',f((sh*mbs[:,None]).sum(0),'%6.2f'))
o=np.argsort(sdh); cum=np.cumsum(nb[o])/nb.sum(); third=np.zeros(nh,int); third[o]=np.digitize(cum,[1/3,2/3]); 
for k,nm in enumerate(('narrow third','middle third','wide third')): print('  of 100 balls from the %-12s (thirds of all balls, by own SD of d; SD %.2f to %.2f)'%(nm,sdh[third==k].min(),sdh[third==k].max()),f(100*tab[third==k].sum(0)/tab.sum(0),'%6.1f'))
q5=np.zeros(nh,int); q5[o]=np.digitize(cum,[.8]); print('  of 100 balls from the widest fifth  ',f(100*tab[q5==1].sum(0)/tab.sum(0),'%6.1f'))
# rows by third: plain hold, full cells, the three years' mix
def rows(idx,w,key):   # idx: ball subset; w: weights (normalised by step); key: group for the turn's mean
    s_=st[idx]; R={}; R['fair']=100*np.bincount(s_,w*(t['res'][idx]==2),9); R['foul25']=100*np.bincount(s_,w*((t['res']==1)&rd&(t['la']>=25))[idx],9)
    u=t['u'][idx]; i=np.isfinite(u); g=np.unique(key[i],return_inverse=True)[1]; n=np.bincount(g); mu=np.bincount(g,u[i])/n; e=(u[i]-mu[g])*np.sqrt(n/np.maximum(n-1,1))[g]; x=np.where(n[g]>1,w[i],0.)
    R['turnSD']=np.sqrt(np.bincount(s_[i],x*e*e,9)/np.maximum(np.bincount(s_[i],x,9),1e-300)); R['effn']=np.bincount(s_,w,9)**2/np.maximum(np.bincount(s_,w*w,9),1e-300); return R
def plainw(idx,cells,mix):
    key=cells[idx]*9+st[idx]; n=np.bincount(key,minlength=(cells.max()+1)*9); w=mix[cells[idx]]/n[key]; return w/np.bincount(st[idx],w,9)[st[idx]],key
def rake(idx,cells,mix,hw,it=300):   # weights with the cells' mix AND the hitters' shares hw the same at every step (among those present)
    w=np.zeros(idx.sum()); ci=cells[idx]; hi=h[idx]; si=st[idx]; tv=np.zeros((2,9))
    for j in range(9):
        k=si==j; cj=np.unique(ci[k],return_inverse=True); hj=np.unique(hi[k],return_inverse=True); Tc=mix[cj[0]]/mix[cj[0]].sum(); Th=hw[hj[0]]/hw[hj[0]].sum(); x=np.ones(k.sum())
        for _ in range(it):
            x*=(Tc/np.bincount(cj[1],x))[cj[1]]; a=np.bincount(hj[1],x); tv[0,j]=np.abs(a/a.sum()-Th).sum()/2; x*=(Th/a)[hj[1]]
        b=np.bincount(cj[1],x); tv[1,j]=np.abs(b/b.sum()-Tc).sum()/2; w[k]=x/x.sum()
    return w,tv
print('\nROWS BY THE HITTER\'S OWN SPREAD (plain hold, full cells, the one mix)')
for k,nm in enumerate(('narrow third','middle third','wide third')):
    idx=third[h]==k; w,key=plainw(idx,c,S.mix); R=rows(idx,w,key); print('  %-12s balls'%nm,f(np.bincount(st[idx],minlength=9),'%6.0f')); [print('     %-7s'%r,f(R[r])) for r in ('fair','foul25','turnSD')]
# the same hitters at every step
c252=(c//18)*3+c%3   # kind x depth x strikes x side: height let go
for tag,cells in (('full cells (1,512)',c),('kind x depth x strikes x side (252), height let go',c252)):
    mix=np.bincount(cells,minlength=cells.max()+1)/len(cells)
    for minb in (3,1):
        Hs=(nb>=300)&(tab>=minb).all(1); idx=Hs[h]; print('\nHITTERS WITH 300 UP AND %d OR MORE BALLS AT EVERY STEP: %d hitter-seasons, %.1f of 100 balls | hold: %s'%(minb,Hs.sum(),100*idx.mean(),tag))
        w0,key=plainw(idx,cells,mix); R0=rows(idx,w0,key); hw1=nb/nb.sum(); w1,tv1=rake(idx,cells,mix,hw1); R1=rows(idx,w1,key); w2,tv2=rake(idx,cells,mix,np.ones(nh)); R2=rows(idx,w2,key)
        wa,keya=plainw(np.ones(len(h),bool),cells,mix); Ra=rows(np.ones(len(h),bool),wa,keya)
        print('   raking left unmatched (of 1): hitters\' shares',f(tv1[0],'%.3f'),'| cells\' mix',f(tv1[1],'%.3f'),'| equal hitters: ',f(tv2[0],'%.3f'),'|',f(tv2[1],'%.3f'))
        for r in ('fair','foul25','turnSD'):
            print('   %-7s every hitter, hold only        '%r,f(Ra[r])); print('           these hitters, hold only       ',f(R0[r])); print('           + each hitter\'s share the same ',f(R1[r]),'| less hold only',f(R1[r]-R0[r],'%+5.2f')); print('           + every hitter equal weight    ',f(R2[r]),'| less hold only',f(R2[r]-R0[r],'%+5.2f'))
        print('   effective balls: hold only',f(R0['effn'],'%6.0f'),'| same shares',f(R1['effn'],'%6.0f'),'| equal',f(R2['effn'],'%6.0f'))
        wt=np.bincount(st,minlength=9)/len(st)
        for nm_,R in (('every hitter',Ra),('these, hold only',R0),('same shares',R1),('equal weight',R2)): print('   %-18s fair slope nine steps %+.3f, -4 to +4 %+.3f a mph | fouls 25 up %+.3f | SD at +4 over -4 %.4f, SD at +8 less +4 %+.2f, at -8 less -4 %+.2f'%(nm_,line(R['fair'],wt)[0],(R['fair'][6]-R['fair'][2])/8,line(R['foul25'],wt)[0],R['turnSD'][6]/R['turnSD'][2],R['turnSD'][8]-R['turnSD'][6],R['turnSD'][0]-R['turnSD'][2]))
