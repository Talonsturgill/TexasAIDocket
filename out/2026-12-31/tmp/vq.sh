cd /home/user/TexasAIDocket; F=out/velocity/2027-01-01
until grep -q "BUILD DONE" $F/2/tmp/build.log || ! pgrep -f "velocity.py build $F/2" >/dev/null; do sleep 3; done
mkdir -p $F/1/tmp; python3 scripts/velocity/velocity.py build $F/1 > $F/1/tmp/build.log 2>&1
