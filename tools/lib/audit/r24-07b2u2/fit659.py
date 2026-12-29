# 7b2u2 part 3: one round of the fit. Reads the rounds played, sets every multiplier to itself times MLB's cell over ours, solved together (outs, score and hand all move one level: taken one after another until they agree). python3 -I -W ignore fit659.py DIR ROUND SEED ..   -> arms/w(ROUND+1).json, r(ROUND+1).json
#   A try of an earlier round counts for what the new tables would make of it (new over old multiplier), so rounds 2 on are pooled and the seasons' luck shrinks. The first round (every multiplier 1) is used only for the second.
#   Score's early table is fitted on the innings before the 7th. Third takes second's score table (one table for both) and has its own outs and hand.
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib659 import *
def mult(w,t,k): return np.array(w['outs'][k])[t.outs]*np.array(w['score'])[t.late,t.sc]*np.array(w['hand'][k])[t.left]
if __name__=='__main__':
    D=sys.argv[1]; R=int(sys.argv[2]); S=[int(x) for x in sys.argv[3:]]; M=prep(mlb()); W=lambda r: json.load(open('%s/arms/r%d.json'%(H,r)))['CPU.steal.when']; O={r:prep(ours(D,'r%d'%r,S)) for r in (range(2,R+1) if R>1 else (1,))}
    print('==== ROUND %d as played (seeds %s). Fitted cells are inputs read back.'%(R,' '.join(map(str,S)))); z=show(fitted(M),fitted(O[R]),FIT+[('second','all'),('third','all'),('second','outs of 100 tries')]); n=[k for k in FIT if abs(z[k])>1]; print('  past one error: %d of 24, past two: %d'%(len(n),sum(abs(z[k])>2 for k in FIT)))
    new=json.loads(json.dumps(W(R)))
    for k,b in ((0,1),(1,2)):
        m=M['C'][M['C'].base==b]; C=[]
        for r in O: c=O[r]['C']; c=c[c.base==b][['outs','sc','late','left','tr']].copy(); c['old']=mult(W(r),c,k); C.append(c)
        c=pd.concat(C,ignore_index=True); f=c[c.tr==1].copy(); f['w0']=1/f.old
        cell=[('outs',(i,),lambda d,i=i:d.outs==i) for i in range(3)]+([('score',(l,i),lambda d,i=i,l=l:(d.sc==i)&(d.late==l)) for l in (0,1) for i in range(7)] if k==0 else [])+[('hand',(i,),lambda d,i=i:d.left==i) for i in range(2)]
        tg=[(n,i,m.tr[g(m)].mean(),g(c).sum(),g(f).values) for n,i,g in cell]
        for _ in range(300):
            for n,i,q,ch,ix in tg:
                x=f[ix]; p=(x.w0*mult(new,x,k)).sum()/ch
                if n=='score': new[n][i[0]][i[1]]*=q/p
                else: new[n][k][i[0]]*=q/p
        for n in (('outs','hand') if k==0 else ('hand',)):      # the level sits in score for second, in outs for third: outs of second and hand average 1 over our chances
            v=np.array(new[n][k])[c.outs if n=='outs' else c.left].mean(); new[n][k]=[q/v for q in new[n][k]]
            if k==0: new['score']=[[q*v for q in s] for s in new['score']]
            else: new['outs'][1]=[q*v for q in new['outs'][1]]
    new={a:[[round(float(q),3) for q in s] for s in t] for a,t in new.items()}; json.dump(new,open('%s/arms/w%d.json'%(H,R+1),'w')); print('  tables for round %d:'%(R+1)); [print('   ',a,t) for a,t in new.items()]
    os.system('python3 -I %s/arms659.py %s/arms/w%d.json %s/arms/r%d.json'%(H,H,R+1,H,R+1))
