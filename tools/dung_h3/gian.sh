sed "s/bai-KY-/bai-$2-/; s/'BK'/'$1'/" /tmp/g.py > /tmp/g_.py; python3 /tmp/g_.py | grep -v "False, False\]"
