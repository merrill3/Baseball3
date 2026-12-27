# 7b2a2, a pointer: where our right-handers' bats point too little to the pull side on low balls: by the pitcher's hand, kind of pitch, place.   python3 hand.py > out/hand.txt
from lib72 import *
m=pd.read_pickle('/root/w/m.pkl'); m=m[m.y.isin((2024,2025))&(m.la<10)&m.ad.notna()&m.aa.notna()]; r=[]
for s in (104,105,106,107):
    f='/root/w/r2/g-%d'%s; d=pd.DataFrame(np.fromfile(f+'.f32','f4').reshape(-1,34)[:,[0,1,2,3,4,9,14,30,32]].astype('f8'),columns='R t ad ins z release_speed r la pr'.split()); d['meant']=np.fromfile(f+'.dir','f4').reshape(-1,10)[:,6]; r.append(d)
o=pd.concat(r); o=o[(o.la<10)&(o.meant>-900)]; o['R']=o.R==1; o['same']=o.R==(o.pr==1); N='FF SI FC SL ST CU CH FS'.split(); o['pitch_type']=[N[int(i)] if i>=0 else '' for i in o.t]; G=dict(FF='fast',SI='sinker',FC='cutter',SL='breaking',ST='breaking',CU='breaking',KC='breaking',SV='breaking',CH='off-speed',FS='off-speed'); 
for n,q in (('fair',(m[m.fair],o[o.r==2])),('touched, in front',(m,o))):
    a,b=q
    for R in (True,False):
        print(n,'R' if R else 'L','the bat, all: MLB %.2f ours %.2f'%(S(a,R).ad.mean(),S(b,R).ad.mean()),'| same hand %.2f %.2f, share %.2f %.2f'%tuple(v for f in (lambda d:d.ad[d.same].mean(),lambda d:d.same.mean()) for v in (f(S(a,R)),f(S(b,R)))),'| other hand %.2f %.2f'%tuple(S(d,R).ad[~S(d,R).same].mean() for d in (a,b)))
        for k in ('fast','sinker','cutter','breaking','off-speed'): u,v=[S(d,R)[S(d,R).pitch_type.map(G)==k] for d in (a,b)]; print('     %-10s share %.3f %.3f bat %.2f %.2f'%(k,len(u)/len(S(a,R)),len(v)/len(S(b,R)),u.ad.mean(),v.ad.mean()))
