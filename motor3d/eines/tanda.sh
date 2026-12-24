# tanda finita: bash /tmp/tanda.sh NN_clau NN_clau …
cd /home/claude/fabrica-videos
for j in "$@"; do [ -e /tmp/q/$j ] || continue
 k=${j#*_}; IFS='|' read -r d r < /tmp/q/$j; echo "$(date +%H:%M) comença $k" >> /tmp/cuaq.log
 if [ -n "$r" ] && [ -e $d/parts/l.txt ]; then set --  --redo "$r"; else set --; fi
 if python3 motor3d/render3d.py $d "$@" > /tmp/h5_$k.txt 2>&1; then
  ffmpeg -nostdin -v error -y -i $d/short.mp4 -c:v libx264 -preset veryfast -crf 20 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart /tmp/T_$k.mp4
  ffmpeg -nostdin -v error -y -i $d/short.mp4 -vf "fps=1/2,scale=150:-1,tile=16x2" -frames:v 1 -q:v 3 /tmp/s5_$k.jpg
  a=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $d/short.mp4); b=$(ffprobe -v error -show_entries format=duration -of csv=p=0 /tmp/T_$k.mp4)
  if python3 -c "import sys;sys.exit(abs($a-$b)>.3)"; then mv /tmp/T_$k.mp4 /tmp/W_$k.mp4; touch /tmp/fet/$k; echo "$(date +%H:%M) fet $k $a" >> /tmp/cuaq.log; rm -f /tmp/q/$j; else echo "DUR $k" >> /tmp/cuaq.log; fi
 else echo "ERR $k" >> /tmp/cuaq.log; fi
done
