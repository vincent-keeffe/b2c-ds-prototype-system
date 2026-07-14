# Interaction State Tokens (SHARED)

**Platform:** SHARED · **Namespace:** `--vs-state-*` (+ companion sets `--vs-focus-ring-*` focus ring · `--vs-touch-target-*` hit-area minimums)
**Status:** SOLIDIFIED — v1.0 (April 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes; three stale April-draft snippets moved to the Superseded footnote)

> This file defines the complete VS interaction state system — a consistent set of rules for hover, focus, pressed, disabled, error, and drag states across all interactive components. Components reference the highest-level token that exists (an opacity step, the focus-ring set, the transition pair); raw opacity, ring, or timing values in component specs or demos are defects.

---

## 1. Token table

State-layer opacities are **theme-invariant**: one value in light and dark — the *on-color they multiply* is what flips with the theme, not the opacity. The focus-ring color is theme-resolved through its `color-tokens.md` binding.

### State-layer opacities

| Token | Value | Role / use |
|---|---|---|
| `--vs-state-hover` | `0.08` | 8% — hover on any surface |
| `--vs-state-focus` | `0.12` | 12% — keyboard focus |
| `--vs-state-pressed` | `0.12` | 12% — tap / click active |
| `--vs-state-drag` | `0.16` | 16% — drag/reorder (elevated state; pairs with `--vs-elev-4`, see `elevation-tokens.md`) |
| `--vs-state-selected` | `0.12` | 12% — selected chip, active toggle |

### Focus ring

| Token | Binding / value | Resolves (light · dark theme) | Note |
|---|---|---|---|
| `--vs-focus-ring-color` | `var(--vs-color-outline-focus)` | `#1C6CDC` cobalt-450 · `#75AAF6` cobalt-300 | theme-resolved via `color-tokens.md` (Approach A) — updated April 2026 |
| `--vs-focus-ring-color-on-dark` | `var(--vs-white)` | white · white | dark **surfaces** (nav, footer) inside either theme — needs higher contrast than cobalt on dark bg |
| `--vs-focus-ring-width` | `2px` | — | |
| `--vs-focus-ring-offset` | `2px` | — | contained primary button uses `3px` (§2 focus-ring spec) |
| `--vs-focus-ring-style` | `solid` | — | |

### State transition

| Token | Binding | Resolves | Note |
|---|---|---|---|
| `--vs-state-transition-duration` | `var(--vs-duration-fast)` | 130ms | VS Motion fast |
| `--vs-state-transition-easing` | `var(--vs-ease-standard)` | `cubic-bezier(0.3, 0, 0, 1)` | Confident standard |

Use for **color, border, background, box-shadow. Not for transform** (see `motion-tokens.md` — transforms bind the motion recipes, e.g. `--vs-transition-image-hover`).

### Touch target

| Token | Value | Role / use |
|---|---|---|
| `--vs-touch-target-min` | `48px` | WCAG 2.5.5 minimum |
| `--vs-touch-target-comfortable` | `48px` | |

### Disabled — owned by `color-tokens.md` (listed here for discoverability)

Disabled is **not an overlay**; use the explicit color tokens from `color-tokens.md`: `--vs-color-disabled-content` (gray-300), `--vs-color-disabled-container` (gray-100), `--vs-color-disabled-border` (gray-200), plus the on-dark pair `--vs-color-disabled-content-dark` (white-30) / `--vs-color-disabled-container-dark` (white-10). Full disabled specification in §2.

### Mental model

VS uses a **state layer** approach: each interactive state applies a semi-transparent overlay color on top of the component's resting surface. The state layer color is drawn from the component's "on" color — the same color that would be used for text/icon on that surface.

```
Component surface color
    + State layer (on-color at opacity)
    = Interactive state appearance
```

