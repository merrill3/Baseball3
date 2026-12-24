# The striding types out of MLB's feet (feet.py's viz.json), and what the drawn hitters do beside them: python ../tools/strides.py viz.json   (run from player/). Only averages are printed, no names.
import sys,os,random; sys.path.insert(0,os.getcwd()); f=sys.argv[1]; sys.argv=['x',f]; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'feet.py')).read().split('q=lambda')[0])
import motion as M,params as PR
G=lambda f:np.array([f(o) for o in R]); st=G(lambda o:(o['cF2']-o['cF0'])[1]); r1=G(lambda o:(o['cF1']-o['cF0'])[1]); x1=G(lambda o:(o['cF1']-o['cF0'])[0]); w=G(lambda o:np.linalg.norm(o['F0']-o['B0'])); an=G(lambda o:np.degrees(np.arctan2(-(o['F0']-o['B0'])[0],(o['F0']-o['B0'])[1]))); d=G(lambda o:o['ip'])
def feet3(st):                                  # where the drawn front foot is as the pitch is let go (.4 s before contact) and at contact, from its place in the stance: toward the plate, toward the pitcher
    q={**M.SWING_STYLE,**st}; o=[]
    for t in(-1.05,-.40,0.): t=M.pace(t,q['batspeed']); t=t+q['early']*(1-M.step(t,-.42,-.12)); a,y=M.stance.base(q)['front'](t); o.append(a-M.stance.MID*M.face(y))
    return [*(o[1]-o[0])[:2],(o[2]-o[0])[1]]
n=len(st); o=np.argsort(st); u=np.argsort(r1); m=lambda x,I:f'{x[I].mean():6.1f} ({x[I].std():.1f})'
print('average (spread) of each group; ours after the bar'); print(' '*8,'toes apart   open        met ahead   out by release  stride')
for k,I in(('middle',o[2*n//5:3*n//5]),('short',o[:n//10]),('long',o[-(n//10):]),('drawn',u[:n//10]),('ready',u[-(n//10):])): a=feet3(PR.TYPES[k]); print(f'{k:8}',m(w,I),m(an,I),m(d,I),m(r1,I),m(st,I),f'| {a[1]:.1f} {a[2]:.1f}')
r=random.Random(5); A=np.array([feet3(PR.draw(r)) for _ in range(250)]); Q=[1,10,25,50,75,90,99]; print('spread, 1/10/25/50/75/90/99%')
for k,a,b in(('out by release',r1,A[:,1]),('toward the plate by release',x1,A[:,0]),('stride',st,A[:,2])): print(f'{k:28} MLB',np.percentile(a,Q).round(1),' 250 drawn hitters',np.percentile(b,Q).round(1))
