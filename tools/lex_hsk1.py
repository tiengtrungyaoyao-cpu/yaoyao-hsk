"""Từ điển phiên âm HSK 1 dùng chung (gom từ các bài đã kiểm tay) + py(câu) → phiên âm cả câu, giữ dấu câu.
Bài mới có từ mới thì thêm vào LEX1. 不 trước thanh 4 tự đổi thành bú; 一 biến điệu thì ghi cả cụm (一个 yí gè)."""
import re
LEX1 = {
 '太': 'tài',
 '今天': 'jīntiān', '号': 'hào', '月': 'yuè', '日': 'rì', '星期': 'xīngqī', '星期日': 'xīngqīrì', '星期天': 'xīngqītiān', '星期一': 'xīngqīyī', '星期二': "xīngqī'èr",
 '星期三': 'xīngqīsān', '星期四': 'xīngqīsì', '星期五': 'xīngqīwǔ', '星期六': 'xīngqīliù', '星期几': 'xīngqī jǐ', '休息': 'xiūxi', '会': 'huì', '不会': 'bú huì',
 '会不会': 'huì bu huì', '做饭': 'zuò fàn', '做': 'zuò', '面条儿': 'miàntiáor', '饺子': 'jiǎozi', '一些': 'yìxiē', '菜': 'cài', '下班': 'xiàbān', '新': 'xīn',
 '电脑': 'diànnǎo', '真': 'zhēn', '好看': 'hǎokàn', '喜欢': 'xǐhuan', '它': 'tā', '杨同乐': 'Yáng Tónglè', '同乐': 'Tónglè', '刘明': 'Liú Míng', '王一雪': 'Wáng Yīxuě',
 '王老师': 'Wáng lǎoshī', '九月': 'jiǔ yuè', '十月': 'shí yuè', '五月': 'wǔ yuè', '八号': 'bā hào', '一号': 'yī hào', '几号': 'jǐ hào', '几月': 'jǐ yuè',
 '八日': 'bā rì', '十二岁': "shí'èr suì", '二十岁': 'èrshí suì', '五岁': 'wǔ suì', '十六': 'shíliù', '二十二': "èrshí'èr", '十二': "shí'èr", '不是': 'bú shì',
 '不忙': 'bù máng', '不下班': 'bú xiàbān', '没': 'méi', '还没': 'hái méi', '还': 'hái', '是的': 'shì de', '我们': 'wǒmen', '你们': 'nǐmen', '他们': 'tāmen',
 '同学': 'tóngxué', '中国': 'Zhōngguó', '法国': 'Fǎguó', '中国菜': 'Zhōngguó cài', '这个': 'zhège', '两个': 'liǎng gè', '一个': 'yí gè', '四口人': 'sì kǒu rén',
 '很多': 'hěn duō', '工作': 'gōngzuò', '什么': 'shénme', '谁的': 'shéi de', '谁': 'shéi', '的': 'de', '吗': 'ma', '呢': 'ne', '也': 'yě', '很': 'hěn', '和': 'hé',
 '姐姐': 'jiějie', '妹妹': 'mèimei', '哥哥': 'gēge', '爸爸': 'bàba', '妈妈': 'māma', '老师': 'lǎoshī', '学生': 'xuésheng', '有': 'yǒu', '家': 'jiā', '忙': 'máng',
 '好': 'hǎo', '昨天': 'zuótiān', '明天': 'míngtiān', '上班': 'shàngbān', '旧': 'jiù', '包饺子': 'bāo jiǎozi', '吃饺子': 'chī jiǎozi', '他': 'tā', '她': 'tā',
 '今年': 'jīnnián', '女儿': "nǚ'ér", '儿子': 'érzi', '孩子': 'háizi', '是': 'shì', '你': 'nǐ', '我': 'wǒ', '这': 'zhè', '这是': 'zhè shì', '几': 'jǐ', '大': 'dà',
 '多大': 'duō dà', '一': 'yī', '二': 'èr', '三': 'sān', '四': 'sì', '五': 'wǔ', '六': 'liù', '七': 'qī', '八': 'bā', '九': 'jiǔ', '十': 'shí', '岁': 'suì',
 '个': 'gè', '口': 'kǒu', '人': 'rén', '新同学': 'xīn tóngxué', '新老师': 'xīn lǎoshī', '真忙': 'zhēn máng', '真好': 'zhēn hǎo', '真好看': 'zhēn hǎokàn',
 '很好看': 'hěn hǎokàn', '喜欢它': 'xǐhuan tā', '做菜': 'zuò cài', '会做': 'huì zuò', '想': 'xiǎng', '包子': 'bāozi', '炒饭': 'chǎofàn', '米饭': 'mǐfàn',
 '鸡蛋汤': 'jīdàn tāng', '鸡蛋': 'jīdàn', '汤': 'tāng', '手机': 'shǒujī', '手机号': 'shǒujīhào', '电话': 'diànhuà', '电话号': 'diànhuàhào', '后天': 'hòutiān',
 '去': 'qù', '哪儿': 'nǎr', '这儿': 'zhèr', '那儿': 'nàr', '不想': 'bù xiǎng', '想不想': 'xiǎng bu xiǎng', '超市': 'chāoshì', '买': 'mǎi', '卖': 'mài',
 '东西': 'dōngxi', '些': 'xiē', '这些': 'zhèxiē', '那些': 'nàxiē', '牛奶': 'niúnǎi', '喝': 'hē', '水': 'shuǐ', '吃': 'chī', '晚饭': 'wǎnfàn', '早饭': 'zǎofàn',
 '午饭': 'wǔfàn', '那边': 'nàbiān', '这边': 'zhèbiān', '非常': 'fēicháng', '好吃': 'hǎochī', '好喝': 'hǎohē', '怎么': 'zěnme', '坐': 'zuò', '出租车': 'chūzūchē',
 '公交车': 'gōngjiāochē', '地铁': 'dìtiě', '西安饭店': "Xī'ān Fàndiàn", '西安': "Xī'ān", '北京': 'Běijīng', '家月': 'Jiāyuè', '白家月': 'Bái Jiāyuè', '李文': 'Lǐ Wén',
 '陈天中': 'Chén Tiānzhōng', '刘小雪': 'Liú Xiǎoxuě', '刘小明': 'Liú Xiǎomíng', '好的': 'hǎo de', '多少': 'duōshao', '不': 'bù', '没有': 'méiyǒu', '您': 'nín',
 '朋友': 'péngyou', '天安门': "Tiān'ānmén", '吃饭': 'chī fàn', '买菜': 'mǎi cài', '去超市': 'qù chāoshì', '做晚饭': 'zuò wǎnfàn', '十月一号': 'shí yuè yī hào',
 '谢谢': 'xièxie', '现在': 'xiànzài', '点': 'diǎn', '几点': 'jǐ diǎn', '早上': 'zǎoshang', '早上好': 'zǎoshang hǎo', '上午': 'shàngwǔ', '中午': 'zhōngwǔ', '分': 'fēn',
 '课': 'kè', '有课': 'yǒu kè', '中文课': 'Zhōngwén kè', '下午': 'xiàwǔ', '见': 'jiàn', '吧': 'ba', '电影院': 'diànyǐngyuàn', '看': 'kàn', '电影': 'diànyǐng',
 '事': 'shì', '有事': 'yǒu shì', '没事': 'méishì', '上课': 'shàngkè', '半': 'bàn', '下课': 'xiàkè', '在': 'zài', '里': 'li', '家里': 'jiā li', '店里': 'diàn li',
 '超市里': 'chāoshì li', '晚上': 'wǎnshang', '医院': 'yīyuàn', '店': 'diàn', '分钟': 'fēnzhōng', '后': 'hòu', '安妮': 'Ānnī', '再见': 'zàijiàn', '两点': 'liǎng diǎn',
 '零': 'líng', '一点': 'yī diǎn', '十分': 'shí fēn', '书': 'shū', '电视': 'diànshì', '书店': 'shūdiàn', '饭店': 'fàndiàn', '高兴': 'gāoxìng', '对': 'duì',
 '是吗': 'shì ma', '喂': 'wèi', '两': 'liǎng', '二十': 'èrshí', '四十': 'sìshí', '五十': 'wǔshí', '十五': 'shíwǔ', '二十一': 'èrshíyī', '十分钟': 'shí fēnzhōng',
 '五分钟': 'wǔ fēnzhōng', '十分钟后': 'shí fēnzhōng hòu', '钟': 'zhōng', '请问': 'qǐngwèn', '叫': 'jiào', '名字': 'míngzi', '对不起': 'duìbuqǐ', '没关系': 'méi guānxi',
 '认识': 'rènshi', '王一飞': 'Wáng Yīfēi', '你好': 'nǐ hǎo', '您好': 'nín hǎo', '大家': 'dàjiā', '大家好': 'dàjiā hǎo', '们': 'men', '不客气': 'bú kèqi',
 '同学们': 'tóngxuémen', '很好': 'hěn hǎo', '不好': 'bù hǎo', '不高兴': 'bù gāoxìng', '也是': 'yě shì', '也很': 'yě hěn', '我们好': 'wǒmen hǎo', '老师好': 'lǎoshī hǎo',
 '你们好': 'nǐmen hǎo', '同学们好': 'tóngxuémen hǎo', '叫什么': 'jiào shénme', '是学生': 'shì xuésheng', '很高兴': 'hěn gāoxìng', '认识你': 'rènshi nǐ', '小语': 'Xiǎoyǔ',
 '阮文安': "Ruǎn Wén'ān", '姓': 'xìng', '名': 'míng', '一飞': 'Yīfēi', '天中': 'Tiānzhōng', '文': 'Wén', '王': 'Wáng', '陈': 'Chén', '白': 'Bái', '李': 'Lǐ',
 '什么名字': 'shénme míngzi', '认识你们': 'rènshi nǐmen', '泰国': 'Tàiguó', '越南': 'Yuènán', '中文': 'Zhōngwén', '女朋友': 'nǚpéngyou', '哪': 'nǎ', '国': 'guó',
 '哪国人': 'nǎ guó rén', '不太': 'bú tài', '她们': 'tāmen', '多': 'duō',
}
for _n, _p in (('学校', 'xuéxiào'), ('书店', 'shūdiàn'), ('房间', 'fángjiān'), ('桌子', 'zhuōzi'), ('椅子', 'yǐzi'), ('医院', 'yīyuàn'), ('商店', 'shāngdiàn'), ('家', 'jiā'), ('饭店', 'fàndiàn'), ('公司', 'gōngsī'), ('电影院', 'diànyǐngyuàn'), ('超市', 'chāoshì')):
    for _b, _q in (('外边', 'wàibian'), ('前边', 'qiánbian'), ('后边', 'hòubian'), ('里边', 'lǐbian'), ('上边', 'shàngbian'), ('下边', 'xiàbian')): LEX1[_n + _b] = _p + ' ' + _q
