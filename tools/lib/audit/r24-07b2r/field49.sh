#!/bin/sh
# 7b2r (549): field49.js on four processes.   sh field49.sh COPY NAME ARM.json|{levers} [DRAWS]    (/root/w9/NAME.f32)
cd "$(dirname "$0")"; for i in 0 1 2 3; do node field49.js $1 "$3" /root/w9/h.f32 /root/w9/$2.$i $i 4 ${4:-3} & done; wait; cat /root/w9/$2.[0-3] > /root/w9/$2.f32; rm /root/w9/$2.[0-3]
