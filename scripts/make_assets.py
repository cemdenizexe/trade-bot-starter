"""Build the README's brand SVGs (banner, five part strips and the suggested-path diagram; dark and light; Turkish and English).

Text is converted to vector outlines, because GitHub shows README images through <img>, which cannot load web fonts.
Fonts (SIL Open Font License, not committed here): TikTok Sans from github.com/google/fonts/tree/main/ofl/tiktoksans.
Usage:  python scripts/make_assets.py /path/to/TikTokSans[opsz,slnt,wdth,wght].ttf
Needs:  pip install fonttools uharfbuzz
Colours follow the cemdeniz.exe video brand: orange #FF7200, ink #0E0F18, paper #F4F1EA.
"""
from __future__ import annotations

import io
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

OR, INK, PAPER = "#FF7200", "#0E0F18", "#F4F1EA"
OUT = Path(__file__).resolve().parent.parent / "assets"

BANNER = {
    "tr": ("trade-bot-starter", "Trading bot yapacaklar için başlangıç noktası", "cemdeniz.exe · açık kaynak · CC0"),
    "en": ("trade-bot-starter", "A starting point for building your own trading bot", "cemdeniz.exe · open source · CC0"),
}
PATH_STEPS = {
    "tr": [("Öğren", "7 günlük plan"), ("Piyasa seç", "Kripto ya da ABD hissesi"), ("Veri topla", "Önce ücretsiz kaynaklar"),
           ("Fikir + backtest", "Hızlı araçla, ucuza dene"), ("Doğrula", "Kontrol listesinden geçir"),
           ("Paper trading", "Canlıdaki kodun aynısı"), ("Küçük başla", "Kesin kayıp limitleriyle")],
    "en": [("Learn", "The 7-day plan"), ("Pick a market", "Crypto or US stocks"), ("Get data", "Free sources first"),
           ("Idea + backtest", "Test it fast and cheap"), ("Validate", "Run the checklist"),
           ("Paper trade", "Same code as live"), ("Go live small", "With hard loss limits")],
}
PATH_WORDS = {
    "tr": {"pass": "geçti", "fail": "geçmedi", "note": ("Çoğu fikir 05'te elenir.", "Bu iyi bir şey."), "title": "Önerilen yol"},
    "en": {"pass": "passes", "fail": "fails", "note": ("Most ideas die at 05.", "That is a good thing."), "title": "Suggested path"},
}
PARTS = {
    "tr": ["BAŞLA", "ARAÇLAR", "VERİ VE FİKİRLER", "DOĞRULA VE KORUN", "EKLER"],
    "en": ["START", "TOOLS", "DATA AND IDEAS", "VALIDATE AND STAY SAFE", "EXTRAS"],
}


class Face:
    """One static instance of the variable font, shaped with HarfBuzz and drawn as SVG path data."""

    def __init__(self, path: str, wght: int):
        vf = TTFont(path)
        inst = instancer.instantiateVariableFont(vf, {"wght": wght, "wdth": 100, "opsz": 36, "slnt": 0})
        buf = io.BytesIO()
        inst.save(buf)
        self.tt = TTFont(io.BytesIO(buf.getvalue()))
        self.gs = self.tt.getGlyphSet()
        self.order = self.tt.getGlyphOrder()
        self.upm = self.tt["head"].unitsPerEm
        self.hbfont = hb.Font(hb.Face(buf.getvalue()))

    def shape(self, text: str):
        b = hb.Buffer()
        b.add_str(text)
        b.guess_segment_properties()
        hb.shape(self.hbfont, b, {"kern": True, "liga": True})
        return b.glyph_infos, b.glyph_positions

    def width(self, text: str, size: float) -> float:
        _, pos = self.shape(text)
        return sum(p.x_advance for p in pos) * size / self.upm

    def path(self, text: str, size: float, x: float, baseline: float) -> str:
        infos, pos = self.shape(text)
        s = size / self.upm
        pen = SVGPathPen(self.gs)
        cx = 0.0
        for info, p in zip(infos, pos):
            name = self.order[info.codepoint]
            gx = x + (cx + p.x_offset) * s
            gy = baseline - p.y_offset * s
            self.gs[name].draw(TransformPen(pen, (s, 0, 0, -s, gx, gy)))
            cx += p.x_advance
        return pen.getCommands()


def fit(face: Face, text: str, size: float, max_w: float) -> float:
    w = face.width(text, size)
    return size if w <= max_w else size * max_w / w


def grid(w: int, h: int, color: str, opacity: float, step: int = 48) -> str:
    lines = [f'<path d="M{x} 0V{h}" />' for x in range(step, w, step)] + [f'<path d="M0 {y}H{w}" />' for y in range(step, h, step)]
    return f'<g stroke="{color}" stroke-opacity="{opacity}" stroke-width="1">{"".join(lines)}</g>'


