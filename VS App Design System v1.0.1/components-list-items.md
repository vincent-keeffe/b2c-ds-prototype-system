# List Items (App)

**Platform:** APP · **Category:** Components — rows & lists (8-variant family + Date block · Favorite badge · List Section)
**Status:** SOLIDIFIED — v2.0 (June 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Cards & Lists → Date block · List Item · Date Event · Image Event · Favorites · List Accordion · Search · List Section · "Ranked + large section header" panel; composed live on Screens → Shop / Profile / My Tickets
**Composes:** Divider (`components-divider.md`) · Switch (`components-inputs.md` Part D) · Tags (`components-tags-chips.md`) · rail stacking (`components-rail.md`) · Recently-Viewed nav pairing (`components-recent-card.md`)
**Composed by:** List Section (this file) · `screen-shop.md` · `screen-profile.md` · `screen-ticket-tab.md`

> Row-based list cells — the app counterpart to web List Items, but a **different taxonomy** (web is Small / Popular Performer / Production / Ticket Listing). Eight app variants share one base anatomy: **leading media · content · trailing**. It is NOT a card — image-led promotional tiles are the Product Card (`components-product-card.md`); a List Item is a full-width row on a surface. Every value below is token-bound and matches the implemented CSS exactly. Resolved px/weights are given alongside each token for reference; **always author against the token, never the raw value.**

---

## 1. Purpose & where used

Stacked, scannable rows for anything list-shaped: search results, favorites, upcoming events (date-led or image-led), settings rows (switch trailing), expandable groups (accordion), ranked homepage rails, and titled section compositions. Rows stack separated by full-bleed Dividers; the List Section wraps a header (title + See-All or ‹ › nav) around a stack of rows. For picking between a row, a card, a chip, or a tag, see the component-selection guide in `00-INDEX.md` §1.5.

## 2. Anatomy

```
┌───────────────────────────────────────────────────────────┐
│  [leading media]   Title (body-bold)              [trail]  │   .vs-li
│   .vs-li__icon /   .vs-li__title                .vs-li__trail
│   __photo / __avatar /  Meta / description                  │
│   .vs-date / __rank     .vs-li__desc / __meta               │
│                    (tag row  .vs-li__tags)                  │
└───────────────────────────────────────────────────────────┘
```

The documented source anatomy is the **Search List Item**: horizontal, middle-left, item spacing 8, padding **8 top/bottom · 16 left/right**, content stack with **2px** line gap. Richer rows (base · favorites · events · accordion) get 12/16 vertical comfort.

### Leading media (sizes snap to the 8-grid)

| Variant | Media | Size | Notes |
|---|---|---|---|
| Base — icon slot | outline glyph (heart / line icon / star) | 24 × 24 | `--vs-color-on-surface` ink |
| Base — avatar chip | round **performer photo** + **Spotify badge** (top-right) | 40 × 40 round | demo differs from source person-glyph |
| Favorites · Search | round performer photo (no badge) | 48 × 48 round | `--vs-radius-full` |
| Image Event | round performer photo (no badge) | 64 × 64 round | `--lg` |
| Date Event | Date block | 48 × 72 tile | see §4.2 |
| **Ranked** | **rank numeral** in a pale-cobalt circle + optional favorite badge | 56 × 56 round | `.vs-li__rank` — numeral `--t-title` (26/700); circle + numeral = Cobalt tag container roles; `.vs-fav-badge` top-right (only if the artist is a favorite) |

> **Search photo: source 45 → 48** (8-grid; source mask was 45×45 r28 ≈ circular). Container is fully round.
> **Photo placeholder bg** while image loads: `--vs-color-surface-container`. Demo nests `.vs-pcard__ph` (shared source photo data-URI, defined once for Product Card) inside `.vs-li__photo`; production uses a real `<img>`.
> **Avatar chip is a non-clipping wrapper** (`.vs-li__avatar`, 40×40, `position: relative`) holding the round (clipped) `.vs-li__photo` **plus** the badge as a sibling — so the top-right badge isn't clipped. The inner photo is set `display: block` (a bare `<span>` inside the non-flex wrapper would otherwise ignore width/height).

## 3. Dimensions & tokens

### Token glossary (resolved values used by this component)

| Token | Value | Used for |
|---|---|---|
| `--vs-space-2xs` | 2px | content line gap |
| `--vs-space-xs` | 4px | `·` separator margin, tag-row top margin, See-All gap |
| `--vs-space-sm` | 8px | media→content gap, compact row Y padding, tag gap, section header Y |
| `--vs-space-md` | 12px | row Y padding, dark-wrap padding |
| `--vs-space-lg` | 16px | row X padding, section header X, side-by-side gap |
| `--t-detail-size` | 12px | meta, month, dow, year, section title |
| `--t-detail-w` | 400 | dow, year |
| `--t-detail-w-med` | 500 | month |
| `--t-detail-w-bold` | 700 | section title |
| `--t-detail-lh` | 1.6667 | meta/month/dow/year line box (≈20px) |
| `--t-detail-caps-ls` | 0.11033em | month + section-title tracking |
| `--t-detail-caps-lh` | 1.4167 | section-title line height |
| `--t-minor-size` | 14px | description, See-All link |
| `--t-minor-w-med` | 500 | See-All link |
| `--t-body-size` | 16px | title, TBD day |
| `--t-body-w-bold` | 700 | title (+ TBD day via base day weight) |
| `--t-body-lh` | 1.4375 | title |
| `--t-body-ls-bold` | 0.022em | title tracking |
| `--t-title-size` | 26px | date day numeral, rank numeral |
| `--t-title-w` | 700 | date day + rank weight |
| `--t-title-lh` | 1.2692 | date day line box (≈33px) |
| `--t-heading-size` | 20px | List Section `--lg` title |
| `--vs-radius-sm` | 8px | date tile corner |
| `--vs-radius-full` | 9999px | photo / favorite circle / rank circle / fav-badge disc |
| `--vs-radius-md` | 12px | demo card frame |
| `--vs-color-surface` | #FFF light / #101435 dark | row + tile bg, fav-badge disc |
| `--vs-color-surface-dim` | #F6F6FB light / #04092C dark | hover / pressed-search row bg |
| `--vs-color-surface-container` | #EFEFF6 light / #242947 dark | active row bg, photo placeholder bg |
| `--vs-color-on-surface` | #04092C light / #FFF dark | title, leading icon, fav-off stroke |
| `--vs-color-on-surface-2` | #474B5E light / white@70% dark | description, meta, all date glyphs |
| `--vs-color-on-surface-3` | #717488 light / white@50% dark | `·` separator |
| `--vs-color-outline` | #D3D3DC light / white@30% dark | date tile border, divider |
| `--vs-color-outline-variant` | #EFEFF6 light / white@10% dark | demo card frame |
| `--vs-color-outline-focus` | #1C6CDC light / #75AAF6 dark | focus ring (Cobalt) |
| `--vs-color-primary` | #1C6CDC light / #277CF4 dark | trailing arrow, chevron, See-All |
| `--vs-color-secondary` | #CE3197 | favorite-On heart (magenta) |
| `--vs-color-trust` | #5D50CB light / #8477D9 dark | avatar person-glyph fallback bg |
| `--vs-color-tag-cobalt-bg` / `-on` | pale-cobalt container roles | rank circle bg + numeral ink |
| `--vs-duration-fast` | 100ms | row bg + favorite transitions |
| `--vs-duration-base` | 200ms | chevron rotation |
| `--vs-ease-standard` | cubic-bezier(0.2,0,0,1) | all transitions |

Tags reuse `--vs-color-tag-{indigo|cobalt|success}-*` (see `components-tags-chips.md`). Spotify badge colors are photo-context literals from source: light circle `#FFFFFF`, dark circle `#101435`, glyph `#4AC76D` (dark variant) / `#008442` (light variant) /* component-locked */.

### Base row layout

| Property | Token | Value |
|---|---|---|
| Display | — | `flex`, `align-items: center` |
| Row padding — richer rows (base · favorites · events · accordion) | `--vs-space-md` / `--vs-space-lg` | 12 / 16 |
| Row padding — Search / dense (`--compact`) | `--vs-space-sm` / `--vs-space-lg` | 8 / 16 |
| Media → content gap | `--vs-space-sm` | 8 |
| Content line gap | `--vs-space-2xs` | 2 |
| Tag row top margin | `--vs-space-xs` | 4 |
| Row bg (enabled) | `--vs-color-surface` | #FFF / #101435 |
| Row bg (hover) | `--vs-color-surface-dim` | #F6F6FB / #04092C |
| Row bg (pressed/active) | `--vs-color-surface-container` | #EFEFF6 / #242947 |
| Row transition | `--vs-duration-fast` `--vs-ease-standard` | 100ms standard, `background-color` |
| Focus ring | `--vs-color-outline-focus`, `outline-offset: -2px` | 2px Cobalt, inside (no footprint growth) |
| `--event` rows | `align-items: flex-start` | multi-line content top-aligns; trailing re-centers |

### Content type

| Slot | Token | Weight | Color | Overflow |
|---|---|---|---|---|
| Title | `--t-body` (16) | `--t-body-w-bold` (700), `ls --t-body-ls-bold` | `--vs-color-on-surface` | 1-line ellipsis (`--wrap` = 2-line clamp) |
| Description | `--t-minor` (14) | 400 | `--vs-color-on-surface-2` | 1-line ellipsis |
| Meta (`Category • # Events`, `time • venue`) | `--t-detail` (12) | 400 | `--vs-color-on-surface-2` | — |
| `•` separator | `--t-detail` | 400 | `--vs-color-on-surface-3`, margin `0 4px` | — |

### Trailing

| Trailing | Class / size | Color |
|---|---|---|
| Nav arrow `→` | `vs-li__arrow`, 24×24 | `--vs-color-primary` (Cobalt; source drew indigo) |
| Accordion chevron `⌄` | `vs-li__chevron`, 24×24; rotates 180° on `--expanded` (transition `--vs-duration-base` standard) | `--vs-color-primary` |
| Switch | bare `vs-switch` (forced `display: inline-flex` in `.vs-li__trail`) | per Switch spec |
| Favorite heart | `vs-li__fav`, 32×32 favorite base, 16px registry `iconHeart` glyph (`icons.md`), `--vs-radius-full`, transparent bg — system-canonical favorite geometry (32/16, Vince July 2026); tap target extends via the row hit area | Off = outline `--vs-color-on-surface`, 1.5px stroke; On = `--vs-color-secondary` (magenta) fill. `:active` scale 0.92; focus 2px Cobalt, +2px offset |

## 4. Variants & modifiers

### 4.1 The eight variants

| Variant | Leading | Content | Trailing | Row tag | Notes |
|---|---|---|---|---|---|
| **List Item (base)** | icon (24) **or** avatar chip (40, +Spotify) | Title + description | arrow **or** switch | `vs-li` (`<a>` for arrow, `<div>` for switch) | Leading + trailing are slots; demo shows the full **6-row matrix** {heart · line icon · avatar chip} × {arrow · switch}. Full-bleed dividers between rows. |
| **Date Event** | Date block | Title + `time • venue` meta + tag row (indigo + cobalt + success) | arrow | `vs-li vs-li--event` | Top-aligned. |
| **Image Event** | round photo (64) | 2-line-wrap title + `date • time` + venue + tag row (indigo + cobalt) | — | `vs-li vs-li--event` | `vs-li__title--wrap` (2-line clamp). No trailing. |
| **Favorites** | round photo (48) | Performer Name + `Category • # Events` | favorite heart | `vs-li` (`<div>`) | Heart magenta when On. |
| **List Accordion** | star (24) | Title + description | chevron (⌄→⌃) | `vs-li vs-li--accordion`, `role="button"`, `aria-expanded`, `tabindex="0"` | Toggles `vs-li--expanded`. |
| **Search** | round photo (48) | Name + `Category • # Events` | arrow | `vs-li vs-li--compact` | 8/16 padding. Ships default + pressed (`surface-dim` bg). |
| **Ranked** | rank numeral circle (56) + optional favorite badge | 2-line-wrap title + `date • time` + venue + tag row (indigo price + cobalt event) | — | `vs-li vs-li--event` + `.vs-li__rank` | Homepage ranked-rail row. Leading photo swapped for `.vs-li__rank`. |
| **List Section** | — | `SECTION TITLE` + `See All →` header (**`--lg`** = 20px Title-Case for homepage rails; **`__nav`** ‹ › variant for Recently Viewed), then stacked base rows | — | `vs-list-section` | Composition; rows separated by full-bleed dividers. |
| **Divider** | — | — | — | `vs-divider` | Dependency — see `components-divider.md`. |

**Choosing a variant.** Nav destination with an icon or avatar → base with arrow; a setting → base with switch; a dated production → Date Event; a performer/production led by its photo → Image Event; the user's favorites list → Favorites; collapsible group → List Accordion; type-ahead results → Search (`--compact`); a numbered "top N" rail → Ranked; any titled stack of rows → wrap in List Section.

> **Ranked scale note.** The contact-sheet component demo shows a 3-row "Top 10" rail; the shipped Shop screen scales the same row to **"Top 25 This Week Near You"** — ranks 1–25, stacked two per `.vs-rail__stack` column with **no dividers between ranked rows** (see `components-rail.md`, `screen-shop.md`). The row itself is identical at any N.

### 4.2 Date block (sub-component)

Standalone date tile used by Date Event List Item. **Source tile = 48 × 72** (year tile 48 × 95), radius 8 (source rx 8.5). Three lines stack at their **natural token line-heights with no gap and no padding** — detail (≈20px box) + title (≈33px box) + detail (≈20px box) ≈ 73 fills the 72 tile when centered, matching the source glyph positions within ~1–2px. **Every glyph is `--vs-color-on-surface-2` (#474B5E)** per the source SVG — the day stands out by **size + weight only, not color** (neutral, source-faithful; deliberately diverges from web's magenta-on-date rule).

| Property | Token / value |
|---|---|
| Width (all variants, locked) | `flex: 0 0 48px` + `width/min-width/max-width: 48px` — every tile identical |
| Height (default · TBD) | `72px` |
| Height (`--year`) | `95px` |
| Border | `1px solid --vs-color-outline` |
| Radius | `--vs-radius-sm` (8) |
| Background | `--vs-color-surface` |
| Layout | `inline-flex` column, `align-items/justify-content: center`, `overflow: hidden`, no gap, no padding |

| Slot | Token | Weight | Transform | Example |
|---|---|---|---|---|
| Month (`__month`) | `--t-detail` (12), `--t-detail-caps-ls` | `--t-detail-w-med` (500) | `uppercase` | `MAY` |
| Day (`__day`) | `--t-title` (26), `--t-title-lh` | `--t-title-w` (700) | — | `26` |
| Day — **TBD only** (`--tbd`) | `--t-body` (16) | inherits 700 | — | `TBD` (sized to clear the tile border; heading 20 / subhead 18 crowd it) |
| Year (`__year`, optional) | `--t-detail` (12) | `--t-detail-w` (400) | — | `2024` |
| Day-of-week (`__dow`) | `--t-detail` (12) | `--t-detail-w` (400) | none (title-case) | `Thu` |

Variants: **default** (month · day · dow) · **`--tbd`** (just `TBD`, same 48×72 tile) · **`--year`** (month · day · year · dow, 48×95).

### 4.3 Favorite / import-source badge (`.vs-fav-badge`)

A small (**12 × 12**) circular badge that marks a listing whose **artist is one of the user's favorites**. It is **dynamic** — shown only when the artist is favorited — and its glyph reflects **where the favorite was imported from**:

| Variant | Meaning | Glyph (repeats the Spotify recipe: white circle + brand glyph) |
|---|---|---|
| `.vs-fav-badge--spotify` | Favorite imported from **Spotify** (listing sourced from Spotify) | green Spotify mark |
| `.vs-fav-badge--apple` | Favorite imported from **Apple Music** | Apple-Music red note |
| `.vs-fav-badge--amazon` | Favorite imported from **Amazon Music** | orange smile + the **"a" note theme-aware** (`--vs-color-on-surface`: dark in light, white in dark), via a masked `::after` |
| `.vs-fav-badge--favorite` | Favorited **manually** (no music-service import) | magenta heart |

**The badge is always 12 × 12px** — regardless of the accompanying element's size (Vince, July 2026). It sits on the container's **top-right edge** (`top/right: calc(14.6% − 6px)`, which auto-adapts to any diameter) so ~half of it overlaps and half **shows past** the image edge. The container must be `overflow: visible` for the badge to show past (the photo rounds its `<img>` itself instead of clipping). **Every** badge's disc is **always the background colour** — the base `.vs-fav-badge` sets `background-color: var(--vs-color-surface)`, which theme-resolves (white in light, dark navy in dark), so the disc always matches the surface behind it. The brand glyph (green Spotify mark, red Apple-Music note, orange Amazon-Music smile+note, magenta favorite heart) is a transparent-background `background-image` layered on top — no baked white circle. The badge is a **shared element**: the same `.vs-fav-badge` is used here (top-right of the `.vs-li__rank` circle or the round `.vs-li__photo`), on the Product-Card **avatar group**, and on the **avatar chip** (`components-tags-chips.md`, top-right of `.vs-chip__av`). It supersedes the earlier `.vs-li__deals-dot` (a mis-read of the Spotify badge — never a "deals" indicator).

> **Dynamic rule.** The badge appears **only on favorited artists** and always reflects the user's current favorites/imports — never a static decoration on every row.

### 4.4 List Section header variants

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Default | `vs-list-section__header` | 12px detail-caps overline title + See-All link | in-page sections (e.g. Profile "YOUR REWARDS") |
| Large title | `vs-list-section__header--lg` | title → `--t-heading` 20/700, Title Case (`text-transform:none`); padding 12/16 | homepage rails |
| Nav buttons | `vs-list-section__nav` + `__navbtn` | trailing See-All swapped for ‹ › 40px circle buttons | Recently Viewed two-rail widget (`components-recent-card.md`) |

## 5. States

| State | Trigger | Treatment |
|---|---|---|
| Enabled | — | `--vs-color-surface` bg |
| Hover | pointer over row | `--vs-color-surface-dim` bg |
| Pressed / active | `:active` | `--vs-color-surface-container` bg (Search "pressed" shown explicitly via inline `surface-dim`) |
| Focus | `:focus-visible` | 2px `--vs-color-outline-focus` (Cobalt), `outline-offset: -2px` (inside) |
| Favorite active | press on `.vs-li__fav` | thumb-less heart `:active { transform: scale(0.92) }` |
| Favorite On | `aria-pressed="true"` | heart swaps to `--vs-color-secondary` (magenta) fill |
| Accordion expanded | `vs-li--expanded` | rotates chevron 180° over `--vs-duration-base` |
| Nav button disabled | `[disabled]` on `__navbtn` | `--vs-color-disabled-content` ink, `cursor: not-allowed` |

Theme resolves via `[data-theme]` (Approach A) — one markup, never side-by-side light/dark. The Spotify badge swaps its two inline `<svg>` children by theme (`.spotify-light` / `.spotify-dark`).

## 6. Rules — do / don't

### Reuse map — compose, don't re-spec

| Need | Reused primitive | Class |
|---|---|---|
| Base row toggle (trailing) | **Switch** (`components-inputs.md` Part D) | `vs-switch` (bare; forced `inline-flex` in row) |
| Favorite toggle | **Favorite heart** pattern (Product Card; magenta On) | `vs-li__fav` (row-context — no circular bg) |
| "From $100" tag | **Indigo Contained Tag** | `vs-tag vs-tag--indigo` |
| "Event Tagging" (blue) | **Cobalt Contained Tag** | `vs-tag vs-tag--cobalt` |
| "Event Tagging" (green) | **Success Tag** | `vs-tag vs-tag--success` |
| Row separators | **Divider** (`components-divider.md`) | `vs-divider` (full-bleed only) |
| Date column (Date Event) | **Date block** (§4.2 above) | `vs-date` |
| Spotify badge placement | **Avatar chip** placement recipe | `vs-li__spotify` (top-right) |

> **Performer images are NOT avatars** (Vince). Round photos in Image Event / Favorites / Search are clean round-cropped performer photos — **no badge**. The **Spotify source badge** appears only on the **avatar-chip variant of the base List Item**, placed **top-right** per the Avatar chip. The avatar-chip demo uses a **performer photo** (intentionally differs from the source's indigo person-glyph; the glyph remains a documented fallback). Badge scoped to List Items; promote to a shared Avatar primitive later.

- Compose the row from the reused primitives above — never hand-roll a switch, tag, divider, or favorite control inside a row.
- Dividers between rows are full-bleed, one per boundary; spacing around them belongs to the row layout, never the divider.
- Rows keep their base fluid width — when stacked inside a rail column, the column (`--rail-item-w`) is what's sized (`components-rail.md`).
- Trailing arrows + chevrons are always Cobalt `--vs-color-primary` (rebrand; source drew indigo).
- Never nest an interactive control inside an `<a>` row — nav rows are `<a>`, toggle rows are `<div>` with the Switch/favorite as the only control.
- **When NOT to use:** an image-led promotional tile → Product Card (`components-product-card.md`); a Trending hero → Performer Card (`components-performer-card.md`); an order summary → Order Card (`components-order-card.md`); a ticket-listing row with deal score → Seat Listing (`components-seat-listing.md`).
- Platform boundary: this spec is app-only; the web equivalent is `components-list-items.md` `(other platform)` with a different variant taxonomy.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Title (`__title`) | performer / production / event / setting name | product data, rendered as supplied | 1-line ellipsis; `--wrap` = 2-line clamp (Image Event, Ranked) | required — the row's accessible name |
| Description (`__desc`) | supporting line | product data | 1-line ellipsis | omit the element when absent |
| Meta (`__meta`) | `Category • # Events` · `time • venue` · `date • time` + venue line | product data; `•` separator is chrome (`on-surface-3`), never part of the data | single line | omit when absent |
| Performer photo (`__photo` / avatar chip) | real VS performer image | **`shared/performer-images.md`** — catalog-first, scrape-and-append on a miss; varied sets on dense lists (`_scripts/performer_img.py pick`); never a hardcoded URL | real `<img>` fills + crops the round container (`object-fit: cover`) — never rely on intrinsic size | `--vs-color-surface-container` placeholder bg while loading; avatar-chip person-glyph fallback on `--vs-color-trust` |
| Date block (`vs-date`) | month / day / dow (/ year) of the event | event date; month renders uppercase, dow title-case | fixed 48-wide tile, `overflow: hidden` | date unannounced → `--tbd` variant (`TBD` only, same tile) |
| Tag row (`__tags`) | price + event-status tags | composed Tags (`components-tags-chips.md`); price values from listing data (demo shows struck was-price + get-in, e.g. `<s>$120</s> $100+`) | wraps (`flex-wrap`) | omit the row when no tags |
| Rank numeral (`__rank`) | 1…N position | ranking data (Shop ships ranks 1–25) | single numeral/number in the 56px circle | — (ranked rows always have a rank) |
| Favorite badge (`.vs-fav-badge`) | import-source variant | user's current favorites/imports — **dynamic**, shown only when the artist is favorited | fixed 12×12, never scales | absent when not favorited |
| Switch / favorite state | on/off | user setting; favorite mirrors `aria-pressed` | — | — |

**Never varies:** glyph sizes (24 leading / 24 trailing / 24 heart), media diameters (40/48/56/64), the 48-wide date tile, the 12px badge, padding, colors, and class names.

## 8. Copy & voice

- **Month** (`__month`): rendered ALL-CAPS via `text-transform: uppercase` (`MAY`) — author the data in normal case.
- **Day-of-week** (`__dow`): title-case, never all-caps (`Thu`).
- **Section title** (default): all-caps overline via the detail-caps tokens (`SECTION TITLE`). **`--lg`**: Title Case, no transform (`Favorites Near You`, `Top 25 This Week Near You`).
- **See-All link**: Title Case — `See All` + arrow glyph.
- **Titles / descriptions / meta**: product data rendered as supplied (no forced case).
- **Tag copy**: owned by `components-tags-chips.md`; event-status tags are short, factual, In-the-Know (`Selling Fast`, `Just Announced`) — informative, never alarmist.
- **Control labels** (not visible text): favorite `aria-label` flips `Add to favorites` ⇄ `Remove from favorites`; badge label names the source, e.g. `Favorited — imported from Spotify`.
- Any generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know).

## 9. Reference markup & CSS

### Markup (per variant — copy-paste, fill §7 slots)

```html
<!-- Base: avatar chip (performer photo + Spotify badge) + arrow -->
<a class="vs-li" href="/performer/…">
  <span class="vs-li__avatar">
    <span class="vs-li__photo"><img src="…" alt=""></span>
    <span class="vs-li__spotify">
      <svg class="spotify-light" viewBox="0 0 12 12">…white circle + green glyph…</svg>
      <svg class="spotify-dark"  viewBox="0 0 12 12">…navy circle + green glyph…</svg>
    </span>
  </span>
  <span class="vs-li__content">
    <span class="vs-li__title">List Item</span>
    <span class="vs-li__desc">This is a description.</span>
  </span>
  <span class="vs-li__trail"><span class="vs-li__arrow"><svg viewBox="0 0 20 20"><path d="M3 10h12M11 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span></span>
</a>

<!-- Base: line icon + Switch (row is a <div>; switch is the only control) -->
<div class="vs-li">
  <span class="vs-li__icon"><svg viewBox="0 0 20 20">…mic…</svg></span>
  <span class="vs-li__content"><span class="vs-li__title">List Item</span><span class="vs-li__desc">This is a description.</span></span>
  <span class="vs-li__trail">
    <label class="vs-switch"><input type="checkbox" class="vs-switch__native">
      <span class="vs-switch__track"><span class="vs-switch__state-layer" aria-hidden="true"></span><span class="vs-switch__thumb"></span></span>
    </label>
  </span>
</div>

<!-- Date Event -->
<a class="vs-li vs-li--event" href="/event/…">
  <span class="vs-date"><span class="vs-date__month">May</span><span class="vs-date__day">26</span><span class="vs-date__dow">Thu</span></span>
  <span class="vs-li__content">
    <span class="vs-li__title">Cubs vs. Marlins</span>
    <span class="vs-li__meta">1:20 PM<span class="sep">•</span>Wrigley Field, Chicago, IL</span>
    <span class="vs-li__tags">
      <span class="vs-tag vs-tag--indigo">From $100</span>
      <span class="vs-tag vs-tag--cobalt">Event Tagging</span>
      <span class="vs-tag vs-tag--success">Event Tagging</span>
    </span>
  </span>
  <span class="vs-li__trail"><span class="vs-li__arrow"><svg viewBox="0 0 20 20"><path d="M3 10h12M11 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span></span>
</a>

<!-- Date block variants -->
<span class="vs-date"><span class="vs-date__month">May</span><span class="vs-date__day">26</span><span class="vs-date__dow">Thu</span></span>
<span class="vs-date vs-date--tbd"><span class="vs-date__day">TBD</span></span>
<span class="vs-date vs-date--year"><span class="vs-date__month">May</span><span class="vs-date__day">26</span><span class="vs-date__year">2024</span><span class="vs-date__dow">Thu</span></span>

<!-- Favorites (clean photo, no badge) -->
<div class="vs-li">
  <span class="vs-li__photo"><img src="…" alt=""></span>
  <span class="vs-li__content"><span class="vs-li__title">Performer Name</span><span class="vs-li__meta">Category<span class="sep">•</span># Events</span></span>
  <button class="vs-li__fav" type="button" aria-pressed="false" aria-label="Add to favorites">
    <!-- registry iconHeart — inlined complete (byte-matches assets/icons/iconHeart.svg); Off = stroked, On = filled — same path -->
    <svg class="vs-li__heart-off" viewBox="0 0 20 20"><path d="M10 17.2l-1-0.9C5.1 12.8 2.6 10.5 2.6 7.7c0-2.2 1.8-4 4-4 1.3 0 2.5 0.6 3.4 1.6 0.9-1 2.1-1.6 3.4-1.6 2.2 0 4 1.8 4 4 0 2.8-2.5 5.1-6.4 8.6l-1 0.9z"/></svg>
    <svg class="vs-li__heart-on"  viewBox="0 0 20 20"><path d="M10 17.2l-1-0.9C5.1 12.8 2.6 10.5 2.6 7.7c0-2.2 1.8-4 4-4 1.3 0 2.5 0.6 3.4 1.6 0.9-1 2.1-1.6 3.4-1.6 2.2 0 4 1.8 4 4 0 2.8-2.5 5.1-6.4 8.6l-1 0.9z"/></svg>
  </button>
</div>

<!-- List Accordion -->
<div class="vs-li vs-li--accordion" role="button" tabindex="0" aria-expanded="false">
  <span class="vs-li__icon"><svg viewBox="0 0 20 20">…star…</svg></span>
  <span class="vs-li__content"><span class="vs-li__title">List Accordion</span><span class="vs-li__desc">This is a description.</span></span>
  <span class="vs-li__trail"><span class="vs-li__chevron"><svg viewBox="0 0 20 20"><path d="M5 8l5 5 5-5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span></span>
</div>

<!-- Search (dense) — default + pressed -->
<a class="vs-li vs-li--compact" href="#">
  <span class="vs-li__photo"><img src="…" alt=""></span>
  <span class="vs-li__content"><span class="vs-li__title">Name</span><span class="vs-li__meta">Category<span class="sep">•</span># Events</span></span>
  <span class="vs-li__trail"><span class="vs-li__arrow"><svg viewBox="0 0 20 20"><path d="M3 10h12M11 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span></span>
</a>

<!-- List Section -->
<div class="vs-list-section">
  <div class="vs-list-section__header">
    <h3 class="vs-list-section__title">Section Title</h3>
    <a class="vs-list-section__seeall" href="…">See All <svg viewBox="0 0 20 20"><path d="M3 10h12M11 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
  </div>
  <a class="vs-li" href="…">…</a>
  <hr class="vs-divider">
  <a class="vs-li" href="…">…</a>
</div>

<!-- List Section — large title (homepage rails) -->
<div class="vs-list-section">
  <div class="vs-list-section__header vs-list-section__header--lg">
    <h3 class="vs-list-section__title">Favorites Near You</h3>
    <a class="vs-list-section__seeall" href="…">See All <svg viewBox="0 0 20 20"><path d="M3 10h12M11 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
  </div>
</div>

<!-- List Section header — nav-button variant (Recently Viewed ‹ ›) -->
<div class="vs-list-section__header vs-list-section__header--lg">
  <h3 class="vs-list-section__title">Recently Viewed</h3>
  <span class="vs-list-section__nav">
    <button class="vs-list-section__navbtn" type="button" aria-label="Previous"><svg viewBox="0 0 20 20"><path d="M12 5l-5 5 5 5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
    <button class="vs-list-section__navbtn" type="button" aria-label="Next"><svg viewBox="0 0 20 20"><path d="M8 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
  </span>
</div>

<!-- Ranked row — rank numeral + optional favorite badge, in a .vs-rail -->
<a class="vs-li vs-li--event" href="/performer/…">
  <span class="vs-li__rank">1<span class="vs-fav-badge vs-fav-badge--spotify" role="img" aria-label="Favorited — imported from Spotify"></span></span>
  <span class="vs-li__content">
    <span class="vs-li__title vs-li__title--wrap">Golden State Warriors at Chicago Bulls</span>
    <span class="vs-li__meta">Wed Feb 22<span class="sep">•</span>8:00 PM</span>
    <span class="vs-li__meta">United Center, Chicago, IL</span>
    <span class="vs-li__tags">
      <span class="vs-tag vs-tag--indigo"><s>$120</s> $100+</span>
      <span class="vs-tag vs-tag--cobalt">Selling Fast</span>
    </span>
  </span>
</a>
```

### Reference CSS (as shipped — token-bound)

```css
/* ── Divider dependency: <hr class="vs-divider"> — full-bleed only ── */
.vs-divider { border:0; margin:0; height:1px; width:100%; background:var(--vs-color-outline); flex:0 0 auto; }
.vs-divider--vertical { width:1px; height:auto; align-self:stretch; margin:0; }

/* ── Date block ── */
.vs-date {
  display:inline-flex; flex-direction:column; align-items:center; justify-content:center;
  flex:0 0 48px; width:48px; min-width:48px; max-width:48px; height:72px;     /* 48 × 72, width locked */
  border:1px solid var(--vs-color-outline); border-radius:var(--vs-radius-sm);
  background:var(--vs-color-surface); text-align:center; font-family:var(--t-family); overflow:hidden;
}
.vs-date--year  { height:95px; }
.vs-date__month { font-size:var(--t-detail-size); font-weight:var(--t-detail-w-med); line-height:var(--t-detail-lh);
                  letter-spacing:var(--t-detail-caps-ls); text-transform:uppercase; color:var(--vs-color-on-surface-2); }
.vs-date__day   { font-size:var(--t-title-size); font-weight:var(--t-title-w); line-height:var(--t-title-lh); color:var(--vs-color-on-surface-2); }
.vs-date--tbd .vs-date__day { font-size:var(--t-body-size); }                 /* 16 — clears the tile border */
.vs-date__year  { font-size:var(--t-detail-size); font-weight:var(--t-detail-w); line-height:var(--t-detail-lh); color:var(--vs-color-on-surface-2); }
.vs-date__dow   { font-size:var(--t-detail-size); font-weight:var(--t-detail-w); line-height:var(--t-detail-lh); color:var(--vs-color-on-surface-2); }

/* ── Base row ── */
.vs-li {
  display:flex; align-items:center; gap:var(--vs-space-sm); padding:var(--vs-space-md) var(--vs-space-lg);
  background:var(--vs-color-surface); font-family:var(--t-family); text-decoration:none;
  color:var(--vs-color-on-surface); cursor:pointer;
  transition:background-color var(--vs-duration-fast) var(--vs-ease-standard);
}
.vs-li:hover  { background:var(--vs-color-surface-dim); }
.vs-li:active { background:var(--vs-color-surface-container); }
.vs-li:focus-visible { outline:2px solid var(--vs-color-outline-focus); outline-offset:-2px; }
.vs-li--compact { padding:var(--vs-space-sm) var(--vs-space-lg); }            /* 8/16 — Search */
.vs-li--event   { align-items:flex-start; }
.vs-li--event .vs-li__trail { align-self:center; }

/* content */
.vs-li__content { display:flex; flex-direction:column; gap:var(--vs-space-2xs); min-width:0; flex:1 1 auto; }
.vs-li__title { margin:0; font-size:var(--t-body-size); font-weight:var(--t-body-w-bold); line-height:var(--t-body-lh);
                letter-spacing:var(--t-body-ls-bold); color:var(--vs-color-on-surface);
                white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
.vs-li__title--wrap { white-space:normal; display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical; }
.vs-li__desc  { margin:0; font-size:var(--t-minor-size); line-height:var(--t-minor-lh); color:var(--vs-color-on-surface-2);
                white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
.vs-li__meta  { margin:0; font-size:var(--t-detail-size); line-height:var(--t-detail-lh); color:var(--vs-color-on-surface-2); }
.vs-li__meta .sep { margin:0 var(--vs-space-xs); color:var(--vs-color-on-surface-3); }
.vs-li__tags { display:flex; flex-wrap:wrap; gap:var(--vs-space-sm); margin-top:var(--vs-space-xs); }

/* leading media */
.vs-li__icon  { flex:0 0 24px; width:24px; height:24px; color:var(--vs-color-on-surface); }
.vs-li__icon svg { width:100%; height:100%; display:block; }
.vs-li__photo { position:relative; flex:0 0 48px; width:48px; height:48px; border-radius:var(--vs-radius-full);
                overflow:visible;                       /* let the fav-badge show past the image edge */
                background:var(--vs-color-surface-container); }
.vs-li__photo--lg { flex-basis:64px; width:64px; height:64px; }
.vs-li__photo img { width:100%; height:100%; object-fit:cover; display:block; border-radius:var(--vs-radius-full); }  /* img rounds ITSELF (container stays overflow:visible for the badge) + fills/crops — never rely on intrinsic size (a w_156 dpr_auto asset renders 300px+ intrinsically) */
.vs-li__photo .vs-pcard__ph { border-radius:var(--vs-radius-full); }          /* demo placeholder (bg-image span, not <img>) also rounds itself */
.vs-li__avatar { position:relative; flex:0 0 40px; width:40px; height:40px; }
.vs-li__avatar .vs-li__photo { flex:none; display:block; width:40px; height:40px; }
.vs-li__photo--avatar { width:40px; height:40px; background:var(--vs-color-trust); }   /* person-glyph fallback */
.vs-li__photo--avatar .vs-li__avatar-glyph { position:absolute; inset:0; display:grid; place-items:center; color:var(--vs-color-on-trust); }
.vs-li__photo--avatar .vs-li__avatar-glyph svg { width:22px; height:22px; }

/* Spotify badge — top-right; light theme = light/white circle, dark theme = dark/navy circle */
.vs-li__spotify { position:absolute; top:0; right:0; width:14px; height:14px; }
.vs-li__spotify svg { width:100%; height:100%; display:block; }
.vs-li__spotify .spotify-dark { display:none; }
[data-theme="dark"] .vs-li__spotify .spotify-light { display:none; }
[data-theme="dark"] .vs-li__spotify .spotify-dark  { display:block; }

/* trailing */
.vs-li__trail { flex:0 0 auto; display:inline-flex; align-items:center; }
.vs-li__trail .vs-switch { display:inline-flex; align-items:center; }          /* bare switch needs inline-flex */
.vs-li__arrow, .vs-li__chevron { flex:0 0 24px; width:24px; height:24px; color:var(--vs-color-primary); }
.vs-li__arrow svg, .vs-li__chevron svg { width:100%; height:100%; display:block; }
.vs-li__chevron { transition:transform var(--vs-duration-base) var(--vs-ease-standard); }
.vs-li--expanded .vs-li__chevron { transform:rotate(180deg); }

/* favorite (row context, no circular bg) — system-canonical favorite base 32×32 / 16px iconHeart glyph */
.vs-li__fav { flex:0 0 32px; width:32px; height:32px; border:0; padding:0; margin:0; background:transparent;
              border-radius:var(--vs-radius-full); display:grid; place-items:center; cursor:pointer;
              transition:transform var(--vs-duration-fast) var(--vs-ease-standard); }
.vs-li__fav svg { width:16px; height:16px; display:block; }
.vs-li__fav .vs-li__heart-on  { display:none; }
.vs-li__fav .vs-li__heart-off { display:block; fill:none; stroke:var(--vs-color-on-surface); stroke-width:1.5px; }
.vs-li__fav:active { transform:scale(0.92); }
.vs-li__fav:focus-visible { outline:2px solid var(--vs-color-outline-focus); outline-offset:2px; }
.vs-li__fav[aria-pressed="true"] .vs-li__heart-off { display:none; }
.vs-li__fav[aria-pressed="true"] .vs-li__heart-on  { display:block; fill:var(--vs-color-secondary); }   /* magenta On */

/* List Section composition */
.vs-list-section__header { display:flex; align-items:center; justify-content:space-between;
                           padding:var(--vs-space-sm) var(--vs-space-lg); }
.vs-list-section__title  { margin:0; font-size:var(--t-detail-size); font-weight:var(--t-detail-w-bold);
                           line-height:var(--t-detail-caps-lh); letter-spacing:var(--t-detail-caps-ls);
                           text-transform:var(--t-detail-caps-tt); color:var(--vs-color-on-surface); }
.vs-list-section__seeall { display:inline-flex; align-items:center; gap:var(--vs-space-xs);
                           font-size:var(--t-minor-size); font-weight:var(--t-minor-w-med);
                           color:var(--vs-color-primary); text-decoration:none; }
.vs-list-section__seeall svg { width:16px; height:16px; }

/* ── List Section — large title variant (homepage rails) ── */
/* Default __title is the 12px detail-caps overline (Profile "YOUR REWARDS"). The Shop
   homepage rails use a larger Title-Case heading (measured ~20px, bold). --lg switches size only. */
.vs-list-section__header--lg { padding:var(--vs-space-md) var(--vs-space-lg); }  /* 12/16 — a touch more room for the big title */
.vs-list-section__header--lg .vs-list-section__title {
  font-size:var(--t-heading-size);        /* 20 */
  font-weight:var(--t-heading-w-bold);    /* 700 */
  line-height:var(--t-heading-lh);
  letter-spacing:var(--t-heading-ls);
  text-transform:none;                    /* Title Case, not the overline caps */
}

/* ── List Section — nav-button trailing variant (Recently Viewed ‹ ›) ── */
/* Trailing slot holds prev/next circle buttons instead of a See-All link. Buttons
   scroll the composed .vs-rail; see components-recent-card.md for the coordinated widget. */
.vs-list-section__nav { display:inline-flex; align-items:center; gap:var(--vs-space-sm); }
.vs-list-section__navbtn {
  width:40px; height:40px; flex:0 0 40px;              /* component-locked circle */
  display:inline-flex; align-items:center; justify-content:center;
  border:0; padding:0; border-radius:var(--vs-radius-full);
  background:var(--vs-color-surface); color:var(--vs-color-on-surface);
  cursor:pointer;
  transition:background-color var(--vs-duration-fast) var(--vs-ease-standard);
}
.vs-list-section__navbtn svg { width:20px; height:20px; display:block; }
.vs-list-section__navbtn:hover  { background:var(--vs-color-surface-dim); }
.vs-list-section__navbtn:active { background:var(--vs-color-surface-container); }
.vs-list-section__navbtn:focus-visible { outline:2px solid var(--vs-color-outline-focus); outline-offset:2px; }
.vs-list-section__navbtn[disabled] { color:var(--vs-color-disabled-content); cursor:not-allowed; }

/* ── Leading: RANK numeral (ranked rails) ── */
/* Big rank digit in a pale-cobalt circle + optional .vs-fav-badge at top-right.
   Circle + numeral reuse the Cobalt tag container roles (pale-cobalt tint in BOTH themes:
   light #D6E6FD / dark #277CF4@25% — matches source exactly, no per-theme override). */
.vs-li__rank {
  position:relative; flex:0 0 56px; width:56px; height:56px;   /* component-locked (source ≈62 → 56 on-scale) */
  border-radius:var(--vs-radius-full);
  display:grid; place-items:center;
  background:var(--vs-color-tag-cobalt-bg);
  color:var(--vs-color-tag-cobalt-on);
  font-size:var(--t-title-size);       /* 26 */
  font-weight:var(--t-title-w);         /* 700 */
  line-height:1;
}

/* ── Favorite / import-source badge (§4.3) ── */
.vs-fav-badge { display:inline-block; flex:0 0 auto; width:12px; height:12px; position:relative;
  background-color:var(--vs-color-surface);              /* disc = background colour (theme-aware) */
  background-size:100% 100%; background-repeat:no-repeat; border-radius:var(--vs-radius-full); }   /* glyph = transparent SVG data-URI per variant */
/* ALWAYS 12px; sits on the circle's top-right edge, auto-adapts to any container size, shows past the edge */
.vs-pcard__avatar .vs-fav-badge, .vs-chip__av .vs-fav-badge,
.vs-li__photo .vs-fav-badge, .vs-li__rank .vs-fav-badge { position:absolute; top:calc(14.6% - 6px); right:calc(14.6% - 6px); }
```

### SVG glyphs (20×20 viewBox unless noted; `currentColor` so they inherit slot color)

| Glyph | Path |
|---|---|
| Arrow `→` (trailing, See-All) | `M3 10h12M11 5l5 5-5 5` · `fill:none; stroke:currentColor; stroke-width:1.6; round caps/joins` |
| Chevron `⌄` (accordion) | `M5 8l5 5 5-5` · same stroke spec |
| Heart (leading + favorite) | `M10 17.2l-1-0.9C5.1 12.8 2.6 10.5 2.6 7.7c0-2.2 1.8-4 4-4 1.3 0 2.5 0.6 3.4 1.6 0.9-1 2.1-1.6 3.4-1.6 2.2 0 4 1.8 4 4 0 2.8-2.5 5.1-6.4 8.6l-1 0.9z` (leading = `stroke:currentColor; stroke-width:1.4; fill:none`) |
| Star (accordion leading) | `M10 2l2.4 4.9 5.4.8-3.9 3.8.9 5.4L10 14.4 5.2 16.9l.9-5.4L2.2 7.7l5.4-.8z` · `stroke 1.3; fill:none` |
| Line icon (mic, demo) | `M10 2.5a2.4 2.4 0 00-2.4 2.4v4a2.4 2.4 0 004.8 0v-4A2.4 2.4 0 0010 2.5z` + `M5 9a5 5 0 0010 0M10 14v3M7 17.5h6` · `stroke 1.4; fill:none` |
| Spotify badge (12×12) | circle `M0 6C0 2.68629 2.68629 0 6 0C9.31371 0 12 2.68629 12 6C12 9.31371 9.31371 12 6 12C2.68629 12 0 9.31371 0 6Z` (fill `#FFFFFF` light theme / `#101435` dark theme) + Spotify wave glyph (fill `#008442` light / `#4AC76D` dark). Two `<svg>` children — `.spotify-light` and `.spotify-dark` — toggled by theme. |

`.vs-fav-badge` variant glyphs are transparent-background SVG `background-image` data-URIs (green Spotify mark · Apple-Music red note · Amazon-Music orange smile + theme-aware masked "a" note · magenta favorite heart) — copy them byte-identical from the contact sheet; never re-draw or recolor them.

### Interaction (contact-sheet JS, delegated)

- **Favorite** — delegated click on `.vs-pcard__fav, .vs-li__fav` flips `aria-pressed` and swaps `aria-label` (Add ⇄ Remove). Heart-off/heart-on toggled by `[aria-pressed="true"]`.
- **Accordion** — delegated click on `.vs-li--accordion` toggles `vs-li--expanded` and `aria-expanded`; chevron rotates 180°.
- **Switch** — native `<input type="checkbox">`, self-toggling (no JS).

## 10. Accessibility

- **Whole row is one focusable region.** Nav rows are `<a>`; toggle rows are `<div>` with the Switch/favorite as the only control (no nested interactive inside a link). Accordion rows are `role="button"` + `aria-expanded` + `tabindex="0"`, keyboard-toggleable.
- Performer photos are decorative (`alt=""` / `aria-hidden`) — the Title is the accessible name; supply `aria-label` on the link when no visible title.
- The Spotify badge carries meaning when it denotes a source — give it accessible text in that case; `aria-hidden` when decorative. The `.vs-fav-badge` gets `role="img"` + an `aria-label` naming the source (e.g. `Favorited — imported from Spotify`).
- Favorite flips `aria-pressed` + `aria-label`; accordion flips `aria-expanded`.
- Touch targets ≥ 44pt: rows clear it via padding; the 32×32 favorite is visual size only — its tap target extends to the minimum via the row hit area (system canon, see `components-product-card.md`); the Switch meets the minimum.
- Focus ring: 2px `--vs-color-outline-focus` (Cobalt), `outline-offset: -2px` (inside) — hugs the row edge so it doesn't merge with neighbors in dense lists.
- Dark contrast is evaluated on `--vs-color-surface` `#101435` (the raised surface rows sit on), not the page canvas.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (titles, descriptions, meta, dates, photos, tags, ranks, badge variant/presence, switch/favorite state), and variant selection from §4.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions (media sizes, 48×72 date tile, 56 rank circle, 12px fav-badge), glyph artwork, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-06-03 | App List Items are a **distinct taxonomy** from web; built net-new with reuse hooks | App source defines 8 variants that don't map 1:1 to web's 4. |
| 2026-06-03 | **Divider built first** as a dependency | Rows stack with full-bleed dividers — see `components-divider.md`. |
| 2026-06-03 | Trailing **arrows + chevrons = Cobalt** (source drew indigo) | Apply rebrand to interactive affordances; consistent with web List Items + Q2-A. |
| 2026-06-03 | **Date block all-neutral** (`on-surface-2`); day distinguished by size/weight | Source-faithful — source SVG draws every date glyph `#474B5E`. Diverges from web magenta-date. |
| 2026-06-03 | Round photos are **performer images, not avatars** — no Avatar primitive introduced | Vince directive; reuses Product Card photo family. |
| 2026-06-03 | Search media **45 → 48** (8-grid snap) | 45 violates the 8px grid; snapped to 48, fully round. |
| 2026-06-03 | Favorite heart in row context has **no circular bg** | Source draws a bare outline/magenta heart on the row surface. |
| 2026-06-03 | Base row padding 12/16; Search `--compact` 8/16 | Search is the one documented anatomy (8/16); richer rows get 12/16 comfort. |
| 2026-06-03 | **Dividers full-bleed only** — dropped `--inset-media` then `--inset` | Inset variants read as odd cut-offs; full-bleed is the norm. |
| 2026-06-03 | **Spotify badge** = real Spotify logo, top-right per Avatar chip; only on base avatar-chip row | Product doesn't badge performer photos. |
| 2026-06-03 | **Date tile = 48 × 72** (year 95); natural line-heights, no gap/padding | Measured from the source date-tile SVG (rect 48×72, glyph positions). Looked square when forced to 72×72 with `line-height:1`. |
| 2026-06-03 | **Day = `--t-title` (26)**; TBD day = `--t-body` (16) | Source digit height ≈18.5px → title 26 (same typeface reproduces it exactly). TBD shrinks to 16 to clear the tile border (20/18 crowd it). |
| 2026-06-03 | Date tile **width hard-locked** (`flex:0 0 48px` + min/max-width 48) | All tiles identical width regardless of content (TBD was reading wider). |
| 2026-06-03 | Base row demo = **full 6-row matrix** {heart · line icon · avatar chip} × {arrow · switch} | Switch rows were under-represented. |
| 2026-06-03 | Bare **Switch** in a row forced `inline-flex` | Base `.vs-switch` label is `display:inline` → track collapsed, stray thumb at right edge. |
| 2026-06-03 | **Avatar chip** = non-clipping `.vs-li__avatar` wrapper; inner photo `display:block` | Badge sat inside `overflow:hidden` photo (clipped); span photo ignored width/height in the non-flex wrapper (collapsed 0×0). |
| 2026-06-03 | Avatar-chip demo uses a **performer photo** (differs from source person-glyph) | Vince directive; glyph kept as documented fallback. |
| 2026-06-03 | **Spotify circle theme-matched**: light theme = light/white circle, dark theme = dark/navy circle | Vince correction (was reversed). |
| 2026-06-17 | Each variant renders **once** and re-themes via the global `[data-theme]` toggle (no side-by-side light/dark markup) | Dynamic-theme rule — demos never duplicate markup for dark; flip the toggle to verify. (Superseded the earlier side-by-side approach.) |
| 2026-07 | **`.vs-fav-badge`** (12px, surface-colour disc, 4 import-source variants, dynamic) supersedes the `.vs-li__deals-dot` mis-read; photo container `overflow:visible`, img rounds itself | Vince, July 2026 — badge must show past the image edge at one fixed size on any container. |

## Superseded values (footnote — never build from this section)

| Superseded value | Where it lived | Dropped | Why |
|---|---|---|---|
| `.vs-li__photo { overflow:hidden }` | base-row Reference CSS | 2026-07-06 (Phase-2 restructure; change shipped July 2026) | Contradicted the shipped sheet + this spec's own fav-badge rule: the container is `overflow:visible` so the badge shows past the edge; the `<img>`/placeholder round themselves instead. |
| Badge offsets `top:-1px; right:-1px` on `.vs-li__rank .vs-fav-badge, .vs-li__photo .vs-fav-badge` | rank Reference CSS | 2026-07-06 (Phase-2 restructure) | Contradicted the shipped sheet + §4.3: placement is `top/right: calc(14.6% − 6px)` (auto-adapts to any diameter). |
| `.vs-li__deals-dot` (green "deals available" dot on rank circles) | early ranked-row draft | July 2026 | Mis-read of the source badge — it was never a "deals" indicator; replaced by `.vs-fav-badge`. |
| Favorite `.vs-li__fav` at 40×40 with a 24px heart | Trailing table (§3) + Reference CSS | 2026-07-07 | System-canonical favorite base is **32×32 with a 16px registry `iconHeart` glyph** (Vince July 2026 ruling — applies to every favorite in the system; see `components-product-card.md`). |
