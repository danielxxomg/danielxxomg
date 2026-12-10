---
name: "Capri Neon-Arcade"
description: "Dual-theme chamfered cyberpunk arcade design system for danielxxomg's GitHub Profile README, pairing animated Capri stages with font-path SVGs and live GraphQL telemetry."
colors:
  dark-canvas-ground: "#0b0914"
  dark-plate: "#120e19"
  dark-stage: "#150f1d"
  dark-surface: "#1b1622"
  dark-track: "#272030"
  dark-dot: "#2d2439"
  dark-border: "#342a42"
  dark-border-strong: "#55456d"
  dark-ink: "#ece8f1"
  dark-muted: "#b4adc0"
  dark-pink: "#fd004f"
  dark-pink-ink: "#ff5c8d"
  dark-green: "#01f76d"
  dark-cyan: "#3ad6eb"
  light-canvas-ground: "#ffffff"
  light-plate: "#f4f1f8"
  light-stage: "#ede8f5"
  light-surface: "#ebe6f3"
  light-track: "#d8d0e5"
  light-dot: "#c7bdd8"
  light-border: "#272030"
  light-border-strong: "#120e19"
  light-ink: "#0b0914"
  light-muted: "#453c54"
  light-pink: "#fd004f"
  light-pink-ink: "#b80038"
  light-green: "#007a36"
  light-green-ink: "#00692e"
  light-cyan: "#006275"
  light-amber-js: "#c9a800"
  host-github-dark: "#0d1117"
  host-github-light: "#ffffff"
typography:
  display:
    fontFamily: "'Big Shoulders', sans-serif"
    fontSize: "84px"
    fontWeight: 800
    lineHeight: 1.0
    letterSpacing: "-0.01em"
  headline:
    fontFamily: "'Big Shoulders', sans-serif"
    fontSize: "20px"
    fontWeight: 800
    lineHeight: 1.15
    letterSpacing: "0.02em"
  title:
    fontFamily: "'Big Shoulders', sans-serif"
    fontSize: "42px"
    fontWeight: 800
    lineHeight: 1.0
    letterSpacing: "0em"
  body:
    fontFamily: "'Public Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
    fontSize: "14px"
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: "0em"
  label:
    fontFamily: "'Share Tech Mono', ui-monospace, SFMono-Regular, Menlo, monospace"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: "0.04em"
  markdown-body:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: "0em"
rounded:
  none: "0px"
  host-frame: "6px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "36px"
  container: "846px"
components:
  hero-plate:
    backgroundColor: "{colors.dark-pink}"
    textColor: "{colors.dark-canvas-ground}"
    typography: "{typography.display}"
    rounded: "{rounded.none}"
    padding: "24px"
    height: "260px"
    width: "474px"
  capri-stage:
    backgroundColor: "{colors.dark-stage}"
    textColor: "{colors.dark-ink}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "16px"
    height: "260px"
    width: "354px"
  button-primary:
    backgroundColor: "{colors.dark-green}"
    textColor: "{colors.dark-canvas-ground}"
    typography: "{typography.headline}"
    rounded: "{rounded.none}"
    padding: "8px 17px"
    height: "38px"
  button-secondary:
    backgroundColor: "{colors.dark-plate}"
    textColor: "{colors.dark-ink}"
    typography: "{typography.headline}"
    rounded: "{rounded.none}"
    padding: "8px 17px"
    height: "38px"
  pill-accent:
    backgroundColor: "{colors.dark-green}"
    textColor: "{colors.dark-canvas-ground}"
    typography: "{typography.headline}"
    rounded: "{rounded.none}"
    padding: "6px 11px"
    height: "27px"
  pill-surface:
    backgroundColor: "{colors.dark-surface}"
    textColor: "{colors.dark-ink}"
    typography: "{typography.headline}"
    rounded: "{rounded.none}"
    padding: "6px 11px"
    height: "27px"
  section-header:
    backgroundColor: "{colors.host-github-dark}"
    textColor: "{colors.dark-ink}"
    typography: "{typography.headline}"
    rounded: "{rounded.none}"
    padding: "6px 4px"
    height: "44px"
  project-banner:
    backgroundColor: "{colors.dark-plate}"
    textColor: "{colors.dark-ink}"
    typography: "{typography.headline}"
    rounded: "{rounded.none}"
    padding: "16px 22px"
    height: "106px"
  telemetry-card:
    backgroundColor: "{colors.dark-plate}"
    textColor: "{colors.dark-ink}"
    typography: "{typography.title}"
    rounded: "{rounded.none}"
    padding: "24px"
    height: "230px"
    width: "414px"
