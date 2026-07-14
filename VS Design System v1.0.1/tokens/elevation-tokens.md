# Elevation & Stacking Tokens (SHARED)

**Platform:** SHARED · **Namespace:** `--vs-elev-*` + `--vs-shadow-*` (elevation / z-axis depth) · `--vs-z-*` (stacking / z-index) — two families, one file, clearly sectioned below
**Status:** SOLIDIFIED — v1.1 (May 2026: added the `--vs-z-*` stacking scale, promoted from an inline reference in `components-overlays.md` (web package)) · Phase-2 restructure July 6 2026 (layout only — zero value changes; stale nav-chrome placements moved to Superseded)

> This file defines two related-but-distinct token families:
>
> 1. **Elevation** — five box-shadow levels that communicate z-axis depth across all surfaces (light + dark variants), plus a small-chrome control shadow.
> 2. **Stacking (z-index)** — a numeric z-index scale that orders overlays, nav, banners, and chrome.
>
> Elevation is *visual*: how high above the canvas does this surface look? Stacking is *positional*: which surface is in front of which when they overlap? A modal at `--vs-elev-4` also has the highest z-index (`--vs-z-modal`); they're related but not interchangeable.
>
> Components reference the highest-level token that exists — a hand-authored `box-shadow` or a numeric `z-index` literal in component CSS is a defect. Import order: `color-tokens.md` first (for `--vs-color-shadow`), then this file.

---

## 1. Token tables

`--vs-elev-0..4` are **theme-resolved via `[data-theme]` (Approach A)** — one name, two values (light = navy-ink drop shadows; dark = white @ 10% glow). The `--vs-elev-{N}-on-dark` and `--vs-shadow-control*` tokens are **fixed** (no `[data-theme]` override — they already target a specific surface). The `--vs-z-*` scale is theme-invariant by nature.

### 1A. Elevation — `--vs-elev-*` / `--vs-shadow-*`

#### Mental model

VS products are constructed of layers on the z-axis. Elevation visualizes those layers using drop shadows. **Higher on the z-axis = larger shadow.** Five levels cover the full system:

