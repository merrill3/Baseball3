# 7b2u6: 614's rows, an arm less `who` on the same build seeds, in the noise of a lever that does nothing (r24-07b2u2/sd614.json).   python3 -W ignore r614.py DIR ARM SAVED.json SEED ..
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2u4']; from judge662 import *
if __name__=='__main__':
    A=sys.argv[2]; S=sys.argv[4:]; d=load614(sys.argv[3]); sd=json.load(open(H+'/../r24-07b2u2/sd614.json')); z={}
    for n in names614():
        if n not in sd or n in FREE: continue
        s=sd[n] if not isinstance(sd[n],(list,tuple)) else sd[n][0]; x=np.array([float(d.loc[n,'%s-%s'%(A,q)])-float(d.loc[n,'who-%s'%q]) for q in S]); u,t=[np.array([float(d.loc[n,'%s-%s'%(k,q)]) for q in S]) for k in (A,'who')]; e=max(x.std(ddof=1)/len(S)**.5,((u.var(ddof=1)+t.var(ddof=1))/len(S))**.5,s*(2/len(S))**.5); z[n]=(x.mean(),x.mean()/max(e,1e-12))
    print("614's rows, %s less who: %d rows; past two errors %d, past three %d (error as judge662.py's; %d seasons)"%(A,len(z),sum(abs(v[1])>2 for v in z.values()),sum(abs(v[1])>3 for v in z.values()),len(S)))
    for n,v in z.items():
        if abs(v[1])>2: print('   %s %+.3f, %+.1f errors'%(n,*v))
    x=[np.array([float(d.loc['runs','%s-%s'%(q,s)]) for s in S]) for q in (A,'who')]; q=x[0]-x[1]; print('  runs a team-game: %.3f, who %.3f, difference %+.3f (%.3f)'%(x[0].mean(),x[1].mean(),q.mean(),q.std(ddof=1)/len(S)**.5))
