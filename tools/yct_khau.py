"""Bài ôn tập YCT · "Trả lời câu hỏi" theo chủ đề, hỏi hết những gì đã học (cô yêu cầu 31/12/2026).
  python3 tools/yct_khau.py 1|2      → ghi khaungu + khauchu vào content/yct-1/on-tap.json · content/yct-2/12.json
CHẠY LẠI sau khi chạy yct1_on_tap.py hoặc yct2/chay.py 12; xong chạy tools/phat_am.py. Câu đã có ở các bài thì dùng lại âm; câu mới đọc máy vào media/kn/.
Mỗi dòng: ảnh ; câu hỏi|nghĩa ; câu trả lời mẫu|nghĩa ; ý cần có (a|b) — nghĩa bỏ trống nếu câu đã có ở bài học."""
import glob, hashlib, importlib, json, os, re, sys
B = sys.argv[1]; os.environ['YCT'] = B; T = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [T + '/yct1b'] * (B == '1') + [T + '/yct2']
import khung as K, hinh
C = {'1': [
('你好', 'Chào hỏi', '1-vay', '''1-bk1;你好！;你好！;你好|好
1-kinh;老师好！;你好！;好
2-hoi;你好吗？;我很好。;好
2-ten;你叫什么名字？;我叫月月。;我叫|我是
2-cogiao;你认识老师吗？;认识。;认识
2-vui;你高兴吗？;我很高兴。;高兴
1-bk3;再见！;再见！;再见'''),
('哪国人', 'Con là người nước nào', '3-nuoc', '''3-coviet;你是哪国人？;我是越南人。;人
3-cotrung;你是中国人吗？|Con là người Trung Quốc à?;不是，我是越南人。|Không ạ, con là người Việt Nam.;不是|越南
3-cogiao;她是谁？;她是老师。;老师
gege;他是谁？;他是我哥哥。;哥哥
3-cotrung;成龙是哪国人？;中国人。;中国
3-conhat;他是美国人吗？|Bạn ấy là người Mỹ à?;不是，他是日本人。|Không ạ, bạn ấy là người Nhật.;日本
mama;你妈妈是哪国人？;我妈妈是越南人。;人'''),
('我家', 'Gia đình và tuổi', '4-n4', '''4-n4;你家有几口人？有谁和谁？他们多大？;我家有四口人，爸爸、妈妈、姐姐和我。姐姐十岁，我八岁。;口人|爸|妈
5-be8;你今年几岁？;我今年八岁。;岁
jiejie;你有姐姐吗？;没有。;有
4-2chi;你有几个姐姐？|Con có mấy chị gái?;我有一个姐姐。|Con có một chị gái.;个|没有
5-emtrai;你有弟弟吗？|Con có em trai không?;有，我弟弟六岁。|Có ạ, em trai con 6 tuổi.;有
5-be6;你妹妹几岁？|Em gái con mấy tuổi?;我妹妹六岁。|Em gái con 6 tuổi.;岁|没有
baba;你爸爸多大？;我爸爸三十五岁。;岁
5-ong;你有爷爷和奶奶吗？|Con có ông bà không?;我有爷爷和奶奶，我爱他们。|Con có ông bà, con yêu ông bà.;有|爱
mama;你爱爸爸妈妈吗？|Con có yêu bố mẹ không?;我很爱爸爸妈妈。|Con rất yêu bố mẹ.;爱'''),
('个子 头发', 'Cơ thể', '6-dang', '''6-dang;你的个子怎么样？高吗？;我的个子很高。;高|小|大
6-dai;你的头发长吗？;我的头发不长。;长
yanjing;你的眼睛大吗？|Mắt con có to không?;我的眼睛很大。|Mắt con rất to.;大|小
shou;你的手大吗？|Tay con có to không?;我的手很小。|Tay con rất nhỏ.;大|小
6-cao;你爸爸的个子高吗？;我爸爸的个子很高。;高
6-voi;谁的鼻子长？;大象的鼻子长。;大象
6-mieng;你的嘴巴大吗？|Miệng con có to không?;我的嘴巴不大。|Miệng con không to.;大|小
6-huou;谁的个子高？|Ai cao nhỉ?;长颈鹿的个子真高！|Hươu cao cổ cao thật!;长颈鹿
6-taidai;谁的耳朵长？|Tai của ai dài?;小兔的耳朵长。|Tai của thỏ con dài.;兔'''),
('小猫 小狗', 'Con vật', '7-gan', '''gou;这是什么？;这是狗。;狗
yu;那是什么？|Kia là con gì?;那是鱼。|Kia là con cá.;鱼
gou;你家有小狗吗？;有，我很喜欢小狗。;有
mao;你有小猫吗？;我有一只小猫。;有
niao;那是谁的鸟？;那是爷爷的鸟。;的
7-nhieuchim;你看，那儿有什么？|Con nhìn xem, đằng kia có gì?;那儿有小鸟。|Đằng kia có chim con.;鸟
gou;我喜欢小狗，你呢？|Cô thích chó con, còn con?;我也喜欢小狗。|Con cũng thích chó con.;也|喜欢
7-nhieu;这儿的鱼多吗？|Cá ở đây có nhiều không?;这儿的鱼很多。|Cá ở đây rất nhiều.;多
mao;你喜欢小猫吗？|Con có thích mèo con không?;我很喜欢小猫。|Con rất thích mèo con.;喜欢
7-ho;你属什么？;我属鸡。;属|鼠|牛|虎|兔|龙|蛇|马|羊|猴|鸡|狗|猪'''),
('你去哪儿', 'Con đi đâu, ở đâu', '8-odau', '''8-odau;你去哪儿？;我去学校。;去
8-o;你在哪儿？;我在家。;在
mama;你妈妈在哪儿？;我妈妈在家。;在
shangdian;你去商店吗？|Con có đi cửa hàng không?;我不去商店，我去学校。|Con không đi cửa hàng, con đi học.;去
8-congvien;你们去哪儿？|Các con đi đâu?;我们去公园。|Chúng con đi công viên.;去
8-benhvien;他去医院吗？|Bạn ấy đi bệnh viện à?;他不去医院，他回家。|Bạn ấy không đi bệnh viện, bạn ấy về nhà.;去|回家
2-cogiao;老师在学校吗？|Cô giáo có ở trường không?;老师在学校。|Cô giáo ở trường.;在'''),
('几月几号', 'Ngày, tháng, thứ', '9-homnay', '''9-homnay;今天几月几号？;今天三月五号。;月|号
9-tuan;今天星期几？;今天星期五。;星期
9-ngaymai;明天星期几？|Ngày mai thứ mấy?;明天星期六。|Ngày mai thứ Bảy.;星期
9-homqua;昨天星期几？|Hôm qua thứ mấy?;昨天星期四。|Hôm qua thứ Năm.;星期
shengri;你的生日是几月几号？;我的生日是五月六号。;月
9-thich;你喜欢星期几？;我喜欢星期天。;星期
8-o;星期天你去学校吗？|Chủ nhật con có đi học không?;不去，星期天我在家。|Không ạ, Chủ nhật con ở nhà.;去|在家'''),
('现在几点', 'Mấy giờ rồi', '10-bayGio', '''~10:30;现在几点？;现在十点半。;点
~3:20;现在几点几分？|Bây giờ mấy giờ mấy phút?;现在三点二十分。|Bây giờ 3 giờ 20 phút.;点
10-day;今天早上你几点起床？;我六点起床。;点
xuexiao;你几点去学校？;我七点去学校。;点
10-ngu;你几点睡觉？;我晚上九点睡觉。;点
10-gap;明天几点见？;早上八点见。;点
10-somqua;你早上四点起床吗？|Con dậy lúc 4 giờ sáng à?;不，太早了！|Không ạ, sớm quá!;不|早'''),
('吃和喝', 'Ăn và uống', 'dangao', '''dangao;你喜欢吃什么？你的家喜欢吃什么？;我喜欢吃蛋糕，爸爸妈妈喜欢吃面条。;吃
mian;你吃什么？;我吃面条。;吃
niunai;你喝什么？;我喝牛奶。;喝
shui;你喝水吗？|Con uống nước không?;谢谢老师，我喝水。|Con cảm ơn cô, con uống nước.;喝|谢谢
mifan;你吃米饭吗？|Con ăn cơm không?;我吃米饭。|Con ăn cơm.;吃
pingguo;你喜欢苹果吗？|Con có thích táo không?;我很喜欢苹果。|Con rất thích táo.;喜欢
10-sang;早上你吃什么？|Buổi sáng con ăn gì?;我早上吃面条。|Buổi sáng con ăn mì.;吃
shui;牛奶和水，你喝哪个？;我喝牛奶。;喝|水|牛奶
mama;你妈妈喜欢吃什么？;我妈妈喜欢吃面条。;吃'''),
], '2': [
('请坐', 'Lời nói lịch sự', '1-moi', '''1-camon;谢谢你！;不客气。;不客气
1-xinloi;对不起！;没关系。;没关系
1-ngoi;我可以坐这儿吗？;可以，请坐。;可以|坐
1:shui;你喝水吗？;不喝，谢谢。;喝|谢谢
1-noi;我可以说话吗？|Cô nói chuyện được không?;可以，请说。|Được ạ, mời cô nói.;可以|请
1-im;弟弟在睡觉，你可以唱歌吗？|Em trai đang ngủ, con hát được không?;不可以，我不唱歌。|Không ạ, con không hát.;不'''),
('早上 晚上', 'Một ngày của con', '2-day', '''2-day;你早上几点起床？;我早上六点起床。;点
2-trua;你中午吃什么？|Buổi trưa con ăn gì?;我中午吃米饭。|Buổi trưa con ăn cơm.;吃
11-chieu;你下午做什么？|Buổi chiều con làm gì?;我下午玩儿。|Buổi chiều con chơi.;玩|看|学习|运动|画|写|做
2-ngu;你晚上几点睡觉？;我九点睡觉。;点
~10:07;几点了？;十点零七了。;点
2-docsach;你喜欢看书吗？|Con có thích đọc sách không?;我很喜欢看书。|Con rất thích đọc sách.;喜欢
2-viet;你今天写字了吗？|Hôm nay con viết chữ chưa?;写了，我写了十分钟。|Rồi ạ, con viết mười phút.;写
11-thethao;星期天你做什么？;我和爸爸运动。;运动|看|玩|学习|去|画'''),
('房间 书包', 'Đồ vật ở đâu', '3-phong', '''3-phong;你的房间里有什么？;有床、桌子和椅子。;床|桌子|椅子|电视|书
3-but;你的铅笔在哪儿？;在书包里。;在
3-cap;书包里有什么？;有书和铅笔。;书|铅笔
3-r-sach;书在哪儿？|Quyển sách ở đâu?;书在桌子上。|Quyển sách ở trên bàn.;桌子|上
3-tren;小猫在哪儿？;小猫在上边。;上
3-duoi;小猫在上边吗？|Mèo con ở trên à?;不，小猫在下边。|Không ạ, mèo con ở dưới.;下
3-trai;小猫在左边吗？|Mèo con ở bên trái à?;是，小猫在左边。|Vâng, mèo con ở bên trái.;左
3-phai;小猫在右边吗？|Mèo con ở bên phải à?;是，小猫在右边。|Vâng, mèo con ở bên phải.;右
3-trong;小猫在里面吗？|Mèo con ở bên trong à?;是，小猫在里面。|Vâng, mèo con ở bên trong.;里
3-tv;你喜欢看电视吗？;喜欢。;喜欢'''),
('什么颜色', 'Màu sắc và số lượng', '4-mau', '''4-mau;你喜欢什么颜色？;我喜欢红色。;色
3-cap;你的书包是什么颜色的？;红色的。;色
1:pingguo;苹果是什么颜色的？;苹果是红色的。;红|绿
9-chuoi;香蕉是什么颜色的？|Quả chuối màu gì?;香蕉是黄色的。|Quả chuối màu vàng.;黄|绿
4-xanhduong;你有蓝色的书吗？|Con có quyển sách màu xanh dương không?;没有，我有绿色的书。|Không ạ, con có sách màu xanh lá.;有
9-chotrang;白色的小狗漂亮吗？|Con chó nhỏ màu trắng có đẹp không?;白色的小狗很漂亮。|Con chó nhỏ màu trắng rất đẹp.;漂亮
1:toufa;你的头发是什么颜色的？|Tóc con màu gì?;我的头发是黑色的。|Tóc con màu đen.;色
4-haimeo;这儿有几只猫？;有两只猫。;两|二
4-cap2;你的书包里有什么？;有两本书和铅笔。;书|铅笔
4-dep;老师漂亮吗？|Cô giáo có xinh không?;老师很漂亮！|Cô giáo rất xinh!;漂亮
4-ten;你叫什么名字？;我叫月月。;我|叫'''),
('你会做什么', 'Con biết làm gì', '5-hat', '''5-hanyu;你会不会说汉语？;我会说汉语。;会
5-hat;你会唱歌吗？|Con biết hát không?;我会唱歌。|Con biết hát.;会
5-mua;你会不会跳舞？|Con biết múa không?;我不会跳舞。|Con không biết múa.;会
5-nau;你会不会做饭？;我不会做饭。;会
1:mian;你妈妈会做什么？;我妈妈会做面条。;会|做
5-bacsi;你爸爸是不是医生？;不是，我爸爸是老师。;是
5-daubep;她是医生吗？|Cô ấy là bác sĩ à?;不是，她是厨师。|Không ạ, cô ấy là đầu bếp.;厨师
5-banhbao;包子好吃不好吃？;包子很好吃。;好吃'''),
('多少钱', 'Đi mua đồ', '6-mua', '''6-mua;你要买什么？;我要买包子。;买
5-banhbao;包子多少钱一个？|Bánh bao bao nhiêu tiền một cái?;两块钱一个。|Hai đồng một cái.;块
6-g5;奶茶多少钱一杯？;五块钱一杯。;块
6-g10;你有几块钱？;我有十块钱。;块|钱
6-tra;你要喝什么？;我要喝果汁。;喝|茶|汁|水|奶
6-traxanh;绿茶和红茶，你喝哪个？|Trà xanh và hồng trà, con uống loại nào?;我喝绿茶。|Con uống trà xanh.;茶
6-coca;你要可乐吗？|Con lấy cô-ca không?;不要，我要一杯奶茶。|Không ạ, con lấy một cốc trà sữa.;要
6-hoa;你要买花吗？|Con muốn mua hoa không?;要，我买花，妈妈很高兴。|Có ạ, con mua hoa, mẹ rất vui.;要|买
6-dat;一杯水一百块，你买不买？;太贵了，我不买。;贵|不买'''),
('天气', 'Thời tiết', '7-thoitiet', '''7-thoitiet;今天天气怎么样？;今天天气很好。;天气|热|冷|晴|雨|好
7-nong;今天热不热？;今天很热。;热
7-homqua;今天比昨天热吗？|Hôm nay có nóng hơn hôm qua không?;今天比昨天热。|Hôm nay nóng hơn hôm qua.;热|冷
7-lanh;北京冷不冷？|Bắc Kinh có lạnh không?;北京很冷。|Bắc Kinh rất lạnh.;冷
7-mua;你喜欢下雨吗？;不喜欢，我喜欢晴天。;喜欢
7-tuyet;你喜欢下雪吗？|Con có thích tuyết rơi không?;我很喜欢下雪。|Con rất thích tuyết rơi.;喜欢
7-gio;今天刮风吗？|Hôm nay có gió không?;今天刮风，是阴天。|Hôm nay có gió, trời âm u.;风
7-nuocda;你觉得冰水好喝吗？;我觉得很好喝。;好喝
7-caolun;你和爸爸谁高？;爸爸比我高。;比|高
7-nuocnong;天气冷，你喝热水吗？|Trời lạnh, con uống nước nóng không?;我喝热水。|Con uống nước nóng.;喝
7-newyork;纽约下雪吗？|New York có tuyết rơi không?;纽约下雪，很冷。|New York có tuyết, rất lạnh.;雪|冷'''),
('家人 朋友', 'Người thân và bạn bè', '8-ban', '''8-hocsinh;你是学生吗？;是，我是小学生。;是
8-ban;你有几个好朋友？;我有三个好朋友。;个|朋友
11-hoc;你同学会说汉语吗？|Bạn cùng lớp của con biết nói tiếng Trung không?;会，我同学会说汉语。|Có ạ, bạn cùng lớp con biết nói tiếng Trung.;会
8-hon3;你和妈妈谁高？;妈妈比我高。;高
7-caolun;你比哥哥矮吗？|Con có thấp hơn anh không?;我比哥哥矮。|Con thấp hơn anh.;比|矮|没有
8-emtrai;你有弟弟吗？;有，我有一个弟弟。;有
8-emtrai;你弟弟几岁？;他比我小两岁。;岁
8-ong;你爷爷多大？|Ông nội con bao nhiêu tuổi?;我爷爷七十岁。|Ông nội con 70 tuổi.;岁
8-ba;奶奶喜欢做什么？|Bà nội con thích làm gì?;奶奶喜欢看书。|Bà nội con thích đọc sách.;喜欢
8-trunghoc;你哥哥是大学生吗？|Anh trai con là sinh viên à?;不是，他是中学生。|Không ạ, anh là học sinh trung học.;是|没有'''),
('做什么了', 'Con đã làm gì', '9-vetranh', '''9-xong;你今天吃什么了？;我吃了两个包子。;吃
9-hoaqua;你今天吃水果了吗？;吃了，我吃了一个香蕉。;吃
9-dau;你喜欢吃什么水果？;我喜欢吃草莓。;喜欢|吃
9-dua;西瓜和葡萄，你喜欢哪个？|Dưa hấu và nho, con thích quả nào?;我喜欢西瓜。|Con thích dưa hấu.;西瓜|葡萄|喜欢
9-kem;你今天吃冰淇淋了吗？|Hôm nay con ăn kem chưa?;没吃，妈妈说不可以。|Chưa ạ, mẹ bảo không được.;吃
9-vetranh;你昨天做什么了？;我画画儿了。;了
9-gautruc;你喜欢什么动物？;我喜欢熊猫。;喜欢'''),
('你怎么了', 'Sức khỏe', '10-saothe', '''10-daudau;你怎么了？;我头疼。;疼
10-dauran;你牙疼吗？|Con đau răng à?;我牙不疼。|Con không đau răng.;疼
10-daubung;你肚子疼吗？|Con đau bụng à?;我肚子疼。|Con đau bụng.;疼
10-dui;你的腿长不长？|Chân con có dài không?;我的腿很长。|Chân con rất dài.;长
10-het;你脚不疼了？;不疼了，谢谢！;疼
10-ho;谁咳嗽了？|Ai bị ho thế?;弟弟咳嗽了。|Em trai bị ho.;咳嗽
10-sot;你今天怎么不去学校？;我发烧了。;疼|发烧|咳嗽|医
10-benhvien;你要去医院吗？;我不要去医院。;去|医院
10-hetsua;家里有牛奶吗？;家里没有牛奶了。;没有|有'''),
('学习 运动', 'Học và lớn lên', '11-caolen', '''11-hoc;你学习汉语几年了？;我学习汉语一年了。;年
11-namnay;你今年几岁了？;我今年八岁了。;岁
11-caolen;你比以前高了吗？|Con cao hơn trước chưa?;我比以前高了。;高
11-goi;你会用汉语打电话吗？;会。;会
11-thethao;你喜欢运动吗？|Con có thích vận động không?;我很喜欢运动。|Con rất thích vận động.;喜欢
11-gio;你今天学习几个小时？|Hôm nay con học mấy tiếng?;我学习一个小时。|Con học một tiếng.;小时|分钟
1:xuexiao;你来学校几年了？|Con vào trường mấy năm rồi?;我来学校两年了。|Con vào trường hai năm rồi.;年'''),
]}[B]
DEM = {'1': '他们=tāmen;弟弟=dìdi;美国人=Měiguó rén;日本人=Rìběn rén;呢=ne;三点=sān diǎn', '2': '说=shuō;长不长=cháng bu cháng;写=xiě;请说=qǐng shuō'}[B]
ANH = json.load(open(K.TD + 'anh.json')); tu = json.load(open(K.D2 + 'tu.json')); KHO = {}
for k, w in tu.items(): K.KEY[k] = w; K.TU[w['h']] = K.TU.get(w['h']) or (k, w['p'], w['m'], w['b'])
sys.modules.pop('bai1', None)
for f in sorted(glob.glob(T + ('/yct1b' if B == '1' else '/yct2') + '/bai*.py')): K.them(importlib.import_module(os.path.basename(f)[:-3]).THEM)
K.them(DEM); K.B.n = 'kn'; tep = '/on-tap.json' if B == '1' else '/12.json'
def nap(o):
    if isinstance(o, dict):
        if isinstance(o.get('zh'), str) and o.get('au') and o.get('vi') and o.get('py'): KHO.setdefault(o['zh'], {x: o[x] for x in ('zh', 'py', 'vi', 'au')})
        for v in o.values(): nap(v)
    elif isinstance(o, list): [nap(v) for v in o]
