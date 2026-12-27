# 7b2f2, a pointer for 540: which edge of the cell does oaa-data give? Average starts of every fielder in it, read with x+7 and y-6.5 (539's) or y+7.5, beside the engine's spots (Savant's positioning page; nobody on). Feet, degrees.   python3 -I -W ignore edge.py
import pandas as pd,numpy as np,glob,json; from multiprocessing import Pool
S={'L':{3:(124.6,37.89),4:(148,19.59),5:(124,-24.12),6:(152.9,-4.72),7:(291.5,-28.39),8:(322.7,-1.67),9:(300.9,26.27)},'R':{3:(113.6,29.62),4:(153,10),5:(122.1,-36.63),6:(148.2,-18.51),7:(302.5,-26.2),8:(323,1.51),9:(291.3,27.93)}}
def a(f): return pd.DataFrame([(x['resp_bat_side'],int(x['target_id']),x['intercept_fielder_starting_position_x'],x['intercept_fielder_starting_position_y'],x['fielder_role_display_name']) for x in json.load(open(f)) if str(x['target_id']) in '3456789'],columns='side pos x y role'.split())
if __name__=='__main__':
    with Pool(4) as P: A=pd.concat(P.map(a,sorted(glob.glob('/root/w/oaa/202[45]-*.json'))))
    print('cells: x mod 15 %s, y mod 15 %s'%((A.x%15).round().value_counts().head(3).to_dict(),(A.y%15).round().value_counts().head(3).to_dict()))
    for s in 'RL':
        for p in range(3,10): q=A[(A.side==s)&(A.pos==p)]; f=lambda dy:'%6.1f %6.2f'%(np.hypot(q.x.mean()+7,q.y.mean()+dy),np.degrees(np.arctan2(q.x.mean()+7,q.y.mean()+dy))); print(s,p,len(q),'| y-6.5:',f(-6.5),'| y+7.5:',f(7.5),'| spots %.1f %.2f'%S[s][p])
