"""Từ đã học của 新HSK教程 1 theo bài (bảng 生词 trong sách) — kiểm câu ví dụ/bài tập không vượt từ đã học.
kiem(câu, bai, da_day=[]) → danh sách từ/chữ CHƯA học (tách theo từ dài nhất; chữ lẻ chỉ hợp lệ khi bản thân nó là một từ đã học)."""
import re
BAI = {
 1: '你好 大家 好 学生 们 老师 您 你们 谢谢 不客气 同学 再见 王老师 王 王一飞 一飞 小语',
 2: '请问 你 叫 什么 名字 我 不 是 对不起 没关系 没事 很 高兴 认识 也 陈天中 天中 安妮 白家月 家月 李文',
 3: '人 的 这 谁 女朋友 朋友 哪 国 她 喂 姐姐 工作 还 忙 吗 对 太 我们 想 中国 法国 中文 泰国',
 4: '刘明 杨同乐 同乐 有 多少 个 哥哥 呢 没有 没 家 几 口 爸爸 妈妈 妹妹 和 儿子 孩子 女儿 岁 他 今年 多 大 两 王一雪 一雪 '
    '零 一 二 三 四 五 六 七 八 九 十 百 千',
 5: '今天 号 月 日 星期 星期日 星期天 休息 会 做饭 做 面条儿 饺子 一些 菜 下班 新 电脑 真 好看 喜欢 它',
 6: '手机 电话 号 明天 去 哪儿 想 超市 买 东西 些 牛奶 吃 晚饭 那边 包子 非常 好吃 米饭 怎么 坐 出租车 西安饭店 西安 刘小雪 小雪 刘小明 小明',
 7: '现在 点 早上 上午 分 课 下午 见 吧 电影院 看 电影 事 上课 呢 半 下课 在 家 里 晚上 医院 上班 店 菜 分钟 后',
}
BAI = {k: v.split() for k, v in BAI.items()}
SO = set('0123456789')


def da_hoc(bai, da_day=()):
    s = set()
    for k in range(1, bai): s |= set(BAI[k])
    return s | set(da_day)


def kiem(cau, bai, da_day=()):
    ok = da_hoc(bai, da_day)
    t = re.sub(r'[\s，。？！、：；“”‘’（）()…—·,.?!:;A-Za-z_＿]', '|', cau)
    bad = []
    for part in t.split('|'):
        i = 0
        while i < len(part):
            if part[i] in SO: i += 1; continue
            for L in range(min(6, len(part) - i), 0, -1):
                w = part[i:i + L]
                if w in ok: i += L; break
            else:
                bad.append(part[i]); i += 1
    return bad
