# 7b2u2: the told range of every judged row, from the build rounds alone: the centre is what rounds 2 to 6 give under the arm's table (each try weighed by new over old multiplier), the width two errors of a four-season mean, by the 20 build seasons' own scatter.   python3 -I -W ignore told659.py DIR ARM.json SEED ..  -> told659.json
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib659 import *; from fit659 import mult
if __name__=='__main__':
    D,F=sys.argv[1:3]; S=[int(x) for x in sys.argv[3:]]; new=json.load(open(F))['CPU.steal.when']; M=fitted(prep(mlb())); C=[]; T=[]; rs=[r for r in range(2,7) if os.path.exists('%s/r%d-%d/ok'%(D,r,S[0]))]
    for r in rs:
        o=prep(ours(D,'r%d'%r,S)); w=json.load(open('%s/arms/r%d.json'%(H,r)))['CPU.steal.when']
        for k,b in ((0,1),(1,2)):
            c=o['C'][o['C'].base==b].copy(); c['w']=c.tr*mult(new,c,k)/mult(w,c,k); c['s']=c.y*10+r; C.append(c)
        t=o['Tall'][o['Tall'].base==1].copy(); t['w']=mult(new,state(t),0)/mult(w,t,0); t['s']=t.y*10+r; T.append(t)
    C=pd.concat(C); T=pd.concat(T); told={}; print('from rounds',rs,'| row | MLB | told, lowest to highest')
    for k in FIT+[('second','all'),('second','outs of 100 tries')]:
        if k[1]=='outs of 100 tries': g=T.assign(o=T.w*T.out).groupby('s').agg(a=('o','sum'),n=('w','sum'))
        else: c=C[C.base==(1 if k[0]=='second' else 2)]; c=c if k[1]=='all' else c[masks(c)[k[1]]]; g=c.groupby('s').agg(a=('w','sum'),n=('w','size'))
        p=100*g.a.sum()/g.n.sum(); e=(100*g.a/g.n).std()/2; told[' '.join(k)]=[round(p-2*e,2),round(p+2*e,2)]; print('  %-28s %6.2f | %.2f to %.2f'%(' '.join(k),M[k][0],*told[' '.join(k)]))
    json.dump(told,open(H+'/told659.json','w'),indent=0)
