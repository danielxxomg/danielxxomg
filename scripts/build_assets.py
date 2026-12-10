"""Generate static Capri-world SVG plates and animated Capri WebP stage assets."""

from __future__ import annotations

import os
from PIL import Image, ImageDraw, ImageFont
from svg_utils import (
    FONTS_DIR,
    THEMES,
    chamfer_path,
    chamfer_points,
    corner_brackets,
    escape_xml,
    measure_text,
    render_text_path,
)

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")
CAPRI_IDLE_SRC = "/home/danielxxomg/Projects/capri-desktop/assets/readme/idle.webp"
CAPRI_MUSIC_SRC = "/home/danielxxomg/Projects/capri-desktop/assets/readme/perch-music.webp"


def _hex_rgba(hex_color: str, alpha: int = 255) -> tuple[int, int, int, int]:
    h = hex_color.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)


def _chamfer_poly_pts(x: float, y: float, w: float, h: float, c: float) -> list[tuple[float, float]]:
    return [
        (x + c, y),
        (x + w - c, y),
        (x + w, y + c),
        (x + w, y + h - c),
        (x + w - c, y + h),
        (x + c, y + h),
        (x, y + h - c),
        (x, y + c),
    ]


def build_capri_stage_webp(theme_name: str, out_path: str) -> None:
    """Composite animated Capri idle frames at full height onto a chamfered dotted stage."""
    t = THEMES[theme_name]
    w, h = 708, 520
    cut = 24

    base = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).polygon(_chamfer_poly_pts(4, 4, w - 8, h - 8, cut), fill=255)

    stage_layer = Image.new("RGBA", (w, h), _hex_rgba(t["bg_stage"]))
    sdraw = ImageDraw.Draw(stage_layer)

    dot_c = _hex_rgba(t["dot"])
    for gx in range(20, w - 16, 36):
        for gy in range(20, h - 16, 36):
            sdraw.rectangle([gx, gy, gx + 2, gy + 2], fill=dot_c)

    # Minimal floating Capri status plate (no macOS 3-dot window chrome)
    rx, ry, rw, rh, rcut = 336, 138, 342, 244, 14
    card_bg = _hex_rgba("#0b0914" if theme_name == "dark" else "#ffffff")
    card_border = _hex_rgba(t["border_strong"])
    card_pts = _chamfer_poly_pts(rx, ry, rw, rh, rcut)
    sdraw.polygon(card_pts, fill=card_bg)
    sdraw.line(card_pts + [card_pts[0]], fill=card_border, width=2)
    sdraw.rectangle([rx + 20, ry + rh - 14, rx + 132, ry + rh - 9], fill=_hex_rgba(t["green"]))

    mono_key = ImageFont.truetype(os.path.join(FONTS_DIR, "ShareTechMono-Regular.ttf"), 21)
    mono_val = ImageFont.truetype(os.path.join(FONTS_DIR, "ShareTechMono-Regular.ttf"), 24)

    hdr_c = _hex_rgba(t["green_ink"])
    ink_c = _hex_rgba(t["ink"])

    rows = [
        ("LOC", "COLOMBIA"),
        ("EDU", "UNIMINUTO"),
        ("ENV", "CACHYOS + HYPRLAND"),
        ("CMD", "RUST · TS · GO"),
    ]
    row_y = ry + 32
    for key, val in rows:
        sdraw.text((rx + 20, row_y + 2), key, font=mono_key, fill=hdr_c)
        sdraw.text((rx + 78, row_y), val, font=mono_val, fill=ink_c)
        row_y += 46

    base.paste(stage_layer, (0, 0), mask)

    bdraw = ImageDraw.Draw(base)
    outer_pts = _chamfer_poly_pts(4, 4, w - 8, h - 8, cut)
    bdraw.line(outer_pts + [outer_pts[0]], fill=_hex_rgba(t["border_strong"]), width=2)
    bdraw.line([(4, 34), (4, 4 + cut), (4 + cut, 4), (48, 4)], fill=_hex_rgba(t["green"]), width=3)
    bdraw.line([(w - 48, h - 4), (w - 4 - cut, h - 4), (w - 4, h - 4 - cut), (w - 4, h - 34)], fill=_hex_rgba(t["pink"]), width=3)

    # Full-height commanding Capri animated sprite on left
    src = Image.open(CAPRI_IDLE_SRC)
    frames: list[Image.Image] = []
    durations: list[int] = []
    target_w, target_h = 312, 498
    paste_x, paste_y = 18, 12

    for idx in range(src.n_frames):
        src.seek(idx)
        durations.append(src.info.get("duration", 125))
        sprite = src.convert("RGBA").resize((target_w, target_h), Image.Resampling.LANCZOS)
        frame = base.copy()
        frame.alpha_composite(sprite, dest=(paste_x, paste_y))
        frames.append(frame)

    frames[0].save(
        out_path,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        lossless=False,
        quality=86,
        method=4,
    )
    print(f"Generated {out_path} ({os.path.getsize(out_path) // 1024} KB, {len(frames)} frames)")


