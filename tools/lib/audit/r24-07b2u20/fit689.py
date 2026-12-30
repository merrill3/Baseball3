# 7b2u20 steps 1 and 2 (plan.md).   python3 -W ignore fit689.py > out/fit.txt
from lib689 import *; from concurrent.futures import ProcessPoolExecutor as P4
s=None
def one(a): e,w,o,ft,k=a; rng=np.random.default_rng(6890+k); return rowsof(list(s.draw(e,w,o,rng).values()),ft,rng)
def many(l,e,w,o,n=40):
    with P4(4) as p: return pd.DataFrame(list(p.map(one,[(e,w,o,l['feet'],k) for k in range(n)])))
def fit(l,held):
    M=[(RL['tries, '+b][0],RL['tries, '+b][1]) for b in BANDS]; T3=s.third(l); LR=lambda w:np.divide(*(np.bincount(s.left,w)/s.nh)[::-1]); cost=lambda w:sum(((who_goes(s.A,w,KAP,s.nc,False)['band %d'%i]-m)/e)**2 for i,(m,e) in enumerate(M))
    def left(l): return hand(l,0,1,brentq(lambda v:LR(s.run(hand(l,0,1,v))[1])-.78,.1,9.,xtol=1e-4))
    rel=lambda x:s.hands(*(lambda e,w:(e,w,e['pout']))(*s.run(left(dict(l,leftCost=x)))))['release']-.26
    for n in range(8):
        old=np.r_[l['after'][0],l['level'][0],l['when']['hand'][0],l['leftCost']]; w=s.run(l)[1]
        def pq(a,v): q=dict(l,after=[a,l['after'][1]],level=[v,l['level'][1]]); e=both(s.c,s.H,s.A,q)[0] if not l.get('leftLead') else s.run(q)[0]; return e,s.out(e,w,q,held)
        lvl=lambda a:brentq(lambda v:100*np.average(pq(a,v)[1],weights=w)-RL['caught'][0],-.2,.6,xtol=1e-5)
        def wid(a): e,o=pq(a,lvl(a)); return width(e['d'],o,np.average(e['d'],weights=w),w)[1]-3.03
        a=brentq(wid,.08,.32,xtol=1e-4); l=dict(l,after=[a,l['after'][1]],level=[lvl(a),l['level'][1]])
        l['leftCost']=brentq(rel,0,.25,xtol=2e-4); r=l['when']['hand'][0][0]; f=minimize_scalar(lambda v:cost(s.run(left(hand(l,0,0,v)))[1]),bounds=(.6*r,1.6*r),method='bounded',options=dict(xatol=1e-3)); l=left(hand(l,0,0,f.x))
        q=T3/s.third(l); l['when']['hand'][1]=[x*q for x in l['when']['hand'][1]]; new=np.r_[l['after'][0],l['level'][0],l['when']['hand'][0],l['leftCost']]; print('   round %d: coin %.4f level %.4f right %.4f left %.4f cost %.4f; bands cost %.2f'%(n+1,*new,f.fun),flush=True)
        if (abs(new-old)[:2]<5e-4).all() and (abs(new-old)[2:]<1e-3).all(): break
    return l
if __name__=='__main__':
    print('STEP 1, 675 to 682: emulated on e4\'s chances less played, in played errors'); l4,lh=lev5('e4'),lev5('e4h'); s=Side('e4',S8); bad=set(s.c.r)-set(s.Z[675]['P'].r1)-set().union(*[set(z['P'].r1) for z in s.Z.values()]); print('   runners of the recorder not in the pitch log: %d of %d'%(len(bad),s.c.r.nunique()))
    for nm,l,pl in (('e4h',lh,dict(lead=(-.25,.01),release=(.19,.06),gain=(.03,.07),feet=(-.30,.06),caught=(-3.0,.9))),('e4',l4,None)):
        e,w=s.run(l); o=s.out(e,w,l,False); h=s.hands(e,w,o); print('  %s by hand: '%nm+'; '.join('%s %+.2f'%(k,v)+(' for %+.2f (%+.1f)'%(pl[k][0],(v-pl[k][0])/pl[k][1]) if pl else '') for k,v in h.items()))
        R=many(l,e,w,o).mean(); E=rows30(nm,S8); z={k:(R[k]-E[k][0])/max(E[k][1],1e-9) for k in J}; print('  %s 30 rows: past two %d, past three %d: '%(nm,sum(abs(v)>2 for v in z.values()),sum(abs(v)>3 for v in z.values()))+'; '.join('%s %.2f for %.2f (%+.1f)'%(k.strip(),R[k],E[k][0],z[k]) for k in J if abs(z[k])>2),flush=True)
    s=Side('e4',S12); err={k:v[1]*3**.5 for k,v in rows30('e4',S12).items()}; json.dump(err,open('/root/w/err689.json','w'))
    for held,out in ((True,'point'),(False,'nohold')):
        print('STEP 2, %s'%('the point, held ball on' if held else 'without the held ball')); l=copy.deepcopy(l4); l.update(leftLead=.23,leftCost=.0678)
        for k in range(3):
            l=fit(l,held); e,w=s.run(l); o=s.out(e,w,l,held); h=many(l,e,w,o)['habit'].mean(); m=RL['habit']; print('   habit lever %.4f: row %.3f for %.3f (%.3f)'%(l['habit'],h,*m[:2]),flush=True)
            if abs(h-m[0])<=m[1] or k==2: break
            l['habit']*=m[0]/h
        json.dump({k:v for k,v in l.items()},open(HD+'/out/%s.json'%out,'w'),default=float)
