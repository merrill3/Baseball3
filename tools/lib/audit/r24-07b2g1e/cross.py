# 7b2g1e part 3: an inch-per-foot-inside that depends on the pitcher's hand. What a foot inside is worth to the place, own hand and other, near and slow; and which property of the pitch carries the difference: with its product with `inside` in, does own hand x inside go to nothing? The product's own slope is read inside each hand pair too.   python3 -W ignore cross.py [2026]
from grid import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); L0=pd.read_pickle('/root/w/lead.pkl'); d=L0[L0.yr.isin(Y)&(L0.bat_speed>=60)&(L0.c>0)].copy(); d['same']=d.same.astype(bool); d=d[d.groupby('id').v.transform('size')>=60]; V=lambda c:d[c].values.astype(float); sl=np.clip((V('gap')-1.5)/5,0,1); two=lambda x:np.column_stack([x*(1-sl),x*sl]); cnt=np.column_stack([((d.strikes==s)&(d.balls==b))*1. for s in range(3) for b in range(4)][1:]); g=pd.factorize(d.id)[0]; n=np.bincount(g); dm=lambda M:M-np.column_stack([np.bincount(g,M[:,j])/n for j in range(M.shape[1])])[g]
ins=V('ins'); sm=d.same.values*1.; pair=((~d.R)*2+(~d.same)*1).values; PD=np.column_stack([two((pair==p)*1.) for p in range(1,4)]); KDm=np.column_stack([(d.k==k)*1. for k in range(1,6)]); yy=dm(V('front')[:,None])[:,0]
base=np.column_stack([S(V('gap'),12),V('v'),two(V('z')),two(ins),two(ins**2),two(V('z')**2),cnt,two(V('rise')),two(V('tow')),two(V('rs')),PD,KDm]); 
def t(l,X,h=None):
    Z=np.column_stack([base]+([X] if X is not None else [])+[two(sm*ins)]); b=np.linalg.lstsq(dm(Z),yy,rcond=None)[0]; e=yy-dm(Z)@b; Z2=np.column_stack([base]+([X] if X is not None else [])); b2=np.linalg.lstsq(dm(Z2),yy,rcond=None)[0]; e2=yy-dm(Z2)@b2
    print('  %-44s own hand x inside, in a ft: near %+.2f slow %+.2f | left in a swing without it %.4f | its slope %s'%(l,b[-2],b[-1],e2.std(),T(b2[base.shape[1]:],'%+.3f') if X is not None and X.shape[1]<9 else ''),flush=True); return b2,e2
print('##',Y,len(d)); print('a foot inside is worth, in out in front, by pair, near and slow (steps would say the same inside a foot):')
Z=np.column_stack([np.delete(base,[],1),*[two((pair==p)*ins) for p in range(1,4)]]); b=np.linalg.lstsq(dm(Z),yy,rcond=None)[0]; j0=S(V('gap'),12).shape[1]+3; o=b[j0:j0+2]; ex=b[base.shape[1]:].reshape(3,2); print('   ',' | '.join('%s near %.2f slow %.2f'%(p,*(o+(0 if i==0 else ex[i-1]))) for i,p in enumerate(['RvR','RvL','LvL','LvR'])))
t('nothing',None)
tow,rs,hin=V('tow'),V('rs'),V('hin')
for l,x in (('break toward him x inside',tow/10*ins),('release side x inside',rs*ins),('angle across at the plate x inside',hin*ins),('release side squared, side',rs*rs/4),('break squared',tow*tow/100),('angle across squared',hin*hin),('rise x inside',V('rise')/10*ins),('gap x inside',np.clip(V('gap'),0,25)/10*ins),('speed x inside',(V('v')-88)/10*ins)): t(l,two(x))
early={}
for D0 in (10,20,30,40): 
    # where the pitch was D0 feet before the plate, feet toward him: back along the plate's angle, with the break undone (constant force: t squared), 88 mph
    f=D0/50.; early[D0]=ins-np.tan(np.radians(hin))*D0*1.+tow/12*f*f*0
    x=ins+(rs-ins)*(D0/54.)-tow/12*(D0/54.)*(1-D0/54.); t('side it was on %d ft out, steps'%D0,S(x,10)); t('side %d ft out x inside, and squared'%D0,np.column_stack([two(x*ins),two(x*x),two(x)]))
t('break x inside, release side x inside',np.column_stack([two(tow/10*ins),two(rs*ins)])); t('angle across x inside, release side x inside, break x inside',np.column_stack([two(hin*ins),two(tow/10*ins),two(rs*ins)]))
print('inside each pair: slope of angle across x inside; break x inside; release side x inside (slow pitches)')
for p,l in enumerate(['RvR','RvL','LvL','LvR']):
    m=(pair==p)&(d.gap>3).values; q=d[m]; gg=pd.factorize(q.id)[0]; nn=np.bincount(gg); dd=lambda M:M-np.column_stack([np.bincount(gg,M[:,j])/nn for j in range(M.shape[1])])[gg]; B=np.column_stack([S(V('gap')[m],6),V('v')[m],V('z')[m],V('z')[m]**2,ins[m],ins[m]**2,V('rise')[m],tow[m],rs[m],hin[m],cnt[m],KDm[m]]); o=[]
    for x in (hin*ins,tow/10*ins,rs*ins): Z=dd(np.column_stack([B,x[m]])); b,*_=np.linalg.lstsq(Z,dd(V('front')[m][:,None])[:,0],rcond=None); e=dd(V('front')[m][:,None])[:,0]-Z@b; s=np.sqrt(np.linalg.pinv(Z.T@Z)[-1,-1]*e.var()); o.append('%+.2f (%.2f)'%(b[-1],s))
    print('   %s %s'%(l,'  '.join(o)))