| Level | Depth | Example use |
|---|---|---|
| **0** | Flush with canvas | Backgrounds, fixed-in-place elements, inline text |
| **1** | Subtly raised | **Nav chrome (App Bar, Bottom Tab Bar)**, cards at rest, carousel items, scrolling listings |
| **2** | Emphasized raise | Hovered/focused cards, floating toggle panels, emphasized listings |
| **3** | Raised above scroll | Sticky CTAs (Sticky Button at checkout), dropdowns/popovers/menus |
| **4** | Modal layer | Overlays: Modals, Dialogs, Bottom Sheets, Drag state. (App Snackbar = **elev-3** per its own spec — Vince, July 7 2026: the component spec's level is canonical) |

> **Nav chrome uses elev-1, not elev-3** (corrected May 14, 2026 per Vince directive). The original v1.0 spec text put fixed headers and tab bars at elev-3 ("raised above scroll"). In practice that reads too heavy — the source SVGs for App Bar and Bottom Tab Bar both render a soft 0/1/4 single-layer shadow that's `elev-1`. Reserve `elev-3` for content that genuinely sits **above** the bar (sticky CTAs that float over scrolling content, dropdowns, popovers).

Shadows are **short-offset and soft** — they indicate depth, not drama. Never use heavy theatrical shadows.

#### Shadow ink

```css
--vs-color-shadow: #04092C;   /* Dark Navy — the system ink (owned by color-tokens.md) */
```

VS uses the same ink color (`#04092C`) for shadow as for scrim, text, and image-protect overlays. This keeps every "darkening over surface" signal in one family. Shadow is composed as that ink at per-level alpha. `color-tokens.md` **owns** `--vs-color-shadow` (including its dark-theme value, `rgba(255, 255, 255, 0.10)`); this file composes the elevation recipes from that ink.

> **Decision (resolved April 22, 2026):** Adopted `#04092C` (Dark Navy — ramp slot `--vs-gray-700` since the July 1 2026 gray-ramp re-slot; historically labeled "Gray 6") as the system shadow ink after eye-testing it head-to-head against Gray 500 (`#474B5E`). The cool-navy cast reads as physical weight rather than a generic neutral drop, and unifying shadow with scrim/text/image-protect under one ink keeps every "darkening over surface" cue in the same family.

#### Elevation token table

| Token | Light (`:root`) | Dark (`[data-theme="dark"]`) | Role / use |
|---|---|---|---|
| `--vs-elev-0` | `none` | `none` | Flush — backgrounds, inline elements |
| `--vs-elev-1` | `0 1px 4px rgba(4,9,44,0.25), 0 0 2px rgba(4,9,44,0.10)` | `0 1px 4px rgba(255,255,255,0.10)` | Cards at rest, carousel items, nav chrome (App Bar, Bottom Tab Bar) |
| `--vs-elev-2` | `0 2px 8px rgba(4,9,44,0.25), 0 1px 3px rgba(4,9,44,0.10)` | `0 2px 8px rgba(255,255,255,0.10)` | Hovered/focused cards, floating panels, emphasized listings |
| `--vs-elev-3` | `0 3px 12px rgba(4,9,44,0.30), 0 1px 4px rgba(4,9,44,0.12)` | `0 3px 12px rgba(255,255,255,0.10)` | Sticky CTAs, dropdowns, popovers, menus |
| `--vs-elev-4` | `0 4px 16px rgba(4,9,44,0.30), 0 2px 6px rgba(4,9,44,0.12)` | `0 4px 16px rgba(255,255,255,0.10)` | Modal layer — modals, dialogs, bottom sheets, drag state (app Snackbar = elev-3 per its spec) |

**Fixed tokens (no `[data-theme]` override):**

| Token | Value | Role / use |
|---|---|---|
| `--vs-elev-{0–4}-on-dark` | light recipe + `inset 0 1px 0` white highlight (6/8/10/12%) | Elements on an always-dark surface (hero, dark nav, marketing dark canvas) — §2A |
| `--vs-shadow-control` | `0 1px 2px rgba(4,9,44,0.15), 0 0 0 1px rgba(4,9,44,0.06)` | Small (32–44px) tappable controls — §2A control-shadow exception |
| `--vs-shadow-control-on-dark` | `0 1px 2px rgba(0,0,0,0.25), inset 0 1px 0 rgba(255,255,255,0.10)` | Same controls on a dark surface |

#### Copy-paste reference — canonical elevation CSS

```css
:root {

  /* ============================================================
     ELEVATION SCALE
     Two-layer box-shadow. Primary layer provides the ambient spread;
     key layer is a tighter near-shadow at lower opacity for definition.
     Source spec: 0x, Ny, (N×4)b, opacity per step.
     ============================================================ */

  /* Elevation 0 — Flush. No shadow. */
  --vs-elev-0: none;

  /* Elevation 1 — Nav chrome (App Bar, Bottom Tab Bar), scrolling cards,
                    carousel items, cards at rest. */
  --vs-elev-1:
    0 1px 4px rgba(4, 9, 44, 0.25),
    0 0   2px rgba(4, 9, 44, 0.10);

  /* Elevation 2 — Emphasized scrolling element, floating panels,
                    hover/focus raise on level-1 cards. */
  --vs-elev-2:
    0 2px 8px rgba(4, 9, 44, 0.25),
    0 1px 3px rgba(4, 9, 44, 0.10);

  /* Elevation 3 — Raised above scroll: sticky CTAs (Sticky Button,
                    Checkout Bar), dropdowns, popovers, menus.
                    Nav chrome is elev-1, NOT elev-3 (May 14 2026). */
  --vs-elev-3:
    0 3px 12px rgba(4, 9, 44, 0.30),
    0 1px  4px rgba(4, 9, 44, 0.12);

  /* Elevation 4 — Modal layer: Modals, Dialogs, Bottom Sheets,
                    Snack Bars, Toasts, Drag state. */
  --vs-elev-4:
    0 4px 16px rgba(4, 9, 44, 0.30),
    0 2px  6px rgba(4, 9, 44, 0.12);

  /* ============================================================
     ON-DARK ELEVATION SCALE
     For elements rendered on dark surfaces (Dark Navy hero, dark
     nav, marketing dark canvas). Same shadow geometry as the
     light-surface scale, plus a 1px inset top highlight that does
     the visible "lift" work — pure shadow on near-black reads
     barely at all.

     Use these tokens any time the surface beneath the elevated
     element is darker than ~Gray 500. Don't mix them with the
     light-surface scale.
     ============================================================ */

  /* Elevation 0 (on dark) — Flush. No shadow, no highlight. */
  --vs-elev-0-on-dark: none;

  /* Elevation 1 (on dark) */
  --vs-elev-1-on-dark:
    0 1px 4px rgba(4, 9, 44, 0.25),
    0 0   2px rgba(4, 9, 44, 0.10),
    inset 0 1px 0 rgba(255, 255, 255, 0.06);

  /* Elevation 2 (on dark) */
  --vs-elev-2-on-dark:
    0 2px 8px rgba(4, 9, 44, 0.25),
    0 1px 3px rgba(4, 9, 44, 0.10),
    inset 0 1px 0 rgba(255, 255, 255, 0.08);

  /* Elevation 3 (on dark) */
  --vs-elev-3-on-dark:
    0 3px 12px rgba(4, 9, 44, 0.30),
    0 1px  4px rgba(4, 9, 44, 0.12),
    inset 0 1px 0 rgba(255, 255, 255, 0.10);

  /* Elevation 4 (on dark) — Modal layer over a dark scrim/canvas. */
  --vs-elev-4-on-dark:
    0 4px 16px rgba(4, 9, 44, 0.30),
    0 2px  6px rgba(4, 9, 44, 0.12),
    inset 0 1px 0 rgba(255, 255, 255, 0.12);

  /* ============================================================
     CONTROL SHADOW (separate from elevation scale)
     A barely-there drop + 1px hairline ring tuned for small,
     tappable UI controls (32–44px): icon buttons, FABs at rest,
     slider thumbs during drag, switch thumbs on emphasized states,
     chips on hover (un-pressed) and chips on pressed+hover.

     This is NOT an elevation level. Small chrome is rarely
     "floating" the way a card or modal is — it's tappable. The
     control shadow gives the lift signal without competing with
     the cards or panels these controls live near.

     Use this token any time `--vs-elev-1` looks too strong on a
     small element (rule of thumb: anything under ~44px). For
     carousel chevrons, navigation icon buttons, segmented control
     thumbs, etc. on a light surface, prefer border + state tint
     (no shadow at all).
     ============================================================ */

  --vs-shadow-control:
    0 1px 2px rgba(4, 9, 44, 0.15),
    0 0   0 1px rgba(4, 9, 44, 0.06);

  --vs-shadow-control-on-dark:
    0 1px 2px rgba(0, 0, 0, 0.25),
    inset 0 1px 0 rgba(255, 255, 255, 0.10);

}


/* ================================================================
   DARK-THEME ELEVATION SHADOWS — white @ 10% (May 14, 2026 — Vince)
   ────────────────────────────────────────────────────────────────
   On dark surfaces, dark-navy drop shadows disappear into the canvas.
   Material 3 dark theme commonly elevates surfaces with a subtle
   WHITE overlay/glow rather than a classical drop shadow.

   These overrides replace the 5-level elevation scale when
   [data-theme="dark"] is active. Single-layer white shadows at the
   same geometric offsets/blurs as the light scale, with white@10%
   per Vince's directive. The result reads as a soft glow halo
   under each elevated surface.

   Components using --vs-elev-1..4 re-resolve automatically.
   The *-on-dark legacy tokens are kept for components that
   explicitly opt into the original two-layer dark scale.
   ================================================================ */

[data-theme="dark"] {
  --vs-elev-0: none;
  --vs-elev-1: 0 1px  4px rgba(255, 255, 255, 0.10);
  --vs-elev-2: 0 2px  8px rgba(255, 255, 255, 0.10);
  --vs-elev-3: 0 3px 12px rgba(255, 255, 255, 0.10);
  --vs-elev-4: 0 4px 16px rgba(255, 255, 255, 0.10);
}
```

#### Token-anatomy reference

Each light-scale level is composed of exactly two layers:

```
--vs-elev-{N}:
  0 {y}px {blur}px rgba({shadow-color}, {primary-alpha}),   ← ambient layer
  0 {y/2}px {blur/4}px rgba({shadow-color}, {key-alpha});    ← key layer (tighter, faint)
```

- **Ambient layer** matches the spec's listed `Ny / Nblur / N%` values.
- **Key layer** is roughly half the Y-offset and a quarter of the blur at ~40% of the primary alpha. This provides crispness at the edge so shadows don't look washed out.

### 1B. Stacking — `--vs-z-*`

The z-index scale orders overlays, chrome, and floating UI when surfaces overlap. Elevation answers *"how high does it look?"*; stacking answers *"which one is in front?"*. Always use a token — never hardcode a `z-index` literal in component CSS.

#### Stacking token table

| Token | Value | Role / use |
|---|---|---|
| `--vs-z-base` | `0` | Default — element flows with the page |
| `--vs-z-raised` | `1` | Local stacking lift within a component (e.g., link column above an accent shape) |
| `--vs-z-sticky` | `100` | Sticky elements within scrolling content (sub-nav, sticky table headers, persistent in-page CTAs) |
| `--vs-z-fab` | `1000` | Floating action button — sits above page content but below any chrome that lifts on scroll |
| `--vs-z-toast` | `1100` | Toasts and snackbars — above FAB so dismissal cue is reachable |
| `--vs-z-tooltip` | `2000` | Tooltips — above all chrome but below anything modal-class |
| `--vs-z-dropdown` | `4000` | Dropdown menus, popovers, autocomplete panels, dropdown chips |
| `--vs-z-backdrop` | `5000` | Scrim that sits *under* its host overlay; dims everything below |
| `--vs-z-banner` | `5050` | System-level banners (e.g., a "service degraded" page-wide banner) |
| `--vs-z-nav` | `6000` | Sticky top nav / bottom nav — above page banners so it never gets occluded |
| `--vs-z-sheet` | `6050` | Bottom sheet — sits *above* sticky nav so the nav doesn't poke through |
| `--vs-z-modal` | `7000` | Dialogs, full-screen mobile dialogs — highest interactive surface |
| `--vs-z-spinner` | `8000` | Page-blocking spinners (route transitions, hard load gates) |
| `--vs-z-alert` | `9000` | System-level critical alerts that must be acknowledged before any other UI is interactive |

#### Copy-paste reference — canonical stacking CSS

```css
:root {

  /* ============================================================
     STACKING SCALE — z-index tokens
     Numeric gaps (50, 1000) leave room for adjacent layers without
     re-numbering the world. Always reference these tokens; never
     hardcode a numeric z-index in component CSS.
     ============================================================ */

  /* Base layer — default page flow */
  --vs-z-base:        0;     /* Default — flush with the canvas */
  --vs-z-raised:      1;     /* Local stacking lift (e.g., a footer column above its bg accent) */
  --vs-z-sticky:    100;     /* Sticky sub-nav, sticky table headers — within scrolling content */

  /* Floating chrome — content lives below, chrome lives above */
  --vs-z-fab:      1000;     /* Floating action button */
  --vs-z-toast:    1100;     /* Toasts / snackbars */
  --vs-z-tooltip:  2000;     /* Tooltips (highest "tip-of-the-iceberg" overlay) */

  /* Menus / popovers — interactive overlays anchored to a control */
  --vs-z-dropdown: 4000;     /* Dropdown menus, popovers, context menus, autocomplete */

  /* Modal-class surfaces — block the page beneath */
  --vs-z-backdrop: 5000;     /* Scrim backdrop (dialog/sheet underlay) */
  --vs-z-banner:   5050;     /* System-level banners (above scrim, below nav) */
  --vs-z-nav:      6000;     /* Sticky navigation header / bottom nav */
  --vs-z-sheet:    6050;     /* Bottom sheet (above sticky nav) */
  --vs-z-modal:    7000;     /* Dialog / modal (highest interactive surface) */

  /* System-level — block everything */
  --vs-z-spinner:  8000;     /* Page-blocking loading spinners (route transitions) */
  --vs-z-alert:    9000;     /* Critical, system-level alerts that must be acknowledged */

}
```

#### Stacking visualization

```
┌──── --vs-z-alert     9000 ─── Critical system alert (rare)
├──── --vs-z-spinner   8000 ─── Page-blocking spinner
├──── --vs-z-modal     7000 ─── Dialog / modal
├──── --vs-z-sheet     6050 ─── Bottom sheet
├──── --vs-z-nav       6000 ─── Sticky nav (top + bottom)
├──── --vs-z-banner    5050 ─── System banners
├──── --vs-z-backdrop  5000 ─── Scrim underlay (sits below its host overlay)
├──── --vs-z-dropdown  4000 ─── Menus, popovers, autocomplete
├──── --vs-z-tooltip   2000 ─── Tooltips
├──── --vs-z-toast     1100 ─── Toasts / snackbars
├──── --vs-z-fab       1000 ─── Floating action button
├──── --vs-z-sticky     100 ─── Sticky in-flow elements
├──── --vs-z-raised       1 ─── Local stacking lift
└──── --vs-z-base         0 ─── Default flow
```

---

## 2. Usage rules

### 2A. Elevation usage

#### Per-level usage guide

| Token | Y-offset | Blur | Alpha (primary) | Usage |
|---|---|---|---|---|
| `--vs-elev-0` | — | — | — | Page backgrounds, inline elements, anything flush with the canvas |
| `--vs-elev-1` | 1px | 4px | 25% | Nav chrome (App Bar, Bottom Tab Bar), cards at rest, carousel items, scrolling-feed tiles, event cards |
| `--vs-elev-2` | 2px | 8px | 25% | Hovered cards, emphasized list items, floating panels (date picker popovers at rest) |
| `--vs-elev-3` | 3px | 12px | 30% | Sticky CTAs (Sticky Button at checkout, Checkout Bar), dropdown menus, popovers, context menus |
| `--vs-elev-4` | 4px | 16px | 30% | Modals, dialogs, bottom sheets, toasts, snack bars, drag-state element |

#### Control shadow (small-chrome exception)

The 5-level scale is tuned for surfaces — cards, panels, sheets, modals. It's intentionally too strong for small tappable controls (chevrons, icon buttons, FABs at rest, slider/switch thumbs, chips on hover). For those, use the dedicated `--vs-shadow-control` token instead.

| Token | Recipe | Use |
|---|---|---|
| `--vs-shadow-control` | `0 1px 2px rgba(4,9,44,0.15)` + `0 0 0 1px rgba(4,9,44,0.06)` hairline | Small (32–44px) tappable controls that should feel lifted but live next to elevated surfaces. |
| `--vs-shadow-control-on-dark` | `0 1px 2px rgba(0,0,0,0.25)` + `inset 0 1px 0 rgba(255,255,255,0.10)` | Same controls on a dark surface. |

**When to use which:**

| Situation | Use |
|---|---|
| Carousel chevrons, icon buttons, dropdown carets that sit *inside* a frame or panel | `--vs-elev-0` + `1px var(--vs-color-outline)` border (no shadow) |
| FAB at rest (genuinely floating over content) | `--vs-shadow-control` (was `--vs-elev-1` — too strong at 56px round) |
| Slider thumb during drag | `--vs-shadow-control` (was `--vs-elev-2` — too strong at 20px) |
| Switch thumb | `--vs-elev-0` + `1px outline` (no shadow needed at this size) |
| Chip on hover (un-pressed) | `--vs-shadow-control` — subtle lift, hover-only signal |
| Chip on pressed + hover | `--vs-shadow-control` — chip re-lights when re-hovered after selection |
| Chip on pressed (committed) | `0 1px 2px rgba(4,9,44,0.08)` /* component-locked */ — subtle glow, "lit but settled" |
| Anything ≥ 60px on its longest edge that's actually floating | Use the standard `--vs-elev-{N}` scale |

**Why a separate token, not a sixth elevation step?** The five elevation levels are a *layer hierarchy* — each step means "above the layer below it." A control shadow isn't a position on that hierarchy; it's a perceptual treatment to communicate "tappable" without competing with the surfaces nearby. Conflating them would force every component author to ask "is my icon button at elev-1 above or below the card it sits on?" — which is the wrong question.

#### Component-to-elevation map

Cross-reference for every component that elevates. Derived from the v1.0 component specs; nav-chrome rows carry the May 14 2026 correction (shipped demos render App Bar + Bottom Tab Bar at `elev-1`).

| Component | Default level | Raised state |
|---|---|---|
| Event card (listing feed) | `--vs-elev-1` | `--vs-elev-2` on hover |
| Ticket row (seat-selection) | `--vs-elev-0` | — |
| Carousel card | `--vs-elev-1` | `--vs-elev-2` on hover |
| Navigation header (compressed on scroll) | `--vs-elev-0` at top → `--vs-elev-1` scrolled | — |
| Bottom nav bar (Bottom Tab Bar) | `--vs-elev-1` | — |
| Tab bar (sticky) | `--vs-elev-1` | — |
| Sticky CTA (Sticky Button · Checkout Bar) | `--vs-elev-3` | — |
| Dropdown / popover / menu | `--vs-elev-3` | — |
| Tooltip | `--vs-elev-2` | — |
| Toast (web) | `--vs-elev-4` | — |
| Snackbar (app) | `--vs-elev-3` | — per its spec (`components-snackbar.md`, app package) — Vince, July 7 2026 |
| Modal / dialog | `--vs-elev-4` | — |
| Bottom sheet | `--vs-elev-4` | — |
| FAB (floating action button) | `--vs-shadow-control` (rest) | `--vs-elev-3` on hover/menu-open; `--vs-elev-0` + border on press |
| Carousel / scrolling-feed chevron buttons | `--vs-elev-0` + `1px outline` | bg tint on hover/active (no shadow) |
| Icon button (in-frame) | `--vs-elev-0` + `1px outline` | bg tint on hover/active (no shadow) |
| Slider thumb | `--vs-elev-0` + `1px outline` (rest) | `--vs-shadow-control` on drag |
| Switch thumb | `--vs-elev-0` + `1px outline` | — |
| Chip (Neutral / Cobalt / Teal) | `--vs-elev-0` (flat, rest) | `--vs-shadow-control` on hover; subtle glow `0 1px 2px rgba(4,9,44,0.08)` on pressed; `--vs-shadow-control` again on pressed+hover |
| Drag state (any element) | `--vs-elev-4` | — |

#### Elevation rules — do / don't

1. **Don't hand-author shadows.** Always use a token. If a component needs something different, raise the need — don't invent a new shadow value inline.
2. **Never skip levels for "drama."** A modal at `--vs-elev-4` is already the strongest signal in the system. There is no elevation 5.
3. **Shadows don't replace borders.** Low-elevation components (`elev-0`, `elev-1`) that need separation on a white-adjacent surface still use `--vs-color-outline` (`#D3D3DC`) — elevation is for *layer* hierarchy, borders are for *edge* definition.
4. **Hover elevates by exactly one step.** An event card at `--vs-elev-1` goes to `--vs-elev-2` on hover, not `--vs-elev-3`. Pressed/active either stays at the hover level or drops back to the rest level — never elevates further.
5. **Dark surfaces.** Shadows work the same on dark surfaces (nav header, hero canvas) but read less strongly because `#04092C` at 25% on `#04092C` is barely perceptible. For elevation on dark surfaces, prefer a **1px top highlight** (`inset 0 1px 0 rgba(255,255,255,0.08)`) in addition to the shadow — the highlight does the visual work. The `--vs-elev-{N}-on-dark` tokens bake this highlight in; use them rather than composing by hand (see the dark-surface pattern below).
6. **Don't animate shadow on every state change.** Animate only the *shadow token* transition — defined in `state-tokens.md` (currently `--vs-duration-fast` 130ms / `--vs-ease-standard` `cubic-bezier(0.3, 0, 0, 1)`). Avoid animating between elevation levels faster than 100ms; it reads as flicker.

#### Dark-surface elevation pattern

Use the dedicated `--vs-elev-{N}-on-dark` tokens whenever the surface beneath the elevated element is dark (Dark Navy hero, dark navigation, marketing dark canvas). They bake in the 1px inset top highlight that does the visible "lift" work — pure shadow on near-black reads barely at all.

```css
/* Dark-surface card (e.g., card on dark navy hero) */
.vs-card--on-dark {
  background-color: var(--vs-color-surface-dark-dim);   /* #211A58 */
  box-shadow: var(--vs-elev-2-on-dark);                 /* shadow + inset top highlight, baked in */
}

/* Dark-surface modal (e.g., dialog on dark canvas) */
.vs-modal--on-dark {
  background-color: var(--vs-color-surface-dark-dim);
  box-shadow: var(--vs-elev-4-on-dark);
}
```

**Inset highlight values per level** — the highlight scales with elevation so higher layers feel more illuminated:

| Token | Inset highlight alpha |
|---|---|
| `--vs-elev-0-on-dark` | none |
| `--vs-elev-1-on-dark` | 6% white |
| `--vs-elev-2-on-dark` | 8% white |
| `--vs-elev-3-on-dark` | 10% white |
| `--vs-elev-4-on-dark` | 12% white |

**Don't mix scales.** A card on a dark surface uses `--vs-elev-{N}-on-dark`; a card on white uses `--vs-elev-{N}`. Components rendered on both surfaces (e.g., a tooltip that may appear over either) should switch tokens contextually rather than averaging.

**On-dark vs dark theme — pick the right mechanism.** The `-on-dark` tokens are for elements sitting on an *always-dark* surface regardless of theme (hero, marketing dark canvas). Theme-driven dark mode needs no opt-in: `--vs-elev-1..4` re-resolve to the white@10% glow automatically under `[data-theme="dark"]`.

#### Transitions

Elevation changes should animate through the standard interaction-state transition:

```css
.vs-card {
  box-shadow: var(--vs-elev-1);
  transition: box-shadow var(--vs-state-transition-duration) var(--vs-state-transition-easing);
  /* --vs-duration-fast 130ms / --vs-ease-standard cubic-bezier(0.3, 0, 0, 1) — see state-tokens.md */
}

.vs-card:hover {
  box-shadow: var(--vs-elev-2);
}
```

Never animate shadow offsets or blur via `transform: translateY()`. Let the shadow scale do the visual work — transforms are for motion, not depth.

#### Accessibility

- Shadows are **decorative only**. They must never be the sole signal for an interactive state (use color, border, or label changes in addition).
- For users with **reduced motion** preferences, the transition duration drops to 0 — the end-state shadow applies instantly but without ease:

```css
@media (prefers-reduced-motion: reduce) {
  .vs-card {
    transition-duration: 0s;
  }
}
```

- Shadows do not count toward WCAG contrast checks — a card at `--vs-elev-1` on white still needs its own surface/text contrast to meet AA.

### 2B. Stacking usage

#### Backdrop pairing rule

A backdrop and its host overlay are a pair: the backdrop sits *below* its host so the host stays bright on a dimmed page. Pairings:

| Host overlay | Host token | Backdrop token |
|---|---|---|
| Modal / dialog | `--vs-z-modal` (7000) | `--vs-z-backdrop` (5000) |
| Bottom sheet | `--vs-z-sheet` (6050) | `--vs-z-backdrop` (5000) |
| Drawer (mobile nav) | `--vs-z-modal` (7000) | `--vs-z-backdrop` (5000) |

A single `--vs-z-backdrop` works for all modal-class hosts because no two modal surfaces are ever open simultaneously. If a future need stacks two scrims (e.g., dialog over sheet), introduce `--vs-z-backdrop-2` rather than mutating values.

#### Stacking rules — do / don't

1. **Always reference a token.** Never `z-index: 5000` in component CSS — always `z-index: var(--vs-z-backdrop)`.
2. **Pick the closest fit; don't invent values.** If a new layer is needed, propose a new token (PR'd into this file) so the scale stays the system's source of truth.
3. **Local stacking contexts beat global z-index every time.** Inside a component, prefer `position: relative` + `--vs-z-raised` / `--vs-z-base` rather than reaching into the global scale. Keep the global tokens for components that genuinely overlap the rest of the page.
4. **The numeric gaps are intentional.** 1000-step gaps (and 50-step micro-gaps for paired layers) leave room for new tokens without renumbering. Don't fill the gaps with literals just because they're available.
5. **Components specced before this file landed (May 2026)** may reference these tokens; they're not optional. The scale itself was first documented inside `components-overlays.md` (web package) — that section now defers to this file as the source of truth.

