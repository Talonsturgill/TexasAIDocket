cd /home/user/TexasAIDocket; F=out/velocity/2027-01-01
while pgrep -f "tmp/vq.sh" >/dev/null; do sleep 3; done
mkdir -p $F/3/tmp; python3 scripts/velocity/velocity.py build $F/3 > $F/3/tmp/build.log 2>&1
