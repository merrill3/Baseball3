# 7b2g1m: the bench's m9 against a build's own swings, on the same pitches, hitters and luck.   COPY=checkout python3 -W ignore proof.py [n]
import os,sys; HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE+'/../r24-07b2g1b'); sys.path.insert(0,'.'); from door import *
N=int(sys.argv[1]) if len(sys.argv)>1 else 200000; d=swings(N,(2024,2025),seed=11); write(d); MEAS.clear(); MEAS.update(json.load(open(HERE+'/../r24-07b2g1l/out/meas-m9.json'))); S=setup(json.load(open('out/door-m8.json'))); a=run({**S,'seed':3},'pa'); P=[]; C=os.environ['COPY']
for i in range(4): P.append(subprocess.Popen(['node',HERE+'/proof.js','%s/in%d.f32'%(W,i),'%s/pb%d.f32'%(W,i),HERE+'/arms/m9.json',str(30+i),os.environ['DUMP']],cwd=C))
assert all(p.wait()==0 for p in P); b=pd.DataFrame(np.concatenate([np.fromfile('%s/pb%d.f32'%(W,i),'f4').reshape(-1,11) for i in range(4)]).astype('f8'),columns=a.columns)
print('swings %d; same hitter %.3f; same outcome (miss, glanced, past a line, fair) %.5f'%(len(a),(a.hid==b.hid).mean(),(a.r==b.r).mean()))
g=(a.r==b.r)&(a.r>0)
for c in 'tm bat off front ad aa la ev land'.split(): x=(a[c]-b[c])[g if c not in('tm','bat','off') else a.r==a.r].abs().dropna(); print('  %-6s apart: middle %.4f, 99th of 100 %.4f, 99.9th %.4f, most %.3f | not a number in one only %d'%(c,x.median(),x.quantile(.99),x.quantile(.999),x.max(),(a[c].isna()!=b[c].isna())[g].sum()))
