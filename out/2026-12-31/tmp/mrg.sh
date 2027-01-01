cd /home/user/TexasAIDocket; H=c680274829b30619f83bec0b7ae02b29a4676bf2
for i in $(seq 90); do sleep 20; J=$(gh api "repos/Talonsturgill/TexasAIDocket/commits/$H/check-runs?per_page=50" --jq '.check_runs[]|.name+":"+(.conclusion//.status)') || continue
 n=$(echo "$J" | grep -c ":success"); bad=$(echo "$J" | grep -vE ":(success|skipped)$" | tr '\n' ' ')
 echo "$bad" | grep -qE "failure|cancelled|timed_out" && { echo "RED $bad"; echo MRGDONE; exit; }
 [ -z "$bad" ] && [ "$n" -ge 14 ] && { echo "$J"; gh api -X PUT repos/Talonsturgill/TexasAIDocket/pulls/749/merge -f merge_method=merge -f sha=$H; echo; echo MRGDONE; exit; }
done; echo "TIMEOUT $bad"; echo MRGDONE
