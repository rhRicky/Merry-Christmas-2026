import time, random, sys

# ---------- 颜色工具 (256色 ANSI) ----------
def col(text, code):
    return f"\033[38;5;{code}m{text}\033[0m"

# 调色板
LIGHT_COLORS = [196, 226, 51, 201, 46, 208, 14, 231]   # 彩灯颜色：红/黄/蓝/紫/绿/橙/青/白
GREENS       = [22, 28, 34, 46]                         # 树叶颜色：深浅不一的绿
NAME_PALETTE = [196, 226, 51, 51, 201, 46, 208, 14]     # By RICKY 每个字母不同色
# 标题彩虹色：红/橙/黄/亮绿/蓝/紫/亮橙/亮黄 循环
TITLE_PALETTE = [196, 208, 226, 118, 51, 141, 214, 220] 

MAXW = 31  # 画布可视宽度，用于居中

# ---------- 一次性生成树的结构（灯的位置固定，只让亮度闪） ----------
rows = []
for r in range(15):                 # 15 行树冠
    n = 2 * r + 1
    cells = []
    for _ in range(n):
        if random.random() < 0.18:  # 约 18% 概率是彩灯
            cells.append(('l', random.choice(LIGHT_COLORS)))
        else:
            cells.append(('g', random.choice(GREENS)))
    rows.append(cells)

def center(visible_len, colored_str):
    pad = (MAXW - visible_len) // 2
    return ' ' * pad + colored_str

def render():
    lines = []
    
    # 1) 最上面一行：Merry Christmas 2026 (每个字母混合颜色)
    title = "Merry Christmas 2026"
    s_title = ''
    for i, ch in enumerate(title):
        if ch == ' ':
            s_title += ' '
        else:
            s_title += col(ch, TITLE_PALETTE[i % len(TITLE_PALETTE)])
    lines.append(center(len(title), s_title))
    
    # 2) 树顶星星
    lines.append(center(1, col('★', 226)))
    
    # 3) 15 行树冠 + 闪烁的灯
    for cells in rows:
        s = ''
        for typ, code in cells:
            if typ == 'g':
                s += col('█', code)
            else:  # 灯：每帧随机亮/暗，形成闪烁
                s += col('●', code) if random.random() < 0.5 else col('◦', 240)
        lines.append(center(len(cells), s))
        
    # 4) 树干
    lines.append(center(3, col('███', 208)))
    lines.append(center(3, col('███', 208)))
    
    # 5) 空 5 行
    for _ in range(5):
        lines.append('')
        
    # 6) By RICKY —— 每个字不同颜色
    name = "By RICKY"
    s_name, ci = '', 0
    for ch in name:
        if ch == ' ':
            s_name += ' '
        else:
            s_name += col(ch, NAME_PALETTE[ci % len(NAME_PALETTE)])
            ci += 1
    lines.append(center(len(name), s_name))

    # 清屏并输出
    sys.stdout.write("\033[2J\033[H" + "\n".join(lines) + "\n")
    sys.stdout.flush()

# ---------- 动画循环 ----------
print("")
try:
    while True:
        render()
        time.sleep(0.35)   # 每 0.35 秒闪一次
except KeyboardInterrupt:
    sys.stdout.write("\033[0m")
    print("\n")
    sys.exit()
