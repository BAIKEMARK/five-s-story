import random, sys, os
NL = chr(10)
OUT = sys.argv[1]
FONT = "'Inter','Segoe UI','PingFang SC','Hiragino Sans GB','Microsoft YaHei','Noto Sans CJK SC',sans-serif"
BG = '#F7F2E8'; INK = '#1F1D1A'; SUB = '#6E675E'; MUTE = '#A59D92'; LINE = '#E3DBCD'
OR = '#E4572E'; OR_SOFT = '#FBE3D9'; CARD = '#FFFDF9'


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


FONT_FILES = {  # OFL fonts; override with env FIVE_S_FONT_DIR
    ('sans', 400): 'Noto Sans SC (TrueType).otf',
    ('sans', 500): 'Noto Sans SC Medium (TrueType).otf',
    ('sans', 700): 'Noto Sans SC Bold (TrueType).otf',
    ('serif', 900): 'Source Han Serif SC Heavy (TrueType).ttf',
}
FONT_DIR = os.environ.get('FIVE_S_FONT_DIR', 'C:/Windows/Fonts')
USED = {}


def _face(serif, weight):
    if serif:
        return ('serif', 900)
    return ('sans', 700 if weight >= 650 else 500 if weight >= 550 else 400)


def T(x, y, s, size=14, fill=INK, anchor='start', weight=400, ls=0, extra='', serif=False):
    fam, w = _face(serif, weight)
    USED.setdefault((fam, w), set()).update(s)
    ff = "FS-Serif,'Source Han Serif SC',serif" if fam == 'serif' else "FS-Sans,'Noto Sans SC',sans-serif"
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-family="{ff}" font-weight="{w}" letter-spacing="{ls}" {extra}>{esc(s)}</text>')


def font_css():
    import base64, io
    from fontTools import subset
    from fontTools.ttLib import TTFont
    css = []
    for (fam, w), chars in sorted(USED.items()):
        f = TTFont(os.path.join(FONT_DIR, FONT_FILES[(fam, w)]))
        opts = subset.Options(); opts.flavor = 'woff2'; opts.layout_features = ['kern', 'liga', 'palt']
        opts.name_IDs = []; opts.notdef_outline = True
        sub = subset.Subsetter(opts); sub.populate(text=''.join(sorted(chars)) + ' '); sub.subset(f)
        buf = io.BytesIO(); f.flavor = 'woff2'; f.save(buf)
        b64 = base64.b64encode(buf.getvalue()).decode()
        name = 'FS-Serif' if fam == 'serif' else 'FS-Sans'
        css.append(f"@font-face{{font-family:{name};font-weight:{w};src:url(data:font/woff2;base64,{b64}) format('woff2');}}")
    USED.clear()
    return '<style>' + ''.join(css) + '</style>'


