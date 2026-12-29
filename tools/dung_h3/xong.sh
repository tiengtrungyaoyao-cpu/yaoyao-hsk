#!/bin/bash
# /tmp/xong.sh sách bài : âm câu + kiểm + nét + phát âm + build + ảnh
cd /home/claude/yaoyao-hsk
python3 tools/skills_audio.py content/$1/skills-$2.json 2>/dev/null | tail -1
YY_BOOK_DIR=content/$1 python3 tools/kiem_am.py $2 2>/dev/null | grep -v "OOV" | tail -5
python3 tools/hz_data.py /tmp/hw/package | tail -1
python3 tools/phat_am.py 2>&1 | grep "$1"
python3 build.py | tail -1
sed -i "s#'yy-hsk-book','hsk-.'#'yy-hsk-book','$1'#" /tmp/sheet.py
mkdir -p /tmp/sl9; python3 /tmp/sheet.py $2 /tmp/sl9 $3; mkdir -p /tmp/v$2; cp /tmp/sl9/sheet*.jpg /tmp/v$2/
