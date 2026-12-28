# 7b2r3 (551): the plays in each step of the turn, by our clock with the ramp on: plays, held, out (of outfielders' catches to 50 degrees, a man on third).   python3 -W ignore step4.py
import sys; sys.argv[1:]=['/root/w/r10','104 105 106 107','l1']; from steps51 import *
B=[-9,-.6,-.4,-.2,0,.2,.4,.6,9]
if __name__=='__main__':
    for n,ys in (('2024, 2025',[2024,2025]),('2026',[2026]),('2021 to 2023',[2021,2022,2023])):
        m=MM[(MM.kind=='f3h')&(MM.la<=50)&MM.y.isin(ys)]; m=m.assign(m=m.m+ramp(m.A)); print(n,'| to spare on our clock:',B)
        for a,b in zip(E[:-1],E[1:]): x=inn(m,a,b); print('  %3d to %3d  '%(a,b)+' | '.join('%4d held %3d out %2d'%(len(q),(q.tried==0).sum(),q.out.sum()) for q in (x[(x.m>i)&(x.m<=j)] for i,j in zip(B[:-1],B[1:]))))
