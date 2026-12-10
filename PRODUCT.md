# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

GitHub Profile Markdown (GFM and GitHub-sanitized HTML subset including `<picture>` color-scheme branching), first-party Python 3.11 SVG generator (`scripts/generate_stats.py`) triggered daily via GitHub Actions (`.github/workflows/stats.yml`), and repo-hosted SVG/image assets under `assets/`.

## Users

- **Primary — Recruiters and hiring managers:** Scanning `github.com/danielxxomg` in under 10 seconds to identify Daniel's engineering seniority, verified shipped systems, availability, portfolio (`https://danielbello.app`), and direct contact options.
- **Secondary — Senior engineering peers and open-source maintainers:** Inspecting architecture depth, Rust/Go/TypeScript systems and agentic CLI tooling (`bak-cli`, `commandgate`, `skill-lens`, `omarchy-duolingo`), real contribution activity, and technical stack organization.

## Product Purpose

Transform `github.com/danielxxomg` into a cohesive, mobile-resilient, dual-theme (GitHub Dark and Light) engineering profile and credibility funnel. The top viewport establishes positioning, verified flagship systems, availability, and direct path to `https://danielbello.app`; the lower sections substantiate craft through systems/CLI tooling, clean layered capabilities, first-party GraphQL activity SVGs, and a personal closing signature (`Now Playing`).

## Positioning

Unlike template GitHub profiles padded with third-party `capsule-render` headers, typing animations, visitor counters, ASCII terminal boxes, and 27-badge walls, this profile grounds credibility in verified live systems (`Jumping Park`, `LoteVivo`, `NebulosaBot`), active Rust/Go/TypeScript developer tooling, and curated live GitHub GraphQL metrics rendered with zero third-party metric widget risk.

## Operating Context

- Rendered inside GitHub's profile column (`~896px` max desktop width, `~360-390px` mobile width), where custom `<style>`, `<script>`, CSS grid/flex, and `@media` queries are stripped and images proxy through `camo.githubusercontent.com`.
- Visitors view GitHub in both Dark mode (`#0d1117`) and Light mode (`#ffffff`).
- Standalone visual identity for `danielxxomg/danielxxomg`, completely independent of the draft `portafolio-dan` (`danielbello.app`) visual system, pinned by the user to faithfully channel **`capriai.app`** and **`lachydotmcg/capri-desktop`** (animated Capri sprites, `#0b0914` obsidian + `#fd004f` electric pink + `#01f76d` signal green, `Big Shoulders` uppercase display + `Public Sans` + `Share Tech Mono`, chamfered 8-sided `--cut` plates, and glitch-cut accents), adapted for GitHub Light and Dark modes.

## Capabilities and Constraints

- **Language:** 100% English copy throughout the profile and generated assets.
- **Mobile-first layout:** Stackable sections only; no multi-column HTML `<table>` layouts that crush to narrow strips on mobile and no wide ASCII art blocks that force horizontal scroll.
- **Dual-theme rendering:** Native `<picture>` with `prefers-color-scheme: dark` and light SVG variants for every repo-generated graphic.
- **First-party SVG automation:** Refactor `scripts/generate_stats.py` and `.github/workflows/stats.yml` to compute metrics and streaks directly from GitHub GraphQL without `streak-stats.demolab.com`, `komarev`, `capsule-render`, or `readme-typing-svg`.
- **External Now Playing widget:** Keep `Now Playing` (`https://now-playing-service.vercel.app/api/now-playing.svg`, source locally at `/home/danielxxomg/.local/share/now-playing-service`) integrated cleanly at the footer (standalone fixed dark card `540x130` accepted if kept unchanged, or theme-matched only if authorized).
- **Repo consistency:** Rename `danielxxomg/NebulosaBotRust` to `danielxxomg/NebulosaBot` on GitHub so all flagship links resolve with `200` and zero `404`s.
- **Git workflow:** Work locally on branch `feat/readme-redesign` in `/home/danielxxomg/Projects/danielxxomg`; do not push to remote until user review and confirmation.

## Brand Commitments

