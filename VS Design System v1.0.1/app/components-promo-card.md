# Promo Card (App)

**Platform:** APP · **Category:** Containment · image-free feature-promo card
**Status:** SOLIDIFIED — v1.0 (July 1 2026; static-validated — 6 open items pending Vince, see tail) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Cards & Lists → Promo Card · also composed on the Shop screen (Screens tab, "Up Next For You" rail)
**Composes:** `iconBadgeDollar` registry glyph (`shared/icons.md` · asset `assets/icons/iconBadgeDollar.svg`) · rail slot contract (`components-rail.md` — the rail owns card width + snap)
**Composed by:** Shop screen "Up Next For You" rail (`screen-shop.md`)

> A small, **image-free** promotional card for the Shop homepage's **"Up Next For You"** rail. It calls out a new app feature or a product-improving user action (complete your profile, share location) or a brand promise (Lowest Price Guarantee). Distinct from the image-led **Marketing Card** (`components-marketing-cards.md`, always a photo) and the semantic **Card** (`components-card.md`, notice/status). The Promo Card leads with a **graphic icon**, not a photo, and lives in a horizontal press-and-drag rail.

App context: React Native / dark-first. `--prompt` re-themes via `[data-theme]`; `--guarantee` is theme-independent (brand surface). Geometry + colors measured from the source render (text outlined to paths); token-mapped in §3.

---

## 1. Purpose & where used

Promotes an app feature, a personalization action, or a brand-promise campaign inside the Shop homepage's "Up Next For You" rail — the one place in the app where the system talks *about itself* to the fan. **Exactly two variants** ship in v1.0 (§4); no image variant, no solid-fill variant, no button CTA. The Prompt CTA is a **text link + arrow**; the Guarantee CTA is a **trailing arrow only** (whole card is the tap target). For anything photo-led, use the Marketing Card instead (see §6).

## 2. Anatomy

```
── Prompt (dynamic theme) ─────────────────────────────
┌──────────────────────────────────────────────┐  ← radius 8 · surface-container
│  ╭───╮   Share Your Location                   │     __icon = 56px progress ring
│  │(◔)│   Great events nearby—let's make sure    │     __title bold on-surface
│  ╰───╯   you know about them.                   │     __text --t-minor on-surface-2 (≤2)
│          Complete Your Profile  →               │  ← __cta text link (Cobalt) + 16px arrow
└──────────────────────────────────────────────┘
   padding 16

── Guarantee (theme-independent brand surface) ────────
┌──────────────────────────────────────────────┐  ← radius 8 · teal→navy gradient
│  ($)   Lowest Price Guarantee            ╱$╲   │     __icon = iconBadgeDollar (teal)
│        Found a cheaper ticket after      $ $  →│     __title teal · __text white (≤3)
│        buying? We'll pay you 115% of      ╲$╱   │     faint "$" watermark (aria-hidden)
│        the difference. * Terms apply.          │  ← __cta = trailing arrow only (white)
└──────────────────────────────────────────────┘     1px teal outline · whole card tappable
   padding 16
```

**Parts**

| Part | Class | Notes |
|---|---|---|
| Container | `.vs-promo-card` | `position:relative; overflow:hidden`. Flex row: icon + body + cta. Radius 8. |
| Leading icon | `.vs-promo-card__icon` | 56px. Prompt = radial **progress ring** (inline SVG). Guarantee = **iconBadgeDollar** 32px, teal, centered in the 56 slot. |
| Body | `.vs-promo-card__body` | Flex column, holds title + text (+ CTA text link in Prompt). Fills remaining width. |
| Title | `.vs-promo-card__title` | `--t-body` **bold**. Prompt = `on-surface`; Guarantee = `accent-dim` (teal). |
| Text | `.vs-promo-card__text` | `--t-minor` 14/400. Prompt = `on-surface-2`, ≤2 lines; Guarantee = white, ≤3 lines. |
| CTA (Prompt) | `.vs-promo-card__cta` | **Text link** — Cobalt (`--vs-color-primary`), `--t-minor` medium, + 16px trailing arrow. Not a button. |
| CTA (Guarantee) | `.vs-promo-card__arrow` | **Trailing arrow only**, 16px, white, right-aligned + vertically centered. Whole card is the tap target. |
| Watermark (Guarantee) | `.vs-promo-card__watermark` | Faint large "$" seal on the right edge, teal, low opacity. Decorative, `aria-hidden`. |

### 2.1 Progress ring (Prompt icon) — source-faithful

The Prompt leading icon is a **circular profile-completion progress ring** drawn as an inline SVG (two arcs + a filled disc + a pin glyph). Measured from the source render:

