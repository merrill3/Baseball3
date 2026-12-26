#!/bin/sh
# What ten points of a rating add, arm by arm, on the same plate appearances (contactwhy.js on the copy).   sh worth.sh COPY OUTDIR GAMES RATING ARM ..    (prints average, strikeouts, homers, runs)
D=$(cd "$(dirname "$0")" && pwd); C=$1 O=$2 G=$3 K=$4; shift 4; mkdir -p $O; export B3_TWEAK=$D/../r24arch/tweak.js C O G K D
for a in $*; do for l in 50 60; do echo $a $l; done; done | (cd $C; xargs -P 4 -L1 sh -c '[ -s $O/$0-$K-$G-$1.json ] || LEVERS="$(cat $D/arms/$0.json)" node --max-old-space-size=3500 $C/tools/lib/audit/r24arch/contactwhy.js $K $1 $G $O/$0-$K-$G-$1.json > /dev/null')
python3 - $O $K $G $* <<'P'
import json,sys,numpy as np
O,K,G,*A=sys.argv[1:]; HIT={'1B','2B','3B','HR'}; NO={'BB','HBP','SF','CI',None}
for a in A:
    q=[json.load(open(f'{O}/{a}-{K}-{G}-{l}.json')) for l in (50,60)]; h=[np.array([[x[0] in HIT,x[0] not in NO,x[0]=='K',x[0]=='HR',x[1]] for x in v['rows']],float) for v in q]; f=lambda x:x[:,0].sum()/x[:,1].sum(); H=lambda x:x[:,0].sum()/(x[:,1]-x[:,2]).sum(); n=len(h[0]); B=np.array_split(np.arange(n),50); s=lambda g:'%+.4f (%.4f)'%(g(slice(None)),np.std([g(i) for i in B])/50**.5)
    print('%s, ten points of %s, %d plate appearances: average %s | hits a ball hit %s | strikeouts %+.2f homers %+.2f %% | runs a game %s'%(a,K,n,s(lambda i:f(h[1][i])-f(h[0][i])),s(lambda i:H(h[1][i])-H(h[0][i])),100*(h[1][:,2]-h[0][:,2]).mean(),100*(h[1][:,3]-h[0][:,3]).mean(),s(lambda i:(h[1][i,4]-h[0][i,4]).mean()*q[0]['pa'])))
P