- **Identity:** Daniel Bello (`danielxxomg`) — Full-Stack Software Engineer & Systems Builder, based in Colombia, UNIMINUTO (Software Development), daily workstation CachyOS + Hyprland.
- **Focus:** Resilient web apps, offline-first IoT, and CLI/MCP developer tooling in TypeScript, Go, and Rust.
- **Required links:** Portfolio (`https://danielbello.app`), Email (`mailto:danielbello.dev@gmail.com`), LinkedIn (`https://www.linkedin.com/in/daniel-sebastian-bello-188990129/`), Instagram (`https://www.instagram.com/daniel_bello_2/`).
- **Explicit visual pin:** User explicitly pinned the aesthetic and animated character world of `https://capriai.app/` and `https://github.com/lachydotmcg/capri-desktop/tree/main` ("inspirate fielmente al personaje de capricorn: https://capriai.app/ y https://github.com/lachydotmcg/capri-desktop/tree/main, me encanta su pagina web!, su personaje se mueve y demas"). Must credit the Capri project (`https://github.com/lachydotmcg/capri-desktop`, Copyright 2026 Lachy, PolyForm Noncommercial 1.0.0 Required Notice) when using Capri sprites/assets.
- **Explicit exclusions:** Remove `Portfolio: coming soon`, `Total Stars Earned: 8`, `Visitors` (`komarev`) counter, the 27-badge `shields.io` wall, broken `404` links (`NebulosaBot` legacy paths and missing `uniminuto-riego-pwa` `CASE_STUDY.md`), and any visual dependency on `portafolio-dan`.

## Evidence on Hand

- **Jumping Park:** Kiosk-first digital consent platform (`https://www.jumpingpark.lat/`, `https://github.com/danielxxomg/jumping_park_app`, `docs/portfolio/CASE_STUDY.md`) — Next.js 16, Bun, Firebase, Zod, Playwright.
- **LoteVivo (Riego Inteligente):** Offline-first smart irrigation PWA (`https://uniminuto-riego-pwa.vercel.app/`, `https://github.com/danielxxomg/uniminuto-riego-pwa`, `packages/arduino/README.md` on `master`) — TypeScript, Next.js, React, Firebase, IndexedDB, Arduino/IoT.
- **NebulosaBot (renaming from `NebulosaBotRust`):** Cosmic-tech multi-server Discord engine in Rust (`https://github.com/danielxxomg/NebulosaBot`, `docs/`) — Rust 2024/1.94+, Twilight 0.18 Components V2, Takumi WebP cards, Turso + Supabase async outbox, 4-locale Fluent i18n, AGPL-3.0.
- **Systems, CLI & Agentic Tooling:**
  - `bak-cli` (`https://github.com/danielxxomg/bak-cli`) — Go CLI + Homebrew/Scoop distribution backing up and syncing AI coding setups across 8 tools.
  - `commandgate` (`https://github.com/danielxxomg/commandgate`) — TypeScript/Bun self-hosted OpenAI/Anthropic-compatible API gateway with multi-account pooling and pacing.
  - `skill-lens` (`https://github.com/danielxxomg/skill-lens`) — TypeScript observability tool tracking available vs loaded skills across main and sub-agent sessions.
  - `omarchy-duolingo` (`https://github.com/danielxxomg/omarchy-duolingo`) — Quickshell/QML companion widget for Omarchy Linux.
- **GitHub GraphQL activity (live computed):** Yearly commits, pull requests, contributed repositories, peak streak / active days, 52-week cadence from `contributionCalendar`, and real owned-repository language mix computed daily by `scripts/generate_stats.py`.
- **Generated assets:** `assets/capri-stage-{dark,light}.webp`, `assets/capri-music-{dark,light}.webp`, dual-theme `assets/github-stats-{dark,light}.svg`, `assets/top-langs-{dark,light}.svg`, and chamfered SVG plates under `assets/`.

## Product Principles

- **Recruiter clarity first, peer depth second:** Lead with positioning, verified outcomes, and contact paths before tooling and telemetry.
- **Proof over ornament:** Every metric, badge, and link earns its slot by signaling real engineering capability and resolving cleanly.
- **Dual-theme and mobile parity:** Every asset and block must remain crisp, legible, and unclipped in both GitHub Dark/Light themes and on ~390px mobile viewports.
- **First-party durability:** Generate profile visuals and metrics from repo-owned Python automation rather than external SVG widgets.

## Accessibility & Inclusion

Descriptive `alt` text on all embedded SVGs and images, WCAG AA contrast in both Dark (`#0d1117`) and Light (`#ffffff`) GitHub canvases, semantic Markdown heading hierarchy (`h1` -> `h2` -> `h3`), explicit link labels (never icon-only ambiguous links), and zero horizontal overflow on 390px screens.
