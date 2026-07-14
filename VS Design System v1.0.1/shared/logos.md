# VS Logos — brand identity assets (SHARED)

**Platform:** SHARED — single source of truth for web + app
**Category:** Brand Identity Assets
**Status:** SOLIDIFIED — v1.1 (July 9 2026 — Buyer Guarantee SHIELD pairing rule codified §1.4; seal scoped to two permitted use cases) · v1.0 May 2026 (logos brought into the design system folder) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Assets:** `assets/logos/` — canonical SVGs at the top level, raster + EPS production variants in subfolders
**Consumed by:** web → `components-navigation.md`, `components-footer.md` `(web package)` · app → `components-loading.md`, `components-sheet.md` `(app package)`
**Brand authority:** `brand-guidelines.md` (in this package) — the brand book governs any future logo updates

> Logo assets are **brand identity**. They are not tokens, not components, and not arbitrarily recolorable. Every use must follow the rules in this file. This file owns the ASSET LOGIC (what files exist, which variant to pick, geometry + clear-space rules); platform specs own only their rendering context and MUST point back here.

---

## 1. The logic (canonical)

### 1.1 Asset inventory — top-level SVGs (use these for in-system rendering)

All assets live under `assets/logos/`. Three canonical VS SVGs at the top level (used by the design system itself), plus seven category folders containing production raster + EPS variants for downstream applications.

| File | What it is | Use |
|---|---|---|
| `assets/logos/logo-mark.svg` | Brandmark — four-color equilateral triangle | Header, app icons, favicon, social avatars, navigation chrome where the wordmark won't fit |
| `assets/logos/logo-wordmark.svg` | **Outlined full lockup** — brandmark + fully-outlined "vividseats" letterforms (asset replaced by Vince July 7 2026; zero live `<text>`) | Full-lockup contexts, used **standalone — never pair with `logo-mark.svg`** (the mark is already inside; pairing doubles it) |
| `assets/logos/buyer-guarantee-seal.svg` | Buyer Guarantee seal — trust mark. **OPTIONAL** (Vince, July 7 2026): some live product placements use it, but not all Buyer Guarantee spots do | **Two permitted use cases only (Vince, July 9 2026):** (1) **order/purchase confirmation moments**, and (2) **the checkout payment step** (reassurance beside payment entry). Use ONLY when it fits the placement and flows with the rest of the component/page — never a mandatory stamp. At icon scale, use `iconShieldCheck` instead — see §1.4 |

The brandmark's four fills are **baked into the SVG art** — they are asset values, not CSS tokens, and are never re-bound, re-themed, or substituted with `var(--vs-*)` references. Reference the whole asset file, or inline its complete, unmodified contents.

**Partner / third-party logos in this folder (NOT VS brand assets):**

| File | What it is | Use |
|---|---|---|
| `assets/logos/mlb-logo.svg` | MLB partner logo — full-color, paints its own brand hexes; theme-independent, never `currentColor`, never recolored | "Authorized Marketplace" row in the app Bottom Sheet — see `components-sheet.md` `(app package)`. Same assets-as-is rules apply |

### 1.2 Asset inventory — production variants (for export / downstream use)

| Folder | Variants | Use |
|---|---|---|
| `assets/logos/Brandmark/` | `vs-brandmark.ai` · `.eps` · `.jpg` · `.png` | Standalone brandmark for marketing assets (print, social, app stores) |
| `assets/logos/Logo/` | `vs-full-logo.eps` · `.jpg` · `.png` | Full lockup (mark + wordmark) on light surfaces |
| `assets/logos/Logo White/` | `vs-full-logo-white.eps` · `.jpg` · `.png` | Full lockup on dark or photographic backgrounds — color is preserved on the brandmark, wordmark inverts to white |
| `assets/logos/Wordmark/` | `vs-wordmark.eps` · `.jpg` · `.png` | Wordmark only, full color, on light surfaces |
| `assets/logos/Wordmark White/` | `vs-wordmark-white.eps` · `.jpg` · `.png` | Wordmark only, white, on dark surfaces |
| `assets/logos/Monochromatic Dark/` | `vs-monochromatic.eps` · `.jpg` · `.png` | Single-color lockup (dark), used when full-color rendering isn't available (one-color print, embroidery, embossed) |
| `assets/logos/Monochromatic Light/` | `vs-monochromatic-light.eps` · `.jpg` · `.png` | Single-color lockup (light), used on dark / photographic backgrounds where full color would clash |

> **The SVGs are the source of truth for in-product rendering.** Raster / EPS variants exist for assets that can't consume SVG (print, partner integrations, app-store listings). Don't re-export the SVGs to PNG inside the design system — link the SVG directly.

