# How close m1's gates are, season by season, and the best fifth against the worst in balls in play.   python3 -I closegates.py SEASONS_DIR
import sys,os,re,glob,math,numpy as np; H=os.path.dirname(os.path.abspath(__file__)); from multiprocessing import Pool
src=open(H+'/bestfifth.py').read().split("if __name__")[0]; exec(src); S=sys.argv[1]
T=open(H+'/out/gates-m1-by-season.txt').read(); TT=open(H+'/out/totals-m1-by-season.txt').read(); g=lambda p,t=T:np.array([float(x) for x in re.findall(p,t)])
G=[('saved misses in play %',g(r'in play (\d+) %'),70,84),('level fouls',g(r'level fouls ([+-]\S+)'),.6,1.4),('other fouls',g(r'others (\S+)'),-.3,.6),('best fifth strikeouts',g(r'fifths of misses: (\S+)'),13.3,15.0),('exit speed, bat speed held',g(r'for the bat speed (\S+)'),-.4,.1),('harder swing',g(r'mph a mph (\S+);'),.88,1.10),('homers',g(r'homers ([\d.]+)',TT),1.104,1.185),('doubles',g(r'doubles (\S+)',TT),1.516,1.642),('triples',g(r'triples (\S+)',TT),.1225,.1513),('hits on grounders',g(r'grounders (\S+)',TT),.2633,.2741)]
F=lambda z:.5*(1+math.erf(z/2**.5))
if __name__=='__main__':
    print('m1, 7 seasons: mean, spread of one season, error of the mean | how often a fresh season, and the mean of four, is out (the unsure mean counted in)')
    for n,v,a,b in G:
        assert len(v)==7; m,s=v.mean(),v.std(ddof=1); o=[]
        for k in (1,4): e=s*(1/k+1/7)**.5; o.append(100*(F((a-m)/e)+1-F((b-m)/e)))
        print('%-27s %8.4f %7.4f %7.4f | %3.0f %% %3.0f %%'%(n,m,s,s/7**.5,*o))
    J=[('MLB',sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y))) for y in (2024,2025,2026)]+[(n,glob.glob('%s/%s-%d/pitches-*'%(S,n,y))) for n,Y in (('none',(104,105,106,107)),('m1',(104,105,106,341,342,343,344))) for y in Y]
    with Pool(4) as p: R=p.map(one,[j[1] for j in J],chunksize=1)
    print('\nbest fifth less worst, points of swings (error from season to season)'); 
    for l,i in (('misses',5),('in play, under 2',10),('in play, 2 strikes',11),('fouls, under 2',8),('fouls, 2 strikes',9)):
        q={n:np.array([r[0,i]-r[4,i] for j,r in zip(J,R) if j[0]==n]) for n in('MLB','none','m1')}; M,N,A=[q[k].mean() for k in q]; e=[q[k].std(ddof=1)/len(q[k])**.5 for k in q]; print('%-20s'%l,' | '.join('%s %+.2f (%.2f)'%(k,q[k].mean(),x) for k,x in zip(q,e)),'| moved %+.2f (%.2f) of a gap of %+.2f; same seasons 104-106 %+.2f'%(A-N,math.hypot(e[1],e[2]),M-N,q['m1'][:3].mean()-q['none'][:3].mean()))
