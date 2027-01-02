# 757: CHOSEN AFTER the simulation of plan.md was read (its cap of four alone fails right models in C and D). Other caps; the years' common move taken out of C and D as one row of its own.   python3 -I -B -W ignore after757.py
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib757 import *; import sim757 as Z
T=20000; ORD=(3,0,1,2,4,5); base={k:(dict(v) if isinstance(v,dict) else v) for k,v in Z.__dict__.items() if k in ('p','p2','dv','s','Y','sy','sd','tau','eJ','G','SIZE')}
LT=np.eye(NR); iD=np.flatnonzero(G=='D'); iC=np.flatnonzero(G=='C')[1:]
for i in (iD,iC): LT[np.ix_(i,i)]-=1/len(i)
lev=np.zeros((2,NR)); lev[0,iD]=1/len(iD); lev[1,iC]=1/len(iC); LT=np.vstack([LT,lev]); GL=np.append(G,['D','C']); NL=NM+[('D','level, all 36','mean'),('C','foul speed level, all 16','mean')]
def shift():
    w=np.load(W+'/wt757.npy'); h=np.zeros(NR)
    for t,i in Z.LINES: h[list(i)]=-.5*Z.line_(base['p']['all'],i,w)[0]*ST
    for a in range(18,36,3): h[a:a+3]=-.5*(base['p']['all'][a+2]-base['p']['all'][a])/8*ST[[2,4,6]]
    return h
def level(on):   # every vector through the same straight map, errors made again
    if not on: Z.__dict__.update(base); return
    f=lambda v:v@LT.T; Z.p={k:f(v) for k,v in base['p'].items()}; Z.p2={k:f(v) for k,v in base['p2'].items()}; Z.dv={k:f(v) for k,v in base['dv'].items()}; Z.s={k:v.std(0,ddof=1) for k,v in Z.dv.items()}; Z.Y=f(base['Y']); Z.sy=np.stack([Z.s[k] for k in Z.Yk]); Z.sd=Z.Y.std(0,ddof=1); Z.tau=np.sqrt(np.maximum(0,Z.sd**2-(Z.sy**2).mean(0))); Z.eJ=np.maximum(Z.s['judged'],Z.sd/np.sqrt(3)); Z.G=GL; Z.SIZE=[(GL==g).sum() for g in GS]
def count(z): a=np.abs(z); return np.stack([(a[...,Z.G==g]>2).sum(-1) for g in GS],-1),np.stack([a[...,Z.G==g].max(-1) for g in GS],-1)
def small(n,x,c,t=.9):   # smallest k
    for k in range(13):
        if ((n<=k)&(x<=c)).mean()>=t: return k
def form(name,caps,lv):
    level(lv); z,_,Yv=Z.sim(T); n,x=count(z); print('\n==',name); K=[small(n[:,i],x[:,i],caps[i]) for i in range(6)]
    if None in K: print('   9 in 10 not reached by any k in:',*(GS[i] for i in range(6) if K[i] is None),'| the others k',*('%s %s'%(GS[i],K[i]) for i in range(6) if K[i] is not None),'| caps alone pass',*('%s %.1f'%(GS[i],100*(x[:,i]<=caps[i]).mean()) for i in range(6)),'all %.1f'%(100*(x<=np.array(caps)).all(1).mean())); return
    al=lambda K:100*((n<=np.array(K))&(x<=np.array(caps))).all(1).mean(); K0=list(K); a0=al(K); j=0
    while al(K)<90 and j<24: K[ORD[j%6]]+=1; j+=1
    h=shift(); h=h@LT.T if lv else h; nh,xh=count(Z.sim(T,h)[0]); ps=lambda n,x,K:100*((n<=np.array(K))&(x<=np.array(caps))).mean(0)
    print('   k a group',dict(zip(GS,K0)),'pass',Z.pc(ps(n,x,K0)/100),'| all at once %.1f'%a0); print('   k raised ',dict(zip(GS,K)),'pass',Z.pc(ps(n,x,K)/100),'| all at once %.1f%s'%(al(K),'' if al(K)>=90 else ' (NOT reached; the caps alone %.1f)'%(100*(x<=np.array(caps)).all(1).mean())),'| half the slope passes',Z.pc(ps(nh,xh,K)/100))
    yz=Z.yearz(Z.Y,False); c,m=count(yz); print('   MLB years fail with the raised k:','; '.join('%s: %s'%(Z.Yk[a],' '.join('%s (%d past two, largest %.1f)'%(GS[i],c[a,i],m[a,i]) for i in range(6) if c[a,i]>K[i] or m[a,i]>caps[i]) or 'none') for a in range(3))); sz=Z.yearz(Yv,False); cs,ms=count(sz); print('   a made year passes',Z.pc(((cs<=np.array(K))&(ms<=np.array(caps))).mean((0,1))))
    return K
if __name__=='__main__':
    d=own(theirs()); d=d[touched(d,9)]; np.save(W+'/wt757.npy',np.bincount(np.clip(np.round(d.d/2),-4,4).astype(int)+4)/len(d)); R={}
    for c in (4,5,6,8): R['cap %d'%c]=form('none past %d, rows as planned'%c,[c]*6,False)
    R['C, D 8']=form('none past 4 in A, B, E, F; past 8 in C and D',[4,4,8,8,4,4],False)
    for c in (4,5,6,8): R['level, cap %d'%c]=form('C and D less their own mean, the mean as one more row; none past %d'%c,[c]*6,True)
    json.dump(R,open(W+'/kafter757.json','w')); level(True); print('\nlevel rows: years',[(NL[j][0],Z.Y[:,j].round(2).tolist(),'judged %.2f (%.2f)'%(Z.p['judged'][j],Z.eJ[j])) for j in (NR,NR+1)],'| share of the years\' variance in D and C that is the common move: %.2f %.2f'%tuple(1-(Z.Y[:,i].var(0)).sum()/(base['Y'][:,i].var(0)).sum() for i in (iD,iC)))
