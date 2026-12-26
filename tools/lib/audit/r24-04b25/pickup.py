# Where hits off low balls (-20 to 18 degrees) are picked up, and what they became: MLB beside tosses, by side, exit speed and way from center (state.md 521).   SCR=.. python3 pickup.py NAME.. (SCR/m/lowNAME.f32)
import sys; sys.path.insert(0,'tools/lib/audit/r24-04b25'); from read25 import *
b=balls('low'); b['r']=np.hypot(b.hc_x-126,205-b.hc_y)*2.375; b['s']=np.where(b.hc_x<126,'LF','RF'); b['tr']=b.pull.abs()
Z=[('MLB',b)]
for a in sys.argv[1:]:
    t=toss(S+'/m/low%s.f32'%a,b); t=t.join(b[['s','tr']],on='i'); t['r']=np.hypot(t.x,t.y); Z.append((a,t))
H=lambda d:d[d.k.between(1,3)&(d.r>150)]
for lo,hi in((-20,8),(8,18)):
  for a1,a2 in((0,25),(25,35),(35,40),(40,44.7)):
    for s in('LF','RF'):
      print('la',lo,hi,s,'%g-%g'%(a1,a2),'| median, 10th, 90th depth; 2B+ and 3B per 100 hits past 150 ft; those hits per 100 balls',' '.join(n for n,_ in Z))
      for e1,e2 in((60,80),(80,90),(90,97),(97,104),(104,125)):
        m=lambda d:d[d.la.between(lo,hi)&(d.s==s)&d.tr.between(a1,a2,inclusive='left')&d.ev.between(e1,e2,inclusive='left')]
        A=[(m(d),H(m(d))) for _,d in Z]; print('   %3d-%3d n%5d '%(e1,e2,len(A[0][1])),'  '.join('%3.0f'%h.r.median() for _,h in A),'|','  '.join('%3.0f'%h.r.quantile(.1) for _,h in A),'|','  '.join('%3.0f'%h.r.quantile(.9) for _,h in A),'| 2B+','  '.join('%2.0f'%(100*(h.k>1).mean()) for _,h in A),'| 3B','  '.join('%4.1f'%(100*(h.k==3).mean()) for _,h in A),'| hits','  '.join('%2.0f'%(100*len(h)/max(1,len(d))) for d,h in A))
for n,d in Z: print(n,'doubles per 100 balls',round(100*(d.k==2).mean(),2),'triples',round(100*(d.k==3).mean(),3),'hits',round(100*(d.k>0).mean(),2), 'grounders hits',round(100*(d[d.la<8].k>0).mean(),2))
