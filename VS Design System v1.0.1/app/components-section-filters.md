# Section Filters (App)

**Platform:** APP · **Category:** Screens · Production Page region — single-select zone filter row
**Status:** SOLIDIFIED — v1.0 (June 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Screens → "Production Page · Section Filters" (also live inside "Production Page — Full Screen")
**Composes:** Chip — `components-tags-chips.md` (Part B, base `.vs-chip` — never restyled) · map-zone tokens — `tokens/map-colors.md` (`--vs-map-*`, dot only) · **Composed by:** Production Page — `screen-production-page.md`
**Shared logic:** map-token wiring contract (local custom property, per-instance `--vs-map-*` binding, neutral fallback) → `tokens/map-colors.md` §2 — this component is a sanctioned consumer; this file owns only the row styling and the `.vs-dot` swatch primitive.

> A horizontally-scrolling, single-select row of zone chips. Each chip carries a small **map-color dot** so the seating zone reads at a glance — the dot color is the same `--vs-map-*` value used by the seat map and the Seat Listing rail. It is NOT the Filters Row (`components-filter-row.md` — multi-select feature filtering) and NOT Tabs (`components-tabs.md` — navigation).

---

## 1. Purpose & where used

Use to let the user switch which seating zone's listings are shown on a Production Page (Infield / Outfield / GA Lawn / Bullpen / …). One chip is active at a time (single-select). **Not** for multi-select feature filtering (that's the Filters Row), and **not** for navigation (Tabs). On the shipped Production Page it sits below the Filters Row and above the seat map, ahead of the listings Sheet. Component-selection guidance: `00-INDEX.md` §1.5 (Section Filters row).

## 2. Anatomy

```
[● Infield Seats]  [● Outfield Seats]  [● General Admission Lawn]  [● Bullpen Seats]  …→ scroll
 ↑dot  ↑label
```

| Part | Class | Notes |
|---|---|---|
| Scroll row | `.vs-section-filters` | `display:flex`, 8px gap, 0 T/B · 16 L/R padding, `overflow-x:auto`, hidden scrollbar |
| Chip | `.vs-chip` (reused) | Base pill chip — outline, surface, pill radius, 34px. Label rendered in **Cobalt** here (scoped override; source draws Indigo `#312784`, rebranded). |
| Dot | `.vs-dot` | 8×8 circle, `--vs-radius-full`, color = `--vs-dot-color` (set inline to a `--vs-map-*` token) |

Dot-to-label gap is the base chip's own internal gap — owned by `components-tags-chips.md` Part B, not restated here.

## 3. Dimensions & tokens

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Row gap | `--vs-space-sm` | 8px | between chips |
| Row padding | `0 var(--vs-space-lg)` | 0 T/B · 16px L/R | zone chips: NO vertical padding — vertical rhythm is screen-owned (§6) |
| Chip shell | inherits `.vs-chip` | `--vs-color-outline` · `--vs-color-surface` · `--vs-radius-full` · `--t-minor*` | base spec: `components-tags-chips.md` Part B |
| Chip label | `--vs-color-primary` | `#1C6CDC` (cobalt-450) · `#277CF4` (cobalt-400) | scoped override — Cobalt, theme-resolves 450→400 in dark |
| Dot size | `8px` /* component-locked */ | — | 8×8 swatch |
| Dot radius | `--vs-radius-full` | pill | circle |
| Dot color | `--vs-dot-color` ← any `--vs-map-*` (e.g. `--vs-map-tier4-primary`) | theme-independent — one value | set per-chip from zone data; fallback `currentColor` |

**Map-color rule:** the dot is the only place a `--vs-map-*` token appears in this component, and it is set per-chip from the seat's zone data — never hardcoded to a UI color. This is the same wiring pattern as the Seat Listing zone rail (`--vs-seat-zone`, `components-seat-listing.md`); the contract (local custom property + neutral fallback, component CSS never names a zone) is documented in `tokens/map-colors.md` §2. Map colors are theme-independent (the dot does not change in dark).

## 4. Variants & modifiers

Single variant — no modifiers. Needs that look like variants are handled by composition or a sibling component:

| Need | Not a variant here — use instead |
|---|---|
| Multi-select feature filtering (price, qty, perks…) | Filters Row — `components-filter-row.md` |
| Navigation between content panes | Tabs — `components-tabs.md` |
| A small data-driven color swatch anywhere else | `.vs-dot` is reusable on its own (defaults to `currentColor` when `--vs-dot-color` is unset) |

## 5. States

| State | Treatment |
|---|---|
| Default (unselected) | Base `.vs-chip`: outline + surface, Cobalt label. (Source shows all chips in this state.) |
| Selected | Uses the base chip's selected treatment (`--vs-color-primary-container` fill, border drops) — exactly one chip selected at a time. |
| Hover / focus | Base chip state layer + global focus ring. |
| Dark | Chip shell + label theme-resolve; the map-color dot stays the same hue. |

Selected / pressed / disabled visuals are the base chip's own (`components-tags-chips.md` Part B) — inherited, never restated or forked here. Theme behavior resolves via `[data-theme]` (Approach A) — never side-by-side markup.

## 6. Rules — do / don't

