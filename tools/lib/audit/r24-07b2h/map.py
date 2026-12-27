# 7b2h part 1.1: the map. MLB's carry by where it landed, launch, speed and side (10th, 50th, 90th), beside our played balls and MLB's own balls flown through our flight with the draws.   python3 map.py [2026]
from lib7h import *; Y=(2026,) if '2026' in sys.argv else (2024,2025); d=mlb(Y); e=again(d); o=ours(104,105,106,107); print(Y,'MLB',len(d),'ours played',len(o))
HB=['-45','-35','-25','-15','-5','5','15','25','35']
def block(t,m1,m2,m3,base):
    A,B_,C_=table(d,mask=m1),table(e,mask=m2),table(o,mask=m3); S=[]
    print('\n== '+t+' | from'); print('launch            '+' '.join('%13s'%h for h in HB))
    for i in range(7):
        for nm,X in (('MLB',A),('MLB balls, our flight',B_),('played',C_)): print('%4s %-22s'%(LM[i],nm)+' '.join('%4s %4s %4s'%tuple('-' if v!=v else '%.0f'%(v+base[i]) for v in X[i,j,:3]) for j in range(9)))
    for nm,X in (('MLB balls, our flight',B_),('played',C_)):
        for q,l in ((1,'middle'),(3,'mean')):
            N=np.minimum(A[:,:,4],X[:,:,4]); r,mx=off(shape(X[:,:,q]),shape(A[:,:,q]),N); c=X[:,4,q]-A[:,4,q]; print('%-22s shape off (%s) %.1f ft, worst cell %.0f | center less MLB by launch %s | whole level %s'%(nm,l,r,mx,T3(c,1),T3([np.nansum((X[i,:,q]-A[i,:,q])*A[i,:,4])/np.nansum(A[i,:,4]*np.isfinite(X[i,:,q])) for i in range(7)],1)))
        w=lambda T:[np.nansum((T[i,:,2]-T[i,:,0])*np.nan_to_num(A[i,:,4]))/np.nansum(A[i,:,4]*np.isfinite(T[i,:,2])) for i in range(7)]; print('%-22s spread 10th to 90th, by launch %s | MLB %s'%(nm,T3(w(X)),T3(w(A))))
for j in range(3):
    f=lambda x:(x.ev>=EB[j])&(x.ev<EB[j+1]); base=ref(np.full(7,EM[j]),LM); block('%d to %d mph'%(EB[j],EB[j+1]),f(d),f(e),f(o),base)
    for R in (True,False): f2=lambda x:f(x)&(x.R==R); block('%d to %d mph, %s-handers'%(EB[j],EB[j+1],'right' if R else 'left'),f2(d),f2(e),f2(o),base)
