# Typography Tokens (SHARED)

**Platform:** SHARED · **Namespace:** `--t-*` (the type system's own prefix — the one token axis that deliberately sits outside `--vs-*`)
**Status:** SOLIDIFIED — v2.0 "Type System" (March 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**SOURCE OF TRUTH:** `tokens/vs-type-tokens.css` (v2.0 — ships in this package). **This MD documents that file; it never redefines it.** If a value here ever disagrees with the CSS, the CSS wins — fix this document, not the CSS.

> Vivid Seats uses a single typeface across all surfaces: **GT Walsheim**. The type system is built on a mathematically derived scale using the square root of the golden ratio (√φ), producing consistent visual rhythm from legal footnotes to stadium-scale display type. Every value — size, line-height, letter-spacing, weight, spacing — is expressed as a CSS custom property. Nothing is hardcoded: components reference the highest-level `--t-*` token that exists; raw type values are defects.

Type tokens are **theme-invariant** — this axis has no `[data-theme]` overrides. One value serves light and dark.

---

> **Font files ship in-package** (July 7 2026, Vince): `assets/fonts/GT-Walsheim-{Regular,Medium,Bold,Black}.woff2`, loaded via `tokens/vs-fonts.css` (`@font-face`, dual-src for both package layouts). The four role-bound weights only.

## 1. Token table

### 1.1 Typeface & weights — GT Walsheim ONLY (non-negotiable)

**GT Walsheim** — a humanist geometric sans-serif. It is distinct, approachable, and lifts off the page in a way that feels celebratory.

**Never introduce a second typeface.** GT Walsheim is the single brand typeface in all product and marketing contexts.

**Font family token:** `var(--t-family)` → `'GT-Walsheim', sans-serif`

Set this once on a shared ancestor (e.g. `body`), never inside individual rules or mixins.

```css
body { font-family: var(--t-family); }
```

Four weights are in active use, each role-bound to a specific zone of the scale:

| Weight | Value | Role zone |
|--------|-------|-----------|
| Regular | `var(--t-w-regular)` → 400 | Nano · Detail · Minor · Body (primary) |
| Medium | `var(--t-w-medium)` → 500 | Subhead · Heading (primary) · variant for Body and below |
| Bold | `var(--t-w-bold)` → 700 | Title · Prime (primary) · variant for Body and below |
| Black | `var(--t-w-black)` → 900 | Display · Billboard · Campaign · Stage · Arena (only) |

GT Walsheim sits visually high in inline containers (pills, badges) due to its high cap-height metrics. Correct with `padding: 1px [x]px 3px` and `line-height: 1` in those contexts.

### 1.2 The √φ scale

The type scale is built on a single geometric ratio: **r = √φ ≈ 1.27202** (the square root of the golden ratio). Every step is a power of r from the 16px base.

```
fs(n) = 16 × r^n     where r = √φ ≈ 1.27202
```

Thirteen named roles span the scale. All roles below step +4 are **Product UI** roles — the daily workhorse styles. Steps +4 through +8 are the **Brand Expression zone** — campaign headlines, key art, and graphic applications.

Token sizes are whole-integer rem by default. Sub-pixel formula precision is available via `--t-{role}-size-precise` for key art, editorial overrides, or any context where optical fidelity matters more than foundational cleanliness.

> **Rounding model (documented in the CSS header).** Size tokens round each formula output to the nearest integer pixel, with one deliberate exception: `detail` sits at 0.75rem/12px rather than 0.8125rem/13px — it better preserves step ratios across the small-text zone. Line-height tokens are **integer-leading** values — `round(formula_lh × fs_px) / fs_px` — derived from `clamp(1.05, r^(k × 16/fs), 1.65)` with k = 1.5723; nano is clamped to 1.600 (16px).

### 1.3 Scale reference

| Step | Role | Token | Size | Primary Weight | Variants Available | Use |
|------|------|-------|------|----------------|--------------------|-----|
| −2.0 | Nano | `nano` | 10px | Regular 400 | med, bold | Legal copy · notification numbers |
| −1.5 | Detail | `detail` | 12px | Regular 400 | med, bold | Overlines · tags · minor pills |
| −0.5 | Minor | `minor` | 14px | Regular 400 | med, bold | Secondary body · meta · supporting info |
| 0.0 | Body | `body` | 16px | Regular 400 | med, bold | Default paragraph · running text |
| +0.5 | Subhead | `subhead` | 18px | Medium 500 | bold, blk | Card subtitle · lead-in copy |
| +1.0 | Heading | `heading` | 20px | Medium 500 | bold, blk | Section heading · card title |
| +2.0 | Title | `title` | 26px | Bold 700 | med, blk | Page title · feature title |
| +3.0 | Prime | `prime` | 33px | Bold 700 | blk | Primary heading · H1 |
| +4.0 | Display | `display` | 42px | Black 900 | — | Campaign headline · hero — _Brand Expression zone begins_ |
| +5.0 | Billboard | `billboard` | 53px | Black 900 | — | Large display · key art headline |
| +6.0 | Campaign | `campaign` | 68px | Black 900 | — | Brand expression |
| +7.0 | Stage | `stage` | 86px | Black 900 | — | Brand expression · event scale |
| +8.0 | Arena | `arena` | 110px | Black 900 | — | Graphic / iconic use only |

**Weight model — minimum-weight primary:** every role's primary weight is the **minimum** weight valid for its zone. Heavier variants are explicitly named — never assume a heavier weight; declare it with the appropriate variant token or alias.

### 1.4 Token anatomy

All type values are expressed as CSS custom properties. The token prefix is `--t-{role}-{prop}`.

```css
/* Size & metrics */
--t-{role}-size              /* Integer rem (default — use this) */
--t-{role}-size-precise      /* Formula-exact rem (sub-pixel overrides only) */
--t-{role}-lh                /* Line-height (unitless, integer-leading) */
--t-{role}-ls                /* Letter-spacing (em) — minimum-weight baseline */
--t-{role}-w                 /* Font-weight — minimum / primary weight for role */
--t-{role}-tw                /* text-wrap (subhead+) — pretty or balance */

/* Weight variants — only heavier than primary */
--t-{role}-w-{med|bold|blk}  /* Heavier weight variants */
--t-{role}-ls-{med|bold|blk} /* LS adjusted for heavier weight (counter-compression) */

/* Line width */
--t-{role}-lw                /* Max line-width (ch units) */

/* Spacing — three contexts */
--t-{role}-sb                /* margin-top — Product UI default */
--t-{role}-sa                /* margin-bottom — Product UI default */
--t-{role}--editorial-sb     /* Editorial / long-form */
--t-{role}--editorial-sa
--t-{role}--mkt-sb           /* Marketing / campaign */
--t-{role}--mkt-sa

/* All-caps variant */
--t-{role}-caps-tt           /* uppercase */
--t-{role}-caps-ls           /* Caps letter-spacing (φ-offset small / flat body+) */
--t-{role}-caps-lh           /* Caps line-height (φ-compressed) */
--t-{role}-caps-ls-{variant} /* Caps LS for heavier-weight variants */

/* Link variant */
--t-{role}-link-td           /* underline */
--t-{role}-link-tdt          /* thickness — scales with weight */
--t-{role}-link-tdo          /* offset — scales with weight, two-tier base */
--t-{role}-link-tdsi         /* skip-ink: auto */
```

The variant grid is **sparse by design** — not every role carries every prop (nano has no spacing/measure tokens; `-tw` starts at subhead; weight variants exist only heavier than the primary). Check the tables in §1.6 before assuming a token exists.

### 1.5 Foundation tokens

| Token | Value |
|-------|-------|
| `--t-family` | `'GT-Walsheim', sans-serif` |
| `--t-base-size` | `16px` |
| `--t-w-regular` | `400` |
| `--t-w-medium` | `500` |
| `--t-w-bold` | `700` |
| `--t-w-black` | `900` |
| `--t-link-td` | `underline` |
| `--t-link-tdsi` | `auto` |

### 1.6 Role tokens — full reference

Token values are drawn directly from `vs-type-tokens.css`. All `rem` values assume `1rem = 16px`.

#### Nano — Step −2.0 (10px)

| Token | Value |
|-------|-------|
| `--t-nano-size` | `0.625rem` (10px) |
| `--t-nano-size-precise` | `0.61813rem` |
| `--t-nano-lh` | `1.6000` |
| `--t-nano-ls` | `0.03500em` |
| `--t-nano-w` | `var(--t-w-regular)` — 400 _(primary)_ |
| `--t-nano-w-med` / `-bold` | 500 / 700 _(variants)_ |
| `--t-nano-ls-med` / `-bold` | `0.04000em` / `0.04700em` |
| `--t-nano-caps-ls` | `0.13972em` |
| `--t-nano-caps-lh` | `1.4000` |
| `--t-nano-caps-tt` | `uppercase` |
| `--t-nano-link-tdt` | `var(--t-link-tdt-reg)` — `0.080em` |
| `--t-nano-link-tdo` | `var(--t-link-tdo-sm-reg)` — `0.140em` |

> Nano has **no** `sb`/`sa`, `lw`, editorial, or marketing spacing tokens — the smallest role never drives vertical rhythm or measure.

#### Detail — Step −1.5 (12px)

| Token | Value |
|-------|-------|
| `--t-detail-size` | `0.75rem` (12px) |
| `--t-detail-size-precise` | `0.69688rem` |
| `--t-detail-lh` | `1.6667` |
| `--t-detail-ls` | `0.02800em` |
| `--t-detail-w` | `var(--t-w-regular)` — 400 _(primary)_ |
| `--t-detail-w-med` / `-bold` | 500 / 700 _(variants)_ |
| `--t-detail-ls-med` / `-bold` | `0.03300em` / `0.04000em` |
| `--t-detail-sb` / `-sa` | `4px` / `4px` |
| `--t-detail-lw` | `65ch` |
| `--t-detail--editorial-sb/-sa` | `4px` / `4px` |
| `--t-detail--mkt-sb/-sa` | `4px` / `4px` |
| `--t-detail-caps-ls` | `0.11033em` |
| `--t-detail-caps-lh` | `1.4167` |
| `--t-detail-caps-tt` | `uppercase` |
| `--t-detail-link-tdt` | `var(--t-link-tdt-reg)` — `0.080em` |
| `--t-detail-link-tdo` | `var(--t-link-tdo-sm-reg)` — `0.140em` |

#### Minor — Step −0.5 (14px)

| Token | Value |
|-------|-------|
| `--t-minor-size` | `0.875rem` (14px) |
| `--t-minor-size-precise` | `0.88688rem` |
| `--t-minor-lh` | `1.5714` |
| `--t-minor-ls` | `0.00561em` |
| `--t-minor-w` | `var(--t-w-regular)` — 400 _(primary)_ |
| `--t-minor-w-med` / `-bold` | 500 / 700 _(variants)_ |
| `--t-minor-ls-med` / `-bold` | `0.01061em` / `0.01761em` |
| `--t-minor-sb` / `-sa` | `4px` / `4px` |
| `--t-minor-lw` | `70ch` |
| `--t-minor--editorial-sb/-sa` | `4px` / `4px` |
| `--t-minor--mkt-sb/-sa` | `4px` / `4px` |
| `--t-minor-caps-ls` | `0.05649em` |
| `--t-minor-caps-lh` | `1.3571` |
| `--t-minor-caps-tt` | `uppercase` |
| `--t-minor-link-tdt` | `var(--t-link-tdt-reg)` — `0.080em` |
| `--t-minor-link-tdo` | `var(--t-link-tdo-sm-reg)` — `0.140em` |

#### Body — Step 0.0 (16px) — scale anchor

| Token | Value |
|-------|-------|
| `--t-body-size` | `1rem` (16px) |
| `--t-body-size-precise` | `1rem` |
| `--t-body-lh` | `1.4375` |
| `--t-body-ls` | `0.01000em` |
| `--t-body-w` | `var(--t-w-regular)` — 400 _(primary)_ |
| `--t-body-w-med` / `-bold` | 500 / 700 _(variants)_ |
| `--t-body-ls-med` / `-bold` | `0.01500em` / `0.02200em` |
| `--t-body-sb` / `-sa` | `0` / `12px` |
| `--t-body-lw` | `65ch` |
| `--t-body--editorial-sb/-sa` | `0` / `16px` |
| `--t-body--mkt-sb/-sa` | `0` / `20px` |
| `--t-body-caps-ls` | `0.05000em` |
| `--t-body-caps-lh` | `1.2500` |
| `--t-body-caps-tt` | `uppercase` |
| `--t-body-link-tdt` | `var(--t-link-tdt-reg)` — `0.080em` |
| `--t-body-link-tdo` | `var(--t-link-tdo-reg)` — `0.120em` |

#### Subhead — Step +0.5 (18px)

| Token | Value |
|-------|-------|
| `--t-subhead-size` | `1.125rem` (18px) |
| `--t-subhead-size-precise` | `1.12813rem` |
| `--t-subhead-lh` | `1.3889` |
| `--t-subhead-ls` | `0.00005em` |
| `--t-subhead-w` | `var(--t-w-medium)` — 500 _(primary)_ |
| `--t-subhead-w-bold` / `-blk` | 700 / 900 _(variants)_ |
| `--t-subhead-ls-bold` / `-blk` | `0.00705em` / `0.01505em` |
| `--t-subhead-sb` / `-sa` | `12px` / `8px` |
| `--t-subhead-lw` | `65ch` |
| `--t-subhead-tw` | `pretty` |
| `--t-subhead--editorial-sb/-sa` | `24px` / `16px` |
| `--t-subhead--mkt-sb/-sa` | `40px` / `24px` |
| `--t-subhead-caps-ls` | `0.04005em` |
| `--t-subhead-caps-ls-blk` | `0.05505em` |
| `--t-subhead-caps-lh` | `1.2222` |
| `--t-subhead-caps-tt` | `uppercase` |
| `--t-subhead-link-tdt` | `var(--t-link-tdt-med)` — `0.088em` |
| `--t-subhead-link-tdo` | `var(--t-link-tdo-med)` — `0.125em` |

#### Heading — Step +1.0 (20px)

| Token | Value |
|-------|-------|
| `--t-heading-size` | `1.25rem` (20px) |
| `--t-heading-size-precise` | `1.27188rem` |
| `--t-heading-lh` | `1.3500` |
| `--t-heading-ls` | `-0.00437em` |
| `--t-heading-w` | `var(--t-w-medium)` — 500 _(primary)_ |
| `--t-heading-w-bold` / `-blk` | 700 / 900 _(variants)_ |
| `--t-heading-ls-bold` / `-blk` | `0.00263em` / `0.01063em` |
| `--t-heading-sb` / `-sa` | `16px` / `8px` |
| `--t-heading-lw` | `55ch` |
| `--t-heading-tw` | `pretty` |
| `--t-heading--editorial-sb/-sa` | `32px` / `24px` |
| `--t-heading--mkt-sb/-sa` | `48px` / `40px` |
| `--t-heading-caps-ls` | `0.03563em` |
| `--t-heading-caps-ls-blk` | `0.05063em` |
| `--t-heading-caps-lh` | `1.2000` |
| `--t-heading-caps-tt` | `uppercase` |
| `--t-heading-link-tdt` | `var(--t-link-tdt-med)` — `0.088em` |
| `--t-heading-link-tdo` | `var(--t-link-tdo-med)` — `0.125em` |

#### Title — Step +2.0 (26px)

| Token | Value |
|-------|-------|
| `--t-title-size` | `1.625rem` (26px) |
| `--t-title-size-precise` | `1.61813rem` |
| `--t-title-lh` | `1.2692` |
| `--t-title-ls` | `-0.00839em` |
| `--t-title-w` | `var(--t-w-bold)` — 700 _(primary)_ |
| `--t-title-w-med` / `-blk` | 500 / 900 _(variants)_ |
| `--t-title-ls-med` / `-blk` | `-0.01539em` / `-0.00039em` |
| `--t-title-sb` / `-sa` | `24px` / `16px` |
| `--t-title-lw` | `45ch` |
| `--t-title-tw` | `pretty` |
| `--t-title--editorial-sb/-sa` | `40px` / `32px` |
| `--t-title--mkt-sb/-sa` | `64px` / `48px` |
| `--t-title-caps-ls` | `0.03161em` |
| `--t-title-caps-ls-med` | `0.02461em` |
| `--t-title-caps-lh` | `1.1538` |
| `--t-title-caps-tt` | `uppercase` |
| `--t-title-link-tdt` | `var(--t-link-tdt-bold)` — `0.100em` |
| `--t-title-link-tdo` | `var(--t-link-tdo-bold)` — `0.130em` |

#### Prime — Step +3.0 (33px)

| Token | Value |
|-------|-------|
| `--t-prime-size` | `2.0625rem` (33px) |
| `--t-prime-size-precise` | `2.05813rem` |
| `--t-prime-lh` | `1.2121` |
| `--t-prime-ls` | `-0.01840em` |
| `--t-prime-w` | `var(--t-w-bold)` — 700 _(primary)_ |
| `--t-prime-w-blk` | 900 _(variant)_ |
| `--t-prime-ls-blk` | `-0.01040em` |
| `--t-prime-sb` / `-sa` | `28px` / `20px` |
| `--t-prime-lw` | `30ch` |
| `--t-prime-tw` | `pretty` |
| `--t-prime--editorial-sb/-sa` | `48px` / `36px` |
| `--t-prime--mkt-sb/-sa` | `80px` / `56px` |
| `--t-prime-caps-ls` | `0.02160em` |
| `--t-prime-caps-lh` | `1.1212` |
| `--t-prime-caps-tt` | `uppercase` |
| `--t-prime-link-tdt` | `var(--t-link-tdt-bold)` — `0.100em` |
| `--t-prime-link-tdo` | `var(--t-link-tdo-bold)` — `0.130em` |

#### Display — Step +4.0 (42px) _(Brand Expression zone begins)_

| Token | Value |
|-------|-------|
| `--t-display-size` | `2.625rem` (42px) |
| `--t-display-size-precise` | `2.61813rem` |
| `--t-display-lh` | `1.1429` |
| `--t-display-ls` | `-0.00500em` |
| `--t-display-w` | `var(--t-w-black)` — 900 _(only)_ |
| `--t-display-sb` / `-sa` | `32px` / `24px` |
| `--t-display-lw` | `30ch` |
| `--t-display-tw` | `balance` |
| `--t-display--editorial-sb/-sa` | `56px` / `44px` |
| `--t-display--mkt-sb/-sa` | `88px` / `72px` |
| `--t-display-caps-ls` | `0.03500em` |
| `--t-display-caps-lh` | `1.0952` |
| `--t-display-caps-tt` | `uppercase` |
| `--t-display-link-tdt` | `var(--t-link-tdt-blk)` — `0.112em` |
| `--t-display-link-tdo` | `var(--t-link-tdo-blk)` — `0.135em` |

#### Billboard — Step +5.0 (53px)

| Token | Value |
|-------|-------|
| `--t-billboard-size` | `3.3125rem` (53px) |
| `--t-billboard-size-precise` | `3.33rem` |
| `--t-billboard-lh` | `1.1132` |
| `--t-billboard-ls` | `-0.01000em` |
| `--t-billboard-w` | `var(--t-w-black)` — 900 _(only)_ |
| `--t-billboard-sb` / `-sa` | `36px` / `28px` |
| `--t-billboard-lw` | `22ch` |
| `--t-billboard-tw` | `balance` |
| `--t-billboard--editorial-sb/-sa` | `64px` / `52px` |
| `--t-billboard--mkt-sb/-sa` | `104px` / `88px` |
| `--t-billboard-caps-ls` | `0.03000em` |
| `--t-billboard-caps-lh` | `1.0755` |
| `--t-billboard-caps-tt` | `uppercase` |
| `--t-billboard-link-tdt` | `var(--t-link-tdt-blk)` — `0.112em` |
| `--t-billboard-link-tdo` | `var(--t-link-tdo-blk)` — `0.135em` |

#### Campaign — Step +6.0 (68px)

| Token | Value |
|-------|-------|
| `--t-campaign-size` | `4.25rem` (68px) |
| `--t-campaign-size-precise` | `4.23625rem` |
| `--t-campaign-lh` | `1.0882` |
| `--t-campaign-ls` | `-0.01500em` |
| `--t-campaign-w` | `var(--t-w-black)` — 900 _(only)_ |
| `--t-campaign-sb` / `-sa` | `44px` / `36px` |
| `--t-campaign-lw` | `18ch` |
| `--t-campaign-tw` | `balance` |
| `--t-campaign--editorial-sb/-sa` | `80px` / `64px` |
| `--t-campaign--mkt-sb/-sa` | `128px` / `104px` |
| `--t-campaign-caps-ls` | `0.02500em` |
| `--t-campaign-caps-lh` | `1.0588` |
| `--t-campaign-caps-tt` | `uppercase` |
| `--t-campaign-link-tdt` | `var(--t-link-tdt-blk)` — `0.112em` |
| `--t-campaign-link-tdo` | `var(--t-link-tdo-blk)` — `0.135em` |

#### Stage — Step +7.0 (86px)

| Token | Value |
|-------|-------|
| `--t-stage-size` | `5.375rem` (86px) |
| `--t-stage-size-precise` | `5.38813rem` |
| `--t-stage-lh` | `1.0698` |
| `--t-stage-ls` | `-0.02500em` |
| `--t-stage-w` | `var(--t-w-black)` — 900 _(only)_ |
| `--t-stage-sb` / `-sa` | `52px` / `40px` |
| `--t-stage-lw` | `14ch` |
| `--t-stage-tw` | `balance` |
| `--t-stage--editorial-sb/-sa` | `100px` / `80px` |
| `--t-stage--mkt-sb/-sa` | `160px` / `128px` |
| `--t-stage-caps-ls` | `0.01500em` |
| `--t-stage-caps-lh` | `1.0465` |
| `--t-stage-caps-tt` | `uppercase` |
| `--t-stage-link-tdt` | `var(--t-link-tdt-blk)` — `0.112em` |
| `--t-stage-link-tdo` | `var(--t-link-tdo-blk)` — `0.135em` |

#### Arena — Step +8.0 (110px)

| Token | Value |
|-------|-------|
| `--t-arena-size` | `6.875rem` (110px) |
| `--t-arena-size-precise` | `6.85438rem` |
| `--t-arena-lh` | `1.0545` |
| `--t-arena-ls` | `-0.02500em` |
| `--t-arena-w` | `var(--t-w-black)` — 900 _(only)_ |
| `--t-arena-sb` / `-sa` | `64px` / `48px` |
| `--t-arena-lw` | `12ch` |
| `--t-arena-tw` | `balance` |
| `--t-arena--editorial-sb/-sa` | `128px` / `100px` |
| `--t-arena--mkt-sb/-sa` | `200px` / `160px` |
| `--t-arena-caps-ls` | `0.01500em` |
| `--t-arena-caps-lh` | `1.0364` |
| `--t-arena-caps-tt` | `uppercase` |
| `--t-arena-link-tdt` | `var(--t-link-tdt-blk)` — `0.112em` |
| `--t-arena-link-tdo` | `var(--t-link-tdo-blk)` — `0.135em` |

---

## 2. Usage rules

### 2.1 Hard rules

- **Rule: No hardcoded type values.** Every `font-size`, `font-weight`, `line-height`, `letter-spacing`, `margin`, and link-decoration value must reference a `var(--t-*)` token. If a value is needed that doesn't exist, add it to `vs-type-tokens.css` first.
- **New tokens — agents never mint them.** Flag "I need X" to the parent/Vince; a new token lands in `vs-type-tokens.css` (the source of truth) first, then gets documented here.
- **Contact-sheet sync:** both contact sheets (`web/vs-web-contact-sheet.html`, `app/vs-app-contact-sheet.html`) carry an inline mirrored subset of `--t-*` tokens in their `:root` blocks. New tokens used by a demo must be manually mirrored there — `sync-bundles.sh` (repo-only) does NOT do this.
- **Never introduce a second typeface** — see §1.1.
- **Minimum-weight primary** — never assume a weight heavier than the role's primary; declare it via the variant token/alias (§1.3).
- **Old source style names always translate to `--t-*`** — never cite or build from Title/SM, Overline/Bold, Small/Regular, etc. Translation table in §2.11.

### 2.2 Usage patterns

#### Standard role style (CSS)

```css
.card-body {
  font-size:      var(--t-body-size);
  line-height:    var(--t-body-lh);
  letter-spacing: var(--t-body-ls);
  font-weight:    var(--t-body-w);
  margin-top:     var(--t-body-sb);
  margin-bottom:  var(--t-body-sa);
  max-width:      var(--t-body-lw);
}
```

#### Standard role style (SCSS — preferred)

```scss
.card-body { @include t-body; }
```

#### All-caps variant

```css
.section-overline {
  font-size:      var(--t-detail-size);
  line-height:    var(--t-detail-caps-lh);
  letter-spacing: var(--t-detail-caps-ls);
  text-transform: var(--t-detail-caps-tt);
  font-weight:    var(--t-detail-w);
}
```

```scss
.section-overline { @include t-detail($caps: true); }
```

#### Weight variant

Buttons, chips, and most interactive labels use **Minor at Medium** — the canonical minor variant for controls.

```css
.btn-label {
  font-size:      var(--t-minor-size);
  line-height:    var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls-med);   /* note: -med suffix for counter-compression */
  font-weight:    var(--t-minor-w-med);
}
```

```scss
.btn-label { @include t-minor-medium; }
```

#### Link variant

```css
.body-link {
  font-size:                  var(--t-body-size);
  line-height:                var(--t-body-lh);
  letter-spacing:             var(--t-body-ls);
  font-weight:                var(--t-body-w);
  text-decoration:            var(--t-body-link-td);
  text-decoration-thickness:  var(--t-body-link-tdt);
  text-underline-offset:      var(--t-body-link-tdo);
  text-decoration-skip-ink:   var(--t-body-link-tdsi);
}
```

```scss
.body-link { @include t-body-link; }
```

#### Editorial / Marketing spacing context

```css
.editorial-h1 {
  font-size:     var(--t-title-size);
  line-height:   var(--t-title-lh);
  margin-top:    var(--t-title--editorial-sb);
  margin-bottom: var(--t-title--editorial-sa);
}
```

#### Sub-pixel override (key art / editorial only)

```css
.hero-headline { font-size: var(--t-display-size-precise); }
```

### 2.3 Letter-spacing system

Letter spacing uses a dual-zone formula — one for Product UI, one for Brand Expression — and a weight-compensation modifier for heavier weights.

#### UI zone (steps ≤ +3)

```
LS = −0.042 × ln(fs / 16)   em
```

Positive at small sizes (opens tight letterforms), negative at large sizes (tightens display heads optically).

#### Brand Expression zone (steps +4 through +8)

```
LS = −0.005 × (step + 1)   em
```

A simpler linear tightening. Runs from −0.005em (Display, +4) to −0.025em (Stage/Arena, +7/+8).

#### Weight-compensation modifiers

Heavier weights need slightly more letter-spacing to compensate for increased optical density. Weight-specific LS variants are pre-calculated for each role (the modifier constants exist as tokens: `--t-w-ls-reg/med/bold/blk`):

| Suffix | Weight | Modifier |
|--------|--------|----------|
| _(base)_ | Role's primary weight | — |
| `-ls-med` | Medium 500 | +0.005em |
| `-ls-bold` | Bold 700 | +0.012em |
| `-ls-blk` | Black 900 | +0.020em |

When using a weight variant, use the matching `--t-{role}-ls-{variant}` token rather than the base LS — otherwise the heavier weight will appear too tight.

#### All-caps LS offset

All-caps requires compensating letter-spacing — caps LS always opens up relative to sentence-case LS.

**Body through Arena (flat offset):**
```
LS_caps = LS + 0.040em
```

**Nano through Minor (φ-exponential offset, steeper at small sizes):**
```
LS_caps = LS + 0.040 × φ^|step|
```
- nano (step −2.0): `+0.10472em` offset → `0.13972em`
- detail (step −1.5): `+0.08233em` offset → `0.11033em`
- minor (step −0.5): `+0.05088em` offset → `0.05649em`

All-caps also compresses line-height by approximately Δ −2–3px (φ-ratio compression). The `--t-{role}-caps-lh` token encodes this value.

### 2.4 Link underline system

All 13 roles support a link variant with a controlled underline. The underline system is weight-proportional: heavier weights get thicker underlines and slightly more offset clearance.

#### Thickness by weight

Base thickness is `0.08em` (~1px at body size). Multipliers:

| Weight | Token | Value | Multiplier |
|--------|-------|-------|------------|
| Regular 400 | `--t-link-tdt-reg` | `0.080em` | ×1.00 |
| Medium 500 | `--t-link-tdt-med` | `0.088em` | ×1.10 |
| Bold 700 | `--t-link-tdt-bold` | `0.100em` | ×1.25 |
| Black 900 | `--t-link-tdt-blk` | `0.112em` | ×1.40 |

#### Offset by weight (two-tier base)

Small sizes (nano–minor) need more clearance — GT Walsheim's shallow descenders sit close to the baseline at small sizes.

**Body+ tier (body → arena):**

| Weight | Token | Value |
|--------|-------|-------|
| Regular 400 | `--t-link-tdo-reg` | `0.120em` |
| Medium 500 | `--t-link-tdo-med` | `0.125em` |
| Bold 700 | `--t-link-tdo-bold` | `0.130em` |
| Black 900 | `--t-link-tdo-blk` | `0.135em` |

**Small tier (nano–minor):**

| Weight | Token | Value |
|--------|-------|-------|
| Regular 400 | `--t-link-tdo-sm-reg` | `0.140em` |
| Medium 500 | `--t-link-tdo-sm-med` | `0.145em` |
| Bold 700 | `--t-link-tdo-sm-bold` | `0.150em` |
| Black 900 | `--t-link-tdo-sm-blk` | `0.155em` |

`text-decoration-skip-ink: auto` is set on all link variants — the underline breaks around descenders (g, p, q, y, j) automatically.

### 2.5 Spacing contexts

Three contexts control vertical rhythm. The default Product UI values are baked into the base `--t-{role}-sb/sa` tokens. Editorial and marketing contexts have their own wider spacing.

| Context | Token pattern | When to use |
|---------|---------------|-------------|
| Product UI | `--t-{role}-sb` / `--t-{role}-sa` | App screens, product web, components |
| Editorial | `--t-{role}--editorial-sb` / `--t-{role}--editorial-sa` | Long-form articles, blog, editorial pages |
| Marketing | `--t-{role}--mkt-sb` / `--t-{role}--mkt-sa` | Campaign pages, landing pages, OOH, ads |

### 2.6 Line width

Line-width (`max-width` in `ch` units) is set per role to keep reading measure in the optimal range (45–75ch for body text, tighter for headings and display).

| Role | `--t-{role}-lw` | Notes |
|------|-----------------|-------|
| nano | — | (no measure constraint) |
| detail | `65ch` | 55–65ch range — fine print / legal |
| minor | `70ch` | 60–70ch range — secondary body / meta |
| body | `65ch` | Bringhurst ideal |
| subhead | `65ch` | 55–65ch range — lead-in / deck |
| heading | `55ch` | 45–55ch range — section headings |
| title | `45ch` | 35–45ch range — page titles |
| prime | `30ch` | Shorter measure creates gravitas |
| display | `30ch` | 20–30ch range — campaign headline |
| billboard | `22ch` | 15–22ch range — large display |
| campaign | `18ch` | 10–18ch range — brand expression |
| stage | `14ch` | 8–14ch range — brand expression |
| arena | `12ch` | 6–12ch range — graphic / iconic only |

### 2.7 Text wrap

Subhead and above set `text-wrap` per role to balance display headings and prevent ragged subheads.

| Role | `--t-{role}-tw` | Effect |
|------|-----------------|--------|
| subhead | `pretty` | Prevents orphan words |
| heading | `pretty` | Prevents orphan words |
| title | `pretty` | Prevents orphan words |
| prime | `pretty` | Prevents orphan words |
| display | `balance` | Balances multi-line headlines |
| billboard | `balance` | Balances multi-line headlines |
| campaign | `balance` | Balances multi-line headlines |
| stage | `balance` | Balances multi-line headlines |
| arena | `balance` | Balances multi-line headlines |

> Usage rule — orphan/widow avoidance and the product/marketing surface split — in §2.13.

### 2.8 Casing rules

| Context | Case | Notes |
|---------|------|-------|
| Screen titles, section labels | Title Case | "Top Picks For You", "Concerts Near You" |
| Body copy, helper text, form labels | Sentence case | |
| Overlines (`detail` role, caps) | ALL CAPS | Use `--t-detail-caps-ls` |
| CTAs (all contexts) | Title Case | "See Tickets", "Apply Rewards", "Continue to Checkout" |
| Black at large sizes (Display+) | ALL CAPS allowed | Use `--t-{role}-caps-ls` |

### 2.9 Time Format

A **thin space** (`U+2009`, HTML entity `&thinsp;`) sits between the numeric time and the AM/PM identifier — never a regular space, never no space.

| Wrong | Right |
|-------|-------|
| `7:30 PM` (regular space) | `7:30 PM` (thin space — `7:30&thinsp;PM`) |
| `1:00PM` (no space) | `1:00 PM` (thin space — `1:00&thinsp;PM`) |
| `7:30PM` (no space, lowercase pm allowed) | `7:30 pm` (thin space) |

**Why:** A regular space is too wide for the optical relationship between the time and its meridiem; no space at all reads as a typo. The thin space is the correct typographic separator — narrow enough to read as a single time unit, wide enough to keep the meridiem legible.

**How to apply:**
- HTML: use `&thinsp;` (or `&#8201;`).
- Templates / data-binding: when formatting a time string, insert ` ` between time and AM/PM.
- Font fallback: GT Walsheim and the system fallbacks all support U+2009. If a future font is added that doesn't, escalate before adoption.

This rule applies system-wide — Cards, List Items, ticket details, schedule rows, calendar exports, anywhere a time appears in UI.

### 2.10 SCSS mixin layer

The `tokens/_vs-type.scss` file (shipped in this package as of July 7 2026, per Vince — alongside the CSS custom-properties layer `vs-type-tokens.css`) provides SCSS mixins that wrap every CSS token set for a role into a single `@include`. This is the **preferred implementation method** in SCSS codebases — mixins ensure size, line-height, letter-spacing, and font-weight are always applied together correctly, preventing partial implementation of a role style.

#### Setup

```scss
// At the top of each SCSS partial that applies type styles:
@use 'path/to/vs-type/vs-type' as *;

// Font family must be set once on a shared ancestor — not inside mixins:
body { font-family: var(--t-family); }
```

The CSS token file (`vs-type-tokens.css`) must also be loaded in the HTML `<head>` or the global stylesheet before any `var(--t-*)` references are evaluated at runtime.

#### Mixin signature

```scss
@mixin t-{role}($caps: false, $weight: null, $link: false)
```

| Parameter | Values | Effect |
|-----------|--------|--------|
| `$caps` | `false` (default) / `true` | Applies caps LS, caps LH, and `text-transform: uppercase` |
| `$weight` | `null` / `'regular'` / `'medium'` / `'bold'` / `'black'` | Override the role's default (primary) weight |
| `$link` | `false` / `true` | Adds underline, thickness, offset, and skip-ink from link tokens; thickness/offset scale with the active weight |

Mixins output: `font-size`, `line-height`, `letter-spacing`, `font-weight` (and `text-wrap` for subhead+). They intentionally omit `font-family` — set that once on a shared ancestor.

#### Role mixins

| Role | Mixin | Outputs |
|------|-------|---------|
| Nano (10px / 400) | `@include t-nano` | size, lh, ls, weight |
| Detail (12px / 400) | `@include t-detail` | size, lh, ls, weight |
| Minor (14px / 400) | `@include t-minor` | size, lh, ls, weight |
| Body (16px / 400) | `@include t-body` | size, lh, ls, weight |
| Subhead (18px / 500) | `@include t-subhead` | size, tw, lh, ls, weight |
| Heading (20px / 500) | `@include t-heading` | size, tw, lh, ls, weight |
| Title (26px / 700) | `@include t-title` | size, tw, lh, ls, weight |
| Prime (33px / 700) | `@include t-prime` | size, tw, lh, ls, weight |
| Display (42px / 900) | `@include t-display` | size, tw, lh, ls, weight |
| Billboard (53px / 900) | `@include t-billboard` | size, tw, lh, ls, weight |
| Campaign (68px / 900) | `@include t-campaign` | size, tw, lh, ls, weight |
| Stage (86px / 900) | `@include t-stage` | size, tw, lh, ls, weight |
| Arena (110px / 900) | `@include t-arena` | size, tw, lh, ls, weight |

#### Named weight aliases (preferred over `$weight` parameter)

```scss
// Body weight variants
@include t-body-medium;         // 16px / 500 Medium
@include t-body-bold;           // 16px / 700 Bold

// Minor weight variants — standard for interactive controls
@include t-minor-medium;        // 14px / 500 Medium  ← buttons, chips, tabs, nav labels
@include t-minor-bold;          // 14px / 700 Bold

// Detail weight variant
@include t-detail-bold;         // 12px / 700 Bold

// Subhead weight variants
@include t-subhead-bold;        // 18px / 700 Bold
@include t-subhead-black;       // 18px / 900 Black  (auto-overrides LS for black weight)

// Heading weight variants
@include t-heading-bold;        // 20px / 700 Bold
@include t-heading-black;       // 20px / 900 Black  (auto-overrides LS for black weight)

// Title weight variants
@include t-title-medium;        // 26px / 500 Medium  (auto-overrides LS for medium weight)
@include t-title-black;         // 26px / 900 Black
```

#### Named link aliases

Link is sentence-case only — not combined with caps. Weight + link combos are supported. Chain order: **role → weight → link**.

```scss
// Nano (default: Reg 400)
@include t-nano-link;

// Detail (default: Reg 400)
@include t-detail-link;
@include t-detail-bold-link;

// Minor (default: Reg 400)
@include t-minor-link;
@include t-minor-medium-link;   // ← action links in toasts/alerts
@include t-minor-bold-link;

// Body (default: Reg 400)
@include t-body-link;           // standard inline link
@include t-body-medium-link;
@include t-body-bold-link;

// Subhead / Heading (default: Med 500)
@include t-subhead-link;
@include t-subhead-bold-link;
@include t-heading-link;
@include t-heading-bold-link;

// Title / Prime (default: Bold 700)
@include t-title-link;
@include t-title-medium-link;
@include t-prime-link;

// Display–Arena (Black 900 only)
@include t-display-link;
@include t-billboard-link;
@include t-campaign-link;
@include t-stage-link;
@include t-arena-link;
```

#### Practical examples

```scss
// Card title
.vs-card__title              { @include t-heading; }

// Button label (all sizes use minor at medium weight)
.vs-btn__label               { @include t-minor-medium; }

// Bottom nav label
.vs-nav-item__label          { @include t-detail; }

// Notification badge count
.vs-badge__count             { @include t-nano; }

// Overline / category tag (all-caps)
.vs-overline                 { @include t-detail($caps: true); }

// Inline link in body copy
.vs-body-link                { @include t-body-link; }

// Alert action link
.vs-alert__action            { @include t-minor-medium-link; }

// Page hero campaign headline
.vs-hero__headline           { @include t-display; }

// Caps + weight override (section overline at bold)
.vs-section-overline--strong { @include t-detail($caps: true, $weight: 'bold'); }
```

#### Component → role map

| Component | Element | SCSS mixin |
|-----------|---------|------------|
| Button (lg / md) | Label | `@include t-minor-medium` |
| Button (sm) | Label | `@include t-detail($weight: 'medium')` |
| Chip | Label | `@include t-minor-medium` |
| Top App Bar | Nav label | `@include t-body` |
| Bottom Nav | Item label | `@include t-detail` |
| Tabs | Tab label | `@include t-body` |
| Badge | Count text | `@include t-nano` |
| Search Bar | Input / placeholder | `@include t-body` |
| Dialog | Title | `@include t-heading` |
| Dialog | Body | `@include t-body` |
| Tooltip | Text | `@include t-minor` |
| Dropdown | Item label | `@include t-body` |
| Form | Label | `@include t-minor-medium` |
| Form | Helper text | `@include t-detail` |
| Form | Error message | `@include t-detail` |
| Text Field | Input text | `@include t-body` |
| Text Field | Floating label (active) | `@include t-detail` |
| Alert | Title | `@include t-minor-medium` |
| Alert | Body | `@include t-minor` |
| Alert | Action link | `@include t-minor-medium-link` |
| Toast | Message | `@include t-minor-medium` |
| Toast | Action link | `@include t-minor-medium-link` |
| Character count | Count text | `@include t-detail` |
| Overline / tag | Label | `@include t-detail($caps: true)` |

> Platform component specs are the canonical binding for their own elements — when a component spec names an exact `--t-*` binding, build from the spec; this map is the system-level default.

#### Two-layer implementation model

```
CSS Custom Properties layer (vs-type-tokens.css)
  └── Loaded at runtime in the browser
  └── Individual properties: --t-body-size, --t-body-lh, --t-body-ls, --t-body-w, …
  └── Use directly in CSS:  font-size: var(--t-body-size)

SCSS Mixin layer (_vs-type.scss, source-repo)
  └── Compiled at build time
  └── Bundles all properties for a role into a single @include
  └── References the CSS custom properties — does NOT hardcode values
  └── Use in SCSS:  .element { @include t-body; }
```

Both layers reference the same token values. The mixin layer is additive — it calls `var(--t-*)` internally. This means mixin output can be overridden at runtime using CSS custom property updates (e.g., responsive type scaling via media queries on `:root`).

### 2.11 Old → new token translation (what replaced what)

The √φ system replaces the previous MUI-derived type ramp entirely. The old system had arbitrary step sizes, no LS system, and was tied to MUI class names rather than portable design tokens.

**Any source material still using the old style names translates to the new tokens via this table — always translate, never cite or flag the old names in a spec or demo.**

| Old Style | Old Size | Old Weight | New Role | New Token |
|-----------|----------|------------|----------|-----------|
| Title XXL | 40px | Black 800 | Display | `--t-display-size` (42px) |
| Title XL | 32px | Black 800 | Prime | `--t-prime-size` (33px) |
| Title LG | 24px | Black 800 | Title | `--t-title-size` (26px) |
| Title MD | 20px | Bold 700 | Heading | `--t-heading-size` (20px) |
| Title SM | 18px | Bold 700 | Subhead | `--t-subhead-size` (18px) |
| Body | 16px | Regular 400 | Body | `--t-body-size` (16px) |
| Small | 14px | Regular 400 | Minor | `--t-minor-size` (14px) |
| Caption | 12px | Regular 400 | Detail | `--t-detail-size` (12px) |
| Overline | 12px | Bold 700 | Detail (caps) | `--t-detail-caps-ls` |
| Footnote | 10px | Regular 400 | Nano | `--t-nano-size` (10px) |

### 2.12 Phased adoption

The system is rolled out in three phases:

| Phase | Focus | Outcome |
|-------|-------|---------|
| **Phase 1** | Product adoption · 1:1 replacement | Implement core Product Styles (Body → Minor → Subhead → Nano → Detail) and replace existing styles with direct equivalents |
| **Phase 2** | Full token system expansion | Complete the underlying token foundation across all 13 roles, three spacing contexts, and all variants |
| **Phase 3** | Intended hierarchy and polish | Move beyond 1:1 replacement; apply styles at intended hierarchy, improving readability and rhythm |

Phase 1 rollout order: **Body → Minor → Subhead → Nano → Detail.**

### 2.13 Orphans & widows — line-ending quality

> **Documentation-level recipe.** This section adds no tokens and does not modify `vs-type-tokens.css` — it documents how the existing `--t-{role}-tw` axis (§2.7) is applied, and the surface split that governs manual tuning. (Decision: Vince, July 8 2026; mechanism approved July 9 2026.)

A line that ends on a single stranded word (an orphan/widow) reads as unfinished — a ragged headline or a one-word last line undermines otherwise careful typography. The system handles line-ending quality differently by surface:

#### Product surfaces — scalable CSS mechanism ONLY

Product copy is **dynamic** — event names, prices, and titles arrive from data — so line endings are managed only by a mechanism that scales with any string. **No manual per-instance line-break hacks on product surfaces:** no hand-inserted `<br>`, no `&nbsp;` sprinkled into templates, no copy tuned around one rendering.

| Roles | `text-wrap` | Delivery |
|---|---|---|
| `nano` · `detail` | — | Label-scale micro text (legal, overlines, tags) — no wrap treatment; no `-tw` token exists (sparse grid, §1.4). |
| `minor` · `body` | `pretty` | Long-form / running-text contexts only (paragraphs, multi-line meta). No `-tw` token exists for these roles — apply the keyword on the long-form container (keyword only; every metric still `var(--t-*)`). Single-line UI labels need no treatment. |
| `subhead` · `heading` | `pretty` | `text-wrap: var(--t-subhead-tw)` / `var(--t-heading-tw)` |
| `title` · `prime` | `balance` (target) | Known token gap — see note below. |
| `display` · `billboard` · `campaign` · `stage` · `arena` | `balance` | `text-wrap: var(--t-{role}-tw)` |

> **Known token gap (flagged July 9 2026).** The approved rule sets `balance` from the title tier up (title / prime / display / billboard / campaign / stage / arena). `vs-type-tokens.css` currently resolves `--t-title-tw` and `--t-prime-tw` to `pretty` — so consuming `var(--t-title-tw)` / `var(--t-prime-tw)` today yields `pretty`, which still prevents orphans. The CSS is the source of truth and is not modified by this documentation pass. **Do not hand-override the token per component** — if the `balance` target is confirmed for title/prime, the change lands in `vs-type-tokens.css` first, then §2.7 and this table update.

**Progressive enhancement — no polyfills.** `text-wrap: pretty` and `text-wrap: balance` are progressive enhancements: browsers that don't support them fall back gracefully to default greedy wrapping, an acceptable baseline. Never ship a JS polyfill or measurement script to simulate them.

#### Marketing surfaces — HARD RULE, manual tuning allowed and expected

On marketing surfaces (email, campaign/landing pages, hero/carousel copy) avoiding orphans and widows is a **hard rule** — see `shared/brand-guidelines.md` §7. Marketing copy is fixed and art-directed, so on top of the CSS mechanism above, manual tuning is allowed **and expected**: hand-tuned break points, `&nbsp;`/no-break spans between words that must not separate, or a copy edit that removes the orphan outright.

**Email caveat:** `text-wrap` support is poor across email clients — in email, manual tuning is the **primary** tool, not the fallback.

---

## 3. Anti-drift contract

> **This file documents — `vs-type-tokens.css` defines.** Never change a value here without the CSS changing first; a mismatch between the two is a defect in this MD, never a license to edit the CSS.
> **Consume tokens by name only** (`var(--t-*)`). Never restate a resolved size/line-height/letter-spacing/weight in a component spec except as a parenthetical comment.
> **GT Walsheim only** — never introduce a second typeface, in any context.
> **Never invent stops or variants** — the grid is sparse by design; check §1.6 before assuming a token exists:
> - weight variants exist only **heavier** than a role's primary (there is no `--t-title-w-bold` — Bold IS Title's primary; Display→Arena have no weight variants at all);
> - nano has no `sb`/`sa`/`lw` or editorial/marketing spacing tokens;
> - `-tw` exists for subhead and above only;
> - heavier-weight caps-LS variants exist only where listed (`--t-subhead-caps-ls-blk`, `--t-heading-caps-ls-blk`, `--t-title-caps-ls-med`);
> - link is sentence-case only — never combined with caps.
> **Weight variants pair with their LS twin** — `--t-{role}-w-{variant}` always ships with `--t-{role}-ls-{variant}` (§2.3); using one without the other is drift.
> **Old style names always translate** to `--t-*` per §2.11 — never build from Title/SM, Overline/Bold, Small/Regular, etc.
> **Email/marketing use:** these tokens may serve as a tailored base per the package router's email/marketing mode — reach for the `--t-{role}--mkt-*` spacing context; never fork sizes or weights.

---

## Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-03 | **Type System v2.0** — √φ scale (r = 1.27202, base 16px, 13 roles) replaces the MUI-derived ramp entirely | Old ramp had arbitrary step sizes, no LS system, and MUI-bound class names rather than portable tokens (translation table in §2.11). |
| 2026-04-20 | Content last updated (pre-restructure) | Original footer date, preserved for provenance. |
| 2026-07-06 | Phase-2 restructure — poured into the token-file template | Hierarchy/layout only, zero value changes. Source-of-truth pointer repointed to the in-package `tokens/vs-type-tokens.css`; source-repo provenance and dead planning-doc refs stripped to the repo ledger. |
| 2026-07-08 | **Orphan/widow rule (§2.13)** — product surfaces: scalable CSS mechanism only (`--t-{role}-tw` axis — `pretty` on body/long-form roles, `balance` from the title tier up), documented as progressive enhancement, no polyfills; marketing surfaces: hard rule, manual tuning allowed and expected (Vince; mechanism approved 2026-07-09) | Product copy is dynamic — per-instance break hacks don't scale; marketing copy is fixed and art-directed, and email clients lack `text-wrap` support, so manual tuning is the primary tool there. Documentation-level recipe — `vs-type-tokens.css` not modified; `--t-title-tw`/`--t-prime-tw` gap flagged in §2.13. |