#### Relationship to elevation

| Stacking layer | Typical elevation pairing |
|---|---|
| `--vs-z-modal` (modal) | `--vs-elev-4` |
| `--vs-z-sheet` (bottom sheet) | `--vs-elev-4` |
| `--vs-z-nav` (sticky nav) | `--vs-elev-1` (nav chrome — May 14 2026 correction) |
| `--vs-z-dropdown` (menu) | `--vs-elev-3` |
| `--vs-z-tooltip` (tooltip) | `--vs-elev-2` |
| `--vs-z-toast` (toast) | `--vs-elev-4` |
| `--vs-z-fab` (FAB at rest) | `--vs-shadow-control` (small-chrome exception) |
| `--vs-z-banner` (banner) | `--vs-elev-1` (subtle lift; sits beneath nav) |

Elevation handles *appearance*; stacking handles *order*. Most components only need to think about one of the two at a time.

### 2C. Shared plumbing

#### Requesting a new token

**Agents never mint tokens** — if no level, control shadow, or z-slot fits, flag "I need X" to the parent/Vince rather than hardcoding a value or inventing a token. New elevation needs enter as a named treatment (like `--vs-shadow-control`), never as an unofficial "elev-5"; new stacking needs enter as a new token in a reserved gap, never as a literal.

#### Contact-sheet sync

