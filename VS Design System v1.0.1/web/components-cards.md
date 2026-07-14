# Cards (Web) — Performer · Production

**Platform:** WEB · **Category:** Components (content cards — image-led browse tiles)
**Status:** SOLIDIFIED — v1.2 (May 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-web-contact-sheet.html` → Cards tab → Performer Cards · Production Cards
**Composes:** Badges (`components-badges.md` — canonical animated Time-Limited badge; `contained-secondary` label chip) · performer imagery via `shared/performer-images.md`
**Composed by:** Carousels (`components-carousel.md` — Production · Performer · Compact variants), browse grids, homepage rails

> An image-led browse tile for a Performer (artist / team) or Production (event / show), each shipping in Small and Large. It is NOT a scanning row — when the user's task is comparison across a long list, use a List Item (`components-list-items.md`); see §6.

> All type values use `--t-*` tokens from the √φ type system. All color values use `--vs-color-*` tokens. Dimensions snap to the 8px grid; deviations are called out. Semantic colors use role tokens — `--vs-color-primary` (Cobalt 450) is the April 2026 primary and is used for focus.

---

## 1. Purpose & where used

Cards are the discovery unit of browse surfaces — homepage rails, browse grids, "You might like" carousels — where the image does equal work to the title. Both cards ship in **Small** (dense feeds, carousels) and **Large** (hero, browse, featured); all four variants and the full state matrix are documented in §4–§5. For choosing Card vs List Item, see §6.

### Card family taxonomy

| Card | Entity | Image shape | Key meta | Optional badge |
|---|---|---|---|---|
| **Performer Card** | Artist / team | Square (1:1) | Category · Event count | — |
| **Production Card** | Event / show | Square (1:1) | Date · Time · Venue | "Newly Released" (canonical Time-Limited animated badge) |

## 2. Anatomy

```
┌────────────────────┐
│                    │
│      [image]       │   ← .vs-card__img inside .vs-card__img-wrap — 1:1 aspect; radius 8 (small) / 12 (large)
│      [badge?]      │      .vs-card__badge — Production only — canonical animated dot, absolute 8px inset
│                    │
└────────────────────┘
Entity Name              ← .vs-card__name — t-body-bold (small) / t-subhead-black (large); 2 lines max
Meta line                ← .vs-card__meta (Performer) / .vs-card__dt (Production) — see per-card spec (§4)
Optional line 2          ← .vs-card__venue — Production venue
```

The text lines sit together in `.vs-card__text`; the whole assembly is one `.vs-card`.

**Card container & interactive frame.** The card is a single interactive region — image and text sit inside the same `<a>`/`<button>`. Hover and Pressed states tint the **whole card background** — image and text sit inside an 8px internal padding that frames the tinted surface around everything. The card uses `box-sizing: content-box` so the image stays exactly at its spec size; padding adds on the outside.

## 3. Dimensions & tokens

### 3.1 Container & interactive frame

| Property | Token | Value |
|---|---|---|
| Card internal padding | `--vs-space-sm` | 8px — tint/ring sits 8px off every edge of image + text |
| Card border-radius | `--vs-radius-lg` | 16px — primary content card (tint + focus share the corner) |
| Image radius (small) | `--vs-radius-sm` | 8px |
| Image radius (large) | `--vs-radius-md` | 12px |
| Focus ring | `2px solid --vs-color-primary` | Cobalt 450 · 2px offset · radius 16 (`--vs-radius-lg` — the ring hugs the card's own corner) |
| Grid gap between cards | `--vs-space-2xl` | 32px |

### 3.2 Gaps (vertical)

| Gap | Token | Value |
|---|---|---|
| Image → Name | `--vs-space-sm` | 8px |
| Name → Meta | `--vs-space-2xs` | 2px |
| Meta → Venue (Production) | `--vs-space-2xs` | 2px |

### 3.3 Small card

| Property | Value |
|---|---|
| Image | 200 × 200 · radius 8 |
| Name | `@include t-body-bold` · 16 / 700 · `--vs-color-on-surface` |
| Name max-lines | 2 (ellipsis) |
| Meta — Genre (Performer) | `@include t-detail-medium` · 12 / 500 · `--vs-color-on-surface` (text primary) |
| Meta — "· NN Events" (Performer) | `@include t-detail` · 12 / 400 · `--vs-color-on-surface-2` (Gray 500 `#474B5E`) |
| Date (Production) | `@include t-detail-medium` · 12 / 500 · `var(--vs-color-secondary)` (magenta — **only** the date stays magenta) |
| '·' separator (Production) | `@include t-detail-medium` · 12 / 500 · `--vs-color-on-surface` |
| Time (Production) | `@include t-detail` · 12 / 400 · `--vs-color-on-surface` |
| Venue | `@include t-detail` · 12 / 400 · `--vs-color-on-surface-2` (Gray 500 `#474B5E`) |

### 3.4 Large card

| Property | Value |
|---|---|
| Image | 344 × 344 · radius 12 |
| Name | `@include t-subhead-black` · 18 / 900 · `--vs-color-on-surface` |
| Name max-lines | 2 (ellipsis) |
| Meta — Genre (Performer) | `@include t-body-medium` · 16 / 500 · `--vs-color-on-surface` (text primary) |
| Meta — "· NN Events" (Performer) | `@include t-body` · 16 / 400 · `--vs-color-on-surface-2` (Gray 500 `#474B5E`) |
| Date (Production) | `@include t-body-medium` · 16 / 500 · `var(--vs-color-secondary)` (magenta — **only** the date stays magenta) |
| '·' separator (Production) | `@include t-body-medium` · 16 / 500 · `--vs-color-on-surface` |
| Time (Production) | `@include t-body` · 16 / 400 · `--vs-color-on-surface` |
| Venue | `@include t-body` · 16 / 400 · `--vs-color-on-surface-2` (Gray 500 `#474B5E`) |

### 3.5 Text-area alignment

The text block uses **no horizontal padding or negative margin** — left and right edges align exactly with the image edges. Only the card-level 8px padding frames everything.

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Small | `vs-card--sm` | 200×200 image (radius 8) · detail-scale type (§3.3) | Dense feeds, carousels, mobile 2-up grids |
| Large | `vs-card--lg` | 344×344 image (radius 12) · body/subhead-scale type (§3.4) | Hero, featured, desktop browse grids |
| Performer content | — (same base class; different text-block children) | Meta row `.vs-card__meta` (Category · Event count); no badge slot | Entity is an artist / team |
| Production content | — (same base class; different text-block children) | Date/time row `.vs-card__dt` + venue `.vs-card__venue`; image hosts the optional "Newly Released" badge | Entity is an event / show |

### 4.1 Performer Card — content rules

| Slot | Token | Notes |
|---|---|---|
| Image | — | 1:1 crop, subject centered. No badge slot. |
| Name | `t-body-bold` (S) / `t-subhead-black` (L) | 2-line max, ellipsis. One entity per card. |
| Meta row | `t-detail` (S) / `t-body` (L) base + medium variant on category | Format: `**Category** · {n} Events`. Middle dot with 4px L/R. |

### 4.2 Production Card — content rules

| Slot | Token | Notes |
|---|---|---|
| Image | — | Event imagery, 1:1. Hosts the animated "Newly Released" badge. |
| Badge | `vsbadge--contained-indigo` + `vsbadge__dot-wrap` (animated pulse + static dot) | **Same animated badge component as in components-badges.md Time-Limited family** — do not duplicate. Absolute, 8px from image bottom-left. |
| Name | `t-body-bold` (S) / `t-subhead-black` (L) | 2-line max. |
| Date | `t-detail-medium` (S) / `t-body-medium` (L) · `var(--vs-color-secondary)` | Magenta — the **only** colored element in the row. |
| '·' separator | `t-detail-medium` (S) / `t-body-medium` (L) · `--vs-color-on-surface` | Text primary. |
| Time | `t-detail` (S) / `t-body` (L) · `--vs-color-on-surface` | Text primary, regular weight. |
| Inline label chip | `vsbadge--contained-secondary` | Optional. Canonical Badge — type + pill geometry inherited from the base `.vsbadge`, never restated here. |
| Venue | `t-detail` (S) / `t-body` (L) · `--vs-color-on-surface-2` | Gray 500 (`#474B5E`). Single line. |

### 4.3 Choosing a size — layout in grids

| Context | Card size | Gap token |
|---|---|---|
| Dense carousel (horizontal scroll) | Small | `--vs-space-lg` (16) |
| Browse grid (desktop) | Large, 4-up | `--vs-space-xl` (24) |
| Browse grid (mobile) | Small, 2-up | `--vs-space-md` (12) |
| Hero / featured | Large standalone or 2-up | — |

## 5. States

All state frames sit **8px off each edge** of image + text (via 8px card padding). Web is light-only (Vince, July 7 2026); dark theming is an APP concern.

| State | Card bg | Image | Text | Ring | Cursor |
|---|---|---|---|---|---|
| Enabled | transparent | 100% | full ink | — | `pointer` |
| Hover | `--vs-color-surface-container-low` | 100%, scaled to 1.02× | full ink | — | `pointer` |
| Pressed | `--vs-color-surface-dim` (Gray 50) | 97% opacity, scale returns to 1.0 | full ink | — | `pointer` |
| Focus | transparent | 100% | full ink | 2px `--vs-color-primary` (Cobalt), 2px offset, radius 16 (`--vs-radius-lg`) | — |
| Loading | `--vs-color-surface-container` under skeleton | skeleton | hidden under bars | — | `default` |
| **Disabled** (sold-out event, suspended performer) | transparent | 60% opacity | `--vs-color-disabled-content` | — | `not-allowed` |
| **Selected** (multi-select grids) | `--vs-color-primary-container` | 100% | full ink | 2px `--vs-color-primary` (Cobalt), 2px offset, radius 16 (`--vs-radius-lg`) | `pointer` |

> **Image hover transform.** On hover, the image inside the wrap scales to 1.02× via `transform: scale(1.02)` with `--vs-transition-image-hover` (200ms `--vs-ease-standard`). The image wrap has `overflow: hidden` so the scaled image stays inside its rounded container. On Pressed the scale returns to 1.0 (snaps back to communicate the click landing). Suppressed under `prefers-reduced-motion` — the bg-tint alone communicates state.

> **Disabled state usage.** Sold-out events and suspended performers should still appear in calendar grids and search results — they need to render but signal unavailability. Use `aria-disabled="true"` (not `disabled`, which is for buttons) and pair with a "Sold Out" badge inside the card (Production Listing badge family — Scarcity Magenta variant).

> **Selected state usage.** Multi-select grids — "Compare these performers", "Save these to wishlist", bulk-edit account history. The Selected ring + tint communicates *commitment* (the card is part of the user's current selection set), distinct from Hover (transient), Pressed (active), and Focus (keyboard). Styling binds to the **`.vs-card--selected` class modifier** (system convention — July 7 2026); when the card sits in a listbox-like context, also set `aria-selected="true"` for semantics (§10).

### 5.1 Loading / skeleton

| Line | Dimensions (small) | Dimensions (large) |
|---|---|---|
| Image placeholder | 200 × 200, radius 8 | 344 × 344, radius 12 |
| Skeleton bar 1 (name) | 80% × 12px, radius 4 | 80% × 14px, radius 4 |
| Skeleton bar 2 (meta) | 60% × 10px, radius 4 | 60% × 12px, radius 4 |
| Skeleton bar 3 (Production venue) | 45% × 10px, radius 4 | 45% × 12px, radius 4 |

Skeleton fill: `--vs-color-surface-container` with 1600ms ease-in-out shimmer. Paused under `prefers-reduced-motion`. Modifier class: `vs-card--loading` (cursor `default`; no state tints).

## 6. Rules — do / don't

- **Badge = the canonical component.** The "Newly Released" badge is the canonical Time-Limited animated badge from `components-badges.md` (`vsbadge--contained-indigo` + `vsbadge__dot-wrap`) — do not duplicate its styles. The optional inline label chip is `vsbadge--contained-secondary`.
- **The card is one interactive region.** Image and text share a single `<a>`/`<button>`; no nested focusables (§10).
- **Spacing:** the card owns only its 8px internal frame padding; the grid gap between cards is `--vs-space-2xl` (32) — see §4.3 for per-context gaps.
- Don't mix Cards and List Items in the same scrolling region — pick one rhythm per surface.
- Don't use a Card for a ticket row in seat selection — the spec for that is the Ticket Listing list-item variant.
- Don't use a List Item for a hero / featured event — the visual emphasis Card supplies is the whole point.
- **Platform boundary:** this spec is web-only; the nearest app equivalents are `components-performer-card.md` + `components-product-card.md` (app package).

### When NOT to use this — Card vs List Item

Cards and List Items overlap in scope (both display a Performer or Production with image + name + meta). The choice is about **content density and surface intent**, not preference.

| Use a Card when… | Use a List Item when… |
|---|---|
| The user is browsing — image is doing equal work to the title (homepage rails, browse grids, "You might like" carousels) | The user is scanning a long list — text and meta are doing more work than the image (search results, seat listings, account history) |
| The surface is wide enough to support a 200px (Small) or 344px (Large) image well | The surface is narrow or vertical — list rows give every item the same horizontal rhythm |
| You want each item to feel discrete and selectable as a discrete unit | You want users to compare items quickly across rows |
| The visual treatment is part of the decision (event poster art is the differentiator) | The numerical/textual data is the decision (price, date, section, deal score) |

**When in doubt:** if the user's primary task is **comparison** → List Item. If it's **discovery** → Card. Tickets in seat selection → always List Item (Ticket Listing variant), never Card. Performers on the artist explore page → Card. Productions on a venue page → either, depending on whether the venue page is a poster-grid (Card) or a chronological calendar (List Item — Production variant).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Image (`.vs-card__img`) | Performer: 1:1 crop, subject centered. Production: event imagery, 1:1. | Performer imagery resolves through `shared/performer-images.md` (catalog-first; varied sets on dense layouts) — never a hardcoded URL. `alt=""` — the name is the accessible label. | `object-fit: cover` inside the fixed 200/344 wrap; wrap clips (`overflow: hidden`). | In flight → skeleton (§5.1). Load failure → placeholder fallback (table below). |
| Badge (`.vs-card__badge`, Production only) | Optional "Newly Released" | Canonical Time-Limited badge (`components-badges.md`); text reads inline with the name. | — (short fixed label) | Omit the badge entirely when not newly released. |
| Name (`.vs-card__name`) | Performer / Production name — one entity per card | Entity data | 2-line max, ellipsis (`-webkit-line-clamp: 2`) | If the card has no visible name (rare), supply `aria-label` on the anchor. |
| Meta (`.vs-card__meta`, Performer) | `**Category** · {n} Events` | Entity data; Category in the `em` (medium, text primary); count in Gray 500 | — | 0 events → `"<Genre> · No upcoming events"` in `--vs-color-on-surface-3` (see table below). |
| Date (`.dt-date`, Production) | e.g. `Mon Sep 18` | Event data; magenta (`--vs-color-secondary`) | — | No scheduled date → `"Date TBA"` in `--vs-color-on-surface-3` (see table below). |
| Time (`.dt-time`, Production) | e.g. `7:30 PM` | Event data | — | — |
| Inline label chip (Production) | Optional short label | `vsbadge--contained-secondary` | — | Omit when unused. |
| Venue (`.vs-card__venue`, Production) | Venue name | Event data | Single line | — |

**What never varies:** the anatomy (§2), state treatments (§5), token bindings (§3), and the badge's construction — those are structure, not data.

### Empty / image-fail state

Cards rely on imagery for recognition — a card without its image still has to read clearly. Two failure modes:

| Scenario | Treatment |
|---|---|
| Image hasn't loaded yet (network in flight) | Show the **skeleton state** (§5.1) — animated shimmer in the image well, not a blank gray box. |
| Image URL returned a 404 or failed to decode | Replace the image well with a **placeholder fallback**: solid `--vs-color-surface-container` background, centered icon (`iconImageFallback`, 48×48 at `--vs-color-on-surface-3`). Keep the card structure — name, meta, and venue still render. |
| Production has no scheduled date yet | Render the date row as `"Date TBA"` in `--vs-color-on-surface-3` (helper-text gray, regular weight). Don't omit the row — the meta line's vertical rhythm anchors the card. |
| Performer has 0 events | Render meta as `"<Genre> · No upcoming events"` in `--vs-color-on-surface-3`. The card may de-prioritize visually (e.g., parent grid shows it later) but should not be hidden. |

> **Don't render an image well as a colored block by itself** with no fallback content — it reads as a system bug, not as missing data. The placeholder icon makes the failure deliberate.

## 8. Copy & voice

Every card text slot renders **factual entity/event data** (name, category, event count, date, time, venue) as supplied by the catalog — the card applies no case transformation to any slot (no caps variant tokens anywhere in the component). Fixed strings this spec establishes:

- Performer meta format: `**Category** · {n} Events` — "Events" capitalized, middle dot separator with 4px L/R.
- Fallback strings (exact copy): `"Date TBA"` · `"<Genre> · No upcoming events"` (§7).
- Badge copy comes from the canonical badge families, not from this component: `Newly Released` (Time-Limited) and `Sold Out` (Scarcity pairing on Disabled, §5).

Card copy is glanceable metadata, not persuasion — urgency and marketing language live in the badge families and their specs, never in the card's own slots. Any generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know).

## 9. Reference markup & CSS

### 9.1 Performer Card (family base CSS)

```html
<a class="vs-card vs-card--sm" href="/performer/…">
  <div class="vs-card__img-wrap"><img class="vs-card__img" src="…" alt=""></div>
  <div class="vs-card__text">
    <div class="vs-card__name">Performer Name</div>
    <div class="vs-card__meta"><em>Genre</em> · 23 Events</div>
  </div>
</a>
<!-- Large card: identical structure — swap vs-card--sm → vs-card--lg -->
```

```css
.vs-card {
  display: flex;
  flex-direction: column;
  gap: var(--vs-space-sm);           /* 8 — image → text */
  padding: var(--vs-space-sm);       /* 8 — tint/ring sits 8px off each edge */
  border-radius: var(--vs-radius-lg);/* 16 — primary content card */
  text-decoration: none;
  color: var(--vs-color-on-surface);
  cursor: pointer;
  transition: background-color var(--vs-duration-fast) var(--vs-ease-standard);
  box-sizing: content-box;           /* image stays at exact px size */
}
.vs-card__img-wrap {
  position: relative;
  overflow: hidden;
  border-radius: var(--vs-radius-sm);  /* 8 on small */
}
.vs-card--lg .vs-card__img-wrap { border-radius: var(--vs-radius-md); /* 12 */ }
.vs-card--sm .vs-card__img-wrap { width: 200px; height: 200px; }
.vs-card--lg .vs-card__img-wrap { width: 344px; height: 344px; }
.vs-card__img { display: block; width: 100%; height: 100%; object-fit: cover; }

.vs-card__text { display: flex; flex-direction: column; gap: var(--vs-space-2xs); /* 2 */ }

.vs-card__name {
  @include t-body-bold;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.vs-card--lg .vs-card__name { @include t-subhead-black; }

/* Performer meta — Genre is text-primary medium; '· NN Events' is Gray 500 regular */
.vs-card__meta    { @include t-detail; color: var(--vs-color-on-surface-2); }     /* Gray 500 */
.vs-card__meta em { @include t-detail-medium; font-style: normal; color: var(--vs-color-on-surface); }
.vs-card--lg .vs-card__meta    { @include t-body; }
.vs-card--lg .vs-card__meta em { @include t-body-medium; }

/* Image hover scale — applied to the inner image, not the wrap (wrap has overflow:hidden) */
.vs-card__img {
  transition: var(--vs-transition-image-hover);   /* 200ms standard */
  transform-origin: center;
}
.vs-card:hover .vs-card__img  { transform: scale(1.02); }
.vs-card:active .vs-card__img { transform: scale(1.0); opacity: 0.97; }

/* States */
.vs-card:hover          { background: var(--vs-color-surface-container-low); }
.vs-card:active         { background: var(--vs-color-surface-dim); }  /* Gray 50 — canonical pressed tint */
.vs-card:focus-visible  { outline: 2px solid var(--vs-color-primary); outline-offset: 2px; }

/* Disabled (sold-out event, suspended performer) */
.vs-card[aria-disabled="true"] {
  cursor: not-allowed;
  pointer-events: none;
}
.vs-card[aria-disabled="true"] .vs-card__img  { opacity: 0.6; }
.vs-card[aria-disabled="true"] .vs-card__name,
.vs-card[aria-disabled="true"] .vs-card__meta,
.vs-card[aria-disabled="true"] .vs-card__dt,
.vs-card[aria-disabled="true"] .vs-card__venue { color: var(--vs-color-disabled-content); }

/* Selected (multi-select grids — compare, bulk-edit) — the class modifier drives styling */
.vs-card--selected {
  background: var(--vs-color-primary-container);
  outline: 2px solid var(--vs-color-primary);
  outline-offset: 2px;
}
/* A11y: in a listbox-like context, ALSO set aria-selected="true" on the card —
   .vs-card--selected is the styling hook; the attribute carries the semantics (§10). */

/* prefers-reduced-motion — drop the image scale, keep bg-tint */
@media (prefers-reduced-motion: reduce) {
  .vs-card__img { transition-duration: 0.01ms; }
  .vs-card:hover .vs-card__img,
  .vs-card:active .vs-card__img { transform: none; }
}
```

> **Sizing model — intrinsic size vs fluid slot.** A card standing alone renders at its **intrinsic image size** — 200×200 (Small) or 344×344 (Large) via the fixed `__img-wrap` dimensions above. When a **context provides a fluid slot** (e.g. the Carousel's 1×4 full-width slots — the established precedent, `components-carousel.md`), the context overrides the wrap to `width: auto`/`100%` + `aspect-ratio: 1 / 1` and the card **fills the slot**; the 1:1 crop, radius, and text stack are unchanged. The override lives in the *context's* CSS, never in the card base — this note documents the model, no card CSS changes.

### 9.2 Production Card (delta from Performer)

```html
<a class="vs-card vs-card--sm" href="/event/…">
  <div class="vs-card__img-wrap">
    <img class="vs-card__img" src="…" alt="">
    <span class="vsbadge vsbadge--contained-indigo vs-card__badge">
      <span class="vsbadge__dot-wrap">
        <span class="vsbadge__dot vsbadge__dot--pulse"></span>
        <span class="vsbadge__dot vsbadge__dot--static"></span>
      </span>
      Newly Released
    </span>
  </div>
  <div class="vs-card__text">
    <div class="vs-card__name">Production Name</div>
    <div class="vs-card__dt">
      <span class="dt-date">Mon Sep 18</span>
      <span class="dt-sep">·</span>
      <span class="dt-time">7:30 PM</span>
      <span class="vsbadge vsbadge--contained-secondary">Label</span>
    </div>
    <div class="vs-card__venue">Venue Name</div>
  </div>
</a>
<!-- Large card: identical structure — swap vs-card--sm → vs-card--lg -->
```

```css
.vs-card__badge {               /* re-uses vsbadge--contained-indigo styles */
  position: absolute;
  left: 8px;
  bottom: 8px;
  display: inline-flex;
  align-items: center;
  gap: 5px;
}

.vs-card__dt {
  color: var(--vs-color-on-surface);       /* default: sep + time are text primary */
  display: inline-flex; align-items: center; gap: 4px; flex-wrap: wrap;
}
.vs-card__dt .dt-date { @include t-detail-medium; color: var(--vs-color-secondary); } /* only the date is magenta */
.vs-card__dt .dt-sep  { @include t-detail-medium; }
.vs-card__dt .dt-time { @include t-detail; }

.vs-card--lg .vs-card__dt .dt-date { @include t-body-medium; color: var(--vs-color-secondary); }
.vs-card--lg .vs-card__dt .dt-sep  { @include t-body-medium; }
.vs-card--lg .vs-card__dt .dt-time { @include t-body; }

.vs-card__venue { @include t-detail; color: var(--vs-color-on-surface-2); } /* Gray 500 */
.vs-card--lg .vs-card__venue { @include t-body; }
```

## 10. Accessibility

- Whole card is a single focusable element. No nested focusables.
- `alt=""` on image — the name is the accessible label. If the card has no visible name (rare), supply `aria-label` on the anchor.
- Badge text reads inline with the name.
- Focus ring: 2px `--vs-color-primary` (Cobalt), 2px offset. Matches April 2026 primary focus treatment; supersedes the earlier magenta ring spec.
- Selected styling = the `.vs-card--selected` class modifier. When the card grid is listbox-like (multi-select), also set `aria-selected="true"` on the card so AT announces selection — the class styles, the attribute carries semantics.
- `prefers-reduced-motion`: skeleton shimmer and "Newly Released" pulse both pause; the image hover scale is suppressed (§5).

> **Magenta date contrast — known limitation.** The date row uses `--vs-color-secondary` (`#CE3197`) on white at `t-detail-medium` (12px / 500). Contrast ratio is **~4.39:1** — passes WCAG AA for large text (≥ 18 regular / ≥ 14 bold), but **technically below the 4.5:1 minimum for body text at 12px**. The choice is deliberate (brand expression on a date that's a glanceable accent, not body reading), but flagged here so the audit trail is honest. If a future surface needs strict AA for small magenta text, use `--vs-color-secondary-dark` (`#8F1564`) instead, which clears AA at small sizes.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots, and variant selection from §4 (size + Performer/Production content).
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions, or copy-case rules — unless the task input directly specifies the change.
> **Icons:** registry SVGs from `assets/icons/` only, inlined as-is (harness byte-matched) — never hand-authored, truncated, or recolored glyphs.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Superseded values (footnote — never build from this section)

| Superseded value | Replaced by | Date / reason |
|---|---|---|
| `[aria-selected="true"]` as the Selected styling selector (§9.1) | `.vs-card--selected` class modifier; `aria-selected` kept as listbox semantics only (§5, §10) | July 7 2026 · Vince: selected = class modifier per system convention — the class styles, the attribute announces. |
| "radius 12" on the focus/selected ring prose (§3.1, §5) and "radius `--vs-radius-md` 12" in the 2026-04-24 state-frame decision row | radius 16 `--vs-radius-lg` | July 7 2026 · stale reading — the card corner has been `--vs-radius-lg` 16 since D5 (§3.1, shipped CSS); the ring/tint follows the card's own corner. Image radii (8 small / 12 large) are unaffected. |
| Inline label chip "3px 8px pill" restated geometry (§4.2 + contact-sheet meta table) | Canonical base `.vsbadge` geometry (2px 8px), inherited via `vsbadge--contained-secondary` | July 7 2026 · sheet now composes the canonical Badge; a base component's own styling is never restated (Reuse Rule). |

## Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-04-24 | Names: `t-body-bold` (S) / `t-subhead-black` (L); 2-line max | Vince: hierarchy lift on large cards |
| 2026-04-24 | Performer meta: `t-detail` (S) / `t-body` (L) with medium on category | Vince review: small cards stay compact; large scales cleanly |
| 2026-04-24 | Production date row: `t-detail-medium` (date + '·') + `t-detail` (time) on small; `t-body` equivalents on large | Vince review: Medium emphasis drives the eye to the date; time relaxes |
| 2026-04-24 | Grid snap: image 160/304, radii 8/12 | SVG ~148/296 — rounded up to 8px grid |
| 2026-04-24 | Focus ring: `--vs-color-primary` (Cobalt) | Vince review: align with April 2026 primary rebrand |
| 2026-04-24 | Hover/Pressed tint frames whole card (image + text) | Vince review: single-affordance framing reads cleaner than text-only tint |
| 2026-04-24 | Text-area edges align to image edges | Vince review: no horizontal bleed on text block |
| 2026-04-24 | "Newly Released" badge = canonical animated component from components-badges.md | Vince review: single source of truth — avoid duplication |
| 2026-04-24 | **Resized images: 160/304 → 200/344** | Vince review: prior sizes starved the type. 200 matches SVG directly; 344 snaps to 8px grid from SVG 343. |
| 2026-04-24 | **Removed `-8px` margin; card is pure `content-box` with 8px padding** | Prior negative margin caused state tint to clip behind neighbors. Grid gap bumped to `--vs-space-2xl` (32) to accommodate frame padding on both sides. |
| 2026-04-24 | **Date color isolated to date span** (sep + time are text-primary; venue is Gray 500 `--vs-color-on-surface-2`) | Vince review: magenta stays for date emphasis only; neighboring values read calmer at text-primary; venue gets its own tier with Gray 500. |
| 2026-04-24 | **Performer meta color split:** Genre (em) = text primary `--vs-color-on-surface`; "· NN Events" = Gray 500 `--vs-color-on-surface-2` | Vince review: Genre is the semantic anchor — gets primary weight and color; event count is secondary metadata — drops to Gray 500. |
| 2026-04-24 | **State frame inset: 8px on all sides** (card padding `--vs-space-sm`, radius `--vs-radius-lg` 16) | Explored 4px briefly; reverted — too tight. 8px is the landing spot. *(Radius reading corrected July 7 2026 — see Superseded values.)* |
| 2026-04-24 | **Pressed background = Gray 50 `#F6F6FB`** (replaces `--vs-color-surface-container`) | Vince review: aligns with the canonical pressed-tint used across Chips, Badges, and neutral contained variants. |

## Changelog

| Version | Date | Changes |
|---|---|---|
| Light-only ruling | July 7 2026 | Dark-mode content removed — web is light-only (Vince, July 7 2026). |
| Lockstep fix | July 7 2026 | Contact-sheet lockstep (same treatment as Carousel June 5): sheet classes renamed `.vscard*` → `.vs-card*` (CSS + DOM + keyframe, zero stragglers); sheet badge + label chip now compose the canonical `vsbadge--contained-indigo` / `vsbadge--contained-secondary` (bespoke restated CSS removed; positional-only `.vs-card__badge` kept; inline dot styles → `.vs-card__dot` bound to `--vs-color-secondary`); sheet gained the v1.2 image-hover scale + completed Disabled (`__meta`/`__dt` dim, `pointer-events:none`); fixed demo card widths removed — cards are fluid, the demo grid sizes the slots (carousel fluid-slot precedent). Spec: Selected selector → `.vs-card--selected` (aria-selected = a11y semantics note); stale radius-12 focus/selected prose → 16 `--vs-radius-lg`; `vs-card--loading` modifier named in §5.1. |
| Phase-2 restructure | July 6 2026 | Poured into the Phase-2 component template — hierarchy/layout only, zero value changes. §7 Dynamic data slots + §8 Copy & voice derived from existing content; contact-sheet filename updated to `vs-web-contact-sheet.html`. |
| 1.2 | May 2026 | Added Disabled, Selected states to the matrix; added image-hover scale 1.02 with `--vs-transition-image-hover`; added magenta-on-white contrast call-out; expanded states table with Text + Cursor columns. |
| 1.1 | May 2026 | Tokenization pass: hardcoded `#CE3197` and `#F6F6FB` swapped for `--vs-color-secondary` and `--vs-color-surface-dim`; transition literal `120ms ease` swapped for `--vs-transition-state`; added image-fail / empty-state guidance. |
