cd /home/user/TexasAIDocket; a=$(cat out/2026-12-3*/reel/mp3.log | grep -cE "^rc|ALLDONE"); m=$(git rev-parse origin/main)
for i in $(seq 18); do sleep 30; [ "$(cat out/2026-12-3*/reel/mp3.log | grep -cE '^rc|ALLDONE')" != "$a" ] && break
 if [ $((i%6)) = 0 ]; then git fetch -q origin main; [ "$(git rev-parse origin/main)" != "$m" ] && break; fi; done
tail -qn2 out/2026-12-3*/reel/mp3.log | cut -c1-260; git log $m..origin/main --format='NEW %h %cI %s'; date -u
