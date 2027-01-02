# 7b2y3d3 (751): the reviewer's own mutation list (r24-q747/code/mut.py) in scratch copies under /root/w, with a given test file.   python3 mutrun751.py TESTFILE JOBS [numbers]
import sys,os,shutil,re,subprocess
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+"/../../../.."); t=open(R+'/tools/lib/audit/r24-q747/code/mut.py').read(); D='/root/w/mut-'+os.path.basename(sys.argv[1])[:3]
shutil.rmtree(D,ignore_errors=True); L=D+'/lite'; os.makedirs(L+'/tools/tests'); shutil.copytree(R+'/js',L+'/js')
for f in os.listdir(R+'/tools'):
    if f.endswith('.js'): shutil.copy(R+'/tools/'+f,L+'/tools')
os.makedirs(L+'/tools/lib'); [shutil.copy(R+'/tools/lib/'+f,L+'/tools/lib') for f in os.listdir(R+'/tools/lib') if f.endswith('.js')]
shutil.copy(R+'/index.html',L); shutil.copy(sys.argv[1],L+'/tools/tests/afteranerror.test.js')
t=re.sub(r"^S='.*?'","S='%s'"%D,t,flags=re.M).replace('ThreadPoolExecutor(2)','ThreadPoolExecutor(%s)'%(sys.argv[2])).replace('of 5','of N'); sys.argv=sys.argv[:1]+sys.argv[3:]
exec(compile(t,'mut.py','exec'))
