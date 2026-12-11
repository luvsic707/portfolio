#!/usr/bin/env python3
"""把一张透明底的人像压成单色网点 —— 丝网印刷/Riso 那种质感。

Trainspotting 那张海报的做法：先把影调压到高反差，再用一层旋转
45° 的网点去描，深的地方点大到连成片，浅的地方只剩几个孤点。

这里和那张海报有个关键差别：她一身黑皮衣，直接按亮度打网点会糊成
一个实心色块。所以先在剪影范围内做百分位拉伸，把挤在暗部的那一段
影调铺开，皮衣的褶子才出得来。

用法:
    python3 tools/screenprint.py <输入.png> <输出.png> [--ink C8102E]
                                 [--cell 8] [--gamma 1.0] [--floor 0.06]
"""

import argparse
import math

import numpy as np
from PIL import Image, ImageDraw


SS = 4  # 超采样倍数 —— 点的边缘要滑，不然是锯齿不是油墨


def luminance(rgb: np.ndarray) -> np.ndarray:
    return (0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2]) / 255.0


def stretch(lum: np.ndarray, mask: np.ndarray, lo_pct: float, hi_pct: float) -> np.ndarray:
    """只在剪影里统计百分位 —— 把透明背景算进去的话，黑衣服永远是最暗那一端。"""
    inside = lum[mask > 0.5]
    if inside.size == 0:
        return lum
    lo, hi = np.percentile(inside, [lo_pct, hi_pct])
    if hi - lo < 1e-6:
        return lum
    return np.clip((lum - lo) / (hi - lo), 0.0, 1.0)


def curve(lum: np.ndarray, points: list[tuple[float, float]]) -> np.ndarray:
    """按控制点把亮度映射成墨量（分段线性）。

    线性拉伸在这张图上不够用：一身黑衣挤在 0.02–0.26，皮肤在 0.4–0.6。
    想让衣服出层次就得把那一小段拉开，而那样一拉，脸就被推过头、
    整块打空 —— 画面上人没有脸。所以改用手给的曲线：衣服那段陡，
    皮肤那段压平留住两三成墨，脸才还在。
    """
    xs = np.array([p[0] for p in points], dtype=np.float32)
    ys = np.array([p[1] for p in points], dtype=np.float32)
    order = np.argsort(xs)
    return np.interp(lum, xs[order], ys[order]).astype(np.float32)


def parse_points(spec: str) -> list[tuple[float, float]]:
    out = []
    for chunk in spec.split(","):
        x, y = chunk.strip().split(":")
        out.append((float(x), float(y)))
    if len(out) < 2:
        raise ValueError("--points needs at least two control points")
    return out


def halftone(ink_amount: np.ndarray, cell: int, angle_deg: float = 45.0) -> np.ndarray:
    """返回 0..1 的覆盖率图：每个网格点画一个半径随墨量变化的圆。

    网格转 45° —— 正交网格会和图像本身的横竖结构打架出摩尔纹，
    这也是制版时标准的做法。
    """
    h, w = ink_amount.shape
    canvas = Image.new("L", (w * SS, h * SS), 0)
    draw = ImageDraw.Draw(canvas)

    a = math.radians(angle_deg)
    ca, sa = math.cos(a), math.sin(a)
    # 转过角度后要盖住整个画面，对角线长度就够
    reach = int(math.hypot(w, h) / cell) + 2
    # 一个网格单元最多能画多大的圆而不互相吃掉：半个对角线
    r_max = cell * math.sqrt(2) / 2

    for gy in range(-reach, reach + 1):
        for gx in range(-reach, reach + 1):
            # 网格坐标转回图像坐标
            x = (gx * ca - gy * sa) * cell + w / 2
            y = (gx * sa + gy * ca) * cell + h / 2
            xi, yi = int(round(x)), int(round(y))
            if not (0 <= xi < w and 0 <= yi < h):
                continue
            v = float(ink_amount[yi, xi])
            if v <= 0.002:
                continue
            # 面积正比于墨量，所以半径开方 —— 直接用墨量当半径会整体偏重
            r = r_max * math.sqrt(min(v, 1.0))
            if r < 0.12:
                continue
            cx, cy = x * SS, y * SS
            rs = r * SS
            draw.ellipse([cx - rs, cy - rs, cx + rs, cy + rs], fill=255)

    small = canvas.resize((w, h), Image.LANCZOS)
    return np.asarray(small).astype(np.float32) / 255.0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--ink", default="C8102E", help="油墨颜色，十六进制")
    ap.add_argument("--cell", type=int, default=8, help="网点间距（像素）")
    ap.add_argument("--gamma", type=float, default=1.0, help=">1 上墨轻，<1 上墨重")
    ap.add_argument("--floor", type=float, default=0.06,
                    help="最浅的地方也留这么多墨，纯白会把高光打穿")
    ap.add_argument("--lo", type=float, default=1.0, help="拉伸的低百分位")
    ap.add_argument("--hi", type=float, default=99.0, help="拉伸的高百分位")
    ap.add_argument("--points", default=None,
                    help='亮度→墨量曲线，如 "0:1,0.17:0.6,0.5:0.22,1:0.08"。'
                         "给了就直接用原始亮度走曲线，不再做百分位拉伸。")
    ap.add_argument("--inkmap", action="store_true",
                    help="不打网点，直接输出墨量图：RGB 是墨量灰度，A 是剪影。"
                         "给 info 页那个实时制版的 shader 当贴图用 —— 调子曲线"
                         "留在这儿算一次，shader 只负责画点。")
    ap.add_argument("--width", type=int, default=0,
                    help="输出前先按这个宽度缩一下（0 = 不缩）")
    args = ap.parse_args()

    im = Image.open(args.src).convert("RGBA")
    arr = np.asarray(im).astype(np.float32)
    rgb, alpha = arr[..., :3], arr[..., 3] / 255.0

    lum = luminance(rgb)
    if args.points:
        ink = np.clip(curve(lum, parse_points(args.points)), 0.0, 1.0)
    else:
        lum = stretch(lum, alpha, args.lo, args.hi)
        ink = np.clip((1.0 - lum) ** args.gamma, 0.0, 1.0)
        ink = args.floor + (1.0 - args.floor) * ink
    ink *= alpha                       # 剪影外面不上墨

    if args.inkmap:
        out = np.zeros(arr.shape, dtype=np.uint8)
        grey = np.clip(ink * 255.0, 0, 255).astype(np.uint8)
        out[..., 0] = out[..., 1] = out[..., 2] = grey
        out[..., 3] = np.clip(alpha * 255.0, 0, 255).astype(np.uint8)
        im_out = Image.fromarray(out, "RGBA")
        if args.width:
            h = round(im_out.height * args.width / im_out.width)
            im_out = im_out.resize((args.width, h), Image.LANCZOS)
        im_out.save(args.dst)
        print(f"{args.src} -> {args.dst}  {im_out.size}  inkmap  "
              f"mean_ink={ink.mean():.3f}")
        return

    cover = halftone(ink, args.cell) * alpha

    r, g, b = (int(args.ink[i:i + 2], 16) for i in (0, 2, 4))
    out = np.zeros(arr.shape, dtype=np.uint8)
    out[..., 0], out[..., 1], out[..., 2] = r, g, b
    out[..., 3] = np.clip(cover * 255.0, 0, 255).astype(np.uint8)

    Image.fromarray(out, "RGBA").save(args.dst)
    print(f"{args.src} -> {args.dst}  {im.size}  cell={args.cell} "
          f"gamma={args.gamma} ink=#{args.ink}  coverage={cover.mean():.3f}")


if __name__ == "__main__":
    main()
