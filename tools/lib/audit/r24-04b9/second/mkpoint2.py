# A point's numbers written into a fresh UNSALTED copy of the repo with trial.patch and reader/one.patch in, for the guards (mkpoint9.py with the one-strike number).   python3 mkpoint2.py POINT.json NEW_FOLDER     from the repo's root; NEW_FOLDER must not exist
import os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); subprocess.run([sys.executable, H + '/../mkpoint9.py', *sys.argv[1:3]], check=True); subprocess.run(['patch', '-p1', '-s', '-d', sys.argv[2]], input=open(H + '/../reader/one.patch').read(), text=True, check=True)