def frame(w, h, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="{FONT}">
<defs>
  {font_css()}
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7" result="n"/>
    <feColorMatrix type="matrix" values="0 0 0 0 0.35  0 0 0 0 0.3  0 0 0 0 0.25  0 0 0 0.07 0"/>
  </filter>
  <filter id="sh" x="-20%" y="-20%" width="140%" height="160%">
    <feDropShadow dx="0" dy="6" stdDeviation="9" flood-color="#5A4632" flood-opacity="0.10"/>
  </filter>
  <marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M1,1 L9,5 L1,9" fill="none" stroke="{MUTE}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></marker>
  <marker id="aro" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M1,1 L9,5 L1,9" fill="none" stroke="{OR}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></marker>
</defs>
<rect width="{w}" height="{h}" rx="20" fill="{BG}"/>
<rect width="{w}" height="{h}" rx="20" filter="url(#grain)"/>
{body}
</svg>'''


def header(eyebrow, title, sub, x=56, y=64):
    return [T(x, y, eyebrow, 12, OR, weight=700, ls=2.4),
            T(x, y + 38, title, 29, INK, serif=True),
            T(x, y + 66, sub, 14, SUB)]


def plane(x, y, s=1.0, rot=-18):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<path d="M0,0 L34,12 L0,24 L8,12 Z" fill="{OR}"/>'
            f'<path d="M8,12 L34,12 L12,17 Z" fill="#B8401F"/></g>')


# ---------- 1 overview ----------
def overview():
    W, H = 960, 470
    b = header('THE FIVE-S FLOW · 留人五步', '每一步都有人离开，先修最早漏掉的那一步',
               'Every step leaks some of the audience. Fix the earliest leak first.')
    cx = [150, 315, 480, 645, 810]
    top, bot, aw = 150, 300, 92  # arch top, bottom, width
    rnd = random.Random(3)
    # stream segments: before gate1 ... after gate5
    edges = [40] + cx + [900]
    counts = [46, 34, 25, 18, 12, 8]
    for i in range(6):
        x0, x1 = edges[i], edges[i + 1]
        t = i / 5
        for _ in range(counts[i]):
            x = rnd.uniform(x0 + 6, x1 - 6)
            spread = 30 - 18 * t
            y = 232 + rnd.gauss(0, spread / 2)
            r = rnd.uniform(1.6, 2.8)
            col = OR if rnd.random() < 0.15 + 0.8 * t else '#3A3530'
            op = 0.35 + 0.6 * t if col == OR else 0.55 - 0.2 * t
            b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}" opacity="{op:.2f}"/>')
    # glow on final stretch
    b.insert(3, f'<ellipse cx="760" cy="232" rx="150" ry="16" fill="{OR}" opacity="0.10"/>')
    # leaks: dots falling after each gate
    for c in cx:
        for k in range(6):
            x = c + 14 + k * 5 + rnd.uniform(-2, 2)
            y = 252 + k * 9 + rnd.uniform(-2, 2)
            b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{2.2 - k * 0.25:.1f}" fill="{MUTE}" opacity="{0.7 - k * 0.1:.2f}"/>')
    # arches
    for i, c in enumerate(cx):
        l, r = c - aw / 2, c + aw / 2
        b.append(f'<ellipse cx="{c + 18}" cy="{bot + 2}" rx="60" ry="5" fill="#5A4632" opacity="0.10"/>')
        b.append(f'<path d="M{l},{bot} V{top + aw / 2} A{aw / 2},{aw / 2} 0 0 1 {r},{top + aw / 2} V{bot}" '
                 f'fill="none" stroke="#B8401F" stroke-width="13" transform="translate(4,0)"/>')
        b.append(f'<path d="M{l},{bot} V{top + aw / 2} A{aw / 2},{aw / 2} 0 0 1 {r},{top + aw / 2} V{bot}" '
                 f'fill="none" stroke="{OR}" stroke-width="13"/>')
        b.append(T(c, top + 44, f'0{i + 1}', 13, OR, 'middle', 700, 1.5, 'opacity="0.9"'))
    b.append(plane(866, 196, 0.9, -24))
    b.append(plane(890, 222, 0.6, -10))
    # labels
    steps = [('Stop', '停下', '熟悉格式 + 猜不到的点', 'familiar format + twist'),
             ('Stay', '看下去', '开一个问题 + 交代凭据', 'open a gap + credibility'),
             ('Feel', '代入', '讲读者，不讲产品', 'their life, not features'),
             ('Finish', '看完', '每拍有新信息，伏笔回收', 'new info, every payoff'),
             ('Send', '转发', '一句话能转述', 'retellable in one line')]
    for c, (en, zh, d1, d2) in zip(cx, steps):
        b.append(T(c, 344, en, 23, INK, 'middle', serif=True))
        b.append(T(c, 366, zh, 15, OR, 'middle', 700))
        b.append(f'<line x1="{c - 16}" y1="381" x2="{c + 16}" y2="381" stroke="{LINE}" stroke-width="1.5"/>')
        b.append(T(c, 404, d1, 13, INK, 'middle'))
        b.append(T(c, 424, d2, 12, SUB, 'middle'))
    return frame(W, H, '\n'.join(b))


# ---------- 2 format ----------
def card(x, y, w, h, hl=False):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{OR_SOFT if hl else CARD}" '
            f'stroke="{OR if hl else LINE}" stroke-width="{1.5 if hl else 1}" filter="url(#sh)"/>')


def fmt():
    W, H = 960, 430
    b = header('FORMAT', '格式 = 熟悉的壳 + 猜不到的点',
               'A format people already know, plus one thing they cannot predict.')
    y, h, w = 150, 150, 248
    xs = [56, 356, 656]
    # card 1
    b.append(card(xs[0], y, w, h))
    for k in range(3):
        b.append(f'<rect x="{xs[0] + 24}" y="{y + 24 + k * 11}" width="{34 - k * 6}" height="6" rx="3" fill="{MUTE}" opacity="{0.9 - k * 0.25}"/>')
    b += [T(xs[0] + 24, y + 88, '熟悉的壳', 21, INK, serif=True), T(xs[0] + 24, y + 110, '读者见过、喜欢过的结构', 13, SUB),
          T(xs[0] + 24, y + 130, 'Familiar shell', 12, MUTE, weight=600, ls=0.4)]
    # card 2
    b.append(card(xs[1], y, w, h))
    b.append(f'<circle cx="{xs[1] + 41}" cy="{y + 41}" r="17" fill="none" stroke="{OR}" stroke-width="2"/>')
    b.append(T(xs[1] + 41, y + 48, '?', 20, OR, 'middle', 700))
    b += [T(xs[1] + 24, y + 88, '猜不到的点', 21, INK, serif=True), T(xs[1] + 24, y + 110, '读者预测不了的那一刻', 13, SUB),
          T(xs[1] + 24, y + 130, 'Unpredictable twist', 12, MUTE, weight=600, ls=0.4)]
    # card 3
    b.append(card(xs[2], y, w, h, True))
    b.append(f'<circle cx="{xs[2] + 41}" cy="{y + 41}" r="17" fill="{OR}"/>')
    b.append(f'<rect x="{xs[2] + 35}" y="{y + 33}" width="4" height="16" rx="1.5" fill="#fff"/><rect x="{xs[2] + 43}" y="{y + 33}" width="4" height="16" rx="1.5" fill="#fff"/>')
    b += [T(xs[2] + 24, y + 88, '手指停下来', 21, OR, serif=True), T(xs[2] + 24, y + 110, '这条被看见了', 13, SUB),
          T(xs[2] + 24, y + 130, 'The scroll stops', 12, '#C0623F', weight=600, ls=0.4)]
    for xo, sym in [(xs[0] + w + 26, '+'), (xs[1] + w + 26, '=')]:
        b.append(T(xo, y + h / 2 + 10, sym, 30, MUTE, 'middle', 300))
    # example strip
    ey = 334
    b.append(f'<rect x="56" y="{ey}" width="848" height="40" rx="20" fill="{CARD}" stroke="{LINE}"/>')
    b.append(f'<rect x="64" y="{ey + 8}" width="40" height="24" rx="12" fill="{INK}"/>')
    b.append(T(84, ey + 25, '例', 13, '#fff', 'middle', 700))
    b.append(T(118, ey + 26, '路人问厨师「能给我做点高级的吗？」', 14, INK))
    b.append(T(374, ey + 26, '壳', 12, MUTE, weight=700))
    b.append(T(398, ey + 26, '→  厨师会端出什么？', 14, INK))
    b.append(T(540, ey + 26, '点', 12, OR, weight=700))
    b.append(T(568, ey + 26, 'A stranger asks a chef for something gourmet.', 12.5, SUB))
    # failure chips
    fy = 398
    b.append(T(56, fy, '✕  只有壳：猜得到结尾，划走', 13, '#B23A2A', weight=600))
    b.append(T(300, fy, 'shell only → predictable', 12, MUTE))
    b.append(T(500, fy, '✕  只有新奇：看不懂，划走', 13, '#B23A2A', weight=600))
    b.append(T(732, fy, 'twist only → confusing', 12, MUTE))
    return frame(W, H, '\n'.join(b))


# ---------- 3 but / therefore ----------
def bt():
    W, H = 960, 440
    b = header('BEATS', '节拍之间只用「但是」「所以」，不用「然后」',
               'Link every beat with but or therefore, never "and then".')

    def row(y, tag, tagcol, beats, links, hl):
        out = [T(56, y - 18, tag, 13, tagcol, weight=700, ls=0.3)]
        n = 5; w = 128; x0 = 56; span = 848; gap = (span - n * w) / (n - 1)
        out.append(f'<line x1="{x0 + 20}" y1="{y + 28}" x2="{x0 + span - 20}" y2="{y + 28}" stroke="{OR if hl else LINE}" stroke-width="2" {"" if hl else "stroke-dasharray=\"2 5\""} stroke-linecap="round"/>')
        for i, bt_ in enumerate(beats):
            x = x0 + i * (w + gap)
            fill = CARD if hl else '#EFE9DE'
            out.append(f'<rect x="{x}" y="{y}" width="{w}" height="56" rx="28" fill="{fill}" stroke="{OR if hl else LINE}" stroke-width="{1.4 if hl else 1}" {"filter=\"url(#sh)\"" if hl else ""}/>')
            out.append(T(x + w / 2, y + 34, bt_, 13.5, INK if hl else SUB, 'middle', 600 if hl else 400))
            if i < n - 1:
                lx = x + w + gap / 2
                lw = 38
                out.append(f'<rect x="{lx - lw / 2}" y="{y + 17}" width="{lw}" height="22" rx="11" fill="{OR if hl else BG}" stroke="{OR if hl else LINE}"/>')
                out.append(T(lx, y + 32, links[i], 11.5, '#fff' if hl else MUTE, 'middle', 700))
        return out
    b += row(186, '✕  AND THEN · 然后：读者开始走神', MUTE, ['介绍工具', '介绍功能', '介绍价格', '再介绍一个', '总结'], ['然后'] * 4, False)
    b += row(310, '✓  BUT / THEREFORE · 但是 / 所以：读者跟着走', OR, ['想用 AI 做视频', '免费额度只够 3 条', '发现每月白送算力', '可它要手动领', '三步领完'], ['但是', '所以', '但是', '所以'], True)
    b.append(T(56, 410, '规则来自《南方公园》主创 Trey Parker 和 Matt Stone。', 12.5, MUTE))
    return frame(W, H, '\n'.join(b))


# ---------- 4 why ladder ----------
def ladder():
    W, H = 960, 550
    b = header('THE WHY-LADDER', '为什么链：从功能往上问，讲最高那一层',
               'Keep asking "why would they care?" Talk about the top rung.')
    base = 460
    steps = [('01', '功能', 'Feature', '「上下文 100 万 token」', 'what it has', 166),
             ('02', '好处', 'Benefit', '「一次塞进整个项目」', 'what it does for you', 218),
             ('03', '读者在乎的', 'What they care about', '「不用一段段复制粘贴」', 'why it matters to them', 272)]
    w, gap = 264, 28
    for i, (n, zh, en, q, d, hgt) in enumerate(steps):
        x = 56 + i * (w + gap); y = base - hgt; hl = i == 2
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{hgt}" rx="16" fill="{OR if hl else CARD}" stroke="{OR if hl else LINE}" filter="url(#sh)"/>')
        tc, sc = ('#fff', '#FFE3D8') if hl else (INK, SUB)
        b.append(T(x + 24, y + 34, n, 12, '#FFD2C2' if hl else OR, weight=700, ls=1.5))
        b.append(T(x + 24, y + 66, zh, 23, tc, serif=True))
        b.append(T(x + 24, y + 84, en, 12, sc, weight=600, ls=0.3))
        b.append(f'<line x1="{x + 24}" y1="{y + 100}" x2="{x + 48}" y2="{y + 100}" stroke="{"#FFB79F" if hl else LINE}" stroke-width="1.5"/>')
        b.append(T(x + 24, y + 124, q, 14, tc, weight=600 if hl else 400))
        b.append(T(x + 24, y + 143, d, 12, sc))
        if hl:
            b.append(f'<rect x="{x + 24}" y="{y + hgt - 58}" width="132" height="30" rx="15" fill="#fff"/>')
            b.append(T(x + 90, y + hgt - 38, '内容讲这一层', 13, OR, 'middle', 700))
        if i < 2:
            sx, sy = x + w - 40, y - 12
            ex, ey = x + w + gap + 44, base - steps[i + 1][5] - 12
            b.append(f'<path d="M{sx},{sy} Q{(sx + ex) / 2},{ey - 40} {ex},{ey}" fill="none" stroke="{MUTE}" stroke-width="1.6" stroke-dasharray="3 4" marker-end="url(#ar)"/>')
            b.append(T((sx + ex) / 2, ey - 34, '为什么在乎？', 12, SUB, 'middle', 600))
    b.append(f'<line x1="56" y1="{base + 26}" x2="904" y2="{base + 26}" stroke="{LINE}" stroke-width="1"/>')
    b.append(T(56, base + 56, '只讲 01，读者觉得是广告；讲到 03，读者觉得在说自己。', 13, SUB))
    b.append(T(904, base + 56, 'Rung 01 reads like an ad. Rung 03 reads like their life.', 12, MUTE, 'end'))
    return frame(W, H, NL.join(b))


for name, fn in [('overview', overview), ('format', fmt), ('but-therefore', bt), ('why-ladder', ladder)]:
    open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8').write(fn())
print('ok')
