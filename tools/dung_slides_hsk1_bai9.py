"""HSK 1 · Bài 9 · 我明天上午在学校学习 — Giảng Đường (khung tools/hsk1_khung.py). Theo sách tr.061–068 (PDF 77–84) + ảnh PPT NXB.
Chạy: python3 tools/chuan_bi_hsk1_bai9.py && python3 tools/dung_slides_hsk1_bai9.py"""
import os
os.environ['YY_KEY'] = '9'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk1_khung.py')).read())
REVIEW_TITLE = 'Ôn tập · 复习 Bài 7–8'
V = {
 '前边': ('qiánbian', 'dt.', 'phía trước', 'qianbian', [('月', 'Bộ nguyệt (前)'), ('辶', 'Bộ sước: bước đi (边)')], [], ['学校在前边。', '医院前边有一个超市。'], 'h-qianbian.webp'),
 '边': ('biān', 'htố./dt.', 'phía, bên', 'bian', [('辶', 'Bộ sước: bước đi'), ('力', 'Bộ lực: sức')], [], ['书店在那边。', '老师在前边。'], 'h-bian.webp'),
 '家': ('jiā', 'lượng.', 'cái, chiếc (cửa hàng, công ty…)', 'jia', [('宀', 'Bộ miên: mái nhà'), ('豕', 'Bộ thỉ: con lợn')], [], ['前边有一家书店。', '我在一家医院工作。'], 'h-jia.webp'),
 '那个': ('nàge', 'đt.', 'đó, cái đó', 'nage', [('阝', 'Bộ ấp: vùng đất (那)'), ('人', 'Bộ nhân: người (个)')], [], ['那个人是谁？', '我想去那个书店。'], 'h-nage.webp'),
 '外边': ('wàibian', 'dt.', 'phía ngoài, bên ngoài', 'waibian', [('夕', 'Bộ tịch: chiều tối (外)'), ('辶', 'Bộ sước: bước đi (边)')], [], ['他在外边。', '外边有很多人。'], 'h-waibian.webp'),
 '椅子': ('yǐzi', 'dt.', 'ghế', 'yizi', [('木', 'Bộ mộc: gỗ (椅)'), ('子', 'Bộ tử: con')], [], ['这是我的椅子。', '房间里有两个椅子。'], 'h-yizi.webp'),
 '上': ('shang / shàng', 'dt.', 'trên (sau danh từ)', 'shang', [('卜', 'Bộ bốc'), ('一', 'Bộ nhất')], [], ['小猫在椅子上。', '你的手机在桌子上。'], 'h-shang.webp'),
 '本': ('běn', 'lượng.', 'quyển, cuốn', 'ben', [('木', 'Bộ mộc: cây'), ('一', 'Bộ nhất')], [], ['我有两本。', '你有几本？'], 'h-ben.webp'),
 '书': ('shū', 'dt.', 'sách', 'shu', [('乛', 'nét gập'), ('丨', 'nét sổ')], [], ['桌子上有一本书。', '这本中文书是我的。'], 'h-shu.webp'),
 '那': ('nà', 'đt.', 'kia, đó', 'na', [('阝', 'Bộ ấp: vùng đất'), ('二', 'hai nét ngang')], [], ['那是谁？', '那是我的中文书。'], 'h-na.webp'),
 '第': ('dì', 'ttố.', 'thứ (số thứ tự)', 'di', [('⺮', 'Bộ trúc: tre'), ('弓', 'Bộ cung: cây cung')], [], ['你是第几个？', '这是我的第一本中文书。'], 'h-di.webp'),
 '学习': ('xuéxí', 'đgt.', 'học, học tập', 'xuexi', [('子', 'Bộ tử: con (学)'), ('冫', 'hai nét trong (习)')], [], ['我在家学习。', '他今天在学校学习中文。'], 'h-xuexi.webp'),
 '做': ('zuò', 'đgt.', 'làm', 'zuo', [('亻', 'Bộ nhân đứng: người'), ('故', 'gù (phần phải)')], [], ['明天你做什么？', '你在外边做什么呢？'], 'h-zuo.webp'),
 '白天': ('báitiān', 'dt.', 'ban ngày', 'baitian', [('白', 'Bộ bạch: trắng'), ('大', 'Bộ đại: to (天)')], [], ['我白天在学校学习。', '爸爸白天不在家。'], 'h-baitian.webp'),
 '读书': ('dú shū', 'đgt.', 'đọc sách, xem sách', 'dushu', [('讠', 'Bộ ngôn: lời nói (读)'), ('乛', 'nét gập (书)')], [], ['我喜欢读书。', '姐姐在家里读书呢。'], 'h-dushu.webp'),
 '和': ('hé', 'giới.', 'với, cùng', 'he', [('禾', 'Bộ hòa: cây lúa'), ('口', 'Bộ khẩu: miệng')], [], ['我和同学去书店。', '你和谁去看电影？'], 'h-he.webp'),
 '朋友': ('péngyou', 'dt.', 'bạn, bạn bè', 'pengyou', [('月', 'Bộ nguyệt (朋)'), ('又', 'Bộ hựu: lại (友)')], [], ['他是我的好朋友。', '我和朋友去吃晚饭。'], 'h-pengyou.webp'),
 '唱': ('chàng', 'đgt.', 'hát', 'chang', [('口', 'Bộ khẩu: miệng'), ('昌', 'chāng (gợi âm)')], [], ['你会唱吗？', '姐姐很喜欢唱。'], 'h-chang.webp'),
 '歌': ('gē', 'dt.', 'bài hát', 'ge', [('欠', 'Bộ khiếm: há miệng'), ('口', 'Bộ khẩu: miệng')], [], ['我会唱中文歌。', '他和朋友们去唱歌。'], 'h-ge.webp'),
 '好听': ('hǎotīng', 'tt.', 'hay, nghe hay', 'haoting', [('女', 'Bộ nữ: phụ nữ (好)'), ('口', 'Bộ khẩu: miệng (听)')], [], ['你唱歌很好听。', '那个歌真好听！'], 'h-haoting.webp'),
 '电视': ('diànshì', 'dt.', 'ti vi, vô tuyến', 'dianshi', [('田', 'Bộ điền: ruộng (电)'), ('见', 'Bộ kiến: thấy (视)')], [], ['妈妈在家看电视。', '我白天不看电视。'], 'h-dianshi.webp'),
 '狗': ('gǒu', 'dt.', 'chó', 'gou', [('犭', 'Bộ khuyển: thú'), ('句', 'jù (phần phải)')], [], ['外边有一只小狗。', '我家的狗很大。'], 'h-gou.webp'),
 '玩': ('wán', 'đgt.', 'chơi', 'wan', [('王', 'Bộ ngọc: ngọc'), ('元', 'yuán (gợi âm)')], [], ['孩子们在外边玩。', '我和小狗玩。'], 'h-wan.webp'),
}
SACH1 = ['前边', '边', '家', '那个', '外边']; SACH2 = ['椅子', '上', '本', '书', '那', '第', '学习']; SACH3 = ['做', '白天', '读书', '和', '朋友', '唱', '歌', '好听', '电视', '狗', '玩']
for h in V: V_MEAN[h] = V[h][2]
kiem_vd(SACH1 + SACH2 + SACH3, ['唱歌'])
K1 = [lo('李文', '学校前边有一家电影院。', 'Phía trước trường học có một rạp chiếu phim.', 'k1-1'), lo('白家月', ['对。我们晚上去那个', '电影院看电影吧。'], ['Đúng vậy. Tối chúng mình', 'đến đó xem phim nhé.'], 'k1-2'),
      lo('李文', ['好！我们七点在电影院', '外边见，好吗？'], ['Được, chúng mình gặp nhau lúc 7 giờ ở', 'bên ngoài rạp chiếu phim, được không?'], 'k1-3'), lo('白家月', '好的，晚上七点见！', 'Ừ, tối 7 giờ gặp nhau nhé.', 'k1-4')]
