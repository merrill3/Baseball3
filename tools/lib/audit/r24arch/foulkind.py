# 4c: which fouls does the opposite hand hit more of? Of the balls a bat touched, by launch and speed (state.md 533a).   python3 -I foulkind.py LIBDIR(r24-04c) NAME=DIRS[@years] ..
import sys,glob,os; sys.path.insert(0,sys.argv[1]); from lib4c import *; from contact import adj
import lib4c
_o=lib4c.one
def one2(p):
    d=_o(p)
    if d is None: return None
    r=pd.read_csv(p,sep='\t',usecols=['launch_angle','launch_speed'],low_memory=False); d['fla']=pd.to_numeric(r.launch_angle,errors='coerce').values; d['fe']=pd.to_numeric(r.launch_speed,errors='coerce').values
    return d[(d.sw&~d.miss)|d.pa]
def get(x,years):
    out=[]
    with Pool(4) as P:
        for i,p in enumerate(x.split(',')):
            c=p.rstrip('/')+'.fk.pkl'
            if os.path.exists(c): d=pd.read_pickle(c)
            else: d=pd.concat([q for q in P.map(one2,sorted(glob.glob(p+'/pitches-202[4-9]-*.gz')),chunksize=1) if q is not None],ignore_index=True); d.to_pickle(c)
            if years: d=d[d.y.isin(years)]
            d=d.copy(); d['u']=d.bat.astype('i8')*100+(d.y-2000 if 'ruled' in p else i); out.append(d)
    D=pd.concat(out,ignore_index=True); s=D.groupby('u').L.nunique(); return D[~D.u.isin(s.index[s==2])&(D.t>=0)&D.z.notna()&D.in_.notna()]
K=['chopped <-25','-25..0','0..25','25..50','50 up','no record','ALL fouls','FAIR <-25','FAIR -25..0','FAIR 0..25','FAIR 25..50','FAIR 50 up']
def main():
    for a in sys.argv[2:]:
        n,x=a.split('='); x,_,y=x.partition('@'); D=get(x,[int(k) for k in y.split(',')] if y else None)
        for L in (True,False):
            q=D[D.L==L]; w,_=hold(q); i=(w>0)&q.sw.values&~q.miss.values; q=q[i]; w=w[i]; key=(q.t.values*49+cell(q))*3+q.s.values; b=np.digitize(q.fla.values,[-25,0,25,50]); b=np.where(np.isnan(q.fla.values),5,b); F=q.foul.values
            V=[F&(b==j) for j in range(6)]+[F]+[~F&(b==j) for j in range(5)]
            print('%-4s %-5s share : '%(n,'left' if L else 'right')+' '.join('%6.1f'%(100*np.average(v,weights=w)) for v in V)); r=[adj(q,w,v*100.,key) for v in V]; print('%-4s %-5s opp-same '%('','')+' '.join('%+6.1f'%z[0] for z in r)+'  (error of ALL %.2f)'%r[6][1])
            for g,G in (('fast',q.t.values<3),('slow',q.t.values>2)): print('%-4s %-5s ..%s   '%('','',g)+' '.join('%+6.1f'%adj(q[G],w[G],v[G]*100.,key[G])[0] for v in V))
if __name__=='__main__': print(' | '.join(K)); main()
