# Do extreme dials together make a body do what no body can? Run from docs/design/graphics/player/: python ../tools/extremes.py   (about a minute on 4 processes; numpy, scipy)
# Every dial at each end, every pair of ends, 100 batters with all dials at random ends and 100 random hitters from from_engine, through audit.py's limits.
# 'Broken' is well past a limit (10 degrees or 1 inch) and worse than the plain batter; or a limb more than 1 inch short of its hand or foot.
# R holds each dial's ends: change it when a dial's range changes. The last table is what random hitters come out as, to set beside MLB's.
import os; [os.environ.setdefault(k,'1') for k in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS')]
import sys,itertools,random,collections,time; sys.path.insert(0,os.getcwd()); ARG=sys.argv[1:]; GUARD='raw' not in ARG; sys.argv=['x','__none__']
import numpy as np, math
src=open('audit.py').read(); i=src.index("    X={k:np.array"); src=src[:i].replace(",.01); W={}",",.04); W={}")+"    W['_reach']=(max(max(J['miss']) for J in Js),0,0); return W\n"
assert ",.04); W={}" in src
exec(src); WHO.clear(); import guard
R=dict(crouch=(-1.2,6),feet=(17.3,43),angle=(-5.3,49.6),depth=(21.6,38.8),tilt=(23.7,40),hands=(-1,5),bat=(-20,13),wrap=(-4,11),kick=(0,8),onehand=(0,1),back=(0,6),gather=(.3,2),sep=(.05,.9),stride=(-7,7),sink=(0,3),bar=(-12,35),fold=(-15,5),dip=(0,1.2),early=(-.12,.12),out=(-9,9),settle=(.1,1.7),hold=(-.08,.18),high=(-5,5),attack=(1.7,18),batspeed=(65,78))      # player/params.py's own ends; attack and bat speed MLB's 1% and 99%
def job(a):
    n,st=a; giv=guard.hold(st)[0] if GUARD else st; WHO[n]=dict(swing=giv); return n,st,audit(n),giv
def out(st):
    f=lambda t:M.swing(t,**st); sw=lambda t:(lambda j:j['bat'][0]+j['bat'][1]*28)(f(t)); v=(sw(.001)-sw(-.001))/.002; P=np.array([sw(t) for t in np.arange(-.04,.0001,.005)]); n=np.linalg.svd(P-P.mean(0))[2][2]; s=f(-1.05); g=lambda k,q:s['foot'+k][0]+.5*M.face(s['foot'+k][1])-1.4*q*np.array([-math.sin(s['foot'+k][1]*M.D),math.cos(s['foot'+k][1]*M.D),0]); toe=(g('F',1)-g('B',-1))[:2]
    X=np.array([(lambda j:j['bat'][0]+j['bat'][1]*33.5)(f(t)) for t in np.arange(-.15,.0005,.003)])
    return [np.linalg.norm(v)/17.6,math.degrees(math.atan2(v[2],math.hypot(v[0],v[1]))),math.degrees(math.atan2(-v[0],v[1])),math.degrees(math.acos(min(1,abs(n[2])))),np.linalg.norm(np.diff(X,axis=0),axis=1).sum()/12,np.linalg.norm(toe),-math.degrees(math.atan2(-toe[0],toe[1])),sw(0)[1]-M.stance.geometry({**M.SWING_STYLE,**st})['h0'][1],s['handF'][2],math.degrees(math.asin(s['bat'][1][2]))]
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    t0=time.time(); rr=random.Random(4); J=[('plain',{})]
    for k,v in R.items(): J+=[('1 %s=%s'%(k,x),{k:x}) for x in v]
    for a,b in itertools.combinations(R,2): J+=[('2 %s=%s %s=%s'%(a,x,b,y),{a:x,b:y}) for x in R[a] for y in R[b]]
    J=J[:1]+[j for j in J if j[0][0]=='1']+(lambda p:p if 'every' in ARG else rr.sample(p,120))([j for j in J if j[0][0]=='2'])      # 'every': all pairs, minutes; else 120 of them by lot
    J+=[('c%d'%i,{k:rr.choice(v) for k,v in R.items()}) for i in range(60)]
    g={}; exec(open('players.py').read(),dict(WHO=(g0:={}),__builtins__=__builtins__),g); fe=g['from_engine']
    H=[('h%d'%i,fe(dict(id=i,batSpeed=rr.gauss(71.7,2.7),swingPath=rr.gauss(0,1)))['asked']) for i in range(60)]; J+=H
    with ProcessPoolExecutor(4) as ex: A=list(ex.map(job,J,chunksize=2)); O=np.array(list(ex.map(out,[a[3] for a in A if a[0][0]=='h'],chunksize=2))); GV={a[0]:a[3] for a in A}; A=[a[:3] for a in A]
    print(len(J),'bodies',round(time.time()-t0),'s')
    for p in('1','2','c','h'):
        N=[(S_,GV[n]) for n,S_,_ in A if n[0]==p]; c=collections.Counter(); m={}
        for a,b in N:
            for k in b:
                if k in a and a[k] is not None and abs(b[k]-a[k])>.02*(R[k][1]-R[k][0] if k in R else 1): c[k]+=1; m[k]=max(m.get(k,0),abs(b[k]-a[k]))
        print('guard, group',p,'gave way in',sum(any(k in a and a[k] is not None and abs(b[k]-a[k])>.02 for k in b) for a,b in N),'of',len(N),{k:(v,round(m[k],1)) for k,v in c.most_common()})
    P=A[0][2]; mg=lambda k:1. if any(w in k for w in('spine','head','cross','together','balance','reach')) else 10.
    def bad(W):
        r={}
        for k,(v,l,t) in W.items():
            if k=='_reach':
                if v>1: r[k]=(v,0,t)
                continue
            hi=v>l; b=P[k][0] if k in P else l; ex=(v-max(b,l)) if hi else (min(b,l)-v)
            if ex>mg(k): r[k]=(round(float(v),1),l,round(float(t),2))
        return r
    B={n:bad(W) for n,_,W in A}; S={n:s for n,s,_ in A}
    print('plain over limit:',{k:round(float(v[0]),1) for k,v in P.items()})
    for p,l in(('1','one dial at an end'),('2','two dials'),('c','all dials at ends'),('h','random hitters')):
        N=[n for n in B if n[0]==p and n!='plain']; print(l,len(N),'broken',sum(bool(B[n]) for n in N)); c=collections.Counter(k for n in N for k in B[n]); w={k:max((B[n][k] for n in N if k in B[n]),key=lambda x:abs(x[0]-x[1])) for k in c}; [print('    %-34s %4d worst %s'%(k,v,w[k])) for k,v in c.most_common(9)]
    one={n[2:] for n in B if n[0]=='1' and B[n]}; print('singles broken:',{n:B['1 '+n] for n in one})
    pr=[n for n in B if n[0]=='2' and B[n] and not any(x in one for x in n[2:].split())]; print('pairs broken where each alone is fine:',len(pr)); [print('   ',n[2:],B[n]) for n in pr[:40]]
    C=[n for n in B if n[0]=='c']; ks=list(S[C[0]]); print('all-ends: share broken by dial value'); [print('   ',k,{x:round(float(np.mean([bool(B[n]) for n in C if S[n][k]==x])),2) for x in sorted({S[n][k] for n in C})}) for k in ks]
    print('random hitters, 1/10/50/90/99%'); [print('   %-22s'%n,np.percentile(O[:,i],[1,10,50,90,99]).round(1)) for i,n in enumerate(['bat speed','attack angle','direction, + pull','tilt','length from -150 ms','feet apart','stance, - is open','contact ahead (stance)','hands height','bat up in stance'])]
