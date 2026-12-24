#!/bin/sh
# Five numbers to a levers file.   lev.sh OUT.json callRound callOut eyeRound eyeOut takeAll
echo "{\"PITCH.callRound\":$2,\"PITCH.callOut\":$3,\"CPU.swing.eyeRound\":$4,\"CPU.swing.eyeOut\":$5,\"CPU.swing.takeAll\":$6}" > $1
