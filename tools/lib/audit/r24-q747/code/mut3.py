import subprocess,shutil,os,re,sys,time
sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v747/code/scripts')
import mut
S='/tmp/claude-0/s/436410762147/scratchpad/v747/code'; T=S+'/'+sys.argv[3]
files=sys.argv[1].split(','); sel=sys.argv[2].split(',')
for m in mut.M:
    if m[0][:2] not in sel: continue
    name,f,a,b=m; p=T+'/'+f; orig=open(p).read()
    if a:
        assert orig.count(a)==1
        open(p,'w').write(orig.replace(a,b))
    try:
        res=[]
        for t in files:
            t0=time.time(); r=subprocess.run(['node','tools/test.js',t],cwd=T,capture_output=True,text=True)
            out=r.stdout+r.stderr; res.append('%s:%s(%ds,ok %d)'%(t,'CAUGHT' if r.returncode else 'pass',time.time()-t0,len(re.findall(r'^ok ',out,re.M))))
        print('%-60s %s'%(name,' '.join(res)),flush=True)
    finally:
        open(p,'w').write(orig)