### 1.3 Anatomy — brandmark · wordmark · full lockup

The full lockup pairs the brandmark with the wordmark on a single horizontal axis.

```
┌─────────────────────────────────────────────────────────┐
│  ┌──────┐                                               │
│  │  ▲   │   Vivid Seats                                 │  ← Full lockup
│  └──────┘                                               │
│  Brandmark = logo-mark.svg · Lockup = logo-wordmark.svg  │
│                                                         │
│  Brandmark: equilateral triangle, 4-color (cobalt /     │
│  magenta / teal / indigo). Always full color —          │
│  never tinted.                                          │
└─────────────────────────────────────────────────────────┘
```

**Brandmark (the triangle)**
- **Geometry:** Equilateral triangle. Aspect ratio is fixed; never stretch or squish.
- **Color (canonical, Vince July 7 2026):** Four-color, top to bottom: **Magenta `#CE3197` · Brandmark Cobalt `#0951B6` · Blue `#0983B6` · Teal `#13BDC3`**. The brandmark cobalt is `#0951B6` — **never Cobalt 450 `#1C6CDC`**; **Indigo is not used in the brandmark.** **Never recolor**, never apply a single-color treatment to the four-color brandmark. If you need a single-color treatment, use a monochromatic variant (§1.2).
- **Minimum size:** **18 × 18 px** on screen (standalone) — per Brand Standards (Vince, July 7 2026). Below 18 px the four colors stop reading as distinct; use a monochromatic variant or fall back to wordmark only. Component chrome may impose its own larger floor (e.g. the web navigation header requires ≥ 28 px — a component rule, not the brand floor).
- **Clear space:** Reserve ½ × triangle height as clear space on every side. Nothing else (text, image, control) sits inside that buffer.

**Wordmark**
- **Typeface:** GT Walsheim Bold. The wordmark is a custom asset — don't typeset "Vivid Seats" in GT Walsheim and call it the wordmark. Use the SVG.
- **Color:** `--vs-color-on-surface` (`#04092C` / Dark Navy) on light surfaces; `--vs-color-on-surface-dark` (`#FFFFFF`) on dark surfaces.
- **Minimum size:** 96 × 16 px on screen. Below that the letterforms collapse.
- **Clear space:** Reserve the cap-height ("V") of the wordmark as clear space on every side.

**Full lockup (brandmark + wordmark)**
- **Spacing between mark and wordmark:** equal to the cap-height of the wordmark (so they read as one unit).
- **Vertical alignment:** the wordmark's cap-line aligns with the top of the brandmark; the wordmark's baseline aligns with the bottom of the brandmark.
- **Minimum size:** 90 × 18 px on screen (the brandmark hits its 18px brand floor, the wordmark scales proportionally — same 5:1 ratio as the superseded 120 × 24).

### 1.4 Buyer Guarantee iconography — the SHIELD family (pairing rule)

> **HARD RULE (Vince, July 8 2026).** Buyer Guarantee and guarantee claims pair with the **SHIELD family** — the seal (`assets/logos/buyer-guarantee-seal.svg`) where the placement supports its size and full-color treatment; **`iconShieldCheck`** (`assets/icons/iconShieldCheck.svg`, registered per `icons.md`) at icon scale. **Checkmarks (`iconCheck`, `iconCheckCircle`, ✅) carry success/confirmation semantics and are never guarantee marks.**

- **The seal** is a full-color ~80px composite carrying the embedded four-color brandmark — too heavy for icon-scale contexts, and scoped to **two permitted use cases only** (Vince, July 9 2026): (1) order/purchase confirmation moments, (2) the checkout payment step (reassurance beside payment entry). Even there it stays optional — use it only when it fits and flows (§1.1).
- **Everywhere else** guarantee/trust copy renders at icon scale with `iconShieldCheck` (Body tier, `currentColor` — registry contract in `icons.md` §2.3), or as plain text (e.g. the web Global Banner is text-only per `components-navigation.md` `(web package)`).
- **Emoji contexts** (marketing email / social, per `brand-guidelines.md` §7): guarantee rows pair with 🛡️, never ✅.

## 2. Data contract

### 2.1 Paths & formats

- Every reference is package-relative under `assets/logos/` — canonical SVGs at the top level, raster (`.png` / `.jpg`) + vector-production (`.eps` / `.ai`) variants in the seven category subfolders (§1.2).
- **In-product rendering → SVG. Export / downstream (print, email, partner, app-store) → raster / EPS.** Never re-export SVGs to PNG inside the design system.
- Inlined logo SVGs must be the **complete, unmodified** asset contents (all sub-paths + child elements) — the harness byte-matches inlined assets against `assets/logos/`.

