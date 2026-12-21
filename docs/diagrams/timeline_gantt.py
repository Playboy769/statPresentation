"""產生專案時程甘特圖 timeline.svg（純 SVG、無外部依賴）。

用法（在專案根目錄）：  python docs/diagrams/timeline_gantt.py
課程里程碑依課程時程；實際進度依 git log 的日期填寫，新增工作後在 ACTUAL 加一列再重跑。
"""
from datetime import date, timedelta
from xml.sax.saxutils import escape

FONT = "'DFKai-SB','標楷體','BiauKai','KaiTi','STKaiti',serif"
D = lambda m, d: date(2026, m, d)

# (名稱, 開始, 結束含當日, 類型, 顏色)；類型 m=里程碑、b=區間
MILESTONES = [
    ("發想與範圍", D(11, 12), D(11, 12), "m", "#1565c0"),
    ("提案核定", D(11, 19), D(11, 19), "m", "#1565c0"),
    ("資料與原型", D(11, 26), D(11, 26), "m", "#1565c0"),
    ("AI 流程與基準", D(12, 3), D(12, 3), "m", "#1565c0"),
    ("技能與測試回報", D(12, 11), D(12, 11), "m", "#1565c0"),
    ("完整測試版", D(12, 17), D(12, 17), "m", "#1565c0"),
    ("團體成果定稿", D(12, 18), D(12, 18), "m", "#d50000"),
    ("全班互評", D(12, 19), D(12, 22), "b", "#ff8f00"),
    ("影片成果展示", D(12, 24), D(12, 24), "m", "#1565c0"),
    ("個人反思定稿", D(12, 27), D(12, 27), "m", "#1565c0"),
]
ACTUAL = [
    ("分析管線、R 檢核、技能", D(11, 23), D(11, 23), "b", "#00897b"),
    ("報告、活頁簿原始碼、網站", D(11, 24), D(11, 24), "b", "#43a047"),
    ("GitHub Pages 上線", D(11, 26), D(11, 26), "b", "#7cb342"),
    ("流程圖與時程圖", D(12, 3), D(12, 3), "b", "#8e24aa"),
    ("簡報與影片製作", D(12, 4), D(12, 18), "b", "#e91e63"),
    ("組員、分工、簡報標示", D(12, 18), D(12, 19), "b", "#f4511e"),
    ("AI 子代理重跑、v1.0–v1.1", D(12, 19), D(12, 19), "b", "#039be5"),
    ("活頁簿說明、影片、首頁", D(12, 21), D(12, 21), "b", "#fb8c00"),
]

START, END = D(11, 9), D(12, 31)          # 時間軸範圍
TODAY = D(12, 21)
W, LEFT, RIGHT = 1300, 400, 30
TITLE_H, AXIS_H, ROW_H, SEC_H = 92, 54, 54, 56
FS_TITLE, FS_SEC, FS_LABEL, FS_DATE, FS_TICK = 40, 30, 28, 22, 22

span = (END - START).days
px = (W - LEFT - RIGHT) / span
X = lambda d: LEFT + (d - START).days * px


def text(x, y, s, size, fill="#1b1b1b", anchor="start", weight="normal", halo=False):
    h = ' stroke="#ffffff" stroke-width="6" stroke-linejoin="round" paint-order="stroke"' if halo else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" font-weight="{weight}" font-family="{FONT}"{h}>{escape(s)}</text>')


def fmt(d):
    return f"{d.month}/{d.day}"


sections = [("課程里程碑", "#e3f0fc", "#0d47a1", MILESTONES),
            ("實際進度", "#e8f5e9", "#1b5e20", ACTUAL)]
rows_total = sum(len(s[3]) for s in sections)
H = TITLE_H + AXIS_H + len(sections) * SEC_H + rows_total * ROW_H + 24

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'role="img" aria-label="專案時程甘特圖：課程里程碑與本組實際進度">',
       '<title>專案時程：課程里程碑與實際進度</title>',
       f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
       text(W / 2, 58, "專案時程：課程里程碑與實際進度", FS_TITLE, anchor="middle", weight="bold")]

y = TITLE_H
grid_top = y
# 週格線（每週日）與日期刻度
d = START
while d <= END:
    if d.weekday() == 6:
        out.append(f'<line x1="{X(d):.1f}" y1="{y + AXIS_H - 8}" x2="{X(d):.1f}" y2="{H - 16}" '
                   f'stroke="#cfd8dc" stroke-width="1.5"/>')
        out.append(text(X(d), y + AXIS_H - 16, fmt(d), FS_TICK, "#455a64", "middle"))
    d += timedelta(days=1)
y += AXIS_H

for name, band, ink, rows in sections:
    out.append(f'<rect x="12" y="{y}" width="{W - 24}" height="{SEC_H - 8}" rx="8" fill="{band}"/>')
    out.append(text(28, y + 36, name, FS_SEC, ink, weight="bold"))
    y += SEC_H
    for i, (label, a, b, kind, color) in enumerate(rows):
        if i % 2 == 1:
            out.append(f'<rect x="12" y="{y}" width="{W - 24}" height="{ROW_H}" fill="#f7f9fa"/>')
        cy = y + ROW_H / 2
        out.append(text(28, cy + 10, label, FS_LABEL))
        if kind == "m":
            x = X(a) + px / 2
            r = 15
            out.append(f'<polygon points="{x:.1f},{cy - r} {x + r:.1f},{cy} {x:.1f},{cy + r} {x - r:.1f},{cy}" '
                       f'fill="{color}" stroke="#ffffff" stroke-width="2.5"/>')
            out.append(text(x + r + 8, cy + 8, fmt(a), FS_DATE, color, weight="bold", halo=True))
        else:
            x0, x1 = X(a), X(b + timedelta(days=1))
            bw = max(x1 - x0, 16)
            out.append(f'<rect x="{x0:.1f}" y="{cy - 14:.1f}" width="{bw:.1f}" height="28" rx="6" '
                       f'fill="{color}" stroke="#ffffff" stroke-width="2"/>')
            lab = fmt(a) if a == b else f"{fmt(a)}–{fmt(b)}"
            out.append(text(x0 + bw + 8, cy + 8, lab, FS_DATE, color, weight="bold", halo=True))
        y += ROW_H

# 今日線
tx = X(TODAY) + px / 2
out.append(f'<line x1="{tx:.1f}" y1="{grid_top + AXIS_H - 6}" x2="{tx:.1f}" y2="{H - 16}" '
           f'stroke="#d50000" stroke-width="3" stroke-dasharray="8 6"/>')
out.append(f'<rect x="{tx - 60:.1f}" y="{grid_top - 14}" width="120" height="30" rx="15" fill="#d50000"/>')
out.append(text(tx, grid_top + 8, f"今天 {fmt(TODAY)}", 21, "#ffffff", "middle", "bold"))
out.append("</svg>")

with open("docs/diagrams/timeline.svg", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("timeline.svg", W, "x", H)
