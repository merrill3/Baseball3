# 757 part 0: 755's rows and the checker's (height and side held) out of this loader.   python3 -I -B -W ignore proof757.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib757 import *
m=theirs(); print('files',*(len(glob.glob(W+'/%s/*.csv'%k)) for k in ('bip','foul','miss')),'| MLB swings',len(m),'| of 100 missed, foul, fair (25.4, 38.1, 36.5):',*('%.1f'%(100*(m.res==j).mean()) for j in range(3)),'| fouls with no launch of 100 %.1f'%(100*m.la[m.res==1].isna().mean()),'| games a year',*(m[m.y==y].gm.nunique() for y in YS))
q=L5.own(m,lim=9); q=q[(q.res>0)&q.dep.notna()&q.ad.notna()].reset_index(drop=True); q['s']=np.clip(np.round(q.d/2),-4,4).astype(int)+4; z6=np.percentile(q.z,[100/6*i for i in range(1,6)]); x3=np.percentile(q.ins,[100/3,200/3])
q['C']=(L5.cell84(q)*6+np.digitize(q.z,z6))*3+np.digitize(q.ins,x3); print('touched, |d| to 9 (644,860):',len(q)); q['u']=q.la-q.aa; mix=q.groupby('C').size()/len(q)
q['fair']=100.*(q.res==2); q['f25']=100.*((q.res==1)&(q.la>=25))
def two(q,c,f): g=[q[q.s==j].groupby('C')[c].agg(['size',f]) for j in (2,6)]; k=g[0].index[g[0]['size']>=5].intersection(g[1].index[g[1]['size']>=5]); w=mix[k]/mix[k].sum(); return [(w*a.loc[k,f]).sum() for a in g]
print('fair, -4 to +4 (43.4 to 53.6): %.1f to %.1f'%tuple(two(q,'fair','mean')),'| fouls 25 up (31.3 to 20.1): %.1f to %.1f'%tuple(two(q,'f25','mean'))); v=np.sqrt(two(q[q.u.notna()],'u','var')); print('the turn inside cells (35.3 to 29.2, .826): %.1f to %.1f, %.3f'%(v[0],v[1],v[1]/v[0]))