K2 = [lo('白家月', ['椅子上有一本中文书，', '那是谁的书？'], ['Có một quyển sách tiếng Trung ở trên ghế.', 'Đó là sách của ai vậy?'], 'k2-1'), lo('陈天中', ['是我的书，谢谢。', '这是我的第二本中文书。'], ['Là sách của mình, cảm ơn bạn.', 'Đây là quyển sách tiếng Trung thứ hai của mình.'], 'k2-2'),
      lo('白家月', ['不客气。', '你明天上午在哪儿？'], ['Đừng khách sáo nhé.', 'Sáng mai bạn ở đâu?'], 'k2-3'), lo('陈天中', '我明天上午在学校学习。', 'Sáng mai mình học ở trường.', 'k2-4')]
K3 = [lo('王一雪', '明天星期六，你做什么？', 'Mai là thứ Bảy rồi, em định làm gì?', 'k3-1'), lo('杨同乐', ['我白天在家里读书，晚上', '和朋友们去外边唱歌。'], ['Ban ngày em sẽ ở nhà đọc sách,', 'buổi tối sẽ ra ngoài hát cùng bạn bè.'], 'k3-2'),
      lo('王一雪', '你唱歌很好听。', 'Em hát rất hay.', 'k3-3'), lo('杨同乐', ['谢谢！', '您星期六做什么？'], ['Cảm ơn chị!', 'Thứ Bảy chị làm gì?'], 'k3-4'),
      lo('王一雪', ['我在家里做饭、看电视，', '和孩子们、小狗玩。'], ['Chị ở nhà nấu ăn, xem ti vi,', 'chơi với các con và con chó nhỏ.'], 'k3-5'), lo('杨同乐', '我也有一只小狗。', 'Em cũng có một con chó nhỏ đấy.', 'k3-6')]
