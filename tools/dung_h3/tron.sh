# tron.sh bài [ảnh?]: dựng trọn + kiểm
cd /home/claude/yaoyao-hsk; python3 tools/h2.py hsk-3 $1 $2 $3 $4 $5 $6 $7 2>&1 | grep '!!\|??\|? nghe\|Error\|không có\|slide\b' | cut -c1-200
bash /tmp/xong.sh hsk-3 $1; bash /tmp/gian.sh hsk-3 $1; echo XONG