def build_capri_music_webp(theme_name: str, out_path: str) -> None:
    """Composite animated perch-music Capri onto a chamfered stage plate so her bottom sits flush on a ledge."""
    t = THEMES[theme_name]
    w, h = 216, 260
    cut = 14

    base = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).polygon(_chamfer_poly_pts(2, 2, w - 4, h - 4, cut), fill=255)

    bg_layer = Image.new("RGBA", (w, h), _hex_rgba(t["bg_stage"]))
    bdraw = ImageDraw.Draw(bg_layer)
    dot_c = _hex_rgba(t["dot"])
    for gx in range(16, w - 12, 28):
        for gy in range(16, h - 12, 28):
            bdraw.rectangle([gx, gy, gx + 2, gy + 2], fill=dot_c)

    base.paste(bg_layer, (0, 0), mask)
    odraw = ImageDraw.Draw(base)
    outer_pts = _chamfer_poly_pts(2, 2, w - 4, h - 4, cut)
    odraw.line(outer_pts + [outer_pts[0]], fill=_hex_rgba(t["border_strong"]), width=2)
    # Perch horizon bar along the bottom edge where her cropped base anchors cleanly
    odraw.rectangle([16, h - 10, w - 16, h - 4], fill=_hex_rgba(t["green"]))

    src = Image.open(CAPRI_MUSIC_SRC)
    frames: list[Image.Image] = []
    durations: list[int] = []
    target_w, target_h = 132, 258
    paste_x, paste_y = (w - target_w) // 2, h - target_h - 6

    for idx in range(src.n_frames):
        src.seek(idx)
        durations.append(src.info.get("duration", 41))
        sprite = src.convert("RGBA").resize((target_w, target_h), Image.Resampling.LANCZOS)
        frame = base.copy()
        frame.alpha_composite(sprite, dest=(paste_x, paste_y))
        frames.append(frame)

    frames[0].save(
        out_path,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        lossless=False,
        quality=84,
        method=4,
    )
    print(f"Generated {out_path} ({os.path.getsize(out_path) // 1024} KB, {len(frames)} frames)")


