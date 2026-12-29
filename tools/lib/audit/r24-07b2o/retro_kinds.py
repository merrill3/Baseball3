# 7b2o part 2: what happens between pitches, and a second witness for the rest, from Retrosheet's codes. python3 -I -W ignore retro_kinds.py > out/retro.txt    (after retro.py and extract.py: it borrows the run table)
import pandas as pd,numpy as np,re
def load():
    R=pd.read_pickle('/root/w/retro.pkl'); R=R[R.type=='regular'].reset_index(drop=True); RE=pd.read_pickle('/root/w/re.pkl'); RE=np.c_[RE[:,:3],np.zeros(8)]
    R['w']=R.runs+np.where(R.outs2>2,0,RE[R.occ2.astype(int),R.outs2.clip(0,3).astype(int)])-RE[R.occ.astype(int),R.outs.clip(0,2).astype(int)]
    top=R.groupby('gid').inn.transform('max'); R.loc[(R.inn>9)|((R.inn==top)&(R.half==1)),'w']=np.nan; return R
def kinds(R):
    ev=R.ev.str.replace(r'[!?#]','',regex=True); h=ev.str.partition('.')[0]; a=ev.str.partition('.')[2]; H=lambda r:h.str.contains(r,regex=True); A=lambda r:a.str.contains(r,regex=True); V=lambda r:ev.str.contains(r,regex=True); K={}
    moved=[sum(max(0,v-r) for r,v in d.items() if v) for d in R.ends]; R['moved']=moved; ro=pd.Series([any(v==0 for v in d.values()) for d in R.ends],index=R.index); bt=R.bend>=0
    K['steal of second']=H(r'SB2'); K['steal of third']=H('SB3'); K['steal of home']=H('SBH'); K['two or more steal at once']=H(r'SB.*SB')
    K['caught stealing second']=H(r'(?<!PO)CS2(?!\([^)]*E)'); K['caught stealing third']=H(r'(?<!PO)CS3(?!\([^)]*E)'); K['caught stealing home']=H(r'(?<!PO)CSH(?!\([^)]*E)')
    K['caught stealing, safe on an error']=H(r'CS[23H]\([^)]*E')
    K['picked off, out, by the pitcher']=H(r'(?<![A-Z])PO[123]\(1[^E)]*\)'); K['picked off, out, by the catcher']=H(r'(?<![A-Z])PO[123]\(2[^E)]*\)'); K['picked off while breaking for the next base, out']=H(r'POCS[23H]\([^E)]*\)')
    K['pickoff throw gets away']=H(r'PO(?:CS)?[123H]\([^)]*E'); K['steal, then more on a bad throw']=H('SB')&A(r'E\d')
    K['wild pitch']=V('WP'); K['passed ball']=V('PB'); K['balk']=H(r'^BK'); K['no try to stop the steal (indifference)']=H(r'^DI'); K['out trying for a base on a ball in the dirt']=H(r'^OA')&A('X'); K['other advance']=H(r'^OA')&~A('X'); K['foul fly dropped']=H(r'^FLE')
    K['runner out on a wild pitch or passed ball']=H('WP|PB')&ro&~H('CS|PO'); K['wild pitch or passed ball, a runner takes two']=H('^(?:WP|PB)')&pd.Series([any(v-r>1 for r,v in d.items() if v) for d in R.ends],index=R.index)
    K['a rundown on a steal or pickoff (four hands or more)']=H(r'(?:PO|CS)[123H]\(\d{4,}'); K['a rundown on a batted ball (a runner out by four hands or more)']=bt&A(r'X[123H]\(\d{4,}')
    K['bunt put in play']=V(r'/B[GPFL]\d?')|V(r'/SH'); K['batter out trying for more']=bt&A(r'BX[23H]')&(R.bend==0)&h.str.match(r'(S|D|T)'); K['a runner moves up on a throw elsewhere']=bt&A(r'\(TH[H123]?\)')
    K['interference by the batter']=V('/BINT'); K['interference by a runner']=V('/RINT'); K['interference by a fan']=V('/FINT'); K['interference by the umpire']=V('/UINT'); K['obstruction']=V('/OBS'); K['runner hit by a batted ball']=V('/BR'); K['runner passes another']=V('/PASS'); K['appeal']=V(r'/AP'); K['batter out of turn']=V('/BOOT'); K['triple play']=V('TP')
    K['error, any']=V(r'E\d'); 
    return pd.DataFrame(K)
if __name__=='__main__':
    R=load(); K=kinds(R); ys=(2024,2025,2026); G=R.groupby('y').gid.nunique(); n=(R.bend>=0).sum(); print('games',G.to_dict(),'plate appearances',n)
    print('%-66s'%'kind (Retrosheet)','  '.join('%6d'%y for y in ys),'   all  per 10k  bases/play outs/play price  runs/season')
    for k in K:
        m=K[k]; al=m.sum()*2430/G.sum(); w=R.w[m].mean()
        print('%-66s'%k,'  '.join('%6.0f'%(m[R.y==y].sum()*2430/G[y]) for y in ys),'%6.0f %7.1f %8.2f %8.2f %8.2f %8.0f'%(al,1e4*m.sum()/n,R.moved[m].mean(),(R.outs2-R.outs)[m].mean(),w,w*al))
