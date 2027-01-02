#!/bin/bash
# làmina de la biblioteca d'òrgans 3D → /tmp/organs.jpg · bash motor3d/eines/lamina3d.sh [noms…]
cd "$(dirname "$0")/../.."; N=${*:-tors0 tors1 panxa cap estomac moc cel parq}; A=""; for n in $N; do A="$A $n:.5"; done
python3 motor3d/eines/gran.py videos/_v21/_organs $A; i=0; L=""; for n in $N; do L="$L -i /tmp/g$i.jpg"; i=$((i+1)); done
F=""; for k in $(seq 0 $((i-1))); do F="$F[$k:v]scale=430:-2[a$k];"; done; X=""; for k in $(seq 0 $((i-1))); do X="$X[a$k]"; done
if [ $i -gt 4 ]; then O=""; for k in $(seq 0 $((i-1))); do O="$O|$(( (k%4)*434 ))_$(( (k/4)*768 ))"; done; ffmpeg -y -v error $L -filter_complex "$F${X}xstack=inputs=$i:layout=${O:1}:fill=white" -frames:v 1 /tmp/organs.jpg; elif [ $i -gt 1 ]; then ffmpeg -y -v error $L -filter_complex "$F${X}hstack=$i" -frames:v 1 /tmp/organs.jpg; else cp /tmp/g0.jpg /tmp/organs.jpg; fi