def candles(x0: int, y0: int, mode: str) -> str:
    # illustrative only: a made-up price path, drawn as candlesticks plus a close line
    closes = [200, 168, 182, 146, 158, 116, 130, 94, 108, 70]
    opens = [214] + closes[:-1]
    up_fill, down_stroke = OR, (PAPER if mode == "dark" else INK)
    out, pts = [], []
    for i, (o, c) in enumerate(zip(opens, closes)):
        cx = x0 + i * 26
        top, bot = min(o, c), max(o, c)
        hi, lo = top - 14, bot + 14
        up = c < o  # smaller y = higher price
        col = up_fill if up else down_stroke
        out.append(f'<path d="M{cx + 8} {y0 + hi}V{y0 + lo}" stroke="{col}" stroke-width="2" />')
        if up:
            out.append(f'<rect x="{cx}" y="{y0 + top}" width="16" height="{max(bot - top, 3)}" fill="{col}" />')
        else:
            out.append(f'<rect x="{cx + 1}" y="{y0 + top + 1}" width="14" height="{max(bot - top - 2, 2)}" fill="none" stroke="{col}" stroke-width="2" />')
        pts.append(f"{cx + 8},{y0 + c}")
    out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{OR}" stroke-width="3" stroke-opacity="0.45" />')
    return "".join(out)


def banner(face_b: Face, face_s: Face, lang: str, mode: str) -> str:
    W, H = 1280, 300
    bg, strip, strip_text, gridc = (INK, "#FFFFFF", INK, ("#FFFFFF", 0.05)) if mode == "dark" else (PAPER, INK, PAPER, (INK, 0.07))
    title, sub, tag = BANNER[lang]
    left, maxw = 104, 880
    ts = fit(face_b, title, 72, maxw - 56)
    tw = face_b.width(title, ts)
    ss = fit(face_s, sub, 34, maxw - 48)
    sw = face_s.width(sub, ss)
    gs = 19
    gw = face_s.width(tag, gs)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">',
        f'<title id="t">{title}: {sub}</title>',
        f'<rect width="{W}" height="{H}" fill="{bg}" />',
        grid(W, H, *gridc),
        f'<rect x="{left}" y="22" width="{gw + 28}" height="34" fill="{bg}" stroke="{OR}" stroke-width="2.5" />',
        f'<path d="{face_s.path(tag, gs, left + 14, 46)}" fill="{OR}" />',
        f'<rect x="{left - 30}" y="74" width="16" height="172" fill="{OR}" />',
        f'<rect x="{left}" y="74" width="{tw + 56}" height="100" fill="{strip}" />',
        f'<path d="{face_b.path(title, ts, left + 28, 74 + 50 + ts * 0.36)}" fill="{strip_text}" />',
        f'<rect x="{left}" y="186" width="{sw + 48}" height="60" fill="{strip}" />',
        f'<path d="{face_s.path(sub, ss, left + 24, 186 + 30 + ss * 0.36)}" fill="{strip_text}" />',
        candles(1000, 6, mode),
        f'<rect y="{H - 6}" width="{W}" height="6" fill="{OR}" />',
        "</svg>",
    ]
    return "\n".join(parts)


def part(face_b: Face, n: int, label: str, mode: str) -> str:
    W, H = 1280, 96
    bg, fg = (INK, "#FFFFFF") if mode == "dark" else (PAPER, INK)
    cnt = f"{n:02d}/05"
    cs = 34
    cw = face_b.width(cnt, cs)
    ls = fit(face_b, label, 44, W - 80 - cw - 120)
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">',
        f'<title id="t">{cnt} {label}</title>',
        f'<rect width="{W}" height="{H}" fill="{bg}" />',
        f'<rect x="40" y="22" width="{cw + 28}" height="48" fill="{OR}" />',
        f'<path d="{face_b.path(cnt, cs, 54, 46 + cs * 0.36)}" fill="{INK}" />',
        f'<path d="{face_b.path(label, ls, 40 + cw + 28 + 26, 46 + ls * 0.36)}" fill="{fg}" />',
        f'<rect y="{H - 5}" width="{W}" height="5" fill="{OR}" />',
        "</svg>",
    ])


def arrow(x1: float, y1: float, x2: float, y2: float, color: str, dashed: bool = False, width: float = 3) -> str:
    """Straight arrow with a filled triangular head at (x2, y2)."""
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    hl, hw = 13, 7
    bx, by = x2 - hl * math.cos(a), y2 - hl * math.sin(a)
    px, py = -math.sin(a) * hw, math.cos(a) * hw
    dash = ' stroke-dasharray="7 6"' if dashed else ""
    return (f'<path d="M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="{width}"{dash} />'
            f'<path d="M{x2:.1f} {y2:.1f}L{bx + px:.1f} {by + py:.1f}L{bx - px:.1f} {by - py:.1f}Z" fill="{color}" />')