This means:
- A **cobalt button** (primary) overlays white at hover opacity — because white is `on-primary`
- A **white card** (surface) overlays `--vs-dark` at hover opacity — because dark is `on-surface`
- A **dark nav item** overlays white at hover opacity — because white is `on-surface-dark`

No custom hover colors per component. One system, any surface.

### Copy-paste reference — canonical CSS

```css
:root {

  /* ============================================================
     STATE LAYER OPACITIES
     Applied as a semi-transparent overlay using the "on-color"
     for the component's surface. See usage section below.
     ============================================================ */

  --vs-state-hover:    0.08;   /* 8%  — hover on any surface */
  --vs-state-focus:    0.12;   /* 12% — keyboard focus */
  --vs-state-pressed:  0.12;   /* 12% — tap / click active */
  --vs-state-drag:     0.16;   /* 16% — drag/reorder (elevated state) */
  --vs-state-selected: 0.12;   /* 12% — selected chip, active toggle */

  /* Disabled — not an overlay; use explicit color tokens from color-tokens.md */
  /* --vs-color-disabled-content, --vs-color-disabled-container, --vs-color-disabled-border */

  /* ============================================================
     FOCUS RING
     Applied on keyboard focus (not mouse focus where browser supports :focus-visible)
     ============================================================ */

  --vs-focus-ring-color:  var(--vs-color-outline-focus);  /* cobalt-450 #1C6CDC — updated April 2026 */
  --vs-focus-ring-width:  2px;
  --vs-focus-ring-offset: 2px;
  --vs-focus-ring-style:  solid;

  /* Dark surface focus ring — needs higher contrast than cobalt on dark bg */
  --vs-focus-ring-color-on-dark: var(--vs-white);

  /* ============================================================
     TRANSITION
     Shared timing for state transitions — use for color, border,
     background, box-shadow. Not for transform (see motion-tokens.md).
     ============================================================ */

  --vs-state-transition-duration: var(--vs-duration-fast);    /* 130ms — VS Motion fast */
  --vs-state-transition-easing:   var(--vs-ease-standard);    /* Confident standard (0.3,0,0,1) */

}
```

---

## 2. Usage rules

### How to apply state layers

**Method 1 — CSS overlay pseudo-element (preferred for filled components).** Append a pseudo-element that inherits the component width/height and applies the state layer using `currentColor` at the state opacity. This preserves the component's own background without blending issues.

```css
.vs-button-primary {
  position: relative;
  background-color: var(--vs-color-primary);
  color: var(--vs-color-on-primary);
  transition:
    background-color var(--vs-state-transition-duration) var(--vs-state-transition-easing),
    box-shadow var(--vs-state-transition-duration) var(--vs-state-transition-easing);
}

/* State layer pseudo-element */
.vs-button-primary::after {
  content: '';
  position: absolute;
  inset: 0;
  border-radius: inherit;
  background-color: currentColor;  /* = on-primary (white) */
  opacity: 0;
  transition: opacity var(--vs-state-transition-duration) var(--vs-state-transition-easing);
  pointer-events: none;
}

.vs-button-primary:hover::after       { opacity: var(--vs-state-hover); }
.vs-button-primary:focus-visible::after { opacity: var(--vs-state-focus); }
.vs-button-primary:active::after      { opacity: var(--vs-state-pressed); }
```

> **Naming note (illustrative classes).** The block above teaches the *method*; the class names are illustrative. Shipped web buttons are `.vs-btn` with the layer on `::before` at `z-index: -1` (menu items use `::after`) — same recipe, same tokens. **Exception — the web Secondary button (July 9 2026):** `.vs-btn--secondary` does NOT ride this overlay on light surfaces — its hover/pressed are SOLID container fills (`--vs-color-primary-container` / `--vs-color-primary-container-pressed` + `--vs-color-on-primary-container` ink) and its `::before` is disabled (`content: none`); on dark chrome its hover is the solid `--vs-color-primary-tint`, and only its on-dark PRESSED still uses the white state layer. Canonical spec: `components-buttons.md` §5 (web package). As shipped in `vs-web-contact-sheet.html` (web package):

