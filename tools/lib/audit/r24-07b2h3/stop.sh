#!/bin/sh
# 7b2h3 (563): 553's stopwatch read on each arm's own tosses (stop2.py: MLB's answer, less the method's lean on ourselves): seconds the real ball takes beyond the arm's.   sh stop.sh ARM ..
H=$(cd "$(dirname "$0")" && pwd); python3 -W ignore -c "
import sys; s=open('$H/../r24-07b2h-ground/stop2.py').read(); __file__='$H/x.py'; sys.argv=['x','/root/w/c65']+'$*'.split(); exec(compile(s,'stop2','exec'))"
