"""Xếp lại chủ đề cho khớp 18 chủ đề của cả ba cấp (cô duyệt 29/12/2026). Chạy lại sau mỗi lần tu_vung.py nap."""
import json, os
N = os.path.dirname(os.path.abspath(__file__))
# một từ, một nghĩa → một chủ đề ở cả ba cấp
CHUNG = {}
for cd, t in {'04':'号码','09':'斤','10':'银行','13':'旅游','12':'春天 夏天 秋天 冬天 检查','14':'胖 瘦 努力 认真 错','07':'请假','03':'客人','08':'新鲜','05':'刚 先','15':'特别',
              '16':'房子 冰箱 电梯 空调 沙发 打扫 椅子 桌子 床 门 厨房 窗户 客厅 卧室 伞','17':'太阳 狗 猫 鸟 风 云','18':'高兴 爱 喜欢 觉得 知道 快乐 希望 忘 记得 笑'}.items():
    for h in t.split(): CHUNG[h] = cd
RIENG = {(2, '花', 'hoa'): '17', (2, '站', 'đứng'): '11', (3, '站', 'đứng'): '11', (3, '地', 'đất, mặt đất; sàn nhà'): '17'}      # (cấp, chữ, nghĩa) → chủ đề
if __name__ == '__main__':
    for k in (1, 2, 3):
        p = f'{N}/hsk{k}.json'; R = json.load(open(p, encoding='utf-8'))
        for r in R: r['cd'] = RIENG.get((k, r['h'], r['m'])) or CHUNG.get(r['h'], r['cd'])
        json.dump(R, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
