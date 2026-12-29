#!/bin/sh
# 7b2f11 (664): 654's scratch copy (past.sh first) shows the recorder the men, the ball's path and the stop. Scratch copies only; draws nothing.   sh copy.sh COPY
f=$1/js/core/ball.js; case "$(realpath $f)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
grep -q B3.D664 $f || sed -i 's/^  function playOut(g, contact, D, off, path, S) {$/&\n    B3.D664 = D; B3.P664 = path; B3.S664 = null;/; s/^      let stop = infieldStop(g, path, D);$/&\n      B3.S664 = stop;/' $f; grep -c '[DS]664 =' $f
