# Carousel (Web)

**Platform:** WEB · **Category:** Components (container — card rails + hero)
**Status:** SOLIDIFIED — v1.1 (May 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes) · Hero caption fixes July 9 2026 (v1.0.1 item 3 — Vince, July 8 2026)
**Demo:** `vs-web-contact-sheet.html` → Carousels → Production rail · Performer rail · Compact rail · Hero (over-image + `--under`) · chevron + page-dot state matrices · spec recap
**Composes:** Performer / Production Cards (`components-cards.md`) · Button (`components-buttons.md` — hero CTA) · Icon Button conventions (`components-buttons.md` — chevron inherits the family, square variant)
**Composed by:** Home / landing / category pages (card rails) · marketing hero placements

> A titled, horizontally paged or scrolled container that slots existing cards (or one 16:9 image per page in the Hero variant). It is NOT a card primitive and never restyles its slot content; for a vertical stack of rows use List Items (`components-list-items.md`).

---

## 1. Purpose & where used

Carousels are containers, not card primitives. They hold existing components — Performer Cards and Production Cards — exactly as specced in `components-cards.md`. The carousel adds a header (title + optional nav) and a slotted, scroll- or page-driven body. **Carousels do not carry a description / subhead line under the title** — the title alone names the rail; supporting context lives in the slot content itself. Type values use `--t-*` tokens. Motion uses `--vs-duration-*` + `--vs-ease-*` tokens from `motion-tokens.md`. Aspect ratios for slot media follow the standards table in §3.

### Carousel taxonomy — the four variants

| Variant | Slot content | Title token | Nav | Image ratio |
|---|---|---|---|---|
| **Production rail** (default, large) | Production Card · Large (344) | `t-title-black` | Multi-page chevrons | 1:1 (card) |
| **Performer rail** (default, small) | Performer Card · Small (200) | `t-title-black` | None — native scroll | 1:1 (card) |
| **Compact rail** | Performer or Production Card · Small (200) | `t-heading` | None — native scroll | 1:1 (card) |
| **Hero / single-item** | Single image + caption per page | `t-prime-black` | Multi-page chevrons + page dots | 16:9 (provisional — §3) |

Title ladder uses three steps from the existing scale; no new tokens. The default carousel title is **Title Black** (26 / 900). Compact and Hero variants step up or down to communicate density vs. anchor weight.

## 2. Anatomy

```
┌────────────────────────────────────────────────────────────┐
│  Carousel Title                              ┌───┐ ┌───┐   │ ← .vs-carousel__header
│  (.vs-carousel__header-text > __title)       │ ‹ │ │ › │   │   .vs-carousel__chevrons (optional)
├────────────────────────────────────────────────────────────┤
│                                                            │
│   [ slot ]   [ slot ]   [ slot ]   [ slot ]                │ ← .vs-carousel__viewport
│   (.vs-carousel__slide × N)                                │   (+ __track on paged variants ONLY)
├────────────────────────────────────────────────────────────┤
│                       ●  ○  ○  ○                           │ ← .vs-carousel__dots (Hero only)
└────────────────────────────────────────────────────────────┘
```

**Track rule (load-bearing):** the `vs-carousel__track` element exists **only on paged variants** (Production, Hero) — it is the rail the JS translates with `transform: translateX`. Native-scroll variants (Performer, Compact) have **no track**; their slides sit directly in `vs-carousel__viewport--scroll`, which is itself the scrolling flex container.

### Header layout

| Element | Position | Token |
|---|---|---|
| Title | Top-left, occupies remaining width | See title ladder (§4) |
| Nav (chevron pair) | Top-right, vertically aligned to title baseline | See chevron rows in §3 |

### Vertical gaps

| Gap | Token | Value |
|---|---|---|
| Header → Body (track) | `--vs-space-md` | 12px |
| Body → Caption strip (Hero `--under` only) | `--vs-space-md` | 12px — the strip is a flex sibling of the viewport; the root `.vs-carousel` gap owns this spacing |
| Caption strip → Page dots (Hero `--under` only) | `--vs-space-md` | 12px — same root flex gap |
| Body → Page dots (Hero) | `--vs-space-md` | 12px |
| Slot → Slot (track gap) | `--vs-space-lg` | 16px (matches dense-carousel rule in `components-cards.md`) |

## 3. Dimensions & tokens

### Container & title

| Property | Token | Resolves | Note |
|---|---|---|---|
| Column gap header→body | `--vs-space-md` | 12px | root `.vs-carousel` flex gap |
| Track gap | `--vs-space-lg` | 16px | between slots, all variants |
| Mobile 2×2 grid gap | `--vs-space-md` | 12px | ≤600 collapse |
| Title color | `--vs-color-on-surface` | Dark Navy `#04092C` | |
| Title type | `--t-heading-*` / `--t-title-*` / `--t-prime-*` | 20/700 · 26/900 · 33/900 | 3-tier ladder — §4 |

### Chevron control (carousel nav)

The chevron pair is the carousel's only interactive control beyond the slot itself. It inherits from the Icon Button family (`components-buttons.md`) but uses **square geometry, hairline border, and no shadow** to match the elevation-tokens carousel rule (`carousel chevrons: --vs-elev-0 + 1px outline border, no shadow` — `elevation-tokens.md`).

| Property | Token | Resolves | Note |
|---|---|---|---|
| Container | `32px × 32px` /* component-locked */ | — | square, not circular |
| Touch target | `::before` inset −6px | 44 × 44 | mobile / pointer:coarse |
| Radius | `--vs-radius-xs` | 4px | |
| Border | 1px solid `--vs-color-outline` | Gray 200 `#D3D3DC` | hairline, all states |
| Background | `--vs-color-surface` | White | |
| Icon | 16 × 16 chevron, `currentColor` → `--vs-color-on-surface` | Dark Navy stroke | |
| Pair gap | `--vs-space-xs` | 4px | |
| Elevation | `--vs-elev-0` | flat, no shadow | `elevation-tokens.md` control rule |
| Header offset | flush right of header row | — | never floated over media |

### Page dots (Hero only)

| Property | Token | Resolves | Note |
|---|---|---|---|
| Dot | 8 × 8 /* component-locked */, `--vs-radius-full` | circle | |
| Active fill | `--vs-color-on-surface` | Dark Navy | |
| Inactive fill | `--vs-color-outline-variant` | Gray 100 `#EFEFF6` | |
| Gap | `--vs-space-xs` | 4px | |
| Active morph | width 8 → 24 over `--vs-duration-base` `--vs-ease-standard` | 220ms | width morph is the cue — no scale/pulse |
| Touch target | `::before` inset −8px | 24 × 24 hit area | |
| Focus | 2px `--vs-color-primary` outline, 2px offset | Cobalt | on the dot itself |

### Hero frame

| Property | Token | Resolves | Note |
|---|---|---|---|
| Viewport corner | `--vs-radius-xl` | 24px | hero content edge (`shape-tokens.md`) — per shipped demo |
| Slide ratio | `aspect-ratio: 16 / 9` | — | **provisional — see below** |
| Image fallback fill | `--vs-color-surface-container` | Gray 100 | behind `object-fit: cover` image |
| Caption gradient | `linear-gradient(to top, var(--vs-color-image-protect-bottom), var(--vs-color-image-protect-top))` | — | over-image placement, bottom 50% of slot |
| Caption title ink (over image) | `--vs-color-on-surface-dark` | White | fixed on-image ink (always white over imagery) |
| Caption title type (≤600) | `--t-title-size` / `--t-title-lh` / `--t-title-w-blk` / `--t-title-ls-blk` | 26 / 900 | mobile step-down from Prime Black — the sole sanctioned carousel-level type override, both caption placements (Vince, July 8 2026) |

### Image aspect-ratio standard

| Context | Ratio | Status |
|---|---|---|
| Card image (Performer / Production · all sizes) | **1:1** | Locked — defined in `components-cards.md` |
| Single-item / single-page slot (Hero) | **16:9** | **Provisional — pending future review** |
| Other carousel slot media | Inherit from the component being slotted; do not improvise. | — |

**Why 16:9 for Hero (provisional):** It matches the dominant supplied-asset ratio (CMS posters, video stills, event photography) and reads as cinematic without cropping faces or stage shots like a 21:9 banner would. Locked as the system default for any single-item slot until reviewed.

**16:9 sizes (target, snap to 8px grid):**

| Viewport | Width × Height |
|---|---|
| Desktop large (≥1280) | 1024 × 576 |
| Desktop standard | 720 × 408 (rounded from 405 to 8px grid) |
| Mobile (≤600) | 100% width × `aspect-ratio: 16/9` |

> Use CSS `aspect-ratio: 16 / 9` on the image wrap rather than fixed pixel heights. Image stays at intrinsic crop; the wrap reserves the slot.

### Motion

The carousel has three motion moments. All three resolve to existing `--vs-duration-*` + `--vs-ease-*` tokens; no new motion vocabulary is introduced. (Current resolutions per `motion-tokens.md`: fast 130ms · base 220ms · slow 340ms.)

