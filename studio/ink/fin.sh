#!/bin/bash
# fin.sh FILE NAMES : full size, three at a time; each picture is graded as soon as it is ready
cd "$(dirname "$0")"; export PV=100 SM=${SM:-5}; f=$1; shift
printf '%s\n' "$@" | nice xargs -P 3 -I{} sh -c "timeout 700 ./bd.sh $f {} | grep OK && python3 grade.py {}"
