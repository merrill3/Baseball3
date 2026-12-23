#!/usr/bin/env python3
"""One self-contained page out of index.html and its scripts: python pack.py OUT.html"""
import re,sys,os
d=os.path.dirname(os.path.abspath(__file__)); h=open(d+'/index.html').read()
h=re.sub(r'<script src="([\w.-]+)"></script>',lambda m:'<script>\n'+open(d+'/'+m[1]).read().replace('</script','<\\/script')+'\n</script>',h); open(sys.argv[1],'w').write(h); print(len(h),'bytes')
