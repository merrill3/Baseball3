# 7b2h7, 1: the level. Fewest numbers that bring feet and seconds inside 515's gates at the ground, fitted on 2024 and 2026, even games; read on odd games and on 2025.   python3 -W ignore level.py
from lib7 import *
G4=json.load(open(HERE+'/../r24-07b2h4/arms/g4.json')); B0={'BALL.lift':.002626,'BALL.drag':G4['BALL.drag'],'BALL.bend.sat':.6807,'BALL.bend.W':27.68}; ST={'BALL.lift':-.05,'BALL.drag':.01,'BALL.bend.sat':.1,'BALL.bend.W':.1}
kD=(D.y!=2025)&(D.game_pk%2==0); kS=(S.y!=2025)&(S.game_pk%2==0)
v=lambda o:np.r_[feet(o[0],kD)/3,secs(o[1],kS)/.05]   # in gates
o0=gates('today (g8\'s ball)'); v0=v(o0); sets=(['BALL.lift','BALL.drag'],['BALL.lift','BALL.drag','BALL.bend.sat'],['BALL.lift','BALL.drag','BALL.bend.W'],list(B0)); C={}
for free in sets:
    x=np.zeros(len(free)); r=v0; J=np.c_[tuple((v(fl(None,{n:1+ST[n]}))-v0)/ST[n] for n in free)]
    for it in range(3):
        s=np.linalg.lstsq(np.r_[J,np.eye(len(free))*.3],np.r_[-r,-x*.3],rcond=None)[0]; x=x+s; o=fl(None,{n:1+a for n,a in zip(free,x)}); r=v(o)
    nm='+'.join(n.split('.')[-1] for n in free); C[nm]={n:round(1+a,5) for n,a in zip(free,x)}; print('\n\n==',nm,C[nm],'rms in gates %.2f, worst %.2f (today %.2f, %.2f)'%(np.sqrt((r**2).mean()),abs(r).max(),np.sqrt((v0**2).mean()),abs(v0).max())); gates(nm+', odd games',o=o,odd=True); gates(nm+', all games',o=o)
json.dump(C,open(O7+'level.json','w'))
