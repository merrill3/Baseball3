# 7b2g4d (737): the bench's proof: every touched ball's launch and exit speed given back by the engine's own lines.   python3 -I -B -W ignore proof.py IN.f32
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib737 import *
f=sys.argv[1]; d=np.fromfile(f,'f4').reshape(-1,41); n=len(d); np.zeros((n,2),'f4').tofile(f+'.mv'); subprocess.check_call(['node',HD+'/coll737.js',f,f+'.mv',f+'.out']); o=np.fromfile(f+'.out','f4').reshape(-1,3,n)[0]
t=pd.DataFrame(d.astype(float),columns=NM); ok=t.route>=3; gl=~ok
e=np.abs(o[1]-t.ev.clip(lower=20)); l=np.abs(np.clip(o[0],-89,89)-t.la); print(f.split('/')[-1],n,'balls; on the field: exit speed gap 99.9th %.3f, most %.3f; launch gap most %.3f'%(np.percentile(e[ok],99.9),e[ok].max(),l[ok].max()),'| glanced: exit speed gap 99.9th %.3f most %.3f (launch there is Savant-rolled, not compared)'%(np.percentile(e[gl],99.9),e[gl].max()))
print('exit speed 10 25 50 75 90: recorded',T(np.percentile(t.ev[ok],Q)),'| bench',T(np.percentile(o[1][ok],Q)))
