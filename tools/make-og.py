#!/usr/bin/env python3
"""分享卡 —— /info 和 /work 的 og:image。

作品页各自有封面可以当分享图，这两页没有：它们是索引，不是一件作品。
所以这里按站点自己的排版现画两张 1200×630 —— 惨白纸、一根发丝线、
一个红方块、Plex Mono。发到 LinkedIn 或者微信里，出来的东西要和点进去
看到的是同一套语言，不然那张图就是替别人做的广告。

/work 那张里的件数和年份是从内容里数出来的，所以加了作品之后重跑一遍
就对了。字体读的是系统里装的 IBM Plex Mono（public/fonts 里是 woff2，
PIL 读不了）。

    python3 tools/make-og.py
"""

import re
import sys
from pathlib import Path
from datetime import date

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'public'

W, H = 1200, 630
PAD = 64

PAPER = (0xF7, 0xF8, 0xF7)
INK = (0x10, 0x13, 0x14)
SOFT = (0x5C, 0x62, 0x62)
FAINT = (0x6E, 0x74, 0x74)
LINE = (0xD6, 0xDA, 0xD9)
RED = (0xC8, 0x10, 0x2E)

FONT_DIR = Path.home() / 'Library/Fonts'


def font(style: str, size: int) -> ImageFont.FreeTypeFont:
    p = FONT_DIR / f'IBMPlexMono-{style}.ttf'
    if not p.exists():
        sys.exit(f'缺字体：{p}\n从 https://github.com/IBM/plex 装一份 IBM Plex Mono 再跑。')
    return ImageFont.truetype(str(p), size)


def chrome(card: Image.Image) -> ImageDraw.ImageDraw:
    """两张卡共用的页眉：红方块、站名、域名、一条线。"""
    d = ImageDraw.Draw(card)
    d.rectangle([PAD, 44, PAD + 9, 53], fill=RED)
    d.text((PAD + 22, 40), 'RED THREAD', font=font('Medium', 17), fill=INK)
    d.text((W - PAD, 40), 'REDTHREADCREATIVE.ME',
           font=font('Regular', 15), fill=FAINT, anchor='ra')
    d.line([PAD, 84, W - PAD, 84], fill=LINE, width=1)
    return d


def projects() -> list[tuple[int, Path, str, str, str]]:
    """(order, 文件夹, 封面文件名, 标题, 年份)，按 order 排。草稿不算。"""
    out = []
    for f in (ROOT / 'src/content/projects').glob('*/index.md'):
        if f.parent.name.startswith('_'):
            continue
        t = f.read_text()
        if re.search(r'^draft:\s*true', t, re.M):
            continue
        o = re.search(r'^order:\s*(\d+)', t, re.M)
        c = re.search(r'^cover:\s*\./(\S+)', t, re.M)
        ti = re.search(r'^title:\s*(.+)', t, re.M)
        y = re.search(r'^year:\s*(.+)', t, re.M)
        out.append((int(o.group(1)) if o else 999, f.parent,
                    c.group(1) if c else '', ti.group(1).strip() if ti else '',
                    y.group(1).strip() if y else ''))
    return sorted(out)


def info_card() -> None:
    card = Image.new('RGB', (W, H), PAPER)
    d = chrome(card)

    # 半调证件照贴右侧、坐在底栏那条线上 —— 和 /info 页上那个人物同一张版。
    p = Image.open(ROOT / 'src/assets/portrait-print.png').convert('RGBA')
    ph = 430
    p = p.resize((int(p.width * ph / p.height), ph), Image.LANCZOS)
    px = W - PAD - p.width
    card.paste(p, (px, H - 72 - ph), p)

    col = px - PAD - 40
    y = 150
    d.text((PAD, y), 'RT-000', font=font('Regular', 15), fill=FAINT)
    y += 30
    d.text((PAD, y), 'Jane Pu', font=font('Medium', 54), fill=INK)
    y += 78
    d.line([PAD, y, PAD + col, y], fill=INK, width=1)
    y += 26
    for ln in ['Designer & creative marketer',
               'in Toronto. Brand systems,',
               'packaging, games, AR —',
               'research through production.']:
        d.text((PAD, y), ln, font=font('Regular', 23), fill=SOFT)
        y += 35

    d.line([PAD, H - 62, W - PAD, H - 62], fill=LINE, width=1)
    d.text((PAD, H - 46), 'PRACTITIONER FILE · CV, SKILLS, EXPERIENCE',
           font=font('Regular', 15), fill=FAINT)

    card.save(OUT / 'og-info.png')
    print('public/og-info.png')


def work_card() -> None:
    ps = projects()
    card = Image.new('RGB', (W, H), PAPER)
    d = chrome(card)

    d.text((PAD, 128), 'INDEX OF CASES', font=font('Regular', 15), fill=FAINT)
    d.text((PAD, 156), 'Work', font=font('Medium', 58), fill=INK)
    # 起始年从作品自己的年份里数，不写死 —— 和 /work 页上那一行同一个算法
    years = [int(n) for p in ps for n in re.findall(r'\d{4}', p[4])]
    first = min(years) if years else date.today().year
    d.text((PAD, 236), f'{len(ps)} PROJECTS · {first}—{date.today().year}',
           font=font('Regular', 16), fill=SOFT)

    # 前四件的封面排一行，裁成 4:3 —— 和作品列表上的卡片同一个比例。
    picks = [p for p in ps if p[2]][:4]
    gap, n = 18, 4
    cw = (W - PAD * 2 - gap * (n - 1)) // n
    ch = int(cw * 3 / 4)
    y = H - PAD - 32 - ch
    for i, (_, folder, cover, _t, _y) in enumerate(picks):
        im = Image.open(folder / cover).convert('RGB')
        s = max(cw / im.width, ch / im.height)
        im = im.resize((int(im.width * s + 1), int(im.height * s + 1)), Image.LANCZOS)
        l, t = (im.width - cw) // 2, (im.height - ch) // 2
        im = im.crop((l, t, l + cw, t + ch))
        x = PAD + i * (cw + gap)
        card.paste(im, (x, y))
        d.rectangle([x, y, x + cw - 1, y + ch - 1], outline=LINE, width=1)

    d.text((PAD, H - PAD - 18),
           'BRAND · GRAPHIC · GAME · ANIMATION · ILLUSTRATION · AR/VR · TATTOO',
           font=font('Regular', 15), fill=FAINT)

    card.save(OUT / 'og-work.png')
    print('public/og-work.png')


if __name__ == '__main__':
    info_card()
    work_card()
