import sys,glob,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import mine
n=0
for y in (2024,2025,2026):
    for f in sorted(glob.glob(os.path.join(sys.argv[1],str(y),'*.EV?'))):
        for L in open(f,encoding='latin-1'):
            c=L.rstrip('\r\n').split(',')
            if c[0]=='play':
                ev=re.sub(r'[!?#]','',','.join(c[6:])); av=ev.partition('.')[2]
                for a in filter(None,av.split(';')):
                    if not mine.ADV.match(a): print('shape:',re.sub(r'\d','9',a))