```css
/* State layer — currentColor overlay unifies hover/press across variants
   (Secondary excepted since July 9 2026 — solid container fills; ::before disabled) */
.vs-btn::before { content:''; position:absolute; inset:0; border-radius:inherit; background:currentColor; opacity:0; z-index:-1; transition: opacity var(--vs-duration-fast) var(--vs-ease-standard); pointer-events:none; }
.vs-btn:hover::before  { opacity: var(--vs-state-hover); }
.vs-btn:active::before { opacity: var(--vs-state-pressed); }
```

**Method 2 — Direct background-color token (acceptable for simple components).** For outlined and ghost components where the background is transparent or white, use the pre-built overlay color tokens from `color-tokens.md` directly:

```css
.vs-button-outlined:hover {
  background-color: var(--vs-color-overlay-dark-8);   /* ~8% dark overlay on white */
}
.vs-button-outlined:focus-visible {
  background-color: var(--vs-color-overlay-dark-12);
}
.vs-button-outlined:active {
  background-color: var(--vs-color-overlay-dark-12);
}
```

### State rules per surface type

| Surface | State layer color | Hover | Focus / Pressed |
|---|---|---|---|
| Primary (cobalt fill) | `on-primary` = white | 8% white overlay | 12% white overlay |
| Secondary (magenta fill) | `on-secondary` = white | 8% white overlay | 12% white overlay |
| Accent (teal fill) | `on-accent` = dark | 8% dark overlay | 12% dark overlay |
| Outlined / ghost (white bg) | `on-surface` = dark | 8% dark overlay | 12% dark overlay |
| Surface card (white) | `on-surface` = dark | 8% dark overlay | 12% dark overlay |
| Dark surface (nav, footer) | `on-surface-dark` = white | 8% white overlay | 12% white overlay |
| Error container | `on-error-container` = red-600 | 8% red overlay | 12% red overlay |

> **Web Secondary button exception (July 9 2026):** the shipped Secondary (`.vs-btn--secondary` — an outlined control on white) does NOT follow the "Outlined / ghost" row above. Its hover/pressed are solid `--vs-color-primary-container` / `--vs-color-primary-container-pressed` fills with `--vs-color-on-primary-container` ink (`components-buttons.md` §5 — web package; see Superseded values). The row still governs generic outlined/ghost surfaces (cards, menu items, non-button outlines).

### Platform note — app has press/release, no hover

The hover rows above are **web-only**. App components have **no hover state** — mobile uses press/release: on React Native wire `onPressIn` / `onPressOut` to swap to the Pressed visual; the app contact sheet uses `:active` for parity (`components-buttons.md`, `components-icon-button.md` — app package). Shipped app pressed feedback uses two recipes rather than the `--vs-state-*` opacity overlay:

- **Explicit color swaps** — e.g. contained button pressed → `--vs-color-primary-dark`; outline/text pressed → `--vs-color-primary-container` (`components-buttons.md`, app package).
- **State-layer halo** — a 40×40 circular layer behind the control whose opacity flips on `:active`; origin pattern on Checkbox/Radio, mirrored by Icon Button's `currentColor` halo (`components-inputs.md`, `components-icon-button.md` — app package).

### Focus ring specification

```css
/* Standard focus ring — use :focus-visible, not :focus */
:focus-visible {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color);
  outline-offset: var(--vs-focus-ring-offset);
}

/* Focus ring on dark surfaces */
.vs-surface-dark :focus-visible {
  outline-color: var(--vs-focus-ring-color-on-dark);
}

/* Focus ring on contained primary button (cobalt bg — ring needs contrast) */
.vs-button-primary:focus-visible {
  outline-color: var(--vs-white);
  outline-offset: 3px;  /* extra offset to clear the colored bg */
}
```