New or changed tokens must be manually mirrored into both contact sheets' inline `:root` **and** `[data-theme="dark"]` blocks — `vs-web-contact-sheet.html` (web package) and `vs-app-contact-sheet.html` (app package). `sync-bundles` does NOT do this.

#### Relationship to other token files

| File | Relationship |
|---|---|
| `color-tokens.md` | Owns `--vs-color-shadow` (light `#04092C` · dark `rgba(255,255,255,0.10)`); this file composes shadows from that ink. |
| `state-tokens.md` | Owns `--vs-state-transition-duration` / `-easing` used for shadow transitions. Drag state (`--vs-state-drag`) pairs with `--vs-elev-4`. |
| `motion-tokens.md` | Provides the underlying timing vocabulary if a component needs a custom elevation transition. |
| `shape-tokens.md` | Radii; a card's radius should match its elevation level visually (larger cards typically = higher radius = higher elevation). |
| `components-overlays.md` (web package) | Consumer of `--vs-z-*` tokens for backdrop, dialog, sheet, tooltip, dropdown stacking. The z-index reference table previously lived inside that file; it has been promoted to this file as the canonical source. |

#### Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-04-22 | Shadow ink = `#04092C` (Dark Navy), not Gray 500 `#474B5E` | Eye-tested head-to-head: the cool-navy cast reads as physical weight; one ink unifies shadow with scrim/text/image-protect. |
| 2026-04-22 | On-dark elevation shipped as `--vs-elev-{N}-on-dark` (5 tokens, 0–4) | Each bakes the inset top highlight at a per-level alpha (6/8/10/12%) so component authors don't compose it by hand. |
| 2026-05-14 | **Nav chrome = `elev-1`, not `elev-3`** (Vince directive) | elev-3 reads too heavy on fixed bars; source App Bar + Bottom Tab Bar render a soft 0/1/4 shadow = elev-1. elev-3 reserved for content above the bar (sticky CTAs, dropdowns, popovers). |
| 2026-05-14 | Dark-theme elevation = single-layer **white @ 10%** glow via `[data-theme="dark"]` (Vince directive) | Navy-ink shadows disappear on a dark canvas; a soft white halo (Material-3-style) does the lift work. |
| OPEN | `--vs-elev-0` semantics: `none` vs `0 0 0 transparent` for transition safety | `none` is cleaner but can't animate to/from — revisit if elevation state changes show jitter. Current value is `none`. |

