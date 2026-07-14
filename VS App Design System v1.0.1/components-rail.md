# Rail (App)

**Platform:** APP (React Native / mobile web — touch) · **Category:** Components / Layout primitive — horizontal scroll rail
**Status:** SOLIDIFIED — v1.0 (July 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → **Cards & Lists** → "Rail · horizontal scroll" (assembled use: **Screens** → Shop — Full Screen)
**Composes:** — (layout primitive; carries **no card styling**) · **Composed by:** Performer Card rail (`components-performer-card.md`), Promo Card rail (`components-promo-card.md`), Recently Viewed two-rail widget (`components-recent-card.md`), List-Item stacked columns + Top-10 rail (`components-list-items.md`), category-chip rail (`components-tags-chips.md`), Shop screen (`screen-shop.md`)

> A content-agnostic **horizontal scroll rail**. It is the app counterpart to the web `.vs-carousel` (`components-carousel.md` `(web package)`), but deliberately simpler: **mobile rails are press-and-drag** (native horizontal scroll + snap + momentum), not paged arrow tracks. `.vs-rail` provides the scroll viewport, gutter alignment, item snapping, and the **intentional orphan peek** ("more →" affordance). It carries **no card styling** — it holds Product Cards, Marketing Cards, Promo Cards, Recent Cards, List Items, or Chips as-is.

---

## 1. Purpose & where used

Every horizontal section of the Shop homepage rides this primitive: Trending, Up Next, Recently Viewed, Favorites, Top 10, Events Under $100, Trending Concerts, plus the category-chip row. The rail owns the scroll mechanics; the cards own everything else.

| Use `.vs-rail` when… | Do NOT use when… |
|---|---|
| A section scrolls horizontally through a set of cards/rows/chips (press+drag) | The content is a fixed 2-up **grid** (Product-Card grids: Continue Shopping, Just Added, Popular This Weekend, Sports Nearby) — those are a CSS grid, not a rail |
| You want the source's "10 items + a partial orphan peek" scroll affordance | You need paged arrow navigation as the *primary* control — that is the Recently Viewed exception (arrows **+** drag), which composes `.vs-rail` and adds its own `.vs-list-section__nav` buttons |

> **Grids vs rails (Shop):** rails = Trending · Up Next · Recently Viewed · Favorites · Top 10 · Events Under $100 · Trending Concerts · category chips. Grids = the four Product-Card sections.

## 2. Anatomy

```
 gutter                                            orphan peek →
 16│ ┌────────┐  ┌────────┐  ┌────────┐  ┌────────┐ ┌──────┐│
   │ │ card 1 │  │ card 2 │  │ card 3 │  │ card 4 │ │card 5││   (last clips = "more →")
   │ └────────┘  └────────┘  └────────┘  └────────┘ └──────┘│
   └── scroll-snap-align:start ── gap 12 ──────────────────┘
```

| Part | Class | Role |
|---|---|---|
| Viewport / track | `.vs-rail` | The scroll container **and** the flex track (items are direct children). `overflow-x:auto`, snap, momentum, hidden scrollbar. |
| Item | *(the card/row itself)* | Any card. `flex:0 0 auto` + `scroll-snap-align`. Width comes from the card's own basis or the rail's `--rail-item-w`. |

## 3. Dimensions & tokens

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Gutter (inline padding) | `--vs-space-lg` | 16 · 16 | First card aligns to the screen's 16px margin; `scroll-padding-inline` matches so snapped cards rest at the gutter. |
| Gap between items | `--rail-gap` (scoped) → default `--vs-space-md` | 12 · 12 | Per-rail override via the `--rail-gap` custom property. Trending sets 8. |
| Item width | `--rail-item-w` (scoped, optional; default `auto`) | — | When set, children take `flex:0 0 var(--rail-item-w)`. Otherwise each card sizes itself. |
| Item height (locked rails) | `--rail-item-h` (scoped, optional; default `auto`) | — | `.vs-rail--locked` stretches items to a common height (e.g. 192). |
| Snap | `scroll-snap-type: x proximity` /* component-locked — scroll behavior, not a token */ | — | **Proximity, not mandatory** — lets the orphan rest partially visible instead of snapping it flush. `--snap-center` switches items to center-snap (Trending hero). |
| Scrollbar | hidden /* component-locked — scroll behavior, not a token */ | — | `scrollbar-width:none` + `::-webkit-scrollbar{display:none}`; drag/momentum only. |

The rail paints **nothing** — no fill, border, radius, elevation, or type. `--rail-gap` / `--rail-item-w` / `--rail-item-h` are rail-scoped custom properties declared on `.vs-rail`, never global tokens.

> **Orphan peek is automatic.** With items collectively wider than the viewport and `overflow-x:auto`, the last item clips at the right edge. Do **not** pad the rail to a clean edge — the peek is the intended "more →" cue (Vince). Reproduce ~10 items + a partial orphan on dense rails (e.g. Favorites).

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Base rail (default) | `vs-rail` | — | Any horizontally browsed set; proximity snap keeps the drag loose and the orphan peek visible. |
| Mandatory snap | `vs-rail--snap` | `scroll-snap-type:x mandatory` — one item settles per drag | For rails whose items are "the unit" (Trending Performer Cards, Recently Viewed performers). |
| Full-width pages | `vs-rail--page` | Sets `--rail-item-w:100%` (item = the rail's content box, i.e. frame minus the 16px gutters) + mandatory snap | Up Next promo cards; all stacked-list columns. |
| Stacked-list column *(item class)* | `vs-rail__stack` | **A rail item that is a vertical column of rows.** | Holds full-width `.vs-li` rows separated by `.vs-divider` (the base List-Section stacking, turned sideways): Favorites / Events Under $100 = columns of **3** Image-Event rows; Top 25 = columns of **2** ranked rows. Rows keep their base fluid width — the column (via `--rail-item-w`) is what's sized, per the base spec. |
| Height-locked | `vs-rail--locked` | Items stretch to a common height (`align-items:stretch`; set `--rail-item-h`) | Retained for mixed-height rails; no longer used by Trending (the Performer Card rail is single-family). |
| Center snap | `vs-rail--snap-center` | Items center-snap | The settled card rests centered, neighbors peek both sides — Trending. |
| Gap override | `--rail-gap` (custom prop) | Override the 12px gap | Trending = 8. |
| Width override | `--rail-item-w` (custom prop) | Force a uniform item width | Trending = 288. |

> **`[hidden]` rails.** `.vs-rail[hidden] { display:none; }` — Recently Viewed keeps one listing rail per performer in the DOM and swaps them via the `hidden` attribute (the explicit rule is needed because `display:flex` would otherwise beat the UA `[hidden]` style).

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| Rest | — | Items sit on the flex track; first item at the 16px gutter; the last item clips at the right edge (orphan peek). |
| Dragging | press + drag | Native horizontal scroll with momentum (`-webkit-overflow-scrolling:touch`); scrollbar hidden — drag is the affordance. |
| Settle — proximity (default) | drag release | Item rests near the `scroll-padding` gutter; the orphan peek is **never yanked flush**. |
| Settle — mandatory | drag release on `--snap` / `--page` | Exactly one item settles per drag (center-settled with `--snap-center`). |
| Hidden | `[hidden]` attribute | `display:none` (explicit rule beats the rail's `display:flex`) — the Recently Viewed listing-rail swap. |
| Child focus | keyboard focus enters a card | Focusable cards remain individually reachable and scroll into view on focus. |
| Theme | `[data-theme]` | The rail paints nothing, so there is nothing to re-theme; items re-resolve their own tokens. **Never side-by-side markup.** |
| Reduced motion | `prefers-reduced-motion: reduce` | Momentum/smooth scroll falls back to instant (`scroll-behavior:auto`). |

## 6. Rules — do / don't

- Holds existing cards **as-is** — never restyle a card for the rail (a card that needs a rail-specific height uses the rail's `--locked` height, not a bespoke card variant).
- Gutter + gap use `--vs-space-*`; no raw px. Item width/height via the documented custom properties only.
- Do **not** pad the rail to a clean right edge — the clipped orphan is the intended "more →" cue.
- **No arrow chrome on a standard rail** — press+drag/momentum is the primary interaction. The **Recently Viewed** widget is the one exception: it composes `.vs-rail` and adds `.vs-list-section__nav` ‹ › buttons that programmatically scroll it — see `components-recent-card.md`.
- **Programmatic scroll contract** — for any consumer wiring JS to a rail (the Recently Viewed two-rail widget in `components-recent-card.md` is the reference implementation, shipped as delegated JS in the contact sheet):
  - Swappable rails hide via the `hidden` attribute (`.vs-rail[hidden]{display:none}`) — e.g. one `[data-rv-listings="{id}"]` rail per performer, keyed to `[data-rv-id]`, only the focused one visible.
  - Measure item offsets at **interaction time**, never cache them at init — a rail inside a `display:none` panel reports `offsetLeft: 0` and a stale base makes programmatic scrolls jump to the rail end.
  - **Capture scroll targets / `scrollLeft` by value before scheduling async work** (smooth scroll, settle debounce) — `feedback_capture-state-before-async`.
  - Drag-settle detection debounces `scroll`; a programmatic smooth scroll suppresses the settle handler for its own scroll window so arrows and drag stay in sync (‹ › + drag settle on the same focus handler).
- **When NOT to use:** a fixed 2-up Product-Card section → CSS grid in the screen spec (grids are **not** rails); paged arrow navigation as the primary control → compose the Recently Viewed pattern, don't modify the rail.
- Platform boundary: this spec is **app-only**; the web equivalent is the heavier paged-track + JS carousel — `components-carousel.md` `(web package)`. Different taxonomy; do not port either way.

## 7. Dynamic data slots

The rail itself renders no data — its children do. What varies:

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Rail items (children) | Any published card/row/chip, composed **as-is** | Each child's own spec owns its slots. Performer imagery always resolves through `shared/performer-images.md` (catalog-first; **varied** sets on dense layouts — `_scripts/performer_img.py pick`), never a hardcoded URL | Horizontal overflow **is** the interaction — the last item clips as the orphan peek | Not documented — no empty-rail (zero-item) state is specced or shipped *(flagged)* |
| Item count | Per section contract | Dense rails reproduce ~10 items + a partial orphan (Vince's "10 + orphan" rule); section counts live in `screen-shop.md` | — | — |
| `__stack` row count | 3 Image-Event rows (Favorites, Events Under $100) · 2 ranked rows (Top 25) | `screen-shop.md` section contracts; rows are base `.vs-li` variants | Rows keep base fluid width; the column is sized via `--rail-item-w` | — |
| `aria-label` | Section name (e.g. "Trending near you", "Favorites near you") | Mirrors the visible List-Section title; required on every rail | — | — |
| `data-rv-*` hooks | `data-rv-performers` / `data-rv-listings="{id}"` (+ `data-rv-id` on items) | Recently Viewed consumers only — full widget + data contract in `components-recent-card.md` | — | Absent outside the Recently Viewed widget |

## 8. Copy & voice

No visible text slots — the rail renders no copy of its own (section titles belong to the List-Section header, item copy to the composed cards). The only authored string is the `aria-label`, which mirrors the section's visible title (see §10).

## 9. Reference markup & CSS

```html
<!-- 1 · Standard drag rail — any cards/rows as direct children; the last item clips as the orphan peek -->
<div class="vs-rail" role="list" aria-label="Top 10 this week" style="--rail-item-w:320px;">
  <a class="vs-li vs-li--event" role="listitem" href="…">…</a>
  <a class="vs-li vs-li--event" role="listitem" href="…">…</a>
  <!-- …~10 items on a dense rail; the last clips as the orphan peek… -->
</div>

<!-- 2 · Category-chip rail — interactive toggle buttons, so role="group" (not list) -->
<div class="vs-rail" role="group" aria-label="Shop by category">
  <button class="vs-chip" aria-pressed="true">Sports</button>
  <button class="vs-chip" aria-pressed="false">Concerts</button>
  <button class="vs-chip" aria-pressed="false">Theater</button>
</div>

<!-- 3 · Mandatory center-snap rail — Trending: one Performer Card settles per drag, neighbors peek both sides -->
<div class="vs-rail vs-rail--snap vs-rail--snap-center" role="list" aria-label="Trending near you"
     style="--rail-item-w:288px; --rail-gap:8px;">
  <article class="vs-perf-card" role="listitem">…</article>   <!-- components-performer-card.md -->
  <article class="vs-perf-card" role="listitem">…</article>
</div>

<!-- 4 · Full-width pages — each item = the rail's content box (frame minus the 16px gutters) -->
<div class="vs-rail vs-rail--page" role="list" aria-label="Up Next For You">
  <article class="vs-promo-card vs-promo-card--prompt" role="listitem">…</article>   <!-- components-promo-card.md -->
  <a class="vs-promo-card vs-promo-card--guarantee" role="listitem" href="…">…</a>
</div>

<!-- 5 · Stacked-list pages — one __stack column of full-width rows per page
     (Favorites / Events Under $100 = 3 Image-Event rows; Top 25 = 2 ranked rows) -->
<div class="vs-rail vs-rail--page" role="list" aria-label="Favorites near you">
  <div class="vs-rail__stack" role="listitem">
    <a class="vs-li vs-li--event" href="…">…</a>
    <hr class="vs-divider">
    <a class="vs-li vs-li--event" href="…">…</a>
    <hr class="vs-divider">
    <a class="vs-li vs-li--event" href="…">…</a>
  </div>
  <div class="vs-rail__stack" role="listitem"><!-- …next 3 rows… --></div>
</div>

<!-- 6 · Height-locked rail — mixed-height items share one height -->
<div class="vs-rail vs-rail--locked" role="list" aria-label="…" style="--rail-item-h:192px;">…</div>

<!-- 7 · Recently Viewed hooks — rail side only; the widget, JS, and data contract live in components-recent-card.md -->
<div class="vs-rail vs-rail--snap" role="list" aria-label="Recently viewed performers" data-rv-performers>…</div>
<div class="vs-rail" role="list" aria-label="Viewed listings" data-rv-listings="pumpkins">…</div>
<div class="vs-rail" role="list" aria-label="Viewed listings" data-rv-listings="yankees" hidden>…</div>
```

```css
.vs-rail {
  --rail-item-w: auto;                               /* default: items size to content; a rail sets this to give every child one width */
  display: flex;
  gap: var(--rail-gap, var(--vs-space-md));          /* 12 default; per-rail override */
  overflow-x: auto;
  overflow-y: hidden;
  scroll-snap-type: x proximity;                      /* proximity → orphan peek rests naturally */
  -webkit-overflow-scrolling: touch;                  /* momentum on iOS */
  padding-inline: var(--vs-space-lg);                 /* 16 gutter — aligns to screen margin */
  scroll-padding-inline: var(--vs-space-lg);
  scrollbar-width: none;                              /* Firefox */
  -ms-overflow-style: none;
}
.vs-rail::-webkit-scrollbar { display: none; }        /* WebKit — drag/momentum only */

.vs-rail > * {
  flex: 0 0 var(--rail-item-w);   /* auto by default (content width); a rail may set --rail-item-w to size every child, or a child may set its own width */
  scroll-snap-align: start;
}

/* Height-locked rail (retained for mixed-height rails) */
.vs-rail--locked { --rail-item-h: auto; align-items: stretch; }
.vs-rail--locked > * { height: var(--rail-item-h, auto); }

/* Mandatory snap — one item settles per drag (Trending, Recently Viewed performers) */
.vs-rail--snap { scroll-snap-type: x mandatory; }

/* Full-width pages — item = rail content box (promo cards, stacked-list columns) */
.vs-rail--page { --rail-item-w: 100%; scroll-snap-type: x mandatory; }

/* One rail item = a vertical stack of full-width rows (+ dividers) */
.vs-rail__stack { display: flex; flex-direction: column; min-width: 0; }
.vs-rail__stack > .vs-divider { margin: 0; }

/* Swappable rails (Recently Viewed listings) hide via [hidden] */
.vs-rail[hidden] { display: none; }

/* Center-snap (the settled card rests centered) */
.vs-rail--snap-center > * { scroll-snap-align: center; }

@media (prefers-reduced-motion: reduce) {
  .vs-rail { scroll-behavior: auto; }
}
```

## 10. Accessibility

- **Press + drag / momentum** is the primary interaction — native horizontal scroll. No arrow chrome on a standard rail. (The **Recently Viewed** widget is the one exception — see §6.)
- **Keyboard / SR:** the rail is `role="list"` with `role="listitem"` children (or a native list); focusable cards remain individually reachable and scroll into view on focus. Give the rail an `aria-label` naming the section. A rail of interactive toggle controls (the category-chip rail) ships as `role="group"` instead.
- **Snap = proximity** so the orphan peek is never yanked flush — the partial card stays visible as the scroll affordance.
- **Reduced motion:** momentum/smooth scroll falls back to instant.
- Tap targets and contrast are owned by the composed items (dark contrast evaluated on `--vs-color-surface` `#101435`); the rail contributes no ink of its own.

## 11. Anti-drift contract

> **You may change:** the rail's children (§7 slots), modifier selection from §4, and the per-rail `--rail-gap` / `--rail-item-w` / `--rail-item-h` custom-property values a section contract specifies.
> **You may NOT change:** class names, the scoped custom-property names, snap behavior, gutter/gap token bindings, the orphan-peek rule, DOM structure, or the `[hidden]`/`data-rv-*` swap contract — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Superseded values (footnote — never build from this section)

| Superseded item | Was (v1.0 spec) | Dropped | Why |
|---|---|---|---|
| Trending markup example | A height-locked mixed rail: `<div class="vs-rail vs-rail--locked vs-rail--snap-center" style="--rail-item-h:192px; --rail-gap:8px;" role="list" aria-label="Trending near you">` holding an `.vs-mcard--landscape` hero + `.vs-pcard` neighbors ("Trending hero + Product Cards at one height") | 2026-07-06 (Phase-2 restructure) | Contradicted the spec's own Modifiers note ("`--locked` … no longer used by Trending — the Performer Card rail is single-family") and the shipped demo: Trending is a single-family `.vs-perf-card` rail on `.vs-rail--snap --snap-center` at `--rail-item-w:288px`, `--rail-gap:8px`. `--locked` remains for mixed-height rails generally. |
| `--rail-item-h` attribution "(Trending: 192)" | §Dimensions row tied the 192 example to Trending | 2026-07-06 (Phase-2 restructure) | Same staleness; 192 kept as a generic example value in §3. |

## Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-07-01 | App rails are **press+drag** (`.vs-rail`), not a paged arrow track | Vince: mobile carousels are drag-scrolled; arrows are the Recently-Viewed exception only. |
| 2026-07-01 | Snap = **proximity**, orphan peek preserved | Vince's "10 + orphan" rule — the partial last card is the intended "more →" affordance; never pad to a clean edge. |
| 2026-07-01 | New primitive rather than porting web `.vs-carousel` | Web carousel is a heavier paged-track + JS engine; app needs a lightweight scroll-snap rail. Different taxonomy (see `components-carousel.md` `(web package)`). |
| 2026-07-01 | `--locked` + `--rail-item-h` for the Trending rail | Vince: the Trending hero and its Product-Card neighbors share one height (192). *(Since superseded for Trending itself — see Superseded values; modifier retained for mixed-height rails.)* |