| Moment | Token recipe | Why |
|---|---|---|
| **Page change (slide)** — track translates by one page on chevron click or dot select | `transform var(--vs-duration-slow) var(--vs-ease-standard)` | Card carousels and rails. Long enough to read as continuous sliding; ease-standard keeps motion mechanical (no overshoot, on brand). |
| **Hero cross-fade** (alternative to slide for Hero only) | `opacity var(--vs-duration-slow) var(--vs-ease-standard)` paired with `transform: scale(1 → 1.01)` for incoming slide | When Hero slides represent unrelated content (different campaigns), fade reads cleaner than horizontal travel. |
| **Chevron / dot state changes** | `var(--vs-transition-state)` for chevrons; `width var(--vs-duration-base)` + `background-color var(--vs-duration-fast)` (both `--vs-ease-standard`) for dots | Inherits the system's state-change vocabulary used on chips, badges, buttons. |

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Production rail | `vs-carousel--prod` + `data-vs-carousel="paged"` | Large Production Cards, chevron paging, endless loop | The page's standard, primary content rails — "Top picks", "This week's events" |
| Performer rail | `vs-carousel--perf` | Small Performer Cards, native scroll, no nav | High-volume entity rails (12–30+ performers) where flicking beats paging |
| Compact rail | `vs-carousel--compact` | Small cards, `t-heading` title, native scroll | Utility sections sharing a page with a more prominent rail — "Recently viewed", "Because you searched X" |
| Hero / single-item | `vs-carousel--hero` + `data-vs-carousel="paged"` | One 16:9 slide per page, chevrons + dots, endless loop | Marquee anchor at the top of a page |

### Title ladder (3 tiers — pick by context, never invent a fourth)

| Carousel context | Token recipe | Size | Weight | When to use |
|---|---|---|---|---|
| Compact rail | `font-size: var(--t-heading-size)` · `font-weight: var(--t-heading-w-bold)` · `letter-spacing: var(--t-heading-ls-bold)` · `line-height: var(--t-heading-lh)` | 20 | 700 | Utility sections that aren't the page's primary content — "Recently viewed", "Trending categories", "Suggested for you" in tight 2-up layouts. |
| **Default (Title Black)** | `font-size: var(--t-title-size)` · `font-weight: var(--t-title-w-blk)` · `letter-spacing: var(--t-title-ls-blk)` · `line-height: var(--t-title-lh)` | 26 | 900 | All standard rails. Production rail, Performer rail, "Top picks", "This week's events". |
| Hero (Prime Black) | `font-size: var(--t-prime-size)` · `font-weight: var(--t-prime-w-blk)` · `letter-spacing: var(--t-prime-ls-blk)` · `line-height: var(--t-prime-lh)` | 33 | 900 | Single-item / hero carousels that anchor the top of a page. |

**Color:** `--vs-color-on-surface` (Dark Navy `#04092C`).
**Don't:** mix two carousel-title sizes on the same screen except where Hero anchors above downstream rails — that's the only legitimate combination.
**Don't:** add a description / subhead line under the title. The carousel header is title + nav only — supporting context belongs in the slot content (card meta, hero caption), not in a paragraph under the rail.

### Variant 1 — Production rail · Large with multi-page chevron nav

| Property | Value |
|---|---|
| Slot | `vs-card vs-card--lg` (Production) — 1:1 image + name + date + venue. Slot width is fluid in carousel context. |
| **Slot count per page at full-width (≥1024)** | **4 (1×4 layout)** |
| Slot width formula | `calc((100% - 3 × var(--vs-space-lg)) / 4)` so four slots + three 16px gaps fill the viewport exactly |
| Slot count per page (768–1023) | 3 |
| Slot count per page (600–767) | 2 |
| Track gap | `--vs-space-lg` (16) |
| Title | `t-title-black` (26 / 900) |
| Nav | Chevron pair, top-right of header |
| **Edge behavior** | **Endless loop — last page → next wraps to page 1; first page → prev wraps to last. Chevrons never disabled.** |
| Mobile (≤600) | **2×2 grid** of Production Cards · **Small** (200), gap `--vs-space-md` (12). Chevrons hidden. |

### Variant 2 — Performer rail · Small, native scroll, no nav

| Property | Value |
|---|---|
| Slot | `vs-card vs-card--sm` (Performer) — 1:1 image + name + meta. Slot width fluid in carousel context. |
| Layout | Horizontal scroll (`overflow-x: auto; scroll-snap-type: x mandatory; scroll-padding-left: 0;`) — slides directly in `vs-carousel__viewport--scroll`, **no track** |
| **Slot width at full-width (≥1024)** | **`calc((100% - 3 × var(--vs-space-lg)) / 4)` — 4 visible per row, more accessible by scroll** |
| Track gap | `--vs-space-lg` (16) |
| Title | `t-title-black` (26 / 900) |
| Nav | None — native scroll on touch / trackpad / scrollbar |
| Mobile (≤600) | **2×2 grid** of Performer Cards · Small (200), gap `--vs-space-md` (12) |

> Native scroll is the right call here because Performer rails typically hold many entities (12–30+) and chevron paging through them is slower than a flick. Showing scroll affordance via partial last card peeking is intentional — keep at least one slot edge visible past the viewport boundary on rest.

### Variant 3 — Compact rail · Heading title, no nav

| Property | Value |
|---|---|
| Slot | Performer or Production Card · **Small** (200) |
| Layout | Horizontal scroll, same as Performer rail (no track) |
| Track gap | `--vs-space-lg` (16) |
| Title | `t-heading` (20 / 700) |
| Nav | None |
| Mobile (≤600) | **2×2 grid**, gap `--vs-space-md` (12) |

Used for utility sections that share a page with a more prominent rail — "Recently viewed", "Trending categories", "Because you searched X". The smaller title signals secondary importance.

### Variant 4 — Hero / single-item carousel · 16:9, multi-page

| Property | Value |
|---|---|
| Slot | Single 16:9 image with caption block (title + optional CTA over or under image) |
| Slot count per page | **Exactly 1 — Hero shows exactly ONE `<article>` per page, never multiple slides visible** (Vince, July 7 2026). Slide = 100% of the viewport; one slide advances per chevron click / dot select. |
| Title | `t-prime-black` (33 / 900) |
| Nav | Chevron pair, top-right of header **+** page dots below the slot |
| Slide motion | Slide (default) or cross-fade (alternate). One pattern per carousel — don't mix. |
| **Edge behavior** | **Endless loop — last slide → next wraps to first; first slide → prev wraps to last. Page dots reflect the real index.** |
| Auto-advance | **Off by default.** Only enable on marketing/promotional pages with explicit pause-on-hover and pause-on-focus. Never on product surfaces. |
| Mobile (≤600) | Single 16:9 slot, full width. Chevrons retained or hidden depending on touch context — page dots always retained as the source of truth for position. Caption title steps down to Title Black (26/900) — see mobile collapse below. |

#### Hero caption block — placement & spec

The Hero slot's caption (title + optional CTA) can render in one of two positions. **Pick one per carousel — don't mix per slide.** The base class `vs-carousel__hero-caption` is the over-image treatment; `--under` switches to the stacked placement.

**Structure rule (load-bearing, Vince July 8 2026):** the two placements live in *different parts of the DOM*. The over-image caption sits **inside** the slide `<article>` (absolutely positioned over the image). The `--under` caption lives **outside the aspect-locked frame** — one caption per **real** slide inside a `.vs-carousel__captions` strip that is a sibling **after** `.vs-carousel__viewport` (before the dots). Never place a `--under` caption inside `.vs-carousel__slide--hero`: the slide is aspect-locked 16:9 with `overflow: hidden` and a full-bleed absolute image, so an in-slide caption renders over the image's upper region and any height it adds is clipped. Only the active slide's caption renders — inactive captions carry the `hidden` attribute, toggled by the same index sync that drives the page dots (§9). Caption count = real slide count = dot count; clones are never made of captions (the strip lives outside the track).

| Placement | When to use (testable rule) | Style |
|---|---|---|
| **Over image** (anchored bottom-left, gradient protect) | **Requires** imagery whose lower-left region stays legible under the gradient protect **at every breakpoint**. Artwork that carries its own typography/lockups, or lacks a quiet lower-left quadrant, **must not** use this placement — use `--under`. | Title `t-prime-black` (33/900; Title Black 26/900 at ≤600) in `--vs-color-on-surface-dark` (white). Gradient protect bottom-up: `linear-gradient(to top, var(--vs-color-image-protect-bottom), var(--vs-color-image-protect-top))` covering bottom 50% of slot. CTA: `vs-btn vs-btn--primary vs-btn--md` directly under title. Both elements inset `--vs-space-lg` (16px) from bottom-left edge. Caption sits inside the slide `<article>`. |
| **Under image** (image, then caption strip below the frame) | **Required** for campaign artwork that carries its own typography/lockups or lacks a quiet lower-left quadrant. Also the right choice when the image is illustrative and the title carries the campaign. | Title `t-prime-black` (33/900; Title Black 26/900 at ≤600) in `--vs-color-on-surface`. Optional secondary line `t-body` (16/400) `--vs-color-on-surface-2` beneath. CTA: `vs-btn vs-btn--primary` beneath the secondary line. Caption is a flex column, `--vs-space-xs` (4) internal rhythm — same title→CTA rhythm as over-image. Strip spacing from image and dots = root `.vs-carousel` flex gap `--vs-space-md` (12). DOM per the structure rule above. |

