# 7b2f10 (654), part 3: what the count, the outs and which bases are taken explain of a man's start, which the positioning pages can't say: from the plays' list (15 ft squares) with the pitch files, about the same man's mean against that side with the same page group of men on (nobody; first only; others). Variance explained, freed for its terms, in square feet and as sd.   python3 -I -W ignore split10.py
import numpy as np,pandas as pd; PO={5:'third',6:'short',4:'second',3:'first'}
j=pd.read_pickle('/root/w/j.pkl'); c=pd.read_pickle('/root/w/ctx.pkl').drop_duplicates('ab').set_index('ab'); j['ab']=j.game_pk*1000+j.at_bat_number; j=j[j.pos.between(3,6)&j.ab.isin(c.index)].copy(); z=c.reindex(j.ab); j['k']=z.strikes.values; j['b']=z.balls.values; j['inn']=z.inning.values; b=pd.read_pickle('/root/w/b.pkl').drop_duplicates('ab').set_index('ab') if 'ab' in pd.read_pickle('/root/w/b.pkl') else None
B=(j.on_1b.notna()*1+j.on_2b.notna()*2+j.on_3b.notna()*4) if 'on_1b' in j else j.bs if 'bs' in j else None
if B is None: raise SystemExit(list(j.columns))
j['bs']=B.values; j['st']=np.where(j.bs==0,0,np.where(j.bs==1,1,27)); x,y=j.sx+7,j.sy-6.5; j['th'],j['r']=np.degrees(np.arctan2(x,y)),np.hypot(x,y); j['o']=j.outs_when_up; idc='id_' if 'id_' in j else 'fid' if 'fid' in j else 'id'
print('left about the man\'s own mean, sd across; deep (15 ft squares out) | explained by two strikes; the count; outs; the bases taken; all (sd, ft: across; deep) | after all of it: across; deep')
for st,n in ((0,'nobody on'),(1,'first only'),(27,'others')):
    for p in (5,6,4,3):
        for s in 'RL':
            q=j[(j.pos==p)&(j.stand==s)&(j.st==st)].copy(); g=q.groupby([idc,'y']); q=q[g.r.transform('size')>=2]; g=q.groupby([idc,'y']); ng=g.ngroups; a=np.radians(q.th-g.th.transform('mean')).values*q.r.values; d=(q.r-g.r.transform('mean')).values; N=len(q); key=[q[idc],q.y]
            def ex(cols):
                M=np.concatenate([pd.get_dummies(q[k].astype(str)).values[:,1:].astype(float) for k in cols],1) if cols else np.zeros((N,0)); M=M[:,M.sum(0)>5]
                if M.shape[1]==0: return 0.,0.
                M=M-pd.DataFrame(M).groupby([k.values for k in key]).transform('mean').values; o=[]
                for v in (a,d): f=M@np.linalg.lstsq(M,v,rcond=None)[0]; s2=((v-f)**2).sum()/(N-ng-M.shape[1]); o.append((v*v).sum()/(N-ng)-s2)
                return o
            q['two']=q.k==2; q['cnt']=q.k.astype(str)+q.b.astype(str); q['bo']=q.bs.astype(str)+q.o.astype(str)
            T=[(v*v).sum()/(N-ng)-18.75 for v in (a,d)]; R=[ex(k) for k in (['two'],['cnt'],['o'],['bs'],['cnt','bo'])]; f=lambda v:max(v,0)**.5
            print('  %-10s %-6s v %s n %5d: %4.1f; %4.1f | %s | %4.1f; %4.1f'%(n,PO[p],s,N,f(T[0]),f(T[1]),' | '.join('%.1f; %.1f'%(f(r[0]),f(r[1])) for r in R),f(T[0]-R[-1][0]),f(T[1]-R[-1][1])))