def build_hero_svg(theme_name: str, out_path: str) -> None:
    """Build flooded electric-pink hero plate with zero eyebrows and generous typographic scale."""
    t = THEMES[theme_name]
    w, h, cut = 948, 520, 28

    title_path, _ = render_text_path("DANIEL BELLO", "BigShoulders-800.ttf", 168, 48, 184, t["on_pink"], tracking_em=-0.01)
    title_glitch_g, _ = render_text_path("DANIEL BELLO", "BigShoulders-800.ttf", 168, 48, 184, "#01f76d", tracking_em=-0.01)
    title_glitch_w, _ = render_text_path("DANIEL BELLO", "BigShoulders-800.ttf", 168, 48, 184, "#ece8f1", tracking_em=-0.01)

    role_path, _ = render_text_path(
        "FULL-STACK SOFTWARE ENGINEER & SYSTEMS BUILDER",
        "BigShoulders-800.ttf",
        40,
        50,
        252,
        t["on_pink"],
        tracking_em=0.02,
    )
    focus_1, _ = render_text_path(
        "Resilient web platforms, offline-first IoT,",
        "PublicSans-Bold.ttf",
        28,
        50,
        318,
        t["on_pink"],
    )
    focus_2, _ = render_text_path(
        "and Rust, TypeScript & Go developer tooling.",
        "PublicSans-Bold.ttf",
        28,
        50,
        356,
        t["on_pink"],
    )

    status_txt, sw = render_text_path("OPEN TO ROLES", "BigShoulders-800.ttf", 32, 98, 444, "#01f76d", tracking_em=0.05)
    status_pill = chamfer_path(50, 402, sw + 78, 56, 12)

    notch_fill = "#0b0914" if theme_name == "dark" else "#ffffff"
    notch = f'<polygon points="736,516 782,470 944,470 944,516" fill="{notch_fill}" />'
    notch_line = f'<path d="M 736 516 L 782 470 L 944 470" fill="none" stroke="{t["green"]}" stroke-width="3" />'

    svg = f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Daniel Bello — Full-Stack Software Engineer and Systems Builder">
  <style>
    .g-one {{ opacity: 0; animation: glitchOne 7s steps(1) infinite; }}
    .g-two {{ opacity: 0; animation: glitchTwo 7s steps(1) infinite; }}
    .pulse-dot {{ animation: pulseDot 2.4s ease-in-out infinite; transform-origin: 76px 430px; }}
    @keyframes glitchOne {{
      0%, 91%, 100% {{ opacity: 0; transform: translateX(0px); }}
      92% {{ opacity: 0.9; transform: translateX(10px); }}
      93.5% {{ opacity: 0.9; transform: translateX(-14px); }}
      95% {{ opacity: 0; transform: translateX(0px); }}
    }}
    @keyframes glitchTwo {{
      0%, 92.5%, 100% {{ opacity: 0; transform: translateX(0px); }}
      93% {{ opacity: 0.85; transform: translateX(-10px); }}
      94.5% {{ opacity: 0.85; transform: translateX(8px); }}
      96% {{ opacity: 0; transform: translateX(0px); }}
    }}
    @keyframes pulseDot {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .g-one, .g-two, .pulse-dot {{ animation: none; opacity: 0; }}
      .pulse-dot {{ opacity: 1; }}
    }}
  </style>
  <defs>
    <clipPath id="sliceA"><rect x="44" y="70" width="840" height="24" /></clipPath>
    <clipPath id="sliceB"><rect x="44" y="128" width="840" height="20" /></clipPath>
  </defs>

  <path d="{chamfer_path(4, 4, w - 8, h - 8, cut)}" fill="{t['pink']}" />
  {notch}
  {notch_line}

  {title_path}
  <g class="g-one" clip-path="url(#sliceA)">{title_glitch_g}</g>
  <g class="g-two" clip-path="url(#sliceB)">{title_glitch_w}</g>

  <rect x="50" y="206" width="160" height="5" fill="#0b0914" />
  {role_path}
  {focus_1}
  {focus_2}

  <path d="{status_pill}" fill="#0b0914" />
  <circle class="pulse-dot" cx="76" cy="430" r="6" fill="#01f76d" />
  {status_txt}
</svg>"""
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg)


def build_button_svg(
    label: str,
    theme_name: str,
    out_path: str,
    primary: bool = False,
) -> None:
    """Build clickable 8-sided chamfered CTA button SVG with crisp vector arrow."""
    t = THEMES[theme_name]
    clean_label = label.replace(" ↗", "").strip()
    txt_w = measure_text(clean_label, "BigShoulders-800.ttf", 30, tracking_em=0.05)
    arrow_space = 26
    pad_x = 34
    w = max(144, int(round(txt_w + arrow_space + pad_x * 2)))
    h = 76
    cut = 14

    if primary:
        fill = "#01f76d" if theme_name == "dark" else "#0b0914"
        ink = "#0b0914" if theme_name == "dark" else "#01f76d"
        border = "#01f76d" if theme_name == "dark" else "#0b0914"
        accent = t["pink"]
    else:
        fill = t["bg_plate"]
        ink = t["ink"]
        border = t["border_strong"]
        accent = t["green"] if theme_name == "dark" else t["pink"]

    start_x = (w - (txt_w + arrow_space)) / 2
    txt_svg, _ = render_text_path(clean_label, "BigShoulders-800.ttf", 30, start_x, 49, ink, align="left", tracking_em=0.05)
    ax = start_x + txt_w + 12
    arrow_svg = f'<path d="M {ax:.1f} 45 L {ax + 12:.1f} 33 M {ax + 3:.1f} 33 L {ax + 12:.1f} 33 L {ax + 12:.1f} 42" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="square" />'

    svg = f"""<svg width="{w // 2}" height="{h // 2}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{escape_xml(clean_label)}">
  <polygon points="{chamfer_points(2, 2, w - 4, h - 4, cut)}" fill="{fill}" stroke="{border}" stroke-width="3" />
  <path d="M {w - 28} {h - 2} L {w - 2 - cut} {h - 2} L {w - 2} {h - 2 - cut} L {w - 2} {h - 28}" fill="none" stroke="{accent}" stroke-width="4" />
  {txt_svg}
  {arrow_svg}
