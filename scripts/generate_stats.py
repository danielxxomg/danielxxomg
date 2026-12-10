"""Generate Dark and Light GitHub Telemetry and Top Languages SVGs via GitHub GraphQL."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import urllib.request

from svg_utils import (
    THEMES,
    chamfer_path,
    chamfer_points,
    corner_brackets,
    escape_xml,
    render_text_path,
)

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")
EXCLUDED_LANGS = {"HTML", "CSS", "SCSS", "Less", "Markdown", "Jupyter Notebook"}
LIGHT_COLOR_MAP = {
    "#f1e05a": "#c9a800",  # Accessible JavaScript amber against light track
}


def get_token() -> str | None:
    """Resolve GitHub token from environment or local gh CLI."""
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        try:
            token = subprocess.check_output(["gh", "auth", "token"]).decode("utf-8").strip()
        except Exception:
            return None
    return token


def fetch_graphql(token: str, query: str) -> dict:
    """Execute a GraphQL query against GitHub's API."""
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query}).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "User-Agent": "danielxxomg-stats-generator",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode("utf-8"))


def compute_calendar_metrics(calendar: dict) -> tuple[int, int, list[int]]:
    """Compute active days, longest streak, and weekly totals from contributionCalendar."""
    weeks = calendar.get("weeks", [])
    days = [day for week in weeks for day in week.get("contributionDays", [])]

    active_days = sum(1 for day in days if day.get("contributionCount", 0) > 0)
    longest = 0
    current = 0
    for day in days:
        if day.get("contributionCount", 0) > 0:
            current += 1
            if current > longest:
                longest = current
        else:
            current = 0

    weekly_totals = [
        sum(day.get("contributionCount", 0) for day in week.get("contributionDays", []))
        for week in weeks[-52:]
    ]
    return active_days, longest, weekly_totals


def generate_stats_svg(data: dict, theme_name: str, output_path: str) -> None:
    """Render Dark or Light GitHub Telemetry SVG with legible mobile scale and no one-sided bars."""
    t = THEMES[theme_name]
    user = data["data"]["user"]
    contrib = user["contributionsCollection"]
    total_commits = contrib["totalCommitContributions"] + contrib["restrictedContributionsCount"]
    prs = user["pullRequests"]["totalCount"]
    contributed = user["repositoriesContributedTo"]["totalCount"]
    active_days, longest_streak, weekly_totals = compute_calendar_metrics(contrib["contributionCalendar"])

    w, h = 828, 460
    hdr_txt, _ = render_text_path("GITHUB TELEMETRY // 365D", "BigShoulders-800.ttf", 38, 66, 58, t["ink"], tracking_em=0.02)
    badge_txt, bw = render_text_path("ACTIVE", "ShareTechMono-Regular.ttf", 26, w - 48, 54, "#01f76d", align="right")
    badge_box = chamfer_path(w - 48 - bw - 48, 25, bw + 66, 42, 9)

    commits_val, _ = render_text_path(f"{total_commits:,}", "BigShoulders-800.ttf", 82, 46, 174, t["ink"])
    commits_lbl, _ = render_text_path("COMMITS (YEAR)", "ShareTechMono-Regular.ttf", 26, 46, 210, t["muted"])

    prs_val, _ = render_text_path(f"{prs:,}", "BigShoulders-800.ttf", 82, 298, 174, t["pink_ink"])
    prs_lbl, _ = render_text_path("PULL REQUESTS", "ShareTechMono-Regular.ttf", 26, 298, 210, t["muted"])

    repos_val, _ = render_text_path(f"{contributed:,}", "BigShoulders-800.ttf", 54, 532, 146, t["green_ink"])
    repos_lbl, _ = render_text_path("CONTRIBUTED REPOS", "ShareTechMono-Regular.ttf", 26, 532, 178, t["muted"])

    streak_val, _ = render_text_path(f"{longest_streak}D / {active_days}D", "BigShoulders-800.ttf", 46, 532, 232, t["ink"])
    streak_lbl, _ = render_text_path("PEAK / ACTIVE DAYS", "ShareTechMono-Regular.ttf", 26, 532, 262, t["muted"])

    cadence_lbl, _ = render_text_path("52-WEEK CADENCE", "ShareTechMono-Regular.ttf", 26, 46, 314, t["muted"])
    max_wk = max(weekly_totals) if weekly_totals else 1
    max_wk = max(max_wk, 1)
    bars_svg: list[str] = []
    chart_x, chart_y, chart_w, chart_h = 46.0, 330.0, 736.0, 88.0
    slot_w = chart_w / max(len(weekly_totals), 1)
    bar_w = max(6.0, slot_w - 4.0)

    for idx, count in enumerate(weekly_totals):
        bx = chart_x + idx * slot_w
        ratio = count / max_wk
        bh = max(4.0, ratio * chart_h)
        by = chart_y + chart_h - bh
        if count == 0:
            bar_color = t["bg_track"]
        elif ratio >= 0.65:
            bar_color = t["green"]
        elif ratio >= 0.30:
            bar_color = t["pink"]
        else:
            bar_color = t["border_strong"] if theme_name == "dark" else t["muted"]
        bars_svg.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bar_w:.1f}" height="{bh:.1f}" fill="{bar_color}" />')

    svg = f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="GitHub Telemetry: {total_commits:,} commits, {prs:,} pull requests, {contributed:,} contributed repositories">
  <polygon points="{chamfer_points(2, 2, w - 4, h - 4, 22)}" fill="{t['bg_plate']}" stroke="{t['border']}" stroke-width="2" />
  <polygon points="44,44 52,36 60,44 52,52" fill="{t['pink']}" />
  {corner_brackets(16, 16, w - 32, h - 32, t['green'], t['pink'], arm=14, stroke=2)}
  {hdr_txt}
  <line x1="46" y1="80" x2="{w - 46}" y2="80" stroke="{t['border']}" stroke-width="2" />

  <path d="{badge_box}" fill="#0b0914" />
  <circle cx="{w - 48 - bw - 28:.1f}" cy="46" r="5" fill="#01f76d" />
  {badge_txt}

  {commits_val}
  {commits_lbl}
  <line x1="274" y1="104" x2="274" y2="262" stroke="{t['border']}" stroke-width="1.5" />
  {prs_val}
  {prs_lbl}
  <line x1="508" y1="104" x2="508" y2="262" stroke="{t['border']}" stroke-width="1.5" />
  {repos_val}
  {repos_lbl}
  {streak_val}
  {streak_lbl}

  <line x1="46" y1="280" x2="{w - 46}" y2="280" stroke="{t['border']}" stroke-width="1.5" />
  {cadence_lbl}
  {"".join(bars_svg)}
