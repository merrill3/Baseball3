#!/bin/sh
while ! grep -q '^bip\|stopped' /root/w/fetch.log; do sleep 3; done; tail -4 /root/w/fetch.log