The CTA uses the standard Button component — never a custom hero button.

### Responsive: 1×4 at full-width, 2×2 at mobile

The full-width target is **4 cards in a single row**. Slot width is computed against the carousel viewport so that exactly four slots + three 16px gaps fill the container. Cards stay 1:1 by `aspect-ratio: 1 / 1` on the image wrap; the card width spec (200 / 344) is **overridden in carousel context** by this fluid rule.

| Breakpoint | Production rail | Performer rail | Compact rail | Hero |
|---|---|---|---|---|
| **≥1024 (full-width)** | **1×4 · chevron paging · loops** | **1×4 visible · scroll past** | **1×4 visible · scroll past** | Single 16:9 · paging · loops |
| 768–1023 | 1×3 · chevron paging · loops | 1×3 visible · scroll | 1×3 visible · scroll | Single 16:9 · paging · loops |
| 600–767 | 1×2 · chevron paging · loops | 1×2 visible · scroll | 1×2 visible · scroll | Single 16:9 · paging · loops |
| ≤600 (mobile) | **2×2 grid** · no chevrons | **2×2 grid** · no scroll | **2×2 grid** · no scroll | Single 16:9 · paging retained · caption title → Title Black |

**Card width override:** Slot width is `calc((100% - (N − 1) × var(--vs-space-lg)) / N)` where N is the slot count for the current breakpoint. **`box-sizing: border-box` is required in carousel context** — the card's 8px tint-frame padding (specced as `content-box` in `components-cards.md` for standalone use) must sit *inside* the slot here so N slot-widths + (N−1) gaps add up to exactly 100% of the viewport. Without this override, the cumulative padding overflows by `N × 16px` and the leftmost / rightmost cards get clipped by `overflow: hidden`. Image wrap stays 1:1 via `aspect-ratio`; text scales naturally. The Performer/Compact rails inherit the same fluid rule even though they don't paginate — this keeps "what's visible in one row" consistent across all four variants.

**Title typography in carousel context:** apply `text-wrap: pretty` to the card title (`.vs-card__name`) and the hero title (`.vs-carousel__hero-title`) to balance the last line and avoid orphaned single words on multi-line wraps. This is a one-line addition with broad modern-browser support and a clean fallback (graceful degradation to `text-wrap: wrap` on older engines).

