# 7b2z: Retrosheet's plays again (../r24-07b2o/retro.py's reader), with who is on each base. Writes /root/w/who.pkl.   python3 -I -W ignore who.py MIRROR/seasons
#   A man is followed from the lineup: the batter's own code when he reaches, a substitute in his batting place when he is run for, the placed runner of extra innings from its own line.
import sys,os,glob,collections,importlib.util as iu,pandas as pd
s=iu.spec_from_file_location('r',os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2o/retro.py'); R=iu.module_from_spec(s); s.loader.exec_module(R)
from concurrent.futures import ProcessPoolExecutor as Pool
def one(q):
    y,f=q; rows=[]; bad=0
    for L in open(f,encoding='latin-1'):
        c=L.rstrip('\r\n').split(',')
        if c[0]=='id': gid=c[1]; hf=None; info={}; pend=None; n=0; slot={}; on={}; P={}
        elif c[0]=='info' and len(c)>2: info[c[1]]=c[2]
        elif c[0]=='radj': pend=(int(c[2]),c[1])
        elif c[0] in ('start','sub'):
            tm,o=int(c[-3]),int(c[-2]); old=slot.get((tm,o)); slot[tm,o]=c[1]
            if c[-1].strip()=='1': P[tm]=c[1]
            if c[0]=='sub' and hf and hf[1]==tm and o:
                for b in on:
                    if on[b]==old: on[b]=c[1]
        elif c[0]=='play':
            inn,h,bt,cnt,pit,ev=int(c[1]),int(c[2]),c[3],c[4],c[5],','.join(c[6:])
            if (inn,h)!=hf: hf=(inn,h); on={}; outs=0; sc=[0,0] if inn==1 and h==0 else sc
            if pend: on[pend[0]]=pend[1]; pend=None
            if ev=='NP': continue
            occ=set(on)
            try: end,bat=R.play(ev,occ)
            except ValueError: bad+=1; end,bat={r:r for r in occ},None
            o=sum(v==0 for v in end.values())+(bat==0); runs=sum(v==4 for v in end.values())+(bat==4); n+=1
            rows.append((y,gid,info.get('gametype','regular'),info.get('hometeam'),info.get('visteam'),inn,h,bt,cnt,pit,ev,sum(1<<(b-1) for b in occ),outs,-1 if bat is None else bat,*[end.get(b,-1) for b in (1,2,3)],*[on.get(b,'') for b in (1,2,3)],sc[h]-sc[1-h],n,P.get(1-h,'')))
            new={v:on[r] for r,v in end.items() if v and v<4}
            if bat and bat<4: new[bat]=bt
            on=new; outs+=o; sc[h]+=runs
    return rows,bad
if __name__=='__main__':
    J=[(y,f) for y in (2024,2025,2026) for f in sorted(glob.glob(os.path.join(sys.argv[1],str(y),'*.EV?')))]
    with Pool(4) as p: Z=list(p.map(one,J,chunksize=4))
    d=pd.DataFrame(sum((z[0] for z in Z),[]),columns='y gid type home vis inn h bat cnt pit ev occ outs bend e1 e2 e3 w1 w2 w3 lead n p'.split()); d=d[d.type=='regular'].reset_index(drop=True); d.to_pickle('/root/w/who.pkl'); print(len(d),'plays',d.groupby('y').gid.nunique().to_dict(),'not read',sum(z[1] for z in Z))