### 2.2 Token map — the contexts logos render in

Logos are not tokenized — they are SVG assets, not CSS values. But the *contexts* in which they render reference tokens:

| Property | Token | Notes |
|---|---|---|
| Surface beneath logo (light) | `--vs-color-surface` (`#FFFFFF`) | Use full-color lockup or full-color brandmark |
| Surface beneath logo (dark) | `--vs-color-surface-dark` (`#04092C`) | Use Logo White variant (color brandmark + white wordmark) |
| Wordmark color (light surface) | `--vs-color-on-surface` (`#04092C`) | Inheriting the SVG's `currentColor` works if the SVG is wired that way |
| Wordmark color (dark surface) | `--vs-color-on-surface-dark` (`#FFFFFF`) | Same |
| Trust seal accent | inherits the four-color brandmark palette | Don't recolor |

### 2.3 Relationship to brand-guidelines.md

`brand-guidelines.md` is the high-level brand book — it captures voice, color palette, typography, and brand patterns. This file (`logos.md`) is the **logo asset reference** — what files exist, where they live, and how to use them. Use both:
- For the *why* of brand identity (voice, brand palette rationale, photo style): `brand-guidelines.md`
- For the *what* and *where* of logo asset selection: `logos.md` (this file)

## 3. Usage rules

### 3.1 Picking the right variant

| Context | Use |
|---|---|
| Top App Bar (header) on white | `assets/logos/logo-mark.svg` left of nav, OR the full lockup `logo-wordmark.svg` alone — never both (the lockup already contains the mark) |
| Top App Bar (header) on dark hero | `assets/logos/logo-mark.svg` (color brandmark stays) + `assets/logos/Wordmark White/vs-wordmark-white.png` (white wordmark) |
| Bottom Navigation (mobile) | `assets/logos/logo-mark.svg` only — no room for wordmark |
| Footer | Wordmark-only white logo (`assets/logos/Wordmark White/vs-wordmark-white.png`) in the brand cell + the canonical brandmark inlined as the corner accent — see `components-footer.md` `(web package)`. The full lockup is **not** used here (it would double-stamp the mark) |
| Buyer Guarantee — order/purchase confirmation, checkout payment step | `assets/logos/buyer-guarantee-seal.svg` when the placement supports its size and full-color treatment (optional, and ONLY these two use cases — §1.1/§1.4); never substitute a different mark. Any other guarantee placement renders at icon scale with `iconShieldCheck` (`icons.md`) or as text — never a checkmark (§1.4) |
| Social media avatar / app icon | `assets/logos/Brandmark/vs-brandmark.png` (square crop, color) |
| Marketing email header | `assets/logos/Logo/vs-full-logo.png` (raster for email-client compatibility) |
| Print collateral, full color | `assets/logos/Logo/vs-full-logo.eps` |
| Print collateral, one-color | `assets/logos/Monochromatic Dark/vs-monochromatic.eps` (light bg) or `assets/logos/Monochromatic Light/vs-monochromatic-light.eps` (dark bg) |
| Partner / sponsor lockups | Provide partner with the variant their backdrop demands; don't custom-derive a one-off |

### 3.2 Don't

- **Don't recolor the brandmark.** The four-color triangle is the brand. If a context requires single-color, use a monochromatic variant.
- **Don't separate the brandmark colors.** The triangle is composed of four colors arranged in a fixed pattern. Don't pull a single color out and use it as a "VS color" — the four colors together are the brandmark.
- **Don't add effects.** No shadows, glows, gradients overlaid on the logo, embossed treatments, animation, or scaling distortions.
- **Don't re-typeset the wordmark.** Always use `logo-wordmark.svg` (outlined lockup) or one of the wordmark variant exports (raster subfolders). Don't set "Vivid Seats" in GT Walsheim Bold and call it the wordmark — the actual wordmark has letter-spacing and kerning customizations.
- **Don't crop the brandmark.** The triangle is the entire mark; don't show a corner of it as a partial element.
- **Don't place the logo on busy / patterned backgrounds.** If photo / pattern is unavoidable, use a Logo White variant on dark backgrounds, or place the lockup inside a solid-color container.
- **Don't pair the logo with another logo without proper lockup spacing.** Co-branding requires a defined separator (vertical rule, "+", or fixed spacing) — don't just put two marks next to each other.

### 3.3 Accessibility

