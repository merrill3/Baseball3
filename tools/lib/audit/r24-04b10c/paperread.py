# 4b10c on paper: our own code's choice and call (paper10c.js) beside MLB's habits on the same places: the oval's axis, swings by height, calls by inch (raw heights), balls a 100 pitches by count and place, high curves at 3-1.   python3 paperread.py CACHE NAME=PAPER ..
from eyes import *; import ump
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-04b10b/whowalks.py')).read(); i=src.index('FAM='); j=src.index('R=read('); sw=lambda d:d.sw>0
exec(src[i:j].replace("d.description=='called_strike'","d.cs>0").replace("d.pitch_type.replace({'KC':'CU','CS':'CU','SV':'ST'})","d.pt"))
M=load(sys.argv[1]); M['pt']=M.t.map(dict(enumerate(T))); M['plate_x'],M['plate_z'],M['balls'],M['strikes']=M.x,M.z,M.b,M.s; mt=tabs(prep(M)); ma,mn=table(M.t.values,M.s.values,M.x.values,M.z.values,M.sw.values); k=M['take'].values; mc=ump.curves(M[k].reset_index(drop=True),[M.cs.values[k]],True)
for a in sys.argv[2:]:
    n,f=a.split('='); q=pd.read_csv(f,sep='\t'); q['pt']=q.pitch_type; q['cs']=q.called*(q.description=='ball'); q['sw']=(q.description=='foul').astype(float); q['x'],q['z'],q['s'],q['b']=q.plate_x,q.plate_z,q.strikes,q.balls; r=prep(q); t=r.pt.map({t:i for i,t in enumerate(T)}).values
    print('=====',n,len(r)); r['a']=np.where(r.p_throws=='R',-r.x,r.x)
    L=[]
    for y in T:
        o=[]
        for D in (M.assign(a=np.where(M.p_throws=='R',-M.x,M.x)),r): D=D[D.pt==y]; g=D.groupby((['y'] if 'y' in D else [])+['pitcher','balls','strikes','stand']); w=g.a.transform('size')>=5; X,Z=(D.a-g.a.transform('mean'))[w],(D.z-g.z.transform('mean'))[w]; o.append('%.0f'%np.degrees(.5*np.arctan2(2*(X*Z).mean(),(X*X).mean()-(Z*Z).mean())))
        L.append('%s %s/%s'%(y,*o))
    print('axis of the oval, degrees, MLB/ours:',' '.join(L)); b,c=table(t,r.s.values,r.x.values,r.z.values,r.sw.values); w=c>1000*len(r)/2.99e6; print('swings by height, MLB/ours: gap %.2f, worst %.1f'%(np.average(abs(ma-b),weights=c),abs(ma-b)[w].max()))
    for i in range(9): print('  ',GN[i//3],i%3,' '.join('%.0f/%.0f'%v for v in zip(ma[i*11:i*11+11],b[i*11:i*11+11])))
    e=r[r.sw==0].reset_index(drop=True); e['sz_bot'],e['sz_top']=1.72,3.38; oc=ump.curves(e,[e.cs.values],True)
    for s in oc: print('   called, %s, MLB/ours:'%s,' '.join('%.0f/%.0f'%v for v in zip(mc[s][0],oc[s][0])))
    S,K=mt; mm=(1-S[r.b.values*0+prep(r).b.values,prep(r).f.values,prep(r).k.values])*(1-K[prep(r).b.values,prep(r).k.values]); oo=((r.sw==0)&(r.cs==0)).astype(float).values; ms=S[prep(r).b.values,prep(r).f.values,prep(r).k.values]; kk=(q.loc[r.index].balls*3+q.loc[r.index].strikes).values; print('balls a 100 pitches, MLB\'s habits / ours: all %.2f/%.2f |'%(100*mm.mean(),100*oo.mean()),' '.join('%d-%d %.1f/%.1f'%(v//3,v%3,100*mm[kk==v].mean(),100*oo[kk==v].mean()) for v in range(12)),'| swings %.1f/%.1f'%(100*ms.mean(),100*r.sw.mean()))
    x,z=r.x.abs(),r.z; off=np.select([z<1.6,z>3.5,x>.83],['below','above','side'],'in'); print('   by place:',' '.join('%s %.2f/%.2f'%(p,100*mm[off==p].sum()/len(r),100*oo[off==p].sum()/len(r)) for p in ('below','above','side','in')))
