# 7b2q10, 656b: build seeds 651 to 654 with the lever on: 656's rows for each season and for the four together (runners kept apart by season), the own outs beside what their balls were worth, and the spread with the going drawn again.   python3 -I -W ignore read656b.py SEED=FILE.nf ..
import sys; F=[x.split('=') for x in sys.argv[1:]]; sys.argv=sys.argv[:1]; exec(open(__file__.replace('read656b','read656')).read().split('\nT={}')[0])
def slope(q):
    k=q[(q.occ==2)&(q.code!=4)&q.short].copy(); k['sl']=np.clip(np.digitize(k.sp,E)-1,0,9); g=k.groupby('sl').go; k=k[g.transform('mean').between(.02,.98)&(g.transform('size')>=20)].reset_index(drop=True); X=np.c_[(k.sl.values[:,None]==np.unique(k.sl))*1.,k.v-27.5,k.F-k.F.mean()]; t,e,_=hb.fit(X,k.go.values,np.unique(k.who2,return_inverse=True)[1]); return t[-2],e[-2]
def show(a,q):
    n=q.y.nunique(); k=K/n; w=np.ones(len(q)); r=rows(q,w); z=base(q,N)+np.where(q.short,N['clock']*q.F.values+hat(q.sdir.values,N['KI'])@np.array(N['turn']),0); p=sg(z+N['own']*q.u.values); th=pth(q,N); way=(q.open==1).values; o=way&((q.occ==2)&(q.code!=4)).values
    m=np.random.default_rng(1).normal(N['ask'],N['sd'],(400,len(q))); f=q.F.values; x=p*(looks(q,N)*((f>m)*tag(f))).mean(0); at=((q.choice==3)&(q.go==1)).values; out=((q.choice==3)&(q.end==0)).values; e=k*(x*(1-x))[o].sum()**.5; t=p*th; et=k*(t*(1-t))[o].sum()**.5
    R=np.random.default_rng(656); S=[rows(q.assign(go=np.where(way,(R.random(len(q))<p)*1.,q.go)),w)['between runners'] for _ in range(200)]; s=slope(q); c=r['own outs']/k; ff=r['the failed throw']/k
    print('%-10s plays %5d, chance against the formula %.0e | slope %+.2f (%.2f) | own outs %.1f (%.1f); second alone: played %.1f, worth %.1f (%.1f), %+.1f errors; thrown at him %.1f, worth %.1f, %+.1f | failed throw %.1f (%.1f) | between runners %.1f, drawn again %.1f (%.1f)'%(a,len(q),np.abs(p-q.p3).max(),*s,r['own outs'],k*c**.5,k*(out&o).sum(),k*x[o].sum(),e,k*((out&o).sum()-x[o].sum())/e,k*(at&o).sum(),k*t[o].sum(),k*((at&o).sum()-t[o].sum())/et,r['the failed throw'],k*ff**.5,r['between runners'],np.mean(S),np.std(S)))
L=[]
for a,f in F: q=load(f); q['y']=int(a); q['who2']=q.y*1e6+q.id; L.append(q); show(a,q)
show('new three',pd.concat(L[1:],ignore_index=True)); show('all four',pd.concat(L,ignore_index=True))
