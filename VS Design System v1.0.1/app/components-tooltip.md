# Tooltip (App)

**Platform:** APP · **Category:** Overlays · non-blocking transient label
**Status:** SOLIDIFIED — v1.0 (June 17 2026, Overlays parallel batch) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Overlays tab → Tooltip section
**Composes:** — (leaf overlay; pairs with **no backdrop** — it never composes `vs-backdrop`)
**Composed by:** any control/anchor that needs a brief hint; production seating maps (Map family price labels)
**Web parity:** `web/components-overlays.md` → "Tooltip" `(web package)`. Same intent, app-native geometry (4 source placements + a map-specific price label).

> A Tooltip is a small, **non-blocking** overlay that surfaces a brief label next to an anchor — a definition, a control name, or a seat price. It never dims the page (no backdrop), never traps focus, and dismisses the moment attention moves away. The app ships two families: a **Message tooltip** (deep-indigo bubble, white text, a directional caret in four placements) and a **Map tooltip** (a compact price label used on the seating map). It is NOT a blocking surface — anything that must interrupt pairs a backdrop and routes to Dialog (`components-dialog.md`) or Bottom Sheet (`components-sheet.md`).

---

## 1. Purpose & where used

Surfaces a short, glanceable label beside its anchor and gets out of the way: the **Message** family gives a control a name, definition, or hint anywhere in the app; the **Map** family labels a seat/zone with its from-price on production seating maps. Both appear on hover / focus / long-press and dismiss on blur, outside tap, or `Escape` — they inform, they never block. For picking between the overlay surfaces, use the component-selection guide (`00-INDEX.md` §1.5).

## 2. Anatomy

```
Message tooltip — 4 arrow placements (caret named for the EDGE it sits on; tip points away)

   arrow-bottom              arrow-top                 arrow-right            arrow-left
   ┌───────────────┐                                  ┌───────────────┐
   │ Tooltip Message│         ▲ (tip up)               │ Tooltip Message│◄        ►│ Tooltip Message│
   └───────▼───────┘     ┌───────────────┐             └──────────────┘│         │└──────────────┘
        (tip down)       │ Tooltip Message│              (tip right →)              (tip left ←)
   bubble ABOVE anchor   └───────────────┘             bubble LEFT of anchor       bubble RIGHT of anchor
                          bubble BELOW anchor

Map tooltip
   ┌──────────────┐
   │  from $115   │
   └──────▼───────┘   ← downward caret (anchored to a seat/zone below)
```

**Parts**

| Part | Class | Notes |
|---|---|---|
| Bubble (message) | `.vs-tooltip` | Deep-indigo surface, white text, radius 4. `role="tooltip"`. |
| Bubble (map) | `.vs-tooltip--map` | **Dark-navy `--vs-dark-1` `#101435`** in both themes (the map surface), white ink, smaller, `--t-detail`. |
| Caret | `.vs-tooltip__caret` | CSS triangle matching the bubble fill. `aria-hidden="true"`. |
| Placement | `--arrow-bottom` / `--arrow-top` / `--arrow-right` / `--arrow-left` | Edge the caret sits on; the tip points away from the bubble toward the anchor. |
| Visible state | `.vs-tooltip--visible` | `opacity: 1; transform: scale(1)`. |
| Closing state | `.vs-tooltip--closing` | Fades + scales out on the exit curve before removal. |

**Placement naming (source-faithful).** The source placements, top to bottom: caret-down, caret-up, caret-right, caret-left. The modifier is named for **the edge the caret sits on**, so `--arrow-bottom` = caret on the bottom edge = bubble sits **above** the anchor.

## 3. Dimensions & tokens

**Geometry (read from the source assets)**

| Property | Value | Source measurement |
|---|---|---|
| Message bubble | 125 × 45 (content-sized) | source rect 40→165 × 40→85 |
| Message wrap ceiling | `max-width: 240px` /* component-locked */ | wrap ceiling for longer labels |
| Map bubble | 62 × 18 (compact) | source rect 23→85 × 30→48 |
| Map surface | **always `--vs-dark-1` `#101435`** (theme-independent) | the seating map is always dark navy; bg represents the map |
| Corner radius | **4** → `--vs-radius-xs` | both source bubbles `rx=4` (corner C-curve from M40 44 → 44 40) |
| Caret | 7.5 deep × ~10.4 base → locked **8 × 10** CSS triangle | caret path `M103 92 L108.196 84.5 H97.8038` (depth 7.5, half-base 5.2) |
| Message padding | `--vs-space-sm` × `--vs-space-lg` (8 × 16) | text inset ~16 horizontal in source |
| Map padding | `--vs-space-xs` × `--vs-space-md` (4 × 12) | compact 18-tall bubble |

