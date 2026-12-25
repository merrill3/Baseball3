# The ruler from the other side: the place each fair ball of MLB's must have met the bat for its launch (offs.py's D), beside Savant's own steps for fair balls, by type. Fair balls all have a launch, so nothing is missing. Prints, by type, middle and spread both ways, and what blur and zero join them.   SCR=.. python3 inv15e.py
from ruler15e import *
def fit(h,D):   # blur and zero that turn D into Savant's steps
    w=np.histogram(D,np.append(G,G[-1]+.01)-.005)[0]; w=w/w.sum(); r=min((minimize(lambda v:((bins(w,abs(v[0]),v[1])-h)**2).sum()*1e4,[a,0],method='Nelder-Mead') for a in(.3,.8)),key=lambda r:r.fun); return abs(r.x[0]),r.x[1],np.sqrt(r.fun/9),bins(w,abs(r.x[0]),r.x[1])
if __name__=='__main__':
    d=pd.read_pickle(S+'/m/con.pkl'); d=d[(d.y>=2025)&d.fair]; print('fair balls | Savant middle, spread | from launch middle, spread | blur, zero, misfit in points | steps -3..3 Savant / from launch')
    for t in T:
        x=d[d.t==t].D.values; h=z(2,t); h=h/h.sum(); m=(h*K).sum(); s=np.sqrt((h*K*K).sum()-m*m); b,c,f,q=fit(h,x); print('%s %5.2f %.2f | %5.2f %.2f | %.2f %+.2f %.2f | %s / %s'%(t,m,s,x.mean(),x.std(),b,c,f,' '.join('%4.1f'%v for v in 100*h[1:8]),' '.join('%4.1f'%v for v in 100*q[1:8])))
    print('the same, the miss taken square to the way ball and bat close on each other (Savant\'s is the nearest they pass), and with half or no lift from the pitch\'s spin')
    import offs
    def closing(x): vb,va,g,p=x.release_speed.values*.915,x.bat_speed.values,-x.vaa.values,x.attack_angle.values; g,p=np.radians(g),np.radians(p); return np.arctan2(vb*np.sin(g)+va*np.sin(p),vb*np.cos(g)+va*np.cos(p))
    y=pd.concat([d[d.t==t].sample(min(12000,(d.t==t).sum()),random_state=1) for t in T])
    SP0=dict(offs.SP)
    for sc in(1,.5,0):
        offs.SP.update({k:v*sc for k,v in SP0.items()})
        for sq in(0,1):
            r=[]
            for t in T:
                x=y[y.t==t]; D=offs.back(x); D=R*np.sin(np.arcsin(D/R)-closing(x)) if sq else D; h=z(2,t); h=h/h.sum(); m=(h*K).sum(); r.append((m-D.mean(),np.sqrt((h*K*K).sum()-m*m)-D.std()))
            q=np.array(r); w=np.array([len(d[d.t==t]) for t in T]); a=(w*q[:,0]).sum()/w.sum(); print('spin x%.1f, %s: Savant less launch, middle by type %s | all %+.2f, types off it by %.2f, most %.2f | spread %s'%(sc,'closing path' if sq else 'level       ',' '.join('%+.2f'%v for v in q[:,0]),a,np.average(abs(q[:,0]-a),weights=w),abs(q[:,0]-a).max(),' '.join('%+.2f'%v for v in q[:,1])))
