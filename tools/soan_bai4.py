"""HSK 1 · Bài 4: soạn content/hsk-1/4.json (từ vựng có âm, Cẩm Nang, Lôi Đài, BTVN tự luận theo phiếu của cô) và thêm vào index.json.
Chạy: python3 tools/soan_bai4.py"""
import json, os
CB = 'content/hsk-1/'; M = 'media/4/'
W = [('刘明', 'Liú Míng', 'Lưu Minh (tên riêng)', 'liuming', '刘明，你好！'), ('杨同乐', 'Yáng Tónglè', 'Dương Đồng Lạc (tên riêng)', 'yangtongle', '杨同乐没有哥哥。'),
     ('有', 'yǒu', 'có', 'you', '她有二十个学生。'), ('多少', 'duōshao', 'bao nhiêu', 'duoshao', '她有多少个学生？'), ('个', 'gè', 'cái, chiếc, người (lượng từ)', 'ge', '我有两个哥哥。'),
     ('哥哥', 'gēge', 'anh trai', 'gege', '他是我哥哥。'), ('呢', 'ne', '…thì sao? (hỏi lại)', 'ne', '我是中国人，你呢？'), ('没有', 'méiyǒu', 'không có', 'meiyou', '我没有哥哥。'),
     ('家', 'jiā', 'nhà, gia đình', 'jia', '我家有四口人。'), ('几', 'jǐ', 'mấy', 'ji', '你家有几口人？'), ('口', 'kǒu', 'khẩu (lượng từ chỉ người trong nhà)', 'kou', '他家有五口人。'),
     ('爸爸', 'bàba', 'bố', 'baba', '这是我爸爸。'), ('妈妈', 'māma', 'mẹ', 'mama', '我妈妈很忙。'), ('妹妹', 'mèimei', 'em gái', 'meimei', '我有一个妹妹。'),
     ('和', 'hé', 'và', 'he', '我和她是同学。'), ('儿子', 'érzi', 'con trai', 'erzi', '这是您儿子吗？'), ('孩子', 'háizi', 'con, đứa trẻ', 'haizi', '我有两个孩子。'),
     ('女儿', "nǚ'ér", 'con gái', 'nver', '她有一个女儿。'), ('岁', 'suì', 'tuổi', 'sui', '他今年五岁。'), ('他', 'tā', 'anh ấy, ông ấy, cậu ấy', 'ta', '他是我同学。'),
     ('今年', 'jīnnián', 'năm nay', 'jinnian', '我今年二十岁。'), ('多', 'duō', 'bao (nhiêu) — dùng trong 多大', 'duo', '您女儿多大？'), ('大', 'dà', '(tuổi) lớn', 'da', '你今年多大？')]