| Layer | Source | Token | Note |
|---|---|---|---|
| **Footprint** | ring ~66px outer in the source (stroke 5) | — | Component-locked **56px** slot (brief); rendered on a `0 0 56 56` viewBox, r = 25.5, stroke-width 5. |
| **Track ring** | `stroke="white" stroke-opacity="0.1" stroke-width="5"` (full circle) | `--vs-white-10` | **Source track = white @ 10%**, NOT indigo-300 (see Open Items #1 — the brief specified indigo-300). |
| **Progress arc** | filled arc `#5D50CB`, ~bottom-right → top (≈70–75% sweep) | `--vs-color-trust` (`--vs-indigo-400` #5D50CB) | Drawn as a `<circle>` with `stroke-dasharray` at **72%**. On dark the arc reads brighter (`#9B83F7`) — see Open Items #1. |
| **Inner disc** | filled `#211A58`, ~51px superellipse | `--vs-indigo-600` (#211A58) | Filled disc inside the ring (fixed indigo, both themes). |
| **Pin glyph** | location-pin path, `#A69FE2` | `--vs-indigo-300` (#A69FE2) | **Source pin = indigo-300**; light in both themes so it reads on the `--vs-indigo-600` disc. |

The ring reproduces the source exactly. The two brief↔source deltas (track color, pin color) are surfaced in Open Items rather than resolved unilaterally.

## 3. Dimensions & tokens

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Card corner radius | `--vs-radius-sm` | 8px | Source-faithful measured **8** — not the brief's provisional 12. |
| Card width (rail item) | `--rail-item-w` (rail-owned) | 100% of the rail slot | 343px on the 375 device (16 L/R inset). Fluid to the rail's item width; the rail sizes cards so the next peeks. See §6. |
| Card min-height | `135px` /* component-locked */ | — | Measured 135 in the source; set as `min-height` so copy can grow. |
| Padding (all sides) | `--vs-space-lg` | 16 | Matches Card / Marketing Card. |
| Icon → body gap | `--vs-space-lg` | 16 | Ring/seal sits 16 from the card left; body 16 to its right. |
| Icon slot | `56×56` /* component-locked */ | — | Ring footprint / seal-in-slot. |
| Guarantee seal | `32×32` /* component-locked */ | — | `iconBadgeDollar` at 32, centered in the 56 slot. |
| Title → text gap | `--vs-space-xs` | 4 | Tight lockup. |
| Text → CTA gap (Prompt) | `--vs-space-sm` | 8 | CTA link sits below the copy. |
| CTA label → arrow gap | `--vs-space-xs` | 4 | |
| Trailing arrow (both) | `16px` /* component-locked */ | — | Glyph ~16px. Guarantee arrow is vertically centered, right-pinned. |
| Card outline (Guarantee) | `--vs-color-accent-dim` (`--vs-teal-300`) | `#78E4E8` (both themes) | 1px inset border via `box-shadow: inset` (keeps the 8 radius crisp). |
| Gradient (Guarantee) | `--vs-color-highlight-container` → `--vs-dark-1` | `#086E88` → `#101435` (both themes) | **Allowed brand-accent moment.** `linear-gradient(90deg, …)` — horizontal, source stop line runs left → right across the card. Endpoints are tokens; the composed gradient references them. See §5. |
| Watermark "$" | `--vs-color-accent-dim` @ opacity `0.12` /* component-locked */ | teal, faint | Large seal, decorative, `aria-hidden`; opacity is `--vs-white`-independent. |

**Measured geometry → token map (colors)**

| Element | Source hex | Token | Role |
|---|---|---|---|
| Prompt surface | `#101435` breakout w/ `white@10%` panel (composited ≈ `#282C49`) | `--vs-color-surface-container` (light `#EFEFF6` / dark `#242947`) | Re-themes. See Open Items #2 (source technique vs semantic token). |
| Prompt title | white (on dark) | `--vs-color-on-surface` | |
| Prompt text | light gray (on dark) | `--vs-color-on-surface-2` | |
| Prompt CTA text + arrow | **source: `#9B83F7`** (indigo-325) | **brief: `--vs-color-primary`** (Cobalt) | **Discrepancy — see Open Items #3.** Spec follows the brief (Cobalt link); source render is indigo-325. |
| Ring track | `white@10%` | `--vs-white-10` | see §2.1 |
| Ring progress arc | `#5D50CB` | `--vs-color-trust` | |
| Ring inner disc | `#211A58` | `--vs-indigo-600` | |
| Ring pin | `#A69FE2` | `--vs-indigo-300` | |
| Guarantee gradient | `#086E88` → `#101435` | `--vs-color-highlight-container` → `--vs-dark-1` | horizontal |
| Guarantee outline | `#78E4E8` | `--vs-color-accent-dim` | 1px inset |
| Guarantee seal + title + watermark | `#78E4E8` | `--vs-color-accent-dim` | |
| Guarantee text + arrow | white | `--vs-white` | theme-independent |

**Type — translate old source tokens → new √φ `--t-*`** (never carry old names):

| Element | Source cap-height (measured) | New √φ token stack |
|---|---|---|
| Title | ~11.2px measured cap ≈ **16px / 700** | `--t-body-size` · `--t-body-w-bold` · `--t-body-lh` · `--t-body-ls-bold` |
| Text | ~10px cap ≈ **14px / 400** | `--t-minor-size` · `--t-minor-w` · `--t-minor-lh` · `--t-minor-ls` |
| CTA link (Prompt) | 14px / 500 | `--t-minor-size` · `--t-minor-w-med` · `--t-minor-lh` · `--t-minor-ls-med` |

> **Title size call:** measured cap-height (~11.2px) resolves to **`--t-body` (16) bold** — the VS `t-body` cap-height is ≈ 11.2 at 16px. This reads as the same weight/size as the **Card** title (`--t-body-w-bold`), which is the sibling notice-card pattern. It is *not* subhead (18) or heading (20); the brief's "~subhead 18 / heading 20" estimate over-reads the render. Documented here with the measurement; flag if Vince wants it bumped.

**Zero invented colors / type** — every value resolves to an existing `--vs-color-*` / `--t-*` / `--vs-*` token. Scoped exceptions (56 slot, 135 min-height, 16 arrow, 0.12 watermark opacity) are commented, component-locked raw values.

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| **Prompt** | `.vs-promo-card--prompt` | Dynamic `--vs-color-surface-container` surface (re-themes), indigo progress ring icon, Cobalt text-link CTA | Personalization / product-improving action the fan can take now ("Share Your Location", complete your profile). |
| **Guarantee** | `.vs-promo-card--guarantee` | Theme-independent teal→navy brand-accent gradient, `iconBadgeDollar` seal, teal title, white body, "$" watermark, trailing-arrow-only CTA, whole-card tap | Brand-promise campaign (Lowest Price Guarantee) — a message *about* Vivid Seats, not an action on the fan's profile. |

**Choosing:** action the user performs → **Prompt** (the CTA link names the action). Standing brand promise / campaign → **Guarantee** (no action label; the card itself is the link). There is no image variant and no solid-fill variant — a photo-led promo is a **Marketing Card** (`components-marketing-cards.md`); a status/notice is a **Card** (`components-card.md`).

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| Default | — | Prompt on `surface-container`; Guarantee on the fixed brand gradient. |
| Theme | `[data-theme]` flip | **Prompt is dynamic** — references semantic surface/ink tokens (`--vs-color-surface-container`, `--vs-color-on-surface`, `--vs-color-on-surface-2`, `--vs-color-primary`) and re-resolves under `[data-theme="dark"]` via Approach-A theming. Renders **once**; flip the global toggle to check dark. No paired light/dark markup. **Guarantee is theme-independent** (like Marketing Cards) — the teal→navy gradient, teal ink, and white body stay fixed in both modes. This is the sanctioned "accent gradient" exception (accents only, never a fill on a solid product surface): here the gradient *is* the card's identity, tokenized to its endpoints. |
| Focus (Prompt CTA) | keyboard focus on the `<a>` link | The `Complete Your Profile →` link is the affordance (a real `<a>`) with its own focus ring; the card itself may also be tappable but the link is the explicit control. |
| Focus (Guarantee card) | `:focus-visible` on the card `<a>` | `outline: 2px solid var(--vs-color-outline-focus); outline-offset: 2px` — whole card is the tap target (the trailing arrow is the visual affordance, not the only hit area). In production render the card as `<a>` / `<button role="link">`. |
| Press | touch press/release | No press-state treatment is defined in v1.0 (app has press/release, no hover). |

## 6. Rules — do / don't

- **Rail placement.** Cards live in a **`.vs-rail--page`** (press-and-drag, mandatory snap; `components-rail.md`): each card is a **full-width page** — `--rail-item-w:100%` resolves to the rail's content box (375 − 2×16 = 343 on the device frame), matching the source's margin-to-margin banner (Vince, July 2026: the earlier 300px demo width was too narrow). The card is `width:100%` of its rail slot — it **never sets its own fixed width** (rail-owned). Per the "Favorites Near You" carousel rule, the rail may end on an intentional orphan peek — the card does not manage that.
- **Icon (Guarantee).** The `iconBadgeDollar` asset is inlined **complete + unmodified**, `fill` normalized to `currentColor` so the family ink (`--vs-color-accent-dim`) drives it. It is registered in `shared/icons.md` as `iconBadgeDollar` — prefer the registry reference; the harness byte-matches the inlined path against the registry asset.
- **Watermark.** Reuses the **same** `iconBadgeDollar` path at a larger scale (no separate asset), at low opacity. Decorative, `aria-hidden`.
- **Ring (Prompt).** A bespoke radial progress ring drawn with SVG `<circle>` strokes + `stroke-dasharray`. It does **not** reuse the linear Progress Bar (`components-progress-bar.md`) — that primitive is horizontal; this is radial. The color roles borrow the **trust/indigo** family (arc `--vs-color-trust`, disc/pin indigo) so it reads as the profile-completion family.
- **No button CTA.** The Prompt CTA is a text link, never a `.vs-btn`; the Guarantee has no labelled CTA at all.
- **Tokens only.** Type / color / radius / spacing — no raw hex, no hardcoded type, no inline shadow (the 1px outline uses `box-shadow: inset` with a token color; the watermark opacity is the one commented, component-locked exception).
- **When NOT to use:** photo-led promo → Marketing Card (`components-marketing-cards.md`); semantic notice/status → Card (`components-card.md`); performer/production content → Product / Performer cards.
- **Platform boundary:** this spec is app-only; no web Promo Card equivalent exists.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| `__title` | Prompt: feature/action name · Guarantee: campaign name | Campaign / feature copy per §8 | 1 line | Required — never render the card without a title. |
| `__text` | Supporting benefit copy | Campaign / feature copy per §8 | Clamp **≤2 lines** (Prompt) / **≤3 lines** (Guarantee) via `-webkit-line-clamp`; clamps prevent overflow but `min-height` stays flexible so scaled text grows the card rather than truncating hard | Required. |
| `__cta` label + `href` (Prompt only) | Action label naming the destination action | App route / deep link | Single line, `align-self: flex-start`; 16px arrow always trails the label | Required on Prompt — the link is the explicit control. |
| Ring progress arc (Prompt only) | Profile-completion sweep | User profile completion %. `stroke-dasharray = pct·C / (1−pct)·C`, C = 2π·25.5 ≈ 160.22 (reference renders 72% → `115.4 44.8`) | — | Decorative (`aria-hidden`); the title + text carry the message. |
| Card `href` (Guarantee only) | Whole-card destination | Campaign route | — | Required — the card is a single `<a>`. |

**Never varies:** the 56px icon slot, the `iconBadgeDollar` seal + watermark artwork (complete, unmodified), the arrow glyphs, the gradient/outline/ink bindings, padding, radius.

**Performer imagery:** none — the Promo Card is **image-free by definition** (no photo slot; do not add one). Photo-led promos are Marketing Cards, whose performer imagery resolves through `shared/performer-images.md` (catalog-first, varied sets on dense layouts) — never a hardcoded URL.

## 8. Copy & voice

Generated copy follows `shared/brand-guidelines.md` §8 Tone and voice (Super Fan + Trusted Partner archetypes; homepage-entry tone: exciting, welcoming, useful, fan-aware).

| Text slot | Case rule | Voice / connotation |
|---|---|---|
| `__title` | **Title Case** ("Share Your Location", "Lowest Price Guarantee") | Names the feature or promise plainly — no clickbait. |
| `__text` | Sentence case; contractions welcome ("let's", "We'll"); em dash per brand style | **Prompt:** relatable, benefit-led invitation — lead with what the fan gets ("Great events nearby—let's make sure you know about them"); keep it positive, inspire rather than drive FOMO; never naggy or guilt-based. **Guarantee:** Trusted Partner brand promise — celebratory and **rewarding** (this is a proof point of *The Most Rewarding Ticket Company*), confident and concrete: pair the promise with proof ("We'll pay you 115% of the difference"); never alarmist or hedgy. |
| `__cta` (Prompt) | **Title Case** — CTAs are always title case (`shared/brand-guidelines.md` writing style) | Verb-first action label naming exactly what happens next ("Complete Your Profile"). |
| Legal footnote (Guarantee) | Keep "* Terms apply." verbatim inside `__text` | Required qualifier — never drop it from LPG copy. |

## 9. Reference markup & CSS

**Prompt** (dynamic theme — the progress ring is inline SVG):

```html
<article class="vs-promo-card vs-promo-card--prompt">
  <span class="vs-promo-card__icon" aria-hidden="true">
    <svg viewBox="0 0 56 56" width="56" height="56" fill="none" xmlns="http://www.w3.org/2000/svg">
      <!-- track: full ring, white @ 10% -->
      <circle cx="28" cy="28" r="25.5" stroke="var(--vs-white-10)" stroke-width="5"/>
      <!-- progress arc: 72% sweep, trust indigo. dasharray = 0.72·C / 0.28·C  (C = 2π·25.5 ≈ 160.22) -->
      <circle cx="28" cy="28" r="25.5" stroke="var(--vs-color-trust)" stroke-width="5"
              stroke-linecap="round" stroke-dasharray="115.4 44.8" transform="rotate(-90 28 28)"/>
      <!-- inner disc -->
      <circle cx="28" cy="28" r="18.5" fill="var(--vs-indigo-600)"/>
      <!-- location pin (indigo-300 — light in both themes, reads on the #211A58 disc) -->
      <path d="M32.16 26.09c0-2.3-1.86-4.16-4.16-4.16s-4.16 1.86-4.16 4.16c0 .36.13.92.44 1.66.3.72.73 1.52 1.22 2.33.82 1.35 1.77 2.65 2.5 3.58.71-.93 1.66-2.23 2.48-3.58.49-.81.92-1.61 1.22-2.33.31-.74.44-1.3.44-1.66Zm-2.99 0c0 .63-.51 1.14-1.17 1.14s-1.17-.51-1.17-1.14.51-1.16 1.17-1.16 1.17.53 1.17 1.16Z" fill="var(--vs-indigo-300)"/>
    </svg>
  </span>
  <div class="vs-promo-card__body">
    <h3 class="vs-promo-card__title">Share Your Location</h3>
    <p class="vs-promo-card__text">Great events nearby—let's make sure you know about them.</p>
    <a class="vs-promo-card__cta" href="#">Complete Your Profile
      <svg class="vs-promo-card__arrow-glyph" viewBox="0 0 16 16" width="16" height="16" fill="none" aria-hidden="true">
        <path d="M2.5 8h10M9 4.5 12.5 8 9 11.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>
    </a>
  </div>
</article>
```

**Guarantee** (theme-independent brand surface — whole card tappable). The seal is `iconBadgeDollar` inlined **complete + unmodified**, `fill` normalized to `currentColor`:

```html
<a class="vs-promo-card vs-promo-card--guarantee" href="#">
  <span class="vs-promo-card__icon" aria-hidden="true">
    <!-- iconBadgeDollar — complete path, fill → currentColor -->
    <svg viewBox="0 0 32 32" width="32" height="32" fill="none" xmlns="http://www.w3.org/2000/svg">
      <path d="M13.215 7.27501C13.745 6.27501 14.795 5.60001 16 5.60001C17.205 5.60001 18.255 6.27501 18.785 7.27501C19.055 7.78501 19.65 8.03001 20.2 7.86001C21.28 7.53001 22.505 7.79001 23.355 8.64501C24.205 9.50001 24.47 10.72 24.14 11.8C23.97 12.35 24.215 12.945 24.725 13.21C25.725 13.74 26.4 14.79 26.4 15.995C26.4 17.2 25.725 18.25 24.725 18.78C24.215 19.05 23.97 19.64 24.14 20.19C24.47 21.27 24.21 22.495 23.355 23.345C22.5 24.195 21.28 24.46 20.2 24.13C19.65 23.96 19.055 24.205 18.79 24.715C18.26 25.715 17.21 26.39 16.005 26.39C14.8 26.39 13.75 25.715 13.22 24.715C12.95 24.205 12.36 23.96 11.81 24.13C10.73 24.46 9.50501 24.2 8.65501 23.345C7.80501 22.49 7.53001 21.28 7.86001 20.2C8.03001 19.65 7.78501 19.055 7.27501 18.79C6.27501 18.255 5.60001 17.205 5.60001 16C5.60001 14.795 6.27501 13.745 7.27501 13.215C7.78501 12.945 8.03001 12.35 7.86001 11.8C7.53001 10.72 7.79001 9.49501 8.64501 8.64501C9.50001 7.79501 10.72 7.53001 11.8 7.86001C12.35 8.03001 12.945 7.78501 13.21 7.27501H13.215ZM16 3.20001C14.205 3.20001 12.61 4.05001 11.595 5.37001C9.94501 5.15501 8.21501 5.68001 6.94501 6.95001C5.67501 8.22001 5.15001 9.95001 5.36501 11.6C4.05001 12.61 3.20001 14.205 3.20001 16C3.20001 17.795 4.05001 19.39 5.37001 20.405C5.15501 22.055 5.68001 23.785 6.95001 25.055C8.22001 26.325 9.95001 26.85 11.6 26.635C12.61 27.95 14.205 28.8 16 28.8C17.795 28.8 19.39 27.95 20.405 26.63C22.055 26.845 23.785 26.32 25.055 25.05C26.325 23.78 26.85 22.05 26.635 20.4C27.95 19.39 28.8 17.795 28.8 16C28.8 14.205 27.95 12.61 26.63 11.595C26.845 9.94501 26.32 8.21501 25.05 6.94501C23.78 5.67501 22.05 5.15001 20.4 5.36501C19.39 4.05001 17.795 3.20001 16 3.20001ZM17.045 10.22C17.045 9.67001 16.595 9.22001 16.045 9.22001C15.495 9.22001 15.045 9.67001 15.045 10.22V11.09C14.605 11.18 14.16 11.33 13.76 11.57C13.01 12.015 12.375 12.79 12.38 13.915C12.385 14.99 13.01 15.67 13.695 16.085C14.29 16.445 15.045 16.67 15.65 16.855L15.745 16.885C16.44 17.095 16.965 17.265 17.33 17.495C17.635 17.685 17.705 17.835 17.71 18.045C17.715 18.37 17.585 18.565 17.33 18.725C17.03 18.91 16.57 19.02 16.075 19.005C15.44 18.985 14.845 18.785 14.09 18.525C13.96 18.48 13.83 18.435 13.69 18.39C13.165 18.215 12.6 18.5 12.425 19.02C12.25 19.54 12.535 20.11 13.055 20.285C13.165 20.32 13.28 20.36 13.395 20.4C13.88 20.565 14.44 20.76 15.035 20.88V21.78C15.035 22.33 15.485 22.78 16.035 22.78C16.585 22.78 17.035 22.33 17.035 21.78V20.925C17.5 20.84 17.965 20.68 18.375 20.42C19.14 19.945 19.715 19.135 19.7 18.015C19.685 16.935 19.08 16.235 18.385 15.8C17.76 15.405 16.97 15.17 16.345 14.98L16.315 14.97C15.61 14.755 15.085 14.595 14.72 14.375C14.41 14.19 14.37 14.06 14.37 13.91C14.37 13.655 14.475 13.47 14.765 13.295C15.09 13.105 15.565 12.995 16.015 13.005C16.56 13.015 17.16 13.135 17.775 13.295C18.31 13.435 18.855 13.12 19 12.585C19.145 12.05 18.825 11.505 18.29 11.36C17.9 11.255 17.475 11.155 17.035 11.09V10.225L17.045 10.22Z" fill="currentColor"/>
    </svg>
  </span>
  <div class="vs-promo-card__body">
    <h3 class="vs-promo-card__title">Lowest Price Guarantee</h3>
    <p class="vs-promo-card__text">Found a cheaper ticket after buying? We'll pay you 115% of the difference. * Terms apply.</p>
  </div>
  <span class="vs-promo-card__arrow" aria-hidden="true">
    <svg viewBox="0 0 16 16" width="16" height="16" fill="none">
      <path d="M2.5 8h10M9 4.5 12.5 8 9 11.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
  </span>
  <!-- decorative watermark: reuse iconBadgeDollar at scale, faint teal -->
  <span class="vs-promo-card__watermark" aria-hidden="true">
    <svg viewBox="0 0 32 32" width="128" height="128" fill="none" xmlns="http://www.w3.org/2000/svg">
      <path d="M13.215 7.27501C13.745 6.27501 14.795 5.60001 16 5.60001C17.205 5.60001 18.255 6.27501 18.785 7.27501C19.055 7.78501 19.65 8.03001 20.2 7.86001C21.28 7.53001 22.505 7.79001 23.355 8.64501C24.205 9.50001 24.47 10.72 24.14 11.8C23.97 12.35 24.215 12.945 24.725 13.21C25.725 13.74 26.4 14.79 26.4 15.995C26.4 17.2 25.725 18.25 24.725 18.78C24.215 19.05 23.97 19.64 24.14 20.19C24.47 21.27 24.21 22.495 23.355 23.345C22.5 24.195 21.28 24.46 20.2 24.13C19.65 23.96 19.055 24.205 18.79 24.715C18.26 25.715 17.21 26.39 16.005 26.39C14.8 26.39 13.75 25.715 13.22 24.715C12.95 24.205 12.36 23.96 11.81 24.13C10.73 24.46 9.50501 24.2 8.65501 23.345C7.80501 22.49 7.53001 21.28 7.86001 20.2C8.03001 19.65 7.78501 19.055 7.27501 18.79C6.27501 18.255 5.60001 17.205 5.60001 16C5.60001 14.795 6.27501 13.745 7.27501 13.215C7.78501 12.945 8.03001 12.35 7.86001 11.8C7.53001 10.72 7.79001 9.49501 8.64501 8.64501C9.50001 7.79501 10.72 7.53001 11.8 7.86001C12.35 8.03001 12.945 7.78501 13.21 7.27501H13.215ZM16 3.20001C14.205 3.20001 12.61 4.05001 11.595 5.37001C9.94501 5.15501 8.21501 5.68001 6.94501 6.95001C5.67501 8.22001 5.15001 9.95001 5.36501 11.6C4.05001 12.61 3.20001 14.205 3.20001 16C3.20001 17.795 4.05001 19.39 5.37001 20.405C5.15501 22.055 5.68001 23.785 6.95001 25.055C8.22001 26.325 9.95001 26.85 11.6 26.635C12.61 27.95 14.205 28.8 16 28.8C17.795 28.8 19.39 27.95 20.405 26.63C22.055 26.845 23.785 26.32 25.055 25.05C26.325 23.78 26.85 22.05 26.635 20.4C27.95 19.39 28.8 17.795 28.8 16C28.8 14.205 27.95 12.61 26.63 11.595C26.845 9.94501 26.32 8.21501 25.05 6.94501C23.78 5.67501 22.05 5.15001 20.4 5.36501C19.39 4.05001 17.795 3.20001 16 3.20001ZM17.045 10.22C17.045 9.67001 16.595 9.22001 16.045 9.22001C15.495 9.22001 15.045 9.67001 15.045 10.22V11.09C14.605 11.18 14.16 11.33 13.76 11.57C13.01 12.015 12.375 12.79 12.38 13.915C12.385 14.99 13.01 15.67 13.695 16.085C14.29 16.445 15.045 16.67 15.65 16.855L15.745 16.885C16.44 17.095 16.965 17.265 17.33 17.495C17.635 17.685 17.705 17.835 17.71 18.045C17.715 18.37 17.585 18.565 17.33 18.725C17.03 18.91 16.57 19.02 16.075 19.005C15.44 18.985 14.845 18.785 14.09 18.525C13.96 18.48 13.83 18.435 13.69 18.39C13.165 18.215 12.6 18.5 12.425 19.02C12.25 19.54 12.535 20.11 13.055 20.285C13.165 20.32 13.28 20.36 13.395 20.4C13.88 20.565 14.44 20.76 15.035 20.88V21.78C15.035 22.33 15.485 22.78 16.035 22.78C16.585 22.78 17.035 22.33 17.035 21.78V20.925C17.5 20.84 17.965 20.68 18.375 20.42C19.14 19.945 19.715 19.135 19.7 18.015C19.685 16.935 19.08 16.235 18.385 15.8C17.76 15.405 16.97 15.17 16.345 14.98L16.315 14.97C15.61 14.755 15.085 14.595 14.72 14.375C14.41 14.19 14.37 14.06 14.37 13.91C14.37 13.655 14.475 13.47 14.765 13.295C15.09 13.105 15.565 12.995 16.015 13.005C16.56 13.015 17.16 13.135 17.775 13.295C18.31 13.435 18.855 13.12 19 12.585C19.145 12.05 18.825 11.505 18.29 11.36C17.9 11.255 17.475 11.155 17.035 11.09V10.225L17.045 10.22Z" fill="currentColor"/>
    </svg>
  </span>
</a>
```

Modifiers: `--prompt` (dynamic surface + ring + Cobalt link) · `--guarantee` (theme-independent gradient + seal + trailing arrow).

```css
/* ── Base ── */
.vs-promo-card {
  position: relative;
  box-sizing: border-box;
  display: flex;
  align-items: flex-start;
  gap: var(--vs-space-lg);                     /* 16 — icon → body */
  width: 100%;                                 /* fills the rail slot (--rail-item-w) */
  min-height: 135px;
  padding: var(--vs-space-lg);                 /* 16 */
  border-radius: var(--vs-radius-sm);          /* 8 */
  overflow: hidden;
  isolation: isolate;
  text-decoration: none;                       /* Guarantee renders as <a>; never underline the card */
}

/* Leading icon slot — 56 (ring footprint / seal-in-slot). Component-locked. */
.vs-promo-card__icon {
  flex: 0 0 56px;
  width: 56px; height: 56px;
  display: flex; align-items: center; justify-content: center;
}
.vs-promo-card__icon svg { display: block; }

/* Body */
.vs-promo-card__body { flex: 1 1 auto; min-width: 0; display: flex; flex-direction: column; }
.vs-promo-card__title {
  margin: 0;
  font-size: var(--t-body-size);               /* 16 */
  font-weight: var(--t-body-w-bold);           /* 700 */
  line-height: var(--t-body-lh);
  letter-spacing: var(--t-body-ls-bold);
}
.vs-promo-card__text {
  margin: var(--vs-space-xs) 0 0;              /* 4 — title → text */
  font-size: var(--t-minor-size);              /* 14 */
  font-weight: var(--t-minor-w);               /* 400 */
  line-height: var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls);
  display: -webkit-box; -webkit-box-orient: vertical; overflow: hidden;
}

/* CTA text link (Prompt) — Cobalt, medium, + trailing arrow. NOT a button. */
.vs-promo-card__cta {
  margin-top: var(--vs-space-sm);              /* 8 — text → CTA */
  display: inline-flex; align-items: center; gap: var(--vs-space-xs);  /* 4 — label → arrow */
  align-self: flex-start;
  color: var(--vs-color-primary);
  font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w-med);           /* 500 */
  line-height: var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls-med);
  text-decoration: none;
}
.vs-promo-card__cta .vs-promo-card__arrow-glyph { width: 16px; height: 16px; flex-shrink: 0; }

/* Trailing arrow (Guarantee) — right-pinned, vertically centered, white */
.vs-promo-card__arrow {
  flex: 0 0 16px; width: 16px; height: 16px;
  align-self: center;
  color: var(--vs-white);
}
.vs-promo-card__arrow svg { display: block; width: 100%; height: 100%; }

/* ── Prompt — dynamic theme (surface-container re-themes) ── */
.vs-promo-card--prompt {
  background: var(--vs-color-surface-container);   /* light #EFEFF6 / dark #242947 */
}
.vs-promo-card--prompt .vs-promo-card__title { color: var(--vs-color-on-surface); }
.vs-promo-card--prompt .vs-promo-card__text  {
  color: var(--vs-color-on-surface-2);
  -webkit-line-clamp: 2;                       /* ≤2 lines */
}

/* ── Guarantee — theme-INDEPENDENT brand-accent surface ── */
.vs-promo-card--guarantee {
  /* teal→navy gradient composed from token endpoints (sanctioned accent moment) */
  background: linear-gradient(90deg,
              var(--vs-color-highlight-container),  /* teal-600 #086E88 */
              var(--vs-dark-1));                    /* #101435 navy */
  box-shadow: inset 0 0 0 1px var(--vs-color-accent-dim);  /* 1px teal outline #78E4E8 */
}
.vs-promo-card--guarantee .vs-promo-card__icon  { color: var(--vs-color-accent-dim); }  /* teal seal via currentColor */
.vs-promo-card--guarantee .vs-promo-card__title { color: var(--vs-color-accent-dim); }  /* teal title */
.vs-promo-card--guarantee .vs-promo-card__text  {
  color: var(--vs-white);                      /* white body — theme-independent */
  -webkit-line-clamp: 3;                       /* ≤3 lines */
}

/* Decorative "$" watermark — faint teal, right edge, behind content */
.vs-promo-card__watermark {
  position: absolute; z-index: -1;
  right: calc(-1 * var(--vs-space-sm)); top: 50%;
  transform: translateY(-50%);
  color: var(--vs-color-accent-dim);
  opacity: 0.12;                               /* component-locked decorative opacity */
  pointer-events: none;
}
.vs-promo-card__watermark svg { display: block; }

/* Whole-card tap target (Guarantee <a>) */
.vs-promo-card--guarantee:focus-visible { outline: 2px solid var(--vs-color-outline-focus); outline-offset: 2px; }
```

> **Note on `overflow:hidden` + focus ring.** The card clips the watermark to the rounded corners. If the `:focus-visible` outline is clipped, wrap the outline on a parent or use `outline-offset` beyond the clip — flagged for the parent's harness pass.

## 10. Accessibility

- **Prompt** — the ring is decorative (`aria-hidden`); the title + text carry the message. The `Complete Your Profile →` link is a real `<a>` with a discernible name and its own focus ring.
- **Guarantee** — the whole card is a single `<a>` (whole-card tap); its accessible name is the title + text. The seal, watermark, and trailing arrow are all `aria-hidden` (decorative affordances). Body copy is white on the teal→navy gradient; verify the **left (teal-600) end** holds WCAG AA — white on `#086E88` ≈ 4.9:1 ✓; the darker navy end is well above AA. The **teal title** (`#78E4E8`) on the gradient is a large/bold heading (3:1 UI threshold) and reads as an accent, not body — acceptable.
- **Text scaling** — clamps (2 / 3 lines) prevent overflow but keep the min-height flexible so scaled text grows the card rather than truncating hard.
- Dark contrast is evaluated on the raised surface the card sits on (`--vs-color-surface` `#101435`), not the page canvas.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (title / text / CTA copy, ring completion %, hrefs), and variant selection from §4.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions, the gradient recipe, the icon/seal artwork, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Tokens needed (FLAGGED — not minted here)

None strictly required — every value maps to an existing token. Two things to confirm with the token owner (parent):

1. **Gradient recipe token.** The Guarantee gradient is composed inline from `--vs-color-highlight-container` → `--vs-dark-1`. If VS wants this promo gradient reused elsewhere, promote it to a named recipe token (e.g. `--vs-gradient-promo-guarantee`) alongside `--vs-gradient-highlight`. Not minted here.
2. **Watermark opacity (0.12) and ring diameter (56) / arc (72%)** are commented, component-locked raw values (the sanctioned exception). If a shared "decorative watermark opacity" token is wanted, flag to the parent.

## Open items (pending Vince + parent reconciliation — static-validated only)

1. **Ring colors — brief ↔ source deltas.** The brief specified: track `--vs-indigo-300`, white pin. The **source** draws: track = **white @ 10%** (`--vs-white-10`), pin = **indigo-300** (`#A69FE2`). This spec follows the **source** (track white@10%, pin indigo-300, arc `--vs-color-trust` #5D50CB, disc `#211A58`). Confirm which is canonical.
2. **Prompt surface — source technique vs semantic token.** Source draws the panel as `white @ 10%` over the `#101435` breakout (composited ≈ `#282C49`), which is close to but not exactly `--vs-color-surface-container` dark (`#242947`). Spec uses the **semantic token** `--vs-color-surface-container` (re-themes to `#EFEFF6` in light) per the brief. Confirm the semantic token is preferred over a literal white@10% panel (the latter would not re-theme cleanly to light).
3. **Prompt CTA color — Cobalt (brief) vs indigo-325 (source).** Source renders the CTA (text + arrow) in **`#9B83F7`** (`--vs-indigo-325`) inside a **1px `#9B83F7` outlined pill** (radius 4, ~40px tall). The brief directs a **Cobalt text link + arrow, NOT a button.** Spec follows the brief (Cobalt `--vs-color-primary` plain link). Confirm: (a) Cobalt vs indigo-325 ink, and (b) plain link vs the source's subtle outlined pill.
4. **Title size.** Measured cap-height resolves to `--t-body` (16) bold — matching the Card title. The brief estimated ~subhead 18 / heading 20. Spec uses **16 bold** (source-faithful). Bump if Vince wants more presence.
5. **Card radius.** Measured **8** (`--vs-radius-sm`), not the brief's provisional 12 (`--vs-radius-md`). Spec uses 8.
6. **No headless renderer in the sandbox** → demo is token-resolved + structurally balanced, **pending Vince eyeball**.

## Changelog

- **v1.0 — July 1 2026.** Built from the Shop screen "Up Next For You" source render. Two variants: `--prompt` (dynamic surface-container, indigo progress ring, Cobalt text-link CTA) and `--guarantee` (theme-independent teal→navy brand gradient, `iconBadgeDollar` seal, faint "$" watermark, trailing-arrow CTA, whole-card tap). Geometry + colors measured from the source SVG (radius 8, icon slot 56, title 16 bold, gradient `#086E88→#101435`, outline `#78E4E8`). All values tokenized; six open items flagged (ring/CTA colors, surface technique, title size, radius) for Vince + parent reconciliation. Spec + scratch demo shipped together; contact-sheet wiring owned by the parent.
- **Phase-2 restructure — July 6 2026.** Poured into the Phase-2 component template (§1–§11) — layout only, zero value changes. Provenance pointers stripped to the repo ledger; app-package cross-ref corrected (linear Progress Bar → `components-progress-bar.md`); `iconBadgeDollar` registry status updated (now registered in `shared/icons.md`).