---

## 3. Anti-drift contract

> Consume tokens by name only. Never hand-author a `box-shadow` or hardcode a numeric `z-index` in component CSS or demos; never restate a resolved shadow recipe in a component spec except as a parenthetical comment.
>
> - **The elevation scale ends at 4.** There is no `--vs-elev-5` — never invent one, never skip levels for drama, and hover raises by exactly one step.
> - **Nav chrome is `elev-1`.** Never "promote" the App Bar, Bottom Tab Bar, or sticky tab bars back to `elev-3` — that placement was corrected May 14 2026 and lives only in the Superseded footnote.
> - **Small chrome (< ~44px) uses `--vs-shadow-control`,** never `--vs-elev-1`; in-frame icon buttons and chevrons use border + tint, no shadow at all.
> - **Don't mix scales.** `-on-dark` tokens are for always-dark surfaces; theme-driven dark mode is automatic via `[data-theme="dark"]` — never author side-by-side light/dark shadow forks in markup.
> - **Never invent z-slots.** The scale is exactly the 14 tokens in §1B (`--vs-z-header`, `--vs-z-999`, and half-step literals do not exist — check the table, don't extrapolate). The numeric gaps are reserved for future tokens, not for literals.
> - **Backdrops pair below their host** per §2B — never give a scrim its host's z-token.
> - **Email/marketing use:** these tokens may serve as a tailored base per the package router's email/marketing mode — tailor at the consuming template, never by forking the scales.

---

## Superseded values (footnote — never build from this section)

| Superseded value | Where it lived | Dropped | Reason |
|---|---|---|---|
| `--vs-elev-3` described as "Fixed headers, tab bars, sticky elements that content scrolls beneath" | `:root` CSS comment + per-level usage guide | 2026-05-14 (moved here 2026-07-06) | Vince nav-chrome correction: nav chrome (App Bar, Bottom Tab Bar) = `elev-1`; `elev-3` reserved for sticky CTAs/dropdowns/popovers. Shipped contact sheets render nav chrome at `elev-1`. |
| Navigation header (scrolled) = `--vs-elev-3` · Bottom nav bar = `--vs-elev-3` · Tab bar (sticky) = `--vs-elev-3` | Component-to-elevation map | 2026-05-14 (moved here 2026-07-06) | Same correction — these rows pre-dated the May 14 directive and contradicted the mental-model callout in this file. Corrected to `elev-1`. |
| `--vs-z-nav` paired with `--vs-elev-3` (when scrolled) | Relationship-to-elevation table | 2026-05-14 (moved here 2026-07-06) | Same correction — nav pairing is `elev-1`. |
| Shadow transition restated as `150ms / cubic-bezier(0.2, 0, 0, 1)` | Elevation rule 6 + Transitions comment | 2026-06-05 (moved here 2026-07-06) | Motion migration: `state-tokens.md` now binds `--vs-state-transition-duration` → `--vs-duration-fast` (130ms) and `--vs-state-transition-easing` → `--vs-ease-standard` (`cubic-bezier(0.3, 0, 0, 1)`). The token bindings were always correct; only the restated literals were stale. |
