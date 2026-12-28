#!/bin/sh
# 7b2f2: the way to the ball, link by link: the plain ball's pick-up with one link changed at a time (nothing kept: a reading).   way.sh COPY
cd "$(dirname "$0")"; B=../r24-07b2f-reach/arms/r2.json; mkdir -p /root/w/arm
mk(){ python3 -I - "$1" "$2" "$B" <<'E'
import json,sys; d=json.load(open(sys.argv[3])); d.update(json.loads(sys.argv[2])); json.dump(d,open('/root/w/arm/%s.json'%sys.argv[1],'w'))
E
}
mk first '{"POS.LF":[0.478,86.6,0.95],"POS.CF":[0.397,87,0.9],"POS.RF":[0.494,89,0.95]}'; mk speed '{"BALL.legs":{"top":29.64,"back":0.563,"backPow":3.6,"in":0.184,"inPow":1.7,"wall":0.45,"near":15}}'; mk back '{"BALL.legs":{"top":28.14,"back":0,"backPow":3.6,"in":0,"inPow":1.7,"wall":0.45,"near":15}}'; mk turf '{"BALL.turf":5}'; mk roll '{"BALL.rollDecel":12}'
for n in first speed back turf roll; do PLAIN=1 sh ../r24-07b2f2b/field.sh $1 w_$n /root/w/arm/$n.json /root/w/hl.f32 1; done
