# 7b2f3 (559): MLB's balls hit 28 to 50 degrees that stayed in, through our outfield: how many are caught, by how far out.   python3 -W ignore highfly.py make; (field.js on /root/w/hf.f32, one draw, to /root/w/t/hf-ARM.0 ..3); python3 -W ignore highfly.py ARM ..
import sys,numpy as np,pandas as pd
if sys.argv[1]=='make':
    b=pd.read_pickle('/root/w/b.pkl'); b['aa']=b.attack_angle.fillna(9.); q=b[b.la.between(28,50)&(b.pos>=7)&b.h.between(0,3)&~b.err&b.b.isin([0,1])&~b.dgr&~b.fan&(b.home_team!='COL')&b.y.isin([2024,2025])]; q=q[np.isfinite(q[['ev','la','p','aa','far','v']].astype(float)).all(axis=1)].sample(20000,random_state=1).reset_index(drop=True); q.to_pickle('/root/w/hf.pkl')
    q.assign(R=1.-q.R)[['ev','la','p','aa','R','b','far','v']].values.astype('f4').tofile('/root/w/hf.f32'); sys.exit()
q=pd.read_pickle('/root/w/hf.pkl')
for n in sys.argv[1:]:
    o=np.concatenate([np.fromfile('/root/w/t/hf-%s.%d'%(n,i),'f4').reshape(-1,32) for i in range(4)]); o=o[o[:,1]>0]; m=q.iloc[o[:,0].astype(int)]; pc=o[:,27]; mc=(m.h==0).values
    print('%-4s %d balls: caught of 100, MLB %.1f, ours %.1f | by feet written, MLB > ours: '%(n,len(o),100*mc.mean(),100*pc.mean())+' '.join('%d-%d %.0f > %.0f (%d);'%(a,b,100*mc[k].mean(),100*pc[k].mean(),k.sum()) for a,b in ((150,225),(225,275),(275,325),(325,360),(360,420)) for k in [((m.far>=a)&(m.far<b)).values]))
