# Misses on four-seamers by height and by the hitter's bat speed in fifths, MLB beside ours (state.md 517f). Season folders are the architect's; set them below.   python3 -I heatbybat.py
import os,sys; src=open(os.path.dirname(os.path.abspath(__file__))+'/contactgem.py').read().split("def rows(")[0]; exec(src)
for n,L in (('MLB',[sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)) for y in (2024,2025,2026)]),('ours',[glob.glob('/tmp/claude-0/s/436410762147/scratchpad/ec/js2-%d/pitches-*'%x) for x in (104,105,106)])):
    Q=[]
    for i,p in enumerate(L): s=season(p)[1]; s['mb']=s.batter.map(s.groupby('batter').bs.mean()); s['mz']=0.; f=s.pitch_type=='FF'; s=s[f&(s.plate_x.abs()<=.95)]; s['up']=(s.plate_z-s.sz_top)*12; Q.append(s)
    q=pd.concat(Q).dropna(subset=['mb']); T=pd.qcut(q.mb,5,labels=False); print(n); 
    for l,h in (('lower zone',q.up.between(-24,-7)),('top of zone',q.up.between(-7,0)),('0-4 in above',q.up.between(0,4)),('4+ in above',q.up>4)): print('   %-13s %5d swings, misses %.1f %% | by bat speed, fifths: %s'%(l,h.sum(),100*q.whiff[h].mean(),' '.join('%.1f'%(100*v) for v in q.whiff[h].groupby(T[h]).mean())),' speeds',' '.join('%.1f'%v for v in q.mb.groupby(T).mean()) if l=='lower zone' else '')