vocab = [{'h': h, 'p': p, 'm': m, 'a': M + f'w-{a}.mp3'} for h, p, m, a, _ in W]
cam = {'vocab': [[h, p, m, ex] for h, p, m, _, ex in W],
       'gram': [
           {'t': 'Câu chữ “有”: A 有 B · phủ định A 没(有) B', 'ex': [['我有两个哥哥。', 'Tôi có hai anh trai.'], ['我没有哥哥。', 'Tôi không có anh trai.']],
            'q': '“Tôi không có em gái” nói thế nào?', 'a': '我没有妹妹。 Phủ định của 有 là 没/没有, không dùng 不有.'},
           {'t': 'Số đếm 0 – 9999', 'ex': [['二十八', '28 (二十 + 八)'], ['一百零五', '105 (số 0 ở giữa đọc 零)'], ['一千五百二十八', '1528']],
            'q': '72 viết bằng chữ Hán thế nào?', 'a': '七十二 (七 × 十 + 二).'},
           {'t': '二 và 两', 'ex': [['十二 · 二十二', 'đếm số, số thứ tự dùng 二'], ['两个人 · 两口人', 'trước lượng từ dùng 两']],
            'q': '“hai anh trai” nói 二个哥哥 hay 两个哥哥?', 'a': '两个哥哥 — trước lượng từ dùng 两.'},
           {'t': 'Trợ từ ngữ khí “呢”: A……，B呢？', 'ex': [['我有两个哥哥，你呢？', 'Tôi có hai anh trai, còn bạn?'], ['我是中国人，你呢？', 'Tôi là người Trung Quốc, còn bạn?']],
            'q': 'Hỏi lại “còn bạn thì sao?” nói thế nào?', 'a': '你呢？ — dùng sau khi đã nói về mình.'},
           {'t': 'Số + lượng từ + danh từ', 'ex': [['四口人', 'bốn người (trong nhà)'], ['两个学生', 'hai học sinh'], ['一个女儿', 'một con gái']],
            'q': 'Hỏi “nhà bạn có mấy người” dùng lượng từ gì?', 'a': '口: 你家有几口人？'},
           {'t': 'Hỏi tuổi: 几岁 và 多大', 'ex': [['您儿子几岁？', 'Con trai chị mấy tuổi? (trẻ dưới 10 tuổi)'], ['您女儿多大？', 'Con gái chị bao nhiêu tuổi? (từ 10 tuổi trở lên)']],
            'q': 'Hỏi tuổi bạn cùng lớp dùng 几岁 hay 多大?', 'a': '你今年多大？ — người từ 10 tuổi trở lên dùng 多大. Trả lời: 我今年二十岁。'}],
       'keys': ['Hai thanh 3 đi liền: thanh 3 thứ nhất đọc thành thanh 2: 你好 nǐ hǎo → ní hǎo, 可以 kěyǐ → kéyǐ.',
                'Thanh nhẹ đọc nhẹ và ngắn, không ghi dấu: 哥哥 gēge, 妈妈 māma, 孩子 háizi.',
                'Cùng chữ, có hay không có thanh nhẹ thì nghĩa khác nhau: 东西 dōngxī (đông và tây) · dōngxi (đồ vật).',
                'Hỏi số lượng: dưới 10 hay dùng 几 + lượng từ (几口人), số lớn dùng 多少 (多少个学生).']}
I = lambda f: 'content/hsk-1/' + M + f
# Lôi Đài: 复习 (ôn Bài 3 我是中国人, từ vựng + nghĩa theo bảng 生词 của sách tr.011–014, âm cắt từ 3-2/3-4/3-6 — Bài 3 chưa lên web nên soạn sẵn ở loiDai.onTap) + 新课 (Bài 4)
W3 = [('人', 'rén', 'người', 'ren'), ('的', 'de', 'của (dùng sau định ngữ)', 'de'), ('这', 'zhè', 'này, đây', 'zhe'), ('谁', 'shéi', 'ai', 'shei'),
      ('女朋友', 'nǚpéngyou', 'bạn gái, người yêu', 'nvpengyou'), ('哪', 'nǎ', 'nào', 'na'), ('国', 'guó', 'quốc gia, đất nước', 'guo'),
      ('她', 'tā', 'cô ấy, chị ấy, bạn ấy', 'ta'), ('喂', 'wèi', 'a lô', 'wei'), ('姐姐', 'jiějie', 'chị gái', 'jiejie'), ('工作', 'gōngzuò', 'công việc', 'gongzuo'),
      ('还', 'hái', 'vẫn', 'hai'), ('忙', 'máng', 'bận, bận rộn', 'mang'), ('吗', 'ma', '… phải không? (cuối câu hỏi)', 'ma'), ('对', 'duì', 'đúng', 'dui'),
      ('太', 'tài', 'quá, lắm', 'tai'), ('我们', 'wǒmen', 'chúng tôi, chúng ta', 'women'), ('想', 'xiǎng', 'nhớ', 'xiang'),
      ('中国', 'Zhōngguó', 'Trung Quốc', 'zhongguo'), ('法国', 'Fǎguó', 'Pháp', 'faguo'), ('中文', 'Zhōngwén', 'tiếng Trung Quốc', 'zhongwen'), ('泰国', 'Tàiguó', 'Thái Lan', 'taiguo')]