- A chip is `.vs-chip`, never hand-rolled — this file adds ONLY the scoped label-color override and `flex: none`; do not restyle the base.
- The dot is the **only** sanctioned `--vs-map-*` consumer in this component: bind per chip via inline `--vs-dot-color`; component CSS never names a specific zone (fallback `currentColor`).
- Never use a map color for any other part of the chip or row, and never bind the dot to a UI color token (MAP USE ONLY — `tokens/map-colors.md`).
- Exactly one chip carries `aria-pressed="true"` at a time (single-select, radio-like).
- The row owns no vertical spacing — the consuming screen does (the Production Page adds `margin-bottom: var(--vs-space-sm)` via its own scoped rule, `screen-production-page.md`).
- **When NOT to use:** multi-select feature filtering → Filters Row (`components-filter-row.md`); navigation → Tabs (`components-tabs.md`).
- Platform boundary: this spec is APP-only — no web equivalent exists; the web package's map-color consumer is the Ticket Listing zone rail, `components-list-items.md` (web package).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Zone label | zone name, e.g. "Infield Seats" | seat-map page data — rendered as provided | chips hug their label width; the row scrolls horizontally when the zones overflow the viewport (scrollbar hidden, touch-scroll) | — |
| Dot color | `--vs-dot-color: var(--vs-map-…)` | that zone's `--vs-map-*` token from seat-map data — never hardcoded | — | `currentColor` when unset |
| Chip count / order | one chip per zone | seat-map page data | row scrolls | zero-/single-zone behavior not established — do not invent |
| Selection | exactly one `aria-pressed="true"` | user tap; selecting a chip updates the Section Header title ("Viewing {zone}") and filters the Seat Listing group below | — | — |

Demo dot→zone pairings (Infield = tier4 · Outfield = tier3 · GA Lawn = ga · Bullpen = tier1 · Budweiser Deck = tier2) are illustrative; real values come from the seat-map data. NEVER vary: dot size/shape, chip shell, label color binding, row metrics.

## 8. Copy & voice

Zone labels are venue / seat-map **data**, not authored copy — render them exactly as provided (the demo shows Title Case proper names, e.g. "Budweiser Deck"); never rewrite, truncate, or re-case them. The only authored string is the group's `aria-label` ("Seating zones") — plain and descriptive, not voice-bearing. No other text slots.

## 9. Reference markup & CSS

```html
<div class="vs-section-filters" role="group" aria-label="Seating zones">
  <button class="vs-chip" type="button" aria-pressed="true">
    <span class="vs-dot" style="--vs-dot-color: var(--vs-map-tier4-primary);" aria-hidden="true"></span>Infield Seats
  </button>
  <button class="vs-chip" type="button">
    <span class="vs-dot" style="--vs-dot-color: var(--vs-map-tier3-primary);" aria-hidden="true"></span>Outfield Seats
  </button>
  <button class="vs-chip" type="button">
    <span class="vs-dot" style="--vs-dot-color: var(--vs-map-ga-primary);" aria-hidden="true"></span>General Admission Lawn
  </button>
  <button class="vs-chip" type="button">
    <span class="vs-dot" style="--vs-dot-color: var(--vs-map-tier1-primary);" aria-hidden="true"></span>Bullpen Seats
  </button>
  <!-- … one chip per zone; dot color = that zone's --vs-map-* token; exactly one aria-pressed="true" -->
</div>
```

```css
.vs-section-filters {
  display: flex; align-items: center;
  gap: var(--vs-space-sm);                            /* 8 between chips */
  padding: 0 var(--vs-space-lg);                      /* zone chips: NO vertical padding · 16 L/R gutter */
  overflow-x: auto; -webkit-overflow-scrolling: touch;
  scrollbar-width: none;
}
.vs-section-filters::-webkit-scrollbar { display: none; }
.vs-section-filters .vs-chip { flex: none; color: var(--vs-color-primary); }   /* Cobalt label (source Indigo, rebranded) */
/* Map-zone dot — 8px swatch; color is data-driven via --vs-dot-color (a --vs-map-* token) */
.vs-dot {
  width: 8px; height: 8px; flex: none;                /* component-locked — 8×8 swatch */
  border-radius: var(--vs-radius-full);
  background: var(--vs-dot-color, currentColor);
}
```

Base `.vs-chip` CSS (shell, selected, pressed, focus, dark) lives in `components-tags-chips.md` Part B — compose it, do not copy it here.

## 10. Accessibility

- Wrap in `role="group"` with an `aria-label` ("Seating zones"). Each chip is a real `<button>`; the active one carries `aria-pressed="true"`.
- The dot is `aria-hidden` (decorative) — the zone name carries the meaning, so color is never the only signal.
- Hit areas meet 44px via the chip height + row padding.
- Dark contrast is evaluated on `--vs-color-surface` (`#101435`); the Cobalt label theme-resolves, the dot is decorative.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots — zone labels, per-chip `--vs-dot-color` bindings, chip count/order, and which single chip is selected.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions, the single-select rule, or the map-token wiring — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Superseded values (footnote — never build from this section)

| Dropped | Was | Now | Date / why |
|---|---|---|---|
| Row vertical padding | `var(--vs-space-md)` (12) T/B | `0` T/B | July 6 2026 Phase-2 cross-check — the shipped contact sheet draws `padding: 0 var(--vs-space-lg)` ("zone chips: NO vertical padding · 16 L/R gutter"); vertical rhythm is screen-owned (`margin-bottom: var(--vs-space-sm)`, `screen-production-page.md`). |
| Placement claim | "Sits directly under the Section Header and above the Seat Listing group on the Production Page" | Sits below the Filters Row and above the seat map, ahead of the listings Sheet | July 6 2026 — shipped Production Page order is App Bar → Filters Row → Section Filters → seat map → listings Sheet. |
