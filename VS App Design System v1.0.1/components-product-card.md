# Product Card (App)

**Platform:** APP · **Category:** Cards & Lists · image-led card
**Status:** SOLIDIFIED — v1.0 (June 2026) + July 2026 live-app correction pass · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Cards & Lists → Product Card *(Scrim treatment also live on Screens → Profile → "Your Favorites")*
**Composes:** Tag — Indigo Contained price chip + semantic event tag (`components-tags-chips.md`) · shared favorite/source badge `.vs-fav-badge` (`components-list-items.md`) · `iconUser` registry glyph in the avatar slot (`icons.md`) · performer imagery via `shared/performer-images.md`
**Composed by:** Performer Card (reuses `.vs-pcard__fav` + `--scrim`, `components-performer-card.md`) · Profile screen favorite tiles (`screen-profile.md`) · Shop screen rails (`screen-shop.md`)

> An image-led, tappable product tile — image + favorite toggle + caption (name / date · time / venue / price + event tag). It is NOT a promo cell (that's Marketing Cards, `components-marketing-cards.md`), not the Trending-rail hero (`components-performer-card.md`), and not the semantic notice Card (`components-card.md`) — pick via the component-selection guide, `00-INDEX.md` §1.5.

> All values use VS design tokens. Raw hex appears only in documentation tables.

---

## 1. Purpose & where used

Presents one event/production as a tappable product in grids, rails, and carousels (e.g. the **Just Added** carousel, the 2-up shop grid). The **Scrim** treatment serves favorite tiles (Profile "Your Favorites"). Covers: two attached caption treatments (Transparent · Overlay) + the Scrim overlay treatment · Favorite toggle · 3 aspect ratios · optional avatar group.

## 2. Anatomy

```
┌───────────────────────────┐
│  [ image ]          (♡)   │  ← .vs-pcard__media + .vs-pcard__fav (top-right, 8px inset)
│                           │
└───────────────────────────┘
  Production Name can be up     ← .vs-pcard__name   (≤2 lines, bold, clamp)
  to 2 lines. Truncate with…
  Mon Sep 18 • 7:30 PM          ← .vs-pcard__meta   (date Indigo · time on-surface)
  Venue Name                    ← .vs-pcard__venue  (on-surface-2 · single line, truncates)
  [From $100]  [Presale]        ← .vs-pcard__tags   (Indigo price Tag · semantic event Tag — Cobalt for Presale/Just Released; omitted entirely when the event isn't newly listed)
```

All treatments share this anatomy; they differ only in how the caption is surfaced (§4). **Scrim** shows the `__name` only (no `__meta`/`__venue`/`__tags`). An optional **avatar group** (`.vs-pcard__avatars`, §4.3) can join the caption as a social-proof element.

## 3. Dimensions & tokens

### 3.1 Geometry & motion

| Property | Token | Resolves | Note |
|---|---|---|---|
| Image radius (Transparent · Overlay) | `--vs-radius-sm` | 8px, top corners only | Bottom square — meets the caption (source-faithful) |
| Image radius (Scrim) | `--vs-radius-sm` | 8px, all four corners | Caption overlays the image |
| Caption radius | `--vs-radius-sm` | 8px, bottom corners only | Top square (meets image) |
| Favorite button | 32 × 32 /* component-locked */ | — | Visual size, measured from the live app (July 2026) — **canonical for EVERY favorite toggle in the system**; the 48px tap target comes from the surrounding media hit area |
| Favorite shape | `--vs-radius-full` | circle | — |
| Favorite inset | `--vs-space-sm` | 8px | From top & right of media |
| Favorite icon | 16 × 16 · 1.6px stroke /* component-locked */ | — | Heart glyph (§9) |
| Caption padding (Transparent) | 6px /* component-locked */ | — | Around the whole caption+tag lockup (Vince Jul 2026; off the 8-grid by request) |
| Caption padding (Overlay · Scrim) | `--vs-space-md` | 12px | All sides |
| Caption line rhythm | 0 | — | No space between caption lines or before the tag row (Vince, Jul 2026) — lines stack tight |
| Tag gap | `--vs-space-sm` | 8px | Price chip → event tag |
| Favorite motion | `--vs-duration-fast` · `--vs-ease-standard` | — | Background + transform transitions |

### 3.2 Typography

| Element | Token | Resolves to | Color token |
|---|---|---|---|
| Production Name | `--t-minor-size` / `--t-minor-w-bold` / `--t-minor-lh` / `--t-minor-ls-bold` | 14px / 700 (stepped down one scale step, Vince Jul 2026) | `--vs-color-on-surface` |
| Date | `--t-detail-size` / `--t-detail-w-med` | 12px / 500 (stepped down one step, Vince Jul 2026) | `--vs-color-tag-indigo-label` |
| Time | `--t-detail-size` | 12px / 400 | `--vs-color-on-surface` |
| Venue | `--t-detail-size` | 12px / 400 (stepped down one step) | `--vs-color-on-surface-2` — **single line, truncates with ellipsis** |
| Price chip / Event tag | — | (Tag component, `--t-detail` 12/500) | (Tag tokens) |

The Production Name clamps to **2 lines** (`-webkit-line-clamp: 2`) then truncates with an ellipsis. The **Venue is a single line** (`white-space:nowrap; text-overflow:ellipsis`) — it never wraps; overflow truncates.

**Row height.** Cards match height within a row. The caption is `flex: 1 1 auto`, so in a stretching container (e.g. the 2-up `.vs-shop__grid`) the shorter card's caption fills to the row height and the tint panels **bottom-align** — a 1-line-name card no longer floats a short panel next to a 2-line-name card. Caption content stays top-aligned; the extra space sits at the bottom of the panel. (In a non-stretching row, e.g. the flex-start specimen grid, cards keep their natural heights.)

### 3.3 Color — favorite toggle (rendered over the image → photo-context, theme-independent)

| State | Background | Heart |
|---|---|---|
| Off | `--vs-white-50` (white @ 50%) | Outline, `--vs-dark` (`#04092C`), 1.6px stroke |
| On | `--vs-color-secondary` (Magenta `#CE3197`) | Filled, `--vs-white` |

Magenta-On is the brand-expression choice (consistent with the pulse-dot decision, Q4).

### 3.4 Color — caption (theme-resolved)

| Element | Light | Dark |
|---|---|---|
| Card surface (Transparent) | `--vs-dark-10` (navy @10%) | `--vs-white-10` (white @10%) |
| Caption panel (Overlay) | `--vs-color-surface-container` `#EFEFF6` | `--vs-color-surface-dim` `#04092C` (source-faithful deeper inset) |
| Scrim (Scrim treatment) | `linear-gradient(to top, --vs-dark-75, transparent)` — theme-independent | same (name `--vs-white`) |
| Name / time | `--vs-color-on-surface` `#04092C` | white |
| Date | `--vs-color-tag-indigo-label` `#312784` (indigo-500) | `#9B83F7` (indigo-325) |
| Venue | `--vs-color-on-surface-2` `#474B5E` | white @ 70% |
| Price chip | Indigo Tag — `indigo-200` bg / `indigo-600` text | `indigo-300` bg / `indigo-600` text |
| Event tag (Presale / Just Released) | Cobalt Tag — `cobalt-100` bg / `cobalt-600` text | `cobalt` @ 25% bg / `cobalt-200` text |

**Dark-mode contrast** is evaluated against the surface the card sits on, per the tag contrast rule (Vince, June 1 2026).

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Transparent (default) | `vs-pcard` | — | Default caption treatment (§4.1) |
| Overlay | `vs-pcard--overlay` | Caption on a contained panel | Busy/photographic backgrounds (§4.1) |
| Scrim | `vs-pcard--scrim` | Name-only caption over the image on a gradient scrim | Favorite tiles (§4.1) |
| 4:5 portrait | `vs-pcard--ratio-4-5` | `aspect-ratio: 4 / 5` | Portrait imagery only (§4.2) |
| 16:9 landscape | `vs-pcard--ratio-16-9` | `aspect-ratio: 16 / 9` | Landscape imagery / compact rails (§4.2) |
| Favorite photo-context | `vs-pcard__fav--scrim` | Dark scrim circle (`--vs-dark-50`) + white heart | Favorite over dark imagery (Performer Card) |
| Avatar group | `vs-pcard__avatars` | Optional social-proof caption element | Only cards carrying attendee/social data (§4.3) |

### 4.1 Caption treatments

The Product Card ships in three caption treatments. The image, favorite toggle, and caption content are identical — only the caption's surface and corner-rounding change.

| | **Transparent** (default) | **Overlay** | **Scrim** |
|---|---|---|---|
| Class | `.vs-pcard` | `.vs-pcard--overlay` | `.vs-pcard--scrim` |
| Caption surface | Translucent tint — navy @10% (light) / white @10% (dark); see-through | `--vs-color-surface-container` panel (light) / `--vs-color-surface-dim` (dark) attached beneath the image | **Over the image** on a bottom gradient scrim (`linear-gradient(to top, --vs-dark-75, transparent)`) — theme-independent; name white |
| Image corners | Top two rounded (8px); bottom square (meets caption) | Top two rounded (8px); bottom square (meets panel) | All four rounded (8px) — caption overlays |
| Caption corners | Bottom two rounded (8px); top square (meets image) | Bottom two rounded (8px); top square (meets image) | Bottom two rounded (over the image) |
| Caption padding | 6px /* component-locked */ all sides (Vince Jul 2026) | `--vs-space-md` (12px) all sides | `--vs-space-md` (12px) all sides |
| When to use | Default. Caption on a translucent tint panel meeting the squared image bottom; light footprint; best in dense grids and carousels. | When the card sits on a busy or photographic background and the caption needs its own contained surface for legibility. | **Favorite tiles** (Profile "Your Favorites") — name overlaid on the image with just the favorite heart; no meta/venue/tags. Typically `--ratio-16-9`. |

All three treatments support the aspect ratios and the favorite toggle. **Scrim** shows the `__name` only (no `__meta`/`__venue`/`__tags`), white over the scrim; the favorite heart keeps its photo-context colors.

### 4.2 Aspect ratios

| Ratio | Modifier | `aspect-ratio` | Use when |
|---|---|---|---|
| **1:1 (default)** | — (none) | `1 / 1` | **Always, unless a specific content or layout reason justifies otherwise.** Balanced footprint; consistent rhythm across grids and carousels; the canonical Product Card. |
| 4:5 portrait | `--ratio-4-5` | `4 / 5` | Only for portrait-oriented imagery (single-performer shots, poster art) in a layout with vertical room — e.g. a featured rail. Taller footprint; use sparingly. |
| 16:9 landscape | `--ratio-16-9` | `16 / 9` | Only for landscape imagery (wide stage / venue shots) or compact horizontal rails where vertical space is constrained. |

**Default rule.** The **1:1 card is the default** and should be used in the absence of a deliberate reason to do otherwise. `4:5` and `16:9` are exceptions, chosen only when the image content or the surrounding layout genuinely calls for them — not for visual variety alone. Do **not** mix aspect ratios within a single rail or grid; pick one ratio per surface so the listing keeps a consistent rhythm.

> The source also draws a ~5:4 frame (240×192). It is deferred pending intent (the source's fixed-aspect sheet labels it "3:4", which the geometry does not match).

### 4.3 Avatar group (optional social-proof element)

An overlapping stack of small circular avatars used as a caption element for social proof ("who's going"). Optional — used only on cards that carry attendee/social data; most cards omit it.

**Anatomy:** `.vs-pcard__avatars` (row) › one or more `.vs-pcard__avatar` (32×32 circle) + a trailing `.vs-pcard__avatar-count` ("+N going"). Each avatar holds a **photo** (`<img>`), a **person glyph** (`iconUser`, white), or an **initial** letter (white). An optional **favorite / import-source badge** — the shared **`.vs-fav-badge`** (`--spotify` / `--apple` / `--amazon` / `--favorite`, see `components-list-items.md`) — sits top-right when the artist is a favorite.

| Part | Property | Token / value |
|---|---|---|
| Avatar | size | 32 × 32 (*component-locked* — source 31, snapped to the 8-grid) · `--vs-radius-full` |
| Avatar | fill / ink | `--vs-indigo-400` (`#5D50CB`) background · `--vs-white` glyph/initial |
| Separator ring | 2px | `box-shadow: 0 0 0 2px var(--vs-color-surface)` — theme-aware ring so avatars read as cut-out (source draws white; surface generalises it to dark) |
| Overlap | −8px | `.vs-pcard__avatar + .vs-pcard__avatar { margin-left: -8px }` |
| Favorite badge | 12 × 12 | shared **`.vs-fav-badge`** (Spotify / Apple Music / Amazon Music / plain favorite), absolute top-right; dynamic — only when favorited. See `components-list-items.md` |
| Count | type | `--t-detail-*` · `--vs-color-on-surface-2` · `--vs-space-sm` left margin |

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| Favorite Off → On | Click/tap | Toggles `aria-pressed`; background swaps white-50 → magenta, heart swaps outline → filled-white; `aria-label` updates. |
| Favorite pressed | `:active` | `transform: scale(0.92)`. |
| Favorite focus | `:focus-visible` | 2px `--vs-color-outline-focus` outline at 2px offset. |
| Card press / nav | Tap anywhere on card | Card is a link/article; tap target is the whole card (favorite stops propagation in production). |

Motion: favorite transitions use `--vs-duration-fast` + `--vs-ease-standard`. Theme flips resolve via `[data-theme]` (Approach A) — never side-by-side markup.

## 6. Rules — do / don't

- **Reuse — the card does not re-spec its tags.** The price chip **is** the Indigo Contained **Tag** (`vs-tag vs-tag--indigo`). The **event tag is a semantic Tag** — its family reflects the label's meaning (success / error / warning / info / time-limited …), **not** a fixed neutral. Today the only event labels in use are the **Time-Limited** pair **"Presale"** and **"Just Released"**, which render as the **Cobalt** Tag (`vs-tag vs-tag--cobalt`, monochromatic cobalt — the app counterpart to the web indigo + magenta-dot Time-Limited badge). See `components-tags-chips.md`.
- **Indigo accents are source-faithful (Vince, June 2026).** The source is pre-Cobalt. The Q2-A rebrand applies to interactive **fills** (Chips/Buttons/Inputs); it leaves the Product Card's structure untouched. The price-chip Indigo and the date-text Indigo therefore stay Indigo, consistent with the "Tags keep their Indigo family" decision.
- **One ratio per surface** — never mix aspect ratios within a rail or grid (§4.2).
- **Images are sized by the container.** Production cards use a real `<img>` — `width:100%; height:100%; object-fit:cover; display:block`. Never rely on intrinsic size — a `w_156`+`dpr_auto` Cloudinary asset renders 300px+ intrinsically and blows out of the media box.
- **The favorite toggle geometry is system-canonical** (32px circle / 16px glyph) — reuse it wherever a favorite appears; never re-derive per surface.
- **When NOT to use:** brand/campaign promo → Marketing Cards (`components-marketing-cards.md`); Trending-rail hero → Performer Card (`components-performer-card.md`); semantic notice/content card → Card (`components-card.md`). Selection guide: `00-INDEX.md` §1.5.
- Platform boundary: this spec is app-only; the nearest web equivalent is `components-cards.md` (web package).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| `__media img` | Real VS performer/production photo | `shared/performer-images.md` — catalog-first, scrape-and-append on a miss; full Cloudinary **face-crop conditional contract**; only `w_`/`h_` vary per placement; never a hand-typed or hardcoded URL. Varied sets on dense layouts. | `object-fit: cover`, sized by container | Media box shows `--vs-color-surface-container` while loading / on image fail |
| `__name` | Production/event name | Listing data, rendered as-received | Clamps to **2 lines**, then ellipsis (full text stays in the DOM). Scrim treatment: name is the only caption content | Required — never render a captionless card |
| `__date` | Event date | Listing data — demo pattern "Mon Sep 18" | Single line within `__meta` | Omit `__meta` row only if no date exists |
| `__time` | Event time | Listing data — demo pattern "7:30 PM" | Single line within `__meta` | — |
| `__sep` | "•" separator | Static glyph between date and time | — | — |
| `__venue` | Venue name | Listing data, as-received | **Single line** — `nowrap` + ellipsis; never wraps | Omit row if no venue |
| Price chip | Get-in price, "From $X" | Live listing data — never invented. Indigo Contained Tag | Tag row wraps (`flex-wrap`) | A card for an event listed a while shows the **get-in price only** (no event tag) |
| Event tag | "Presale" / "Just Released" | Semantic Tag — rules below | Tag row wraps | **Omitted entirely** when the event isn't newly listed |
| Favorite toggle | `aria-pressed` state + `aria-label` | User favorite state | — | Defaults Off |
| Avatar group | Photos / `iconUser` glyph / initials + "+N going" count; `.vs-fav-badge` per avatar | Attendee/social data; badge only when the artist is favorited (dynamic) | Overlap stack, count trails | Omit the whole group when no social data — most cards omit it |

**What NEVER varies:** class names, DOM order, favorite geometry, tag components, corner-rounding, caption padding.

### Event tag — rules

- **Semantic color.** The event tag's family follows the color system's meaning (success / error / warning / info / time-limited), not a fixed neutral. It is never defaulted to the Inverse/neutral tag.
- **Restricted labels (current).** Only **"Presale"** and **"Just Released"** are in use for now — both are **Time-Limited** and render as the **Cobalt** Tag (`vs-tag vs-tag--cobalt`).
- **When it appears.** Only cards for **newly-listed** events carry an event tag (e.g. every card in the **Just Added** carousel). A card for an event that has been listed for a while receives **no event tag** — it shows the **get-in price only**.

## 8. Copy & voice

The card is a data-display component — its text renders listing data verbatim; generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know).

| Text slot | Case rule |
|---|---|
| Production name / venue | As-received from listing data — no case transform, never rewritten or abbreviated by hand (truncation is visual only) |
| Date · time | As shown in the demo — "Mon Sep 18" · "7:30 PM" pattern |
| Price chip | "From $X" — exact get-in price from live listing data, never invented |
| Event tag | Exactly **"Presale"** or **"Just Released"** (Title Case, verbatim) — no synonyms or new labels without a system decision (§7) |
| Favorite `aria-label` | "Add to favorites" (Off) → state-dependent remove label, e.g. "Remove Andrea Bocelli from favorites" (On) |
| Avatar count | "+N going" |

Connotation: the event tag is an **In-the-Know** signal — a factual freshness marker ("just listed"), never pushy urgency copy.

## 9. Reference markup & CSS

### Transparent (default)

```html
<article class="vs-pcard">
  <div class="vs-pcard__media">
    <img src="…" alt="…">
    <button class="vs-pcard__fav" type="button" aria-pressed="false" aria-label="Add to favorites">
      <svg class="vs-pcard__heart-off" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 17.2l-1-0.9C5.1 12.8 2.6 10.5 2.6 7.7c0-2.2 1.8-4 4-4 1.3 0 2.5 0.6 3.4 1.6 0.9-1 2.1-1.6 3.4-1.6 2.2 0 4 1.8 4 4 0 2.8-2.5 5.1-6.4 8.6l-1 0.9z"/></svg>
      <svg class="vs-pcard__heart-on"  viewBox="0 0 20 20" aria-hidden="true"><path d="M10 17.2l-1-0.9C5.1 12.8 2.6 10.5 2.6 7.7c0-2.2 1.8-4 4-4 1.3 0 2.5 0.6 3.4 1.6 0.9-1 2.1-1.6 3.4-1.6 2.2 0 4 1.8 4 4 0 2.8-2.5 5.1-6.4 8.6l-1 0.9z"/></svg>
    </button>
  </div>
  <div class="vs-pcard__caption">
    <h3 class="vs-pcard__name">Production Name…</h3>
    <p class="vs-pcard__meta">
      <span class="vs-pcard__date">Mon Sep 18</span>
      <span class="vs-pcard__sep">•</span>
      <span class="vs-pcard__time">7:30 PM</span>
    </p>
    <p class="vs-pcard__venue">Venue Name</p>
    <div class="vs-pcard__tags">
      <span class="vs-tag vs-tag--indigo">From $100</span>   <!-- reuse: Indigo Tag -->
      <span class="vs-tag vs-tag--cobalt">Just Released</span> <!-- semantic event Tag (Time-Limited = Cobalt); OMIT entirely unless the event is newly listed -->
    </div>
  </div>
</article>
```

> The heart path above is the canonical favorite glyph, byte-identical to the demo **and to the registry icon `assets/icons/iconHeart.svg`** (promoted to the registry July 2026 — logic in `icons.md` §2.3). Off and On inline the **same path**: Off renders it stroked/unfilled, On fills it via CSS recolor (a sanctioned Solid use, `icons.md` §1.2) — there is no separate filled asset. Aspect-ratio modifiers stack on the root: `vs-pcard--ratio-4-5` · `vs-pcard--ratio-16-9`.

### Overlay

Same DOM — add the treatment modifier:

```html
<article class="vs-pcard vs-pcard--overlay">
  <!-- media + fav + caption identical to the Transparent block above -->
</article>
```

### Scrim (favorite tile — name only)

```html
<article class="vs-pcard vs-pcard--scrim vs-pcard--ratio-16-9">
  <div class="vs-pcard__media">
    <img src="…" alt="…">
    <button class="vs-pcard__fav" type="button" aria-pressed="true" aria-label="Remove Production Name from favorites">
      <svg class="vs-pcard__heart-off" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 17.2l-1-0.9C5.1 12.8 2.6 10.5 2.6 7.7c0-2.2 1.8-4 4-4 1.3 0 2.5 0.6 3.4 1.6 0.9-1 2.1-1.6 3.4-1.6 2.2 0 4 1.8 4 4 0 2.8-2.5 5.1-6.4 8.6l-1 0.9z"/></svg>
      <svg class="vs-pcard__heart-on"  viewBox="0 0 20 20" aria-hidden="true"><path d="M10 17.2l-1-0.9C5.1 12.8 2.6 10.5 2.6 7.7c0-2.2 1.8-4 4-4 1.3 0 2.5 0.6 3.4 1.6 0.9-1 2.1-1.6 3.4-1.6 2.2 0 4 1.8 4 4 0 2.8-2.5 5.1-6.4 8.6l-1 0.9z"/></svg>
    </button>
  </div>
  <div class="vs-pcard__caption">
    <h3 class="vs-pcard__name">Production Name</h3>
  </div>
</article>
```

### Avatar group (optional caption element)

```html
<div class="vs-pcard__avatars" role="img" aria-label="42 people going, including friends verified on Spotify">
  <span class="vs-pcard__avatar"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14.5 8C14.5 7.33696 14.2366 6.70107 13.7678 6.23223C13.2989 5.76339 12.663 5.5 12 5.5C11.337 5.5 10.7011 5.76339 10.2322 6.23223C9.76339 6.70107 9.5 7.33696 9.5 8C9.5 8.66304 9.76339 9.29893 10.2322 9.76777C10.7011 10.2366 11.337 10.5 12 10.5C12.663 10.5 13.2989 10.2366 13.7678 9.76777C14.2366 9.29893 14.5 8.66304 14.5 8ZM8 8C8 6.93913 8.42143 5.92172 9.17157 5.17157C9.92172 4.42143 10.9391 4 12 4C13.0609 4 14.0783 4.42143 14.8284 5.17157C15.5786 5.92172 16 6.93913 16 8C16 9.06087 15.5786 10.0783 14.8284 10.8284C14.0783 11.5786 13.0609 12 12 12C10.9391 12 9.92172 11.5786 9.17157 10.8284C8.42143 10.0783 8 9.06087 8 8ZM6.54062 18.5H17.4594C17.1813 16.5219 15.4813 15 13.4281 15H10.5719C8.51875 15 6.81875 16.5219 6.54062 18.5ZM5 19.0719C5 15.9937 7.49375 13.5 10.5719 13.5H13.4281C16.5063 13.5 19 15.9937 19 19.0719C19 19.5844 18.5844 20 18.0719 20H5.92813C5.41563 20 5 19.5844 5 19.0719Z" fill="currentColor"/></svg><span class="vs-fav-badge vs-fav-badge--spotify" role="img" aria-label="Favorited — imported from Spotify"></span></span>
  <span class="vs-pcard__avatar"><span class="vs-pcard__avatar-initial">J</span></span>
  <span class="vs-pcard__avatar-count">+42 going</span>
</div>
```

### Reference CSS

Every rule is token-bound; the only hardcoded values are the component-locked favorite geometry (32×32 visual, 16px icon, 1.6px stroke — measured from the live app, July 2026, and canonical for every favorite toggle in the system; the 48px tap target comes from the surrounding media hit area) and the aspect-ratio fractions.

```css
.vs-pcard {
  display: flex;
  flex-direction: column;
  width: 100%;
  font-family: var(--t-family);
  background: transparent;
}

/* — Media + aspect ratios — */
.vs-pcard__media {
  position: relative;
  aspect-ratio: 1 / 1;                       /* default 1:1 */
  flex: 0 0 auto;                            /* pin the square — the caption's flex:1 growth must never squish the image (WebKit); every card's image stays identical */
  border-radius: var(--vs-radius-sm) var(--vs-radius-sm) 0 0;   /* 8px top only — bottom squared to meet the caption (source-faithful) */
  overflow: hidden;
  background: var(--vs-color-surface-container);
}
.vs-pcard--ratio-4-5  .vs-pcard__media { aspect-ratio: 4 / 5; }
.vs-pcard--ratio-16-9 .vs-pcard__media { aspect-ratio: 16 / 9; }
.vs-pcard__media img { width: 100%; height: 100%; object-fit: cover; display: block; }

/* — Favorite toggle (over media → photo-context colors, theme-independent) — */
.vs-pcard__fav {
  position: absolute;
  top: var(--vs-space-sm); right: var(--vs-space-sm);   /* 8px inset */
  width: 32px; height: 32px;                 /* visual size — measured from the live app (July 2026); canonical for EVERY favorite toggle. 48px tap target = media hit area. */
  border: 0; padding: 0; margin: 0;
  border-radius: var(--vs-radius-full);
  background: var(--vs-white-50);            /* white @ 50% — Off */
  display: grid; place-items: center;
  cursor: pointer;
  transition: background var(--vs-duration-fast) var(--vs-ease-standard),
              transform  var(--vs-duration-fast) var(--vs-ease-standard);
}
.vs-pcard__fav svg { width: 16px; height: 16px; display: block; }
.vs-pcard__fav .vs-pcard__heart-on  { display: none; }
.vs-pcard__fav .vs-pcard__heart-off { display: block; fill: none; stroke: var(--vs-dark); stroke-width: 1.6px; }
.vs-pcard__fav:active { transform: scale(0.92); }
.vs-pcard__fav:focus-visible { outline: 2px solid var(--vs-color-outline-focus); outline-offset: 2px; }
.vs-pcard__fav[aria-pressed="true"] { background: var(--vs-color-secondary); }   /* magenta — On */
.vs-pcard__fav[aria-pressed="true"] .vs-pcard__heart-off { display: none; }
.vs-pcard__fav[aria-pressed="true"] .vs-pcard__heart-on  { display: block; fill: var(--vs-white); }

/* Photo-context treatment (Performer Card / dark imagery): dark scrim circle + white heart */
.vs-pcard__fav--scrim { background: var(--vs-dark-50); }
.vs-pcard__fav--scrim .vs-pcard__heart-off { stroke: var(--vs-white); }

/* — Caption — */
.vs-pcard__caption {
  display: flex;
  flex-direction: column;
  flex: 1 1 auto;                            /* fill the card so a row of cards matches height — tint panels bottom-align (content stays top) */
  min-width: 0;                              /* allow the single-line venue to truncate instead of widening the card in a grid */
  gap: 0;                                    /* no space between caption lines (Vince Jul 2026) */
  padding: 6px;                              /* component-locked: 6px around the caption+tag lockup (Vince Jul 2026) */
  background: var(--vs-dark-10);             /* navy @10% — see-through tint (light) */
  border-radius: 0 0 var(--vs-radius-sm) var(--vs-radius-sm);
}
[data-theme="dark"] .vs-pcard__caption { background: var(--vs-white-10); }   /* white @10% on the dark surface */
.vs-pcard__name {
  margin: 0;
  font-size: var(--t-minor-size);            /* stepped down one step (body → minor) — Vince Jul 2026 */
  font-weight: var(--t-minor-w-bold);
  line-height: var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls-bold);
  color: var(--vs-color-on-surface);
  display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
}
.vs-pcard__meta  { margin: 0; font-size: var(--t-detail-size); line-height: var(--t-detail-lh); color: var(--vs-color-on-surface); }   /* minor → detail (Vince Jul 2026) */
.vs-pcard__date  { font-weight: var(--t-detail-w-med); color: var(--vs-color-tag-indigo-label); }  /* indigo-500 light / indigo-325 dark */
.vs-pcard__sep   { color: var(--vs-color-on-surface-3); margin: 0 var(--vs-space-2xs); }
.vs-pcard__venue { margin: 0; font-size: var(--t-detail-size); line-height: var(--t-detail-lh); color: var(--vs-color-on-surface-2);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }   /* single line — truncate overflow with ellipsis */
.vs-pcard__tags  { display: flex; flex-wrap: wrap; gap: var(--vs-space-sm); margin-top: 0; }   /* no space above the tag row (Vince Jul 2026) */

/* — Overlay treatment — */
.vs-pcard--overlay .vs-pcard__media   { border-radius: var(--vs-radius-sm) var(--vs-radius-sm) 0 0; }
.vs-pcard--overlay .vs-pcard__caption {
  background: var(--vs-color-surface-container);   /* #EFEFF6 light */
  padding: var(--vs-space-md);                     /* 12px */
  border-radius: 0 0 var(--vs-radius-sm) var(--vs-radius-sm);
}
/* Source-faithful: dark overlay panel is the deeper #04092C inset, not #242947. */
[data-theme="dark"] .vs-pcard--overlay .vs-pcard__caption { background: var(--vs-color-surface-dim); }

/* — Scrim treatment — caption over the image on a gradient scrim (favorite tiles) — */
.vs-pcard--scrim { position: relative; }
.vs-pcard--scrim .vs-pcard__media { border-radius: var(--vs-radius-sm); }   /* all corners */
.vs-pcard--scrim .vs-pcard__caption {
  position: absolute; left: 0; right: 0; bottom: 0;
  padding: var(--vs-space-md);
  background: linear-gradient(to top, var(--vs-dark-75), transparent);       /* theme-independent scrim */
  border-radius: 0 0 var(--vs-radius-sm) var(--vs-radius-sm);
}
.vs-pcard--scrim .vs-pcard__name { color: var(--vs-white); }

/* — Avatar group (optional social-proof caption element) — */
.vs-pcard__avatars { display: flex; align-items: center; }
.vs-pcard__avatar {
  position: relative; flex: 0 0 auto; width: 32px; height: 32px;   /* component-locked */
  border-radius: var(--vs-radius-full);
  background: var(--vs-indigo-400); color: var(--vs-white);
  box-shadow: 0 0 0 2px var(--vs-color-surface);                   /* separator ring */
  display: grid; place-items: center;
}
.vs-pcard__avatar + .vs-pcard__avatar { margin-left: -8px; }       /* overlap */
.vs-pcard__avatar img { width: 100%; height: 100%; border-radius: var(--vs-radius-full); object-fit: cover; display: block; }
.vs-pcard__avatar > svg { width: 20px; height: 20px; display: block; }
.vs-pcard__avatar-initial { font-size: var(--t-minor-size); font-weight: var(--t-minor-w-bold); line-height: 1; }
.vs-pcard__avatar .vs-fav-badge { position: absolute; top: -1px; right: -1px; }   /* shared favorite/source badge, 12px */
.vs-pcard__avatar-count { margin-left: var(--vs-space-sm); font-size: var(--t-detail-size); line-height: var(--t-detail-lh); color: var(--vs-color-on-surface-2); }
```

> Demo only: the contact sheet fills `.vs-pcard__ph` with a shared performer photo via a `background-image` data URI. Production cards use a real `<img>` — which MUST be sized by the container: `.vs-pcard__ph img { width:100%; height:100%; object-fit:cover; display:block; }` (never rely on intrinsic size — a `w_156`+`dpr_auto` Cloudinary asset renders 300px+ intrinsically and blows out of the media box).

## 10. Accessibility

- Favorite is a real `<button>` with `aria-pressed` and a state-dependent `aria-label`; it sets `font`-independent SVG icons (no text reliance).
- Production Name uses `<h3>` for card-title semantics; truncation is visual only (full text remains in the DOM).
- Favorite focus ring meets the 2px / 2px-offset focus standard.
- Off-heart over a light photo region relies on the dark stroke for contrast; On-heart is white on magenta (AA on `#CE3197`). Dark-mode contrast is evaluated on `--vs-color-surface` `#101435`.
- The `.vs-pcard__avatars` row carries a single `role="img"` + summary `aria-label` (e.g. "42 people going…"); the decorative glyphs/badges are `aria-hidden`.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots, and variant selection from §4 (treatment · aspect ratio · optional avatar group).
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions, or copy-case rules — unless the task input directly specifies the change.
> **Icons:** registry SVGs from `assets/icons/` only, inlined complete and unmodified; the favorite heart is the registry icon `iconHeart` — inline the canonical path in §9 complete (it byte-matches `assets/icons/iconHeart.svg`); never redraw or substitute it.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Deferred (later pass)

- **Compact price tag** — the `$X +` price-only pill at 18px height.

---

## Superseded values (footnote — never build from this section)

- Favorite toggle **40 × 40 button / 20 × 20 icon** — pre-correction reading, superseded July 2026 by the canonical **32 × 32 / 16px glyph** (live-app correction pass; system-wide favorite geometry). Kept as revert insurance per Vince, July 6 2026.