on_tap = {
    'words': [{'h': h, 'p': p, 'm': m, 'a': M + f'o3-{a}.mp3'} for h, p, m, a in W3],
    'kantu': [{'img': I('cac-nuoc.webp'), 'opts': ['人', '国', '这', '哪'], 'ans': 1, 'fb': '国  guó · quốc gia, đất nước'},
              {'img': I('nv-yaoyao.webp'), 'opts': ['她', '的', '人', '想'], 'ans': 2, 'fb': '人  rén · người'},
              {'m': 'ai', 'opts': ['哪', '这', '她', '谁'], 'ans': 3, 'fb': '谁  shéi · ai'},
              {'m': 'nào (哪国人: người nước nào)', 'opts': ['哪', '吗', '谁', '国'], 'ans': 0, 'fb': '哪  nǎ · nào'},
              {'m': 'cô ấy, chị ấy, bạn ấy', 'opts': ['他', '你', '她', '我'], 'ans': 2, 'fb': '她  tā · cô ấy, chị ấy'},
              {'m': 'chị gái', 'opts': ['姐姐', '妈妈', '女朋友', '老师'], 'ans': 0, 'fb': '姐姐  jiějie · chị gái'},
              {'m': 'bạn gái, người yêu', 'opts': ['同学', '姐姐', '女朋友', '老师'], 'ans': 2, 'fb': '女朋友  nǚpéngyou · bạn gái'},
              {'m': 'công việc', 'opts': ['中文', '工作', '老师', '同学'], 'ans': 1, 'fb': '工作  gōngzuò · công việc'},
              {'m': 'bận, bận rộn', 'opts': ['想', '太', '对', '忙'], 'ans': 3, 'fb': '忙  máng · bận'},
              {'m': 'nhớ', 'opts': ['还', '想', '的', '喂'], 'ans': 1, 'fb': '想  xiǎng · nhớ'},
              {'m': 'vẫn', 'opts': ['还', '太', '对', '吗'], 'ans': 0, 'fb': '还  hái · vẫn'},
              {'m': 'Thái Lan', 'opts': ['中国', '法国', '泰国', '中文'], 'ans': 2, 'fb': '泰国  Tàiguó · Thái Lan'}],
    'qieshuiguo': [{'prompt': '你是＿＿国人？', 'fruits': [{'t': '谁', 'f': 'cam'}, {'t': '吗', 'f': 'tao'}, {'t': '哪', 'f': 'duahau'}, {'t': '这', 'f': 'chuoi'}], 'ans': 2, 'fb': '你是哪国人？'},
                   {'prompt': '这是＿＿？(Đây là ai?)', 'fruits': [{'t': '谁', 'f': 'dao'}, {'t': '哪', 'f': 'kiwi'}, {'t': '的', 'f': 'cam'}, {'t': '她', 'f': 'tao'}], 'ans': 0, 'fb': '这是谁？'},
                   {'prompt': '白家月＿＿中文老师是中国人。', 'fruits': [{'t': '是', 'f': 'chuoi'}, {'t': '吗', 'f': 'cam'}, {'t': '还', 'f': 'kiwi'}, {'t': '的', 'f': 'duahau'}], 'ans': 3, 'fb': '白家月的中文老师是中国人。'},
                   {'prompt': '你是中国人＿＿？', 'fruits': [{'t': '吗', 'f': 'tao'}, {'t': '哪', 'f': 'dao'}, {'t': '谁', 'f': 'chuoi'}, {'t': '太', 'f': 'cam'}], 'ans': 0, 'fb': '你是中国人吗？'},
                   {'prompt': '我＿＿是法国人。(Tôi không phải người Pháp.)', 'fruits': [{'t': '也', 'f': 'cam'}, {'t': '不', 'f': 'duahau'}, {'t': '很', 'f': 'chuoi'}, {'t': '太', 'f': 'kiwi'}], 'ans': 1, 'fb': '我不是法国人。'},
                   {'prompt': '你工作＿＿忙吗？(vẫn bận à?)', 'fruits': [{'t': '太', 'f': 'kiwi'}, {'t': '想', 'f': 'tao'}, {'t': '还', 'f': 'cam'}, {'t': '对', 'f': 'dao'}], 'ans': 2, 'fb': '你工作还忙吗？'},
                   {'prompt': '我不＿＿忙。(Tôi không bận lắm.)', 'fruits': [{'t': '还', 'f': 'chuoi'}, {'t': '很', 'f': 'cam'}, {'t': '想', 'f': 'tao'}, {'t': '太', 'f': 'duahau'}], 'ans': 3, 'fb': '我不太忙。'},
                   {'prompt': '我们很＿＿你。(nhớ)', 'fruits': [{'t': '想', 'f': 'dao'}, {'t': '忙', 'f': 'kiwi'}, {'t': '对', 'f': 'cam'}, {'t': '喂', 'f': 'tao'}], 'ans': 0, 'fb': '我们很想你。'}],
    'hopqua': [{'q': '你是哪国人？', 'p': 'Nǐ shì nǎ guó rén?', 'a': '我是……人。'}, {'star': 1},
               {'q': '你的中文老师是哪国人？', 'p': 'Nǐ de Zhōngwén lǎoshī shì nǎ guó rén?', 'a': '我的中文老师是……人。'},
               {'q': '你是中国人吗？', 'p': 'Nǐ shì Zhōngguó rén ma?', 'a': '是，我是中国人。/ 不是，我不是中国人。'}, {'star': 2},
               {'q': '你工作忙吗？', 'p': 'Nǐ gōngzuò máng ma?', 'a': '我很忙。/ 我不太忙。'},
               {'q': '“Tôi không phải người Pháp.” nói thế nào?', 'p': '', 'a': '我不是法国人。'},
               {'q': '“Đây là chị gái tôi.” nói thế nào?', 'p': '', 'a': '这是我姐姐。'}, {'star': 3},
               {'q': '“Chúng tôi rất nhớ bạn.” nói thế nào?', 'p': '', 'a': '我们很想你。'}],
    'guoqiao': [{'tiles': ['我的', '老师', '是', '中国人'], 'p': 'Wǒ de lǎoshī shì Zhōngguó rén.', 'vi': 'Cô giáo của tôi là người Trung Quốc.'},
                {'tiles': ['她', '是', '哪国', '人'], 'p': 'Tā shì nǎ guó rén?', 'vi': 'Cô ấy là người nước nào?'},
                {'tiles': ['这是', '我的', '女朋友'], 'p': 'Zhè shì wǒ de nǚpéngyou.', 'vi': 'Đây là bạn gái của tôi.'},
                {'tiles': ['你', '工作', '还', '忙吗'], 'p': 'Nǐ gōngzuò hái máng ma?', 'vi': 'Công việc của em vẫn bận à?'},
                {'tiles': ['我', '不', '太', '忙'], 'p': 'Wǒ bú tài máng.', 'vi': 'Tôi không bận lắm.'},
                {'tiles': ['我们', '很', '想', '你'], 'p': 'Wǒmen hěn xiǎng nǐ.', 'vi': 'Chúng tôi rất nhớ em.'}]}
