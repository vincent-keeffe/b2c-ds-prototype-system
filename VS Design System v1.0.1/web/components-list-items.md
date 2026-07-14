# List Items (Web)

**Platform:** WEB · **Category:** Components (row-based list cells — Small · Popular Performer · Production · Ticket Listing)
**Status:** SOLIDIFIED — v1.2 (May 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-web-contact-sheet.html` → Lists tab → List Item Small · Popular Performer · Production · Ticket Listing
**Composes:** Badges (`components-badges.md` — `vsbadge--contained-secondary` scarcity · `vsbadge--contained-status` value · `vsbadge--listing-price` · Deal Score Badges Family 2) · Buttons (`components-buttons.md` — sm Secondary `.vs-btn--secondary.vs-btn--sm` as the adjacent Find Tickets action) · inline icons `assets/icons/iconSuperSeller.svg` + `assets/icons/iconInstantTicket.svg` · performer imagery via `shared/performer-images.md` · seating-zone palette `map-colors.md` · **Composed by:** search-suggestion / recents modals, schedule + results pages, "Popular Right Now" feeds, seat-picker listing results
**Shared logic:** Deal Score score→tier classification → `shared/deal-score.md`; badge styling → `components-badges.md` Family 2; this file only *composes* that badge — it defines neither the ranges nor the badge chrome.

> List Items are the **horizontal, row-based counterpart to Cards**: where Cards (`components-cards.md`) live in discovery grids and carousels, List Items live in vertical scanning lists — search results, schedule pages, popular-performer feeds, and ticket-selection screens. They are NOT dropdown suggestion chrome — a text-only row inside a transient search/geolocation panel is a Search List Item (`components-search-list-item.md`); if the row needs a thumbnail, a price, or a deal-score badge, it's a List Item.

---

## 1. Purpose & where used

List Items render one entity per row for **comparison and scanning** down a vertical list. All type values use `--t-*` tokens; dimensions snap to the 8px grid (deviations are called out); focus uses `--vs-color-primary` (Cobalt 450) per the April 2026 rebrand. For Card-vs-List-Item routing see `components-cards.md` §6 ("When in doubt: comparison → List Item; discovery → Card").

### Family taxonomy

| List Item | Entity | Image / Avatar | Right-aligned action | Use |
|---|---|---|---|---|
| **Small** | Production · Venue | 56 round avatar | — | Dense lists (search suggestions, recents, in-modal lists) |
| **Popular Performer** | Performer (artist / team) | 88×72 image (Wide) · 80×80 (Narrow), radius `--vs-radius-2xs` (2px) | `Find Tickets` (sm Secondary) | Featured performer feeds, "Popular Right Now" rails |
| **Production** | Event / show | Date column (no image) | `Find Tickets` (sm Secondary, Wide only) | Event lists — schedule pages, results lists, calendar feeds |
| **Ticket Listing** | Ticket option | 88×72 venue/section image, radius `--vs-radius-2xs` (2px) | Price block (text-only) | Ticket selection / seat-picker rows |

All four ship in **5 core states** (Enabled · Hover · Pressed · Focus · Loading) plus Disabled · Selected · Error (§5). Popular Performer + Production each ship a **Wide** (desktop) and **Narrow** (mobile) layout.

## 2. Anatomy

```
Small (round avatar)        Popular Performer / Production / Ticket Listing (rect image / date col)
┌────────────────────┐      ┌──────────────────────────────────────────────────────────────────┐
│  ⊙   Title          │      │ ▭   Title row                            [Right-aligned action] │
│  ⊙   Meta           │      │     Meta row                                                    │
│      Sub-meta       │      │     (optional sub-meta)                                         │
└────────────────────┘      └──────────────────────────────────────────────────────────────────┘
```

**Container & interactive frame.** The full row is a single interactive region. Image / avatar / date column and text sit inside the same `<a>`/`<button>`. Hover and Pressed states tint the **whole row background**. State tints align edge-to-edge with the row outline — there is no extra padding around the row in the manner of Cards (Cards have an 8px frame inset; rows do not).

### 2.1 Small — `.vsli` (base)

Dense list cell with circular avatar (`.vsli__avatar`, 56). Two content shapes: **Production** (3-line: name · date+time · venue) and **Venue** (2-line: name · city, state).

```
┌─────────────────────────────────────────────────┐
│  ⊙  Production Name                             │   row min-height 64 (3-line) / 56 (2-line)
│  ⊙  Mon Sep 18 at 7:30 PM   ← magenta date     │   avatar 56 round, sits centered in row
│      Venue Name             ← Gray 500 sub     │
└─────────────────────────────────────────────────┘
   .vsli__avatar   .vsli__text > .vsli__name / .vsli__dt (.dt-date .dt-at .dt-time) / .vsli__sub
```

### 2.2 Popular Performer — `.vsli--perf`

Featured performer row: logo (`.vsli--perf__logo`), badge stack (`.vsli--perf__badges`), name, meta, and right-aligned **Find Tickets** sm Secondary button (`.vsli--perf__action`, Wide only).

```
Wide (desktop)                                                              Narrow (mobile)
┌──────────────────────────────────────────────────────────────────────┐   ┌─────────────────────────────────────┐
│ ▭   🔥 3% of tickets left   💰 Deals Available                      │   │ ▭   🔥 3% of tickets left  💰 Deals │
│ ▭   Chicago Bears                               [ Find Tickets ]    │   │ ▭   Chicago Bears                   │
│ ▭   12 Upcoming Events                                              │   │ ▭   12 Upcoming Events              │
└──────────────────────────────────────────────────────────────────────┘   └─────────────────────────────────────┘
  row 108 tall · logo 88×72                                                  row 108 tall · logo 80×80 · no button (whole row taps)
```

### 2.3 Production — `.vsli--prod`

Event row with a **Date column** (`.vsli--prod__date` — no image), body (`.vsli--prod__body`: optional badge row, name, venue), and right-aligned Find Tickets (`.vsli--prod__action`, Wide only). The most common list type.

```
┌──────────────────────────────────────────────────────────────────────────────┐
│   SAT  │ 💰 Deals Available                                                 │
│ Nov 19 │ Kevin Hart                                       [ Find Tickets ]  │   Wide ~88 tall · Narrow ~80, no button
│ 1:00 PM │ United Center · Chicago, IL                                        │
└──────────────────────────────────────────────────────────────────────────────┘
  └─ Date column (88 wide, centered .d-dow / .d-date / .d-time, 1px divider on its right edge)
```

> **Date column is horizontally centered** (DOW · Date · Time stacked, each centered within the 88px column). A **1px vertical divider** (`--vs-color-outline-variant`) runs the full row height between the date column and the body. The divider is part of the date column (its right border) so the body doesn't need to know about it.

### 2.4 Ticket Listing — `.vsli--tl`

Ticket-selection row: **always-present 8px seating-zone color rail** on the left edge (`.vsli--tl::before`), 88×72 venue/section image (`.vsli--tl__img`), body (`.vsli--tl__title` + `.vsli--tl__attrs` with inline icons + listing badges), right-aligned price column (`.vsli--tl__price-col`). **No Find Tickets button** — the whole row is the tap target.

```
┃▭   Upper Reserved 312                          Fees Incl. $5,525
┃▭   Row 1 · 2-24 tickets ⚡✓                   $4,290 ea
┃▭   ▩ Lowest Price in Section
┃▭   ▣ 9.0 Excellent
└─ seating-zone color rail (8px wide, full height) — ALWAYS PRESENT, color = seat's map zone (--vsli-tl-zone)
```

## 3. Dimensions & tokens

### 3.1 Container & interactive frame (shared)

| Property | Token | Value |
|---|---|---|
| Row internal padding (left) — Production · Ticket Listing | `--vs-space-lg` | 16px |
| Row internal padding (right) — Production · Ticket Listing | `--vs-space-xl` | 24px (asymmetric — right gutter is heavier to give the action / price block room to breathe) |
| Row internal padding (Y) | `--vs-space-md` | 12px — top/bottom (all variants) |
| Row padding (Small) | `--vs-space-md` | 12px — symmetric (avatar-led layout, no asymmetric pull) |
| Row padding (Popular Performer) | `--vs-space-md` (Y) · `--vs-space-lg` (X) | 12 / 16 — symmetric; Find Tickets button has its own min-width gutter |
| Row border (Enabled, all but Small) | `1px --vs-color-outline-variant` | `#EFEFF6` |
| Row border (Loading, all but Small) | `2px --vs-color-outline-variant` | `#EFEFF6` — slightly thicker to read as a "skeleton frame" |
| Row border-radius (Production · Ticket Listing) | `--vs-radius-xs` | 4px — sharp/utilitarian |
| Row border-radius (Popular Performer · Small) | `--vs-radius-sm` | 8px — softer for performer/avatar contexts |
| Image radius (Popular Performer · Ticket Listing) | `--vs-radius-2xs` | 2px — **canonical** (locked April 2026) |
| Avatar shape (Small) | full circle | `border-radius: 9999px` |
| Image → text gap | `--vs-space-md` | 12px (Wide + Small — Small inherits the base row gap) · `--vs-space-sm` 8px (Narrow) |
| Vertical gap between text rows | `--vs-space-2xs` | 2px |
| Right action gutter | `--vs-space-lg` | 16px — between text block and Find Tickets / price |
| Focus ring | 2px `--vs-color-primary` | Cobalt 450, drawn **INSIDE** (`outline-offset: -2px`) — the ring hugs the row edge without growing the row's footprint (list density doesn't tolerate the 2px outset ring Cards use) |
| Row state transition | `var(--vs-duration-fast) var(--vs-ease-standard)` | background-color only |
| Vertical gap between rows in a list | `--vs-space-sm` | 8px |

