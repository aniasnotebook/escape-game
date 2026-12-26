#!/bin/bash
# paper cards at full size: ./finalsp.sh FILE NAMES
cd "$(dirname "$0")"; export PV=${PV:-100} SM=${SM:-8}; f=$1; shift
printf "%s\n" "$@" | nice xargs -P 3 -I{} timeout 220 ./bd.sh $f {} | grep -v draw; python3 grade.py "$@"
