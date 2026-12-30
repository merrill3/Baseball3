# 7b2f15 (677), part 3: 667's 55 rows, read and not judged: MLB and hb3 as 667 printed them (on MLB's mix), an arm moved by itself less hb3 as the balls fall (675's way; MLB's joined tables, hours to fetch, aren't needed).   python3 -I -W ignore rows15.py ARM ..   (rec666.js's rows: play666c.sh)
import sys,re; ARMS=sys.argv[1:]; NOPRINT=1; sys.argv=['x',ARMS[0]]; sys.path.insert(0,'../r24-07b2f12'); import io,builtins
def open(p,*a,**k):   # the old readers load MLB's joined tables as they start: those lines are left out here
    f=builtins.open(p,*a,**k); return io.StringIO(''.join(l for l in f if not l.startswith(("b=pd.read_pickle","J=pd.read_pickle","s=pd.cut(b.","print('low balls","b['")))) if str(p).endswith('.py') else f
exec(open('../r24-07b2f12/ways12.py').read().split("if __name__=='__main__' and 'NOPRINT'")[0]); SEEDS=(631,632,633,634)
R=[re.match(r'  (.{34,38}?)\s+([\d.]+)\s+([\d.]+) \|\s+([-+][\d.]+) \(([\d.]+)\)',l) for l in open('../r24-07b2f13/out/rows-hb3.txt')]; R=[(m[1].strip(),float(m[2]),float(m[4]),float(m[5])) for m in R if m]; assert len(R)==55,len(R)
def lev(arm):
    o=oursat(arm,10); K=kinds(arm); assert len(K)==len(o); U=usual(o,False); f,near=aside_(o,U); Y=np.stack(yo(o,K)[:3],1).astype(float); fb=np.digitize(f,F6[1:-1]); eb=np.digitize(o.ev,EB[1:-1]); T=lambda k,n:np.stack([1000*np.bincount(k,Y[:,j],n)/len(o) for j in range(3)],1); h=lambda x:100*x[:,1]/(x[:,0]+x[:,1]); a,b,c=T(fb,6),T(eb,5),T(np.asarray(near).astype(int),4); return np.r_[a.ravel(),b.ravel(),h(a),c.ravel(),h(c)]
H=lev('hb3')
for a in ARMS:
    D=np.array([r[2] for r in R])+lev(a)-H; E=np.array([r[3] for r in R])*1.2; z=D/E; print('%s: past 2 errors %d, past 3 %d of 55 (hb3 %d, %d; errors 667\'s x 1.2 for the arm\'s own draw)'%(a,(abs(z)>2).sum(),(abs(z)>3).sum(),*((abs(np.array([r[2]/r[3] for r in R]))>k).sum() for k in (2,3))))
    for i,r in enumerate(R): print('  %-36s MLB %6.1f | hb3 %+5.1f | %s %+5.1f (%.1f)%s'%(r[0],r[1],r[2],a,D[i],E[i],'*' if abs(z[i])>3 else ''))