loi = {
    'onTap': on_tap,
    'kantu': [{'img': I('101eb7f71c.webp'), 'opts': ['爸爸', '妈妈', '哥哥', '妹妹'], 'ans': 0, 'fb': '爸爸  bàba · bố'},
              {'img': I('58f8ae0928.webp'), 'opts': ['妹妹', '姐姐', '妈妈', '爸爸'], 'ans': 2, 'fb': '妈妈  māma · mẹ'},
              {'img': I('b3dcceaf6c.webp'), 'opts': ['爸爸', '哥哥', '妹妹', '妈妈'], 'ans': 1, 'fb': '哥哥  gēge · anh trai'},
              {'img': I('22273fd41d.webp'), 'opts': ['哥哥', '妈妈', '爸爸', '妹妹'], 'ans': 3, 'fb': '妹妹  mèimei · em gái'},
              {'img': I('8da7ef9a8f.webp'), 'opts': ['女儿', '儿子', '妈妈', '妹妹'], 'ans': 1, 'fb': '儿子  érzi · con trai'},
              {'img': I('5531139785.webp'), 'opts': ['妈妈', '家', '孩子', '口'], 'ans': 2, 'fb': '孩子  háizi · con, đứa trẻ'},
              {'img': I('92616ef86b.webp'), 'opts': ['岁', '他', '呢', '家'], 'ans': 3, 'fb': '家  jiā · nhà, gia đình'},
              {'img': I('1b57103f1b.webp'), 'opts': ['几', '岁', '个', '多'], 'ans': 1, 'fb': '岁  suì · tuổi'},
              {'m': '28', 'opts': ['八十二', '二十八', '二八', '十二八'], 'ans': 1, 'fb': '二十八  èrshíbā'},
              {'m': 'hai người', 'opts': ['二个人', '二人', '两人个', '两个人'], 'ans': 3, 'fb': '两个人  liǎng gè rén'},
              {'m': 'năm nay', 'opts': ['今年', '几岁', '多大', '家'], 'ans': 0, 'fb': '今年  jīnnián'},
              {'m': 'không có', 'opts': ['不是', '不有', '没有', '没是'], 'ans': 2, 'fb': '没有  méiyǒu'}],
    'qieshuiguo': [{'prompt': '我有两个哥哥，你＿＿？', 'fruits': [{'t': '吗', 'f': 'cam'}, {'t': '呢', 'f': 'duahau'}, {'t': '几', 'f': 'chuoi'}, {'t': '多', 'f': 'tao'}], 'ans': 1, 'fb': '我有两个哥哥，你呢？'},
                   {'prompt': '你家有＿＿口人？', 'fruits': [{'t': '几', 'f': 'dao'}, {'t': '多', 'f': 'kiwi'}, {'t': '呢', 'f': 'cam'}, {'t': '大', 'f': 'chuoi'}], 'ans': 0, 'fb': '你家有几口人？'},
                   {'prompt': '您女儿多＿＿？', 'fruits': [{'t': '岁', 'f': 'cam'}, {'t': '几', 'f': 'dao'}, {'t': '大', 'f': 'kiwi'}, {'t': '个', 'f': 'tao'}], 'ans': 2, 'fb': '您女儿多大？'},
                   {'prompt': '我＿＿姐姐。(Tôi không có chị gái.)', 'fruits': [{'t': '不有', 'f': 'chuoi'}, {'t': '不是', 'f': 'cam'}, {'t': '没是', 'f': 'duahau'}, {'t': '没有', 'f': 'kiwi'}], 'ans': 3, 'fb': '我没有姐姐。'},
                   {'prompt': '我家有四＿＿人。', 'fruits': [{'t': '个', 'f': 'tao'}, {'t': '口', 'f': 'dao'}, {'t': '岁', 'f': 'cam'}, {'t': '几', 'f': 'chuoi'}], 'ans': 1, 'fb': '我家有四口人。'},
                   {'prompt': 'Tìm số 15', 'fruits': [{'t': '五十', 'f': 'tao'}, {'t': '一五', 'f': 'cam'}, {'t': '十五', 'f': 'dao'}, {'t': '五一', 'f': 'chuoi'}], 'ans': 2, 'fb': '十五  shíwǔ'},
                   {'prompt': 'Tìm số 208', 'fruits': [{'t': '二百零八', 'f': 'duahau'}, {'t': '二百八', 'f': 'kiwi'}, {'t': '二零八', 'f': 'cam'}, {'t': '二十八', 'f': 'tao'}], 'ans': 0, 'fb': '二百零八  èrbǎi líng bā'},
                   {'prompt': '爸爸、妈妈、妹妹＿＿我。', 'fruits': [{'t': '呢', 'f': 'chuoi'}, {'t': '也', 'f': 'cam'}, {'t': '和', 'f': 'duahau'}, {'t': '的', 'f': 'dao'}], 'ans': 2, 'fb': '爸爸、妈妈、妹妹和我。'}],
    'hopqua': [{'star': 2}, {'q': '你家有几口人？', 'p': 'Nǐ jiā yǒu jǐ kǒu rén?', 'a': '我家有……口人。'},
               {'q': '你有哥哥吗？', 'p': 'Nǐ yǒu gēge ma?', 'a': '我有……个哥哥。/ 我没有哥哥。'}, {'star': 1},
               {'q': '你今年多大？', 'p': 'Nǐ jīnnián duō dà?', 'a': '我今年……岁。'},
               {'q': '我有一个姐姐，你呢？', 'p': 'Wǒ yǒu yí gè jiějie, nǐ ne?', 'a': '我也有一个姐姐。/ 我没有姐姐。'}, {'star': 3},
               {'q': 'Đọc số: 九十九', 'p': '', 'a': 'jiǔshíjiǔ (99)'},
               {'q': 'Hỏi tuổi em bé 5 tuổi: dùng 几岁 hay 多大?', 'p': '', 'a': '几岁：你几岁？'},
               {'q': '“Nhà tôi có bố, mẹ và tôi.” nói thế nào?', 'p': '', 'a': '我家有爸爸、妈妈和我。'}, {'star': 1},
               {'q': '王老师有多少个学生？(đoán xem)', 'p': "Wáng lǎoshī yǒu duōshao gè xuésheng?", 'a': '王老师有……个学生。'}],
    'guoqiao': [{'tiles': ['我', '有', '两个', '哥哥'], 'p': 'Wǒ yǒu liǎng gè gēge.', 'vi': 'Tôi có hai anh trai.'},
                {'tiles': ['你家', '有', '几口', '人'], 'p': 'Nǐ jiā yǒu jǐ kǒu rén?', 'vi': 'Nhà bạn có mấy người?'},
                {'tiles': ['我', '没有', '妹妹'], 'p': 'Wǒ méiyǒu mèimei.', 'vi': 'Tôi không có em gái.'},
                {'tiles': ['您女儿', '今年', '多', '大'], 'p': "Nín nǚ'ér jīnnián duō dà?", 'vi': 'Con gái chị năm nay bao nhiêu tuổi?'},
                {'tiles': ['她', '有', '二十个', '学生'], 'p': 'Tā yǒu èrshí gè xuésheng.', 'vi': 'Cô ấy có hai mươi học sinh.'},
                {'tiles': ['你', '有', '几个', '孩子'], 'p': 'Nǐ yǒu jǐ gè háizi?', 'vi': 'Chị có mấy đứa con?'},
                {'tiles': ['他', '今年', '五', '岁'], 'p': 'Tā jīnnián wǔ suì.', 'vi': 'Năm nay cậu bé năm tuổi.'}]}
