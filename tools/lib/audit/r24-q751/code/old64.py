import sys
sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v747/code/scripts')
import mut
from concurrent.futures import ThreadPoolExecutor
mut.S='/tmp/claude-0/s/436410762147/scratchpad/v751/code/o64'; mut.L='/tmp/claude-0/s/436410762147/scratchpad/v751/code/lite'
import os; os.makedirs(mut.S+'/mut',exist_ok=True)
with ThreadPoolExecutor(2) as p:
    for line in p.map(mut.one,enumerate(mut.M)): print(line.replace('of 5','of 8'),flush=True)
