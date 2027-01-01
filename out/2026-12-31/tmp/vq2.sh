cd /home/user/TexasAIDocket; F=out/velocity/2027-01-01
while ! grep -q "BUILD DONE" $F/3/tmp/build.log; do sleep 3; done
python3 scripts/velocity/velocity.py build $F/2 > $F/2/tmp/build.log 2>&1
