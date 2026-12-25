#!/bin/bash
# tests/hand.sh PORT tap X Y | drag X1 Y1 X2 Y2 | scroll X Y DY | shot     prints the path of a screenshot
port=$1; shift; curl -s --noproxy '*' "http://localhost:$port/$(printf %s "$*" | sed 's/ /%20/g')"
