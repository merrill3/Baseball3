# 7b2r6 part 3: outs with more than .8 s to spare; both runners moving on a fly; first to home on a double; `quick` cut short.   python3 -W ignore extra.py > out/extra.txt
from airlib import *
Q=[('hbf',[591,592,593,594,595,596,597,598],'/root/w/r632'),('hbf',[603,604,605,606],'/root/w/r632'),('hbf',[619,620,621,622],'/root/w/r619')]
m=pd.read_pickle('/root/w9/m.pkl'); m=m[(m.y>=2024)]; des=m.drop_duplicates('ab').set_index('ab').des
print('OUTS WITH .8 s OR MORE TO SPARE, tag-ups (MLB, catches at the glove; home .53, turn .45)')
f=mlbfly(True); f['s']=f.m0+.45*f.ramp+np.where(f.to==4,.53,0)
for y in (2024,2025,2026,0):
    for to in (4,3): d=f[(f.to==to)&((f.y==y)|(y==0))]; k=d.s>=.8; t=d[k&(d.tried>0)]; print('  %s %s: %d chances, %d tries, %d out (%.2f of 100 tries)'%(y or 'all','home' if to==4 else 'third',k.sum(),len(t),t.out.sum(),100*t.out.mean()))
for to in (4,3):
    d=f[(f.to==to)&(f.s>=.8)&(f.out>0)]; print('  their words, to %d:'%to)
    for _,r_ in d.head(14).iterrows(): print('    %.2f s | %s'%(r_.s,str(des.get(r_.ab))[:190]))
print('ONLY THE LEAD RUNNER TAGS UP: outfield flies caught, under two out, two or more men on: of 100, lead moved up, the one behind too')
g=m[(m.pos>=7)&(m.outs<2)&m.events.isin(['field_out','sac_fly','sac_fly_double_play','double_play'])&~m.err&~m.bunt&(m.home_team!='COL')&(m.end>=0)]; W=g.pivot_table(index='ab',columns='frm',values='end',aggfunc='first'); W['occ']=g.drop_duplicates('ab').set_index('ab').occ; W['y']=g.drop_duplicates('ab').set_index('ab').y
for n,o,a,b in (('second and third',6,3,2),('first and third',5,3,1),('first and second',3,2,1),('full, second behind third',7,3,2)):
    for y in (2024,2025,2026,0):
        w=W[(W.occ==o)&((W.y==y)|(y==0))]; L=w[a]>a; B=w[b]>b; Lo=w[a]==0; print('  %-26s %s [%d] lead made it %.1f, both %.1f; the one behind went while the lead stayed %.1f; lead out, the other made it %.1f; %.0f a season both'%(n,y or 'all',len(w),100*L.mean(),100*(L&B).mean(),100*((w[a]==a)&B).mean(),100*(Lo&B).mean(),(L&B).sum()/(3 if y==0 else 1)))
print('FIRST TO HOME ON A DOUBLE: tries of 100, outs of 100 tries, by outs | by field'); M=both.mlb(); O=pd.concat([both.ours(*q) for q in Q],ignore_index=True)
for n,k in (('all',lambda d:d.outs>=0),('none out',lambda d:d.outs==0),('one out',lambda d:d.outs==1),('two out',lambda d:d.outs==2),('left',lambda d:d.pos==7),('center',lambda d:d.pos==8),('right',lambda d:d.pos==9),('under 27 ft/s',lambda d:d.v<27),('28.3 up',lambda d:d.v>=28.3)):
    s=[]
    for d in [M[M.y==y] for y in (2024,2025,2026)]+[M,O]: d=d[d.kind=='d1h']; d=d[k(d)]; s.append('%.1f %.1f [%d]'%(100*d.tried.mean(),100*d.out.sum()/max(1,d.tried.sum()),len(d)))
    print('  %-14s '%n+' | '.join(s)+'   (2024 | 2025 | 2026 | all | ours, 16 seasons)')
print('QUICK CUT SHORT: at most .15 s for 639 of 3,623 runners: %.3f s a runner on average at the most. What the tries do for it, on MLB\'s own plays:'%(.15*639/3623)); d=mlbs(); x=make(d[d.outs==2],(.144,.4375)); p=dict(B0); a=x.rate(*[p[k] for k in 'dSUEa']); 
for dd in (-.15*639/3623,-.02): b=x.rate(p['d']+dd,p['S'],p['U'],p['E'],p['a']); print('  start %+.3f s: tries %.2f to %.2f, outs of tries %.2f to %.2f'%(dd,a[0],b[0],a[1],b[1]))