D = json.load(open(K.D2 + tep)); cu = D['khaungu']
for x in cu: nap(x) if '/kn/' not in x['q']['au'] else None  # câu của cô trước
for n in range(1, 12): nap(json.load(open(f'{K.D2}{n}.json'))['khaungu'])
for n in range(1, 12): nap(json.load(open(f'{K.D2}{n}.json')))
moi = []
def cau(s, v):
    z, m = (s.split('|') + [''])[:2]
    if z in KHO and not KHO[z]['au'].startswith('kn/'): return KHO[z]
    if not m: print('Thiếu nghĩa:', z); m = '???'
    o = {'zh': z, 'py': K.py(z), 'vi': m, 'au': K._au(z, v)}; moi.append(z); return o
def xung(o):
    """lời hỏi ở bài ôn: cô gọi 'con', bé xưng 'con'"""
    v = re.sub(r'\bBạn\b(?! (ấy|bè|cùng|tốt|thân))', 'Con', o['vi']); v = re.sub(r'\bbạn\b(?! (ấy|bè|cùng|tốt|thân))', 'con', v)
    return {**o, 'vi': re.sub(r'(?<!úng )\bmình\b', 'con', re.sub(r'\bMình\b', 'Con', v))}
Q = []; CH = []
for i, (h, t, im, ds) in enumerate(C):
    n = len(Q)
    for l in ds.split('\n'):
        a, q, r, k = l.split(';')
        if a in ANH and not os.path.exists(f'{K.M}img/{a}.webp'): hinh.ve({a: ANH[a]}, '/tmp', K.M + 'img/')
        if a[0] not in '#@%~': assert os.path.exists((K.M if a[:2] != '1:' else K.R + '/content/yct-1/media/') + f'img/{a.replace("1:", "")}.webp'), a
        Q.append({'q': xung(cau(q, 'F')), 'a': xung(cau(r, 'F2')), 'keys': k, 'img': a, 'c': i})
    CH.append({'zh': h, 'vi': t, 'img': im, 'n': len(Q) - n})
chu = ''.join(x['q']['zh'] + x['a']['zh'] for x in Q); print(len(Q), 'câu;', len(moi), 'câu mới đọc máy; từ chưa hỏi tới:', ' '.join(w['h'] for w in tu.values() if w['h'] not in chu))
print('câu cũ bị rơi:', [x['q']['zh'] for x in cu if x['q']['zh'] not in {y['q']['zh'] for y in Q}])
for q in Q:
    for s in (q['q'], q['a']): assert os.path.exists(K.M + s['au']) if s['au'][:2] != '1:' else 1, s
    if B and not any(k in q['a']['zh'] for k in q['keys'].split('|')): print('ý không có trong mẫu:', q['a']['zh'], q['keys'])
D['khaungu'] = Q; D['khauchu'] = CH; json.dump(D, open(K.D2 + tep, 'w'), ensure_ascii=False, indent=1)
dung = {os.path.basename(s['au']) for q in Q for s in (q['q'], q['a'])}
for f in os.listdir(K.M + 'kn/sk'):
    if f not in dung: os.remove(K.M + 'kn/sk/' + f)
json.dump({K.M + k: v for k, v in K.TTS.items()}, open(f'/tmp/ch/tts{B}.json', 'w'), ensure_ascii=False)
