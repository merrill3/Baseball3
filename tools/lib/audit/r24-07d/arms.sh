#!/bin/sh
# 547d part 4: every arm, seeds 104 to 107.   sh arms.sh
cd "$(dirname "$0")"; L=../r24-07b2f2-turn/arms/t1.json; export T=$PWD/mend.js P=4
V='"v":{"SI":0.9956,"FC":0.9541,"SL":0.909,"ST":0.8788,"CU":0.853,"FS":0.9142},"own":{"SI":0.39,"FC":1.8,"SL":1.92,"ST":1.85,"CU":2.69,"FS":2.27}'
run(){ SPEED="$2" sh play.sh $1 $L 104 105 106 107; }
run add '{"add":0.9}'; run anchor '{"anchor":94.4}'; run step "{$V}"; run sd '{"sd":1.0}'; run all "{\"add\":0.9,\"sd\":1.0,$V}"; run alla "{\"anchor\":94.4,\"sd\":1.0,$V}"