---

# Design System: Capri Neon-Arcade

## Overview

**Creative North Star: "The Animated Arcade Command Stage"**

Capri Neon-Arcade translates the character-driven world of `capriai.app` and `lachydotmcg/capri-desktop` into a GitHub-sanitized Profile README engineered to read in under ten seconds for hiring managers while holding technical depth for senior peers. Because GitHub strips custom `<style>`, `<script>`, CSS grid, and `@media` queries from `README.md`, every typographic plate, chamfered card, and animated stage is pre-compiled by first-party Python tooling (`scripts/svg_utils.py`, `scripts/build_assets.py`, and `scripts/generate_stats.py`) into dual-theme `<picture>` SVG and animated WebP assets, while prose, architecture bullets, and the 4-layer capability table render in native GitHub Primer Markdown.

The shipped build sharpened the original direction brief (`readme-md.md`) by refining raw surface seams and stripping redundant ornament. Instead of placing bare `perch-music.webp` directly on the footer canvas, the generator composites it onto chamfered dotted stage plates (`capri-music-dark.webp` and `capri-music-light.webp`) with a signal-green perch floor ledge so the sprite sits flush at matching `130px` height beside the external `Now Playing` card. The build also intentionally omitted the `GITHUB // @DANIELXXOMG` hero eyebrow, duplicate internal hero CTAs (routing hero clicks to `https://danielbello.app` and keeping primary/secondary actions in a dedicated button bar directly beneath), left vertical accent bars on headers, and decorative macOS 3-dot window chrome on the stage readout card.

Animated Capri sprites (`idle.webp` and `perch-music.webp`) are used under the PolyForm Noncommercial License 1.0.0 (`Copyright 2026 Lachy`, sourced from `lachydotmcg/capri-desktop` and documented in `THIRD_PARTY_NOTICES.md`).

**Key Characteristics:**
- Flooded electric pink (`#fd004f`) hero command plate paired against deep obsidian (`#0b0914`) ink and animated Capri WebP sprites (`354x260` stage, `108x130` footer perch)
- Strict dual-theme parity via `<picture>` `prefers-color-scheme` branching against GitHub Dark (`#0d1117`) and Light (`#ffffff`) host canvases
- 8-sided 45° octagonal chamfer geometry (`0px` circular border radius) framed by opposing green/pink L-brackets and flat tonal plane contrast without drop shadows
- SIL OFL typography (`Big Shoulders 800`, `Public Sans`, `Share Tech Mono`) compiled directly into crisp SVG `<path>` outlines via `fontTools` so GitHub's `camo.githubusercontent.com` proxy never falls back to system fonts
- Wrap-first single-row desktop geometry (`354 + 474 = 828` hero pair, `414 + 414 = 828` telemetry pair) that stacks cleanly to a single column on `390px` mobile without layout `<table>`s

## Colors

The palette pairs an obsidian/plum dark architecture and lavender-tinted light architecture with high-energy electric pink and cyber signal green accents, darkening interactive ink registers in Light mode to preserve WCAG AA legibility.

### Primary
- **Electric Pink Flood** (`#fd004f` in Dark and Light): Dominates the hero plate background, section header diamond markers, bottom-right secondary corner brackets, and mid-tier (`>= 30%`) cadence bars.
- **Neon Pink Ink** (`#ff5c8d` in Dark / `#b80038` in Light): High-contrast editorial pink reserved for text and numeric readouts on neutral plates (Pull Requests count and pink-accented project stack badges), darkened in Light mode to `#b80038` against `#f4f1f8` and `#ebe6f3`.

