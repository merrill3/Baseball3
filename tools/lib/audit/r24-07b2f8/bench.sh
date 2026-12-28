#!/bin/sh
# 7b2f8 (631): puts this folder's scripts beside 7b2f7's on the bench. Run after any change here.   sh bench.sh
cp "$(cd "$(dirname "$0")" && pwd)"/*.py /root/w/c71/tools/lib/audit/f7/
