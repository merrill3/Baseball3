# r24-02's own parts (1, 3, 4, 5) on a set of prepared seasons, written to OUT_DIR instead of r24-02/out.
# python3 -I parts.py WORK_DIR OUT_DIR part13|part4|part5
import sys, os, runpy
sys.dont_write_bytecode = True
work, out, part = sys.argv[1:4]
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'r24-02')
sys.path.insert(0, base)
import lib
lib.OUT = os.path.abspath(out); os.makedirs(lib.OUT, exist_ok=True)
sys.argv = [part, work]
runpy.run_path(os.path.join(base, {'part13': 'parts13.py', 'part4': 'part4.py', 'part5': 'part5.py'}[part]), run_name='__main__')