> **`--vs-radius-2xs` (2px)** is the canonical token for inline image rounding (locked April 2026). Used by List Items, deal tags, and small inline thumbnails — softer-than-sharp corner that reads as "image" without competing with the row's 4–8px corner.

### 3.2 Type — reused from Cards

List Items reuse the **Production / Performer type mapping** confirmed for Cards (see `components-cards.md`). Same tokens, same color tiers — what changes is layout, not type.

| Slot | Token (Wide / default) | Token (Narrow / Small) | Color |
|---|---|---|---|
| Entity name (Performer / Production / Venue) | `t-body-bold` (16/700) | `t-body-bold` (16/700) | `--vs-color-on-surface` |
| Section / Listing title (Ticket Listing) | `t-body-bold` (16/700) | — | `--vs-color-on-surface` |
| Date — magenta accent (Production) | `t-detail-medium` (12/500) | `t-detail-medium` | `var(--vs-color-secondary)` |
| `·` separator | `t-detail-medium` | `t-detail-medium` | `--vs-color-on-surface` |
| Time (Production) | `t-detail` (12/400) | `t-detail` | `--vs-color-on-surface` |
| Venue / city, state | `t-detail` | `t-detail` | `--vs-color-on-surface-2` (Gray 500 #474B5E) |
| Meta row (Performer "12 Upcoming Events") | `t-detail` | `t-detail` | `--vs-color-on-surface-2` |
| Date column day-of-week (e.g. `SAT`) | `t-detail-medium` + canonical **all-caps variant** (`--t-detail-caps-ls`, `--t-detail-caps-lh`, `--t-detail-caps-tt`) | same | `--vs-color-on-surface-2` |
| Date column date (e.g. `Nov 19`) | `t-body-bold` | `t-body-bold` | `var(--vs-color-secondary)` (magenta — same accent rule as Production card) |
| Date column time (e.g. `1:00 PM` — thin space `&thinsp;` between numeric and AM/PM, see `typography.md` Time Format) | `t-detail-medium` | `t-detail-medium` | `--vs-color-on-surface` |
| Price (Ticket Listing primary) | `t-body-bold` | — | `--vs-color-on-surface` |
| Price suffix `ea` | `t-detail` | — | `--vs-color-on-surface-2` |
| `Fees Incl. $5,525` strikethrough | `t-detail` (line-through) | — | `--vs-color-on-surface-3` (Gray 600 #717488) |

> **Heavier role = bolder weight, not larger size.** Names stay at `t-body-bold` across Wide and Narrow because list density is constant — only Cards bump up to `t-subhead-black` on Large. If a future list role needs editorial lift (e.g. featured row), surface it before reaching for a heavier scale step.

### 3.3 Small

| Property | Token / value |
|---|---|
| Avatar | 56 × 56, `border-radius: 9999px` |
| Avatar → text gap | `--vs-space-md` (12px) |
| Row padding | `--vs-space-md` 12px (Y) · `--vs-space-md` 12px (X) — 8px implied via image margin |
| Row min-height (Production / 3-line) | 64 |
| Row min-height (Venue / 2-line) | 56 |
| Row border-radius (Hover / Pressed tint + Focus ring) | `--vs-radius-sm` (8px) |

Small uses **no border at rest** — the avatar + text are the visual frame. Hover and Pressed tints frame the whole row to the 8px corner radius.

### 3.4 Popular Performer

| Property | Wide | Narrow |
|---|---|---|
| Row width | fluid (max-content of container) | container-width, min 320 |
| Row height (fixed) | 108 | 108 |
| Row border-radius | `--vs-radius-sm` (8) | `--vs-radius-sm` (8) |
| Row border (Enabled) | 1px `--vs-color-outline-variant` | 1px `--vs-color-outline-variant` |
| Logo image | 88 × 72, radius `--vs-radius-2xs` (2) | 80 × 80, radius `--vs-radius-2xs` (2) |
| Logo → text gap | `--vs-space-md` (12) | `--vs-space-sm` (8) |
| Badges → name gap | `--vs-space-2xs` (2) | `--vs-space-2xs` (2) |
| Name → meta gap | `--vs-space-2xs` (2) | `--vs-space-2xs` (2) |
| Right action gutter (Wide only) | `--vs-space-lg` (16) | — |
| Find Tickets button | sm Secondary (32 × auto, see `components-buttons.md`) | — |

### 3.5 Production

| Property | Wide | Narrow |
|---|---|---|
| Row width | fluid | container, min 320 |
| Row min-height | 88 | 80 |
| Row border-radius | `--vs-radius-xs` (4) | `--vs-radius-xs` (4) |
| Row border (Enabled) | 1px `--vs-color-outline-variant` | 1px `--vs-color-outline-variant` |
| Date column width | 88 | 88 |
| Date column → text gap | `--vs-space-md` (12) | `--vs-space-sm` (8) |
| Find Tickets button (Wide) | sm Secondary | — |
| Right action gutter (Wide) | `--vs-space-lg` (16) | — |

**Date column bindings** (see §3.2 for the token stack):

| Slot | Token | Color | Example |
|---|---|---|---|
| Day of week | `t-detail-medium` + canonical **all-caps variant** (`--t-detail-caps-ls`, `--t-detail-caps-lh`, `--t-detail-caps-tt`) | `--vs-color-on-surface-2` | `SAT` |
| Date | `t-body-bold` | `var(--vs-color-secondary)` (magenta accent — date emphasis only) | `Nov 19` |
| Time | `t-detail-medium` | `--vs-color-on-surface` | `1:00 PM` |

> The date column is the visual anchor for the row. Magenta on the date matches the Production-Card date treatment — it's the **same role** (event-time emphasis), not a new use of magenta. Day-of-week and time stay neutral so the date carries the accent alone.

### 3.6 Ticket Listing

| Property | Token / value |
|---|---|
| Row width | fluid (typically rendered 2-up on desktop, 1-up on mobile) |
| Row min-height | 93 (rail is inset — same height with or without rail) |
| Row border-radius | `--vs-radius-xs` (4) |
| Row border (Enabled) | 1px `--vs-color-outline-variant` |
| Image | 88 × 72, radius `--vs-radius-2xs` (2) |
| Seating-zone color rail (always present) | 8 × full-row-height, color `var(--vsli-tl-zone)` with `--vs-map-tier3-secondary` fallback. Color = seat's zone color from the interactive map (`--vs-map-*` palette). **Map color, not UI color** — see `map-colors.md`. Set per row via inline style or a per-row CSS custom property. |
| Image → text gap | `--vs-space-sm` (8) |
| Text block → price gap | `--vs-space-lg` (16) — minimum |
| Row padding (X) | left `calc(var(--vs-space-lg) + 8px)` (16 + 8 for the rail) · right `--vs-space-xl` (24) |
| Row padding (Y) | `--vs-space-md` (12) |

Scoped custom property declared by this component: **`--vsli-tl-zone`** (zone-rail color; per-row, data-driven; never a global token).

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Small — Production | `.vsli` (3-line content) | name · date+time ("at" separator) · venue | Dense suggestion/recents lists where the entity is an event |
| Small — Venue | `.vsli` (2-line content) | name · city, state | Same dense contexts, entity is a venue |
| Popular Performer — Wide | `.vsli.vsli--perf` | 108 fixed height, logo 88×72, badge stack, Find Tickets action | Featured performer feeds on desktop widths |
| Popular Performer — Narrow | `.vsli.vsli--perf.vsli--perf--narrow` | logo 80×80, gap 8, **no Find Tickets** (whole row taps) | Same feed at mobile widths (apply ≤ 480px) |
| Production — Wide | `.vsli.vsli--prod` | 88px centered date column + divider, min-height 88, Find Tickets action | Schedule pages, results lists, calendar feeds on desktop |
| Production — Narrow | `.vsli.vsli--prod.vsli--prod--narrow` | min-height 80, gap 8, **no Find Tickets** | Same lists at mobile widths (apply ≤ 480px) |
| Ticket Listing | `.vsli.vsli--tl` | zone rail + venue image + listing badges + price column; no button | Seat-picker / listing-results rows — always this variant, never a Card |

State modifiers (§5): `.vsli--loading` · `.vsli--selected` · `.vsli--error` · `[aria-disabled="true"]`. Demo-only static state classes on the contact sheet: `.is-hover` / `.is-pressed` / `.is-focus`.

**Choosing a variant:** entity drives the pick (venue/production in a dense transient list → Small; performer feature rail → Popular Performer; event in a chronological list → Production; ticket option → Ticket Listing). Wide vs Narrow is a breakpoint decision, not a content decision — same data, the Narrow layout drops the adjacent button and the whole row becomes the single tap target.

### 4.1 Layout in lists

| Context | List item | Vertical gap | Density |
|---|---|---|---|
| Search suggestions / recents (in modal) | Small | `--vs-space-2xs` (2) | Tight |
| Standard event list / schedule | Production | `--vs-space-sm` (8) | Default |
| Popular Right Now feed | Popular Performer | `--vs-space-sm` (8) | Default |
| Seat-picker results | Ticket Listing | `--vs-space-sm` (8) | Default |
| Dense scrolling table | Production | `--vs-space-2xs` (2) | Tight — use only when necessary |

## 5. States

Common pattern — mirrors Cards, with row-density tuning. Web is light-only (Vince, July 7 2026); dark theming is an APP concern.

| State | Row bg | Image / avatar | Text | Border | Ring | Cursor |
|---|---|---|---|---|---|---|
| Enabled | `--vs-color-surface` (white) | 100% | full ink | 1px `--vs-color-outline-variant` (Production · Ticket Listing · Popular Performer); none on Small | — | `pointer` |
| Hover | `--vs-color-surface-container-low` | 100% | full ink | same as Enabled | — | `pointer` |
| Pressed | `--vs-color-surface-dim` (Gray 50) | 97% opacity | full ink | same as Enabled | — | `pointer` |
| Focus | white (Enabled bg) | 100% | full ink | same as Enabled | 2px `--vs-color-primary` (Cobalt), drawn INSIDE (`outline-offset: -2px`), matches row radius | — |
| Loading | `--vs-color-surface` under skeleton bars | swapped for skeleton block | hidden under bars | 2px `--vs-color-outline-variant` (lifted from 1→2 to read as "frame") | — | `default` |
| **Disabled** | `--vs-color-surface` | 60% opacity | `--vs-color-disabled-content` | 1px `--vs-color-disabled-border` | — | `not-allowed` |
| **Selected** (multi-select) | `--vs-color-primary-container` | 100% | full ink | 2px `--vs-color-primary` (Cobalt) | — | `pointer` |
| **Error** (Ticket Listing only — claimed mid-render, image fail) | `--vs-color-error-container` | 60% opacity OR placeholder icon if image-fail | `--vs-color-on-error-container` | 1px `--vs-color-error` | — | `default` |

> **Stroke alignment: INSIDE.** The focus ring uses `outline-offset: -2px` so the 2px Cobalt ring draws inside the row's outer edge — the focused row keeps the same visual footprint as the resting row (mirrors Figma "Inside" stroke alignment; pairs with the global `box-sizing: border-box` reset). This is the deliberate divergence from Cards (which draws its ring 2px out): lists are dense and stacked — an outset ring would visually merge with adjacent rows and read as a top/bottom border rather than a focus indicator.

> **Disabled state usage.** Production rows for sold-out events still appear in calendars and search results — they need to render but signal unavailability. Use `aria-disabled="true"` (not `disabled`, which removes from tab order entirely; users may still want to focus to read details). Pair with a "Sold Out" Badge (Family 4 — Production Listing, Scarcity Magenta) inside the row.

> **Selected state usage.** Reserved for multi-select contexts: "Compare these performers" rails, bulk-edit account history, multi-add-to-wishlist flows. The Selected ring + tint communicates *commitment* (the row is part of the user's current selection set), distinct from Hover (transient), Pressed (active), and Focus (keyboard).

> **Error state usage (Ticket Listing).** When a listing is claimed by another buyer mid-render (the seller marked it sold while the user was browsing), the row needs to render with an inert error treatment until the page refreshes. Pair with a Toast (`messaging.md` PART B) saying "This listing was just sold — try another."

### 5.1 Loading / skeleton

For each list-item type, the skeleton replaces image / avatar with a same-shape neutral fill, and replaces text rows with bars. Fill: `--vs-color-surface-container` (`#EFEFF6`). Bars use `border-radius: 4px`. Frame border lifts to 2px to read as a "skeleton frame" (not on Small — Small has no border at rest).

| List item | Skeleton bars |
|---|---|
| Small (Production) | name 60% × 12, date 40% × 10, venue 30% × 10 (`H × radius 4`) |
| Small (Venue) | name 60% × 12, sub 35% × 10 |
| Popular Performer | badges row 30% × 14, name 50% × 14, meta 40% × 12 |
| Production | date col bars (3-stack 24×8, 60×12, 40×10), name 50% × 14, venue 60% × 12 |
| Ticket Listing | title 55% × 14, attrs 70% × 12, price-col 80×12 + 60×14 |

Shimmer: 1600ms ease-in-out — same as Cards (the documented motion exception; see `motion-tokens.md`). Paused under `prefers-reduced-motion`.

## 6. Rules — do / don't

- **Find Tickets is adjacent, not nested.** In production markup the button is a **sibling of the row link** inside the row container — HTML disallows interactive elements inside `<a>`, and screen readers handle nested controls inconsistently. Visual placement is preserved by making the row container the layout parent that holds the row link and the button as siblings; the hover/pressed tint applies to `.vsli` (the parent), so the whole row still feels like one unit. Tab order: row link → button; they navigate to **different targets** (row → performer/event page; button → seat selection).
- **The action is the canonical button, never hand-rolled.** Find Tickets = sm Secondary from `components-buttons.md` (`.vs-btn.vs-btn--secondary.vs-btn--sm`) — inherit its states/styling; never restate them here.
- **Badges are the canonical classes, unscoped.** Reuse `vsbadge--contained-secondary` / `vsbadge--contained-status` / `vsbadge--listing-price` / `vsbadge--deal-{tier}` exactly as `components-badges.md` defines them. **No row-scoped overrides** — an earlier `.vsli .vsbadge { padding: 3px 8px; border-radius: 9999px; }` out-specificity'd the canonical rules and broke the Fantastic deal badge (2px-radius gradient rect rendered as a pill); see Decisions log 2026-04-27.
- **Deal Score is composed, never redefined.** Score→tier ranges are SHARED logic — consult `shared/deal-score.md` (never invent or approximate a tier); badge chrome is `components-badges.md` Family 2.
- **Zone rail = map colors only.** The Ticket Listing rail color comes from the `--vs-map-*` palette (`map-colors.md`) via `--vsli-tl-zone` — never a UI color token, never hardcoded.
- **Spacing between rows belongs to the list**, not the row (§4.1 gaps).
- **Time format:** thin space (`U+2009` / `&thinsp;`) between numeric time and AM/PM — system-wide rule, `typography.md` Time Format.
- **DOW caps come from the token set** (`--t-detail-caps-*`), never ad-hoc `letter-spacing`/`text-transform`.
- **Don't hide rows on empty data** — render the structure with empty-state copy (§7); only hide rows when the entire list is empty (the parent surface then shows its own empty state).
- **When NOT to use this:** discovery/browse surfaces where imagery does equal work to the title → Card (`components-cards.md`; don't mix Cards and List Items in one scrolling region). Text-only suggestion rows inside the search/geolocation dropdown → Search List Item (`components-search-list-item.md`).
- **Platform boundary:** this spec is web-only; the app equivalent is `components-list-items.md` `(app package)`.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Avatar (`.vsli__avatar`, Small) | Production/venue photo, 56 round | Entity data. Performer/production imagery resolves through `shared/performer-images.md` (catalog-first; varied sets on dense layouts) — never a hardcoded URL. `alt=""` — the name is the label. | `object-fit: cover` | Skeleton while loading (§5.1) |
| Logo (`.vsli--perf__logo`, Performer) | Team/artist image, 88×72 (Wide) / 80×80 (Narrow) | Performer imagery via `shared/performer-images.md`. `alt=""`. | `object-fit: cover` | Skeleton while loading |
| Venue/section image (`.vsli--tl__img`, Ticket Listing) | Seat-view photo for the listing's section, 88×72 | Listing data (seat-view asset). `alt=""` — the section title is the label. | `object-fit: cover` | Image fail → placeholder well: `--vs-color-surface-container` bg + 24×24 `iconImageFallback` at `--vs-color-on-surface-3`; row stays tappable |
| Name / Venue name / Section title | One entity per row | Entity/event/listing data | 1-line, ellipsis | No visible name (rare) → `aria-label` on the link |
| Date + time (Small `.vsli__dt`) | `Mon Sep 18` at `7:30 PM` | Event data; date magenta, "at" separator | single line, wraps at extreme narrow | No scheduled date → `"Date TBA"` in `--vs-color-on-surface-3`, regular weight, no magenta |
| Date column (`.vsli--prod__date`) | `SAT` · `Nov 19` · `1:00 PM` stacked | Event data | fixed 88 column | Date unconfirmed → `"TBA"` centered, no DOW, no time; row stays tappable |
| Badge row (Performer / Production) | Scarcity + value badges | Page data via canonical badge families (`components-badges.md`); inline-flex, `gap: 8px`; wraps to a second line on extreme narrow | wrap | Omit badges entirely when no signal |
| Meta (`.vsli--perf__meta`) | `12 Upcoming Events` | Count + noun — always the exact count | single line | 0 events → `"No upcoming events"` in `--vs-color-on-surface-3` replaces the badge stack; Find Tickets hidden |
| Venue line (`.vsli--prod__venue`) | `Venue Name · City, ST` | Event data; middle dot separator with 4px L/R | 1-line, ellipsis | — |
| Attribute row (`.vsli--tl__attrs`) | `Row 1 · 2-24 tickets` | Listing data; middle dot, 4px L/R | 1-line, wraps | — |
| Inline icons (`.vsli--tl__icon`) | `iconSuperSeller.svg` (Teal `#13BDC3`, baked into the asset) · `iconInstantTicket.svg` (Green `#4AC76D`, baked in) | Listing flags; from `assets/icons/`, 16×16, inline **only** — never standalone; 4px gap after the attribute text; baseline-aligned | fixed 16×16 box | Omit when the flag is absent |
| Deal Score badge | `vsbadge--deal-{tier}` + `vsbadge__score`/`vsbadge__label` | Score → tier via `shared/deal-score.md` (canonical — never invent ranges); styling via `components-badges.md` Family 2 | — | Score < 7.0 → **no badge rendered** |
| Lowest Price badge | `vsbadge--listing-price` | Listing flag; canonical badge (`components-badges.md`) | — | Omit when not the lowest price |
| Price (`.vsli--tl__price`) | e.g. `$4,290` + ` ea` suffix | Listing data. **No currency prefix** (no "USD"/"US "/"CA ") — US pricing renders bare; the `$` glyph is the currency indicator. Right-aligned. | `white-space: nowrap` | — |
| Fees line (`.vsli--tl__fees`) | `Fees Incl. $5,525`, strikethrough | Listing data — strikethrough indicates "fees would have shown here under all-in pricing" | nowrap | — |
| Zone rail color (`--vsli-tl-zone`) | Seat's zone color | Interactive-map zone → `--vs-map-*` value, set per row (e.g. `style="--vsli-tl-zone: var(--vs-map-vip-primary);"`) | — | Fallback `--vs-map-tier3-secondary` |

**What never varies:** the anatomy (§2), state treatments (§5), token bindings (§3), and badge/button construction — those are structure, not data.

### Empty / no-data states (per variant)

List Items mirror Cards' empty-state philosophy: **render the row structure, don't render an empty row or hide it silently.**

| Variant | Scenario | Treatment |
|---|---|---|
| **Small (Production)** | Production has no scheduled date | Render date column as `"Date TBA"` in `--vs-color-on-surface-3` with regular weight (no magenta accent). Body text + venue render normally. |
| **Small (Venue)** | Venue has no upcoming events | Render meta line as `"No upcoming events"` in `--vs-color-on-surface-3`. Row remains tappable (links to venue detail page). |
| **Popular Performer** | Performer has 0 events | Replace badge stack with a single `"No upcoming events"` text in `--vs-color-on-surface-3`. Find Tickets button hidden. Row de-emphasizes visually but stays in the list. |
| **Production** | Date hasn't been confirmed | Date column shows `"TBA"` centered, no day-of-week, no time. The row is still tappable. |
| **Production** | All listings sold out | Render the row at Disabled state (60% opacity, disabled-content text, `not-allowed` cursor) + add a "Sold Out" Magenta scarcity badge inline. Row is `aria-disabled="true"` but remains focusable for screen-reader context. |
| **Ticket Listing** | Listing claimed mid-render | Render at Error state (§5). Pair with Toast. |
| **Ticket Listing** | Image fail (venue/section image 404) | Render the image well as a placeholder (`--vs-color-surface-container` bg + 24×24 `iconImageFallback` icon at `--vs-color-on-surface-3`). Row remains tappable; the listing data is still valid even if the image isn't. |

> **Skeleton vs empty state.** Skeleton (loading) vs empty (loaded but no data) are different. Skeleton uses shimmering bars; empty uses real text in `--vs-color-on-surface-3`. Don't confuse them.

## 8. Copy & voice

Row slots render **factual entity/event/listing data** — glanceable metadata, not persuasion. Urgency and marketing language live in the badge families (`components-badges.md`) and urgency banners, never in the row's own slots. Generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know) — for list rows that means **In-the-Know: precise, factual, zero hype**.

- **Find Tickets** — Title Case (button label rule, `components-buttons.md`).
- **Dates:** abbreviated forms as shipped — `Mon Sep 18` (Small), `Nov 19` (date column). Day-of-week renders through the detail caps variant (`SAT`) — the caps come from `--t-detail-caps-tt`, never hand-typed uppercase.
- **Time:** `7:30 PM` / `1:00 PM` with thin space (`&thinsp;`, U+2009) before AM/PM — system-wide rule (`typography.md` Time Format).
- **Small-list date/time separator is a lowercase `at`** — canonical for Small (replaces the `·` used in Cards because rows have more horizontal room and "at" reads more conversationally inline).
- **Meta count:** `12 Upcoming Events` — exact count + capitalized noun phrase. Always exact, never rounded.
- **Venue line:** `Venue Name · City, ST` — middle dot separator with 4px L/R.
- **Pricing:** bare US format (`$4,290`), `ea` suffix lowercase; fees line is the exact pattern `Fees Incl. $X,XXX` (strikethrough).
- **Fallback strings (exact copy):** `"Date TBA"` · `"No upcoming events"` · `"TBA"` (§7).
- **Badge copy comes from the badge families** (`Deals Available`, scarcity counts, `Sold Out`), and Deal Score tier labels (`Fantastic` … `Very Good`) come from `shared/deal-score.md` — never composed ad hoc in a row.

## 9. Reference markup & CSS

Production selectors are shown (`:hover` / `:active` / `:focus-visible`); the contact sheet demos states statically via `.is-hover` / `.is-pressed` / `.is-focus`.

### 9.1 Shared base + states

```css
/* Base row — Small is the bare .vsli; other variants layer a modifier on top */
.vsli {
  display: flex;
  align-items: center;
  gap: var(--vs-space-md);                   /* 12 — image → text */
  padding: var(--vs-space-md);               /* 12 — vertical breathing room around avatar */
  background: var(--vs-color-surface);
  border-radius: var(--vs-radius-sm);        /* 8 — tint + ring corner */
  text-decoration: none;
  color: var(--vs-color-on-surface);
  cursor: pointer;
  box-sizing: border-box;
  width: 100%;
  transition: background-color var(--vs-duration-fast) var(--vs-ease-standard);
}

/* States — whole-row tint */
.vsli:hover  { background: var(--vs-color-surface-container-low); }
.vsli:active { background: var(--vs-color-surface-dim); }
.vsli:active .vsli__avatar,
.vsli:active .vsli--perf__logo,
.vsli:active .vsli--tl__img { opacity: 0.97; }
/* Stroke alignment: INSIDE — outline-offset: -2px pulls the 2px focus ring inward by its
   full width so it draws INSIDE the row's outer edge; the focused row keeps the same
   visual footprint as the resting row. Mirrors Figma "Inside" stroke alignment.
   Pairs with the global box-sizing: border-box reset. */
.vsli:focus-visible { outline: 2px solid var(--vs-color-primary); outline-offset: -2px; }

/* Disabled · Selected · Error (v1.2) — full treatments in §5 */
.vsli[aria-disabled="true"] { cursor: not-allowed; }
.vsli[aria-disabled="true"] .vsli__name { color: var(--vs-color-disabled-content); }
.vsli[aria-disabled="true"] .vsli__avatar,
.vsli[aria-disabled="true"] .vsli--perf__logo,
.vsli[aria-disabled="true"] .vsli--tl__img { opacity: 0.6; }
.vsli--selected { background: var(--vs-color-primary-container); outline: 2px solid var(--vs-color-primary); outline-offset: -2px; }
.vsli--error    { border: 1px solid var(--vs-color-error); }   /* + bg/ink per §5 Error row */

/* Loading — skeleton bars + lifted 2px frame on bordered variants (§5.1) */
.vsli--loading { cursor: default; }
.vsli--loading .vsli__avatar,
.vsli--loading .vsli--perf__logo,
.vsli--loading .vsli--tl__img,
.vsli--loading .vsli--prod__date,
.vsli--loading .vsli--prod__body { background: var(--vs-color-surface-container); }
.vsli--loading .sk-bar { height: 12px; background: var(--vs-color-surface-container); border-radius: 4px; }
.vsli--loading.vsli--perf,
.vsli--loading.vsli--prod,
.vsli--loading.vsli--tl { border-width: 2px; }
/* Shimmer overlay reuses the Cards recipe (canonical 1600ms `vs-card-shimmer` keyframes —
   see components-cards.md §5.1); paused under prefers-reduced-motion. */
```

### 9.2 Small

```css
.vsli__avatar {
  width: 56px; height: 56px;
  border-radius: 9999px;
  flex: 0 0 56px;
  object-fit: cover;
  display: block;
}
.vsli__text { display: flex; flex-direction: column; gap: var(--vs-space-2xs); /* 2 */ min-width: 0; flex: 1 1 auto; }
.vsli__name {
  font-family: var(--t-family);
  font-size: var(--t-body-size); font-weight: var(--t-body-w-bold);
  letter-spacing: var(--t-body-ls-bold); line-height: var(--t-body-lh);
  color: var(--vs-color-on-surface);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
/* Production date+time row — "at" separator */
.vsli__dt {
  font-family: var(--t-family);
  font-size: var(--t-detail-size); line-height: var(--t-detail-lh);
  display: inline-flex; align-items: baseline; gap: 4px; flex-wrap: wrap;
  color: var(--vs-color-on-surface);
}
.vsli__dt .dt-date { color: var(--vs-color-secondary); font-weight: var(--t-detail-w-med); letter-spacing: var(--t-detail-ls-med); }
.vsli__dt .dt-at   { font-weight: var(--t-detail-w-med); letter-spacing: var(--t-detail-ls-med); }
.vsli__dt .dt-time { font-weight: var(--t-detail-w);     letter-spacing: var(--t-detail-ls); }
.vsli__sub {
  font-family: var(--t-family);
  font-size: var(--t-detail-size); font-weight: var(--t-detail-w);
  letter-spacing: var(--t-detail-ls); line-height: var(--t-detail-lh);
  color: var(--vs-color-on-surface-2);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
```

```html
<!-- Production variant (3-line) -->
<a class="vsli" href="/event/…">
  <img class="vsli__avatar" src="…" alt="">
  <div class="vsli__text">
    <div class="vsli__name">Production Name</div>
    <div class="vsli__dt">
      <span class="dt-date">Mon Sep 18</span>
      <span class="dt-at">at</span>
      <span class="dt-time">7:30&thinsp;PM</span>  <!-- thin space U+2009 between time and AM/PM -->
    </div>
    <div class="vsli__sub">Venue Name</div>
  </div>
</a>

<!-- Venue variant (2-line) -->
<a class="vsli" href="/venue/…">
  <img class="vsli__avatar" src="…" alt="">
  <div class="vsli__text">
    <div class="vsli__name">Venue Name</div>
    <div class="vsli__sub">City, State</div>
  </div>
</a>

<!-- Loading -->
<div class="vsli vsli--loading" aria-busy="true" aria-label="Loading">
  <div class="vsli__avatar sk-shimmer"></div>
  <div class="vsli__text">
    <div class="sk-bar sk-shimmer" style="width: 55%;"></div>
    <div class="sk-bar sk-shimmer" style="width: 38%; height: 10px;"></div>
    <div class="sk-bar sk-shimmer" style="width: 28%; height: 10px;"></div>
  </div>
</div>
```

### 9.3 Popular Performer

```css
.vsli--perf {
  display: grid;
  grid-template-columns: auto 1fr auto;     /* logo · text col · action */
  gap: var(--vs-space-md);
  padding: var(--vs-space-md) var(--vs-space-lg);
  height: 108px;
  border: 1px solid var(--vs-color-outline-variant);
  border-radius: var(--vs-radius-sm);
}
.vsli--perf__logo { width: 88px; height: 72px; border-radius: var(--vs-radius-2xs); /* 2 */ object-fit: cover; }
.vsli--perf__col  { display: flex; flex-direction: column; gap: var(--vs-space-2xs); justify-content: center; min-width: 0; }
.vsli--perf__badges { display: inline-flex; gap: var(--vs-space-sm); flex-wrap: wrap; }
.vsli--perf__name {
  font-family: var(--t-family);
  font-size: var(--t-body-size); font-weight: var(--t-body-w-bold);
  letter-spacing: var(--t-body-ls-bold); line-height: var(--t-body-lh);
  color: var(--vs-color-on-surface);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.vsli--perf__meta {
  font-family: var(--t-family);
  font-size: var(--t-detail-size); font-weight: var(--t-detail-w);
  letter-spacing: var(--t-detail-ls); line-height: var(--t-detail-lh);
  color: var(--vs-color-on-surface-2);
}
.vsli--perf__action { /* uses .vs-btn.vs-btn--secondary.vs-btn--sm — see components-buttons.md */ }

/* Narrow — apply at mobile widths (≤ 480px), via class swap or media query */
.vsli--perf--narrow {
  grid-template-columns: auto 1fr;          /* action column dropped */
  gap: var(--vs-space-sm);
}
.vsli--perf--narrow .vsli--perf__logo  { width: 80px; height: 80px; }
.vsli--perf--narrow .vsli--perf__action { display: none; }
```

```html
<!--
  ADJACENT-NOT-NESTED (production pattern). The row link and the Find Tickets button are
  SIBLINGS inside the row container. Visually they read as a single unit; structurally they
  are TWO focusable interactive regions. Tab order: row link → button. Click on the row
  navigates to the performer page; click on the button navigates to seat selection
  (different target). HTML disallows interactive elements inside <a>, and screen readers
  handle nested controls inconsistently. The surface-dim hover/pressed tint applies to
  .vsli (the parent), so the whole row still feels like one unit.
-->
<div class="vsli vsli--perf">
  <a class="vsli__link vsli--perf__link" href="/performer/chicago-bears" aria-label="Chicago Bears, 12 upcoming events">
    <img class="vsli--perf__logo" src="…" alt="">
    <div class="vsli--perf__col">
      <div class="vsli--perf__badges" aria-hidden="true">
        <span class="vsbadge vsbadge--contained-secondary">🔥 3% of tickets left</span>
        <span class="vsbadge vsbadge--contained-status">💰 Deals Available</span>
      </div>
      <div class="vsli--perf__name">Chicago Bears</div>
      <div class="vsli--perf__meta">12 Upcoming Events</div>
    </div>
  </a>
  <a class="vs-btn vs-btn--secondary vs-btn--sm vsli--perf__action" href="/performer/chicago-bears/tickets">Find Tickets</a>
</div>
```

> **Narrow variant:** add `vsli--perf--narrow` and drop the `<a class="vs-btn …">` sibling — the row link alone is the tap target.
>
> **Adjacent-markup wiring note.** The per-variant grid columns above are written against the demo's flat structure (logo · text · action as direct grid children); in production adjacent markup the row link wraps the first two columns. `.vsli__link { display: contents; }` keeps the shipped grid intact with zero visual change (style focus on the container via `.vsli:focus-within` in that case). The source spec does not name this glue rule — flagged for review, do not treat the glue as locked.

### 9.4 Production

```css
.vsli--prod {
  display: grid;
  grid-template-columns: 88px 1fr auto;      /* date col · body · action */
  align-items: center;
  gap: var(--vs-space-md);
  /* Asymmetric padding: 12 top/bottom · 16 left · 24 right.
     Right gutter is heavier so the Find Tickets button has breathing room. */
  padding: var(--vs-space-md) var(--vs-space-xl) var(--vs-space-md) var(--vs-space-lg);
  min-height: 88px;                          /* min, not fixed — row grows to honor 12/12 padding when content stack is tall (badge + name + venue) */
  border: 1px solid var(--vs-color-outline-variant);
  border-radius: var(--vs-radius-xs);
}
.vsli--prod__date {
  display: flex; flex-direction: column;
  align-items: center;                       /* centered DOW · Date · Time */
  text-align: center;
  gap: 2px;                                  /* --vs-space-2xs equivalent stack gap */
  align-self: stretch;                       /* full row height so the divider runs floor-to-ceiling */
  justify-content: center;
  border-right: 1px solid var(--vs-color-outline-variant);   /* vertical | divider */
}
/* DOW uses the canonical detail all-caps variant — see typography.md "All-caps variant" */
.vsli--prod__date .d-dow {
  font-family: var(--t-family);
  font-size: var(--t-detail-size); font-weight: var(--t-detail-w-med);
  letter-spacing: var(--t-detail-caps-ls);
  line-height: var(--t-detail-caps-lh);
  text-transform: var(--t-detail-caps-tt);
  color: var(--vs-color-on-surface-2);
}
.vsli--prod__date .d-date {
  font-family: var(--t-family);
  font-size: var(--t-body-size); font-weight: var(--t-body-w-bold);
  letter-spacing: var(--t-body-ls-bold); line-height: var(--t-body-lh);
  color: var(--vs-color-secondary);
}
.vsli--prod__date .d-time {
  font-family: var(--t-family);
  font-size: var(--t-detail-size); font-weight: var(--t-detail-w-med);
  letter-spacing: var(--t-detail-ls-med); line-height: 1;
  color: var(--vs-color-on-surface);
}
.vsli--prod__body { display: flex; flex-direction: column; gap: var(--vs-space-2xs); justify-content: center; min-width: 0; }
.vsli--prod__name {
  font-family: var(--t-family);
  font-size: var(--t-body-size); font-weight: var(--t-body-w-bold);
  letter-spacing: var(--t-body-ls-bold); line-height: var(--t-body-lh);
  color: var(--vs-color-on-surface);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.vsli--prod__venue {
  font-family: var(--t-family);
  font-size: var(--t-detail-size); font-weight: var(--t-detail-w);
  letter-spacing: var(--t-detail-ls); line-height: var(--t-detail-lh);
  color: var(--vs-color-on-surface-2);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}

/* Narrow — apply at mobile widths (≤ 480px) */
.vsli--prod--narrow {
  grid-template-columns: 88px 1fr;
  min-height: 80px;
  gap: var(--vs-space-sm);
}
.vsli--prod--narrow .vsli--prod__action { display: none; }
```

```html
<!-- Wide variant: adjacent-not-nested (see §9.3 note). Narrow variant: add vsli--prod--narrow, drop the trailing button sibling. -->
<div class="vsli vsli--prod">
  <a class="vsli__link vsli--prod__link" href="/event/kevin-hart-nov-19" aria-label="Kevin Hart, Saturday November 19, 1:00 PM, United Center Chicago IL">
    <div class="vsli--prod__date">
      <span class="d-dow">SAT</span>
      <span class="d-date">Nov 19</span>
      <span class="d-time">1:00&thinsp;PM</span>  <!-- thin space U+2009 between time and AM/PM -->
    </div>
    <div class="vsli--prod__body">
      <div aria-hidden="true">
        <span class="vsbadge vsbadge--contained-status">💰 Deals Available</span>
      </div>
      <div class="vsli--prod__name">Kevin Hart</div>
      <div class="vsli--prod__venue">United Center · Chicago, IL</div>
    </div>
  </a>
  <a class="vs-btn vs-btn--secondary vs-btn--sm vsli--prod__action" href="/event/kevin-hart-nov-19/tickets">Find Tickets</a>
</div>
```

### 9.5 Ticket Listing

```css
.vsli--tl {
  position: relative;
  display: grid;
  grid-template-columns: 88px 1fr auto;      /* image · body · price col */
  align-items: center;
  gap: var(--vs-space-sm);
  /* Asymmetric padding: 12 top/bottom · 16 left · 24 right.
     Left padding is bumped by 8px to make room for the always-present zone rail. */
  padding: var(--vs-space-md) var(--vs-space-xl) var(--vs-space-md) calc(var(--vs-space-lg) + 8px);
  min-height: 93px;                          /* min, not fixed — grows to honor 12/12 vertical padding for taller stacks */
  border: 1px solid var(--vs-color-outline-variant);
  border-radius: var(--vs-radius-xs);
  overflow: hidden;                          /* clips the rail to the row's rounded corners */
}
/* Seating-zone color rail — ALWAYS PRESENT on every ticket listing.
   Color is the seat's zone color from the interactive map (--vs-map-*).
   Default falls back to Tier 3 mid; production code sets `--vsli-tl-zone`
   per row inline (e.g. `style="--vsli-tl-zone: var(--vs-map-vip-primary);"`). */
.vsli--tl::before {
  content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: 8px;
  background: var(--vsli-tl-zone, var(--vs-map-tier3-secondary));
}

.vsli--tl__img  { width: 88px; height: 72px; border-radius: var(--vs-radius-2xs); /* 2 */ object-fit: cover; display: block; }
.vsli--tl__body { display: flex; flex-direction: column; gap: var(--vs-space-2xs); min-width: 0; }
.vsli--tl__title {
  font-family: var(--t-family);
  font-size: var(--t-body-size); font-weight: var(--t-body-w-bold);
  letter-spacing: var(--t-body-ls-bold); line-height: var(--t-body-lh);
  color: var(--vs-color-on-surface);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.vsli--tl__attrs {
  font-family: var(--t-family);
  font-size: var(--t-detail-size); font-weight: var(--t-detail-w);
  letter-spacing: var(--t-detail-ls); line-height: var(--t-detail-lh);
  color: var(--vs-color-on-surface-2);
  display: inline-flex; align-items: center; gap: 4px; flex-wrap: wrap;
}
.vsli--tl__icon { width: 16px; height: 16px; flex: 0 0 16px; display: inline-block; vertical-align: middle; }
.vsli--tl__price-col { display: flex; flex-direction: column; align-items: flex-end; gap: var(--vs-space-2xs); white-space: nowrap; }
.vsli--tl__fees {
  font-family: var(--t-family);
  font-size: var(--t-detail-size); font-weight: var(--t-detail-w);
  letter-spacing: var(--t-detail-ls); line-height: var(--t-detail-lh);
  color: var(--vs-color-on-surface-3);
  text-decoration: line-through;
}
.vsli--tl__price {
  font-family: var(--t-family);
  font-size: var(--t-body-size); font-weight: var(--t-body-w-bold);
  letter-spacing: var(--t-body-ls-bold); line-height: var(--t-body-lh);
  color: var(--vs-color-on-surface);
}
.vsli--tl__price .ea {
  font-size: var(--t-detail-size); font-weight: var(--t-detail-w);
  letter-spacing: var(--t-detail-ls); color: var(--vs-color-on-surface-2);
  margin-left: 2px;
}

/* Inline badges reuse the canonical badge classes exactly as components-badges.md
   defines them (.vsbadge, .vsbadge--listing-price, .vsbadge--deal-*).
   NO row-scoped overrides — see §6 and Decisions log 2026-04-27. */
```

```html
<!-- Whole row is the single link — no adjacent button on Ticket Listing. -->
<a class="vsli vsli--tl" style="--vsli-tl-zone: var(--vs-map-tier1-primary);" href="/listing/…">
  <img class="vsli--tl__img" src="…" alt="">
  <div class="vsli--tl__body">
    <div class="vsli--tl__title">Upper Reserved 312</div>
    <div class="vsli--tl__attrs">
      Row 1 · 2-24 tickets
      <img class="vsli--tl__icon" src="assets/icons/iconSuperSeller.svg" alt="Super Seller">
      <img class="vsli--tl__icon" src="assets/icons/iconInstantTicket.svg" alt="Instant Ticket">
    </div>
    <span class="vsbadge vsbadge--listing-price">Lowest Price <span>in Section</span></span>
    <span class="vsbadge vsbadge--deal vsbadge--deal-excellent">
      <span class="vsbadge__score">9.0</span>
      <span class="vsbadge__label">Excellent</span>
    </span>
  </div>
  <div class="vsli--tl__price-col">
    <span class="vsli--tl__fees">Fees Incl. $5,525</span>
    <span class="vsli--tl__price">$4,290<span class="ea"> ea</span></span>
  </div>
</a>
```

> **Inline indicator icons.** `iconSuperSeller` and `iconInstantTicket` come from `assets/icons/` and are used **inline only** — never as standalone elements. Reserve a 16×16 box; align to the text baseline of the attribute row. They carry semantic meaning the row does not redundantly state, so they get **descriptive `alt` text** (not `alt=""`).

## 10. Accessibility

- **Whole row is one focusable interactive region.** No nested focusables — the Find Tickets button is **adjacent**, not nested, in production markup (§6, §9.3). Visually it sits inside the row container; structurally it's a sibling of the row link.
- `alt=""` on decorative images (avatar, logo, venue photo). The Section/Performer/Production name is the accessible label — when there is no visible name, supply `aria-label` on the link.
- `iconInstantTicket` and `iconSuperSeller` carry meaning the text row does not state — they get descriptive `alt` text (`Super Seller`, `Instant Ticket`).
- Focus ring: 2px `--vs-color-primary` (Cobalt), drawn INSIDE via `outline-offset: -2px` — the ring hugs the row edge so it doesn't visually merge with adjacent rows in dense lists, and the focused row's footprint never grows.
- Disabled rows use `aria-disabled="true"` (stay focusable for screen-reader context); Loading rows use `aria-busy="true"` + `aria-label="Loading"`.
- `prefers-reduced-motion` pauses skeleton shimmer.
- **Touch target:** row min-height ≥ 56 (Small Venue) / ≥ 64 (Small Production) / ≥ 80 (all others) — clears Apple's 44pt and WCAG's 24×24 minimum easily. The `Find Tickets` button is `sm` (32 tall) — needs a `::before` hit-area expansion for touch parity. See `components-buttons.md` Sizing notes.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (entities, dates, prices, badge presence, zone-rail color via `--vsli-tl-zone`), and variant selection from §4.
> **You may NOT change:** class names, DOM structure (including adjacent-not-nested), token bindings, states, dimensions, or copy-case rules — unless the task input directly specifies the change.
> **Deal Score:** tier ranges come from `shared/deal-score.md` — never invented, approximated, or restated.
> **Icons:** registry SVGs from `assets/icons/` only, as-is — never hand-authored, truncated, or recolored glyphs.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Superseded values (footnote — never build from this section)

- **Focus ring "0px offset"** (April 2026 first reading, formerly stated in the shared table, states table, Small states, and Accessibility) — superseded 2026-04-27 by the **stroke-alignment INSIDE** decision: `outline-offset: -2px` (not `0`). The shipped contact-sheet CSS draws the ring at `-2px`.
- **Image → text gap "8px (Narrow + Small)"** (former shared-table claim) — Small ships the base row gap `--vs-space-md` (12), confirmed by the Small dimensions table and the shipped sheet; 8px applies to **Narrow** variants only.
- **Production Narrow fixed `height: 80px`** (former reference-CSS media query) — superseded by the 2026-04-27 `min-height` decision (rows grow to honor 12/12 vertical padding); shipped sheet uses `min-height: 80px`.
- **Popular Performer taxonomy "88×72 image (88×72 narrow → 88×72 wide)"** — Narrow logo is **80×80** per the dimensions table and the shipped demo.
- **"`--vs-radius-2xs` — new token to confirm"** (former Popular Performer image-radius note) — the token was locked as canonical 2026-04-27 (see Decisions log); no confirmation pending.

## Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-04-27 | Single component file `components-list-items.md` covering Small / Popular Performer / Production / Ticket Listing | Vince review: shared row anatomy + state model warrants one file; Ticket Listing's distinct chrome is captured as a sub-section, not a separate component |
| 2026-04-27 | **Focus ring + Find Tickets button = Cobalt** (overrides magenta seen in the source exports) | April 2026 rebrand: `--vs-color-primary` is Cobalt 450; Cards already use Cobalt focus. The source exports predate the rebrand and were corrected. |
| 2026-04-27 | Find Tickets = **sm Secondary** from `components-buttons.md` (32 tall, 4px radius, Cobalt outline) | Reuse-first rule. Source drew 30×96 — 32 height snaps cleanly to the 8px grid + canonical sm button. |
| 2026-04-27 | Type tokens lifted directly from `components-cards.md` (Production · Performer mappings) | List items are the horizontal counterpart to Cards — same entities, same type roles. No new scale steps. |
| 2026-04-27 | Date-column accent: `var(--vs-color-secondary)` magenta on date span only | Mirrors Production Card "magenta-on-date-only" rule — date carries event-time urgency; day-of-week and time stay neutral. |
| 2026-04-27 | Focus ring hugs the row edge (Cards uses a 2px outset) | Lists are dense — an outset ring visually merges with adjacent rows. The inside ring reads cleanly stacked. *(Initially specified as 0px offset; refined to INSIDE / −2px below.)* |
| 2026-04-27 | Hover `--vs-color-surface-container-low`, Pressed `--vs-color-surface-dim` (Gray 50) | Mirrors Cards state model. |
| 2026-04-27 | Loading frame border lifts to 2px (1px at rest) | Reads as "skeleton frame" so the loading state doesn't disappear at a glance. Matches the source Production treatment. |
| 2026-04-27 | Small uses no row border at rest | Avatar + text are the visual frame; a 1px border would crowd dense suggestion lists. |
| 2026-04-27 | Production row radius = `--vs-radius-xs` (4) | Matches source; reads as "utility list" vs Performer/Small softer 8. |
| 2026-04-27 | Find Tickets button is **adjacent, not nested**, to the row link | Accessibility: avoids nested focusable. Visual placement preserved via grid layout. |
| 2026-04-27 | Inline icons (`iconSuperSeller`, `iconInstantTicket`) live in `assets/icons/` | Working-state icon home; pattern promoted to the system icon registry. |
| 2026-04-27 | **`--vs-radius-2xs` (2px) locked as canonical** | Vince approved 2px as a system token for inline image rounding. Removed "pending" status. |
| 2026-04-27 | **Rail reframed: always-present seating-zone color (not a "deal-zone" indicator)** | Vince clarified the 8px left rail is **always present** on every Ticket Listing row, and its color is the seat's zone color from the interactive map. Removed the `[data-deal]` conditional; rail is now part of the base component. Color is data-driven via the row-level CSS custom property `--vsli-tl-zone` (falls back to `--vs-map-tier3-secondary`). Color comes from the `--vs-map-*` palette — map colors only, never UI tokens. |
| 2026-04-27 | **Rating chip = canonical `vsbadge--deal-{tier}` from `components-badges.md`** (Family 2 — Deal Score Badges) | Vince pointed out the existing deal-score badges should be reused. Replaced the ad-hoc `.vsbadge--rating` class with the canonical `vsbadge__score` + `vsbadge__label` structure. |
| 2026-04-27 | **Production date column: centered text + 1px vertical divider on right edge** | Vince review: dates and times center-align horizontally within the 88px date column; a 1px `--vs-color-outline-variant` divider runs the full row height between date column and body, visually separating the two zones. |
| 2026-04-27 | **Demo content = real-world entities** (Popular Performer = Chicago Bears, Ticket Listing = Wrigley Field upper box) | Vince: demo content should match real-world entity examples. |
| 2026-04-27 | **Real raster images wired** — Popular Performer uses `chicago-bears-big-tickets-4.jpg`, Ticket Listing uses `UpperBox322_322.jpeg` | Vince dropped the actual files into `assets/images/`. Placeholder SVGs left in place as harmless fallback templates. |
| 2026-04-27 | **Asymmetric row padding on Production + Ticket Listing:** 12 top · 16 left · 12 bottom · 24 right | Vince review: rows had visually uneven spacing when symmetric. Heavier right gutter (`--vs-space-xl` 24) gives the right-aligned action / price block room to breathe; left stays at `--vs-space-lg` 16 to keep date col / image flush with content edge. Small + Popular Performer remain symmetric. Ticket Listing's left padding bumps by 8 (to `calc(16 + 8)`) since the rail is always present. |
| 2026-04-27 | **Row sizing: `min-height` instead of fixed `height` on Production + Ticket Listing** | Vince review: with fixed height, content stacks taller than the cell (badge row + name + venue, or section + attrs + listing badges + rating) compressed the 12/12 vertical padding. Switching to `min-height` lets the row grow naturally so the 12px top + 12px bottom always render as actual visual spacing. |
| 2026-04-27 | **Removed redundant `.vsli .vsbadge` overrides** that were higher-specificity than canonical deal-badge rules | Vince caught the Fantastic deal badge rendering as a fully-rounded pill instead of a 2px-radius gradient rect. Cause: my `.vsli .vsbadge { padding: 3px 8px; border-radius: 9999px; }` (specificity 0,2,0) was overriding `.vsbadge--deal-fantastic { padding: 3px 6px; border-radius: 2px; }` (specificity 0,1,0). Same rule was also pushing all deal-score chips 8px in from the title's left edge. Fix: deleted the redundant rules — canonical `components-badges.md` rules now apply unscoped, and deal-score badges sit flush with the title. |
| 2026-04-27 | **Time format uses thin space (`U+2009` / `&thinsp;`) between numeric time and AM/PM** | Vince directive: regular space is too wide; no space reads as a typo. Thin space is the typographic separator. Documented as a system-wide rule in `typography.md` Time Format. Applies to all UI surfaces, not just List Items. |
| 2026-04-27 | **Day-of-week (DOW) uses the canonical detail all-caps variant** (`--t-detail-caps-ls`, `--t-detail-caps-lh`, `--t-detail-caps-tt`) | Vince directive. Replaced ad-hoc `letter-spacing: 0.06em; line-height: 1; text-transform: uppercase` with the canonical token set so DOW matches every other detail-tier overline (e.g. "Rewards Unlocked"). Reuse-first — no special cases for the date column. |
| 2026-04-27 | **Stroke alignment: INSIDE** — focus ring uses `outline-offset: -2px` (not `0`) | Vince directive: list-item strokes should never extend the row's visual footprint. Mirrors Figma "Inside" stroke alignment. Resting borders are already inside via the global `box-sizing: border-box` reset; the focus ring is the only stroke that was previously drawn outward. Inset −2px puts the 2px Cobalt ring at the very outer edge of the row, replacing the resting border at that pixel band, with no growth in the row's bounding box. |
| 2026-04-27 | **US pricing renders without a currency prefix** ($X,XXX, no "USD" / "US " / "CA ") | Vince directive: standard US pricing format. The `$` glyph alone identifies currency. Updated all Ticket Listing demos and the spec markup. If a future locale needs a prefix (e.g. CAD listings on a Canadian context), surface that as a separate localization rule before adding it. |

## Changelog

- **Light-only ruling — July 7 2026:** Dark-mode content removed — web is light-only (Vince, July 7 2026).
- **v1.2 — May 2026:** added Disabled, Selected, Error states to the matrix; added per-variant Empty / no-data state guidance; replaced bare `#F6F6FB` in decisions log with `--vs-color-surface-dim` reference.
- **v1.1 — May 2026:** tokenization pass (`var(--vs-color-secondary)` naming, `#F6F6FB` → `--vs-color-surface-dim`, transition → motion tokens); markup updated to reflect adjacent-not-nested Find Tickets button.
- **Phase-2 restructure — July 6 2026:** poured into the component template (layout only — zero value changes); provenance stripped to the repo ledger; contact-sheet reference corrected to `vs-web-contact-sheet.html`; dead `.vsbtn*` button classes corrected to canonical `.vs-btn*`; stale/self-contradicting claims moved to Superseded values.