</svg>"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Generated {output_path}")


def generate_languages_svg(data: dict, theme_name: str, output_path: str) -> None:
    """Render Dark or Light Top Languages SVG with legible labels and accessible bar contrast."""
    t = THEMES[theme_name]
    user = data["data"]["user"]
    lang_totals: dict[str, int] = {}
    lang_colors: dict[str, str] = {}

    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name in EXCLUDED_LANGS:
                continue
            color = edge["node"]["color"] or t["cyan"]
            lang_totals[name] = lang_totals.get(name, 0) + edge["size"]
            lang_colors[name] = color

    total_bytes = sum(lang_totals.values())
    sorted_langs = sorted(lang_totals.items(), key=lambda item: item[1], reverse=True)[:5]

    w, h = 828, 460
    hdr_txt, _ = render_text_path("TOP LANGUAGES // OWNED REPOS", "BigShoulders-800.ttf", 38, 66, 58, t["ink"], tracking_em=0.02)
    scope_txt, _ = render_text_path("NON-FORK", "ShareTechMono-Regular.ttf", 26, w - 46, 54, t["green_ink"], align="right")

    rows_svg: list[str] = []
    start_y = 114
    row_step = 64
    bar_x = 278
    bar_max_w = 396

    for idx, (name, size) in enumerate(sorted_langs):
        ry = start_y + idx * row_step
        pct = (size / total_bytes) * 100 if total_bytes > 0 else 0.0
        raw_color = lang_colors.get(name, t["cyan"]).lower()
        color = LIGHT_COLOR_MAP.get(raw_color, raw_color) if theme_name == "light" else raw_color
        fill_w = max(16.0, (pct / 100.0) * bar_max_w)

        name_svg, _ = render_text_path(name.upper(), "PublicSans-Bold.ttf", 26, 78, ry + 20, t["ink"])
        pct_svg, _ = render_text_path(f"{pct:.1f}%", "ShareTechMono-Regular.ttf", 26, w - 46, ry + 20, t["ink"], align="right")

        track_poly = chamfer_points(bar_x, ry, bar_max_w, 24, 6)
        fill_poly = chamfer_points(bar_x, ry, fill_w, 24, 6)
        bar_stroke = f' stroke="{t["border_strong"]}" stroke-width="1.2"' if theme_name == "light" else ""

        rows_svg.append(
            f'<rect x="46" y="{ry + 3}" width="18" height="18" fill="{color}" stroke="{t["border_strong"]}" stroke-width="1.2" />'
            f"{name_svg}"
            f'<polygon points="{track_poly}" fill="{t["bg_track"]}" />'
            f'<polygon points="{fill_poly}" fill="{color}"{bar_stroke} />'
            f"{pct_svg}"
        )

    svg = f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Top Languages: {escape_xml(', '.join(f'{n} {(s/total_bytes)*100:.1f}%' for n, s in sorted_langs))}">
  <polygon points="{chamfer_points(2, 2, w - 4, h - 4, 22)}" fill="{t['bg_plate']}" stroke="{t['border']}" stroke-width="2" />
  <polygon points="44,44 52,36 60,44 52,52" fill="{t['green']}" />
  {corner_brackets(16, 16, w - 32, h - 32, t['pink'], t['green'], arm=14, stroke=2)}
  {hdr_txt}
  {scope_txt}
  <line x1="46" y1="80" x2="{w - 46}" y2="80" stroke="{t['border']}" stroke-width="2" />
  {"".join(rows_svg)}
</svg>"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Generated {output_path}")


def main() -> None:
    token = get_token()
    if not token:
        print("Error: No GITHUB_TOKEN or gh CLI token available.", file=sys.stderr)
        sys.exit(1)

    query = """
    query {
      user(login: "danielxxomg") {
        name
        contributionsCollection {
          totalCommitContributions
          restrictedContributionsCount
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                date
                contributionCount
              }
            }
          }
        }
        repositoriesContributedTo(first: 1, contributionTypes: [COMMIT, ISSUE, PULL_REQUEST, REPOSITORY]) {
          totalCount
        }
        pullRequests(first: 1) {
          totalCount
        }
        repositories(first: 100, ownerAffiliations: OWNER, isFork: false) {
          totalCount
          nodes {
            name
            languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
              edges {
                size
                node {
                  name
                  color
                }
              }
            }
          }
        }
      }
    }
    """
    data = fetch_graphql(token, query)
    os.makedirs(ASSETS_DIR, exist_ok=True)
    for theme in ("dark", "light"):
        generate_stats_svg(data, theme, os.path.join(ASSETS_DIR, f"github-stats-{theme}.svg"))
        generate_languages_svg(data, theme, os.path.join(ASSETS_DIR, f"top-langs-{theme}.svg"))


if __name__ == "__main__":
    main()