def path_diagram(face_b: Face, face_s: Face, lang: str, mode: str) -> str:
    """Seven-step snake: 01-04 left to right, down to the 05 gate, then 06-07 right to left. 05 can send you back to 04."""
    W, H = 1280, 440
    dark = mode == "dark"
    bg = INK if dark else PAPER
    card, card_line = ("#191B27", "#FFFFFF") if dark else ("#FFFFFF", INK)
    fg = "#FFFFFF" if dark else INK
    muted = "#A9ABB8" if dark else "#5A5C68"
    loop = "#C9CBD6" if dark else "#3A3C48"
    words = PATH_WORDS[lang]
    cw, ch, gap, x0 = 254, 124, 56, 48
    r1, r2 = 44, 272
    col = lambda i: x0 + i * (cw + gap)
    slots = [(col(0), r1), (col(1), r1), (col(2), r1), (col(3), r1), (col(3), r2), (col(2), r2), (col(1), r2)]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">',
        f'<title id="t">{words["title"]}</title>',
        '<desc id="d">' + "; ".join(f"{i:02d} {s[0]}: {s[1]}" for i, s in enumerate(PATH_STEPS[lang], 1)) + "</desc>",
        f'<rect width="{W}" height="{H}" fill="{bg}" />',
        grid(W, H, "#FFFFFF" if dark else INK, 0.04 if dark else 0.06),
    ]
    for i, ((x, y), (title, sub)) in enumerate(zip(slots, PATH_STEPS[lang]), 1):
        gate = i == 5
        fill = OR if gate else card
        t_col, s_col = (INK, INK) if gate else (fg, muted)
        out.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="6" fill="{fill}"'
                   + ("" if gate else f' stroke="{card_line}" stroke-opacity="{0.12 if dark else 0.14}" stroke-width="1.5"') + " />")
        num = f"{i:02d}"
        nw = face_b.width(num, 20)
        out.append(f'<rect x="{x + 20}" y="{y + 20}" width="{nw + 20}" height="30" fill="{INK if gate else OR}" />')
        out.append(f'<path d="{face_b.path(num, 20, x + 30, y + 42)}" fill="{OR if gate else INK}" />')
        ts = fit(face_b, title, 28, cw - 40)
        out.append(f'<path d="{face_b.path(title, ts, x + 20, y + 86)}" fill="{t_col}" />')
        ss = fit(face_s, sub, 18, cw - 40)
        out.append(f'<path d="{face_s.path(sub, ss, x + 20, y + 110)}" fill="{s_col}"' + (' fill-opacity="0.78"' if gate else "") + " />")
    ym1, ym2 = r1 + ch / 2, r2 + ch / 2
    for i in range(3):
        out.append(arrow(col(i) + cw + 8, ym1, col(i + 1) - 8, ym1, OR))
    for i in (3, 2):
        out.append(arrow(col(i) - 8, ym2, col(i - 1) + cw + 8, ym2, OR))
    lw = face_s.width(words["pass"], 16)
    mid = col(2) + cw + gap / 2
    out.append(f'<path d="{face_s.path(words["pass"], 16, mid - lw / 2, ym2 - 14)}" fill="{muted}" />')
    cx = col(3) + cw / 2
    out.append(arrow(cx - 40, r1 + ch + 10, cx - 40, r2 - 10, OR))
    out.append(arrow(cx + 40, r2 - 10, cx + 40, r1 + ch + 10, loop, dashed=True, width=2.5))
    fw = face_s.width(words["fail"], 16)
    out.append(f'<path d="{face_s.path(words["fail"], 16, cx + 52, (r1 + ch + r2) / 2 + 6)}" fill="{muted}" />')
    nx, ny = col(0), r2
    out.append(f'<rect x="{nx + 1}" y="{ny + 1}" width="{cw - 2}" height="{ch - 2}" rx="6" fill="none" stroke="{muted}" stroke-opacity="0.55" stroke-width="1.5" stroke-dasharray="5 5" />')
    for k, line in enumerate(words["note"]):
        f = face_b if k == 0 else face_s
        s = fit(f, line, 19, cw - 40)
        out.append(f'<path d="{f.path(line, s, nx + 20, ny + 56 + k * 30)}" fill="{fg if k == 0 else muted}" />')
    out.append(f'<rect y="{H - 6}" width="{W}" height="6" fill="{OR}" />')
    out.append("</svg>")
    return "\n".join(out)


def main() -> None:
    font = sys.argv[1]
    bold, semi = Face(font, 800), Face(font, 600)
    OUT.mkdir(exist_ok=True)
    for lang in ("tr", "en"):
        for mode in ("dark", "light"):
            (OUT / f"banner-{lang}-{mode}.svg").write_text(banner(bold, semi, lang, mode), encoding="utf-8")
            (OUT / f"path-{lang}-{mode}.svg").write_text(path_diagram(bold, semi, lang, mode), encoding="utf-8")
            for i, label in enumerate(PARTS[lang], 1):
                (OUT / f"part{i}-{lang}-{mode}.svg").write_text(part(bold, i, label, mode), encoding="utf-8")
    print("wrote", len(list(OUT.glob("*.svg"))), "svg files to", OUT)


if __name__ == "__main__":
    main()
