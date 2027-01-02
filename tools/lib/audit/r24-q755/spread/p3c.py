import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v755/spread'); from common import *
M=pd.read_pickle(D+'M3.pkl'); U=pd.read_pickle(D+'U3.pkl'); m=mlb(); o=ours()
print('MLB direction present of 100: miss %.1f foul %.1f fair %.1f ; among swings with bat speed: %.2f %.2f %.2f ; among swings with direction, bat speed present %.2f ; depth present on misses %.1f, on misses with bat speed %.2f'%(*[100*m.adraw[m.res==r].notna().mean() for r in (0,1,2)],*[100*m.adraw[(m.res==r)&m.bs.notna()].notna().mean() for r in (0,1,2)],100*m.bs[m.adraw.notna()].notna().mean(),100*m.dep[m.res==0].notna().mean(),100*m.dep[(m.res==0)&m.bs.notna()].notna().mean()))
def parts(q,cell,sub,lim=6):
    i=(np.abs(q.d.values)<=lim); x=q.d.values[i]; y=q.miss.values[i]; c=cell[i]; s=sub[i]
    def dm(v,k): f=pd.factorize(k)[0]; n=np.bincount(f); return v-(np.bincount(f,v)/n)[f]
    a=dm(x,c); b=dm(y,c); a2=dm(x,c*64+s); b2=dm(y,c*64+s); Sxx=(a*a).sum(); Sw=(a2*a2).sum(); Sxy=(a*b).sum(); Swy=(a2*b2).sum()
    return Sxy/Sxx,Swy/Sw,(Sxy-Swy)/(Sxx-Sw),100*(Sxx-Sw)/Sxx
for nm,q in (('MLB',M),('ours',U)):
    z=q[(q.kind==0).values].reset_index(drop=True)
    print(nm,'fastballs exact split by direction band: pooled %+.2f = inside bands %+.2f and across bands %+.2f, the across share of d\'s spread %.1f of 100'%parts(z,z.g.values,z.b9.values))
    zz=z[z.dep.notna().values].reset_index(drop=True)
    print(nm,'fastballs exact split by 3-inch depth: pooled %+.2f = inside %+.2f and across %+.2f, across share %.1f of 100'%parts(zz,zz.g.values,zz.ds.values))
    # late swings: slower and missing more?  by 6-inch depth class inside the pitch cell
    def slope(q,cell):
        i=np.abs(q.d.values)<=6; x=q.d.values[i]; y=q.miss.values[i]; f=pd.factorize(cell[i])[0]; n=np.bincount(f); a=x-(np.bincount(f,x)/n)[f]; b=y-(np.bincount(f,y)/n)[f]; return (a*b).sum()/(a*a).sum()
    E=[12,18,24,30,36,42]; k=np.digitize(zz.dep.values,E)
    print(nm,'fastballs by depth class (under 12, 12-18, .. 42 up): share | missed of 100 | mean d | price inside pitch cell x 3-inch depth')
    print('   ',' ; '.join('%.1f | %.1f | %+.2f | %+.2f'%(100*(k==j).mean(),zz.miss[k==j].mean(),zz.d[k==j].mean(),slope(zz[k==j],(zz.g.values*20+zz.ds.values)[k==j])) for j in range(7)))
# floors
sys.path.insert(0,D)
def prep2(q,floor):
    q=own(q,floor); q=q[(q.kind==0)&q.raw.notna()].reset_index(drop=True); q['miss']=100.*(q.res==0); q['b9']=np.digitize(q.raw.values,[-40,-30,-20,-10,0,10,20,30])
    q['g']=vcl(q).astype(np.int64)*10**7+((np.clip(np.floor(q.ins.values/.25),-8,8)+8)*100+np.clip(np.floor(q.z.values/.25),0,20)).astype(np.int64)*100+q.balls.values.astype(np.int64)*10+q.st.values; return q
def sl(q,cell):
    i=np.abs(q.d.values)<=6; x=q.d.values[i]; y=q.miss.values[i]; f=pd.factorize(cell[i])[0]; n=np.bincount(f); a=x-(np.bincount(f,x)/n)[f]; b=y-(np.bincount(f,y)/n)[f]; return (a*b).sum()/(a*a).sum()
mm=m.assign(raw=m.adraw)
for fl in (0,50,60):
    q=prep2(mm,fl); print('MLB fastballs floor %d: 752 holds %+.2f, + direction %+.2f (n %d)'%(fl,sl(q,q.g.values),sl(q,q.g.values*9+q.b9.values),len(q)))
# part 1 again on ALL swings but by depth (MLB's misses do carry a depth; ours carry the would-be depth)
M0=own(m); U0=own(o); M1=M0[M0.dep.notna()].reset_index(drop=True); U1=U0[U0.dep.notna()].reset_index(drop=True)
cm,cu=c_touch(M1),c_touch(U1); w,ha,hb=mixw(cm,cu,100); a=spread(M1.d.values,cm,w); b=spread(U1.d.values,cu,w)
print('ALL swings inside kind x 3-inch depth x strikes (misses by their depth): hold %.1f %.1f | MLB %s | ours %s | +%.1f of 100'%(ha,hb,' '.join('%.2f'%v for v in a),' '.join('%.2f'%v for v in b),100*(b[0]/a[0]-1)))
for nz in (1.0,1.5):
    Un=own(o,noise=nz); Un=Un[Un.dep.notna()].reset_index(drop=True); bn=spread(Un.d.values,c_touch(Un),w); print('   ours + %.1f: %.2f (+%.1f of 100)'%(nz,bn[0],100*(bn[0]/a[0]-1)))
for r,l in ((0,'missed only'),):
    for k,kn in enumerate(('fastballs','breaking','off-speed')): print('   %s %s: MLB %.2f ours %.2f'%(l,kn,spread(M1.d.values,cm,w,((M1.res==r)&(M1.kind==k)).values)[0],spread(U1.d.values,cu,w,((U1.res==r)&(U1.kind==k)).values)[0]))