</svg>"""
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg)


def build_section_header_svg(title: str, tag: str, theme_name: str, out_path: str) -> None:
    """Build unboxed Capri typographic section header at uniform 30px title and >=23px mobile-safe tag."""
    t = THEMES[theme_name]
    w, h = 720, 44
    tag_size = 23
    tag_svg, gw = render_text_path(tag, "ShareTechMono-Regular.ttf", tag_size, w - 18, 30, t["green_ink"], align="right")
    badge_pad_x = 14
    badge_w = gw + badge_pad_x * 2
    badge_left = w - 4 - badge_w

    title_size = 30
    title_svg, tw = render_text_path(title, "BigShoulders-800.ttf", title_size, 34, 33, t["ink"], tracking_em=0.02)
    assert 34 + tw + 16 <= badge_left, f"Section header collision for {title!r}"

    line_x1 = 34 + tw + 16
    line_x2 = badge_left - 14
    line_svg = (
        f'<line x1="{line_x1:.1f}" y1="23" x2="{line_x2:.1f}" y2="23" stroke="{t["border"]}" stroke-width="1.5" />'
        if line_x2 - line_x1 >= 16
        else ""
    )
    badge_box = chamfer_path(badge_left, 6, badge_w, 32, 6)

    svg = f"""<svg width="100%" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{escape_xml(title)}">
  <polygon points="4,23 13,14 22,23 13,32" fill="{t['pink']}" />
  {title_svg}
  {line_svg}
  <path d="{badge_box}" fill="{t['bg_plate']}" stroke="{t['border']}" stroke-width="1.5" />
  {tag_svg}
</svg>"""
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg)


def build_project_banner_svg(
    title: str,
    subtitle: str,
    stack: str,
    theme_name: str,
    out_path: str,
    accent: str = "green",
) -> None:
    """Build two-row chamfered flagship project header plate with uniform 34px title and >=23px metadata."""
    t = THEMES[theme_name]
    w, h = 720, 106
    accent_color = t["green_ink"] if accent == "green" else t["pink_ink"]
    badge_stroke = t["green"] if accent == "green" else t["pink"]

    stack_txt, sw = render_text_path(stack, "ShareTechMono-Regular.ttf", 23, w - 34, 42, accent_color, align="right")
    badge_left = w - 34 - sw - 16
    badge_w = sw + 32
    stack_box = chamfer_path(badge_left, 15, badge_w, 36, 7)

    title_size = 34
    title_svg, tw = render_text_path(title, "BigShoulders-800.ttf", title_size, 22, 44, t["ink"], tracking_em=0.02)
    assert 22 + tw + 16 <= badge_left, f"Project header collision for {title!r}"

    sub_svg, sub_w = render_text_path(subtitle, "PublicSans-SemiBold.ttf", 23, 22, 84, t["muted"])
    assert 22 + sub_w <= w - 24, f"Project subtitle overflow for {subtitle!r}"

    svg = f"""<svg width="100%" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{escape_xml(title)} — {escape_xml(subtitle)}">
  <polygon points="{chamfer_points(2, 2, w - 4, h - 4, 12)}" fill="{t['bg_plate']}" stroke="{t['border']}" stroke-width="1.5" />
  {corner_brackets(10, 10, w - 20, h - 20, t['green'], t['pink'], arm=12, stroke=2)}
  {title_svg}
  <path d="{stack_box}" fill="{t['bg_surface']}" stroke="{badge_stroke}" stroke-width="1.5" />
  {stack_txt}
  {sub_svg}
</svg>"""
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg)


def build_pill_svg(label: str, theme_name: str, out_path: str, accent: bool = False) -> None:
    """Build compact chamfered clickable link pill SVG with high contrast and vector arrow."""
    t = THEMES[theme_name]
    clean_label = label.replace(" ↗", "").strip()
    txt_w = measure_text(clean_label, "BigShoulders-800.ttf", 24, tracking_em=0.05)
    arrow_space = 22
    pad_x = 22
    w = max(120, int(round(txt_w + arrow_space + pad_x * 2)))
    h = 54
    cut = 10

    if accent:
        fill = "#01f76d" if theme_name == "dark" else "#0b0914"
        ink = "#0b0914" if theme_name == "dark" else "#01f76d"
        border = "#01f76d" if theme_name == "dark" else "#0b0914"
    else:
        fill = t["bg_surface"]
        ink = t["ink"]
        border = t["border_strong"]

    start_x = (w - (txt_w + arrow_space)) / 2
    txt_svg, _ = render_text_path(clean_label, "BigShoulders-800.ttf", 24, start_x, 36, ink, align="left", tracking_em=0.05)
    ax = start_x + txt_w + 10
    arrow_svg = f'<path d="M {ax:.1f} 33 L {ax + 9:.1f} 24 M {ax + 2:.1f} 24 L {ax + 9:.1f} 24 L {ax + 9:.1f} 31" fill="none" stroke="{ink}" stroke-width="2.5" stroke-linecap="square" />'
    svg = f"""<svg width="{w // 2}" height="{h // 2}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{escape_xml(clean_label)}">
  <polygon points="{chamfer_points(2, 2, w - 4, h - 4, cut)}" fill="{fill}" stroke="{border}" stroke-width="2" />
  {txt_svg}
  {arrow_svg}