**Mobile collapse:** All multi-item rails switch to a 2×2 CSS grid at ≤600. Production rail demotes Large → Small image-wrap intrinsics; Performer/Compact already use Small. **One sanctioned carousel-level type override (Vince, July 8 2026):** at ≤600 `.vs-carousel__hero-title` steps down one role tier from Prime Black to **Title Black** — `--t-title-size` / `--t-title-lh` / `--t-title-w-blk` / `--t-title-ls-blk` (26/900, the √φ scale's named-variant mechanism, no new tokens) — because 33px Prime is oversized on phones. Applies to **both** caption placements. Everything else, rail titles included, keeps its ladder assignment; no other carousel-level type overrides exist.

> **Open implementation note (flagged 2026-04-27):** Vince has flagged that the card sizing logic may need to adapt — current Production Large is 344 (matches a 4-up desktop layout with side gutters). On desktop wide viewports stacked 2×2 inside a constrained width, 344 may be visually heavy. Logged for review; for now the rule is "desktop = Large, mobile = Small". Revisit when sizing logic is reworked.

## 5. States

### Chevron states

| State | Background | Border | Icon | Other |
|---|---|---|---|---|
| Enabled | `--vs-color-surface` | 1px `--vs-color-outline` | `--vs-color-on-surface` | — |
| Hover | `--vs-color-surface-container-low` (Gray 50 / `#F8F8FB`) | 1px `--vs-color-outline` | `--vs-color-on-surface` | — |
| Pressed | `--vs-color-surface-container` (Gray 100 / `#EFEFF6`) | 1px `--vs-color-outline-variant` | `--vs-color-on-surface` | — |
| Focus | `--vs-color-surface` | 1px `--vs-color-outline` | `--vs-color-on-surface` | 2px `--vs-color-primary` outline · 2px offset |
| Disabled (at carousel edge) | `--vs-color-surface` | 1px `--vs-color-outline-variant` | `--vs-color-on-surface-4` (Gray 300) | `aria-disabled="true"` + `pointer-events: none` |

> The disabled state exists in the control vocabulary (state matrix in the demo), but **looping carousels never reach it** — chevrons never disable on Production/Hero rails because the loop has no edge. Web is light-only (Vince, July 7 2026); dark theming is an APP concern.

### Carousel-level states

| State | Behavior |
|---|---|
| Initial render | Page 0 visible; both chevrons enabled (carousel always loops) |
| Mid-paging | Both chevrons enabled |
| End of real slides | Next click slides to a cloned page-1, then snaps back to page 0 with no animation. Visually continuous. |
| Start of real slides | Prev click instantly repositions to "phantom past-end", then animates back to last real page. Visually continuous. |
| Single page (slots fit viewport) | Both chevrons hidden — no need to nav |
| No-nav variants | No chevrons rendered regardless of overflow |
| Loading | Slot row renders skeleton cards (per `components-cards.md` skeleton spec) |
| Empty | Hide carousel — don't render an empty header |

### Endless-loop implementation pattern (slide-index source of truth)

Clone the entire real slide set once and append to the track. Maintain a single `leftSlideIdx` integer — the real-or-cloned slide index currently anchored to the viewport's left edge. The pixel transform is *derived* on every render (`translateX(−leftSlideIdx × slotPlusGap)`), never stored as canonical state.

- **Next:** compute `slidesPerPage` from current viewport / slot width. Set `virtualIdx = leftSlideIdx + slidesPerPage`. If `virtualIdx >= realCount`, animate into the cloned zone (`leftSlideIdx = virtualIdx`), then after the transition completes silently re-render at `normalize(virtualIdx)` — same pixels, invisible snap. Otherwise advance directly.
- **Prev:** mirror — if `virtualIdx < 0`, silently jump to `leftSlideIdx + realCount` (cloned-zone position showing identical content), then animate back one step.

**Capture state before async (hard JS rule):** the wrap-snap callback reads the *captured local* `virtualIdx`, never the outer `leftSlideIdx` (which mutates between scheduling and firing). Copy mutating state into local consts before any `setTimeout`/`rAF` — otherwise off-by-one bugs surface on wrap cycles 2+. A `isWrapping` guard also blocks re-entry (and resize re-renders) while a wrap snap is mid-flight.

**Resize stability:** observe the viewport with `ResizeObserver`. On every size change, re-render at the current `leftSlideIdx` with the new `slotPlusGap`. The leftmost visible card stays anchored — the new slot width applies to all cards uniformly, so adjacent slides resize *in place* and never expose a partial slide from the next or previous page. This is impossible with a pixel-offset source of truth because `offsetPx` from the old layout no longer corresponds to a slot boundary at the new layout.

Cloned slides are `aria-hidden="true"` and have all interactive descendants set to `tabindex="-1"` so SR + keyboard order skip them. Chevrons never disable. The Hero `--under` caption strip lives outside the track, so captions are never cloned — the same real-index sync that drives the page dots toggles which caption is visible (`hidden` on all but the active one).

This approach is robust at intermediate breakpoints where `realCount % slotsPerPage !== 0` — there's no "partial last page" jolt because the snap normalizes to a real-slide index, not to a slot-aligned page boundary in pixels.

### Reduced motion

```css
@media (prefers-reduced-motion: reduce) {
  .vs-carousel__track,
  .vs-carousel__dot { transition-duration: 0.01ms !important; }
  .vs-carousel__hero-slide { /* if using cross-fade with scale, drop the scale */
    transform: none !important;
  }
}
```

Page-change still happens — but instantly. Page dots still update. The scrollable-rail variants (no chevrons) honor `scroll-behavior: auto` under the global reduced-motion rule already in `motion-tokens.md`.

## 6. Rules — do / don't

- **Don't** invent a new card variant for carousel use. Slot existing Performer / Production cards as-is (`components-cards.md`).
- **Don't** use shadows on the chevrons. Carousel chevrons are **flat with hairline border** (`--vs-elev-0`) per the `elevation-tokens.md` control rule.
- **Don't** mix slide and fade in the same carousel. Pick one transition per instance.
- **Don't** auto-advance product surfaces. Auto-advance is reserved for marketing/promo Hero contexts and must include a visible pause control + obey reduced motion.
- **Don't** inset the prev chevron and overlay it on the leftmost slot. Chevrons live in the header row, not floating over media.
- **Don't** scale the title outside the three-tier ladder (Heading / Title Black / Prime Black). Don't introduce Display or Subhead for carousel titles.
- **Hero shows exactly ONE article per page — never multiple slides visible** (Vince, July 7 2026). The hero slide is sized `flex: 0 0 100%` of the viewport via `.vs-carousel--hero .vs-carousel__track > .vs-carousel__slide` — a (0,3,0) selector that outranks the (0,2,0) 1×4/1×3/1×2 slot-sizing rules at every breakpoint. One slide advances per chevron click / dot select (`slidesPerPage()` resolves to 1).
- **Do** switch the Hero caption to `--under` whenever the campaign artwork carries its own typography/lockups or lacks a quiet lower-left quadrant (Vince, July 8 2026). During testing, an over-image caption collided with type baked into campaign artwork and became unreadable at narrow widths — the testable rule: over-image is valid **only** when every slide's lower-left region stays legible under the gradient protect at every breakpoint.
- **Don't** place a `--under` caption inside `.vs-carousel__slide--hero`. The slide is aspect-locked 16:9 with `overflow: hidden` and a full-bleed absolute image — an in-slide caption renders over the image's upper region and any added height is clipped. `--under` captions live **only** in the `.vs-carousel__captions` strip after the viewport (§4 structure rule).
- **Don't** crop hero imagery to anything other than 16:9 until the aspect-ratio standard is reviewed and updated.
- **Don't** use Magenta for the carousel title. Magenta is brand/secondary; carousel title is `--vs-color-on-surface` (Dark Navy).
- **Don't** put a `__track` inside a native-scroll variant, and don't hand the paged JS a scroll viewport — track = paged variants only.
- The hero CTA is the standard Button (`components-buttons.md`) — never a custom hero button.
- **When NOT to use this:** a vertical stack of tappable rows → List Items (`components-list-items.md`); a fixed non-scrolling grid of cards → plain grid of Cards, no carousel chrome.
- Platform boundary: this spec is web-only; the app equivalent is `components-rail.md` (app package).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Rail title | Section name (e.g. "This Week's Productions") | Page/CMS section title | No truncation specced — keep short; wraps naturally | No title → don't render the carousel |
| Slides (Production rail) | Production Cards · Large — name, date, time, venue, optional badge | All card fields + states per `components-cards.md`; slot widths fluid (§4) | Card owns its own clamps | Empty set → hide carousel; loading → skeleton cards per `components-cards.md` |
| Slides (Performer / Compact rails) | Performer or Production Cards · Small; typically 12–30+ entities | Per `components-cards.md` | Card owns its own clamps | Same as above |
| Card / hero performer imagery | Real VS performer photos | **Always via `shared/performer-images.md`** — catalog-first, scrape-and-append on a miss; card-dense rails pull a **varied** set (mix categories/groups, no repeats, `_scripts/performer_img.py pick`); never a hardcoded URL | `object-fit: cover` inside the ratio wrap | Card image-fail empty state per `components-cards.md`; hero shows `--vs-color-surface-container` fill |
| Hero image | One 16:9 campaign or performer asset per slide | 16:9 only (§3, provisional); `alt` text per slide | `object-fit: cover` | `--vs-color-surface-container` fill behind image |
| Hero caption title | Campaign / event title | `t-prime-black` (Title Black at ≤600); placement per §4 caption table — `--under` captions live one-per-real-slide in the `__captions` strip, count = dot count, clones excluded | `text-wrap: pretty`; no clamp specced | Title required on every hero slide |
| Hero secondary line (under-image placement only) | One supporting sentence | `t-body`, `--vs-color-on-surface-2` | Single short line | Optional — omit element |
| Hero CTA | Button label + href | `vs-btn vs-btn--primary` (`vs-btn--md` over image) per `components-buttons.md` | Button spec owns label rules | Optional — omit element |
| Slide count / position | `aria-label="N of total"` per slide; dot count = **real** slide count | Derived from data set; clones excluded | — | Single page → chevrons hidden, dots pointless |

Never varies: chevron geometry/glyphs, dot geometry, title ladder assignment per variant, track gap, breakpoint slot counts.

## 8. Copy & voice

- **Rail titles:** Title Case (demo: "This Week's Productions" · "Top Performers This Week" · "Recently Viewed" · "Featured This Week"). Name the content, not the mechanism — never "Carousel" in a title. No description line under the title (§4 rule).
- **Hero caption title:** the event/campaign name as supplied — don't editorialize entity names.
- **Hero CTA:** Button labels are Title Case per `components-buttons.md` (e.g. "Get Tickets", "Learn More").
- **Chevron `aria-label`s:** sentence case, name the content — "Previous productions" / "Next productions" (hero: "Previous slide" / "Next slide").
- **Dot `aria-label`s:** "Go to slide N".
- Voice per `brand-guidelines.md` (Celebratory · Relatable · In-the-Know): rail titles read curated and in-the-know ("Top Picks", "Featured This Week") — informative, never alarmist; urgency language belongs to the messaging components, not carousel chrome.

## 9. Reference markup & CSS

Each variant uses the same skeletal structure: header → viewport → slides. Paged variants (Production, Hero) insert a `vs-carousel__track` inside the viewport — the rail the JS translates with `transform: translateX`. Native-scroll variants (Performer, Compact) have no track; their slides sit directly in `vs-carousel__viewport--scroll`. Variant differences are otherwise class-modifier-driven, not structural. `data-vs-carousel="paged"` + `data-vs-carousel-track/-prev/-next/-dots/-captions` are the JS hooks (see Reference behavior below).

### Production rail (Variant 1) — paged, looping

```html
<section class="vs-carousel vs-carousel--prod" data-vs-carousel="paged" aria-roledescription="carousel" aria-label="This week's productions">
  <header class="vs-carousel__header">
    <div class="vs-carousel__header-text">
      <h3 class="vs-carousel__title">This Week's Productions</h3>
    </div>
    <div class="vs-carousel__chevrons" role="group" aria-label="Carousel navigation">
      <button class="vs-carousel__chev vs-carousel__chev--prev" data-vs-carousel-prev aria-label="Previous productions">
        <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M10 12L6 8L10 4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </button>
      <button class="vs-carousel__chev vs-carousel__chev--next" data-vs-carousel-next aria-label="Next productions">
        <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M6 4L10 8L6 12" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </button>
    </div>
  </header>
  <div class="vs-carousel__viewport">
    <div class="vs-carousel__track" data-vs-carousel-track>
      <article class="vs-carousel__slide" role="group" aria-roledescription="slide" aria-label="1 of 8">
        <a class="vs-card vs-card--lg" href="/event/…"><!-- Production Card markup per components-cards.md --></a>
      </article>
      <article class="vs-carousel__slide" role="group" aria-roledescription="slide" aria-label="2 of 8">
        <a class="vs-card vs-card--lg" href="/event/…"><!-- card --></a>
      </article>
      <!-- … real slides 3–8 … -->
      <!-- The JS appends clones of ALL real slides for the endless loop
           (aria-hidden="true", data-vs-carousel-clone="true", descendants tabindex="-1") -->
    </div>
  </div>
</section>
```

### Performer rail (Variant 2) — native scroll, no track

```html
<section class="vs-carousel vs-carousel--perf" aria-roledescription="carousel" aria-label="Top performers">
  <header class="vs-carousel__header">
    <div class="vs-carousel__header-text">
      <h3 class="vs-carousel__title">Top Performers This Week</h3>
    </div>
    <!-- No chevrons — native scroll only -->
  </header>
  <div class="vs-carousel__viewport vs-carousel__viewport--scroll">
    <!-- No track on native-scroll variants — slides sit directly in the scrolling viewport -->
    <article class="vs-carousel__slide" role="group" aria-roledescription="slide"><a class="vs-card vs-card--sm" href="/performer/…"><!-- card --></a></article>
    <article class="vs-carousel__slide" role="group" aria-roledescription="slide"><a class="vs-card vs-card--sm" href="/performer/…"><!-- card --></a></article>
    <!-- … -->
  </div>
</section>
```

### Compact rail (Variant 3) — heading title, no chevrons, no track

```html
<section class="vs-carousel vs-carousel--compact" aria-roledescription="carousel" aria-label="Recently viewed">
  <header class="vs-carousel__header">
    <div class="vs-carousel__header-text">
      <h3 class="vs-carousel__title">Recently Viewed</h3>
    </div>
  </header>
  <div class="vs-carousel__viewport vs-carousel__viewport--scroll">
    <!-- No track on native-scroll variants — slides sit directly in the scrolling viewport -->
    <!-- … slides (each <article class="vs-carousel__slide"> wrapping a Small card) … -->
  </div>
</section>
```

### Hero (Variant 4) — single item, paged, looping

Placement is **per carousel** (§4) — the two blocks below are two separate carousels, not two slides of one.

**Over-image placement (base class)** — caption inside the slide `<article>`:

```html
<section class="vs-carousel vs-carousel--hero" data-vs-carousel="paged" aria-roledescription="carousel" aria-label="Featured this week">
  <header class="vs-carousel__header">
    <div class="vs-carousel__header-text">
      <h3 class="vs-carousel__title">Featured This Week</h3>
    </div>
    <div class="vs-carousel__chevrons" role="group" aria-label="Carousel navigation">
      <button class="vs-carousel__chev vs-carousel__chev--prev" data-vs-carousel-prev aria-label="Previous slide">
        <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M10 12L6 8L10 4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </button>
      <button class="vs-carousel__chev vs-carousel__chev--next" data-vs-carousel-next aria-label="Next slide">
        <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M6 4L10 8L6 12" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </button>
    </div>
  </header>
  <div class="vs-carousel__viewport">
    <div class="vs-carousel__track" data-vs-carousel-track>
      <!-- Caption OVER image (base class) — slide--hero is itself the 16:9 frame -->
      <article class="vs-carousel__slide vs-carousel__slide--hero" role="group" aria-roledescription="slide" aria-label="1 of 3">
        <img class="vs-carousel__hero-img" src="…" alt="">
        <div class="vs-carousel__hero-caption">
          <h4 class="vs-carousel__hero-title">Taylor Swift · The Eras Tour</h4>
          <a class="vs-btn vs-btn--primary vs-btn--md" href="/event/…">Get Tickets</a>
        </div>
      </article>
      <!-- … remaining real slides (each with its own in-slide caption); JS appends the loop clones … -->
    </div>
  </div>
  <div class="vs-carousel__dots" role="tablist" aria-label="Slide navigation" data-vs-carousel-dots>
    <button class="vs-carousel__dot" role="tab" aria-selected="true"  aria-label="Go to slide 1"></button>
    <button class="vs-carousel__dot" role="tab" aria-selected="false" aria-label="Go to slide 2"></button>
    <button class="vs-carousel__dot" role="tab" aria-selected="false" aria-label="Go to slide 3"></button>
  </div>
</section>
```

**Under-image placement (`--under` modifier)** — slides carry the image only; captions live one-per-real-slide in the `.vs-carousel__captions` strip, a sibling **after** `.vs-carousel__viewport` (never inside the aspect-locked slide — it would clip; §4 structure rule). Inactive captions carry `hidden`; the paged-track JS toggles them with the same real-index sync as the dots:

```html
<section class="vs-carousel vs-carousel--hero" data-vs-carousel="paged" aria-roledescription="carousel" aria-label="Featured campaigns">
  <header class="vs-carousel__header">
    <div class="vs-carousel__header-text">
      <h3 class="vs-carousel__title">Featured Campaigns</h3>
    </div>
    <div class="vs-carousel__chevrons" role="group" aria-label="Carousel navigation">
      <button class="vs-carousel__chev vs-carousel__chev--prev" data-vs-carousel-prev aria-label="Previous slide">
        <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M10 12L6 8L10 4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </button>
      <button class="vs-carousel__chev vs-carousel__chev--next" data-vs-carousel-next aria-label="Next slide">
        <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M6 4L10 8L6 12" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </button>
    </div>
  </header>
  <div class="vs-carousel__viewport">
    <div class="vs-carousel__track" data-vs-carousel-track>
      <!-- --under: slide = image only; the caption lives OUTSIDE the 16:9 frame -->
      <article class="vs-carousel__slide vs-carousel__slide--hero" role="group" aria-roledescription="slide" aria-label="1 of 2">
        <img class="vs-carousel__hero-img" src="…" alt="">
      </article>
      <article class="vs-carousel__slide vs-carousel__slide--hero" role="group" aria-roledescription="slide" aria-label="2 of 2">
        <img class="vs-carousel__hero-img" src="…" alt="">
      </article>
      <!-- … JS appends the loop clones (images only — captions are never cloned) … -->
    </div>
  </div>
  <!-- Caption strip — one caption per REAL slide, author order = slide order.
       Only the active slide's caption renders; JS syncs [hidden] like the dots. -->
  <div class="vs-carousel__captions" data-vs-carousel-captions>
    <div class="vs-carousel__hero-caption vs-carousel__hero-caption--under">
      <h4 class="vs-carousel__hero-title">Vivid Seats Rewards</h4>
      <p class="vs-carousel__hero-sub">Earn 10% back on every ticket.</p>
      <a class="vs-btn vs-btn--primary" href="/rewards">Learn More</a>
    </div>
    <div class="vs-carousel__hero-caption vs-carousel__hero-caption--under" hidden>
      <h4 class="vs-carousel__hero-title">Taylor Swift · The Eras Tour</h4>
      <p class="vs-carousel__hero-sub">Final North American dates on sale now.</p>
      <a class="vs-btn vs-btn--primary" href="/event/…">Get Tickets</a>
    </div>
  </div>
  <div class="vs-carousel__dots" role="tablist" aria-label="Slide navigation" data-vs-carousel-dots>
    <button class="vs-carousel__dot" role="tab" aria-selected="true"  aria-label="Go to slide 1"></button>
    <button class="vs-carousel__dot" role="tab" aria-selected="false" aria-label="Go to slide 2"></button>
  </div>
</section>
```

### Reference CSS

```css
/* ── Carousel — container + header ── */
.vs-carousel {
  display: flex; flex-direction: column;
  gap: var(--vs-space-md);                     /* 12 — header → body */
  width: 100%;
}
.vs-carousel__header {
  display: flex; align-items: flex-start; justify-content: space-between;
  gap: var(--vs-space-lg);
}
.vs-carousel__header-text { display: flex; flex-direction: column; gap: var(--vs-space-xs); min-width: 0; }
.vs-carousel__title {
  font-family: var(--t-family);
  color: var(--vs-color-on-surface);
  margin: 0;
}
/* Title ladder — three steps from the type system */
.vs-carousel--compact .vs-carousel__title {
  font-size: var(--t-heading-size);
  font-weight: var(--t-heading-w-bold);
  letter-spacing: var(--t-heading-ls-bold);
  line-height: var(--t-heading-lh);
}
.vs-carousel--prod .vs-carousel__title,
.vs-carousel--perf .vs-carousel__title {
  font-size: var(--t-title-size);
  font-weight: var(--t-title-w-blk);
  letter-spacing: var(--t-title-ls-blk);
  line-height: var(--t-title-lh);
}
.vs-carousel--hero .vs-carousel__title {
  font-size: var(--t-prime-size);
  font-weight: var(--t-prime-w-blk);
  letter-spacing: var(--t-prime-ls-blk);
  line-height: var(--t-prime-lh);
}

/* ── Chevron control ── */
.vs-carousel__chevrons { display: inline-flex; gap: var(--vs-space-xs); flex-shrink: 0; }
.vs-carousel__chev {
  position: relative;
  width: 32px; height: 32px;                 /* component-locked control geometry */
  display: inline-flex; align-items: center; justify-content: center;
  background: var(--vs-color-surface);
  border: 1px solid var(--vs-color-outline);
  border-radius: var(--vs-radius-xs);        /* 4 */
  color: var(--vs-color-on-surface);
  cursor: pointer;
  transition: var(--vs-transition-state);    /* bg + border + color + shadow */
}
.vs-carousel__chev::before { content: ""; position: absolute; inset: -6px; }  /* 44×44 coarse-pointer target */
.vs-carousel__chev:hover           { background: var(--vs-color-surface-container-low); }
.vs-carousel__chev:active          { background: var(--vs-color-surface-container); border-color: var(--vs-color-outline-variant); }
.vs-carousel__chev:focus-visible   { outline: 2px solid var(--vs-color-primary); outline-offset: 2px; transition: var(--vs-transition-focus); }
.vs-carousel__chev[aria-disabled="true"] { color: var(--vs-color-on-surface-4); border-color: var(--vs-color-outline-variant); cursor: default; pointer-events: none; }
.vs-carousel__chev svg { width: 16px; height: 16px; }

/* ── Track / viewport — track exists on PAGED variants only ── */
.vs-carousel__viewport { overflow: hidden; }
.vs-carousel__track {
  display: flex;
  gap: var(--vs-space-lg);                      /* 16 between slots */
  transform: translateX(0);
  transition: transform var(--vs-duration-slow) var(--vs-ease-standard);
  will-change: transform;
}
.vs-carousel__track > * { flex-shrink: 0; }

/* ── Native-scroll variants (Performer / Compact) — slides directly in the viewport ── */
.vs-carousel__viewport--scroll {
  display: flex;
  gap: var(--vs-space-lg);                      /* 16 between slots */
  overflow-x: auto;
  overflow-y: hidden;
  scroll-snap-type: x mandatory;
  scroll-padding-left: 0;
  scrollbar-width: thin;
  scrollbar-color: var(--vs-color-outline-variant) transparent;
  padding-bottom: var(--vs-space-xs);           /* 4 — scrollbar breathing room */
}
.vs-carousel__viewport--scroll::-webkit-scrollbar { height: 6px; }  /* component-locked scrollbar */
.vs-carousel__viewport--scroll::-webkit-scrollbar-track { background: transparent; }
.vs-carousel__viewport--scroll::-webkit-scrollbar-thumb { background: var(--vs-color-outline-variant); border-radius: var(--vs-radius-full); }
.vs-carousel__viewport--scroll > * { flex-shrink: 0; scroll-snap-align: start; }

/* ── 1×4 fluid layout — slots fill the carousel viewport so 4 fit at full-width.
     Cards override their intrinsic 200/344 widths in carousel context; border-box
     overrides the cards-spec content-box so 4 slot-widths + 3 gaps = exactly 100%. ── */
.vs-carousel__track            > .vs-carousel__slide,
.vs-carousel__viewport--scroll > .vs-carousel__slide {
  flex: 0 0 calc((100% - 3 * var(--vs-space-lg)) / 4);    /* 1×4 at full-width */
  width: auto;
  min-width: 0;
  box-sizing: border-box;
}
/* Card fills its slide; the slide owns the carousel-context width. */
.vs-carousel__slide > .vs-card { width: 100%; box-sizing: border-box; }
.vs-carousel__track            > .vs-carousel__slide .vs-card__img-wrap,
.vs-carousel__viewport--scroll > .vs-carousel__slide .vs-card__img-wrap {
  width: 100%;
  height: auto;
  aspect-ratio: 1 / 1;
}
/* Carousel-context typography — pretty wrap improves orphans on multi-line titles. */
.vs-carousel__track            > .vs-carousel__slide .vs-card__name,
.vs-carousel__viewport--scroll > .vs-carousel__slide .vs-card__name { text-wrap: pretty; }
.vs-carousel__hero-title { text-wrap: pretty; }

/* Intermediate breakpoints — fewer per row as viewport narrows */
@media (max-width: 1023px) {
  .vs-carousel__track            > .vs-carousel__slide,
  .vs-carousel__viewport--scroll > .vs-carousel__slide {
    flex: 0 0 calc((100% - 2 * var(--vs-space-lg)) / 3); /* 1×3 */
  }
}
@media (max-width: 767px) {
  .vs-carousel__track            > .vs-carousel__slide,
  .vs-carousel__viewport--scroll > .vs-carousel__slide {
    flex: 0 0 calc((100% - 1 * var(--vs-space-lg)) / 2); /* 1×2 */
  }
}

/* Mobile (≤600) — collapse multi-item rails to 2×2 grid; hide chevrons on paged variants */
@media (max-width: 599px) {
  .vs-carousel--prod[data-vs-carousel="paged"] .vs-carousel__chevrons { display: none; }
  .vs-carousel--prod[data-vs-carousel="paged"] .vs-carousel__viewport { overflow: visible; }
  .vs-carousel--prod[data-vs-carousel="paged"] .vs-carousel__track {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: var(--vs-space-md);
    transform: none !important;
  }
  .vs-carousel--perf .vs-carousel__viewport--scroll,
  .vs-carousel--compact .vs-carousel__viewport--scroll {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: var(--vs-space-md);
    overflow: visible;
    scroll-snap-type: none;
    padding-bottom: 0;
  }
  .vs-carousel__track            > .vs-carousel__slide,
  .vs-carousel__viewport--scroll > .vs-carousel__slide {
    flex: initial;
    width: 100%;
  }
  /* Loop clones are paging plumbing — irrelevant inside a 2×2 grid. Scoped to the
     Production rail: the Hero keeps paging (+ its clones) at mobile (July 7 2026). */
  .vs-carousel--prod [data-vs-carousel-clone="true"] { display: none; }
  /* Hero caption title steps down one role tier at mobile — Prime Black → Title Black
     (26/900). Sole sanctioned carousel-level type override; applies to BOTH caption
     placements (Vince, July 8 2026). Named-variant mechanism — no new tokens. */
  .vs-carousel__hero-title {
    font-size: var(--t-title-size);
    font-weight: var(--t-title-w-blk);
    letter-spacing: var(--t-title-ls-blk);
    line-height: var(--t-title-lh);
  }
}

/* ── Hero variant ── */
.vs-carousel--hero .vs-carousel__viewport {
  border-radius: var(--vs-radius-xl);            /* 24 — hero content edge (shape-tokens.md) */
}
.vs-carousel__slide--hero {
  position: relative;
  aspect-ratio: 16 / 9;                          /* 16:9 spec — provisional */
  background: var(--vs-color-surface-container);
  overflow: hidden;
}
/* Hero shows exactly ONE article per page — never multiple slides visible (Vince, July 7 2026).
   Selector carries (0,3,0) specificity so it outranks the (0,2,0) 1×4/1×3/1×2 slot-sizing
   rules at every breakpoint. Slide = 100% of the viewport; JS slidesPerPage() resolves to 1. */
.vs-carousel--hero .vs-carousel__track > .vs-carousel__slide {
  flex: 0 0 100%;
  width: 100%;
}
.vs-carousel__hero-img {
  position: absolute; inset: 0;
  width: 100%; height: 100%;
  object-fit: cover;
  display: block;
}
/* Caption — base class = OVER-IMAGE placement (bottom-left, gradient protect over bottom 50%) */
.vs-carousel__hero-caption {
  position: absolute; left: 0; right: 0; bottom: 0;
  min-height: 50%;                               /* gradient protect covers bottom 50% of slot */
  display: flex; flex-direction: column; justify-content: flex-end; align-items: flex-start;
  padding: var(--vs-space-lg);                   /* 16 inset from bottom-left edge */
  background: linear-gradient(to top, var(--vs-color-image-protect-bottom), var(--vs-color-image-protect-top));
}
.vs-carousel__hero-title {
  font-family: var(--t-family);
  font-size: var(--t-prime-size);
  font-weight: var(--t-prime-w-blk);
  letter-spacing: var(--t-prime-ls-blk);
  line-height: var(--t-prime-lh);
  color: var(--vs-color-on-surface-dark);        /* white on-image ink */
  margin: 0 0 var(--vs-space-xs) 0;
}
/* --under modifier = caption strip BELOW the aspect-locked frame.
   Lives ONLY inside .vs-carousel__captions (sibling after __viewport) — never inside
   .vs-carousel__slide--hero, where the 16:9 overflow:hidden frame clips it (July 8 2026).
   Strip spacing from image/dots = the root .vs-carousel flex gap (--vs-space-md). */
.vs-carousel__captions { display: block; }
.vs-carousel__hero-caption--under {
  position: static;
  min-height: 0;
  padding: 0;
  background: none;
  display: flex; flex-direction: column; align-items: flex-start;
  gap: var(--vs-space-xs);                       /* 4 — same title→CTA rhythm as over-image */
}
.vs-carousel__hero-caption--under[hidden] { display: none; }   /* only the active slide's caption renders */
.vs-carousel__hero-caption--under .vs-carousel__hero-title { color: var(--vs-color-on-surface); margin: 0; }
.vs-carousel__hero-sub {
  font-family: var(--t-family);
  font-size: var(--t-body-size);
  font-weight: var(--t-body-w);
  letter-spacing: var(--t-body-ls);
  line-height: var(--t-body-lh);
  color: var(--vs-color-on-surface-2);
  margin: 0;
}

/* ── Page dots (Hero only) ── */
.vs-carousel__dots { display: inline-flex; gap: var(--vs-space-xs); align-items: center; justify-content: center; align-self: center; }
.vs-carousel__dot {
  position: relative;
  width: 8px; height: 8px;                       /* component-locked dot geometry */
  border: 0; padding: 0;
  background: var(--vs-color-outline-variant);
  border-radius: var(--vs-radius-full);
  cursor: pointer;
  transition: width            var(--vs-duration-base) var(--vs-ease-standard),
              background-color var(--vs-duration-fast) var(--vs-ease-standard);
}
.vs-carousel__dot[aria-selected="true"] { width: 24px; background: var(--vs-color-on-surface); }
.vs-carousel__dot::before { content: ""; position: absolute; inset: -8px; }    /* 24×24 hit area */
.vs-carousel__dot:focus-visible { outline: 2px solid var(--vs-color-primary); outline-offset: 2px; }

/* ── Reduced motion ── */
@media (prefers-reduced-motion: reduce) {
  .vs-carousel__track,
  .vs-carousel__dot { transition-duration: 0.01ms !important; }
}
```

### Reference behavior (JS) — paged track, endless loop

Shipped implementation (verbatim from the demo). Source of truth is the **slide index** (`leftSlideIdx`), never a stored pixel offset — the transform is re-derived every render. Note how `goNext` **captures `virtualIdx` into a local before scheduling the `setTimeout`** (capture-state-before-async rule, §5). `SLIDE_DURATION_MS` mirrors `--vs-duration-slow` (340ms) — keep them in sync if the token is ever re-timed.

```js
// ── Carousel paged-track behavior — endless loop ──────────────────
// Source of truth is a SLIDE INDEX (leftSlideIdx), not a pixel offset.
// On every paint we re-derive the pixel transform from the current slot
// width × index. ResizeObserver re-renders at the same index when the
// viewport changes, so the leftmost visible card stays anchored — no
// partial slides bleed in from neighbours during browser resize.
//
// Endless loop: the full real set is cloned once and appended. When the
// user pages past the last real index, we animate forward into the
// cloned zone (visually identical content) and then silently re-render
// at the normalized index — invisible because the same pixels are shown
// before and after the snap. Reverse direction mirrors the pattern.
(function(){
  var SLIDE_DURATION_MS = 340;          // matches --vs-duration-slow
  var SNAP_BUFFER_MS    = 30;           // small grace period after transitionend

  document.querySelectorAll('[data-vs-carousel="paged"]').forEach(function(carousel){
    var viewport = carousel.querySelector('.vs-carousel__viewport');
    var track    = carousel.querySelector('[data-vs-carousel-track]');
    var prev     = carousel.querySelector('[data-vs-carousel-prev]');
    var next     = carousel.querySelector('[data-vs-carousel-next]');
    var dotsWrap = carousel.querySelector('[data-vs-carousel-dots]');
    var dots     = dotsWrap ? Array.from(dotsWrap.querySelectorAll('.vs-carousel__dot')) : [];
    var capsWrap = carousel.querySelector('[data-vs-carousel-captions]');
    var captions = capsWrap ? Array.from(capsWrap.children) : [];   // Hero --under placement only

    // Snapshot the real slides — clones append after these.
    var realSlides = Array.from(track.children);
    var realCount  = realSlides.length;

    // Clone the entire real set once. The track now spans 2× realZoneWidth.
    // Clones are aria-hidden + tabindex=-1 so SR + keyboard skip them.
    realSlides.forEach(function(slide){
      var c = slide.cloneNode(true);
      c.setAttribute('aria-hidden', 'true');
      c.setAttribute('data-vs-carousel-clone', 'true');
      c.classList.add('vs-carousel__slide--clone');
      c.querySelectorAll('a, button, input, [tabindex]').forEach(function(el){
        el.setAttribute('tabindex', '-1');
        el.setAttribute('aria-hidden', 'true');
      });
      track.appendChild(c);
    });

    var leftSlideIdx = 0;          // logical pointer — survives resize
    var isWrapping   = false;

    function gapPx() {
      var s = getComputedStyle(track);
      return parseFloat(s.columnGap || s.gap || '16') || 16;
    }
    function slotPlusGap() {
      var slot = realSlides[0];
      if (!slot) return viewport.clientWidth + gapPx();
      return slot.getBoundingClientRect().width + gapPx();
    }
    function slidesPerPage() {
      var spg = slotPlusGap();
      if (!spg) return 1;
      return Math.max(1, Math.round((viewport.clientWidth + gapPx()) / spg));
    }
    function normalize(idx) {
      return ((idx % realCount) + realCount) % realCount;
    }

    function applyByIdx(idx, animate) {
      track.style.transition = animate ? '' : 'none';
      track.style.transform  = 'translateX(' + (-idx * slotPlusGap()) + 'px)';
      if (!animate) {
        void track.offsetWidth;       // commit no-transition snap before re-enabling
        track.style.transition = '';
      }
    }
    function syncIndicators() {
      // All position-linked chrome follows the same real index: page dots + the
      // --under caption strip (captions live outside the track — never cloned).
      var realIdx = normalize(leftSlideIdx);
      dots.forEach(function(d, i){
        d.setAttribute('aria-selected', i === realIdx ? 'true' : 'false');
      });
      captions.forEach(function(c, i){
        if (i === realIdx) c.removeAttribute('hidden');
        else c.setAttribute('hidden', '');
      });
    }
    function recompute() {
      // Re-render at current slide index. Cards stay anchored to the leftmost
      // visible position regardless of new slot widths. No animation.
      leftSlideIdx = normalize(leftSlideIdx);
      applyByIdx(leftSlideIdx, false);
      syncIndicators();
    }

    function goNext() {
      if (isWrapping) return;
      var step = slidesPerPage();
      var virtualIdx = leftSlideIdx + step;
      if (virtualIdx >= realCount) {
        // Animate into the clone zone, then silently re-render at the normalized index.
        isWrapping = true;
        leftSlideIdx = virtualIdx;          // tentative — used by syncIndicators
        applyByIdx(leftSlideIdx, true);
        syncIndicators();                   // dots + captions already reflect normalized target
        setTimeout(function(){
          leftSlideIdx = normalize(virtualIdx);
          applyByIdx(leftSlideIdx, false);  // visually identical pixels — invisible snap
          isWrapping = false;
        }, SLIDE_DURATION_MS + SNAP_BUFFER_MS);
      } else {
        leftSlideIdx = virtualIdx;
        applyByIdx(leftSlideIdx, true);
        syncIndicators();
      }
    }

    function goPrev() {
      if (isWrapping) return;
      var step = slidesPerPage();
      var virtualIdx = leftSlideIdx - step;
      if (virtualIdx < 0) {
        // Silently jump forward by realCount slides (cloned content = current view),
        // then animate back one step to the wrap-target index.
        isWrapping = true;
        applyByIdx(leftSlideIdx + realCount, false);
        requestAnimationFrame(function(){
          requestAnimationFrame(function(){
            leftSlideIdx = virtualIdx + realCount;   // normalized-equivalent in real zone
            applyByIdx(leftSlideIdx, true);
            syncIndicators();
            setTimeout(function(){ isWrapping = false; }, SLIDE_DURATION_MS + SNAP_BUFFER_MS);
          });
        });
      } else {
        leftSlideIdx = virtualIdx;
        applyByIdx(leftSlideIdx, true);
        syncIndicators();
      }
    }

    prev.addEventListener('click', goPrev);
    next.addEventListener('click', goNext);

    // Hero — clicking a dot jumps to that real slide
    dots.forEach(function(d, i){
      d.addEventListener('click', function(){
        if (isWrapping) return;
        leftSlideIdx = i;
        applyByIdx(leftSlideIdx, true);
        syncIndicators();
      });
    });

    // Re-render on every viewport size change so cards stay anchored.
    // Skip while a wrap is mid-flight (would interrupt the silent snap).
    if (typeof ResizeObserver === 'function') {
      var ro = new ResizeObserver(function(){
        if (isWrapping) return;
        recompute();
      });
      ro.observe(viewport);
    } else {
      var resizeTimer;
      window.addEventListener('resize', function(){
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(function(){
          if (isWrapping) return;
          recompute();
        }, 120);
      });
    }

    requestAnimationFrame(recompute);
  });
})();
```

## 10. Accessibility

- Wrap the carousel in `<section aria-roledescription="carousel" aria-label="…">`.
- The track is `role="group" aria-roledescription="slide group"`.
- Each slot is `role="group" aria-roledescription="slide" aria-label="N of total"`.
- Chevrons are `<button>` with content-naming `aria-label`s (§8). Disabled state uses `aria-disabled="true"` on the button (don't use the `disabled` attribute — it removes the element from the focus order, breaking keyboard discoverability).
- Page dots are `<button role="tab" aria-selected="…" aria-label="Go to slide N">`.
- Cloned loop slides are `aria-hidden="true"` with all interactive descendants at `tabindex="-1"`.
- Hero `--under` caption strip: inactive captions carry the `hidden` attribute, so only the active slide's caption (title, secondary line, CTA) exists in the accessibility tree and focus order. The strip lives outside the track — captions are never cloned.
- Native-scroll variants need no special pagination semantics — focus order follows DOM order.
- Touch targets: chevrons 44×44 via `::before`; dots 24×24 via `::before`.
- Reduced motion: instant page swaps. Auto-advance must obey `prefers-reduced-motion` (disable entirely under it) and have a visible pause control.
- Focus ring: 2px `--vs-color-primary` (Cobalt), 2px offset on chevrons and dots — matches card focus.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (titles, slide sets, hero imagery/captions/CTAs, counts), and variant selection from §4 (including hero caption placement — one per carousel).
> **You may NOT change:** class names, DOM structure (track = paged-only; scroll slides direct in `__viewport--scroll`; `--under` captions one-per-real-slide in the `__captions` strip after `__viewport` — never inside the aspect-locked slide), token bindings (including the ≤600 Hero-title step-down to the `--t-title-*` black variants — the sole carousel-level type override), chevron/dot geometry, the title ladder, breakpoint slot counts, **the Hero one-per-page rule (exactly ONE article fills each page — never multiple slides visible; Vince, July 7 2026)**, the endless-loop/slide-index JS contract, states, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Open questions

- **16:9 Hero ratio is provisional** — first non-card aspect ratio in the system; pending future review (2026-04-27).
- **Card sizing logic at constrained widths** — Production Large (344) may be visually heavy stacked 2×2 inside a constrained desktop width; rule stays "desktop = Large, mobile = Small" until the sizing logic rework (2026-04-27).

## Superseded values (footnote — never build from this section)

| Dropped value | Where it lived | Superseded (date · reason) |
|---|---|---|
| Dark-theme resolution notes ("(light)" qualifiers, theme-resolution prose, dark-contrast rule) | §3 token tables, §5, §10 | 2026-07-07 · Dark-mode content removed — web is light-only (Vince, July 7 2026). |
| Motion ms annotations "300ms" (slide), "200ms" (dot width), "150ms" (state) | v1.1 motion table + prose | 2026-07-06 · motion-tokens re-timing (June 5 2026) resolves the same tokens to slow 340ms · base 220ms · fast 130ms; token bindings unchanged. Demo JS uses 340. |
| Chevron `<svg width="24" height="24">` in reference markup | v1.1 markup blocks | 2026-07-06 · contradicted the spec's own 16×16 icon geometry and the shipped demo (`viewBox="0 0 16 16"`, CSS 16px). |
| `.vs-carousel__see-all` link in Production/Performer markup | v1.1 markup blocks | 2026-07-06 · no CSS existed for it anywhere; contradicted the spec's own "header is title + nav only" rule; shipped demo has no see-all. Flagged — reintroduce only via an explicit spec change. |
| `vs-card vs-card--lg` / `vs-card vs-card--sm` slot class spelling | v1.1 markup blocks | 2026-07-06 · RESOLVED July 7 2026 — the sheet was BEM-lockstep-renamed to `.vs-card*` (Vince D1); spec and sheet now agree. |
| `.vs-carousel__chev:disabled` CSS selector | v1.1 Reference CSS | 2026-07-06 · contradicted the spec's own a11y rule (aria-disabled only, never the `disabled` attribute); shipped demo styles `[aria-disabled="true"]` only. |
| Explicit `vs-carousel__hero-caption--over` class | v1.1 hero markup | 2026-07-06 · base `.vs-carousel__hero-caption` IS the over-image treatment (per shipped demo); only `--under` is a modifier. |
| Hero slide sizing on the single class `.vs-carousel__slide--hero { flex: 0 0 100%; width: 100%; }` (+ the demo's inline `style="width:100%"` crutch) | v1.1 Reference CSS + shipped demo | 2026-07-07 · (0,1,0) selector lost the cascade to the (0,2,0) 1×4 slot-sizing rule — hero slides rendered 25% wide, four per page, and `slidesPerPage()` stepped by 4. Sizing moved to `.vs-carousel--hero .vs-carousel__track > .vs-carousel__slide` (0,3,0); demo slides are real `<article role="group">` slides per §9 with no inline width. |
| Unscoped mobile clone-hide `[data-vs-carousel-clone="true"] { display: none; }` (≤599) | v1.1 Reference CSS + shipped demo | 2026-07-07 · Hid the Hero's loop clones too, breaking the wrap animation at mobile even though Hero retains paging + dots at ≤600 (§4). Scoped to `.vs-carousel--prod`, the only variant that collapses to the 2×2 grid. |
| `--under` caption placed **inside** the slide `<article>` (§9 markup: `.vs-carousel__hero-caption--under` as a sibling of `__hero-img` within `__slide--hero`) | v1.1 §9 hero markup + `--under` CSS | 2026-07-08 · Unimplementable: the slide is aspect-locked 16/9 with `overflow: hidden` and a full-bleed absolute image, so the in-slide caption rendered over the image's upper region and any added height was clipped. Re-specced (Vince, July 8 2026): captions live one-per-real-slide in the `.vs-carousel__captions` strip after `__viewport`, synced to the active slide via `hidden` by the same JS that syncs the dots. |
| Under-image title `--vs-space-lg` (16) margin-top from image | v1.1 §4 caption table + `--under` CSS (`margin-top: var(--vs-space-lg)`) | 2026-07-08 · The caption strip is a flex sibling of the viewport, so the root `.vs-carousel` gap `--vs-space-md` (12) owns the image→caption and caption→dots spacing — consistent with every other sibling gap in the container. |
| Over-image "when to use": "title can read on top" (untestable) | v1.1 §4 caption table | 2026-07-08 · Sharpened into a testable rule (Vince): over-image **requires** a lower-left region that stays legible under the gradient protect at every breakpoint; artwork with baked-in typography/lockups or no quiet lower-left quadrant **must** use `--under`. |
| "No carousel-level type overrides" (§4 mobile collapse) + Hero caption title locked to `t-prime-black` at every breakpoint | v1.1 §4 | 2026-07-08 · Vince: 33px Prime is oversized at ≤600. `.vs-carousel__hero-title` steps down one role tier to Title Black (`--t-title-size/-lh/-w-blk/-ls-blk`, 26/900) at the mobile collapse, both placements — the sole sanctioned carousel-level type override. Rail titles unchanged. |
| Mixed-placement §9 hero example (slide 1 over-image + slide 2 `--under` in one carousel) | v1.1 §9 hero markup | 2026-07-08 · Contradicted the spec's own "pick one per carousel — don't mix per slide" rule; split into two separate reference carousels. |

## Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-04-27 | **Spec created** — composes existing card components, no new card variants. | Reuse rule. Carousels are containers, not card primitives. |
| 2026-04-27 | **3-tier title ladder: Heading (compact) / Title Black (default) / Prime Black (Hero)** | Vince — gives hero anchors a stronger weight; default stays at Title Black; compact rails de-emphasize themselves with Heading. |
| 2026-04-27 | **Carousels do not carry a description / subhead under the title** | Vince — the title alone names the rail; supporting context lives in the slot content (card meta, hero caption). The original spec specced an optional `--t-body` Gray 500 description; ripped out across all variants and the demos to match this rule. |
| 2026-04-27 | **Hero / single-item aspect ratio: 16:9 (PROVISIONAL)** | First time the system specs a non-card aspect ratio. 16:9 fits dominant supplied-asset shapes; flagged for future review per Vince. |
| 2026-04-27 | **Chevron control: 32×32, white, 1px outline, 4px radius, no shadow** | Matches source control drawing; aligns with `elevation-tokens.md` rule "carousel chevrons: --vs-elev-0 + 1px outline border, no shadow". |
| 2026-04-27 | **Slide motion: `transform 300ms var(--vs-ease-standard)`** | `--vs-duration-slow` is the surface-transition step; standard ease keeps the system's mechanical-not-springy character. *(Token unchanged; ms since re-timed to 340 — see Superseded values.)* |
| 2026-04-27 | **Mobile collapse to 2×2 grid (Small cards), no chevrons** | Vince — phones don't have room for Large cards or paging affordance. Two rows × two columns shows four entities at once and keeps thumbs primary. |
| 2026-04-27 | **No card sizing change at this time** | Vince flagged that current Large (344) may need to adapt to constrained layouts. Logged but not actioned in v1.0; revisit when card sizing logic is reworked. |
| 2026-04-27 | **Production rail = primary variant; Performer rail second; Compact third; Hero fourth** | Build order reflects volume of use across the product surface. |
| 2026-04-27 | **Full-width layout = 1×4** | Vince — four cards in a single row is the desktop target for all multi-item rails. Slot width becomes fluid (`calc((100% - 3×16) / 4)`) so paging and visual rhythm always land on a 4-up grid regardless of viewport (subject to intermediate breakpoints). Cards override their intrinsic 200/344 widths in carousel context; image wrap holds 1:1 via `aspect-ratio`. |
| 2026-04-27 | **Multi-page carousels loop endlessly** | Vince — chevrons never bottom out. Implementation: clone the real slides at the end of the track; on next from the last real page, the animated transition lands on the clone, then the track snaps to the normalized index with `transition: none`. Prev wraps the same way in reverse. Page dots reflect the **real** index; clones are `aria-hidden="true"`. |
| 2026-04-27 | **Cards in carousel context use `box-sizing: border-box`** | Cards spec says `content-box` so the hover tint frames the image + text. In carousel context the cumulative 16px-per-card padding overflows the viewport by 64px at 4-up and clips the first/last cards. Border-box pulls padding inside the flex slot — visual frame still works, math is honest, no edge clipping. Single one-line override; no card-spec change. |
| 2026-04-27 | **Source of truth for paged carousels = slide index, not pixel offset** | Vince — cards must stay anchored on browser resize and never expose partial slides from neighbouring pages. Pixel-offset state can't survive a resize because the slot width changes and `offsetPx` no longer aligns to a slot boundary. Slide-index state survives by definition: `translateX = −leftSlideIdx × slotPlusGap` recomputes cleanly at any viewport. Paired with `ResizeObserver` on the viewport for instant re-renders. |
| 2026-04-27 | **`text-wrap: pretty` on `.vs-card__name` and `.vs-carousel__hero-title` in carousel context** | Improves last-line balance on multi-line titles (no orphaned single words). Modern-browser CSS feature with graceful degradation to default wrap. Scoped to carousel context only — doesn't affect cards used outside carousels. |
| 2026-05 (v1.1) | **Reference markup added for all 4 variants; Hero caption block specced (over-image vs under-image placements)** | Spec completeness — copy-paste markup per variant. |
| 2026-07-07 | **Hero = exactly ONE article per page — rule made explicit + CSS hardened** | Vince — the sheet's Hero demo rendered multiple slides per page because the single-class hero sizing rule lost the specificity war to the 1×4 slot-sizing rule. Rule now stated in §4/§6/§11; sizing moved to a (0,3,0) selector; demo slides converted to `<article>` per §9; mobile clone-hide scoped to the Production rail so Hero looping survives ≤600. |
| 2026-07-08 | **`--under` caption re-specced OUTSIDE the aspect-locked frame — `.vs-carousel__captions` strip after `__viewport`** | Vince, July 8 2026 — the v1.1 placement (caption inside the slide `<article>`) was unimplementable: the 16/9 `overflow: hidden` frame with a full-bleed absolute image rendered the caption over the image's upper region and clipped any added height. Surfaced during testing when a campaign landing page dropped its over-image caption for `--under` and it didn't work. New structure: slides carry the image only; one caption per real slide in the strip; inactive captions `hidden`, toggled by the same real-index sync as the dots (`syncIndicators`, hook `data-vs-carousel-captions`). Captions are never cloned. Sheet gained the missing `--under` demo so both placements render live. |
| 2026-07-08 | **Placement guidance made testable — baked-in typography ⇒ `--under`** | Vince, July 8 2026 — during testing the over-image caption collided with typography baked into campaign artwork and became unreadable at narrow widths. Rule: artwork carrying its own typography/lockups, or lacking a quiet lower-left quadrant, **must** use `--under`; over-image **requires** imagery whose lower-left region stays legible under the gradient protect at every breakpoint. Do/don't added to §6. |
| 2026-07-08 | **Hero caption title steps down to Title Black at ≤600 (both placements)** | Vince, July 8 2026 — `t-prime-black` (33/900) is oversized at the mobile collapse. `.vs-carousel__hero-title` steps down one role tier via the √φ named-variant mechanism (`--t-title-size/-lh/-w-blk/-ls-blk`, 26/900) — no new tokens. Supersedes the "no carousel-level type overrides" sentence; the exception is scoped to the Hero caption title only, rail titles unchanged. |
