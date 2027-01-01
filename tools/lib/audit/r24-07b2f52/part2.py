# 7b2f52 (720), part 2: where they stand: Savant's positioning rows (weighted by n; summed, never printed), the tracked starts, the code's spots and our played starts.   python3 -I -W ignore part2.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib52 import *
L=[]
for f in sorted(glob.glob(W+'pos/*.json')):
    y,b,fb,h=os.path.basename(f)[2:-5].split('-'); d=pd.DataFrame(json.load(open(f))['positionData'])[['fielder_id','fld_team_id','pos_id','n','avg_norm_start_distance','avg_norm_start_angle']].apply(pd.to_numeric,errors='coerce'); d.columns=['f','c','p','n','r','a']; d['y']=int(y); d['L']=int(b=='L'); d['s']={'0':0,'1':1,'27':2}[fb]; L.append(d)
d=pd.concat(L).dropna(); d=d[d.p.between(3,6)]; d['x'],d['z']=d.r*np.sin(np.radians(d.a)),d.r*np.cos(np.radians(d.a)); m=M(); F=open(OUT+'part2.txt','w')
def both(*a): print(*a); print(*a,file=F)
av=lambda q,c:np.average(q[c],weights=q.n)
def sdb(q,by,c):   # sd between clubs or men across years (each against its year's mean), weighted by n; cells of 100 or more
    g=q.groupby(['y']+by).apply(lambda z:pd.Series(dict(v=av(z,c),n=z.n.sum()))).reset_index(); g=g[g.n>=100]; g['e']=g.v-g.groupby('y').apply(lambda z:z.v*0+np.average(z.v,weights=z.n)).reset_index(level=0,drop=True); return np.sqrt(np.average(g.e**2,weights=g.n))
SP={'off':{}, 't16f':{(4,0,s):v for s,v in ((0,(152.9,6.5)),(1,(148.8,6.5)),(2,(146.3,6.3)))}}
import re; txt=open('/root/w/c49/js/core/tune.js').read(); blk=txt[txt.index('    spots: {'):]; blk=blk[:blk.index('own:')]; parts=re.split(r'(empty|first|other): \{',blk)[1:]
for i in range(0,6,2):
    for l in 'LR':
        ln=re.search(l+r': \{(.*?)\}',parts[i+1]).group(1)
        for nm,p in (('1B',3),('2B',4),('3B',5),('SS',6)): v=re.search("'?"+nm+r"'?: \[([\d.]+), (-?[\d.]+)\]",ln); SP['off'][(p,int(l=='L'),i//2)]=(float(v[1]),float(v[2]))
O_={a:ours(a) for a in ('off','t16f')}
both('man side state | Savant feet, degrees (years) | sd between clubs, men (feet; degrees) | tracked starts mean | off: code, played | t16f: code, played | t16f played less Savant: feet deep, feet across')
for s in (0,1,2):
    for l in (0,1):
        for p,n in MEN[:4]:
            q=d[(d.p==p)&(d.L==l)&(d.s==s)]; R,An=np.hypot(av(q,'x'),av(q,'z')),dg(av(q,'x'),av(q,'z')); t='%-6s %sHB %-7s| %.1f %.1f (%s; %s) | clubs %.1f %.1f men %.1f %.1f'%(n,'RL'[l],('nobody','first','other')[s],R,An,' '.join('%.0f'%av(q[q.y==y],'r') for y in Y),' '.join('%.1f'%av(q[q.y==y],'a') for y in Y),sdb(q,['c'],'r'),sdb(q,['c'],'a'),sdb(q,['f'],'r'),sdb(q,['f'],'a'))
            st=lambda b:np.where(b==0,0,np.where(b==1,1,2)); k=(m.pos==p)&(m.man==p)&(m.L==l)&(st(m.bases)==s); t+=' | %.0f %.1f'%(np.hypot(m.sx[k].mean(),m.sy[k].mean()),dg(m.sx[k].mean(),m.sy[k].mean()))
            for a,o in O_.items():
                k=(o.L==l)&(st(o.bases)==s); x,z=o['x%d'%p][k].mean(),o['y%d'%p][k].mean(); c=SP[a].get((p,l,s)) or SP['off'][(p,l,s)]; r,g=np.hypot(x,z),dg(x,z); t+=' | %.0f %.1f, %.1f %.1f'%(*c,r,g)
            both(t+' | %+.1f %+.1f'%(r-R,np.radians(g-An)*R))