**Important:** Use `:focus-visible`, not `:focus`. `:focus-visible` shows the ring for keyboard users but suppresses it for mouse clicks, matching modern accessibility expectations.

> Two dark cases, two tokens: under `[data-theme="dark"]` the standard ring re-resolves automatically (`--vs-color-outline-focus` → cobalt-300, per `color-tokens.md`); a **dark surface inside either theme** (nav, footer) instead binds `--vs-focus-ring-color-on-dark` (white).

### Disabled state specification

Disabled components explicitly set their visual properties — they do **not** use `opacity: 0.38` on the whole element (which can interfere with focus rings, tooltips, and event capture).

```css
/* Disabled — contained/filled component */
.vs-button-primary[disabled],
.vs-button-primary[aria-disabled="true"] {
  background-color: var(--vs-color-disabled-container);  /* gray-100 */
  color:            var(--vs-color-disabled-content);    /* gray-300 */
  border:           none;
  cursor:           not-allowed;
  pointer-events:   none;
}

/* Disabled — outlined component */
.vs-button-outlined[disabled],
.vs-button-outlined[aria-disabled="true"] {
  background-color: var(--vs-color-disabled-container);  /* gray-100 */
  color:            var(--vs-color-disabled-content);    /* gray-300 */
  border-color:     var(--vs-color-disabled-border);     /* gray-200 */
  cursor:           not-allowed;
  pointer-events:   none;
}

/* Disabled — text/ghost component */
.vs-button-text[disabled],
.vs-button-text[aria-disabled="true"] {
  color:          var(--vs-color-disabled-content);  /* gray-300 */
  cursor:         not-allowed;
  pointer-events: none;
}

/* Disabled — on dark surface */
.vs-surface-dark .vs-button-primary[disabled] {
  background-color: var(--vs-color-disabled-container-dark);  /* white-10 */
  color:            var(--vs-color-disabled-content-dark);    /* white-30 */
}
```

**Rule:** Disabled elements should **not** receive focus. Use `aria-disabled="true"` with `tabindex="-1"` for cases where the element must remain in the DOM focus order for assistive technology explanations, but use `[disabled]` for true unavailability.

> Class names above are illustrative (same naming note as Method 1). The shipped web button binds the identical token pair: `.vs-btn:disabled { background: var(--vs-color-disabled-container); color: var(--vs-color-disabled-content); border-color: transparent; cursor: not-allowed; }`.

### Error / validation states

Error states on form inputs use both a color and an icon — **never color alone**. Canonical per-component error styling lives with the component, not here:

- **Text field / text area** — `.vs-field--error`: `2px` `--vs-color-error` border, label + helper flip to `--vs-color-error`, paired error icon (`inputs.md` — web package; `components-inputs.md` — app package).
- **Checkbox / radio** — error border binds `--vs-color-outline-error` (`inputs.md` — web package).
- Error text is `--t-minor-size` (14px) in `--vs-color-error`, always paired with an error icon.

*(An earlier generic `.vs-input--error` snippet from the April 2026 draft bound `--vs-color-outline-error` on the text-field border — superseded by the shipped `inputs.md` bindings; see Superseded values.)* (web package)

### Selected state

Used for toggle buttons, filter chips, list items, segmented controls. `--vs-state-selected` (0.12) is the generic overlay value for surfaces that tint on selection.

