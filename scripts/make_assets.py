"""Build the README's brand SVGs (banner + five part strips, dark and light, Turkish and English).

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


def main() -> None:
    font = sys.argv[1]
    bold, semi = Face(font, 800), Face(font, 600)
    OUT.mkdir(exist_ok=True)
    for lang in ("tr", "en"):
        for mode in ("dark", "light"):
            (OUT / f"banner-{lang}-{mode}.svg").write_text(banner(bold, semi, lang, mode), encoding="utf-8")
            for i, label in enumerate(PARTS[lang], 1):
                (OUT / f"part{i}-{lang}-{mode}.svg").write_text(part(bold, i, label, mode), encoding="utf-8")
    print("wrote", len(list(OUT.glob("*.svg"))), "svg files to", OUT)


if __name__ == "__main__":
    main()
