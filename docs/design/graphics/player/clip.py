# Frames to a clip, twice at true speed, then the action 8 times slower: python clip.py FRAMES_DIR OUT.mp4 480:540 FIRST LAST   (frames f_1000.png is contact or release, 120 a second)
import sys,glob,subprocess
d,out,size=sys.argv[1:4]; a,b=int(sys.argv[4]),int(sys.argv[5]); K=sorted(int(p[-8:-4]) for p in glob.glob(d+'/f_*.png')); L=[]
f=lambda k,s:L.append(f"file '{d}/f_{k:04d}.png'\nduration {s:.6f}")
for _ in range(2): [f(k,1/60) for k in K if k%2==0]; f(K[-1],.6)
for k in K:
    if a<=k<=b: f(k,1/15)
f(b if b in K else K[-1],.7); L.append(L[-1].split('\n')[0]); open(out+'.txt','w').write('\n'.join(L))
subprocess.run(['ffmpeg','-y','-v','error','-threads','1','-f','concat','-safe','0','-i',out+'.txt','-vf',f'fps=60,scale={size}:flags=lanczos,format=yuv420p','-c:v','libx264','-crf','19','-movflags','+faststart',out],check=True)
