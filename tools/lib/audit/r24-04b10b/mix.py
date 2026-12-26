# MLB's mix of type, count and side for paper.js, and one season's pitches by pitcher and type.   python3 mix.py MLB.pkl MIX.tsv  |  python3 mix.py --use ECACHE
import sys; sys.path.insert(0,sys.path[0]+'/../r24-04b10a'); from base10a import *
if sys.argv[1]=='--use':
    d=pd.concat(pd.read_csv(p,sep='\t',usecols=['pitcher','pitch_type']) for p in glob.glob(sys.argv[2]+'/pitches-*.gz')); d.groupby(['pitcher','pitch_type']).size().rename('n').reset_index().to_csv(sys.argv[2]+'/use.tsv',sep='\t',index=False)
else:
    M=pd.read_pickle(sys.argv[1]); g=M.groupby(['t','c','same','p_throws'],observed=True).size(); g=(g/g.sum()).rename('share').reset_index(); g['same']=g.same.astype(int); g.to_csv(sys.argv[2],sep='\t',index=False)
