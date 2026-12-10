"""Shared vector typography, theme tokens, and chamfered geometry helpers for profile SVGs."""

from __future__ import annotations

import os
from functools import lru_cache
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONTS_DIR = os.path.join(os.path.dirname(__file__), "..", "assets", "fonts")

THEMES: dict[str, dict[str, str]] = {
    "dark": {
        "bg_plate": "#120e19",
        "bg_surface": "#1b1622",
        "bg_stage": "#150f1d",
        "bg_track": "#272030",
        "border": "#342a42",
        "border_strong": "#55456d",
        "ink": "#ece8f1",
        "muted": "#b4adc0",
        "pink": "#fd004f",
        "pink_ink": "#ff5c8d",
        "on_pink": "#0b0914",
        "green": "#01f76d",
        "green_ink": "#01f76d",
        "on_green": "#0b0914",
        "cyan": "#3ad6eb",
        "dot": "#2d2439",
    },
    "light": {
        "bg_plate": "#f4f1f8",
        "bg_surface": "#ebe6f3",
        "bg_stage": "#ede8f5",
        "bg_track": "#d8d0e5",
        "border": "#272030",
        "border_strong": "#120e19",
        "ink": "#0b0914",
        "muted": "#453c54",
        "pink": "#fd004f",
        "pink_ink": "#b80038",
        "on_pink": "#0b0914",
        "green": "#007a36",
        "green_ink": "#00692e",
        "on_green": "#ffffff",
        "cyan": "#006275",
        "dot": "#c7bdd8",
    },
}


def chamfer_points(x: float, y: float, w: float, h: float, cut: float) -> str:
    """Return polygon points string for an 8-sided 45-degree chamfered rectangle."""
    c = min(cut, w / 2, h / 2)
    pts = [
        (x + c, y),
        (x + w - c, y),
        (x + w, y + c),
        (x + w, y + h - c),
        (x + w - c, y + h),
        (x + c, y + h),
        (x, y + h - c),
        (x, y + c),
    ]
    return " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)


def chamfer_path(x: float, y: float, w: float, h: float, cut: float) -> str:
    """Return SVG path string for an 8-sided 45-degree chamfered rectangle."""
    c = min(cut, w / 2, h / 2)
    pts = [
        (x + c, y),
        (x + w - c, y),
        (x + w, y + c),
        (x + w, y + h - c),
        (x + w - c, y + h),
        (x + c, y + h),
        (x, y + h - c),
        (x, y + c),
    ]
    head = f"M {pts[0][0]:.1f} {pts[0][1]:.1f}"
    body = " ".join(f"L {px:.1f} {py:.1f}" for px, py in pts[1:])
    return f"{head} {body} Z"


def escape_xml(text: str) -> str:
    """Escape XML entities for SVG title/desc/aria text."""
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


@lru_cache(maxsize=8)
def _load_font(font_filename: str) -> tuple[TTFont, object, dict[int, str], object, int]:
    """Load and cache a TTF font, its glyph set, cmap, hmtx, and unitsPerEm."""
    path = os.path.join(FONTS_DIR, font_filename)
    font = TTFont(path)
    return font, font.getGlyphSet(), font.getBestCmap(), font["hmtx"], font["head"].unitsPerEm


def measure_text(
    text: str,
    font_filename: str,
    size_px: float,
    tracking_em: float = 0.0,
) -> float:
    """Return rendered pixel width for a string in the given TTF font."""
    _, _, cmap, hmtx, upem = _load_font(font_filename)
    scale = size_px / upem
    tracking_px = size_px * tracking_em
    total = 0.0
    for idx, ch in enumerate(text):
        code = ord(ch)
        glyph_name = cmap.get(code) or cmap.get(ord(" ")) or ".notdef"
        total += hmtx[glyph_name][0] * scale
        if idx < len(text) - 1:
            total += tracking_px
    return total


def render_text_path(
    text: str,
    font_filename: str,
    size_px: float,
    x: float,
    y: float,
    fill: str,
    align: str = "left",
    tracking_em: float = 0.0,
    opacity: float | None = None,
    extra_attrs: str = "",
) -> tuple[str, float]:
    """Convert text into an exact SVG <path> using fontTools outlines."""
    _, glyph_set, cmap, hmtx, upem = _load_font(font_filename)
    scale = size_px / upem
    tracking_px = size_px * tracking_em
    total_w = measure_text(text, font_filename, size_px, tracking_em)

    if align == "center":
        cur_x = x - total_w / 2.0
    elif align == "right":
        cur_x = x - total_w
    else:
        cur_x = x

    commands: list[str] = []
    for idx, ch in enumerate(text):
        code = ord(ch)
        glyph_name = cmap.get(code) or cmap.get(ord(" ")) or ".notdef"
        pen = SVGPathPen(glyph_set)
        tpen = TransformPen(pen, (scale, 0, 0, -scale, cur_x, y))
        glyph_set[glyph_name].draw(tpen)
        cmd = pen.getCommands()
        if cmd:
            commands.append(cmd)
        cur_x += hmtx[glyph_name][0] * scale
        if idx < len(text) - 1:
            cur_x += tracking_px

    d_attr = " ".join(commands)
    op_attr = f' opacity="{opacity}"' if opacity is not None else ""
    extra = f" {extra_attrs.strip()}" if extra_attrs.strip() else ""
    if not d_attr:
        return "", total_w
    return f'<path d="{d_attr}" fill="{fill}"{op_attr}{extra} />', total_w


def corner_brackets(
    x: float,
    y: float,
    w: float,
    h: float,
    color_tl: str,
    color_br: str,
    arm: float = 12.0,
    stroke: float = 2.0,
) -> str:
    """Render minimal top-left and bottom-right L-brackets matching cyber telemetry plates."""
    return (
        f'<path d="M {x:.1f} {y + arm:.1f} L {x:.1f} {y:.1f} L {x + arm:.1f} {y:.1f}" '
        f'fill="none" stroke="{color_tl}" stroke-width="{stroke}" />'
        f'<path d="M {x + w - arm:.1f} {y + h:.1f} L {x + w:.1f} {y + h:.1f} L {x + w:.1f} {y + h - arm:.1f}" '
        f'fill="none" stroke="{color_br}" stroke-width="{stroke}" />'
    )
