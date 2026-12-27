# 4c on paper: the sizes. From shadow.js's arms (0 the game, 1 the levers at none, 2.. one lever moved) and MLB's gaps by type (contact.py's way), solve each type's three numbers, the one for meeting it off center and the left-hander's.
#   python3 -I fit.py fit MLBDIR@2024,2025 PREFIX STEPS.json OUT.json [BASE.json]     python3 -I fit.py show MLBDIR@years PREFIX (gaps of every arm beside MLB's)
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib4c import *; from contact import adj
Q=['bs','ev','la','miss','sweet','grd']; K=['swing','miss','over','meet']
def mlb(a):
    x,_,y=a.partition('@'); D=load(x,[int(k) for k in y.split(',')]); return D[(D.t>=0)&~D.switch&D.z.notna()&D.in_.notna()]
def gaps(D):
    "{L: 9 x 4 x 2}: opposite less same by type (row 8: all), with errors"
    D=D.assign(sweet=D.la.between(8,32).where(D.la.notna())*100.,grd=(D.la<8).where(D.la.notna())*100.); G={}
    for L in (True,False):
        q=D[D.L==L]; w,_=hold(q) if 'pa' in q else (np.ones(len(q)),0); m=(w>0)&q.sw.values; q=q[m]; w=w[m]; pl=cell(q)*3+q.s.values; o=np.zeros((9,6,2))
        for t in range(9):
            i=np.ones(len(q),bool) if t==8 else q.t.values==t
            for j,k in enumerate(Q): o[t,j]=adj(q[i],w[i],q[k].values[i].astype(float)*(100 if k=='miss' else 1),(pl+q.t.values*147)[i])
        G[L]=o
    return G
def shadow(pre,seeds=(104,105,106,107)):
    A={}
    for s in seeds:
        a=np.fromfile('%s-%d.f32'%(pre,s),'<f4').reshape(-1,14)
        for k in np.unique(a[:,0]):
            b=a[a[:,0]==k]; r=b[:,9]; A.setdefault(int(k),[]).append(pd.DataFrame(dict(t=b[:,1].astype(int),L=b[:,2]>0,same=b[:,2]==b[:,3],u=b[:,4].astype(int)*1000+s,s=b[:,6].astype(int),in_=b[:,7],z=b[:,8],sw=True,miss=r==0,X=r==2,ev=b[:,10],la=b[:,11],pull=b[:,12],bs=b[:,13])))
    A={k:pd.concat(v,ignore_index=True) for k,v in A.items()}; x=A[0]; n=x.groupby('u').L.nunique(); ok=~x.u.isin(n.index[n==2]).values; w=x.groupby(['u','same']).size().unstack(fill_value=0); return {k:v[ok].reset_index(drop=True) for k,v in A.items()}
def line(n,G):
    for L in (True,False): print('%-8s %s '%(n,'left ' if L else 'right')+' | '.join('%s %+.2f %+.1f %+.1f %+.1f, %+.1f %+.1f'%((T+['ALL'])[t],*G[L][t,:,0]) for t in range(9)))
if __name__=='__main__' and sys.argv[1]=='step':   # step MLB PREFIX_CHECK PREFIX_J STEPS OUT BASE: one correction, from what arm 2 left over with BASE's numbers on
    sys.argv=[sys.argv[0],'fit',sys.argv[2],sys.argv[4],sys.argv[5],sys.argv[6],sys.argv[7],sys.argv[3]]
if __name__=='__main__':
    M=gaps(mlb(sys.argv[2])); S=shadow(sys.argv[3]); G={k:gaps(v) for k,v in S.items()}; print('bat mph, exit speed mph, launch, misses, 8 to 32 degrees, ground balls, points; opposite less same'); line('MLB',M)
    for k in G: line('arm %d'%k,G[k])
    if len(sys.argv)>6: r=[(k,S[k].miss.mean()*100,S[k].ev.mean(),(S[k].ev>=95).sum()/S[k].X.sum()*100,S[k].la.mean()) for k in S]; print(r)
    if sys.argv[1]=='fit':
        st=json.load(open(sys.argv[4])); J=np.zeros((8,6,4))   # type, measure, lever
        for j,k in enumerate(K):
            for t in range(8): J[t,:,j]=np.mean([(G[2+j][L][t,:,0]-G[1][L][t,:,0])/st[k]*1. for L in (True,False)],axis=0)
        if len(sys.argv)>7: G[1]=gaps(shadow(sys.argv[7])[2]); line('BASE on',G[1])
        # unknown: 8 x 4 by type, 3 left (swing, miss, square)
        if len(sys.argv)>7: G[1]=gaps(shadow(sys.argv[7])[2]); line('BASE on',G[1])
        # unknown: swing, miss, over by type (8 x 3), square (one number), what left-handers add to swing, miss, square
        n=28; A=[];b=[]; tol=[.15,.4,1.0,.7,.7,.7]
        for L,sg in ((True,-1),(False,1)):
            for t in range(8):
                for i in range(6):
                    r=np.zeros(n); r[t*3:t*3+3]=J[t,i,:3]; r[24]=J[t,i,3]; r[25]=sg*J[t,i,0]; r[26]=sg*J[t,i,1]; r[27]=sg*J[t,i,3]; w=1/np.hypot(M[L][t,i,1],tol[i]); A.append(r*w); b.append((M[L][t,i,0]-G[1][L][t,i,0])*w)
        for t in range(8):
            for j,p in enumerate((1.5,.1,.6)): r=np.zeros(n); r[t*3+j]=.5/p; A.append(r); b.append(0.)
        x=np.linalg.lstsq(np.array(A),np.array(b),rcond=None)[0]; h={'lefties':.28}
        for j,k in enumerate(K[:3]): h[k]={T[t]:round(float(x[t*3+j]),3) for t in range(8)}
        h['meet']=round(float(x[24]),3); h['left']={'swing':round(float(x[25]),3),'miss':round(float(x[26]),3),'meet':round(float(x[27]),3)}
        if len(sys.argv)>6:
            B=json.load(open(sys.argv[6]))
            for k in K[:3]: h[k]={t:round(h[k][t]+B[k][t],3) for t in T}
            h['meet']=round(h['meet']+B['meet'],3); h['left']={k:round(h['left'][k]+B['left'].get(k,0),3) for k in h['left']}
        h['place']=.045; h['left']['place']=-.01
        json.dump(h,open(sys.argv[5],'w')); print(json.dumps(h)); print('J of all types, mean:',np.round(J.mean(0),2).tolist())
