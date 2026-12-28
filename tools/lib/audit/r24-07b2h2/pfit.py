# 7b2h2 (557): the pitcher's start and reach read again on an arm's ball. 543's own reading (fit43.py's `pit`): of 100 of MLB's low balls of 2024-25 going there, how many the pitcher has, by exit speed (under 50, 50 60 70 80 90, 98 up) and the feet the line passes from the mound (0 2 4 6 8 11 15 22). Nothing else is looked at: not who else has it, hits, or what gets through.
#   A grid of starts and reaches, every second ball, four arms at once.   python3 -W ignore pfit.py COPY ARM "STARTS" "SIDES" TAG
import sys,os,json,subprocess; HD=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HD+'/../r24-07b2f-reach'); from lib43 import *; from multiprocessing.pool import ThreadPool
C,ARM,S1,S2,TAG=sys.argv[1:6]; B=json.load(open(HD+'/arms/%s.json'%ARM)); q=pd.read_pickle('/root/w/q.pkl'); keep=np.flatnonzero(((q.y<2026)&(q.q.abs()<26)).values)[::2]; IN='/root/w/qp.f32'; np.fromfile('/root/w/q.f32','f4').reshape(-1,7)[keep].tofile(IN)
ED,FT=[50,60,70,80,90,98],[2.,4,6,8,11,15]
def pit(d,p1): f=55*np.sin(np.radians(d.q.abs())).values; k=(np.digitize(d.ev,ED)*7+np.digitize(f,FT)); ok=f<22; n=np.bincount(k[ok],minlength=49); return np.bincount(k[ok],p1[ok]*1.,49)/np.maximum(n,1),n
M=real(); Pm,Pn=pit(M,(M.pos==1).values); m=q.iloc[keep]
def one(x):
    J={**B,'BALL.after':{**B['BALL.after'],'P':list(x)}}; f='/root/w/t/pf-%s-%g-%g.f32'%(TAG,*x)
    if not os.path.exists(f): subprocess.run(['node',HD+'/../r24-07b2f-reach/toss43.js',C,json.dumps(J),IN,f,'0','1','1'],check=True)
    o=pd.DataFrame(np.fromfile(f,'f4').reshape(-1,28).astype('f8'),columns=OC); s=m.iloc[o.i.astype(int).values]; o['ev']=s.ev.values; o=o[o.foul==0].copy(); o['pos']=o.who+1; o['q']=grid(o); p,n=pit(o,(o.pos==1).values); g=(Pn>=100)&(n>=50); a=(p+Pm)/2
    z=np.where(g,(p-Pm)/np.sqrt(np.clip(a*(1-a),.02,1)*(1/np.maximum(n,1)+1/np.maximum(Pn,1))+.02**2),0); return x,(z**2).sum(),(z[7:]**2).sum(),g.sum(),1000*(o.pos==1).mean(),p,z
X=[(a,b) for a in map(float,S1.split()) for b in map(float,S2.split())]; R=ThreadPool(4).map(one,X,chunksize=1); K=min(R,key=lambda r:r[1])
print('%s: misfit by start (down) and reach (across), of %d cells; the second number without balls under 50 mph (where MLB\'s catchers have 13 of 100); in brackets the pitcher of 1,000 balls within 26 degrees of center (MLB %.0f), read only'%(ARM,K[3],1000*(M[M.q.abs()<26].pos==1).mean())); W=sorted({b for _,b in X}); print('       '+' '.join('%15g'%b for b in W))
for a in sorted({a for a,_ in X}): print('%6.2f '%a+' '.join('%4.0f %4.0f (%3.0f)'%next((r[1],r[2],r[4]) for r in R if r[0]==(a,b)) for b in W))
print('best',K[0]); print('of 100 going there he has, by feet %s (rows: under 50, then %s mph up): MLB | the best\'s less MLB'%([0]+FT,ED))
for i in range(7): print('  %s | %s'%(s4(100*Pm[7*i:7*i+7]),s4(100*(K[5]-Pm)[7*i:7*i+7],'%+4.0f')))
