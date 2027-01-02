import sys,os,collections
import numpy as np, pandas as pd
A=sys.argv[1]; sys.path.insert(0,A+'/r24-07b2y3d2'); sys.path.insert(0,A+'/r24-07b2y3d')
import rows747 as Rw, shares744 as Z
F=Rw.mlb(); M=Z.kinds(F); print('kinds with feed:',M.K.value_counts().to_dict())
for k in ('dropIn','dropOut','fumble'):
    d=M[M.K==k]; print(k,'n',len(d),'Retrosheet trajectory',d.tj.value_counts().to_dict(),'| launch angle known',int(d.launch_angle.notna().sum()),'| angle 10 to 25 (line)',int(((d.launch_angle>=10)&(d.launch_angle<25)).sum()),'| angle under 10',int((d.launch_angle<10).sum()))
d=M[M.K=='dropIn']; g=d[d.tj=='G']; print('infield drops Retrosheet calls ground balls:',len(g),'; their launch angles: 10-15',int(((g.launch_angle>=10)&(g.launch_angle<15)).sum()),'15-25',int(((g.launch_angle>=15)&(g.launch_angle<25)).sum()),'25+',int((g.launch_angle>=25).sum()),'; by position charged',g.by.value_counts().to_dict())
# bunts and the Savant join: how many error plays of Retrosheet's are not in the session's frame
print('Savant balls in play',len(pd.read_pickle(os.path.dirname(A)+'/../w/m645.pkl')) if False else '', 'rows with a code in the frame',len(F))