> **Radius note (RESOLVED against source):** the build contract estimated "~8". The source SVGs are unambiguously **rx=4** for both the message and map bubbles. Spec ships source-faithful **4** (`--vs-radius-xs`). Flagged as an open question in case the system prefers `--vs-radius-sm` (8) for consistency with chips/inputs.

**Token map**

| Property | Token | Light | Dark |
|---|---|---|---|
| Message surface | `--vs-color-tooltip-surface` | `--vs-indigo-600` `#211A58` | `--vs-indigo-450` `#4038A6` |
| Message text | `--vs-white` | white | white (theme-independent) |
| Map surface | **`--vs-dark-1`** (theme-independent) | `#101435` | `#101435` |
| Map text | **`--vs-white`** (theme-independent) | white | white |
| Caret fill | (tracks the bubble) | tooltip-surface / `--vs-dark-1` | tooltip-surface / `--vs-dark-1` |
| Radius | `--vs-radius-xs` | 4 | 4 |
| Message type | `--t-minor` | 14 | 14 |
| Map type | `--t-detail` | 12 | 12 |
| Elevation | `--vs-elev-2` | navy shadow | white-glow shadow |
| Z-index | `--vs-z-tooltip` | 2000 (no backdrop) | 2000 |
| Enter duration | `--vs-duration-fast` | 130ms | 130ms |
| Enter easing | `--vs-ease-entrance` | decel | decel |
| Exit easing | `--vs-ease-exit` | crisp | crisp |

> **Dedicated token:** `--vs-color-tooltip-surface` is a thin semantic alias over **existing** indigo ramp steps (no new raw value, no new ramp step). The source bubble fills map exactly onto `--vs-indigo-600` (light) and `--vs-indigo-450` (dark). Defined in `tokens/color-tokens.md` (§1.4.15 Tooltip) and mirrored in the contact sheet's inline `:root`. Text stays white in both themes (the deep-indigo bubble is theme-independent ink; white clears AA on both fills).
>
> **Map tooltip needs no new tokens** — it is **theme-independent dark navy**: `--vs-dark-1` (`#101435`) background + `--vs-white` ink in **both** themes, because it sits on production seating maps which are always dark navy (same on-image pattern as marketing cards). It does **not** ride `--vs-color-surface` (corrected June 18 2026 per Vince — `--vs-color-surface` goes white in light, which is wrong for a map label).

**Stacking — `--vs-z-tooltip`**

Tooltips sit at **`--vs-z-tooltip` (2000)** — above page content and toasts, below dropdowns/popovers, and well below modal-class surfaces. There is **no backdrop**: a tooltip is non-blocking, so an outside tap dismisses it without dimming the page (contrast with Dialog/Sheet, which pair a `vs-backdrop`).

| Layer | Token | Value |
|---|---|---|
| Dropdown / popover | `--vs-z-dropdown` | 4000 |
| **Tooltip** | **`--vs-z-tooltip`** | **2000** |
| Toast / snackbar | `--vs-z-toast` | 1100 |
| FAB | `--vs-z-fab` | 1000 |

> The full `--vs-z-*` stacking scale and the z ↔ elevation pairing rule (`--vs-z-tooltip` pairs `--vs-elev-2`) are canonical in `tokens/elevation-tokens.md`. The app contact-sheet inline `:root` mirrors the scale; the shipped tooltip CSS binds `var(--vs-z-tooltip)`.

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| **Message** (default) | `.vs-tooltip` | — | Brief label / hint next to a control. Deep-indigo bubble, white ink, directional caret. |
| **Map** | `.vs-tooltip--map` | Compact (padding 4 × 12, `--t-detail`, `max-width: none`, nowrap); **always dark-navy** `--vs-dark-1` + white ink | Compact seat/zone price label (e.g. "from $115") on the seating map — never for general hints. |
| Placement | `--arrow-bottom` | caret on bottom edge, tip down | bubble sits **above** the anchor (the default reach-for). |
| Placement | `--arrow-top` | caret on top edge, tip up | bubble sits **below** the anchor. |
| Placement | `--arrow-right` | caret on right edge, tip right | bubble sits **left** of the anchor. |
| Placement | `--arrow-left` | caret on left edge, tip left | bubble sits **right** of the anchor. |