BK1 = ('在校园里', 'Lý Văn và Bạch Gia Nguyệt trò chuyện trong khuôn viên trường.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在教室里', 'Tan học, Bạch Gia Nguyệt trò chuyện với Trần Thiên Trung.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在办公室里', 'Vương Nhất Tuyết và Dương Đồng Lạc nói chuyện cuối tuần.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
TEN = ('我明天上午在学校学习', 'Wǒ míngtiān shàngwǔ zài xuéxiào xuéxí', 'Sáng mai mình học ở trường')
out = [cover_hsk1('第九课', TEN[0], 'Bài 9 · ' + TEN[2]), banner(B1, 9, *TEN, M + 'nhom-bia.webp')]
fit_titles(*out)
out.append(objectives(TEN[0], TEN[2], TEN[1], [('学校前边有一家电影院。', 'Câu tồn hiện (1): “有 / 是”'), ('我明天上午在学校学习。', 'Thời gian đứng trước nơi chốn'), ('这是我的第二本书。', '“第” chỉ số thứ tự'), ('星期六你做什么？', 'Nói về hoạt động cuối tuần')]))
V_MEAN.update({'学校': 'trường học', '桌子': 'cái bàn', '医生': 'bác sĩ', '漂亮': 'xinh đẹp', '电影院': 'rạp chiếu phim'})
out.append(noi5('Ôn tập · 复习 · Nối từ (Bài 7–8)', ['学校', '桌子', '医生', '漂亮', '电影院'], 91))
out.append(review_qa('你在哪儿吃午饭？', '我在……吃午饭。', ('hong', 'yaoyao')))
out.append(review_qa('明天早上八点你能到学校吗？', '能，……。/ 不能，我……。', ('mac', 'yaoyao')))
out.append(guess([('小狗', 'xiǎo gǒu'), ('电视', 'diànshì'), ('学习', 'xuéxí'), ('玩', 'wán'), ('椅子', 'yǐzi'), ('书', 'shū')],
                 [(3, M + 'ws-1.webp'), (2, M + 'ws-2.webp'), (0, M + 'ws-3.webp'), (1, M + 'ws-4.webp'), (5, M + 'ws-5.webp'), (4, M + 'ws-6.webp')]))
sau1 = {
 '边': [mr_slide('Mở rộng · ……边', 'h-bian.webp', [('前边 · 后边', 'qiánbian · hòubian', 'trước · sau', '医院在学校后边。'), ('里边 · 外边', 'lǐbian · wàibian', 'trong · ngoài', '小猫在里边。'), ('这边 · 那边', 'zhèbiān · nàbiān', 'bên này · bên kia', '超市在那边。')], note='前 / 后 / 里 / 外 / 上 / 下 + 边')],
 '家': [mr_slide('Mở rộng · 一家……', 'h-jia.webp', [('一家电影院', 'yì jiā diànyǐngyuàn', 'một rạp chiếu phim', '那边有一家电影院。'), ('一家医院', 'yì jiā yīyuàn', 'một bệnh viện', '他在一家医院工作。'), ('那家书店', 'nà jiā shūdiàn', 'hiệu sách kia', '那家书店很大。')], note='số từ / 这 / 那 + 家 + cửa hàng, cơ quan')],
 '那个': [mr_slide('Mở rộng · 这个 · 那个', 'h-nage.webp', [('这个', 'zhège', 'cái này', '这个包子很好吃。'), ('那个', 'nàge / nèige', 'cái kia', '那个医生是我爸爸。')], note='这个 ⟷ 那个')],
}
gr1 = [np_('Câu tồn hiện (1)', [('学校前边有一家电影院。', ['有'], 'Trước trường có một rạp chiếu phim.'), ('电影院前边是一家超市。', ['是'], 'Trước rạp chiếu phim là một siêu thị.'), ('电影院前边不是超市。', ['不是'], 'Trước rạp chiếu phim không phải siêu thị.'), ('桌子上没有小猫。', ['没有'], 'Trên bàn không có mèo.')]),
       boxes('Ngữ pháp · 存现句 (1)', 'Nói ở nơi nào đó CÓ / LÀ người hoặc vật gì.', [{'h': '有', 'f': 'Nơi chốn + 有 + (số lượng) + N', 'm': 'ở … có …', 'ex': ['桌子上有一只猫。', '学校里有书店。'], 'hl': ['有']}, {'h': '是', 'f': 'Nơi chốn + 是 + N', 'm': 'ở … là …', 'ex': ['学校前边是电影院。', '医院外边是超市。'], 'hl': ['是']},
                                                                      {'h': 'Phủ định', 'f': 'Nơi chốn + 没有 / 不是 + N', 'm': 'không thêm số lượng', 'ex': ['桌子上没有书。', '前边不是超市。'], 'hl': ['没有', '不是']}], '✓ 桌子上没有书。　✗ 桌子上没有一本书。'),
       np_('Thời gian + nơi chốn', [('我们七点在电影院外边见。', ['七点', '在电影院外边'], 'Chúng mình gặp nhau lúc 7 giờ ở ngoài rạp chiếu phim.'), ('安妮下午在家里学中文。', ['下午', '在家里'], 'Buổi chiều Annie học tiếng Trung ở nhà. (学 xué: học)'), ('陈天中明天中午在学校吃午饭。', ['明天中午', '在学校'], 'Trưa mai Trần Thiên Trung ăn trưa ở trường.')]),
       boxes('Ngữ pháp · Trật tự thời gian – nơi chốn', 'Từ chỉ thời gian đứng TRƯỚC từ chỉ nơi chốn, cả hai đứng trước động từ.', [{'h': 'Trật tự', 'f': 'S + thời gian + 在 + nơi chốn + V', 'm': 'ai – khi nào – ở đâu – làm gì', 'ex': ['我晚上在家吃饭。', '他下午在学校上课。'], 'hl': ['晚上', '下午', '在']},
                                                       {'h': 'Đưa lên đầu', 'f': 'Thời gian + S + 在 + nơi chốn + V', 'm': 'nhấn mạnh thời gian', 'ex': ['晚上我在家吃饭。', '明天我在学校上课。'], 'hl': ['晚上', '明天', '在']}], '✓ 我今天在学校上课。　✗ 我在学校今天上课。'),
       fill_multi('Ngữ pháp · 完成对话', '完成对话', 'Hoàn thành hội thoại (bấm để xem gợi ý).', [], [['A：你们今天下午两点', '在哪儿', '上课？　B：在学校。'], ['A：你们', '现在', '在超市买什么呢？　B：买菜呢。']], grammar=True)]
out += bai_khoa(1, BK1, K1, (), SACH1, sau1, SACH1, cuoi=gr1, hoi=[('电影院在哪儿？', '电影院在学校前边。'), ('李文和白家月几点见？', '晚上七点见。')])
sau2 = {
 '上': [mr_slide('Mở rộng · N + 上', 'h-shang.webp', [('椅子上', 'yǐzi shang', 'trên ghế', '小猫在椅子上。'), ('桌子上', 'zhuōzi shang', 'trên bàn', '桌子上有很多东西。'), ('手机上', 'shǒujī shang', 'trên điện thoại', '我在手机上看电影。')], note='N + 上 (shang, thanh nhẹ)')],
 '书': [mr_slide('Mở rộng · Số từ + 本 + 书', 'h-shu.webp', [('一本书', 'yì běn shū', 'một quyển sách', '椅子上有一本书。'), ('这本书', 'zhè běn shū', 'quyển sách này', '这本书很好看。'), ('中文书', 'Zhōngwén shū', 'sách tiếng Trung', '我有三本中文书。')], note='số từ / 这 / 那 + 本 + 书')],
 '那': [mr_slide('Mở rộng · 这 ⟷ 那', 'h-na.webp', [('这是……', 'zhè shì', 'đây là…', '这是我的椅子。'), ('那是……', 'nà shì', 'kia là…', '那是谁的书？')], note='这 (gần) ⟷ 那 (xa)')],
 '第': [np_('“第” chỉ số thứ tự', [('你是第一个。', ['第一个'], 'Bạn là người thứ nhất.'), ('这是我的第二本中文书。', ['第二本'], 'Đây là quyển sách tiếng Trung thứ hai của mình.'), ('第一个学生是李文。', ['第一个'], 'Học sinh thứ nhất là Lý Văn.')]),
        boxes('Ngữ pháp · 表示序数的“第”', '“第” đứng trước số từ, chỉ số thứ tự.', [{'h': '第 + số', 'f': '第 + số từ', 'm': 'thứ nhất, thứ hai…', 'ex': ['第一、第二', '第三、第四'], 'hl': ['第']}, {'h': '第 + số + lượng', 'f': '第 + số từ + lượng từ + (N)', 'm': 'người thứ nhất, quyển thứ nhất…', 'ex': ['第一个学生', '第一本书'], 'hl': ['第一个', '第一本']}], 'Số thứ tự dùng 二: 第二本　·　Số lượng dùng 两: 两本')],
 '学习': [mr_slide('Mở rộng · 学习', 'h-xuexi.webp', [('学习中文', 'xuéxí Zhōngwén', 'học tiếng Trung', '我在学校学习中文。'), ('在家学习', 'zài jiā xuéxí', 'học ở nhà', '今天晚上我在家学习。')], note='学习 + môn học　·　在 + nơi chốn + 学习')],
}
out += bai_khoa(2, BK2, K2, (2,), SACH2, sau2, ['椅子', '书', '那', '第', '学习'], chon=[('椅子上有___。', ['一本书', '一只猫', '一个手机'], 0), ('这是陈天中的___中文书。', ['第一本', '第二本', '第三本'], 1)],
                hoi=[('椅子上的书是谁的？', '是陈天中的。'), ('陈天中明天上午在哪儿学习？', '他明天上午在学校学习。')])
sau3 = {
 '白天': [mr_slide('Mở rộng · 白天 ⟷ 晚上', 'h-baitian.webp', [('白天', 'báitiān', 'ban ngày', '白天我在学校学习。'), ('晚上', 'wǎnshang', 'buổi tối', '晚上我在家看书。')], note='白天 ⟷ 晚上')],
 '和': [mr_slide('Mở rộng · 和 (hai nghĩa)', 'h-he.webp', [('A 和 B', 'hé', 'và (Bài 4)', '我家有爸爸、妈妈和我。'), ('和 + ai + V', 'hé', 'cùng với ai làm gì', '我和朋友去看电影。')], note='S + 和 + ai + (在 + nơi chốn) + V')],
 '朋友': [mr_slide('Mở rộng · 朋友', 'h-pengyou.webp', [('好朋友', 'hǎo péngyou', 'bạn thân', '安妮是我的好朋友。'), ('朋友们', 'péngyoumen', 'các bạn', '我和朋友们去吃饭。'), ('女朋友', 'nǚpéngyou', 'bạn gái', '这是他女朋友。')], note='朋友 + 们')],
 '歌': [mr_slide('Mở rộng · 唱歌', 'h-chang.webp', [('唱歌', 'chàng gē', 'hát', '姐姐很喜欢唱歌。'), ('唱中文歌', 'chàng Zhōngwén gē', 'hát tiếng Trung', '你会唱中文歌吗？')], note='唱 + 歌')],
 '好听': [mr_slide('Mở rộng · 好 + V', 'h-haoting.webp', [('好听', 'hǎotīng', 'hay (nghe)', '你唱歌真好听！'), ('好看', 'hǎokàn', 'đẹp, hay (xem)', '这个电影很好看。'), ('好吃', 'hǎochī', 'ngon', '妈妈做的饺子很好吃。')], note='好 + 听 / 看 / 吃')],
 '玩': [mr_slide('Mở rộng · 玩', 'h-wan.webp', [('去玩', 'qù wán', 'đi chơi', '星期天你去哪儿玩？'), ('和……玩', 'hé… wán', 'chơi với…', '妹妹和小狗玩。')], note='和 + ai + 玩　·　khẩu ngữ: 玩儿 wánr')],
}
out += bai_khoa(3, BK3, K3, (3,), SACH3, sau3, ['白天', '朋友', '好听', '电视', '玩'], chon=[('杨同乐唱歌___。', ['不太好', '不好听', '很好听'], 2), ('王一雪家有一只___。', ['小猫', '小狗', '大狗'], 1)],
                hoi=[('杨同乐星期六做什么？', '他白天在家里读书，晚上和朋友们去唱歌。'), ('王一雪星期六做什么？', '她在家里做饭、看电视，和孩子们、小狗玩。')])
TH = 'Bài tập tổng hợp · 综合练习'
out.append(fill_multi(TH, '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['是', '好听', '在学校', '今天上午', '椅子'],
                      [['', '椅子', '上有一只小猫，房间外', '是', '一只小狗。'], ['她', '今天上午', '在家里学习。'], ['王一雪：你唱歌很', '好听', '。　杨同乐：谢谢！'], ['陈天中：你下午去哪儿？　安妮：我下午还', '在学校', '上课。']]))
out.append(pic_fill_ngang(TH, '看图说话', 'Dùng từ và điểm ngữ pháp của bài, miêu tả các tranh (bấm để xem gợi ý).', [('mt-1.webp', '桌子上', '有一本书', '。'), ('mt-2.webp', '孩子们', '白天', '在家里', '玩', '。'), ('mt-3.webp', '', '第', '一只小狗是我的，', '|', '', '第', '二只小狗是她的。'), ('mt-4.webp', '学校外边是一家小店，', '|', '', '他在店里买东西', '。')]))
LN = ('Luyện tập bài khóa', 'Luyện nói theo cặp')
out.append(pair_slide(*LN, 'Hai người một nhóm, hội thoại theo tình huống thực tế:', 'Hẹn đi xem phim: giờ nào, gặp ở đâu', '我们七点在电影院外边见，好吗？', 'Chúng mình gặp nhau lúc 7 giờ ở ngoài rạp chiếu phim, được không?'))
out.append(pair_slide(*LN, 'Hai người một nhóm, hỏi đáp về đồ vật trong lớp:', 'Nơi chốn + 有 / 是', '桌子上有什么？——桌子上有两本书。', 'Trên bàn có gì? — Trên bàn có hai quyển sách.'))
out.append(pair_slide('Luyện nói · 课堂活动', 'Đóng vai · 角色扮演', 'A: Bạch Gia Nguyệt · B: Trần Thiên Trung', 'Hội thoại dựa theo ba bài khóa của bài:', '星期六你做什么？——我在家学习。', 'Thứ Bảy bạn làm gì? — Mình học ở nhà.'))
DOAN = [('大家好！我叫阮文安。今天是星期五，明天星期六，我不上课。', 'Chào mọi người! Mình tên là Nguyễn Văn An. Hôm nay là thứ Sáu, mai thứ Bảy mình không phải đi học.'),
        ('明天上午我在家里学习中文。我的桌子上有很多中文书，第一本是老师的，第二本是我的。下午我和妈妈去超市买东西，晚上我们在家做饭。', 'Sáng mai mình học tiếng Trung ở nhà. Trên bàn mình có rất nhiều sách tiếng Trung, quyển thứ nhất là của cô giáo, quyển thứ hai là của mình. Buổi chiều mình đi siêu thị mua đồ với mẹ, buổi tối cả nhà nấu ăn ở nhà.'),
        ('星期天我和朋友们去玩。我们学校前边有一家电影院，上午十点我们在电影院外边见。电影院后边是一家饭店，那家饭店的面条儿非常好吃，我们中午在那边吃饭。', 'Chủ nhật mình đi chơi với các bạn. Trước trường mình có một rạp chiếu phim, 10 giờ sáng chúng mình gặp nhau ở ngoài rạp. Sau rạp là một nhà hàng, mì ở nhà hàng đó cực kỳ ngon, buổi trưa chúng mình ăn ở đó.'),
        ('下午我们去唱歌，我的朋友唱歌真好听！晚上我在家看电视，和我的小狗玩。你们星期天做什么？', 'Buổi chiều chúng mình đi hát, bạn mình hát hay thật! Buổi tối mình ở nhà xem ti vi, chơi với con chó nhỏ của mình. Chủ nhật các bạn làm gì?')]
kiem_noi([z for z, _ in DOAN], ('阮文安', '中午'))
out += bai_noi('我的星期六和星期天 · Cuối tuần của mình', 'Nói về cuối tuần của em trong khoảng 1 phút.', DOAN)
GR = 'Ngữ pháp · 语法 · '
out.append(fill_multi(GR + '有 · 是 · 第 · 和', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['有', '是', '第', '和'], [['桌子上', '有', '两本书。'], ['书店前边不', '是', '医院。'], ['这是我的', '第', '一个中国朋友。'], ['我晚上', '和', '同学去看电影。']], grammar=True))
out.append(order_slide(GR + '连词成句', [(['有', '学校', '前边', '一家', '书店'], '学校前边有一家书店。'), (['学习', '在家', '我', '上午'], '我上午在家学习。'), (['和', '我', '唱歌', '去', '朋友们'], '我和朋友们去唱歌。'), (['中文书', '第一本', '我的', '这是'], '这是我的第一本中文书。')]))
out.append(bo_thu([('椅', '木 + 奇', '→ yǐ'), ('桌', '卜 + 日 + 木', '→ zhuō'), ('边', '辶 + 力', '→ biān'), ('还', '辶 + 不', '→ hái')], '木  辶', 'mùzìpáng · zǒuzhīpáng', 'Các chữ có 木 / 辶 liên quan đến gì?', '木: cây, gỗ (椅, 桌, 校) · 辶: đi lại (边, 还, 这)'))
out.append(tap_viet([('书', 'shū', '一本书', '桌子上有一本书。'), ('边', 'biān', '外边', '他在外边。'), ('做', 'zuò', '做什么', '你明天做什么？'), ('和', 'hé', '我和你', '我和朋友去玩。')]))
out.append(grid_slide('Từ vựng mở rộng · 爱好 · Sở thích', [('跑步', 'pǎo bù', 'chạy bộ'), ('游泳', 'yóu yǒng', 'bơi'), ('跳舞', 'tiào wǔ', 'nhảy múa'), ('上网', 'shàng wǎng', 'lên mạng'), ('旅游', 'lǚyóu', 'du lịch'), ('聊天', 'liáo tiān', 'trò chuyện, chat')], 3, note='我喜欢 + …… · 我不喜欢 + ……'))
out.append(grid_slide('Từ vựng mở rộng · 学校 · Ở trường', [('教室', 'jiàoshì', 'phòng học'), ('黑板', 'hēibǎn', 'bảng đen'), ('书包', 'shūbāo', 'cặp sách'), ('本子', 'běnzi', 'quyển vở'), ('笔', 'bǐ', 'cây bút'), ('作业', 'zuòyè', 'bài tập về nhà')], 3, note='教室里有…… · 桌子上有……'))
out += ket([SACH1, SACH2, SACH3], [], [('Nơi chốn + 有 / 是 + N', '学校前边有一家电影院。'), ('S + thời gian + 在 + nơi chốn + V', '我明天上午在学校学习。'), ('第 + số từ + lượng từ + N', '这是我的第二本中文书。')],
           ('Quay video nói về cuối tuần của em: khi nào, ở đâu, làm gì, với ai', 'Viết 5 câu tả phòng học bằng 有 / 是'), 10)
xong(out)