hw = {'parts': [
    {'t': 'Phần 1 · Chọn phiên âm đúng', 'items': [
        {'id': 'q1', 'type': 'mc', 'q': '哥哥', 'opts': ['gēgē', 'gēge', 'gége', 'gěge'], 'a': 'gēge', 'ex': '哥 thanh 1, chữ thứ hai đọc thanh nhẹ.'},
        {'id': 'q2', 'type': 'mc', 'q': '女儿', 'opts': ["nǚ'ér", "nǔ'ér", "nǚ'ěr", "nü'ér"], 'a': "nǚ'ér", 'ex': '女 thanh 3 (ü giữ hai chấm), 儿 thanh 2; viết dấu cách âm \'.'},
        {'id': 'q3', 'type': 'mc', 'q': '今年', 'opts': ['jīnnián', 'jīnniǎn', 'jìnnián', 'jīnnian'], 'a': 'jīnnián', 'ex': '今 thanh 1, 年 thanh 2.'},
        {'id': 'q4', 'type': 'mc', 'q': '多少', 'opts': ['duōshǎo', 'duōshao', 'duóshao', 'duǒshao'], 'a': 'duōshao', 'ex': 'Trong 多少, 少 đọc thanh nhẹ: duōshao.'}]},
    {'t': 'Phần 2 · Viết các số sau bằng chữ Hán', 'items': [
        {'id': 'q5', 'type': 'text', 'q': '16', 'acc': ['十六'], 'ex': '十六'},
        {'id': 'q6', 'type': 'text', 'q': '30', 'acc': ['三十'], 'ex': '三十'},
        {'id': 'q7', 'type': 'text', 'q': '72', 'acc': ['七十二'], 'ex': '七十二'},
        {'id': 'q8', 'type': 'text', 'q': '105', 'acc': ['一百零五'], 'ex': '一百零五 — hàng chục bị khuyết phải có 零.'},
        {'id': 'q9', 'type': 'text', 'q': '230', 'acc': ['二百三十', '两百三十'], 'ex': '二百三十 (cũng nói 两百三十).'},
        {'id': 'q10', 'type': 'text', 'q': '1006', 'acc': ['一千零六'], 'ex': '一千零六 — hàng trăm, hàng chục khuyết chỉ đọc một 零.'}]},
    {'t': 'Phần 3 · Đặt câu hỏi cho phần gạch chân (dùng 几、多少、多大)', 'items': [
        {'id': 'q11', 'type': 'text', 'q': '她家有【四】口人。', 'acc': ['她家有几口人'], 'ex': '她家有几口人？'},
        {'id': 'q12', 'type': 'text', 'q': '王老师有【二十】个学生。', 'acc': ['王老师有多少个学生', '王老师有多少学生'], 'ex': '王老师有多少个学生？'},
        {'id': 'q13', 'type': 'text', 'q': '我儿子今年【五】岁。', 'acc': ['你儿子今年几岁', '您儿子今年几岁', '你儿子几岁', '您儿子几岁'], 'ex': '你儿子今年几岁？ — trẻ dưới 10 tuổi dùng 几岁.'},
        {'id': 'q14', 'type': 'text', 'q': '王老师今年【三十五】岁。', 'acc': ['王老师今年多大', '王老师多大'], 'ex': '王老师今年多大？ — từ 10 tuổi trở lên dùng 多大.'}]},
    {'t': 'Phần 4 · Viết đoạn văn', 'items': [
        {'id': 'q15', 'type': 'essay', 'q': 'Dùng các từ gợi ý viết đoạn văn giới thiệu gia đình em: 有、口、和、今年、岁、没有、也',
         'ex': 'Tham khảo: 我家有四口人：爸爸、妈妈、哥哥和我。我爸爸今年五十岁，我妈妈今年四十八岁。我哥哥今年二十岁，他是学生。我没有妹妹，也没有姐姐。'}]},
    {'t': 'Phần 5 · Nộp trên Google Classroom', 'items': [
        {'id': 'q16', 'type': 'photo', 'q': 'Quay video giới thiệu bản thân và gia đình dựa vào gợi ý: 大家好。我姓……，叫……。我是越南人。我家有……口人：爸爸、……和我。我爸爸妈妈也是越南人。我有哥哥，没有姐姐。我今年……岁。我爸爸……岁、妈妈……岁。他们是老师。我哥哥……岁。他是学生。我也是学生。'},
        {'id': 'q17', 'type': 'photo', 'q': 'BT SBT bài 4 (trang 015–021): làm vào sách, chụp ảnh nộp.'}]}]}
d = {'lesson': '4', 'title': '我有两个孩子 · Chị có hai con', 'camNang': cam,
     'giangDuong': {'source': 'Bài_4_我有两个孩子.pptx', 'slides': 'slides-4.json'}, 'vocab': vocab, 'loiDai': loi, 'homework': hw}
for v in vocab: assert os.path.exists(CB + v['a']), v['a']
json.dump(d, open(CB + '4.json', 'w'), ensure_ascii=False, indent=1)
ix = json.load(open(CB + 'index.json'))
ix['lessons']['4'] = {'title': d['title'], 'file': '4.json'}
ix['lessons'] = dict(sorted(ix['lessons'].items(), key=lambda kv: int(kv[0]) if kv[0].isdigit() else 999))
json.dump(ix, open(CB + 'index.json', 'w'), ensure_ascii=False, indent=1)
print('4.json xong')
