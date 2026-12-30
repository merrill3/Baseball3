# 7b2u19 part 1: both verdicts on 686's 30 rows and guards, by 686's reader.   python3 -W ignore sheet687.py > out/sheet.txt
from lib687 import *
L=json.load(open(HB+'/rule684.json')); C,E=[(lambda x:(x.update(bands(a,S)),x)[1])(rows30(a,S)) for a,S in (('c4',list(range(679,683))),('e4',S4))]
for part in ('rows','guard'):
    print('THE '+part.upper()+' past two in either (c4 on 679 to 682; e4 on 683 to 686): MLB (error) | c4 (error) off | e4 (error) off | of the gap closed'); n=[[0,0],[0,0]]
    for k,m in L[part].items():
        z=[(x[k][0]-m[0])/np.hypot(m[1],x[k][1]) for x in (C,E)]
        for i in (0,1): n[i][0]+=abs(z[i])>2; n[i][1]+=abs(z[i])>3
        if max(map(abs,z))>2: a,b=[abs(x[k][0]-m[0]) for x in (C,E)]; print('  %-42s %6.2f (%.2f) | %6.2f (%.2f) %+5.1f | %6.2f (%.2f) %+5.1f | %s'%(k.strip(),*m,*C[k][:2],z[0],*E[k][:2],z[1],'%.0f%%'%(100*(1-b/a)) if a>b and abs(z[0])>2 else '-' if abs(z[0])<=2 else 'none, further off'))
    print('  past two, past three: c4 %d, %d; e4 %d, %d'%(*n[0],*n[1]))
