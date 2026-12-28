# 7b2f6b (573), 4: can MLB's infielder have had it there? The height our chop would have at Savant's point, by the dirt's number: sized on where MLB had the ball, not on hits.   python3 -W ignore high.py [YEARS=2026]
from lib66 import *; import subprocess
S='/tmp/claude-0/s/031762275556/scratchpad'; E=['.25','.33','.40','.45','.50','.562']; m=mlbplays(); m=m[~m.thru&(m.la<-20)&(m.ev>=50)&(m.err==0)].reset_index(drop=True); m['aa']=m.attack_angle.fillna(9.) if 'attack_angle' in m else 9.
tag=str(YR[0]); m[['ev','la','aa','dp','pd']].values.astype('f4').tofile(S+'/hi%s.in'%tag); subprocess.run(['node',os.path.dirname(os.path.abspath(__file__))+'/high.js','/root/w/c67',S+'/hi%s.in'%tag,S+'/hi%s.out'%tag,*E],check=True); o=np.fromfile(S+'/hi%s.out'%tag,'f4').reshape(len(m),len(E),2)
print(YR,'of 100 balls MLB\'s infielder had, our ball never under 5 ft (8 ft) within 8 ft of the point; dirt',' '.join('%9s'%e for e in E))
for t,k in [('%d to %d mph, %d to %d'%(a,b,c,e),(m.ev>=a)&(m.ev<b)&(m.la>=c)&(m.la<e)) for c,e in ((-91,-45),(-45,-30),(-30,-20)) for a,b in ((50,65),(65,80),(80,90),(90,130))]:
    if k.sum()>=40: w=m.w[k]; print('  %-26s n %5d hits %2.0f met %s |'%(t,k.sum(),100*wm(m.hit[k]>0,w),f5(wq(m.pd[k],w,P5))),' '.join('%4.0f (%2.0f)'%(100*wm(o[k,j,0]>5,w),100*wm(o[k,j,0]>8,w)) for j in range(len(E))))
