# 7b2u4: read614.py's rows of OUR seasons only, saved as its SAVE does (its MLB side needs 1.3 GB of balls in play and judges nothing here).   SAVE=OUT.json python3 -W ignore save614.py DIR ARM BASE - SEED ..
import os,sys; H=os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2r8'; __file__=H+'/read614.py'
s=open(__file__).read(); a,b=s.split('    GO=[]\n'); assert a.count('M=both.mlb()')==1; exec(compile(a.replace('M=both.mlb()','M=None')+"    pd.DataFrame({'%s-%d'%k:d for k,d in r.items()}).to_json(os.environ['SAVE'])\n",__file__,'exec'))