### Secondary
- **Cyber Signal Green** (`#01f76d` in Dark / `#007a36` in Light): Marks live availability, active telemetry dots, primary dark CTA fills, hero cutout seam outlines, perch floor bars, top-left corner brackets, and peak (`>= 65%`) contribution bars; darkened to `#007a36` for Light structural strokes and bars.
- **Signal Green Ink** (`#01f76d` in Dark / `#00692e` in Light): Used for monospace metadata tags (`VERIFIED REPOS`, `LOC`/`EDU`/`ENV`/`CMD` keys, `NON-FORK`, `CONTRIBUTED REPOS`, and green stack chips), shifting to deep forest `#00692e` on Light surfaces.

### Tertiary
- **Telemetry Cyan** (`#3ad6eb` in Dark / `#006275` in Light): Fallback language bar and swatch fill when GitHub GraphQL omits a repository language color.
- **Accessible JS Amber** (`#c9a800` in Light only via `LIGHT_COLOR_MAP`): Replaces GitHub's bright `#f1e05a` JavaScript bar color in Light mode so filled language bars maintain crisp legibility against `#d8d0e5` tracks and `#f4f1f8` plates.

### Neutral
- **Dark Canvas Ground** (`#0b0914`): Deepest obsidian ground used for hero `on_pink` and dark `on_green` ink, dark hero notch cutout, floating stage telemetry card fill, `OPEN TO ROLES` and `ACTIVE` badge backings, and Light-mode primary CTA button/pill fills (`#0b0914` background with `#01f76d` text).
- **Dark Plate** (`#120e19`): Primary container fill (`bg_plate`) for dark project banners, telemetry cards, secondary CTA buttons, and section tag pills.
- **Dark Stage** (`#150f1d`): Animated Capri WebP backdrop (`bg_stage`) supporting the 2x2px dot grid matrix.
- **Dark Surface** (`#1b1622`): Elevated inner surface (`bg_surface`) for project stack tag badges and compact secondary link pills.
- **Dark Track & Dot Grid** (`#272030` track / `#2d2439` dot): Inactive bar tracks, zero-contribution cadence bars, and subtle `2x2px` stage dot matrices.
- **Dark Structural Borders** (`#342a42` standard / `#55456d` strong): Standard `1.5px–2px` plate borders and telemetry dividers (`#342a42`), and high-emphasis perimeter strokes on stages, buttons, pills, swatches, and low-activity (`< 30%`) cadence bars (`#55456d`).
- **Dark Ink & Muted** (`#ece8f1` ink / `#b4adc0` muted): Primary high-contrast off-white plate ink plus secondary white hero glitch flash (`#ece8f1`), paired with lavender-grey secondary copy (`#b4adc0`).
- **Light Canvas Ground** (`#ffffff`): Pure white used for light hero cutout notch fill, floating light stage telemetry card fill, and `on_green` text where applicable.
- **Light Plate & Surface** (`#f4f1f8` plate / `#ebe6f3` surface): Soft cool-lavender plate containers (`#f4f1f8`) and elevated inner stack chips/pills (`#ebe6f3`).
- **Light Stage, Track & Dot Grid** (`#ede8f5` stage / `#d8d0e5` track / `#c7bdd8` dot): Light dotted stage backdrop, inactive bar track, and subtle `2x2px` grid dots.
- **Light Structural Borders** (`#272030` standard / `#120e19` strong): Inverted high-definition plum (`#272030`) and obsidian (`#120e19`) strokes framing light plates, stages, buttons, pills, and `1.2px` language bar outlines.
- **Light Ink & Muted** (`#0b0914` ink / `#453c54` muted): Obsidian primary plate ink paired with deep plum-slate secondary descriptions and metric captions.
- **GitHub Primer Host Canvases** (`#0d1117` dark / `#ffffff` light): Native GitHub `.markdown-body` background surfaces (`#30363d` dark / `#d0d7de` light rule borders, `#58a6ff` / `#0969da` text links, `#161b22` / `#f6f8fa` table zebra rows and inline `<code>` fills).