LEX1.update({'小雪': 'Xiǎoxuě', '小明': 'Xiǎomíng', '一雪': 'Yīxuě'})
LEX1.update({  # Bài 8–15 + bảng từ theo chủ đề của cô
 '请': 'qǐng', '不好意思': 'bù hǎoyìsi', '介绍': 'jièshào', '快乐': 'kuàilè', '欢迎': 'huānyíng', '晚安': "wǎn'ān", '祝': 'zhù', '恭喜': 'gōngxǐ', '加油': 'jiāyóu',
 '它们': 'tāmen', '姓名': 'xìngmíng', '自己': 'zìjǐ', '外国': 'wàiguó', '越南人': 'Yuènán rén', '越南语': 'Yuènányǔ', '河内': 'Hénèi', '胡志明市': 'Húzhìmíng Shì',
 '美国': 'Měiguó', '日本': 'Rìběn', '韩国': 'Hánguó', '英国': 'Yīngguó', '弟弟': 'dìdi', '家人': 'jiārén', '男': 'nán', '男朋友': 'nánpéngyou', '女': 'nǚ',
 '女士': 'nǚshì', '先生': 'xiānsheng', '小朋友': 'xiǎopéngyou', '爷爷': 'yéye', '奶奶': 'nǎinai', '丈夫': 'zhàngfu', '妻子': 'qīzi', '男孩儿': 'nánháir',
 '女孩儿': 'nǚháir', '小孩儿': 'xiǎoháir', '个子': 'gèzi', '外公': 'wàigōng', '外婆': 'wàipó', '叔叔': 'shūshu', '阿姨': 'āyí', '家庭': 'jiātíng', '宝宝': 'bǎobao',
 '百': 'bǎi', '本': 'běn', '第': 'dì', '千': 'qiān', '一半': 'yíbàn', '一点儿': 'yìdiǎnr', '只': 'zhī', '万': 'wàn', '次': 'cì', '条': 'tiáo', '位': 'wèi',
 '间': 'jiān', '双': 'shuāng', '张': 'zhāng', '公斤': 'gōngjīn', '号码': 'hàomǎ', '白天': 'báitiān', '明年': 'míngnián', '年': 'nián', '去年': 'qùnián',
 '时候': 'shíhou', '时间': 'shíjiān', '天': 'tiān', '晚': 'wǎn', '小时': 'xiǎoshí', '早': 'zǎo', '生日': 'shēngrì', '周': 'zhōu', '小时候': 'xiǎoshíhou',
 '一会儿': 'yíhuìr', '已经': 'yǐjīng', '开始': 'kāishǐ', '周末': 'zhōumò', '春节': 'Chūn Jié', '每天': 'měi tiān', '刚才': 'gāngcái', '以后': 'yǐhòu', '以前': 'yǐqián',
 '大学': 'dàxué', '大学生': 'dàxuésheng', '读': 'dú', '读书': 'dúshū', '上学': 'shàngxué', '问': 'wèn', '问题': 'wèntí', '小学': 'xiǎoxué', '小学生': 'xiǎoxuésheng',
 '写': 'xiě', '学': 'xué', '学习': 'xuéxí', '学校': 'xuéxiào', '中学': 'zhōngxué', '中学生': 'zhōngxuésheng', '字': 'zì', '汉语': 'Hànyǔ', '汉字': 'Hànzì',
 '教室': 'jiàoshì', '本子': 'běnzi', '笔': 'bǐ', '书包': 'shūbāo', '考试': 'kǎoshì', '词': 'cí', '教': 'jiāo', '开学': 'kāixué', '班': 'bān', '作业': 'zuòyè',
 '练习': 'liànxí', '英语': 'Yīngyǔ', '留学生': 'liúxuéshēng', '校长': 'xiàozhǎng', '黑板': 'hēibǎn', '打电话': 'dǎ diànhuà', '服务员': 'fúwùyuán', '公司': 'gōngsī',
 '售货员': 'shòuhuòyuán', '医生': 'yīshēng', '胡医生': 'Hú yīshēng', '帮': 'bāng', '帮忙': 'bāngmáng', '准备': 'zhǔnbèi', '事情': 'shìqing', '护士': 'hùshi',
 '司机': 'sījī', '工人': 'gōngrén', '经理': 'jīnglǐ', '警察': 'jǐngchá', '律师': 'lǜshī', '办公室': 'bàngōngshì', '杯': 'bēi', '杯子': 'bēizi', '茶': 'chá',
 '饭': 'fàn', '面包': 'miànbāo', '苹果': 'píngguǒ', '水果': 'shuǐguǒ', '肉': 'ròu', '鱼': 'yú', '咖啡': 'kāfēi', '奶茶': 'nǎichá', '红茶': 'hóngchá', '绿茶': 'lǜchá',
 '饭馆': 'fànguǎn', '香蕉': 'xiāngjiāo', '西瓜': 'xīguā', '鸡肉': 'jīròu', '牛肉': 'niúròu', '果汁': 'guǒzhī', '啤酒': 'píjiǔ', '筷子': 'kuàizi', '饿': 'è',
 '穿': 'chuān', '贵': 'guì', '件': 'jiàn', '斤': 'jīn', '块': 'kuài', '便宜': 'piányi', '钱': 'qián', '商店': 'shāngdiàn', '衣服': 'yīfu', '元': 'yuán',
 '找': 'zhǎo', '商场': 'shāngchǎng', '裤子': 'kùzi', '手表': 'shǒubiǎo', '颜色': 'yánsè', '红色': 'hóngsè', '白色': 'báisè', '黑色': 'hēisè', '绿色': 'lǜsè',
 '衬衫': 'chènshān', '裙子': 'qúnzi', '鞋': 'xié', '帽子': 'màozi', '打折': 'dǎzhé', '付钱': 'fù qián', '边': 'biān', '房间': 'fángjiān', '哪里': 'nǎlǐ',
 '那里': 'nàlǐ', '前': 'qián', '前边': 'qiánbian', '上': 'shàng', '外': 'wài', '外边': 'wàibian', '下': 'xià', '椅子': 'yǐzi', '这里': 'zhèlǐ', '桌子': 'zhuōzi',
 '左边': 'zuǒbian', '右边': 'yòubian', '旁边': 'pángbiān', '上面': 'shàngmiàn', '下面': 'xiàmiàn', '里面': 'lǐmiàn', '外面': 'wàimiàn', '前面': 'qiánmiàn',
 '后面': 'hòumiàn', '门口': 'ménkǒu', '楼': 'lóu', '洗手间': 'xǐshǒujiān', '离': 'lí', '远': 'yuǎn', '近': 'jìn', '公园': 'gōngyuán', '银行': 'yínháng',
 '邮局': 'yóujú', '东边': 'dōngbian', '西边': 'xībian', '南边': 'nánbian', '北边': 'běibian', '爱': 'ài', '唱': 'chàng', '歌': 'gē', '狗': 'gǒu', '看见': 'kànjiàn',
 '猫': 'māo', '起床': 'qǐchuáng', '睡': 'shuì', '睡觉': 'shuìjiào', '说': 'shuō', '说话': 'shuōhuà', '听': 'tīng', '听见': 'tīngjiàn', '玩': 'wán', '住': 'zhù',
 '爱好': 'àihào', '跑步': 'pǎobù', '游泳': 'yóuyǒng', '跳舞': 'tiàowǔ', '篮球': 'lánqiú', '足球': 'zúqiú', '上网': 'shàngwǎng', '旅游': 'lǚyóu', '运动': 'yùndòng',
 '洗': 'xǐ', '画': 'huà', '笑': 'xiào', '洗澡': 'xǐzǎo', '刷牙': 'shuā yá', '唱歌': 'chàng gē', '聊天': 'liáotiān', '弹钢琴': 'tán gāngqín', '病': 'bìng',
 '病人': 'bìngrén', '看病': 'kànbìng', '冷': 'lěng', '热': 'rè', '生病': 'shēngbìng', '天气': 'tiānqì', '下雨': 'xià yǔ', '雪': 'xuě', '药': 'yào', '医': 'yī',
 '雨': 'yǔ', '晴': 'qíng', '阴': 'yīn', '身体': 'shēntǐ', '疼': 'téng', '累': 'lèi', '舒服': 'shūfu', '药店': 'yàodiàn', '春天': 'chūntiān', '夏天': 'xiàtiān',
 '秋天': 'qiūtiān', '冬天': 'dōngtiān', '刮风': 'guā fēng', '下雪': 'xià xuě', '感冒': 'gǎnmào', '发烧': 'fāshāo', '车': 'chē', '到': 'dào', '飞机': 'fēijī',
 '回': 'huí', '火车': 'huǒchē', '机场': 'jīchǎng', '接': 'jiē', '开': 'kāi', '开车': 'kāichē', '来': 'lái', '大兴机场': 'Dàxīng Jīchǎng', '打车': 'dǎchē',
 '车站': 'chēzhàn', '机票': 'jīpiào', '路': 'lù', '走路': 'zǒulù', '走': 'zǒu', '自行车': 'zìxíngchē', '摩托车': 'mótuōchē', '船': 'chuán', '高铁': 'gāotiě',
 '堵车': 'dǔchē', '好听': 'hǎotīng', '好玩儿': 'hǎowánr', '漂亮': 'piàoliang', '少': 'shǎo', '小': 'xiǎo', '长': 'cháng', '高': 'gāo', '快': 'kuài', '慢': 'màn',
 '错': 'cuò', '不错': 'búcuò', '坏': 'huài', '可爱': "kě'ài", '胖': 'pàng', '瘦': 'shòu', '难': 'nán', '容易': 'róngyì', '干净': 'gānjìng', '不要': 'búyào',
 '都': 'dōu', '给': 'gěi', '觉得': 'juéde', '可以': 'kěyǐ', '了': 'le', '哪个': 'nǎge', '哪些': 'nǎxiē', '那': 'nà', '那个': 'nàge', '能': 'néng', '要': 'yào',
 '一下': 'yíxià', '有的': 'yǒude', '有点儿': 'yǒudiǎnr', '有些': 'yǒuxiē', '再': 'zài', '怎么样': 'zěnmeyàng', '正在': 'zhèngzài', '知道': 'zhīdào', '因为': 'yīnwèi',
 '所以': 'suǒyǐ', '但是': 'dànshì', '一起': 'yìqǐ', '最': 'zuì', '经常': 'jīngcháng', '为什么': 'wèi shénme', '或者': 'huòzhě', '还是': 'háishi', '常常': 'chángcháng',
 '一定': 'yídìng', '怎么办': 'zěnme bàn', '学生': 'xuésheng', '小胡': 'Xiǎo Hú', '饭店': 'fàndiàn', '一只': 'yì zhī', '一本': 'yì běn', '一家': 'yì jiā',
 '一件': 'yí jiàn', '一斤': 'yì jīn', '一块': 'yí kuài', '一杯': 'yì bēi', '一口': 'yì kǒu', '一样': 'yíyàng', '一岁': 'yí suì', '一天': 'yì tiān', '一点': 'yī diǎn',
 '一毛': 'yì máo', '一分': 'yì fēn', '这只': 'zhè zhī', '那只': 'nà zhī', '两只': 'liǎng zhī', '几只': 'jǐ zhī', '三只': 'sān zhī', '这本': 'zhè běn', '那本': 'nà běn',
 '这件': 'zhè jiàn', '那件': 'nà jiàn', '这家': 'zhè jiā', '那家': 'nà jiā', '没看见': 'méi kànjiàn', '桌子上': 'zhuōzi shang', '桌子下': 'zhuōzi xià',
 '椅子上': 'yǐzi shang', '椅子下': 'yǐzi xià', '房间里': 'fángjiān li', '房间外': 'fángjiān wài', '书店前': 'shūdiàn qián', '书店里': 'shūdiàn li', '学校里': 'xuéxiào li',
 '医院里': 'yīyuàn li', '商店里': 'shāngdiàn li', '手机里': 'shǒujī li', '杯子里': 'bēizi li', '电影院里': 'diànyǐngyuàn li', '学校前': 'xuéxiào qián',
 '学校外': 'xuéxiào wài', '小猫': 'xiǎo māo', '小狗': 'xiǎo gǒu', '吃饭': 'chī fàn', '上边': 'shàngbian', '下边': 'xiàbian', '里边': 'lǐbian', '后边': 'hòubian',
 '不能': 'bù néng', '能不能': 'néng bu néng', '朋友们': 'péngyoumen', '小朋友们': 'xiǎopéngyoumen', '同学们': 'tóngxuémen', '孩子们': 'háizimen', '好不好': 'hǎo bu hǎo',
 '下雨了': 'xià yǔ le', '下雪了': 'xià xuě le', '没有': 'méiyǒu', '有没有': 'yǒu méiyǒu', '是不是': 'shì bu shì', '去不去': 'qù bu qù', '卖不卖': 'mài bu mài',
 '贵不贵': 'guì bu guì', '看不看': 'kàn bu kàn', '想不想': 'xiǎng bu xiǎng', '喜不喜欢': 'xǐ bu xǐhuan', '喜欢不喜欢': 'xǐhuan bu xǐhuan', '知道不知道': 'zhīdào bu zhīdào',
 '知不知道': 'zhī bu zhīdào', '忙不忙': 'máng bu máng', '热不热': 'rè bu rè', '冷不冷': 'lěng bu lěng', '起床没起床': 'qǐchuáng méi qǐchuáng', '吃不吃': 'chī bu chī',
 '来不来': 'lái bu lái', '多少钱': 'duōshao qián', '毛': 'máo', '角': 'jiǎo', '三块五': 'sān kuài wǔ', '两块': 'liǎng kuài', '两毛': 'liǎng máo', '那儿': 'nàr',
 '学医': 'xué yī', '有的人': 'yǒude rén', '中国人': 'Zhōngguó rén', '法国人': 'Fǎguó rén', '泰国人': 'Tàiguó rén', '会不会': 'huì bu huì', '不会': 'bú huì',
 '对不对': 'duì bu duì', '生病了': 'shēngbìng le', '两点半': 'liǎng diǎn bàn', '六点半': 'liù diǎn bàn', '星期三': 'xīngqīsān', '星期四': 'xīngqīsì', '星期五': 'xīngqīwǔ',
 '一个': 'yí gè', '第一': 'dì yī', '第二': 'dì èr', '第三': 'dì sān', '还有': 'hái yǒu', '这是': 'zhè shì', '不是': 'bú shì', '一月': 'yī yuè',
})
# động từ li hợp: phiên âm tách đôi (cô chốt 22/12/2026)
LEX1.update({'读书': 'dú shū', '唱歌': 'chàng gē', '起床': 'qǐ chuáng', '睡觉': 'shuì jiào', '生病': 'shēng bìng', '生病了': 'shēng bìng le', '看病': 'kàn bìng', '上课': 'shàng kè', '下课': 'xià kè', '上班': 'shàng bān',
              '下班': 'xià bān', '上学': 'shàng xué', '说话': 'shuō huà', '开车': 'kāi chē', '下雨': 'xià yǔ', '下雪': 'xià xuě', '跑步': 'pǎo bù', '游泳': 'yóu yǒng', '跳舞': 'tiào wǔ', '上网': 'shàng wǎng', '聊天': 'liáo tiān', '学医': 'xué yī'})