- When the logo is the link to the home page, wrap it in `<a href="/" aria-label="Vivid Seats home">`. The SVG inside is `aria-hidden="true"`; the `aria-label` is the accessible name.
- When the logo is decorative (e.g., footer brand strip with the wordmark already legible as text), `aria-hidden="true"` on the entire wrapper is appropriate.
- Buyer Guarantee seal: when the seal is the link to the guarantee details, wrap it in `<a href="/guarantee" aria-label="Vivid Seats Buyer Guarantee — read details">`.

## 4. Platform pointers

| Platform | Spec | What it renders |
|---|---|---|
| Web | `components-navigation.md` `(web package)` | Header logo slots — brandmark + wordmark at ≥ 490px (32px logo height); wordmark-only on mobile (20px); Buyer Guarantee banner (text) |
| Web | `components-footer.md` `(web package)` | Footer brand cell — wordmark-only white raster + canonical brandmark inlined as the top-right corner accent |
| App | `components-loading.md` `(app package)` | Brand loading indicator built from the four brandmark colors (fixed brand expression — does not re-theme) |
| App | `components-sheet.md` `(app package)` | MLB partner logo inlined full-color in the Marketplace sheet variant |

## 5. Anti-drift contract

> **You may change:** nothing here without Vince's explicit direction — this is the canonical source.
> **Assets as-is:** logos are never hand-drawn, re-typeset, recolored, tinted, stretched, cropped, animated, or partially inlined. Reference the whole asset file, or inline its complete, unmodified contents — the harness byte-matches inlined assets against `assets/logos/`.
> Platform specs render logos in context; they never re-specify geometry, re-derive a variant, or fork these rules locally. If a needed variant is missing, flag it — don't custom-derive a one-off.
> **Email/marketing use:** the raster variants (§3.1 — e.g. `assets/logos/Logo/vs-full-logo.png`) serve as the tailored base per the package router's email/marketing mode; never re-export or restyle the SVGs ad hoc.

---

## Superseded values (footnote — never build from this section)

| Superseded value | Replaced by | Date | Reason |
|---|---|---|---|
| Brandmark minimum 24 × 24 px (+ lockup 120 × 24) | **18 × 18 px** brand floor (lockup 90 × 18) | 2026-07-07 | Brand Standards floor per Vince; the navigation header's ≥28px stays as a component rule |
| Brandmark colors described as "Cobalt, Magenta, Teal, Indigo" | Canonical: #CE3197 · #0951B6 · #0983B6 · #13BDC3 (no Indigo; never Cobalt 450) | 2026-07-07 | Vince A5 |
| logo-wordmark.svg described as a bare wordmark pairing with logo-mark | Outlined full lockup, standalone use | 2026-07-07 | Asset replaced by Vince (live <text> removed) |
| §3.1 Footer row: "Full lockup (`Logo/vs-full-logo.png` or the SVG pair)" | Wordmark-only white raster + brandmark corner accent | 2026-07-06 (Phase-2 audit) | The shipped footer spec + contact-sheet demo use the wordmark-only white logo in the brand cell and the brandmark at large scale as the corner accent; per `components-footer.md` `(web package)`, "the full lockup is **not** used here — the brandmark already appears at large scale as the corner accent, and using both would double-stamp the mark." |
| Seal candidate-spot list: "trust banner `components-navigation.md` `(web package)`, footer trust strip, checkout reassurance" (§1.1 + the §3.1 "Buyer Guarantee badge / banner" row) | **Two permitted use cases only:** (1) order/purchase confirmation moments, (2) the checkout payment step (reassurance beside payment entry) — §1.1/§1.4 | 2026-07-09 | Vince narrowed the seal's scope (July 8–9 2026): the broad placement list over-invited a heavy full-color composite; icon-scale guarantee rows use `iconShieldCheck` instead |

---

## Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-07-08 | **Buyer Guarantee pairs with the SHIELD family (Vince):** seal where placement supports its size + full-color treatment; `iconShieldCheck` at icon scale; checkmarks (`iconCheck`, `iconCheckCircle`, ✅) are success marks, never guarantee marks — §1.4 | No spec stated the pairing; a test campaign's first pass used `iconCheckCircle` / ✅ beside "100% Buyer Guarantee" before correction |
| 2026-07-09 | **Seal scope resolved (Vince):** `buyer-guarantee-seal.svg` permitted only at (1) order/purchase confirmation moments and (2) the checkout payment step; the broad candidate-spot list is superseded | Seal is a heavy full-color composite — narrow, deliberate placements only |
| 2026-07-09 | `iconShieldCheck` registered in `icons.md` §2.3 (Body grid, source path byte-identical, uniform `scale(0.66667)` transform) as the icon-scale guarantee glyph | Registry-only icon path; normalization approved as registration prep (Vince) |
