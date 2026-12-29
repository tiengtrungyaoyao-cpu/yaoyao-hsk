"""Bảng từ 新HSK教程 3 (词语表 cuối sách, tr.174–182; 29/12/2026 đối chiếu lại, bổ sung trang 182 trước đây bị sót): từ → bài. Kiểm câu soạn không vượt từ đã học:
kiem(câu, bài, [từ bài này đã dạy] | None = cả bài) → danh sách từ của bài sau + chữ chưa học.
Từ đã học = toàn bộ HSK 1 (tu_hsk1.BAI) + HSK 2 (tu_hsk2.HSK2) + HSK 3 các bài trước."""
import re
from tu_hsk1 import BAI as H1
from tu_hsk2 import HSK2
BAI = {
 1: '以为 像 长 身高 米 瘦 接 行李 丢 箱子 号码 好像 重要 着急 护照 服务台 应该 站 中间 短 头发 年轻 发现 不见 带 帮助 照片',
 2: '不用 菜单 尝 蛋糕 饿 方便 方便面 服务 好久 鸡 记 简单 渴 客气 筷子 马上 热情 勺子 双 外卖 碗 选 饮料 用 又 员 张 只',
 3: '搬家 办 搬 冰箱 才 层 初中 打扫 灯 房子 关 花园 还 环境 换 空调 听说 挺 卫生间 洗衣机 小区 信用卡 需要 银行 咱们 纸',
 4: '别的 宾馆 草原 除了 干净 海 欢迎 假期 久 刻 马 满意 牛 骑 起飞 司机 特别 晚点 先 相机 羊 一定 一样 一直 以外 月亮 主意',
 5: '比较 大衣 电 锻炼 封 感兴趣 干 哈哈 会 结束 难过 难看 爬 拍照 山 收到 树 水平 太阳 鞋 兴趣 音乐 邮件 照 照相 终于 总是',
 6: '安静 必须 常用 迟到 充电宝 打算 电梯 耳机 放假 分开 该 高铁 红绿灯 后来 急 检查 检票 路口 如果 沙发 刷 小心 行 选择 以前 越',
 7: '矮 冰 不但 大小 短裤 而且 更 公斤 合适 黄色 极 结婚 斤 旧 决定 开机 辆 毛 裙子 声 试 甜 西瓜 香蕉 新鲜 一共 自行车',
 8: '病人 差不多 常 出院 担心 得 低 耳朵 发烧 方法 感冒 关心 健康 开 开心 胖 其他 体育馆 突然 腿 习惯 心里 以后 羽毛球 种 住院 注意 最近',
 9: '比赛 参加 成绩 得到 得分 好多 回 几乎 紧张 卡 练 练习 男生 啤酒 球场 世界 受到 体育 网球 为了 校园 影响 运动会 运动员 只是 主要',
 10: '把 办公室 笔记 遍 差 当然 对话 复习 黑板 后年 讲 句 句子 历史 明白 难 年级 努力 清楚 认真 数学 提高 外语 要求 页 一般 遇到 作业',
 11: '办法 笔记本 别人 城市 地点 发 后天 会议 或 或者 机会 解决 经理 开会 看来 离开 怕 请假 生活 声音 室 同事 为 休假 邮箱 愿意 只能',
 12: '变 变成 变化 常常 船 春天 地方 冬天 风 刚才 工作日 公园 刮 关注 季节 街 借 开花 凉快 秋天 伞 四季 夏天 新闻 叶子 雨衣',
 13: '北方 不同 的话 地图 点 东方 放 放心 夫妻 感到 画家 加 酒 客人 来自 礼物 邻居 南方 盘子 请客 晚会 文化 一边 直到 聊天儿 做法 做客',
 14: '班级 报纸 被 表演 词典 电子书 故事 节目 留学生 面前 名人 女生 然后 视频 跳 图书馆 网站 忘记 相信 校长 新年 一块儿 有些 怎么办 节 最好 最后',
 15: '草地 段 放学 附近 根据 关系 河 经过 景点 可是 蓝 老人 聊 马路 平时 外地 西北 养 以上 游客 游戏 有名 遇见 了解',
 16: '半天 饱 大人 大熊猫 动物 动物园 关于 国宝 脚 可爱 脸 奇怪 全 认得 身边 喜爱 野生 一会儿 脏 照顾 其实 周末 竹子 嘴',
 17: '比如 查 常见 聪明 错 到处 方向 关机 国家 害怕 回答 继续 可 留学 楼梯 难题 前天 认为 容易 生气 同意 屋子 向 有关 有用 真正 只有',
 18: '阿姨 毕业 不久 出发 出生 大概 懂得 发生 发展 刚 刚刚 过节 过去 坚持 见面 节日 矿泉水 联欢 目标 起 收 叔叔 完成 学期 怎样 只要 总',
}
BAI = {k: v.split() for k, v in BAI.items()}
# từ ghép/tên riêng/ngữ pháp HSK 1–2 không có dòng riêng trong bảng từ
THEM = ('点儿 高高兴兴 烤鸭 了 着 过 地 得 的 吧 啊 就 还是 再 又 但是 虽然 所以 因为 最 比 跟 给 让 叫 自己 一起 有人 里面 上面 前面 后面 旁边 个子 高个子 看上去 看起来 行李箱 '
        '机票 名字 电话 手机 大包 包 样 什么样 怎么样 这样 那样 出来 出去 进来 回来 过来 过去 走出 站到 找到 看到 看见 拿错 走错 十几 几个 一些 不少 有点儿 姐 一雪姐 '
        '男孩儿 女孩儿 小文 年轻人 快 慢 日记 岁 高 长 新来 中国菜 黑 白 红 绿 天 晚上 下个 上个 件 条 问 门口 等 家月他们 女人 男人 见 时 路 句 边 家 间 位 飞 到 回 开').split()
THEM += '谢 李 步 跑步 时候 起 今 今晚 越南 越南语 钟 句话 一句话 干干净净 南 起床 早起 纸箱 没关系 只有 只要 只是'.split()
BO = {'又', '句'}
THEM = [w for w in THEM if w not in BO]


def kiem(cau, bai, da_day=None):
    ok = {w for v in H1.values() for w in v} | set(HSK2) | set(THEM)
    sau = {}
    for b, ws in BAI.items():
        for w in ws:
            if b < bai or (b == bai and (da_day is None or w in da_day)): ok.add(w)
            else: sau.setdefault(w, b)
    if da_day is not None and bai == 1 and '长' not in da_day: ok.add('长')  # 长 cháng (HSK 2)
    sau = {w: b for w, b in sau.items() if w not in ok}
    bad = []
    CHO = {'关系', '只有', '只要', '只是', '运动员'}
    for part in re.split(r'[^一-鿿]+', cau):
        n = len(part)
        for w, b in sau.items():   # từ ghép của bài sau xuất hiện trong câu
            if len(w) > 1 and w in part and w not in CHO: bad.append(f'{w}(Bài {b})')
        co = [True] + [False] * n; tu = [None] * (n + 1)   # tách từ: có cách tách nào chỉ gồm từ đã học?
        for i in range(n):
            if not co[i]: co[i + 1] = co[i + 1] or False
            for L in range(1, 7):
                if co[i] and i + L <= n and part[i:i + L] in ok: co[i + L] = True
        if not co[n]:
            i = 0
            while i < n:
                for L in range(min(6, n - i), 0, -1):
                    if part[i:i + L] in ok: i += L; break
                else: bad.append(part[i] + (f'(Bài {sau[part[i]]})' if part[i] in sau else '(chưa học)')); i += 1
    return bad