### Named Rules
**The Dual-Canvas Inversion Rule.** Every generated SVG and animated WebP ships as a paired `-dark` and `-light` artifact selected via `<picture>` `prefers-color-scheme` media sources so plates blend into GitHub Dark (`#0d1117`) and Light (`#ffffff`) canvases without dark stickers floating on white pages.

**The Dark-Ground Hero Flood Rule.** Text placed over `#fd004f` electric pink or `#01f76d` signal green always uses `#0b0914` obsidian ink rather than white, preserving high contrast across both Dark and Light variants.

**The Accessible Light-Ink Shift Rule.** Neon dark-mode accents (`#01f76d`, `#ff5c8d`, `#3ad6eb`, `#f1e05a`) never appear directly as text or thin bars on `#f4f1f8` / `#ebe6f3` light plates; they step down to `#00692e` / `#007a36`, `#b80038`, `#006275`, and `#c9a800`.

## Typography

**Display Font:** `Big Shoulders` (`BigShoulders-800.ttf`, Weight 800, SIL OFL) — compiled to SVG `<path>` outlines via `fontTools`
**Body Font:** `Public Sans` (`PublicSans-Regular.ttf`, `PublicSans-SemiBold.ttf`, `PublicSans-Bold.ttf`, SIL OFL) for SVG cards; GitHub Primer system sans (`-apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif`) for Markdown prose and tables
**Label/Mono Font:** `Share Tech Mono` (`ShareTechMono-Regular.ttf`, Regular, SIL OFL) for telemetry keys, stack chips, and stage readouts; `ui-monospace, SFMono-Regular, Menlo, monospace` for inline Markdown code tags

**Character:** Compressed extra-bold industrial display heads (`Big Shoulders 800`) create unmistakable arcade poster authority against clean geometric humanist copy (`Public Sans`) and crisp terminal telemetry (`Share Tech Mono`).

### Hierarchy
- **Display** (`Big Shoulders 800`, `84px` CSS from `168` SVG units @ 2x, line-height `1.0`, tracking `-0.01em`): Hero identity title (`DANIEL BELLO`) on the flooded pink plate, layered with dual `clipPath` horizontal glitch slices.
- **Headline** (`Big Shoulders 800`, `16px–20px` CSS from `30–40` SVG units, line-height `1.15`, tracking `+0.02em` to `+0.05em`): Hero role subtitle (`40` SVG units / `20px` CSS), section headers (uniform `30` SVG units), project banner titles (uniform `34` SVG units across `JUMPING PARK`, `LOTEVIVO`, and `NEBULOSABOT`), telemetry card titles (`38` SVG units / `19px` CSS), CTA buttons (`30` SVG units / `15px` CSS), and link pills (`24` SVG units / `12px` CSS).
- **Title** (`Big Shoulders 800`, `23px–41px` CSS from `46–82` SVG units @ 2x, line-height `1.0`): High-impact KPI numerals (`COMMITS (YEAR)` and `PULL REQUESTS` at `82` SVG units / `41px` CSS; `CONTRIBUTED REPOS` at `54` / `27px`; `PEAK / ACTIVE DAYS` at `46` / `23px`).
- **Body** (`Public Sans SemiBold / Bold`, `11.5px–14px` CSS from `23–28` SVG units): Hero two-line focus summary (`PublicSans-Bold` `28` SVG units / `14px` CSS), Top Languages uppercase labels (`PublicSans-Bold` `26` SVG units / `13px` CSS), and flagship project banner subtitles (`PublicSans-SemiBold` `23` SVG units / `~10.9px` mobile floor at `720` viewBox).
- **Label** (`Share Tech Mono Regular`, `10.5px–13px` CSS from `21–26` SVG units, tracking `+0.04em`): Stage `LOC`/`EDU`/`ENV`/`CMD` readouts (`21` keys / `24` values), section header badges (`23`), project stack chips (`23`), telemetry metric captions & badges (`26` — `~10.7px` at `340px` mobile width), and Top Languages percentages & `NON-FORK` scope tag (`26`).
- **Markdown Prose & Code** (GitHub Primer Sans `16px` / `400` / `1.5` line-height, Mono `85%`, `<sub>` colophon `80%`): Architecture bullet points, 4-layer stack matrix, and footer PolyForm / SIL OFL attribution.

