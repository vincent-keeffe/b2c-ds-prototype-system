# Seat Listing (App)

**Platform:** APP (React Native — iOS + Android) · **Category:** Components / Containment — Production Page core listing card
**Status:** SOLIDIFIED — v1.2 (June 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Screens tab → Production Page · Seat Listing
**Composes:** Deal Score Tag (`components-tags-chips.md` → "Deal Score Tag") · trust icons `iconInstantTicket` + `iconSuperSeller` (`icons.md`, registry SVGs in `assets/icons/`) · map-zone palette (`map-colors.md`, `--vs-map-*`) · **Composed by:** Production Page screen (`screen-production-page.md`)
**Shared logic:** Deal Score — logic → `deal-score.md` (shared); styling → `components-tags-chips.md` "Deal Score Tag"; this file only composes `.vs-tag-deal--{tier}` as published.

> The core listing card of the Production Page — one ticket listing (a section's best available block). Its own component: the app List Items taxonomy omits a ticket-listing variant, so this is NOT a generic List Item — for any row that is not a seat/section ticket listing, use `components-list-items.md`.

---

## 1. Purpose & where used

Presents one ticket listing on the Production Page: which section (zone-colored rail + seatview photo + title), what you get (row · quantity, trust badges, low-price flag), and what it costs (Deal Score tag, all-in strikethrough fees, per-ticket price). Appears only in the Production Page listings stack (`screen-production-page.md`). The component-selection guide (`00-INDEX.md` §1.5) routes "a seat/section ticket listing on a Production page" here — and everything else to the generic List Items.

> **Deal Score — CANONICAL, never restate.** A listing's score → tier classification, the render cutoff, and the frequency rule ("≈ one 10.0 per production") are owned by `deal-score.md` (shared) — **consult it before placing any score; never invent or approximate ranges.** App styling is owned by `components-tags-chips.md` → "Deal Score Tag": compose `.vs-tag-deal` / `--excellent|--great|--very-good|--fantastic` as published. Do **not** redefine the ranges or classes here.

## 2. Anatomy

```
┌─┬──────────────────────────────────────────────────────────────┐
│▌│ ┌────────┐  Upper Reserved 400         9.0  Excellent          │
│▌│ │[Viewed]│  Row 1 · 2-24 tickets    Fees Incl. $̶5̶,̶5̶2̶5̶          │
│▌│ │seatview│  ⚡ ✓                       $4,854 CAD ea            │
│▌│ └────────┘  Low Price in Section                              │
└─┴──────────────────────────────────────────────────────────────┘
 ↑zone rail        body: media · content · trailing
```

| Slot | Class | Contents |
|---|---|---|
| **Zone rail** | `.vs-seat-listing__zone` | 8px full-height left bar; color = the section's `--vs-map-*` zone, set per instance via `--vs-seat-zone`. |
| **Body** | `.vs-seat-listing__body` | flex row (gap 12, padding 8) holding media · content · trailing |
| **Media** | `.vs-seat-listing__media` | 90×90 **seatview** thumbnail (radius 8, `overflow:hidden`) + `.vs-seat-listing__viewed` overlay pill (top-left, inset to clear the corner) |
| **Content** | `.vs-seat-listing__content` | `__title` · `__meta` · `__badges` (trust icons) · `__lowprice` (green) |
| **Trailing** | `.vs-seat-listing__trailing` | Deal Score tag · `__fees` (label + `<s>`) · `__price` (+ `__unit`) |

The card body is **flat-left / rounded** — the zone rail butts the left edge; the whole card is clipped to `--vs-radius-xs` (4).

## 3. Dimensions & tokens

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Card radius | `--vs-radius-xs` | 4 | ticket listing card radius — **not** 12 (per Vince, June 25 2026) |
| Card background | `--vs-color-surface` | white · `#101435` | theme-resolved (Approach A) |
| Card border (default) | `--vs-color-outline` → `[data-theme="dark"]` override `--vs-gray-500` | `#D3D3DC` · `#474B5E` | 1px frame on `::after` — see dark gotcha below. *Each reads lighter than its canvas.* |
| Zone rail width | `8px` /* component-locked */ | — | source 8px left slot, source-confirmed exactly 8.0px |
| Zone rail color | `--vs-seat-zone` (scoped, set per instance to a `--vs-map-*`) | per zone, theme-independent | fallback `var(--vs-color-outline)` when no zone data — a defensive error-state, BLESSED as the one sanctioned map↔UI crossover (Vince, July 7 2026); **never minted as a global token** |
| Body gap | `--vs-space-md` | 12 | media → content |
| Body padding | `--vs-space-sm` | 8 | `padding-left: calc(8px + var(--vs-space-sm))` clears the rail |
| Thumbnail | `90px` /* component-locked */ · `--vs-radius-sm` | 90×90 · 8 | seatview photo, `object-fit: cover` |
| No-image media bg | `--vs-color-surface-dim` | theme-resolved | placeholder — distinct from the focus/hover `surface-container` |
| Viewed pill bg | `--vs-white-75` → dark `--vs-dark-75` | `#FFFFFFBF` · `#04092CBF` | semi-transparent overlay |
| Viewed pill ink | `--vs-color-on-surface` | navy · white | flips with theme |
| Viewed pill shape / pad | `--vs-radius-full` · padding `--vs-space-2xs` / `--vs-space-xs` | pill | inset `--vs-space-xs` from the thumb's top-left (clears the 8px corner) |
| Title | `--t-minor-size`/`--t-minor-w`/`--t-minor-lh` · `--vs-color-on-surface` | minor 14 Regular | |
| Meta | `--t-detail-size`/`--t-detail-lh` · `--vs-color-on-surface-2` | detail 12 Regular | `#474B5E` light |
| Trust icons | `16px` /* component-locked */ | — | `currentColor` glyphs, theme-flipped per icon (§5) |
| — instant ink | `--vs-color-on-success-container` → dark `--vs-green-400` | `#008442` · `#4AC76D` | |
| — seller ink | `--vs-color-on-primary-container` → dark `--vs-teal-400` | `#003B90` · `#13BDC3` | |
| "Low Price in Section" | `--t-detail-size`/`--t-detail-w-med`/`--t-detail-lh` · `--vs-color-success` | detail 12 Medium, green | |
| Fees + strikethrough | `--t-detail-size`/`--t-detail-lh` · `--vs-color-on-surface-2` | detail 12 Regular | struck price uses `<s>` line-through |
| Price | `--t-minor-size`/`--t-minor-w-bold`/`--t-minor-lh` · `--vs-color-on-surface` | minor 14 Bold | holds "$4,854 CAD" (CAD = Canadian dollars, same style) |
| Unit "ea" | `--t-detail-size`/`--t-detail-w-med`/`--t-detail-lh` · `--vs-color-on-surface-2` | detail 12 Medium | "ea" = each |
| Trailing gap | `--vs-space-2xs` | 4 | tag → fees → price stack |
| Hover / focus bg | `--vs-color-surface-container` | theme-resolved | background change only — no outline |
| Highlight frame | 2px · `--vs-gradient-highlight` | `#374EF3` → `#F33FC0`, 90° L→R | on `::after`, below the zone rail (§5) |

**Token lineage:** `--vs-white-75` (#FFFFFFBF), `--vs-dark-75` (#04092CBF), `--vs-highlight-from` (#374EF3), `--vs-highlight-to` (#F33FC0) and the composed `--vs-gradient-highlight` live in `color-tokens.md` (mirrored into the contact sheet's inline `:root`). The `--vs-map-*` subset used by the rail is mirrored inline from `map-colors.md`. Everything else resolves to existing base tokens. `--vs-seat-zone` is a **scoped per-instance custom property** declared here — never a global token.

> **⚠️ Dark border gotcha — must survive any rewrite.** The default border binds `--vs-color-outline` (#D3D3DC) in light, but in dark the source border is the **fixed-ramp** `#474B5E` — and fixed-ramp tokens do **not** theme-flip on their own. The dark value therefore needs an explicit override: `[data-theme="dark"] … ::after { border-color: var(--vs-gray-500); }`. This is the recurring `#474B5E ↔ #D3D3DC` inversion: each border reads *lighter than its canvas*, so the hexes swap roles across themes and neither semantic token covers both ends.

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Default | `vs-seat-listing` | — | every ordinary listing row |
| Highlight | `vs-seat-listing--highlight` | 2px `--vs-gradient-highlight` frame replaces the 1px border (§5) | the selected / best listing — typically the production's standout deal |
| Focused (static) | `vs-seat-listing--focused` | same treatment as `:focus-visible` (surface-container bg) | static demos / programmatic focus mirroring only — live keyboard focus uses `:focus-visible` |

No size or treatment variants. Per-listing variation comes from the `--vs-seat-zone` custom property (the section's `--vs-map-*` zone) and the optional §7 slots — not from modifier classes.

## 5. States

| State | Class / trigger | Treatment |
|---|---|---|
| **Default** | — | `--vs-color-outline` border (#D3D3DC light / #474B5E dark) |
| **Hover** (pointer) | `:hover` | subtle `--vs-color-surface-container` bg |
| **Highlight** (selected / best listing) | `.vs-seat-listing--highlight` | **2px brand-gradient frame** (`--vs-gradient-highlight`, #374EF3→#F33FC0) on `::after`, drawn **BELOW the zone indicator** (z:1 vs the zone rail's z:2 — the zone covers it on the left) and around the other 3 sides. Surface fill (no tint). |
| **Focused** | `:focus-visible` / `.vs-seat-listing--focused` | **Background change only — NO outline.** `--vs-color-surface-container` bg (same as hover). |
| **Highlight + Focused** | both | gradient frame (`::after`, below the zone) + `--vs-color-surface-container` bg — both show; no ring. |

> **State logic.** The zone rail is unaffected by state (always the section's `--vs-map-*` zone). Border + highlight render on `::after` (z:1); the zone rail (z:2) sits on top, so the highlight gradient reads **below** it on the left and frames the other 3 sides. Focus/hover change only the card `background` — **no outline / ring**. A focused (or hovered) card with **no seatview image** still reads because the empty media uses `--vs-color-surface-dim`, which is distinct from the `--vs-color-surface-container` focus/hover bg.
>
> **Trust-badge logic.** Icons are `currentColor` + a per-icon class that theme-flips: `.vs-si-badge--instant` → `--vs-color-on-success-container` (#008442) light / `--vs-green-400` (#4AC76D) dark; `.vs-si-badge--seller` → `--vs-color-on-primary-container` (#003B90) light / `--vs-teal-400` (#13BDC3) dark.
>
> **Layout logic.** The left content column stacks **with no vertical gap** (`gap: 0` — title / meta / badges / Low Price are tight); the trust badges sit **flush** (`gap: 0`).

App has press/release rather than hover — the `:hover` rule serves the web-rendered demo; the press treatment maps to the same surface-container background. Theme resolves via `[data-theme]` (Approach A) — never side-by-side markup.

## 6. Rules — do / don't

- **Compose, never restate:** the Deal Score tag is `.vs-tag-deal--{tier}` exactly as published in `components-tags-chips.md`; ranges/frequency live only in `deal-score.md` (shared). Look the score up before placing any tag.
- **Zone rail = map palette only.** `--vs-seat-zone` is set per listing to a `--vs-map-*` token (`map-colors.md` — closed cartographic palette, shared web+mobile, theme-independent). Never mix `--vs-map-*` into UI tokens or vice versa; the shipped `--vs-color-outline` fallback covers the no-zone-data case only.
- **Trust icons from the registry only** — `iconInstantTicket` + `iconSuperSeller` (`assets/icons/`), inlined complete and unmodified, `fill` swapped to `currentColor` per the registry contract; color comes from the per-icon theme-flip classes, never from editing the artwork.
- **Seatview thumbnail is the view-from-seat photo for that section** — a venue asset, never a performer image (performer imagery is out of scope here; it routes through `performer-images.md` on performer components).
- **Focus is a background change — never add an outline/ring.**
- **The zone rail sits above the border/highlight frame** (z:2 over z:1) — don't "fix" the gradient showing only on 3 sides; that is the design.
- **When NOT to use:** any row that isn't a seat/section ticket listing on a Production page → generic List Items (`components-list-items.md` via `00-INDEX.md` §1.5).
- **Platform boundary:** this spec is app-only; the web equivalent is the Ticket Listing list item (`.vsli--tl`) in `components-list-items.md` `(web package)`.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| `__title` | Section name (e.g. "Upper Reserved 400", "GA Lawn") | Listing data | Wraps — no clamp declared; content column has `min-width: 0` | Required — never empty |
| `__meta` | Row · quantity range (e.g. "Row 1 · 2-24 tickets", "General Admission · 1-8 tickets") | Listing data | Wraps (as title) | Required — never empty |
| `__media img` | **Seatview** photo for the section; `alt="View from {section}"` | Venue seatview asset (demo: `seatview-upperbox-322.jpg`) — never a performer image | `object-fit: cover` crops to 90×90 | Omit `<img>` — media keeps its `--vs-color-surface-dim` placeholder bg |
| `__viewed` pill | Fixed literal `Viewed` | Present only if the user previously viewed this listing | — (single word) | Omit the pill element |
| `__badges` | 0–2 registry trust icons (`iconInstantTicket`, `iconSuperSeller`) | Listing trust signals | Icons flush, `gap: 0` | Omit the whole `__badges` element |
| `__lowprice` | Fixed literal `Low Price in Section` | Present only when the listing is the section's low price | — | Omit the element |
| Deal Score tag | `.vs-tag-deal--{tier}` + score text | Score → tier via `deal-score.md` (shared) — data-driven, never invented | — | Below the render cutoff → **no tag rendered** (omit) |
| `__fees` | `Fees Incl. <s>${all-in price}</s>` | Listing all-in price | — | Omit the element |
| `__price` | `${per-ticket price}` + optional currency code (e.g. `CAD`, same style) | Listing price data | — | Required — never empty |
| `__unit` | Fixed literal `ea` | — (each) | — | Always present with price |
| `--vs-seat-zone` | The section's `--vs-map-*` token (inline style, per instance) | Seating-map zone data | — | Unset → falls back to `--vs-color-outline` |
| `href` | Listing destination | Navigation | — | — |

**Never varies:** class names, DOM order, the fixed literals above, tier label wording (owned by `deal-score.md`), icon artwork, rail width, thumb size.

## 8. Copy & voice

| Text slot | Case / rule |
|---|---|
| `Viewed` · `Low Price in Section` · `Fees Incl.` | Fixed literals, exactly as written (Title Case; "Incl." abbreviated) — never reworded |
| `ea` | Fixed lowercase abbreviation of "each" — never expanded or capitalized |
| Deal tier labels (Fantastic / Excellent / Great / Very Good) | Owned by `deal-score.md` — never reworded, always paired with the numeric score per the tag spec |
| Section name / row / quantity | Rendered as provided by listing data — no case transformation |
| Prices | `$` + thousands-separated figure; struck all-in price inside `<s>`; optional currency code in the same style |

Voice (per `brand-guidelines.md` Voice & Tone): this card is **In-the-Know transparency** — factual value signals (all-in fees shown, low-price flag, data-driven Deal Score). No generated marketing copy belongs in it, and no urgency language — every string is either a fixed literal or listing data.

## 9. Reference markup & CSS

**Default** (zone rail + seatview + Viewed pill + both trust badges + low price + Deal Score + fees) — icons inlined complete from the registry (`assets/icons/iconInstantTicket.svg`, `iconSuperSeller.svg`; `fill` → `currentColor` per the registry contract):

```html
<a class="vs-seat-listing" href="#" style="--vs-seat-zone: var(--vs-map-tier3-primary);">
  <span class="vs-seat-listing__zone" aria-hidden="true"></span>
  <div class="vs-seat-listing__body">
    <div class="vs-seat-listing__media">
      <img src="../shared/assets/images/seatview-upperbox-322.jpg" alt="View from Upper Reserved 400">
      <span class="vs-seat-listing__viewed">Viewed</span>
    </div>
    <div class="vs-seat-listing__content">
      <div class="vs-seat-listing__title">Upper Reserved 400</div>
      <div class="vs-seat-listing__meta">Row 1 &middot; 2-24 tickets</div>
      <div class="vs-seat-listing__badges" aria-label="Instant delivery, Super seller">
        <svg class="vs-si-badge--instant" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path fill-rule="evenodd" clip-rule="evenodd" d="M8 14C11.3137 14 14 11.3137 14 8C14 4.68629 11.3137 2 8 2C4.68629 2 2 4.68629 2 8C2 11.3137 4.68629 14 8 14ZM10.8002 6.9508C10.8655 6.95079 10.9255 6.98723 10.9555 7.04528C10.9857 7.10357 10.9807 7.17382 10.9426 7.22725L7.44314 12.1265C7.3948 12.1943 7.30531 12.2187 7.22924 12.1847C7.15317 12.1507 7.11163 12.0678 7.12994 11.9865L7.78224 9.05046H5.20105C5.13508 9.0508 5.07453 9.01401 5.04444 8.9553C5.01435 8.8966 5.01983 8.82596 5.05862 8.7726L8.55806 3.87339C8.60641 3.80553 8.69589 3.78117 8.77196 3.81517C8.84803 3.84917 8.88957 3.93209 8.87126 4.01337L8.21897 6.9508H10.8002Z" fill="currentColor"/></svg>
        <svg class="vs-si-badge--seller" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path fill-rule="evenodd" clip-rule="evenodd" d="M12.634 6.36798L13.593 7.13918L13.592 7.14075C13.8499 7.34793 14 7.66093 14 7.99178C14 8.32263 13.8499 8.63563 13.592 8.84282L12.633 9.61402C12.4809 9.73581 12.4021 9.92714 12.4242 10.1207L12.5573 11.3448C12.5935 11.6739 12.4783 12.0017 12.2441 12.2358C12.0099 12.4698 11.6821 12.5849 11.353 12.5486L10.1294 12.4155C9.93598 12.3941 9.74497 12.4728 9.62276 12.6242L8.85156 13.5833C8.64437 13.8412 8.33137 13.9913 8.00052 13.9913C7.66967 13.9913 7.35668 13.8412 7.14949 13.5833L6.37724 12.6227C6.25509 12.4711 6.06403 12.3924 5.87058 12.4139L4.64647 12.547C4.31734 12.5832 3.98959 12.468 3.75551 12.2338C3.52143 11.9996 3.40636 11.6718 3.4427 11.3427L3.57576 10.1191C3.59769 9.92561 3.51891 9.73436 3.36704 9.61246L2.408 8.84125C2.15005 8.63406 2 8.32107 2 7.99022C2 7.65937 2.15005 7.34637 2.408 7.13918L3.36809 6.36746C3.52004 6.24561 3.59884 6.05432 3.5768 5.8608L3.44375 4.63721C3.40754 4.30808 3.52276 3.98032 3.75694 3.74624C3.99112 3.51216 4.31892 3.39709 4.64803 3.43344L5.87163 3.56493C6.06516 3.58707 6.2565 3.50825 6.37828 3.35622L7.14949 2.39769C7.36327 2.15067 7.67384 2.00873 8.00052 2.00873C8.32721 2.00873 8.63777 2.15067 8.85156 2.39769L9.62276 3.35622C9.74497 3.50768 9.93598 3.58637 10.1294 3.56493L11.3546 3.43344C11.6837 3.39724 12.0115 3.51245 12.2455 3.74663C12.4796 3.98081 12.5947 4.30862 12.5583 4.63773L12.4253 5.86132C12.4038 6.05477 12.4825 6.24583 12.634 6.36798ZM7.53676 9.95237C7.80233 9.93342 8.0471 9.80172 8.20924 9.59054L10.3313 6.76141C10.4432 6.61227 10.467 6.4148 10.3938 6.24336C10.3205 6.07193 10.1614 5.95259 9.97633 5.93029C9.79125 5.90799 9.60834 5.98613 9.49649 6.13526L7.45682 8.8543L6.28227 7.67975C6.15127 7.54411 5.95726 7.48971 5.77483 7.53746C5.5924 7.58521 5.44993 7.72769 5.40218 7.91012C5.35442 8.09255 5.40882 8.28655 5.54447 8.41756L6.81972 9.68968C7.0102 9.87571 7.27118 9.97132 7.53676 9.95237Z" fill="currentColor"/></svg>
      </div>
      <div class="vs-seat-listing__lowprice">Low Price in Section</div>
    </div>
    <div class="vs-seat-listing__trailing">
      <span class="vs-tag-deal vs-tag-deal--excellent"><span class="vs-tag-deal__badge">9.0</span>Excellent</span>
      <div class="vs-seat-listing__fees">Fees Incl. <s>$5,525</s></div>
      <div class="vs-seat-listing__price">$4,854 CAD <span class="vs-seat-listing__unit">ea</span></div>
    </div>
  </div>
</a>
```

**Highlight** (selected / best listing — gradient frame):

```html
<a class="vs-seat-listing vs-seat-listing--highlight" href="#" style="--vs-seat-zone: var(--vs-map-tier4-primary);">
  <span class="vs-seat-listing__zone" aria-hidden="true"></span>
  <div class="vs-seat-listing__body">
    <div class="vs-seat-listing__media">
      <img src="../shared/assets/images/seatview-upperbox-322.jpg" alt="">
    </div>
    <div class="vs-seat-listing__content">
      <div class="vs-seat-listing__title">Lower Box 118</div>
      <div class="vs-seat-listing__meta">Row 12 &middot; 1-4 tickets</div>
      <div class="vs-seat-listing__lowprice">Low Price in Section</div>
    </div>
    <div class="vs-seat-listing__trailing">
      <span class="vs-tag-deal vs-tag-deal--great"><span class="vs-tag-deal__badge">8.5</span>Great</span>
      <div class="vs-seat-listing__price">$640 CAD <span class="vs-seat-listing__unit">ea</span></div>
    </div>
  </div>
</a>
```

**Focused** (static demo of the `:focus-visible` treatment; no seatview image — media shows the `surface-dim` placeholder):

```html
<a class="vs-seat-listing vs-seat-listing--focused" href="#" style="--vs-seat-zone: var(--vs-map-ga-primary);">
  <span class="vs-seat-listing__zone" aria-hidden="true"></span>
  <div class="vs-seat-listing__body">
    <div class="vs-seat-listing__media"></div>
    <div class="vs-seat-listing__content">
      <div class="vs-seat-listing__title">GA Lawn</div>
      <div class="vs-seat-listing__meta">General Admission &middot; 1-8 tickets</div>
    </div>
    <div class="vs-seat-listing__trailing">
      <span class="vs-tag-deal vs-tag-deal--very-good"><span class="vs-tag-deal__badge">7.5</span>Very Good</span>
      <div class="vs-seat-listing__price">$96 CAD <span class="vs-seat-listing__unit">ea</span></div>
    </div>
  </div>
</a>
```

**Highlight + Focused** (interaction — frame + surface-container bg):

```html
<a class="vs-seat-listing vs-seat-listing--highlight vs-seat-listing--focused" href="#" style="--vs-seat-zone: var(--vs-map-tier1-primary);">
  <span class="vs-seat-listing__zone" aria-hidden="true"></span>
  <div class="vs-seat-listing__body">
    <div class="vs-seat-listing__media"></div>
    <div class="vs-seat-listing__content">
      <div class="vs-seat-listing__title">Club Box 19</div>
      <div class="vs-seat-listing__meta">Row 3 &middot; 2 tickets</div>
    </div>
    <div class="vs-seat-listing__trailing">
      <span class="vs-tag-deal vs-tag-deal--excellent"><span class="vs-tag-deal__badge">9.2</span>Excellent</span>
      <div class="vs-seat-listing__price">$1,240 CAD <span class="vs-seat-listing__unit">ea</span></div>
    </div>
  </div>
</a>
```

`--vs-seat-zone` is set per listing to the section's map-zone token (e.g. `var(--vs-map-tier4-primary)`). The image is the seatview photo for that section.

Full CSS as shipped (token-bound):

```css
.vs-seat-listing {
  position: relative;
  display: flex;
  border-radius: var(--vs-radius-xs);               /* 4 — ticket listing card (per Vince) */
  overflow: hidden;                                 /* clips the zone rail + content to the radius */
  background: var(--vs-color-surface);
  text-decoration: none; color: inherit;
}
/* Border drawn as a FRAME (z:1) so the zone indicator (z:2) sits ON TOP of it
   on the left — i.e. the highlight/border lives BELOW the zone indicator.
   Default = 1px outline (#D3D3DC light / #474B5E dark). Highlight = 2px brand
   gradient (see states). */
.vs-seat-listing::after {
  content: ''; position: absolute; inset: 0; z-index: 1;
  border-radius: inherit; pointer-events: none;
  border: 1px solid var(--vs-color-outline);        /* #D3D3DC light */
}
[data-theme="dark"] .vs-seat-listing:not(.vs-seat-listing--highlight)::after { border-color: var(--vs-gray-500); }   /* #474B5E — fixed-ramp needs the explicit dark override */
.vs-seat-listing__zone {                            /* left map-zone indicator — ON TOP of the border frame (z:2) */
  position: absolute; left: 0; top: 0; bottom: 0; z-index: 2;
  width: 8px;                                       /* component-locked — source 8px left slot */
  background: var(--vs-seat-zone, var(--vs-color-outline));   /* set per instance to a --vs-map-* */
}
.vs-seat-listing__body {
  flex: 1 1 auto; min-width: 0;
  display: flex; gap: var(--vs-space-md);           /* 12 — media → content */
  padding: var(--vs-space-sm);                      /* 8 */
  padding-left: calc(8px + var(--vs-space-sm));     /* clear the 8px zone rail */
}
.vs-seat-listing__media {
  position: relative;
  flex: 0 0 90px;
  width: 90px; height: 90px;                        /* component-locked — source 90×90 */
  border-radius: var(--vs-radius-sm);               /* 8 */
  overflow: hidden;
  background: var(--vs-color-surface-dim);          /* no-image placeholder — distinct from the focus surface-container */
}
.vs-seat-listing__media img { width: 100%; height: 100%; object-fit: cover; display: block; }
.vs-seat-listing__viewed {                          /* overlay pill, top-left of thumb (inset clears the 8px corner) */
  position: absolute; top: var(--vs-space-xs); left: var(--vs-space-xs);
  padding: var(--vs-space-2xs) var(--vs-space-xs);
  background: var(--vs-white-75);                   /* semi-transparent white on light */
  color: var(--vs-color-on-surface);                /* navy on light → white on dark (flips) */
  border-radius: var(--vs-radius-full);
  font-family: var(--t-family);
  font-size: var(--t-detail-size);                  /* 12 */
  font-weight: var(--t-detail-w-med);
  line-height: 1;
}
[data-theme="dark"] .vs-seat-listing__viewed { background: var(--vs-dark-75); }   /* #04092C @ 75% on dark */
.vs-seat-listing__content {
  flex: 1 1 auto; min-width: 0;
  display: flex; flex-direction: column; justify-content: center;
  gap: 0;                                           /* no vertical space between title / meta / badges / low-price */
}
.vs-seat-listing__title {                           /* minor (14) Regular */
  font-family: var(--t-family);
  font-size: var(--t-minor-size); font-weight: var(--t-minor-w);
  line-height: var(--t-minor-lh); color: var(--vs-color-on-surface);
}
.vs-seat-listing__meta {                            /* detail (12) Regular */
  font-family: var(--t-family);
  font-size: var(--t-detail-size); line-height: var(--t-detail-lh);
  color: var(--vs-color-on-surface-2);
}
.vs-seat-listing__badges { display: inline-flex; gap: 0; align-items: center; }   /* trust icons flush — no space between them */
.vs-seat-listing__badges svg { width: 16px; height: 16px; display: block; }
/* Trust icons theme-flip (icon paths use currentColor):
   Instant = on-success-container (#008442) light → green-400 (#4AC76D) dark;
   Super Seller = on-primary-container (#003B90) light → teal-400 (#13BDC3) dark. */
.vs-si-badge--instant { color: var(--vs-color-on-success-container); }
.vs-si-badge--seller  { color: var(--vs-color-on-primary-container); }
[data-theme="dark"] .vs-si-badge--instant { color: var(--vs-green-400); }
[data-theme="dark"] .vs-si-badge--seller  { color: var(--vs-teal-400); }
.vs-seat-listing__lowprice {                        /* detail (12) Medium */
  font-family: var(--t-family);
  font-size: var(--t-detail-size); font-weight: var(--t-detail-w-med);
  line-height: var(--t-detail-lh); color: var(--vs-color-success);   /* green */
}
.vs-seat-listing__trailing {
  flex: 0 0 auto;
  display: flex; flex-direction: column; align-items: flex-end; justify-content: center;
  gap: var(--vs-space-2xs); text-align: right;
}
.vs-seat-listing__fees {                            /* "Fees Incl." + struck price — detail (12) Regular */
  font-family: var(--t-family);
  font-size: var(--t-detail-size); line-height: var(--t-detail-lh);
  color: var(--vs-color-on-surface-2);
}
.vs-seat-listing__fees s { text-decoration: line-through; }
.vs-seat-listing__price {                           /* "$4,854 CAD" — minor (14) Bold (incl. CAD = Canadian dollars) */
  font-family: var(--t-family);
  font-size: var(--t-minor-size); font-weight: var(--t-minor-w-bold);
  line-height: var(--t-minor-lh); color: var(--vs-color-on-surface);
}
.vs-seat-listing__unit {                            /* "ea" — detail (12) Medium */
  font-size: var(--t-detail-size); font-weight: var(--t-detail-w-med);
  line-height: var(--t-detail-lh);
  color: var(--vs-color-on-surface-2);
}
/* States — highlight (selected/best) is a 2px brand-gradient FRAME on ::after,
   BELOW the zone indicator (zone rail z:2 covers it on the left). Hover + Focus
   are a BACKGROUND CHANGE ONLY (no outline) — per source. A highlighted card
   that's also focused shows the gradient frame + the surface-container bg. */
.vs-seat-listing:hover,
.vs-seat-listing--focused,
.vs-seat-listing:focus-visible { background: var(--vs-color-surface-container); }
.vs-seat-listing--highlight::after {
  border: 2px solid transparent;
  background: var(--vs-gradient-highlight) border-box;   /* gradient only in the 2px border (mask cuts the interior) */
  -webkit-mask: linear-gradient(black 0 0) padding-box, linear-gradient(black 0 0);
          mask: linear-gradient(black 0 0) padding-box, linear-gradient(black 0 0);
  -webkit-mask-composite: xor;
          mask-composite: exclude;
}
```

## 10. Accessibility

- The card is a link/button; accessible name composes title + price + deal tier. `<a>` is natively focusable; focus is shown as a **background change** (`--vs-color-surface-container`), **not** an outline ring — confirm this meets your keyboard-focus visibility bar (the bg shift is the sole focus cue).
- Zone rail + trust badges are `aria-hidden` (decorative); the zone is conveyed by the section header text, not color alone. *(As shipped, the demo additionally puts an `aria-label` naming the trust signals — e.g. `aria-label="Instant delivery, Super seller"` — on the `__badges` container while hiding the SVGs; flagged for reconciliation with the "decorative" prose.)*
- Strikethrough original price uses `<s>`; consider an `aria-label` on the price spelling out current + struck values.
- Dark contrast is evaluated on `--vs-color-surface` `#101435` (the card's own background), not the page canvas.
- No motion of its own — no reduced-motion behavior to specify.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (section name, row/qty, prices, currency code, score/tier via `deal-score.md`, zone token, seatview image, and the presence of Viewed / badges / low-price / fees / tag), and modifier selection from §4.
> **You may NOT change:** class names, DOM structure, token bindings, states (focus = background-only, no ring), dimensions (8px rail, 90×90 media, 16px icons), z-order (zone rail above the border/highlight frame), the dark `--vs-gray-500` border override, or the §8 fixed literals and copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Resolved decisions

1. **Highlight.** 2px `--vs-gradient-highlight` frame on `::after`, **below the zone indicator** (z:1 under the zone's z:2). Direction **90° L→R, source-confirmed** — the source highlight gradients are horizontal (`x1→x2`, constant `y`), `#374EF3 → #F33FC0`. Not diagonal.
2. **Type (per Vince).** Title minor (14)/Reg · Meta detail (12)/Reg · Low Price detail (12)/Med · Fees detail (12)/Reg · Price minor (14)/Bold (holds "$4,854 CAD") · "ea" detail (12)/Med · Viewed detail (12)/Med.
3. **Trust badges.** `iconInstantTicket` + `iconSuperSeller`, `currentColor`, theme-flipped (see §5 trust-badge logic).
4. **Focus.** Background change only, no outline (see §10 for the keyboard-visibility caveat).
5. **Card radius (per Vince, June 25 2026): `--vs-radius-xs` (4)**, not 12. **Map-zone rail: 8px, source-confirmed** — deep-measured at 1:1 scale (anchored by the 90px thumbnail), the rail slot is exactly 8.0px with the card body/border starting at its right edge.

## Changelog

- **v1.2 (June 2026)** — Highlight → 2px `--vs-gradient-highlight` frame **below the zone rail** (z-ordered `::after`). Trust icons → `currentColor` + theme-flip (light on-success/on-primary-container, dark green/teal). Viewed pill → `--vs-white-75` / `--vs-dark-75`, ink flips. Type per Vince (title minor/Reg, meta+low-price+fees+ea+viewed detail, price minor/Bold; "$X CAD" together, "ea" split). Focus → **background change, no outline**. Content + badges → `gap: 0`. No-image media → `--vs-color-surface-dim` (distinct from focus bg). Base `.vs-tag-deal` gap → 2px. **Tokens added to `color-tokens.md`:** `--vs-white-75`, `--vs-dark-75`, `--vs-highlight-from/to`, `--vs-gradient-highlight`.
- **v1.1 (June 2026)** — Added the **map-zone left rail** (`--vs-map-*`, shared web+mobile), **seatview** image in the thumbnail, **highlight + focus states** (+ interaction), repositioned the Viewed pill. Corrected the border direction (#D3D3DC light / #474B5E dark — earlier rev had it reversed).
- **v1.0 (June 2026)** — Initial. Source-faithful card; reuses Deal Score tag.
