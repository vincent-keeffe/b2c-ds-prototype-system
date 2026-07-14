# Screen — Shop / Homepage (App)

**Platform:** APP · **Category:** Screens (composed)
**Status:** SOLIDIFIED — v1.3 (July 4 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes) · pending Vince's visual pass (never self-claimed correct)
**Demo:** `vs-app-contact-sheet.html` → **▣ Screens** → **Shop — Full Screen** — the **first** screen on the tab (it's the homepage)

> Screens are COMPOSITIONS — they assemble existing components and fill their dynamic slots. A screen spec introduces new primitives only when explicitly flagged as screen-local.

> The VS app **homepage** — the `Shop` tab of the Bottom Tab Bar. A long vertical scroll of titled **section rails and grids**: a search + category-chip header, then ~13 sections, each a List-Section header (title + optional See All) over a horizontal **rail** (press-and-drag) or a 2-up Product-Card **grid**. Almost entirely **reuse**; the pieces originally built for this screen now live in their own component specs (see the reuse notes under §1).

---

## 1. Composition manifest

Every row points at a component spec; "slots filled" names the §7 dynamic-data values used (with real performer/production data via `shared/performer-images.md`).

| Region (top → bottom) | Component | Spec | Variant / modifiers | Slots filled |
|---|---|---|---|---|
| 1 · Status bar | `.vs-statusbar` | screen chrome — surface-pairing rule in `components-app-bar.md` §6 | demo stand-in, `aria-hidden` | time `9:41` + network glyphs (static chrome) |
| 2 · App Bar — Location | `.vs-app-bar` | `components-app-bar.md` §4.3 (Location composition) | **magenta** `.vs-app-bar__rewards` (default Rising-Star tier `#CE3197`, **NOT** tier-colored on Shop) · `__chip-btn--middle --location` — **indigo accent** `--vs-color-tag-indigo-label` (live-app measured, July 2026) · right slot `__icon-btn--indigo` · **no currency chip** on this screen | rewards = **`$6.73 Rewards`** (realistic reward balance, Vince July 4 2026) · location = **`iconLocationDot`** pin + `Chicago, IL` · bell = **`iconBell`** (real source glyph) |
| 3 · Search row | `.vs-shop__search-row` (screen-local, §2) = `.vs-search` + Icon Button | `components-search-bar.md` · `components-icon-button.md` §4 | search `flex:1` · Map button = the **Icon Button** primitive, `vs-icon-btn --contained` (Contained · Brand Cobalt · **Medium 40, icon 24** — the primitive's default size; live-app measured), round — **no bespoke button** (Vince, July 4 2026) | `iconMap` glyph · "Map" caption below = **Cobalt secondary label** (`--vs-color-primary`, nano/med) via `.vs-shop__map-label` |
| 4 · Category chips | `.vs-rail` of `.vs-chip` | `components-rail.md` · `components-tags-chips.md` Part B | single-select group, horizontal drag; **emoji leading glyphs** via `.vs-shop__emoji` (source uses emoji, not the icon set) | Sports · Concerts · Theater · Comedy · Festivals · NBA … (Sports selected) |
| 5 · Trending Near You | **`.vs-perf-card`** rail | `components-performer-card.md` · `components-rail.md` §4 | `.vs-rail--snap --snap-center`, `--rail-item-w:288px`, gap 8 (`--rail-gap:8px`) — one card settles per drag, neighbors peek. **Performer Card: 5:4 card, image fills the whole card**, caption overlaid on a semi-transparent panel (white@75 light / navy@75 dark) — treatment from product-card "Possible Usage" (Vince, July 2026). No See All | name / indigo date / venue / "From $" price (`.vs-tag--indigo`) + composed scrim favorite (**32px canonical**) — demo ×4 varied performers |
| 6 · Up Next For You 🤘 | **`.vs-promo-card`** rail | `components-promo-card.md` · rail §4 | `.vs-rail--page` — **full-width pages** (343 in the 375 frame — the v1.0 300px rail read too narrow, Vince). No See All | `--prompt` (Share Your Location) + `--guarantee` (Lowest Price Guarantee, teal-gradient, `iconBadgeDollar`, trailing arrow) |
| 7 · Recently Viewed | **`.vs-recently-viewed`** | `components-recent-card.md` | recessed `surface-container` panel; coordinated two-rail widget, **fully wired** (July 3 2026): ‹ › buttons AND mandatory-snap drag cycle the focused performer; the linked listing rail (`[data-rv-listings]` per performer, swapped via `hidden`) follows. Header swaps See All for `.vs-list-section__nav` ‹ › | performers + listings per the recent-card §7 contract · canonical `.vs-tag-deal` (the only deal scores on the screen) |
| 8 · Favorites Near You — See All | Image-Event List Items in stacked columns | `components-list-items.md` §4.1 (Image Event) · rail §4 (`__stack`) | `.vs-rail--page` of **`.vs-rail__stack` columns × 3 rows** — round 64 photo, 2-line wrap title, meta, tag row, no badge — **no dividers between rows** (Vince, July 4 2026) and not a single row. Column width = the rail page (rows keep their base fluid width) | 9 favorited events (3 columns × 3) — indigo price + cobalt event-status tags |
| 9 · **Top 25** This Week Near You | Ranked List Items in stacked columns | `components-list-items.md` §4.1 (Ranked) + §4.3 (favorite badge) · rail §4 | `.vs-rail--page` of `.vs-rail__stack` columns × **2** ranked rows — 25 productions, ranks 1–25, **two per column** (Vince, July 3 2026 — was Top 10 single-row); **no dividers between rows** (Vince, July 4 2026). No See All | `.vs-li__rank` numerals 1–25 · `.vs-fav-badge` import-source badge on favorited artists · 13 columns (12 × 2 + orphan 1) |
| 10 · Just Added — See All | Product Cards, 2-up grid | `components-product-card.md` · grid = `.vs-shop__grid` (§2) | **Every card carries a Time-Limited event tag** — `.vs-tag--cobalt` "Presale" / "Just Released" (newly-listed events) — plus the Indigo get-in price (Vince, July 4 2026) | 4 cards (2 × 2), unique performers |
| 11 · Events Under $100 | Image-Event List Items in stacked columns | as region 8 | as region 8 (columns × 3). **No See All** (source-faithful — Vince) | 6 events (2 columns × 3), get-in under $100 |
| 12 · Popular This Weekend — See All | Product Cards, 2-up grid | `components-product-card.md` · `.vs-shop__grid` | **no event tag** (not newly listed): get-in price only (Vince, July 4 2026) | 4 cards (2 × 2) |
| 13 · Trending Concerts | Image-Event List Items in stacked columns | as region 8 | as region 8 — stacked columns of three Image-Event rows, no dividers (Vince, July 4 2026 — was a single-row `.vs-rail`). **No See All** (source-faithful) | 5 concerts (2 columns — 3 + 2, as shipped) |
| 14 · Sports Nearby — See All | Product Cards, 2-up grid | `components-product-card.md` · `.vs-shop__grid` | **no event tag** (not newly listed): get-in price only (Vince, July 4 2026) | 4 cards (2 × 2) |
| 15 · Bottom Tab Bar | `.vs-tabbar` | `components-bottom-tab-bar.md` | — | Shop · My Tickets · Play · Profile — **Shop selected** |

> **~~Continue Shopping~~ — REMOVED (Vince, July 3 2026).** Superseded by the Recently Viewed carousel (region 7). Do not reintroduce.

**Section headers everywhere** = **`.vs-list-section__header--lg`** (`components-list-items.md` §4.4 — `__title` 20px Title-Case bold + `__seeall` "See All →" where shown). Recently Viewed swaps See All for `.vs-list-section__nav` (‹ ›).

**Grids vs rails:** the three Product-Card sections (10, 12, 14) are `.vs-shop__grid` (CSS 2-col grid). Everything else horizontal (5, 6, 7, 8, 9, 11, 13, chips) is a press-and-drag `.vs-rail`; single-row rails keep the orphan peek, `--page` rails page full-width (stacked columns for 8/9/11/13).

### Where the pieces live now (reuse notes)

- **Reused as-is:** `.vs-statusbar` · `.vs-app-bar` (Location composition) · `.vs-search` · **Icon Button** (`vs-icon-btn --contained`, Medium 40/24 = the Map button) · `.vs-chip` · Product Card (`.vs-pcard`, incl. its favorite toggle composed by the Performer Card) · List Items (`.vs-li--event`) · Tags (`.vs-tag--indigo`/`--cobalt`/`--inverse`) · Deal Score (`.vs-tag-deal`) · `.vs-tabbar`.
- **Built for this screen, now component-owned:** `.vs-perf-card` (`components-performer-card.md`, July 3 2026) · `.vs-rail` + `--snap`/`--page`/`__stack` (`components-rail.md`) · `.vs-promo-card` (`components-promo-card.md`) · `.vs-recently-viewed` (`components-recent-card.md`). Compose them from their specs — nothing is restated here.
- **Additions made to existing specs:** `.vs-li__rank`, `.vs-list-section__header--lg`, `.vs-list-section__nav`/`__navbtn` (`components-list-items.md`). Ranked rows mark favorited artists with the shared **`.vs-fav-badge`** (list-items §4.3).
- **Icons:** `iconBell` + `iconMap` (real source artwork supplied by Vince, July 3 2026 — inlined complete, fill→`currentColor`), `iconLocationDot` (pin, reused), `iconBadgeDollar` (LPG campaign) — registry + inlining rules in `shared/icons.md`.
- **No new color tokens** — everything maps to existing tokens (`--vs-color-surface`, `-surface-container`, `-primary`/`-primary-container`, `--vs-color-accent-dim` teal, `--vs-color-trust` indigo, `--vs-color-tag-*`, `--vs-color-on-success-container` green, `--vs-color-secondary` magenta). `--vs-color-accent-dim` was mirrored into the contact-sheet inline `:root`.

## 2. Screen-local elements

Screen-local helpers only — everything visual is a composed component. If any of these recurs on a second screen, promote it to a component spec (flag it).

| Class | Role |
|---|---|
| `.vs-screen--shop` | fixed-height phone frame (see §3) |
| `.vs-shop__scroll` | the scrolling region between the pinned header and tab bar |
| `.vs-shop__section` | vertical rhythm wrapper (`margin-top: var(--vs-space-lg)`) |
| `.vs-shop__search-row` | flex row holding `.vs-search` + the Map lockup |
| `.vs-shop__map` / `.vs-shop__map-label` | column lockup around the composed `vs-icon-btn` + its Cobalt "Map" caption (`--t-nano-size`, `--t-detail-w-med`, `--vs-color-primary`) |
| `.vs-shop__grid` | the 2-up Product-Card grid (layout contract below) |
| `.vs-shop__emoji` | category-chip leading emoji glyph (14px) |

**`.vs-shop__grid` layout (2×2).** `grid-template-columns: minmax(0,1fr) minmax(0,1fr)` with `min-width:0` on the cards — equal columns that shrink below content min-width so the right card never clips the page edge and both square images stay the same size. **Side margins = `--vs-space-lg` (16px), equal left/right to the phone edge** (matches the rails' `padding-inline`). **Column gap = `--vs-space-sm` (8px)** — deliberately **less than** the 16px surrounding margins (Vince, July 4 2026). Each card's image is a **1:1 square** (`.vs-pcard__media aspect-ratio:1/1`, pinned `flex:0 0 auto` — owned by `components-product-card.md`).

## 3. Layout & chrome rules

**Canvas (measured):**

| Region | Light | Dark | Token |
|---|---|---|---|
| Page canvas (whole scroll) | `#FFFFFF` | `#101435` | `--vs-color-surface` |
| Recently Viewed recessed panel | `#EFEFF6` | `#242947` | `--vs-color-surface-container` |

Every section sits directly on the surface canvas; only **Recently Viewed** has a recessed `surface-container` panel. No other recessed bands (verified against the source).

- **Frame:** `.vs-screen--shop` = a fixed-height phone frame with status bar + App Bar pinned at the top (`flex:none`), a scrolling `.vs-shop__scroll` region (`flex:1; overflow-y:auto`), and the Bottom Tab Bar pinned at the bottom (`flex:none`). Drag the rails horizontally; page the screen vertically.
- **Header:** App Bar is full-width by default (no per-screen width override — base behavior) and pairs with `.vs-statusbar` on `--vs-color-surface` so the fixed header reads as one block (`components-app-bar.md` §6). App Bar elevates on scroll (`--elevated`) in production.
- **Rails** are press-and-drag (native horizontal scroll + snap + momentum). Single-row rails keep the orphan peek; `--snap`/`--page` rails settle on exactly one card/page per drag (Trending, Up Next, stacked columns). Behavior contract → `components-rail.md` §5–§6.
- **Recently Viewed** is fully wired: ‹ › buttons and drag both cycle the focused performer; the matching `[data-rv-listings]` rail swaps in via `hidden` (shared delegated JS in the contact sheet; reference implementation → `components-recent-card.md` §5).
- **Theme:** the screen renders once; `[data-theme]` drives light/dark. Canvas + cards + panel + tags all re-resolve. The Promo `--guarantee` card is a theme-independent brand surface (`components-promo-card.md`).
- **Z-order:** no screen-level overlays — no `--vs-z-*` bindings beyond what the composed components own.

## 4. Data contract

- **Real, varied performer imagery** via `shared/performer-images.md` + `performer-catalog.json` + `_scripts/performer_img.py` — **every image uses the full face-crop conditional contract** (`if_fc_gte_1/g_auto … if_else/g_center … dpr_auto,f_auto`; only `w_`/`h_` vary per slot — Vince, July 3 2026: applies to all images at all times). The demo pulls a mixed set (NFL, MLB, NCAAF, Soccer, MMA, Tennis, WNBA, Pop, Rock, EDM, Classical, Festival, Musical, Spectacle, Comedy) with no repeats within a view. Never a hardcoded Cloudinary URL or gray box.
- **Deal scores** appear only in Recently Viewed and are canonical + varied (one 10.0 Fantastic, then 9.x/8.x/7.x) — score→tier logic in `shared/deal-score.md`, never invented. Product-card grids and list rows show a price tag + event tag, never a fabricated deal score.
- **Strikethrough pricing is tied to rewards (Vince, July 4 2026):** the crossed-out price is the round "was" price and the bold get-in = struck − **$6.73** (the reward credit), so every card shows the same $6.73 benefit instead of a random discount; the App Bar rewards pill reads **`$6.73 Rewards`** to match.
- **Event names/dates/venues/prices/tags are unique per row** (not the source's repeated placeholder rows). Tag copy is owned by `components-tags-chips.md`; event-status labels are short, factual, In-the-Know.
- **Per-section counts (as shipped in the demo):** Trending ×4 cards · Up Next ×2 promo cards · Favorites 3 columns × 3 · Top 25 = 13 columns (12 × 2 + orphan 1) · grids 4 cards each (2×2) · Events Under $100 2 columns × 3 · Trending Concerts 2 columns (3 + 2).

## 5. Reference markup

Assembly-order skeleton — component blocks referenced, never restated (copy each block from its own spec §9):

```html
<div class="vs-screen vs-screen--shop">
  <div class="vs-statusbar" aria-hidden="true">…</div>                    <!-- screen chrome -->
  <header class="vs-app-bar">…$6.73 Rewards · 📍 Chicago, IL · bell…</header>  <!-- components-app-bar.md §4.3 -->
  <div class="vs-shop__scroll">

    <div class="vs-shop__search-row">
      <div class="vs-search">…</div>                                     <!-- components-search-bar.md §9 -->
      <div class="vs-shop__map">
        <button class="vs-icon-btn vs-icon-btn--contained" type="button" aria-label="Open map">
          <svg viewBox="0 0 32 32" aria-hidden="true"><!-- iconMap, inlined complete --></svg>
        </button>
        <span class="vs-shop__map-label">Map</span>
      </div>
    </div>

    <div class="vs-shop__section" style="margin-top:0;">                  <!-- category chips -->
      <div class="vs-rail" role="group" aria-label="Shop by category">
        <button class="vs-chip" aria-pressed="true"><span class="vs-shop__emoji" aria-hidden="true">⚾</span> Sports</button>
        …
      </div>
    </div>

    <!-- Section pattern A — hero card rail (Trending Near You) -->
    <div class="vs-shop__section">
      <div class="vs-list-section__header vs-list-section__header--lg"><h3 class="vs-list-section__title">Trending Near You</h3></div>
      <div class="vs-rail vs-rail--snap vs-rail--snap-center" role="list" aria-label="Trending near you" style="--rail-item-w:288px; --rail-gap:8px;">
        <article class="vs-perf-card" role="listitem">…</article>         <!-- components-performer-card.md §9 -->
        …×4…
      </div>
    </div>

    <!-- Section pattern B — full-width pages (Up Next; also stacked columns) -->
    <div class="vs-shop__section">
      <div class="vs-list-section__header vs-list-section__header--lg"><h3 class="vs-list-section__title">🤘 Up Next For You</h3></div>
      <div class="vs-rail vs-rail--page" role="list">
        <article class="vs-promo-card vs-promo-card--prompt" role="listitem">…</article>   <!-- components-promo-card.md §9 -->
        <a class="vs-promo-card vs-promo-card--guarantee" role="listitem" href="#">…</a>
      </div>
    </div>

    <div class="vs-shop__section"><section class="vs-recently-viewed">…</section></div>    <!-- components-recent-card.md §9 -->

    <!-- Section pattern C — stacked columns (Favorites / Under $100 ×3 · Top 25 ×2 ranked) — NO dividers between rows -->
    <div class="vs-shop__section">
      <div class="vs-list-section__header vs-list-section__header--lg">
        <h3 class="vs-list-section__title">Favorites Near You</h3>
        <a class="vs-list-section__seeall" href="#">See All …</a>
      </div>
      <div class="vs-rail vs-rail--page" role="list" aria-label="Favorites near you">
        <div class="vs-rail__stack" role="listitem">
          <a class="vs-li vs-li--event" role="listitem" href="#">…</a>    <!-- components-list-items.md §9, ×3 -->
        </div>
        …columns…
      </div>
    </div>

    <!-- Section pattern D — 2-up Product-Card grid (Just Added / Popular This Weekend / Sports Nearby) -->
    <div class="vs-shop__section">
      <div class="vs-list-section__header vs-list-section__header--lg">
        <h3 class="vs-list-section__title">Just Added</h3>
        <a class="vs-list-section__seeall" href="#">See All …</a>
      </div>
      <div class="vs-shop__grid">
        <article class="vs-pcard">…</article>                             <!-- components-product-card.md §9, ×4 -->
      </div>
    </div>

    …remaining sections per the §1 manifest…
  </div>
  <nav class="vs-tabbar" role="tablist" aria-label="Primary">…Shop selected…</nav>          <!-- components-bottom-tab-bar.md §9 -->
</div>
```

Screen-local CSS (as shipped in the contact sheet):

```css
.vs-screen--shop { height:760px; overflow:hidden; display:flex; flex-direction:column; background:var(--vs-color-surface); }
.vs-screen--shop > .vs-statusbar, .vs-screen--shop > .vs-app-bar { flex:none; }
.vs-shop__scroll { flex:1 1 auto; min-height:0; overflow-y:auto; overflow-x:hidden; -webkit-overflow-scrolling:touch; }
.vs-shop__scroll::-webkit-scrollbar { width:0; }
.vs-screen--shop > .vs-tabbar { flex:none; }
.vs-shop__section { margin-top:var(--vs-space-lg); }
.vs-shop__section:last-child { margin-bottom:var(--vs-space-lg); }
.vs-shop__search-row { display:flex; align-items:center; gap:var(--vs-space-sm); }
.vs-shop__search-row .vs-search { flex:1 1 auto; }
.vs-shop__map { flex:0 0 auto; display:inline-flex; flex-direction:column; align-items:center; gap:var(--vs-space-2xs); }
.vs-shop__map-label { font-size:var(--t-nano-size); font-weight:var(--t-detail-w-med); color:var(--vs-color-primary); }  /* Cobalt secondary label under the Icon Button */
.vs-shop__grid { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:var(--vs-space-sm); padding:0 var(--vs-space-lg); }
.vs-shop__grid > * { min-width:0; }
.vs-shop__emoji { font-size:14px; line-height:1; }   /* category-chip leading emoji (source uses emoji glyphs) */
```

## 6. Anti-drift contract

> **You may change:** slot content (§1 rightmost column) with real data — performers, events, dates, venues, prices (keeping the §4 rewards-pricing math), tag labels per the Tags spec, favorite/badge states, per-section item counts within each section's documented shape.
> **You may NOT change:** the composition (region order, section shapes — rail vs stacked-column vs grid), component variants/modifiers, or any component's internals — component fixes happen in the component's own spec, never patched at the screen level (base owns shared behavior). Do not reintroduce Continue Shopping, dividers inside `__stack` columns, See All on sections that omit it, deal scores outside Recently Viewed, or a bespoke Map button.
> **Email/marketing use:** the screen itself is app chrome — email/marketing derivatives compose the underlying components as *tailored bases* per the package router's email/marketing mode; never clone this screen wholesale.

---

## Open questions (visual pass)

1. ~~Notification bell~~ — RESOLVED July 3 2026: Vince supplied the real bell source artwork; `iconBell` now carries it as-is.
2. Prompt CTA — shipped a Cobalt text link (per contract); the source render shows an indigo-325 pill. Confirm link vs pill.
3. ~~`iconMap`~~ — RESOLVED July 3 2026: Vince supplied the real map+pin source artwork; inlined as-is (button is now round).
4. Per-rail counts — demo counts documented in §4; confirm they match intent.
5. Performer Card confirmations (288px width in the 375 frame, 5:4 ratio, `__more` treatment) live in `components-performer-card.md` → Open questions — resolve there, not here.
6. Browser render is org-blocked → this screen is harness-clean + token-resolved but **pending Vince's visual pass** (never self-claimed correct).

## Changelog

- **v1.3 — July 4 2026 (Vince).** (1) **Product Card (`.vs-pcard`) images pinned to uniform 1:1 square** — `.vs-pcard__media` gets `flex-shrink:0` so the caption's `flex:1` growth can't squish the `aspect-ratio:1/1` image on WebKit (was rendering inconsistent sizes in the grids). **Performer Cards (Trending) keep their own card ratio** — a mistaken 1:1 change there was reverted (the shipped Performer Card is the 5:4 image-fills-card treatment; see `components-performer-card.md` and Superseded values below). (2) **`.vs-pcard` event tags = semantic + restricted:** event tag family now follows color-system meaning (not fixed neutral/inverse); only **"Presale" / "Just Released"** (Time-Limited = **Cobalt** `.vs-tag--cobalt`, the app counterpart to the web indigo+magenta-dot Time-Limited badge) are used for now. **Only Just Added** cards carry an event tag (all of them); **Popular This Weekend** + **Sports Nearby** cards are now **price-only** (event tags removed). Specs updated: `components-product-card.md`, `components-tags-chips.md`, `components-performer-card.md`.
- **v1.2 — July 4 2026 (Vince correction pass).** (1) **Dividers removed** between the Image-Event List Items in every stacked column (Favorites, Events Under $100) and in Top 25 — the `<hr class="vs-divider">` between rows is gone. (2) **Trending Concerts** converted from a single-row `.vs-rail` to `.vs-rail--page` stacked **columns of three** (matches Favorites/Events); inline `width:300px` overrides dropped. (3) **Strikethrough pricing tied to rewards:** the crossed-out price stays the round "was" price and the bold get-in = struck − **$6.73** (the reward credit), so every card shows the same $6.73 benefit instead of a random discount; App Bar rewards pill set to **`$6.73 Rewards`**. (4) **Product Card restyle** (`components-product-card.md`): image top-rounded / **bottom squared**, caption on a **translucent tint panel** (navy @10% light / white @10% dark, `--vs-dark-10`/`--vs-white-10`) with rounded bottom — replaces the all-rounded image + bare-transparent caption. 2-line performer-name example retained in the demo.
- **v1.1 — July 3 2026 (Vince live-app correction pass against the July 2026 live-app capture).** Shop is now the FIRST screen on the Screens tab. App Bar: real `iconLocationDot` pin + indigo location chip; bell = real source-artwork glyph in `--indigo` icon-btn (was hand-derived + on-surface). Map button round + real map+pin source glyph. Trending rebuilt as the net-new **Performer Card** rail (`components-performer-card.md`); favorite toggle base size corrected to 32px system-wide. Up Next promo cards page full-width (`.vs-rail--page`). Recently Viewed coordinated JS implemented (arrows + snap-drag cycle performer, listing rail follows). Favorites + Events Under $100 restacked as columns of 3 Image-Event rows; Top 10 → **Top 25** as columns of 2. Continue Shopping removed (superseded by Recently Viewed). Cloudinary face-crop contract confirmed on every image. Catalog +2 (Noah Kahan, Usher — live-scraped).
- **v1.0 — July 2026.** Assembled the Shop homepage from reused components + three new pieces (`.vs-rail`, `.vs-promo-card`, `.vs-recently-viewed`) + List-Items additions (`__rank`, `--lg` header, `__nav`). Canvas = `--vs-color-surface`; Recently Viewed on a `surface-container` panel. App Bar = magenta rewards + location + bell (no currency). Real varied catalog imagery; deal scores only in Recently Viewed (canonical). See All reproduced source-faithfully (present on Favorites + grids; omitted on Events Under $100 + Trending Concerts). Harness-clean; contact-sheet demo + `00-INDEX` in lockstep.

## Superseded values (footnote — never build from this section)

| Stale value | Where it sat | Dropped | Why |
|---|---|---|---|
| Trending Performer Card **image ratio 16:9 (measured ≈1.86)** + **price lockup = surface-container** | v1.1 open-question wording (and "stay 16:9" phrasing in the v1.3 changelog note) | 2026-07-06 (Phase-2 restructure) | Contradicted the shipped contact sheet (`aspect-ratio:5/4`, standard `.vs-tag--indigo` price tag) and `components-performer-card.md` v1.1: **5:4 card, image fills the card** (Vince, July 2026 — supersedes the earlier 16:9/square reads); price = the system Indigo tag (Vince, July 4 2026). |
| **`.vs-li__deals-dot`** ("green deals dot on deal rows" in Top 25; listed as a List-Items addition) | v1.0/v1.1 region table + reuse map | 2026-07-06 (Phase-2 restructure) | Mis-read of the source badge — never a "deals" indicator. Superseded July 2026 by the shared **`.vs-fav-badge`** import-source badge (`components-list-items.md` §4.3 + its Superseded log); the shipped sheet has zero `deals-dot` occurrences. |
| "The **Marketing hero** … is a theme-independent brand surface" | v1.0 Dynamic-behavior note | 2026-07-06 (Phase-2 restructure) | Stale since v1.1 — the Trending rail's Marketing-Card + Product-Card mix was replaced by the Performer Card; no marketing-card markup ships in the Shop demo. The Promo `--guarantee` card remains the screen's theme-independent brand surface. |