</svg>"""
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg)


def main() -> None:
    os.makedirs(ASSETS_DIR, exist_ok=True)
    for theme in ("dark", "light"):
        build_capri_stage_webp(theme, os.path.join(ASSETS_DIR, f"capri-stage-{theme}.webp"))
        build_capri_music_webp(theme, os.path.join(ASSETS_DIR, f"capri-music-{theme}.webp"))
        build_hero_svg(theme, os.path.join(ASSETS_DIR, f"hero-{theme}.svg"))

        build_button_svg("PORTFOLIO · DANIELBELLO.APP ↗", theme, os.path.join(ASSETS_DIR, f"btn-portfolio-{theme}.svg"), primary=True)
        build_button_svg("EMAIL ↗", theme, os.path.join(ASSETS_DIR, f"btn-email-{theme}.svg"))
        build_button_svg("LINKEDIN ↗", theme, os.path.join(ASSETS_DIR, f"btn-linkedin-{theme}.svg"))
        build_button_svg("INSTAGRAM ↗", theme, os.path.join(ASSETS_DIR, f"btn-instagram-{theme}.svg"))

        build_section_header_svg("FEATURED PRODUCTION SYSTEMS", "VERIFIED REPOS", theme, os.path.join(ASSETS_DIR, f"sec-flagship-{theme}.svg"))
        build_section_header_svg("SYSTEMS, CLI & AGENTIC TOOLING", "CLI · MCP · QML", theme, os.path.join(ASSETS_DIR, f"sec-tooling-{theme}.svg"))
        build_section_header_svg("TECHNICAL STACK", "CAPABILITIES", theme, os.path.join(ASSETS_DIR, f"sec-stack-{theme}.svg"))
        build_section_header_svg("ENGINEERING TELEMETRY", "GRAPHQL", theme, os.path.join(ASSETS_DIR, f"sec-telemetry-{theme}.svg"))
        build_section_header_svg("NOW PLAYING", "YOUTUBE MUSIC", theme, os.path.join(ASSETS_DIR, f"sec-nowplaying-{theme}.svg"))

        build_project_banner_svg("JUMPING PARK", "Digital Consent Platform for Commercial Kiosks", "NEXT.JS 16 · BUN · FIREBASE", theme, os.path.join(ASSETS_DIR, f"proj-jumping-{theme}.svg"), accent="green")
        build_project_banner_svg("LOTEVIVO", "Riego Inteligente · Offline-First Smart Irrigation PWA & IoT", "TS · NEXT.JS · ARDUINO", theme, os.path.join(ASSETS_DIR, f"proj-lotevivo-{theme}.svg"), accent="pink")
        build_project_banner_svg("NEBULOSABOT", "Multi-Server Discord Platform in Rust", "RUST · TWILIGHT · TURSO", theme, os.path.join(ASSETS_DIR, f"proj-nebulosa-{theme}.svg"), accent="green")

        build_pill_svg("LIVE APP ↗", theme, os.path.join(ASSETS_DIR, f"pill-live-{theme}.svg"), accent=True)
        build_pill_svg("SOURCE REPO ↗", theme, os.path.join(ASSETS_DIR, f"pill-repo-{theme}.svg"))
        build_pill_svg("CASE STUDY ↗", theme, os.path.join(ASSETS_DIR, f"pill-casestudy-{theme}.svg"))
        build_pill_svg("HARDWARE DOCS ↗", theme, os.path.join(ASSETS_DIR, f"pill-hardware-{theme}.svg"))
        build_pill_svg("ARCHITECTURE DOCS ↗", theme, os.path.join(ASSETS_DIR, f"pill-docs-{theme}.svg"))

    print("Static Capri assets generated successfully.")


if __name__ == "__main__":
    main()
