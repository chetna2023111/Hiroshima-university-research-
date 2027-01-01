#!/bin/bash
export KLAYOUT_PATH=/foss/pdks/ihp-sg13g2/libs.tech/klayout:$HOME/.klayout
N=2; S=4
WLIST=${WLIST:-"4 5 6"}
DLIST=${DLIST:-"60 65 70 75 79"}
RES=/foss/designs/threeport/results
cd /foss/designs/threeport/ind500p
mkdir -p $RES
for GW in $WLIST; do
  for GD in $DLIST; do
    NAME=OctaPCell_w${GW}_s${S}_d${GD}
    if [ -f $RES/$NAME.s3p ]; then echo "skip $NAME"; continue; fi
    echo "=== $NAME start $(date)" | tee -a batch_summary.txt
    W=$GW S=$S D=$GD N=$N OUT=$NAME.gds klayout -zz -nc -r /foss/designs/threeport/gen_layout.py 2>&1 | grep -E "GEN3|ERROR" | tee -a batch_summary.txt
    if [ ! -f $NAME.gds ]; then echo "no gds for $NAME" | tee -a batch_summary.txt; continue; fi
    sed "25s/.*/gds_filename = \"$NAME.gds\"/" openEMS_pcell.py > openEMS_$NAME.py
    python3 openEMS_$NAME.py > run_$NAME.log 2>&1
    if [ -f output/openEMS_${NAME}_data/openEMS_$NAME.s3p ]; then
      cp output/openEMS_${NAME}_data/openEMS_$NAME.s3p $RES/$NAME.s3p
      echo "=== $NAME done $(date)" | tee -a batch_summary.txt
    else
      echo "=== $NAME FAILED, see run_$NAME.log" | tee -a batch_summary.txt
    fi
  done
done