### Named Rules
**The Vector-Baked Typography Rule.** Every SVG asset converts text glyphs into exact vector `<path>` geometry at build time using `fontTools.pens.svgPathPen`, guaranteeing pixel-exact `Big Shoulders`, `Public Sans`, and `Share Tech Mono` rendering across GitHub's `camo` image proxy without external font loading.

**The Mobile Legibility Floor Rule.** Full-width section headers and project banners standardize on a `720px` SVG `viewBox` with `>= 23px` subtitle/tag text (`>= 10.8px` rendered), while half-width `828px` telemetry cards enforce `>= 26px` label typography (`>= 10.7px` rendered), clearing `10px` everywhere inside a `340px` mobile column.

## Layout

The entire profile lives inside GitHub's `.markdown-body` container (`896px` max-width, `24px` desktop padding yielding `846px` usable inner width; `16px` padding yielding `~340–358px` inner width on `390px` mobile viewports). Because GitHub strips CSS flex/grid and `@media` styles from `README.md`, side-by-side desktop compositions rely strictly on inline `<picture>` pairs sized to fit within `846px` (`<= 828px` combined width) so browsers automatically wrap them into centered single-column stacks on narrow viewports with zero multi-column HTML layout `<table>`s.

- **Cohesive Hero & Action Cluster (`<h1 align="center">`):** Pairs the `354px`-wide animated Capri stage (`708x520` native WebP -> `354x260` CSS) beside the `474px`-wide hero plate (`948x520` native SVG -> `474x260` CSS, `828px` combined), followed directly below a `<br><br>` inside the same `<h1>` container by the centered `height="38"` CTA strip (`PORTFOLIO · DANIELBELLO.APP`, `EMAIL`, `LINKEDIN`, `INSTAGRAM`). Grouping both rows keeps GitHub Primer's native `1px` `h1` hairline cleanly at the bottom boundary of the header rather than severing the hero from its primary buttons.
- **Section Rhythm:** `16px` Markdown vertical rhythm (`24px` section heading margins) framed by unboxed `720x44` `<h2>` SVGs paired with GitHub Primer's native `1px` heading underlines.
- **Flagship Project Stack:** Full-width `720x106` project banners inside `<h3>` headings followed by concise `Problem:` / `Architecture:` bullet pairs and `27px`-tall link pill rows (`LIVE APP`, `SOURCE REPO`, `CASE STUDY` / `HARDWARE DOCS` / `ARCHITECTURE DOCS`).
- **Telemetry Split Pair (`<p align="center">`):** `414px` GitHub Telemetry card + `414px` Top Languages card (`828x460` native SVGs -> `414x230` CSS each, `828px` total), wrapping cleanly one over the other on `390px` mobile.
- **Footer Audio Pair (`<p align="center">`):** `108px`-wide `capri-music` animated WebP (`216x260` -> `108x130` CSS) paired beside the `540x130` external `Now Playing` SVG, closed by two centered `<sub>` colophon lines.

## Elevation & Depth

This design system rejects drop shadows, blurs, and soft elevation entirely (`box-shadow: none` across all assets). Spatial hierarchy is achieved strictly through flat tonal plane contrast, `1.2px–3px` perimeter strokes, `2x2px` dot textures, and architectural framing marks.

