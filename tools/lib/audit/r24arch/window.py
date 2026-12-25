# Does a narrow fair window turn MLB's steady miss by height into MLB's launch angles? Bats pass at underover.py's mean and spread; a ball stays fair only when met within C inches; Nathan's collision gives its launch. One C for all types and heights (state.md 507f).   python3 -I window.py
import numpy as np; from offset import out
P={'FF':([1.66,2.63,3.46],[.26,1.56,2.51],[1.78,1.52,1.57],85,-4.9,19,[6,7,9],9.8),'SI':([1.61,2.49,3.35],[-1.12,.41,1.84],[1.81,1.67,1.66],85,-5.8,14,[4,5,7],12.5),'FC':([1.56,2.52,3.39],[-1.27,.59,2.26],[2,1.79,1.72],82,-6.1,8,[9,9,9],10.4),'SL':([1.4,2.38,3.36],[-1.79,.19,2.14],[1.95,1.75,1.8],78,-7.3,2,[11,11,10],11.6),'ST':([1.45,2.39,3.33],[-1.22,.4,1.88],[2,1.75,1.9],74,-7.4,-4,[11,12,12],9.1),'CU':([1.32,2.34,3.32],[-1.94,-.27,1.2],[1.76,1.6,1.64],73,-9.2,-17,[11,11,10],6.8),'CH':([1.43,2.34,3.31],[-1.36,-.12,1.17],[1.78,1.69,1.79],78,-7.,10,[12,12,12],9.4),'FS':([1.38,2.33,3.36],[-1.79,-.29,1.19],[1.84,1.7,1.76],78,-7.2,7,[11,11,11],8.7)}
r=np.random.default_rng(3); z=r.normal(0,1,60000); e=r.normal(0,1,60000)
print('launch, degrees a foot between low and high: MLB (1.5 to 3.6 ft, all balls in play) | collision with fair window C, inches (soft edge .25)'); C=[1.4,1.7,2.,2.4,9]; E=[]
for t,(ft,mu,sd,vb,v,sp,at,mlb) in P.items():
    o=[]
    for c in C:
        L=[]
        for m,s,a in zip(mu,sd,at):
            D=m+s*z; k=(abs(D)<c+.25*e)&(abs(D)<2.65); L.append(out(D[k],vb,71,-v,a,sp)[0].mean())
        o.append((L[2]-L[0])/(ft[2]-ft[0]))
    E.append([x-mlb for x in o]); print(t,'%.1f'%mlb,'|',' '.join('%5.1f'%x for x in o))
print('C',C,'mean miss',np.round(np.mean(E,0),1),'mean size',np.round(np.abs(E).mean(0),1))
print('50+ degrees, share of balls in play, low middle high; hard window 1.4, then a fading one exp(-(D/c)^2)')
for t in('FF','SL','CU','CH'):
    ft,mu,sd,vb,v,sp,at,mlb=P[t]; o=[]
    for m,s,a in zip(mu,sd,at):
        D=m+s*z; u=r.random(len(D)); q=[]
        for k in((abs(D)<1.4+.25*e)&(abs(D)<2.65),(u<np.exp(-(D/1.5)**2))&(abs(D)<2.65)): L=out(D[k],vb,71,-v,a,sp)[0]; q+= [(L>=50).mean(),L.mean()]
        o.append(q)
    print(t,'hard',' '.join('%.3f'%x[0] for x in o),'| fading 1.5',' '.join('%.3f'%x[2] for x in o),'launch a foot %.1f (MLB %.1f)'%((o[2][3]-o[0][3])/(ft[2]-ft[0]),mlb))
