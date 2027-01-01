cd /home/user/TexasAIDocket; F=out/velocity/2027-01-01
mv $F/1/tmp/build.log $F/1/tmp/build.r1.log
python3 scripts/velocity/velocity.py build $F/1 > $F/1/tmp/build.log 2>&1