### Shadow Vocabulary
- **Flat Rest Plane** (`box-shadow: none`): Every card, plate, stage, and button sits completely flush against the host GitHub canvas; contrast between `#0b0914` -> `#120e19` -> `#150f1d` -> `#1b1622` (Dark) and `#ffffff` -> `#f4f1f8` -> `#ede8f5` -> `#ebe6f3` (Light) establishes plane separation without simulated lighting.

### Named Rules
**The Zero-Shadow Tonal Plane Rule.** Never simulate depth with CSS or SVG drop shadows, glow filters, or soft blur gradients; separate stacked layers exclusively through stepped obsidian/lavender fills and crisp `1.2px–3px` strokes.

**The Corner-Bracket Framing Rule.** Major structural cards (`proj-*`, `github-stats`, `top-langs`, `capri-stage`) reinforce their chamfered perimeter with opposing `2px–3px` L-shaped corner brackets (`#01f76d` / `#007a36` paired opposite `#fd004f`) inset `10–16` SVG units from the outer edge.

## Shapes

Every bespoke container uses an 8-sided 45° octagonal chamfer silhouette computed by `chamfer_points` / `chamfer_path` (`c = min(cut, w/2, h/2)`), maintaining `0px` circular `border-radius` across all generated assets (`6px` rounded corners belong solely to native GitHub host frames and `<code>` tags).

- **Hero Plate & Cutout Notch:** `cut = 28` SVG units (`14px` CSS at 474w) paired with a `46x46` diagonal bottom-right cutout (`736,516 782,470 944,470 944,516`) traced by a `3px` green seam stroke.
- **Animated Stage Plates:** `cut = 24` (`12px` CSS) on `capri-stage` (`708x520`), `cut = 14` (`7px` CSS) on the inner `LOC/EDU/ENV/CMD` telemetry card and on `capri-music` (`216x260`).
- **Telemetry & Language Cards:** `cut = 22` (`11px` CSS at 414w) outer frame, `cut = 9` `ACTIVE` badge, `cut = 6` horizontal language progress tracks/bars (`24px` tall in `828x460` SVG space), and `18x18` square language swatches.
- **CTA Buttons & Link Pills:** `cut = 14` (`7px` CSS) on `38px`-tall CTA buttons with bottom-right `4px` accent corner brackets; `cut = 10` (`5px` CSS) on `27px`-tall link pills.
- **Banners & Section Tag Badges:** `cut = 12` on project banners, `cut = 12` on hero `OPEN TO ROLES` status pill, `cut = 7` on project stack chips, and `cut = 6` on section header right-hand tags, paired with `18x18` rotated diamond section markers (`4,23 13,14 22,23 13,32`).

## Components

### Capri Animated Stage
Animated character stages grounding the profile's personality while displaying high-signal workstation metadata (`capri-stage-{dark,light}.webp`, `capri-music-{dark,light}.webp`).
- **Shape & Frame:** `708x520` (`354x260` CSS) `cut = 24` chamfered stage with `2px` `border_strong` outline, TL green / BR pink corner brackets, `2x2px` dot matrix at `36px` pitch, and a `342x244` (`cut = 14`) floating `#0b0914`/`#ffffff` readout card anchored by a bottom green bar; footer `capri-music` (`216x260` -> `108x130` CSS) uses `cut = 14`, `28px` dot pitch, and a `6px` green perch floor bar so the sprite rests flush.
- **Animation & Attribution:** Composites `idle.webp` (`~125ms/frame`) and `perch-music.webp` (`~41ms/frame`) from `lachydotmcg/capri-desktop` under PolyForm Noncommercial 1.0.0 (`Copyright 2026 Lachy`, credited in `README.md` colophon, `THIRD_PARTY_NOTICES.md`, and `.webp.json` provenance files).