for _a, _p in (('很', 'hěn'), ('真', 'zhēn'), ('不', 'bù'), ('非常', 'fēicháng'), ('也很', 'yě hěn')):
    for _b, _q in (('好听', 'hǎotīng'), ('好看', 'hǎokàn'), ('好吃', 'hǎochī'), ('好喝', 'hǎohē'), ('好玩儿', 'hǎowánr')): LEX1[_a + _b] = _p + ' ' + _q
def _so(n):
    D = '零一二三四五六七八九'; Y = ['líng', 'yī', 'èr', 'sān', 'sì', 'wǔ', 'liù', 'qī', 'bā', 'jiǔ']
    z, y = '', []
    if n >= 100: z += D[n // 100] + '百'; y.append('yìbǎi' if n // 100 == 1 else Y[n // 100] + 'bǎi'); n %= 100; tram = True
    else: tram = False
    if tram and 0 < n < 10: return z + '零' + D[n], ' '.join(y) + ' líng ' + Y[n]
    if n >= 10:
        c = n // 10; z += ('' if c == 1 and not tram else D[c]) + '十'; w = ('' if c == 1 and not tram else Y[c]) + 'shí'
        if n % 10: z += D[n % 10]; w += ("'" if n % 10 in (2,) else '') + Y[n % 10]
        y.append(w)
    return z, ' '.join(y)
for _n in range(11, 1000):
    if _n % 100 or _n < 1000: _z, _p = _so(_n); LEX1[_z] = _p
LEX1.update({'两百': 'liǎngbǎi', '一元': 'yì yuán', '七块钱': 'qī kuài qián', '零两分': 'líng liǎng fēn', '女孩子': 'nǚ háizi', '男孩子': 'nán háizi', '售货员': 'shòuhuòyuán', '真不少': 'zhēn bù shǎo', '不少': 'bù shǎo', '不贵': 'bú guì', '不太': 'bú tài', '便宜': 'piányi', '怎么样': 'zěnmeyàng', '一件': 'yí jiàn', '那些': 'nàxiē', '这儿': 'zhèr', '几块': 'jǐ kuài'})
LEX1.update({'小朋友': 'xiǎopéngyǒu', '小朋友们': 'xiǎopéngyǒumen', '大学生': 'dàxuéshēng', '小学生': 'xiǎoxuéshēng', '中学生': 'zhōngxuéshēng', '开车没开车': 'kāi chē méi kāi chē', '去没去': 'qù méi qù', '吃没吃': 'chī méi chī', '好看不好看': 'hǎokàn bu hǎokàn', '大不大': 'dà bu dà', '学不学': 'xué bu xué', '什么时候': 'shénme shíhou', '时候': 'shíhou', '还是': 'hái shì', '那里': 'nàlǐ', '买不买': 'mǎi bu mǎi', '在不在': 'zài bu zài', '便宜不便宜': 'piányi bu piányi', '漂亮不漂亮': 'piàoliang bu piàoliang', '起没起床': 'qǐ méi qǐ chuáng', '唱不唱': 'chàng bu chàng', '高兴不高兴': 'gāoxìng bu gāoxìng', '多不多': 'duō bu duō', '学医': 'xué yī', '起床没起床': 'qǐ chuáng méi qǐ chuáng'})
LEX1.update({'学生们': 'xuéshengmen', '老师们': 'lǎoshīmen'})
LEX1.update({'看看': 'kànkan', '半天': 'bàntiān', '两天': 'liǎng tiān', '热水': 'rè shuǐ', '大雨': 'dà yǔ', '大雪': 'dà xuě', '不冷': 'bù lěng', '不热': 'bú rè', '来没来': 'lái méi lái', '病了': 'bìng le', '好了': 'hǎo le', '医生': 'yīshēng', '头疼': 'tóu téng', '晴天': 'qíngtiān', '阴天': 'yīntiān', '再说': 'zài shuō', '喝不喝': 'hē bu hē', '公司里': 'gōngsī li', '冷了': 'lěng le', '热了': 'rè le'})
LEX1.update({'可不可以': 'kě bu kěyǐ', '不可以': 'bù kěyǐ', '半斤': 'bàn jīn', '四十个': 'sìshí gè', '二十个': 'èrshí gè', '请坐': 'qǐng zuò', '没问题': 'méi wèntí', '小店': 'xiǎo diàn', '王先生': 'Wáng xiānsheng', '红茶': 'hóngchá', '两杯': 'liǎng bēi', '一半': 'yíbàn', '不客气': 'bú kèqi', '给不给': 'gěi bu gěi', '一斤': 'yì jīn', '要不要': 'yào bu yào'})
LEX1.update({'听不见': 'tīng bú jiàn', '没听见': 'méi tīngjiàn', '睡了一觉': 'shuì le yí jiào', '睡了觉': 'shuì le jiào', '上了课': 'shàng le kè', '上中文课': 'shàng Zhōngwén kè', '下了班': 'xià le bān', '生了病': 'shēng le bìng', '生了大病': 'shēng le dà bìng', '说了话': 'shuō le huà', '说了很多话': 'shuō le hěn duō huà', '看了病': 'kàn le bìng', '为什么': 'wèi shénme', '火车上': 'huǒchē shang', '车上': 'chē shang', '小学生们': 'xiǎoxuéshengmen', '有些人': 'yǒuxiē rén', '你看': 'nǐ kàn', '您看': 'nín kàn', '一觉': 'yí jiào', '不要': 'búyào', '上火车': 'shàng huǒchē', '上车': 'shàng chē', '下车': 'xià chē', '这些字': 'zhèxiē zì', '说汉语': 'shuō Hànyǔ', '写汉字': 'xiě Hànzì', '还有': 'hái yǒu', '开学': 'kāi xué', '来晚': 'lái wǎn'})
LEX1['喜欢它们'] = 'xǐhuan tāmen'
LEX1['小学生们'] = 'xiǎoxuéshēngmen'
LEX1.update({'早不早': 'zǎo bu zǎo', '不早': 'bù zǎo', '北京人': 'Běijīng rén', '西安人': "Xī'ān rén", '前几年': 'qián jǐ nián', '几年': 'jǐ nián', '一年': 'yì nián', '两年': 'liǎng nián', '几个': 'jǐ gè', '几本': 'jǐ běn', '几天': 'jǐ tiān', '家人': 'jiārén', '姐姐': 'jiějie', '点儿': 'diǎnr', '多吃': 'duō chī', '出去': 'chūqù', '小时': 'xiǎoshí', '一个小时': 'yí gè xiǎoshí', '爱不爱': 'ài bu ài', '长城': 'Chángchéng', '上海': 'Shànghǎi', '广州': 'Guǎngzhōu', '好玩儿': 'hǎowánr', '好玩儿吗': 'hǎowánr ma', '这几天': 'zhè jǐ tiān', '几月几号': 'jǐ yuè jǐ hào'})
LA = set()
PUNC = {'，': ', ', '。': '. ', '？': '? ', '！': '! ', '、': ', ', '：': ': ', '；': '; ', '“': '“', '”': '”', '…': '…', '＿': '＿', '（': ' (', '）': ') '}


def tach(zh, lex=None):
    """tách câu thành [(từ, phiên âm | None nếu là dấu)]"""
    from pypinyin import pinyin, Style
    lex = lex or LEX1; out, i = [], 0
    while i < len(zh):
        c = zh[i]
        if not ('一' <= c <= '鿿'): out.append((c, None)); i += 1; continue
        for n in range(min(7, len(zh) - i), 0, -1):
            w = zh[i:i + n]
            if w in lex or n == 1:
                p = lex.get(w)
                if not p: p = pinyin(w, style=Style.TONE)[0][0]; LA.add(w)
                break
        out.append((w, p)); i += len(w)
    return bien_dieu(out)


def bien_dieu(ws):
    """不 đứng riêng trước âm tiết thanh 4 → bú"""
    for k in range(len(ws) - 1):
        if ws[k][0] == '不' and ws[k][1] and ws[k][1].lower() == 'bù' and ws[k + 1][1]:
            syl = re.match(r'[^aeiouüāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]*[aeiouüāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]+', ws[k + 1][1].lower())
            if syl and re.search('[àèìòùǜ]', syl.group()): ws[k] = ('不', ws[k][1].replace('ù', 'ú'))
    return ws


def py(zh, cap=None):
    """phiên âm cả câu; viết hoa đầu câu khi câu có dấu kết thúc (hoặc cap=True); cap='tiep' = phần nối tiếp của câu trước"""
    if cap is None: cap = bool(re.search('[。？！]', zh))
    s = ''; first = cap is True
    for w, p in tach(zh):
        if p is None:
            s = s.rstrip() + PUNC.get(w, w) if w in '，。？！、：；）' else s + PUNC.get(w, w)
            if w in '。？！' and cap: first = True
            if w in '：“' and cap: first = True
        else:
            if first: p = p[0].upper() + p[1:]; first = False
            if s and re.search(r'[\w]$', s): s += ' '
            elif s.endswith('＿'): s += ' '
            s += p
    s = re.sub(r'([^\s＿“(])(＿+)', r'\1 \2', s)
    return re.sub(r'\s+', ' ', s).replace(' ”', '”').strip()


if __name__ == '__main__':
    for t in ('你好！我不是安妮，我是白家月。', '你叫＿＿名字？', '他不去。他不太忙。', '哪国人', '我＿＿是老师。'): print(t, py(t))
