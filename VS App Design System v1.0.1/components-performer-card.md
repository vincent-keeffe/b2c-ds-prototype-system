# Performer Card (App)

**Platform:** APP · **Category:** Cards & Lists · rail hero card
**Status:** SOLIDIFIED — v1.1 (July 4 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Cards & Lists → Performer Card *(composed live on Screens → Shop → Trending Near You rail)*
**Composes:** Product Card favorite toggle `.vs-pcard__fav` + `--scrim` photo treatment (`components-product-card.md` §9 — the canonical heart glyph; compose, never redraw) · Tag — Indigo Contained get-in price `.vs-tag--indigo` (`components-tags-chips.md` Part A) · rides the snap rail `.vs-rail` (`components-rail.md`) · performer imagery via `shared/performer-images.md`
**Composed by:** Shop screen Trending Near You rail (`screen-shop.md`)

> The homepage **Trending rail hero card**: a **5:4 card whose image fills the whole card**, with the caption **overlaid on the bottom of the image** on a **semi-transparent surface panel** (light = white @75%, dark = navy @75%) — name, indigo date (+ "+ N Dates"), venue, and the **standard `.vs-tag--indigo` get-in price tag**. Favorite toggle top-right. It is NOT the grid/carousel product tile (`components-product-card.md` — caption attached below/beside the image) and not a promo cell (`components-marketing-cards.md`) — pick via the component-selection guide, `00-INDEX.md` §1.5.

> All values use VS design tokens. Raw hex appears only in documentation tables.

---

## 1. Purpose & where used

The hero card of the Shop screen's **Trending Near You** rail: one large, image-first card per performer/production, sized so exactly one card settles per drag with neighbors peeking. Caption-over-image treatment is the caption-over-image variant of the Product-Card family at 5:4 (Vince, July 2026). Currently its only home is the Trending rail (`screen-shop.md`); any new placement composes it as-is.

## 2. Anatomy

```
.vs-perf-card                     (288px rail item, transparent — sits on the canvas)
├── .vs-perf-card__media  <a>     fills the whole 5:4 card (absolute inset:0) · object-fit cover · surface-container placeholder
├── .vs-pcard__fav.--scrim <button>  COMPOSED Product-Card favorite · absolute top-right 8/8
└── .vs-perf-card__caption        semi-transparent bottom panel · 6px lockup padding · rows gap 0
    ├── __name    2-line clamp · minor 14 bold · on-surface
    ├── __date    detail 12 med · tag-indigo-label  (+ __more suffix · detail regular · on-surface)
    ├── __venue   detail 12 · on-surface-2
    └── __tags    row holding the standard .vs-tag--indigo "From $X" price tag
```

## 3. Dimensions & tokens

| Part | Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|---|
| Card | width | `--rail-item-w: 288px` (set by the Trending rail) + `width:288px` | 288px | 8-grid snap of the measured live card (312pt @ 402pt frame → 288 in the 375 demo frame) |
| Card | ratio | `aspect-ratio: 5/4` /* component-locked */ | 288 × 230 | the CARD is 5:4; the image fills it |
| Card | radius / clip | `--vs-radius-sm` · `overflow:hidden` | 8px | clips image + caption panel |
| Image | fill | `position:absolute; inset:0` · `object-fit:cover` | — | fills the whole card |
| Image | placeholder | `--vs-color-surface-container` | `#EFEFF6` (gray-100) · `#242947` (dark-2) | shows while loading / on image fail |
| Caption panel | overlay surface | **`--vs-white-75`** (light) / **`--vs-dark-75`** (dark) | `#FFFFFFBF` · `#04092CBF` | semi-transparent; text theme-resolves (navy on light / white on dark) |
| Caption panel | padding | `6px` /* component-locked */ | — | lockup padding around the caption+tag lockup — off the 8-grid by request (Vince Jul 2026) |
| Caption rhythm | spacing | rows `gap:0` · `__tags` `margin-top:0` | — | no space between caption lines (Vince Jul 2026) |
| Name | type | `--t-minor-size` / `--t-minor-w-bold` / `--t-minor-lh` / `--t-minor-ls-bold` | 14 bold | stepped down one step, body → minor (Vince Jul 2026) |
| Name | color / clamp | `--vs-color-on-surface` | `#04092C` (gray-700) · `#FFFFFF` | 2-line `-webkit-line-clamp` |
| Date | type | `--t-detail-size` / `--t-detail-w-med` / `--t-detail-lh` / `--t-detail-ls-med` | 12 med | stepped down one step, minor → detail (Vince Jul 2026) |
| Date | color | `--vs-color-tag-indigo-label` | `#312784` (indigo-500) · `#9B83F7` (indigo-325) | |
| "+ N Dates" | `__more` | `--t-detail-w` · `--vs-color-on-surface` | 12 regular | reads neutral next to the indigo date (source-measured) |
| Venue | type / color | `--t-detail-size` / `--t-detail-w` / `--t-detail-lh` / `--t-detail-ls` · `--vs-color-on-surface-2` | 12 regular · `#474B5E` (gray-500) · white @70% | |
| Tags row | gap | `--vs-space-sm` | 8px | horizontal gap inside `__tags` |
| Price | composed | `.vs-tag--indigo` (`components-tags-chips.md` Part A) | — | the same get-in price tag as Product Cards / list rows — no local styling |
| Favorite | composed | `.vs-pcard__fav` + `--scrim`: `--vs-dark-50` circle · `--vs-white` outline heart | `#04092C7F` · `#FFFFFF` | 32px circle / 16px glyph — geometry owned by the base (`components-product-card.md` §3) |
| Focus ring | outline | `--vs-color-outline-focus`, 2px, offset 2 | `#1C6CDC` (cobalt-450) · `#75AAF6` (cobalt-300) | on the media link |

**Favorite button size is canonical.** The live app renders the favorite toggle at **32px (16px heart glyph)** — measured from the live app (July 2026) and confirmed by Vince as *the* size for every favorite button in the system. That size lives on the **base** `.vs-pcard__fav` (base-owns-shared-behavior), not on this card. `--scrim` is the photo-context treatment (dark 50% circle + white heart); the light circle + navy heart remains the Product-Card default. On = magenta fill + white heart (base behavior).

**Price = the system Tag (Vince, July 4 2026).** The v1.0 draft shipped a bespoke surface-container lockup read off the dark capture; Vince chose consistency — the card composes the standard `.vs-tag--indigo` get-in price tag, same as every other price on the screen. If the live app's dark tag treatment turns out to be the dark-pill-white-label look, that's a **Tags-spec** change made once in `components-tags-chips.md`, not a per-card fork.

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Base (only) | `vs-perf-card` | — | The Trending rail hero. There are no size/ratio/treatment modifiers. |

Single treatment by decision (Vince, July 2026): 5:4, image fills the card, caption overlaid on the semi-transparent panel — supersedes the earlier 16:9/square reads. The favorite's `--scrim` is a **Product-Card** modifier composed here, not a Performer-Card variant. Choosing between siblings: grid/carousel product tile → Product Card; image-led promo/campaign cell → Marketing Cards; rail hero on the Shop Trending rail → this card.

## 5. States

| Element | State | Treatment |
|---|---|---|
| Media link | focus-visible (also `:focus-within` on the card) | 2px `--vs-color-outline-focus` ring, offset 2 |
| Favorite Off | — | `--vs-dark-50` circle + white outline heart (`--scrim`) |
| Favorite On | `aria-pressed="true"` | magenta `--vs-color-secondary` circle + white filled heart (base Product-Card behavior) |
| Favorite press | `:active` | scale 0.92 (base Product-Card behavior) |
| Image loading / fail | — | `surface-container` placeholder behind the `<img>` |
| Theme | `[data-theme]` | Caption panel + inks re-resolve; image + scrim favorite are photo-context (theme-independent) |

Theme resolves via `[data-theme]` (Approach A) — never side-by-side markup.

## 6. Rules — do / don't

- **Compose, never redraw.** Favorite = the Product-Card control (`components-product-card.md` §9 canonical glyph) with `--scrim`; price = the standard `.vs-tag--indigo`. Never a bespoke heart, circle, or price lockup.
- **Snap is mandatory** on the rail: `--snap` + `--snap-center`, `--rail-item-w:288px`, gap 8 (source-measured) — one card settles per drag, neighbors peek ≈24px each side in the 375 frame (matches the live app's ≈26pt peek at 402pt).
- **Caption spacing is locked:** 6px lockup padding + rows gap 0 + `__tags` margin-top 0. Do not "fix" the 6px to the 8-grid — it is component-locked by request.
- **Caption text never sits on raw imagery** — always on the 75% panel; the panel is what guarantees contrast over arbitrary photos.
- **Price-tag changes happen at the Tags spec** (`components-tags-chips.md`), once, system-wide — never fork the tag on this card.
- **When NOT to use:** product tiles in grids/carousels → `components-product-card.md`; promo/campaign cells → `components-marketing-cards.md`; semantic notice card → `components-card.md`.
- Platform boundary: this spec is app-only; the web performer/production cards are `components-cards.md` (web package).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| `__media img` | Real VS performer/production photo | `shared/performer-images.md` — catalog-first, scrape-and-append on a miss; full Cloudinary **face-crop conditional contract** (`if_fc_gte_1/g_auto … if_else/g_center … dpr_auto,f_auto`); **only `w_`/`h_` vary per placement** — this card requests `w_800,h_640` (5:4 at 2×+ of the 288×230 card). Never a hand-typed or truncated URL; copy the `{asset}` path exactly from the catalog. Varied sets on dense layouts (`_scripts/performer_img.py pick`). | `object-fit:cover` | `--vs-color-surface-container` placeholder |
| `__media` `href` | Performer/production page URL | event data | — | — |
| `__name` | Performer or matchup name | event data | 2-line clamp, then hidden | never empty |
| `__date` | Next event date, e.g. `Tue Jul 14` | event data | fixed-format short string — no truncation rule | never empty |
| `__more` | `+ N Dates` suffix | count of additional upcoming dates | — | **omit the `<span>` entirely** when there are no additional dates (see Usher row in the demo) |
| `__venue` | Venue name | event data | no clamp in the shipped CSS — a long name wraps and deepens the panel | never empty |
| `__tags` | `.vs-tag--indigo` get-in price, e.g. `From $244` | listings minimum price | row `flex-wrap`s | — |
| Favorite `aria-pressed` | `true`/`false` | user favorite state | — | defaults `false` |

Never varies: card geometry (288 × 5:4), caption treatment, favorite geometry, tag family (always Indigo Contained).

## 8. Copy & voice

- **Name:** catalog proper noun as-is (`Noah Kahan`, `Detroit Lions at Chicago Bears`) — no case transform.
- **Date:** abbreviated day + month + day-of-month, no year (`Tue Jul 14`). Suffix Title Case and pluralized: `+ 1 Date` / `+ 2 Dates` (per the shipped demo).
- **Price:** `From $X`, whole dollars, no cents (`From $52`).
- **Favorite labels:** `Add to favorites` / `Remove from favorites` (sentence case, swap with `aria-pressed`).
- Voice (`shared/brand-guidelines.md`, Celebratory · Relatable · In-the-Know): this card carries **no promotional copy** — the image, name, and price do the selling; keep every slot informational and factual.

## 9. Reference markup & CSS

```html
<!-- Performer Card — the only variant -->
<article class="vs-perf-card" role="listitem">
  <a class="vs-perf-card__media" href="/noah-kahan-tickets/performer/85974">
    <img src="https://media.vsstatic.com/image/upload/if_fc_gte_1/g_auto,q_auto,c_fill,w_800,h_640/if_else/g_center,q_auto,c_fill,w_800,h_640/if_end/dpr_auto,f_auto/hero/event/concerts/85974-noah-kahan/noah-kahan-tickets-6.jpg" alt="" loading="lazy">
  </a>
  <button class="vs-pcard__fav vs-pcard__fav--scrim" type="button" aria-pressed="false" aria-label="Add to favorites">
    <!-- heart-off + heart-on SVGs: copy byte-identical from components-product-card.md §9 — the canonical favorite glyph; never redraw -->
  </button>
  <div class="vs-perf-card__caption">
    <h3 class="vs-perf-card__name">Noah Kahan</h3>
    <p class="vs-perf-card__date">Tue Jul 14 <span class="vs-perf-card__more">+ 1 Date</span></p>
    <p class="vs-perf-card__venue">Wrigley Field</p>
    <div class="vs-perf-card__tags"><span class="vs-tag vs-tag--indigo">From $244</span></div>
  </div>
</article>
```

Rail composition (how Trending uses it — snap mandatory):

```html
<div class="vs-rail vs-rail--snap vs-rail--snap-center" role="list"
     style="--rail-item-w:288px; --rail-gap:8px;">
  <article class="vs-perf-card" role="listitem">…</article>
  …
</div>
```

```css
.vs-perf-card { position:relative; box-sizing:border-box; width:288px; aspect-ratio:5/4;
  border-radius:var(--vs-radius-sm); overflow:hidden; font-family:var(--t-family); }   /* 5:4 card; image fills, caption overlays */
.vs-perf-card__media { position:absolute; inset:0; display:block; background:var(--vs-color-surface-container); }   /* image fills the whole card */
.vs-perf-card__media img { width:100%; height:100%; object-fit:cover; display:block; }
/* Caption overlays the image bottom on a semi-transparent surface panel.
   Light = white @75%, dark = navy @75%; text theme-resolves (navy on light / white on dark). */
.vs-perf-card__caption { position:absolute; left:0; right:0; bottom:0; display:flex; flex-direction:column;
  gap:0; align-items:flex-start; padding:6px; background:var(--vs-white-75); }   /* gap:0 + 6px lockup padding (Vince Jul 2026; 6px is component-locked, off the 8-grid by request) */
[data-theme="dark"] .vs-perf-card__caption { background:var(--vs-dark-75); }
.vs-perf-card__name { margin:0; font-size:var(--t-minor-size); font-weight:var(--t-minor-w-bold);   /* stepped down one step (body → minor) — Vince Jul 2026 */
  line-height:var(--t-minor-lh); letter-spacing:var(--t-minor-ls-bold); color:var(--vs-color-on-surface);
  display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical; overflow:hidden; }
.vs-perf-card__date { margin:0; font-size:var(--t-detail-size); font-weight:var(--t-detail-w-med);
  line-height:var(--t-detail-lh); letter-spacing:var(--t-detail-ls-med); color:var(--vs-color-tag-indigo-label); }   /* minor → detail (Vince Jul 2026) */
.vs-perf-card__more { color:var(--vs-color-on-surface); font-weight:var(--t-detail-w); }   /* "+ 1 Date" reads neutral next to the indigo date */
.vs-perf-card__venue { margin:0; font-size:var(--t-detail-size); font-weight:var(--t-detail-w);
  line-height:var(--t-detail-lh); letter-spacing:var(--t-detail-ls); color:var(--vs-color-on-surface-2); }   /* minor → detail (Vince Jul 2026) */
.vs-perf-card__tags { margin-top:0; display:flex; flex-wrap:wrap; gap:var(--vs-space-sm); }  /* no space above tag row (Vince Jul 2026); holds the standard .vs-tag--indigo get-in price */
.vs-perf-card:focus-within .vs-perf-card__media,
.vs-perf-card__media:focus-visible { outline:2px solid var(--vs-color-outline-focus); outline-offset:2px; }
/* Favorite toggle = Product Card's control composed as-is; --scrim = photo-context dark treatment */
.vs-pcard__fav--scrim { background:var(--vs-dark-50); }
.vs-pcard__fav--scrim .vs-pcard__heart-off { stroke:var(--vs-white); }
```

> Base `.vs-pcard__fav` geometry/behavior (32px circle, 16px glyph, press scale, On state) ships in `components-product-card.md` §9 — include that CSS alongside this block; only the two `--scrim` overrides above are Performer-Card-context additions.

## 10. Accessibility

- Rail = `role="list"`, each card = `role="listitem"`; the media link is the navigation target with a visible `:focus-within` / `:focus-visible` ring.
- Favorite is a real `<button>` with `aria-pressed` + swapped `aria-label` (`Add to favorites` / `Remove from favorites`). Visual size 32px; the effective tap target reaches 48px via the surrounding media hit area (base Product-Card behavior).
- `<img alt="">` — the image is decorative; the adjacent `__name` is the accessible text.
- Contrast: caption inks sit on the 75% panel, never on raw imagery; dark-theme contrast is evaluated on the raised surface `--vs-color-surface` `#101435`.
- Motion: rail movement is native scroll-snap; the only component animation is the favorite's base press scale — no reduced-motion additions needed here.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (image, href, name, date, `+ N Dates`, venue, price, favorite state).
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions (288 / 5:4 / 6px / 32-16 favorite), or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Open questions (visual pass)

1. Card ratio = **5:4**, image fills the card, caption overlaid on a semi-transparent panel (Vince, July 2026 — supersedes the earlier 16:9/square reads). Treatment matches the Product-Card caption-over-image usage.
2. Card width shipped **288px** in the 375 demo frame (8-grid snap of the measured 312pt @ 402pt live frame — preserves margins 16 / gap 8 / peek relationship). Confirm.
3. ~~Price lockup~~ — RESOLVED July 4 2026: standard `.vs-tag--indigo` (Vince). If more live captures show a system-wide dark price-tag change, re-open at the Tags spec.
4. `__more` ("+ 1 Date") weight/color read from the live capture as neutral regular; confirm.

## Changelog

- **v1.1 — July 4 2026.** Price lockup replaced with the standard `.vs-tag--indigo` get-in price tag (Vince — reuse the system tag).
- **v1.0 — July 3 2026.** Built from the July 2026 live-app capture. Composes the Product-Card favorite (adds `--scrim` photo treatment; base size corrected to 32px/16px glyph system-wide per Vince). Replaces the Marketing-Card + Product-Card mix on the Shop Trending rail.

## Superseded values (footnote — never build from this section)

- Caption type, pre-step-down reads — superseded July 2026 by Vince's one-step type step-down; the shipped contact sheet uses the stepped-down bindings (name `--t-minor-*`, date/venue/`__more` `--t-detail-*`). Stale values that lingered in the v1.1 spec's anatomy diagram and Reference CSS: name **body 16 bold**; date **`--t-minor-size`/`--t-minor-w-med`/`--t-minor-lh`/`--t-minor-ls-med` (14 med)**; `__more` **`--t-minor-w`**; venue **`--t-minor-*` (14)**. Dropped July 6 2026 (Phase-2 restructure) to match the shipped demo.
