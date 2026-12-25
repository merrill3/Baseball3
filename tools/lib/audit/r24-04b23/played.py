# The brief's gates on played balls: by pitch kind and depth (in the inches the engine now uses, .s16; time=1: by the swing's time alone, the old ruler), launch bands, types.   SCR=.. python3 played.py ARM:901,902 [time=1]
from sim23 import *
M=mlb(); P=lambda x,f='%5.1f':' '.join(f%y for y in x)
def fair(arm,seeds):
    L=[]
    for s in seeds:
        p=f'{S}/pit16/{arm}-{s}'; x=np.fromfile(p+'.s15','<f4').reshape(-1,20); c=np.fromfile(p+'.s16','<f4').reshape(-1,8); i=c[:,0].astype(int); at=dict(zip(i,c[:,6])); foul=c[:,1]; o=pd.DataFrame(dict(t=x[:,1].astype(int),la=x[:,11],ev=x[:,12],pull=-x[:,19],time=x[:,14],dep=[at[int(k)]+1.6 for k in x[:,0]])); 
        b=np.fromfile(p+'.bip','<f4').reshape(-1,17); A=np.round(np.maximum(20,x[:,12]),1)*10; B=np.round(np.clip(x[:,11],-80,89),1)*10; k=0; I=[]; J=[]  # the balls that stayed fair (.bip), in order, with where they were fielded
        for m,(e,l) in enumerate(b[:,:2]*10):
            q=k
            while q<min(k+60,len(A)) and (abs(A[q]-e)>1.01 or abs(B[q]-l)>1.01): q+=1
            if q<min(k+60,len(A)): I.append(q); J.append(m); k=q+1
        o=o.iloc[I].reset_index(drop=True); o['pull']=b[J,3]; o.attrs.update(hit=len(c),lost=1-len(J)/len(b)); L.append(o); print(arm,s,'balls not matched %.4f'%(1-len(J)/len(b)))
    d=pd.concat(L,ignore_index=True); return d,sum(q.attrs['hit'] for q in L)
if __name__=='__main__':
    for a in sys.argv[1:]:
        if '=' in a: continue
        n,s=a.split(':'); d,N=fair(n,s.split(',')); d=d[abs(d.pull)<45]; dep=d.time if 'time=1' in sys.argv else d.dep; r=read(dep.values.astype(float),d.t.values,d.la.values.astype(float),d.ev.values.astype(float),d.pull.values.astype(float),np.ones(len(d))); G=np.array([2,2,2,3,99,99,5]); G=np.array([4,2,4,3,99,99,5]); bad=0
        print(n,s,len(d),'fair balls, fouls %.2f %% of balls hit'%(100*(1-len(d)/N))); print('kind, depth | exit 10 50 90 MLB / ours | launch median | under -10 % | 50+ % | pulled 15+ %')
        for i in range(18): x,y=M['D'][i],r['D'][i]; e=abs(x-y)>G; bad+=e.sum(); print('%-8s %d |'%(KN[i//6],i%6+1),P(x[:3],'%3.0f'),'/',P(y[:3],'%3.0f'),'| %3.0f %3.0f | %3.0f %3.0f | %3.0f %3.0f | %3.0f %3.0f'%(x[3],y[3],x[4],y[4],x[5],y[5],x[6],y[6]),' '.join(k for k,z in zip(['ev10','ev50','ev90','launch','','','pull'],e) if z))
        print('gates out of 90:',bad); print('launch bands MLB',P(M['L']),'\n            ours',P(r['L']),'most off %.1f'%abs(M['L']-r['L']).max()); print('type exit speed off',P(r['ty'][:,0]-M['ty'][:,0]),'mean size %.2f'%abs(r['ty'][:,0]-M['ty'][:,0]).mean(),'| launch off',P(r['ty'][:,1]-M['ty'][:,1]),'mean size %.2f'%abs(r['ty'][:,1]-M['ty'][:,1]).mean(),'| all %.1f / %.1f'%(M['ev'],r['ev']))