### Hero Plate
Flooded electric-pink identity plate linking to `https://danielbello.app` (`hero-{dark,light}.svg`).
- **Shape & Color:** `948x520` (`474x260` CSS) `cut = 28` `#fd004f` chamfered plate with `#0b0914` (`on_pink`) typography, `160x5` horizontal divider rule, and bottom-right host-colored notch outlined in `3px` green.
- **Motion & Reduced Motion:** Dual `clipPath` title slices (`sliceA` `#01f76d`, `sliceB` `#ece8f1`) trigger a subtle 7s `steps(1)` glitch flicker alongside a `2.4s ease-in-out` pulsing `#01f76d` status dot inside the `OPEN TO ROLES` chamfered badge; `@media (prefers-reduced-motion: reduce)` freezes glitch layers at `opacity: 0` and pins the status dot at `opacity: 1`.

### Buttons
Clickable 8-sided chamfered CTA plates placed centered below the hero split (`btn-{portfolio,email,linkedin,instagram}-{dark,light}.svg`).
- **Shape & Sizing:** `cut = 14` SVG (`7px` CSS), rendered at `height="38"` (`width="{w // 2}"` from `76` SVG height, dynamic width from text metrics + `34px` horizontal SVG padding) with `3px` outer perimeter stroke, `4px` bottom-right corner accent bracket, and vector `↗` arrow stroke (`3px`).
- **Primary (`btn-portfolio`):** Dark mode uses `#01f76d` fill, `#0b0914` text/arrow/border, and `#fd004f` corner accent; Light mode flips to `#0b0914` fill, `#01f76d` text/arrow, `#0b0914` border, and `#fd004f` corner accent.
- **Secondary (`btn-email`, `btn-linkedin`, `btn-instagram`):** Uses `bg_plate` (`#120e19` / `#f4f1f8`) fill, `ink` (`#ece8f1` / `#0b0914`) text/arrow, `border_strong` (`#55456d` / `#120e19`) perimeter stroke, and `#01f76d` (Dark) / `#fd004f` (Light) bottom-right corner accent.

### Chips
Compact link pills below flagship project bullets (`pill-*-{dark,light}.svg`) and embedded stack tags inside headers/banners.
- **Accent Link Pill (`pill-live`):** `cut = 10` SVG (`5px` CSS), rendered at `height="27"` (`54` SVG height) with `#01f76d` fill / `#0b0914` text in Dark mode, inverting to `#0b0914` fill / `#01f76d` text in Light mode, plus `2.5px` vector `↗` arrow.
- **Surface Link Pill (`pill-repo`, `pill-casestudy`, `pill-hardware`, `pill-docs`):** `bg_surface` (`#1b1622` / `#ebe6f3`) fill, `ink` text/arrow, and `2px` `border_strong` stroke.
- **Embedded Stack & Tag Chips:** Non-interactive `cut = 6` (`sec-*`) and `cut = 7` (`proj-*`) chamfered badges styled with `bg_plate`/`bg_surface` fill and `1.5px` green/pink/neutral border framing `ShareTechMono` text.

### Cards / Containers
Two-row project banners (`proj-{jumping,lotevivo,nebulosa}-{dark,light}.svg`) and live GitHub GraphQL metric cards (`github-stats-{dark,light}.svg`, `top-langs-{dark,light}.svg`).
- **Flagship Project Banners:** `720x106` `bg_plate` (`cut = 12`, `1.5px` `border` stroke), opposing green TL / pink BR `corner_brackets`, uniform `34px` `BigShoulders-800` title (`JUMPING PARK`, `LOTEVIVO`, `NEBULOSABOT`), right-aligned `cut = 7` stack badge (`green` or `pink` accent at `23px`), and `23px` `PublicSans-SemiBold` subtitle.
- **GitHub Telemetry Card:** `828x460` (`414x230` CSS) `bg_plate` (`cut = 22`, `2px` `border`), green TL / pink BR brackets, `#0b0914` `ACTIVE` chamfered badge (`cut = 9`), 3-column KPI grid (`82px` / `54px` / `46px` numerals with `26px` `COMMITS (YEAR)`, `PULL REQUESTS`, `CONTRIBUTED REPOS`, `PEAK / ACTIVE DAYS`, and `52-WEEK CADENCE` labels), and 52-week bar cadence chart (`4px` min bar height; zero = `bg_track`, `< 30%` = `border_strong`/`muted`, `>= 30%` = `pink`, `>= 65%` = `green`).
- **Top Languages Card:** `828x460` (`414x230` CSS) `bg_plate` (`cut = 22`, `2px` `border`), pink TL / green BR brackets, `26px` `NON-FORK` monospace scope tag, and 5 owned non-fork language rows (`18x18` bordered swatch, `PublicSans-Bold` uppercase name, `cut = 6` chamfered progress bar on `bg_track` with `1.2px` `border_strong` stroke in Light mode, and `ShareTechMono` percentage).

