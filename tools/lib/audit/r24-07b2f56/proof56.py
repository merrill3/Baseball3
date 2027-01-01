# 7b2f56: proof, and the composites' caches for the 75-row readers.   python3 -I -W ignore proof56.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib56 import *; sys.path.insert(0,AUD+'/r24-07b2f50'); from lib50 import *; from lib26 import mix,bat; from multiprocessing import Pool
def cnt(a):   # by band: balls in play, fouls among them; low balls lib33 reads; games
    n=np.zeros((3,2)); g=0; nul=0
    for s in SE:
        d=pd.concat([pd.read_csv(f,sep='\t',usecols='game_pk inplay foul launch_speed'.split()) for f in glob.glob(W+'s31/%s-%d/pitches-*.tsv.gz'%(a,s))]); g+=d.game_pk.nunique(); q=d[d.inplay.astype(bool)]; assert q.foul.sum()==0; nul+=q.launch_speed.isna().sum(); n[:,0]+=np.bincount(np.digitize(q.launch_speed,[75,95]),minlength=3)
        x=np.fromfile(W+'s651/%s-%d.f32'%(a,s),'f4').reshape(-1,102); x=x[(x[:,5]!=-1)&(x[:,5]!=-3)&(x[:,23]==0)&(x[:,1]<9.5)]; n[:,1]+=np.bincount(np.digitize(x[:,0],[75,95]),minlength=3)
    return a,n/np.array([g,g*28/30]),nul
if __name__=='__main__':
    p=Out('proof.txt'); A8=['t16f','k50','k75','k150']; A8+=[a+'n' for a in A8]
    with Pool(4) as P: C={a:(n,u) for a,n,u in P.map(cnt,A8,chunksize=1)}
    proof(['t16f','k50','k75','k150']); D=json.load(open(W+'proof33.json')); p('balls in play a game (fouls out), all | low. MLB %.1f | %.1f'%tuple(D['MLB'][:2]))
    for a in A8[:4]: p('%-5s %.1f | %.1f ; low by band %s ; no exit speed %d'%(a,*C[a][0].sum(0),' '.join('%.2f'%x for x in C[a][0][:,1]),C[a][1]))
    for a in ('P','Q','R','Pn','Qn','Rn'): n=np.array([C[x][0][i] for i,(x,_) in enumerate(parts(a))]); D[a]=[*n.sum(0),0]; p('%-5s %.1f | %.1f ; low by band %s'%(a,*n.sum(0),' '.join('%.2f'%x for x in n[:,1])))
    for a in A8: D.setdefault(a,[*C[a][0].sum(0),0])
    json.dump({k:[float(v) for v in x] for k,x in D.items()},open(W+'proof33.json','w')); T50('MLB'); m=M48(); M=mlb26()
    with Pool(4) as P: P.map(O48,A8,chunksize=1)
    for a in ('P','Q','R','Pn','Qn','Rn'): o=glue(O48,a); o['wb']=mix(M,o,bat); o.to_pickle(W+'f48-%s.pkl'%a)
    print('frames',{a:len(O48(a)) for a in ('t16f','P','Q','R')})
