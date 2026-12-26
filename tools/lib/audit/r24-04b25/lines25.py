# Grounders at the lines: who fields them and how many are hits, MLB beside a toss (state.md 521).   SCR=.. python3 lines25.py
import sys; sys.path.insert(0,'tools/lib/audit/r24-04b25'); from read25 import *
b=balls('low'); b['s']=np.where(b.hc_x<126,'LF','RF'); b['tr']=b.pull.abs(); t=toss(S+'/m/low10.f32',b).join(b[['s','tr','bb_type','hit_location','des']],on='i')
pn={0:'P',1:'C',2:'1B',3:'2B',4:'3B',5:'SS',6:'LF',7:'CF',8:'RF'}
for s in('LF','RF'):
  for a1,a2 in((30,35),(35,40),(40,42.5),(42.5,44.5),(44.5,45)):
    for e1,e2 in((80,95),(95,120)):
      m=lambda d:d[d.la.between(-20,8)&(d.s==s)&d.tr.between(a1,a2,inclusive='left')&d.ev.between(e1,e2,inclusive='left')]; p,q=m(b),m(t)
      if len(p)<30: continue
      hl=p.hit_location.fillna(0).astype(int).value_counts(normalize=True).head(4).round(2).to_dict(); d=np.hypot(p.hc_x-126,205-p.hc_y)*2.375
      print(s,a1,e1,'n',len(p),'tossed fair',len(q),'hits %.2f/%.2f'%((p.k>0).mean(),(q.k>0).mean()),'MLB fielded by',{('-P C 1B2B3BSSLFCFRF'.replace('-','--'))[2*k:2*k+2]:v for k,v in hl.items()},'ours',{pn.get(int(k),k):round(v,2) for k,v in q.who.value_counts(normalize=True).head(4).items()},'MLB outs depth',d[p.k==0].median().round() if (p.k==0).any() else '','stand R %.2f'%(p.stand=='R').mean())