### Navigation
Unboxed section headers (`sec-*-{dark,light}.svg`), GitHub Primer native `h1`/`h2` boundary rules, and footer colophon.
- **Unboxed Section Headers:** `720x44` transparent-background SVGs embedded directly inside `<h2>` elements so GitHub's native anchor underline (`1px solid #30363d` / `#d0d7de`) provides structural separation without double-boxing; features a pink diamond marker, uniform `30px` `BigShoulders-800` title, `1.5px` horizontal rule bridge, and right-aligned `cut = 6` `ShareTechMono` tag badge (`23px`).
- **Footer & External Now Playing:** Pairs `capri-music-{dark,light}.webp` (`108x130` CSS) beside the external fixed-dark `540x130` `now-playing.svg` service link and two centered `<sub>` metadata/attribution lines.

### Technical Stack Table
Native GitHub Flavored Markdown 4-row capability matrix (`Layer` | `Technologies`: `Web & Interfaces`, `Backend & Data`, `Systems & Tooling`, `Workstation & Edge`) replacing the legacy 27-badge `shields.io` wall with scannable, theme-native typography.

## Do's and Don'ts

### Do:
- **Do** ship synchronized `-dark` and `-light` variants inside `<picture>` `prefers-color-scheme` tags for every generated SVG and WebP asset.
- **Do** compile all SVG typography to `<path>` outlines via `scripts/svg_utils.py` (`fontTools`) and draw directional `↗` arrows as vector strokes so GitHub's proxy renders identically everywhere.
- **Do** size side-by-side inline `<picture>` rows to `<= 828px` total CSS width (`354 + 474` and `414 + 414`) without HTML layout `<table>` wrappers so `390px` mobile viewports stack cleanly with zero horizontal scroll.
- **Do** keep `viewBox` width at `720px` (with `>= 23px` subtitle/tag text) on full-width banners and headers, and `>= 26px` labels inside `828px` telemetry cards, so `390px` mobile rendering clears `10px` everywhere.
- **Do** retain Light-mode contrast shifts (`#b80038`, `#007a36`, `#00692e`, `#006275`, `#c9a800`) and `1.2px` Light language bar borders.
- **Do** preserve PolyForm Noncommercial 1.0.0 attribution (`Copyright 2026 Lachy`, `lachydotmcg/capri-desktop`, `THIRD_PARTY_NOTICES.md`) wherever Capri sprites appear.

### Don't:
- **Don't** add drop shadows, glow filters, or soft blur boxes (`box-shadow` remains `none` across the system).
- **Don't** reintroduce eyebrows/kickers (`GITHUB // @DANIELXXOMG`), duplicate hero CTAs, left vertical accent bars on headers, or decorative macOS 3-dot window chrome.
- **Don't** embed third-party badge walls (`shields.io`), `capsule-render`, `readme-typing-svg`, `komarev` counters, or `streak-stats.demolab.com` widgets.
- **Don't** place white or neon-green text directly on `#fd004f` or `#f4f1f8` backgrounds; anchor `#fd004f` with `#0b0914` ink and step Light accents down to accessible ink shades.
- **Don't** rely on multi-column HTML `<table>` grids for layout or raw glyph characters unsupported by `BigShoulders-800.ttf`.