Choosing: family follows context (seating map → Map, everything else → Message); placement follows available room around the anchor — pick the edge modifier that keeps the bubble fully on-screen, remembering the modifier names the caret's edge, not the bubble's position. The source shows the Map family with the downward caret only (`--arrow-bottom`); pre-wiring the other three for map edges is an open question (tail).

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| Hidden (base) | — | `opacity: 0; transform: scale(0.96)` — mounted but invisible. |
| Visible | `.vs-tooltip--visible` on hover / focus / long-press of the anchor | `opacity: 1; transform: scale(1)`; enters over `--vs-duration-fast` (130ms) on `--vs-ease-entrance`. |
| Closing | `.vs-tooltip--closing` when pointer leaves / blur / `Escape` | Fades + scales out on `--vs-ease-exit` before removal. |
| Scroll / anchor moves | host behavior | Repositions or dismisses (host's choice). |

**Motion.** Quick and light — a tooltip arrives fast and leaves the moment focus moves.

- **Enter:** `opacity 0→1` + `transform scale(.96)→1` over `--vs-duration-fast` (130ms) on `--vs-ease-entrance`. Subtle pop from the anchor.
- **Exit:** reverse, on `--vs-ease-exit`.
- **Reduced motion:** `@media (prefers-reduced-motion: reduce)` drops the scale — **opacity only** (no transform). The tooltip still appears; only the tween is simplified.

No slide or color animation. The caret never animates independently of the bubble.

Theme resolves via `[data-theme]` (Approach A): the message bubble re-resolves `--vs-color-tooltip-surface` (indigo-600 → indigo-450); the Map family is theme-independent and never changes. No side-by-side markup, no explicit dark overrides.

## 6. Rules — do / don't

- **No backdrop, ever.** A tooltip is non-blocking: no scrim, no focus trap, no scroll lock. Outside tap dismisses without dimming the page.
- **Not focusable, not in the tab order** — associate to the trigger via `aria-describedby`; the bubble itself carries `role="tooltip"`.
- The caret is part of the bubble: it tracks the bubble fill token and **never animates independently**.
- Map family is **theme-independent** — always `--vs-dark-1` + `--vs-white`. Never rebind it to `--vs-color-surface` (goes white in light — wrong on a dark map).
- Map family is map-only; general hints use the Message family.
- **When NOT to use this:** the user must decide/acknowledge before continuing → Dialog (`components-dialog.md`); browsable options/filters → Bottom Sheet (`components-sheet.md`); transient confirmation of an action → Snackbar (`components-snackbar.md`). Pick via `00-INDEX.md` §1.5.
- Platform boundary: this spec is app-only; the web equivalent is `web/components-overlays.md` → "Tooltip" `(web package)`.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Message label | One brief text label — a definition, control name, or hint | Host-supplied string | Wraps inside the component-locked `max-width: 240px` ceiling (the demo pins its short placeholder to one line — see findings note) | No label → no tooltip; never render an empty bubble |
| Map price label | Seat/zone from-price, e.g. `from $115` | Zone/listing minimum price from the seating-map data | Never wraps — `white-space: nowrap`, `max-width: none` | No price → no tooltip |

Nothing else varies with data: bubble geometry, caret, colors, and placement are fixed by §3–§4 (placement is a variant pick, not a data slot). No imagery — performer-image rules don't apply here.

## 8. Copy & voice

- **Map label pattern (established):** lowercase `from` + `$` amount — `from $115`. Formatting beyond this pattern (rounding, currency) is not established in the source.
- **Message label:** a single short phrase. A case rule is **not established** in the source (the demo copy "Tooltip Message" is a placeholder, not a rule) — recorded as a finding, not invented.
- Voice per `shared/brand-guidelines.md` (Celebratory · Relatable · In-the-Know): a tooltip's register is **informative and plain** — it names or clarifies its anchor; it does not sell, celebrate, or alarm.

## 9. Reference markup & CSS

> **Demo layout note (contact-sheet only).** In production a tooltip is `position: absolute` against its real trigger. The contact sheet places each of the 4 message placements — and the map tooltip — in its own relatively-positioned **demo cell** (`.tt-grid` / `.tt-cell`) that reserves room for the bubble plus its caret overhang. This is presentation scaffolding so the placements don't collapse onto one origin or overlap; it is **not** part of the component contract. The component CSS (`.vs-tooltip*`) is unchanged for the message family.

```html
<!-- Message tooltip — bubble ABOVE its anchor (caret on the bottom edge) -->
<button aria-describedby="tt-1">Info</button>
<div class="vs-tooltip vs-tooltip--arrow-bottom vs-tooltip--visible" role="tooltip" id="tt-1">
  Tooltip Message
  <span class="vs-tooltip__caret" aria-hidden="true"></span>
</div>

<!-- Message tooltip — bubble BELOW its anchor (caret on the top edge) -->
<div class="vs-tooltip vs-tooltip--arrow-top vs-tooltip--visible" role="tooltip" id="tt-2">
  Tooltip Message
  <span class="vs-tooltip__caret" aria-hidden="true"></span>
</div>

<!-- Message tooltip — bubble LEFT of its anchor (caret on the right edge) -->
<div class="vs-tooltip vs-tooltip--arrow-right vs-tooltip--visible" role="tooltip" id="tt-3">
  Tooltip Message
  <span class="vs-tooltip__caret" aria-hidden="true"></span>
</div>

<!-- Message tooltip — bubble RIGHT of its anchor (caret on the left edge) -->
<div class="vs-tooltip vs-tooltip--arrow-left vs-tooltip--visible" role="tooltip" id="tt-4">
  Tooltip Message
  <span class="vs-tooltip__caret" aria-hidden="true"></span>
</div>

<!-- Map tooltip — compact price label, downward caret -->
<div class="vs-tooltip vs-tooltip--map vs-tooltip--arrow-bottom vs-tooltip--visible" role="tooltip" id="tt-map">
  from $115
  <span class="vs-tooltip__caret" aria-hidden="true"></span>
</div>
```

```css
/* Message tooltip — deep-indigo bubble (--vs-color-tooltip-surface), white text both themes */
.vs-tooltip {
  position: absolute;                         /* anchored to its trigger in production */
  z-index: var(--vs-z-tooltip);               /* 2000 — no backdrop */
  display: inline-block;
  max-width: 240px;                           /* component-locked wrap ceiling */
  padding: var(--vs-space-sm) var(--vs-space-lg);   /* 8 × 16 */
  border-radius: var(--vs-radius-xs);      /* 4 — source rx=4 */
  background-color: var(--vs-color-tooltip-surface);
  color: var(--vs-white);                     /* white, both themes */
  font-size: var(--t-minor-size);
  line-height: var(--t-minor-lh);
  font-weight: var(--t-minor-w);
  text-align: center;
  box-shadow: var(--vs-elev-2);
  opacity: 0;
  transform: scale(0.96);
  transition:
    opacity var(--vs-duration-fast) var(--vs-ease-entrance),
    transform var(--vs-duration-fast) var(--vs-ease-entrance);
}
.vs-tooltip--visible { opacity: 1; transform: scale(1); }
.vs-tooltip--closing {
  opacity: 0; transform: scale(0.96);
  transition:
    opacity var(--vs-duration-fast) var(--vs-ease-exit),
    transform var(--vs-duration-fast) var(--vs-ease-exit);
}

/* Caret — CSS triangle (8 × 10, source 7.5 × 10.4), fill tracks the bubble token */
.vs-tooltip__caret { position: absolute; width: 0; height: 0; border-style: solid; }
.vs-tooltip--arrow-bottom .vs-tooltip__caret {  /* tip down — bubble above anchor */
  top: 100%; left: 50%; transform: translateX(-50%);
  border-width: 8px 5px 0 5px;
  border-color: var(--vs-color-tooltip-surface) transparent transparent transparent;
}
.vs-tooltip--arrow-top .vs-tooltip__caret {     /* tip up — bubble below anchor */
  bottom: 100%; left: 50%; transform: translateX(-50%);
  border-width: 0 5px 8px 5px;
  border-color: transparent transparent var(--vs-color-tooltip-surface) transparent;
}
.vs-tooltip--arrow-right .vs-tooltip__caret {   /* tip right — bubble left of anchor */
  left: 100%; top: 50%; transform: translateY(-50%);
  border-width: 5px 0 5px 8px;
  border-color: transparent transparent transparent var(--vs-color-tooltip-surface);
}
.vs-tooltip--arrow-left .vs-tooltip__caret {    /* tip left — bubble right of anchor */
  right: 100%; top: 50%; transform: translateY(-50%);
  border-width: 5px 8px 5px 0;
  border-color: transparent var(--vs-color-tooltip-surface) transparent transparent;
}

/* Map tooltip — compact price label on production seating maps. The map is
   ALWAYS dark navy, so the bubble is theme-INDEPENDENT: --vs-dark-1 (#101435)
   + white ink in both themes (NOT --vs-color-surface, which goes white in light). */
.vs-tooltip--map {
  max-width: none;
  padding: var(--vs-space-xs) var(--vs-space-md);   /* 4 × 12 */
  background-color: var(--vs-dark-1);               /* #101435 — always dark navy */
  color: var(--vs-white);                           /* white ink, both themes */
  font-size: var(--t-detail-size);
  font-weight: var(--t-detail-w);
  white-space: nowrap;
}
.vs-tooltip--map.vs-tooltip--arrow-bottom .vs-tooltip__caret {
  border-color: var(--vs-dark-1) transparent transparent transparent;
}

/* Dark theme: the message tooltip is token-driven (--vs-color-tooltip-surface
   re-resolves under [data-theme="dark"]); the map tooltip is theme-independent
   (always --vs-dark-1 / --vs-white). No explicit color overrides needed. */

@media (prefers-reduced-motion: reduce) {
  .vs-tooltip, .vs-tooltip--closing {
    transition: opacity var(--vs-duration-fast) var(--vs-ease-entrance);
    transform: none;                          /* opacity only */
  }
}
```

## 10. Accessibility

- `role="tooltip"`. The tooltip is **not focusable** and is **not** in the tab order — it is associated to its trigger via `aria-describedby` (trigger carries `aria-describedby="<tooltip-id>"`).
- The caret is decorative — `aria-hidden="true"`.
- Dismiss on **blur** and **Escape** (WCAG 1.4.13 — content on hover/focus must be dismissable, hoverable, and persistent).
- No backdrop, no focus trap, no scroll lock — a tooltip never blocks the page.
- White text on the indigo bubble clears WCAG AA in both themes; map ink/surface pairs are the standard on-surface contrast. (Dark contrast is evaluated on `--vs-color-surface` `#101435`.)
- Reduced motion: opacity-only tween (no scale) per §5 — the tooltip always still appears.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (message label · map price), and family/placement selection from §4.
> **You may NOT change:** class names, DOM structure, token bindings, caret geometry, placements, states, dimensions, the Map family's theme-independent navy, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Open questions for Vince

1. **Bubble radius — 4 vs 8.** Source SVGs are `rx=4` (shipped as `--vs-radius-xs`). The build contract estimated ~8, and chips/inputs use `--vs-radius-sm` (8). Keep source-faithful **4**, or align to the 8 family for overlay consistency?
2. **`--vs-color-tooltip-surface` token — RESOLVED.** Promoted to `tokens/color-tokens.md` as a semantic alias → `--vs-indigo-600` (light) / `--vs-indigo-450` (dark), and mirrored in the contact-sheet inline `:root`.
3. **`--vs-z-tooltip` in the app inline `:root` — RESOLVED.** The app contact sheet mirrors the full `--vs-z-*` scale; the tooltip CSS uses `var(--vs-z-tooltip)` (2000).
4. **Map tooltip placements.** Source shows only the downward caret. Pre-wire the other three placements for the map family (zones near map edges), or keep map tooltips downward-only?

## Superseded values (footnote — never build from this section)

| Superseded on | Stale statement | Why dropped |
|---|---|---|
| 2026-07-06 (Phase-2 restructure) | Token map listed `--vs-color-tooltip-surface` as "*(REQUESTED)*" / "New token requested" | Contradicted by the spec's own Open Q2 (RESOLVED) and the shipped system: the token is defined in `tokens/color-tokens.md` §1.4.15 and mirrored in the contact-sheet inline `:root` (sheet lines 233 / 505). |
| 2026-07-06 (Phase-2 restructure) | "The app contact-sheet inline `:root` does not currently mirror the `--vs-z-*` scale; … this is spec-only for now. Flagged for the parent." | Contradicted by the spec's own Open Q3 (RESOLVED) and the shipped sheet: the inline `:root` mirrors the full `--vs-z-*` scale (sheet line 236) and the shipped tooltip CSS binds `var(--vs-z-tooltip)` (sheet line 5239). |