Shipped web chips do **not** tint-select: selection rides the weight axis — `[aria-pressed="true"]` flips the label to Medium weight with a background swap (`--vs-color-surface-dim` neutral · `--vs-color-primary-container` primary variant), hover rides the light/shadow axis (Pattern A + Ambient light, locked 2026-04-22). Canonical chip selection styling: `chips-and-filter-row.md` (web package) / `components-tags-chips.md` (app package). *(The April 2026 draft's `.vs-chip--selected` snippet predates that model — see Superseded values.)*

### Drag state

Used when an element is being dragged (e.g. order-of-items reordering, ticket row drag-to-reorder).

```css
.vs-draggable--dragging {
  box-shadow: var(--vs-elev-4);  /* Elevation level 4 — most elevated state */
  /* State layer */
  opacity: 1;
}
.vs-draggable--dragging::after {
  opacity: var(--vs-state-drag);  /* 16% */
}
```

### Touch target minimum

All interactive components must have a minimum **touch target of 48×48px**. This does not have to match the visual size — padding or a hit area wrapper can expand the target without changing appearance.

```css
/* Icon button with 24px visual size — expanded to 48px touch target */
.vs-icon-button {
  width: 24px;
  height: 24px;
  position: relative;
}
.vs-icon-button::before {
  content: '';
  position: absolute;
  inset: -12px;  /* expands to 48×48 */
  border-radius: inherit;
}
```

**Minimum touch target tokens:**

```css
:root {
  --vs-touch-target-min: 48px;  /* WCAG 2.5.5 minimum */
  --vs-touch-target-comfortable: 48px;
}
```

> Shipped example: the app Icon Button is a 48px control with a 32px glyph circle (`components-icon-button.md` — app package).

### Full state matrix

| State | Opacity | Z-change | Elevation change | Cursor |
|---|---|---|---|---|
| Default (rest) | 0% overlay | — | Rest level | `default` / `pointer` |
| Hover | 8% overlay | — | +1 for cards | `pointer` |
| Focus (keyboard) | 12% overlay + ring | — | — | — |
| Pressed / Active | 12% overlay | — | −1 for buttons | — |
| Selected | Container bg | — | — | `default` |
| Drag | 16% overlay | ↑ | +2 max | `grabbing` |
| Disabled | Explicit tokens | — | — | `not-allowed` |
| Error | Border/text change | — | — | — |

### Card hover — special case

VS image cards use an **image transform rather than a color overlay** for hover. This is a VS-specific pattern that supersedes the state layer model for card components: the image scale communicates "this is interactive" through motion rather than tinting the photography. This exception is intentional and brand-appropriate.

Canonical recipe (see `components-cards.md` §5 — web package): the inner image scales to **1.02×** via `--vs-transition-image-hover` (a `motion-tokens.md` recipe — transforms never use `--vs-state-transition-*`), the image wrap has `overflow: hidden`, the card bg tints `--vs-color-surface-container-low` on hover, the scale snaps back to 1.0 on Pressed, and the whole treatment is suppressed under `prefers-reduced-motion`:

```css
.vs-card:hover .vs-card__img  { transform: scale(1.02); }   /* --vs-transition-image-hover */
.vs-card:hover                { background: var(--vs-color-surface-container-low); }
```

*(The April 2026 draft's `.vs-event-card` snippet at scale 1.05 is superseded — see Superseded values.)*

### Requesting a new token

**Agents never mint tokens** — if no state opacity, ring property, or target size fits, flag "I need X" to the parent/Vince rather than hardcoding a value or inventing a token.

### Contact-sheet sync

New or changed tokens must be manually mirrored into both contact sheets' inline `:root` / `[data-theme="dark"]` — `vs-web-contact-sheet.html` (web package) and `vs-app-contact-sheet.html` (app package). `sync-bundles` does NOT do this. The web sheet currently mirrors the full state set; the app sheet carries no `--vs-state-*` mirror — its shipped press states bind explicit color tokens and the halo recipes instead (see the platform note above).

---

## 3. Anti-drift contract

> Consume tokens by name only. Never restate a resolved opacity/ms/px in a component spec except as a parenthetical comment.
>
> - **Never invent stops.** The opacity set is exactly the five in §1 — there is no `--vs-state-hover-strong` and no per-theme opacity fork (the on-color flips with the theme; the opacity does not). Check the table, don't extrapolate.
> - **Disabled = ink + fill via explicit color tokens** — never `opacity: 0.38` (or any whole-element opacity) as the disabled treatment.
> - **Error is never color alone** — always pair the color change with an icon and/or text.
> - **Focus is `:focus-visible`, never `:focus`.**
> - **App components never gain hover styles** — press/release only (§2 platform note).
> - **State transition tokens are for color/border/background/box-shadow — never transform.** Transforms bind `motion-tokens.md` recipes.
> - **Interactive targets never shrink below `--vs-touch-target-min` (48px).**
> - **Email/marketing use:** these tokens may serve as a tailored base per the package router's email/marketing mode — tailor at the consuming template, never by forking the token set.

---

## Superseded values (footnote — never build from this section)

**Web Secondary button state-layer claim — re-scoped July 9 2026.** Until July 9 2026 this file's surface-type table and shipped-snippet note presented the on-surface state layer (8% hover / 12% pressed dark-navy overlay) as covering every web button variant, Secondary included. Superseded for **Secondary only** (Vince, July 8–9 2026 — v1.0.1 item 2): hover = solid `--vs-color-primary-container` fill + `--vs-color-on-primary-container` ink; pressed = solid `--vs-color-primary-container-pressed`; on-dark hover = solid `--vs-color-primary-tint` (on-dark pressed still rides the 12% white layer). Primary / Tertiary / Icon Button / FAB keep the state-layer model unchanged. Canonical spec: `components-buttons.md` §5 (web package).

**Text-field error snippet — dropped July 6 2026.** The April 2026 draft bound the text-field error border to `--vs-color-outline-error` on a generic `.vs-input--error` class. The shipped system (`inputs.md` — web package; web contact sheet) binds `.vs-field--error` with a `2px` `--vs-color-error` border; `--vs-color-outline-error` remains in live use on checkbox/radio error borders. Original draft snippet:

```css
/* SUPERSEDED — do not build from this */
.vs-input--error {
  border-color: var(--vs-color-outline-error);  /* red-500 */
  color:        var(--vs-color-on-surface);     /* primary ink — unchanged */
}
.vs-input-error-message {
  color: var(--vs-color-error);          /* red-500 */
  font-size: var(--t-minor-size);        /* 14px */
  /* Pair with an error icon — never color-only */
}
.vs-input--error:focus-visible {
  outline-color: var(--vs-color-outline-error);  /* red-500 ring while in error */
}
```

**Selected-chip snippet — dropped July 6 2026.** Predates the shipped chip state model (Pattern A + Ambient light, locked 2026-04-22: selection = weight axis via `[aria-pressed="true"]`, ink stays `--vs-color-primary` on the primary variant, border unchanged). Original draft snippet:

```css
/* SUPERSEDED — do not build from this */
.vs-chip--selected {
  background-color: var(--vs-color-primary-container);   /* cobalt-100 #D6E6FD */
  color:            var(--vs-color-on-primary-container); /* cobalt-600 #003B90 */
  border-color:     var(--vs-color-primary);             /* cobalt-450 #1C6CDC */
}
.vs-chip--selected:hover::after {
  opacity: var(--vs-state-hover);  /* 8% of on-primary-container (dark cobalt) */
}
```

**Card-hover snippet — dropped July 6 2026.** The April 2026 draft scaled a `.vs-event-card__image` to 1.05× using the state-transition tokens (contradicting this file's own "not for transform" rule) and stated the card container adds no color tint. Superseded by `components-cards.md` v1.2 (web package): scale **1.02×** via `--vs-transition-image-hover`, classes `.vs-card` / `.vs-card__img`, plus a `--vs-color-surface-container-low` container tint on hover. Original draft snippet:

```css
/* SUPERSEDED — do not build from this */
.vs-event-card:hover .vs-event-card__image {
  transform: scale(1.05);
  transition: transform var(--vs-state-transition-duration) var(--vs-state-transition-easing);
}
```
