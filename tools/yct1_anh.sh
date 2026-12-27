#!/bin/bash
# Ảnh cho bài ôn tập YCT 1: $1 = thư mục trang sách 170 dpi (h-NN.jpg), $2 = ppt/media của "YCT1 lesson 12", $3 = ppt/media của "YCT-6"
O="$(cd "$(dirname "$0")/.." && pwd)/content/yct-1/media/img"; H=$1; P=$2; Q=$3
c(){ # tên trang x0 y0 x1 y1 (toạ độ trên trang rộng 574)
 local k=2.449; local x=$(echo "$3*$k/1"|bc) y=$(echo "$4*$k/1"|bc) w=$(echo "($5-$3)*$k/1"|bc) h=$(echo "($6-$4)*$k/1"|bc)
 convert "$H/h-$2.jpg" -crop ${w}x${h}+$x+$y +repage -resize 640x520 -unsharp 0x1 -quality 86 "$O/$1.webp"; }
c nihao 04 162 158 330 310; c laoshihao 04 248 337 412 505; c zaijian 04 104 526 235 705
c jia4 17 215 137 370 382; c yecan 17 182 435 402 600
c baba2 19 325 95 412 268; c gege 19 339 355 480 508; c jiejie 19 168 468 248 606
c meimei 27 112 212 236 374; c daxiang 27 136 519 286 637
c shengri 42 242 160 488 366; c rili 42 197 460 432 656; c shoubiao 47 122 168 467 348
c chipingguo 52 183 148 284 368; c chimian 52 180 464 418 668
c hao21 57 76 140 164 229; c xiangbi 57 224 146 338 229; c zaixuexiao 57 372 146 506 219
c yikou4 57 116 264 170 349; c sansui 57 224 262 340 344; c maoyu 57 402 256 478 347
c gui1 57 97 523 210 624; c gui2 57 246 523 366 614; c gui3 57 98 638 220 740; c gui4 57 247 624 372 740
# hươu cao cổ: che khung lời
convert "$H/h-27.jpg" -fill '#fdfdf8' -draw "rectangle 794,960 1200,1068" -crop 270x550+670+1008 +repage -resize 640x520 -quality 86 "$O/changjinglu.webp"
p(){ convert "$2" -trim +repage -resize 520x520 -quality 88 "$O/$1.webp"; }
p laoshi $P/image10.png; p mian $P/image11.png; p yu $P/image12.png; p gou $P/image13.png; p shui $P/image15.png; p niao $P/image16.png
p baba $P/image17.png; p mama $P/image18.png; p mao $P/image21.png; p jia $P/image22.png; p pingguo $P/image23.png; p xuexiao $P/image24.png
p shangdian $P/image25.png; p dangao $P/image31.png; p mifan $P/image32.png; p niunai $P/image34.png
p toufa $Q/image71.png; p yanjing $Q/image76.png; p bizi $Q/image73.png; p erduo $Q/image75.png; p shou $Q/image67.png
