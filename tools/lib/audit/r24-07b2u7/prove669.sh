#!/bin/sh
# 7b2u7: the proof: levers off (four hashes) and arms.   sh prove669.sh PLAIN [ARM.json ..]
H=$(cd "$(dirname "$0")" && pwd); sh $H/../r24-07b2u4/prove662.sh $1 $H/../r24-07b2u4/arms/who.json; P=$1; shift; for a in "$@"; do sh $H/../r24-07b2u6/prove668.sh $P $a; done
