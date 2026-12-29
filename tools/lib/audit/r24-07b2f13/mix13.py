# 7b2f13 (667), part 1: MLB's third baseman against left-handers as two depths: two normals through the 15 ft squares (share, both places, one sd across, a sd deep each), nobody on and a man on first; writes mix13.json, offsets from the two's own middle. Counts only.   python3 -I -W ignore mix13.py
import sys,json; exec(open('../r24-07b2f12/fit12.py').read().split('def job(t)')[0].replace("open('start12.py')","open('../r24-07b2f12/start12.py')")); C0=lambda x,y:np.unique(np.c_[x,y],axis=0,return_counts=True)
def two(x,y):
    x,y=np.asarray(x,float),np.asarray(y,float); r0,a0=np.hypot(x.mean(),y.mean()),np.arctan2(x.mean(),y.mean()); k=(abs(x-x.mean())<60)&(abs(y-y.mean())<60); x,y=x[k],y[k]; c,n=C0(x,y); gx=np.arange(c[:,0].min()-15,c[:,0].max()+16,15); gy=np.arange(c[:,1].min()-15,c[:,1].max()+16,15); C=np.array([(a,b) for a in gx for b in gy]); I={tuple(z):i for i,z in enumerate(C)}; W=np.zeros(len(C)); W[[I[tuple(z)] for z in c]]=n
    PX=C[:,0,None]+U; PY=C[:,1,None]+V; R=np.hypot(PX,PY); T=np.arctan2(PX,PY)
    def dens(b):
        p=1/(1+np.exp(-b[0])); s=np.exp(b[5]); q=0
        for w,i,j in ((p,1,6),(1-p,3,7)): e=np.exp(np.clip(b[j],-1,3.5)); q=q+w*np.exp(-.5*(((T-a0)*r0-b[i+1])**2/s**2+(R-r0-b[i])**2/e**2))/(s*e)
        q=q.mean(1); return .985*q/q.sum()+.015/len(C)
    f=lambda b:-(W*np.log(dens(b))).sum()/W.sum()
    z=min((minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=6000,maxfev=6000,xatol=.003,fatol=1e-8)) for x0 in ([-1.,-28,-5,6,1,1.6,1.8,1.5],[-1.5,-35,-10,6,1,1.6,1.8,2],[0,-15,-5,10,3,1.8,2,1.5])),key=lambda z:z.fun); return z.x,z.fun,W,C,r0,a0,dens
if __name__=='__main__':
    O={}
    for st,s in ((0,'empty'),(1,'first')):
        z=m[(m.pos==5)&(m.st==st)&(m.L==1)&m.low]; b,l,W,C,r0,a0,dens=two(z.x,z.y0); p=1/(1+np.exp(-b[0])); d1,x1,d2,x2=b[1:5]; sd=np.exp(np.clip(b[[6,7]],-1,3.5)); c=np.exp(b[5]); md,mx=p*d1+(1-p)*d2,p*x1+(1-p)*x2; one=fit(z.x,z.y0); W1=W.sum()
        print('%s: %d plays. two depths: %.2f of them at %.1f ft (%.1f across), sd deep %.1f; %.2f at %.1f ft (%.1f across), sd deep %.1f; sd across %.1f; both together sd across %.1f deep %.1f; one normal: %.1f ft %.1f deg, across %.1f deep %.1f'%(s,len(z),p,r0+d1,x1,sd[0],1-p,r0+d2,x2,sd[1],c,np.sqrt(c*c+p*(1-p)*(x1-x2)**2),np.sqrt(p*sd[0]**2+(1-p)*sd[1]**2+p*(1-p)*(d1-d2)**2),*one))
        for y in (2024,2025,2026): q=z[z.y==y]; e=two(q.x,q.y0)[0]; g=1/(1+np.exp(-e[0])); print('   %d: %.2f at %+.1f, %+.1f; deep apart %.1f; sd across %.1f'%(y,g,e[1],e[3],e[3]-e[1],np.exp(e[5])))
        F=dens(b); R=np.hypot(C[:,0],C[:,1]); print('   share of the squares by feet from home, MLB; two depths: '+' '.join('%d-%d %.1f %.1f;'%(a,a+15,100*W[(R>=a)&(R<a+15)].sum()/W1,100*F[(R>=a)&(R<a+15)].sum()) for a in range(60,166,15)))
        O[s]=[[round(p,3),round(d1-md,2),round(x1-mx,2),round(sd[0],2)],[round(1-p,3),round(d2-md,2),round(x2-mx,2),round(sd[1],2)],round(c,2)]
    json.dump(O,open('mix13.json','w')); print(O)
