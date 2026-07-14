# Screen — Production Page (App)

**Platform:** APP (iOS / Android, RN target) · **Status:** SOLIDIFIED — v1.0 (June 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → ▣ Screens → "Production Page — Full Screen"

> Screens are COMPOSITIONS — they assemble existing components and fill their dynamic slots. A screen spec introduces new primitives only when explicitly flagged as screen-local.

The Production Page is the **ticket-shopping screen** for one event (a "production"): a seating **map** on top, a **bottom sheet** of seat **listings** below, and the **chrome** (native status bar, App Bar, filter chips, zone chips) that frames them. It is a **composition**, not a new component — every region reuses an existing primitive. This doc is the assembly blueprint: what stacks where, which component each region is, and the screen-only scaffold classes that glue them together.

**Reuse rule:** This screen mints **no** component styling. The only new CSS it owns is layout scaffolding (`.vs-screen`, `.vs-statusbar`, `.vs-screen__*`) and a handful of screen-scoped overrides (full-bleed App Bar, sheet overlap, map canvas). All visual primitives — App Bar, Filters Row, Section Filters, Seat Listing, Sheet, Banner, Deal Score, Chips, Icon Button — live in their own specs and must not be re-specified here.

---

## 1. Composition manifest

| # | Region (top → bottom) | Component | Spec | Variant / modifiers | Slots filled (§4 data) |
|---|---|---|---|---|---|
| 1 | **Native status bar** | `.vs-statusbar` | screen-local (§2) | — | time `9:41` + signal/wifi/battery glyphs |
| 2 | **App Bar** | App Bar | `components-app-bar.md` | default (full-width + flat — no `--preview` chrome); trailing icon-buttons packed (§2 override) | back · title-1 "Los Angeles Dodgers" · title-2 "Dodger Stadium, Los Angeles, CA" · **info** + **share** icon-buttons |
| 3 | **Filters Row** | Filters Row | `components-filter-row.md` | right gutter dropped so chips bleed off-edge (§2 override) | fixed leading **toggle** (opens Filters Panel) + vertical divider, then scrolling chips: Date · Price · Qty · Recently Viewed · ADA · Perks · Clear All Filters |
| 4 | **Section Filters** | Section Filters | `components-section-filters.md` | single-select zone chips with `--vs-map-*` color dots; 8 px gap below before the map | Infield Seats (tier4) · Outfield Seats (tier3) · General Admission Lawn (ga) · Bullpen Seats (tier1) |
| 5 | **Seat Map** | `.vs-screen__map` | screen-local (§2) — asset `shared/assets/images/seatmap-stadium.svg` | — | The stadium SVG embedded as an **illustrative** asset on a `#F6F5FA` canvas. Flexes to fill the gap between chrome and sheet; interactive pan/zoom is deferred. |
| 6 | **Listings sheet** | Sheet | `components-sheet.md` | **inline** on this screen (not the modal/translated sheet) — fixed 390 px, overlaps the map (§2 override) | fixed **header** (title "921 Listings" + sort "Lowest Price" + live banner `--live` → `components-banner.md`, count "3,303") + scrolling **body** of listings |
| 7 | **Seat Listings** | Seat Listing | `components-seat-listing.md` | full state/variant range shown (§4 variance table) | 22 rows, sorted by the active sort (default **Lowest Price**), prices ascending $42 → $890 |

Every row points at a component spec; region 1 and 5 are the screen-local scaffold elements defined in §2. The scrolling list inside the sheet body ships **≥ 20 rows**.

### Composition / reuse map

```
Production Page
├─ .vs-statusbar ............... screen-only (time + OS glyphs)
├─ .vs-app-bar ................. App Bar  → Icon Button ×3, 2-line title
├─ .vs-filter-row .............. Filters Row → Chip ×N, Divider, iconSliders; toggle → Filters Panel (Sheet)
├─ .vs-section-filters ......... Section Filters → Chip + .vs-dot (--vs-map-*)
├─ .vs-screen__map ............. stadium SVG asset (illustrative)
└─ .vs-sheet ................... Sheet
   ├─ header (fixed) ........... .vs-sheet__title + .vs-sheet__action (sort) + .vs-banner-urgency--live
   └─ body (scroll) ............ .vs-screen__listings → .vs-seat-listing ×22
                                  └─ Deal Score (.vs-tag-deal), trust glyphs, zone rail (--vs-map-*)
```

Opening the Filters Row **toggle** presents the **Filters Panel** (`components-filters-panel.md`) inside a modal Sheet (with Backdrop). That panel is the only modal layer this screen introduces.

---

## 2. Screen-local elements

Everything in this section is screen scaffolding, not a system component. If any of it recurs on a second screen, it must be promoted to a component spec.

### 2.1 Scaffold — `.vs-screen`

A fixed **375 × 812** device frame, `display:flex; flex-direction:column`. The chrome rows are `flex:none` (fixed height), the **map flexes** to absorb slack, and the **sheet is a fixed 390 px**. Result: the map shrinks/grows with device height while the sheet stays constant.

```css
.vs-screen {
  width: 375px; max-width: 100%; margin: 0 auto;
  background: var(--vs-color-surface);
  border: 1px solid var(--vs-color-outline);
  border-radius: var(--vs-radius-lg); overflow: hidden;
  display: flex; flex-direction: column;
  height: 812px;                                   /* full mobile screen */
}
/* fixed chrome rows */
.vs-screen > .vs-statusbar,
.vs-screen > .vs-app-bar,
.vs-screen > .vs-filter-row,
.vs-screen > .vs-section-filters { flex: none; }
.vs-screen > .vs-section-filters { margin-bottom: var(--vs-space-sm); }   /* 8 px before the map */

/* map flexes; anchored to TOP so the canvas can extend downward without moving the map art */
.vs-screen > .vs-screen__map { flex: 1 1 auto; min-height: 0; object-fit: contain; object-position: center top; }

/* sheet: fixed height, overlaps the map by one corner-radius so the rounded top corners read */
.vs-screen .vs-sheet { position: relative; z-index: 1; transform: none; box-shadow: var(--vs-elev-2);
  height: 390px; flex: none; overflow: hidden; margin-top: calc(-1 * var(--vs-radius-lg)); }
```

### 2.2 Native status bar — `.vs-statusbar`

```html
<div class="vs-statusbar" aria-hidden="true">
  <span class="vs-statusbar__time">9:41</span>
  <span class="vs-statusbar__icons"><!-- signal · wifi · battery SVGs --></span>
</div>
```

```css
.vs-statusbar { display:flex; align-items:center; justify-content:space-between;
  height: 44px; padding: 0 var(--vs-space-xl);
  background: var(--vs-color-surface); color: var(--vs-color-on-surface); }
.vs-statusbar__time  { font-family: var(--t-family); font-size: var(--t-minor-size); font-weight: var(--t-minor-w-bold); }
.vs-statusbar__icons { display:inline-flex; align-items:center; gap: 6px; }
.vs-statusbar__icons svg { display: block; }
```

Time is **Minor (14) Bold**. The bar shares `--vs-color-surface` with the App Bar so the two read as a single fixed band above the scroll. Glyphs are inline SVG (`currentColor`) so they flip with the theme.

> `.vs-statusbar` is also consumed by the other assembled screens (Shop, Checkout, Ticket Tab, Profile) — see the promotion flag in the findings log; until promoted, this spec is its home.

### 2.3 Sheet-header scaffold — `.vs-screen__sheet-titlerow` · `.vs-screen__sort` · `.vs-screen__listings`

```css
.vs-screen .vs-sheet__header { flex-direction: column; align-items: stretch; height: auto;
  padding: 0; gap: 0; position: relative; z-index: 1;
  background: var(--vs-color-surface); }            /* white (light) · #101435 (dark = --vs-color-surface) */
.vs-screen__sheet-titlerow { flex: 1 1 auto; display:flex; align-items:center; justify-content:space-between;
  gap: var(--vs-space-md); padding: var(--vs-space-sm) var(--vs-space-lg) 0; }
.vs-screen .vs-sheet__header .vs-banner-urgency { flex: none; width: 100%; border-radius: 0; }   /* full-width + square; keeps its own --live blue band */
.vs-screen__sort { display: inline-flex; align-items: center; gap: var(--vs-space-2xs); }
.vs-screen__sort svg { width: 18px; height: 18px; flex: none; }
.vs-screen .vs-sheet__body { flex: 1 1 auto; min-height: 0; overflow-y: auto; padding-top: var(--vs-space-sm); }
.vs-screen__listings { display: flex; flex-direction: column; gap: var(--vs-space-sm); }
```

### 2.4 Screen-scoped overrides (why each exists)

| Override | Reason |
|---|---|
| `.vs-screen .vs-app-bar__icon-btn + .vs-app-bar__icon-btn { margin-left: calc(-1 * var(--vs-space-sm)); }` | Pack the trailing icon-buttons (info + share) together, no gap; back stays left. (The App Bar is full-width + flat by default now — no width/shape/shadow override needed.) |
| `.vs-screen__map { padding: var(--vs-space-lg) var(--vs-space-2xl); background:#F6F5FA; }` | Side/top breathing room around the map art; `#F6F5FA` map canvas is **theme-independent** (same light + dark, per Vince). Shipped rule also sets `display:block; width:100%; height:auto; box-sizing:border-box` (see §5). |
| `.vs-screen .vs-sheet { margin-top: calc(-1 * var(--vs-radius-lg)); }` + map `object-position:center top` | Lets the map canvas extend **down** under the sheet while the art stays put, so the sheet's rounded corners sit on the canvas. |
| `.vs-screen .vs-filter-row { padding-right: 0; }` | Drops the Filters Row's right gutter so the scrolling chips **bleed off the right edge** (a scroll affordance). The leading toggle keeps its 16px left margin. |

> `#F6F5FA` is the one intentional raw value on this screen — a fixed map-area canvas that must not flip with theme. Everything else is token-resolved.

---

## 3. Layout & chrome rules

- **Canvas.** The screen frame carries `--vs-color-surface` (white light · `#101435` dark) — not `--vs-color-background`. The map region sits on its own theme-independent `#F6F5FA` canvas (§2.4).
- **Full-width header.** Status bar + App Bar on any screen must be full-width — this is now the **base** behavior of `.vs-app-bar` (`components-app-bar.md`: no `max-width`, no radius/shadow/margin); no per-screen override is needed. Both carry `--vs-color-surface` so the fixed header reads as one block above the page.
- **Scroll.** The filter chips scroll inside `.vs-filter-row__scroll`; the leading toggle + divider stay fixed. The scroll wrapper is pulled flush to the divider (`margin-left:-8px` + `padding-left:8px`) so chips clip **at** the bar with no dead zone. The listings scroll inside the sheet body; the sheet header is **pinned** (does not scroll with the listings).
- **Sheet behavior.** The sheet is inline here; the modal/translated Sheet behavior (drag handle, snap points, backdrop) is documented in `components-sheet.md` and applies when the Filters Panel opens.
- **Z-order.** Local stacking only: the sheet and its header each carry `z-index:1` (relative) so the rounded corners overlap the map and the scrolling listings pass **behind** the pinned header. No `--vs-z-*` tokens on the screen itself — the Filters Panel modal layer binds its own `--vs-z-*` values via the Sheet + Backdrop specs.

### Sheet header layout

The sheet uses the **Sheet** primitive but is laid out inline (no backdrop, no translate). Its header is a **column**: a sort/title row on top, the **live "fans shopping" banner** pinned below it. The header height is **auto** so the full 30 px banner is never clipped; the body takes the rest and scrolls.

- **Sort** reuses `.vs-sheet__action` (Body 16 / Medium / primary) + a 18 px `iconSort` glyph (`.vs-screen__sort`). The spec's Sheet header omits a sort icon; the live product shows one, so it is included here.
- **Banner** is the `--live` urgency banner (`components-banner.md` — its own `info-container` blue band, white-on-blue count). It is full-width + square inside the header and **pinned** (does not scroll with the listings).
- **Header background** is `--vs-color-surface` → white in light, **#101435 in dark mode only**. Title (`on-surface`) and sort (`primary`) keep their theme-responsive base colors.

### Tokens on this screen

Spacing `--vs-space-*` · radii `--vs-radius-*` (sheet/screen `lg`, media `sm`, chips/toggle `full`) · type `--t-*` · color `--vs-color-*` (chrome, text, surfaces) · seating `--vs-map-*-primary` (zone rails + dots, **map-only**) · elevation `--vs-elev-2` (sheet) · motion `--vs-duration-*`/`--vs-ease-*` (sort/press transitions). The single deliberate raw value is the `#F6F5FA` map canvas (theme-independent by design).

### Theming & accessibility

- **Dynamic theme.** The whole screen renders once and follows `[data-theme]` on `<body>` — no side-by-side light/dark markup. The map canvas (`#F6F5FA`) and the live banner's blue band are the intentional theme-independent surfaces; the sheet header resolves to **#101435 in dark only** via `--vs-color-surface`.
- **Status/landmark roles.** The live banner is `role="status" aria-live="polite"`. Each listing is a single focusable `<a>`; trust-icon clusters carry an `aria-label`; decorative glyphs are `aria-hidden`.
- **Targets.** App Bar icon-buttons are 48 px tap / 32 px glyph; the filter toggle is 44 × 34; chips/listings are full-row tap targets.
- **Contrast.** Dark-mode contrast is judged against the raised surface (`#101435`), not the page canvas.

---

## 4. Data contract

Real data the screen renders (all values as shipped in the demo):

| Slot | Value | Source |
|---|---|---|
| Event / venue (App Bar title block) | "Los Angeles Dodgers" · "Dodger Stadium, Los Angeles, CA" | production data |
| Filter chips | "Fri Aug 5 · 1:20 PM" (date, `iconCalendar` leading) · "$423 – $1,245" (price) · "Qty" · "Recently Viewed" (pressed, `iconEyeView`) · "ADA Accessible" · "Perks ▾" · "Clear All Filters" | active filter state |
| Zone chips | Infield Seats (`tier4`) · Outfield Seats (`tier3`) · General Admission Lawn (`ga`) · Bullpen Seats (`tier1`) — dots via `.vs-dot` + `--vs-map-{tier}-primary` | venue zone config (`map-colors.md`) |
| Listing count | "921 Listings" (`.vs-sheet__title`) | live inventory |
| Sort | "Lowest Price" + `iconSort` | active sort |
| Live banner count | "3,303" fans shopping | live shopper data |
| Seat map | `shared/assets/images/seatmap-stadium.svg` (illustrative) | package asset |
| Seatview thumbs | `shared/assets/images/seatview-upperbox-322.jpg` on **every** row | venue seatview asset — **never a performer image** |

No performer imagery appears on this screen (media are venue seatviews + the stadium map). If performer art is ever added, it routes through `shared/performer-images.md` (catalog-first, `_scripts/performer_img.py pick` for varied sets).

### Seat Listings — data model & variance

Each row is a `.vs-seat-listing` (see `components-seat-listing.md` for full anatomy/states). The list demonstrates the full range of the component by varying these fields row-to-row. The default sort is **Lowest Price**, so rows ascend in price.

| Field | Element | Variance shown |
|---|---|---|
| Zone rail | `__zone` + `--vs-seat-zone: var(--vs-map-{tier}-primary)` | `ga` · `tier1`–`tier4` — color-keyed to the seating area |
| View thumb | `__media > img` | Seat-view photo on **every** row (`seatview-upperbox-322.jpg`) |
| Viewed pill | `__viewed` | On rows the shopper recently opened |
| Section | `__title` | Field/Diamond/Club/Loge/Terrace/Upper/Bleacher/Outfield/GA … |
| Row + qty | `__meta` | "Row C · 2-6 tickets", "Suite · 6-20 tickets", "General Admission · 1-8 tickets" |
| Trust icons | `__badges` → `.vs-si-badge--instant` / `--seller` | none · instant only · seller only · both |
| Low-price flag | `__lowprice` | "Low Price in Section" on section leaders |
| Deal Score | `.vs-tag-deal--{tier}` | Tier follows the **canonical** score→tier classification (below) — **never invent ranges** |
| Fees | `__fees` | "Fees Incl." + struck was-price on some rows |
| Price | `__price` + `__unit` | "$NNN ea", ascending $42 → $890 |
| Best value | `--highlight` | **One** row gets the 2 px brand-gradient frame |

> ### ⚠️ Deal Score classification is CANONICAL — never invent ranges
> The score→tier mapping is fixed and identical on web + app. Look it up; do not guess. **Source of truth:** `deal-score.md` (shared — score→tier ranges + the "10.0 Fantastic ≈ one per production" frequency rule); platform styling in `components-tags-chips.md` "Deal Score Tag" (app) / `components-badges.md` (web package). Rendering reminders as published there: **10.0 Fantastic** renders as `"10.0 Fantastic"` text inside the gradient pill — **no inner `__badge`**; there is no "Good" tier; the class is `.vs-tag-deal--very-good` (hyphenated), not `--very`. The trust-icon green/teal and deal-tag colors all theme-flip; nothing is hardcoded.

The reference build ships **22 rows**: **1 Fantastic (10.0)** / 8 Excellent / 8 Great / 3 Very Good / 2 untagged; 17 with trust icons; 6 low-price flags; 10 struck-fee rows; 3 viewed; 1 highlight (the Fantastic row).

Seat-map pan/zoom and live listing data are out of scope for v1.0 (illustrative asset + static rows).

---

## 5. Reference markup

Assembly-order skeleton — component blocks are referenced, not restated (each component's §9 has its copy-paste markup):

```html
<div class="vs-screen vs-screen--production">   <!-- --production = demo naming hook; no CSS binds to it -->

  <div class="vs-statusbar" aria-hidden="true">
    <span class="vs-statusbar__time">9:41</span>
    <span class="vs-statusbar__icons"><!-- signal · wifi · battery SVGs --></span>
  </div>

  <header class="vs-app-bar">
    <!-- back icon-btn (iconArrowLeft) · __title-block (title-1 event / title-2 venue+date)
         · info icon-btn · share icon-btn — components-app-bar.md -->
  </header>

  <div class="vs-filter-row" role="group" aria-label="Filters">
    <!-- __toggle (iconSliders) · .vs-divider--vertical · __scroll → .vs-chip ×6 + __clear
         — components-filter-row.md -->
  </div>

  <div class="vs-section-filters" role="group" aria-label="Seating zones">
    <!-- .vs-chip ×4, each with .vs-dot (--vs-dot-color: var(--vs-map-{tier}-primary))
         — components-section-filters.md -->
  </div>

  <img class="vs-screen__map" src="../shared/assets/images/seatmap-stadium.svg"
       alt="Interactive seat map — tap a zone to filter listings">

  <div class="vs-sheet">
    <span class="vs-sheet__handle" aria-hidden="true"></span>
    <div class="vs-sheet__header">
      <div class="vs-screen__sheet-titlerow">
        <h2 class="vs-sheet__title">921 Listings</h2>
        <button class="vs-sheet__action vs-screen__sort" type="button">
          <svg><!-- iconSort (up/down), 18px --></svg>Lowest Price</button>
      </div>
      <div class="vs-banner-urgency vs-banner-urgency--live" role="status" aria-live="polite">
        <span class="vs-banner-urgency__icon"><!-- iconEyeView --></span>
        <span class="vs-banner-urgency__msg"><span class="vs-banner-urgency__count">3,303</span> fans shopping for these tickets</span>
      </div>
    </div>
    <div class="vs-sheet__body">
      <div class="vs-screen__listings">
        <!-- .vs-seat-listing ×22 — components-seat-listing.md §9;
             deal tags per deal-score.md; icon glyphs = complete registry SVGs from assets/icons/ -->
      </div>
    </div>
  </div>

</div>
```

Shipped map rule (full form — §2.4 shows the abbreviated reason-for-being):

```css
.vs-screen__map { display: block; width: 100%; height: auto; box-sizing: border-box;
  padding: var(--vs-space-lg) var(--vs-space-2xl); background: #F6F5FA; }   /* map-area canvas — theme-independent (#F6F5FA in light + dark, per Vince) */
```

All scaffold CSS is in §2 (byte-matched to the contact sheet). Icons on this screen — `iconArrowLeft`, `iconInfoCircle`, `iconShare`, `iconSliders`, `iconCalendar`, `iconEyeView`, `iconSort` — are registry SVGs (`assets/icons/`), inlined complete and unmodified.

---

## 6. Anti-drift contract

> **You may change:** slot content (§1 rightmost column / §4 values) with real production data.
> **You may NOT change:** the composition, component variants, or any component's internals — component fixes happen in the component's own spec, never patched at the screen level (base owns shared behavior). Also fixed: the scaffold values (375 × 812 frame, 44 px status bar, 390 px sheet, radius-lg overlap, `#F6F5FA` map canvas) and the screen-scoped overrides in §2.4 — unless the task input directly specifies the change.
> **Email/marketing use:** an assembled screen is not a tailored base — the package router's email/marketing mode tailors individual components (see each composed component's own contract), never a full screen composition.

---

## Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-06 | Map canvas is raw `#F6F5FA`, theme-independent | Per Vince — fixed map-area canvas must not flip with theme; the screen's one intentional raw value. |
| 2026-06 | Sort icon included in the sheet header | The Sheet spec's header omits a sort icon; the live product shows one. |
| 2026-06 | No per-screen App Bar width/shape/shadow override | Full-width + flat became the App Bar **base** behavior (page-header rule — status bar + App Bar full-width on every screen). |
| 2026-06 | Sheet is inline (no backdrop/translate); fixed 390 px; overlaps map by one corner radius | Rounded top corners must read against the map canvas; modal Sheet behavior applies only to the Filters Panel. |
| 2026-06 | Seat-map pan/zoom + live listing data deferred | v1.0 ships an illustrative asset + static rows. |
