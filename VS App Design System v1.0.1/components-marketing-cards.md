# Marketing Cards (App)

**Platform:** APP · **Category:** Containment · brand-expression promo card
**Status:** SOLIDIFIED — v1.0 (June 2026; copy-lockup fix same day) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → **Cards & Lists** tab → **Marketing Cards** section
**Composes:** Outline button `--sm` (`components-buttons.md`) with white on-image ink · shared photo layer `.vs-pcard__ph` (`components-product-card.md`) · performer imagery via `shared/performer-images.md`
**Composed by:** — (placed directly on brand / marketing surfaces; no component consumers registered)

> An image-led promotional card for brand / marketing surfaces. It always carries a photo, a short overline, a headline, optional subcopy, and an optional button. Distinct from the **Product Card** (event listing, `components-product-card.md`) and the **Card** (semantic notice, `components-card.md`).

---

## 1. Purpose & where used

Campaign / promo cells on brand and marketing surfaces — the card that sells a moment, not a specific listing. Choosing between this, the Product Card, and the Card is covered by the component-selection guide (`00-INDEX.md` §1.5): image-led promo/campaign cell → **Marketing Cards**; tappable product in a grid/carousel → Product Card; notice/status block → Card.

## 2. Anatomy

```
┌───────────────────────────────┐  ← photo fills the card (cover); radius 8
│                               │     optional flat #04092C @ 50% scrim over photo
│         OVERLINE              │  ← --t-detail, bold, caps · white
│      Headline · 4 lines max   │  ← --t-subhead 18/500 · white · ≤4 lines
│   Subcopy goes here. Up to    │  ← --t-minor 14/400 · white · ≤3 lines
│   3 lines of supporting copy. │
│      [ Optional Button ]      │  ← Outline button, white on-image ink
└───────────────────────────────┘
   padding 16 all sides
```

| Part | Class | Notes |
|---|---|---|
| Container | `.vs-mcard` | `position:relative; overflow:hidden`. Radius 8. White text, **theme-independent**. |
| Photo | `.vs-pcard__ph` *(reused)* | Absolute `inset:0`, `cover`. Real cards use `<img>`; demo reuses the shared performer photo. |
| Scrim | `.vs-mcard__scrim` | Absolute `inset:0`. Flat `#04092C @ 50%` when scrim is on; transparent when off. |
| Copy block | `.vs-mcard__body` | Absolute `inset:0`, flex column, padding 16. |
| Overline | `.vs-mcard__overline` | `--t-detail` bold caps. |
| Headline | `.vs-mcard__headline` | `--t-subhead` 18 / 500, ≤4 lines (clamp). |
| Subcopy | `.vs-mcard__sub` | `--t-minor` 14 / 400, ≤3 lines (clamp). |
| Button | `.vs-mcard__btn` | **Reuses** `.vs-btn vs-btn--outline vs-btn--sm` with white on-image ink. |

The card is a **dark brand surface**: the photo carries the color, and white text sits on top.

## 3. Dimensions & tokens

Copy-block values measured from the source SVGs (240-wide content frame, text outlined to paths — measured, not eyeballed); off-grid values normalized to the nearest token.

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Corner radius | `--vs-radius-sm` | 8 | Source-faithful (rect `rx` 8). |
| Padding (all sides) | `--vs-space-lg` | 16 | Measured left/bottom ≈ 16.5 · top ≈ 19.4 → normalized to 16 (matches Card / Product Card). |
| Item spacing (overline · headline-block · button) | `--vs-space-sm` | 8 | Source "Layout and spacing": wrapper item-spacing **8**, padding 16. |
| Headline → subcopy | — | 0 | Headline + Subcopy are **one group** (source item-spacing 0); they stack tight on line-height. |
| Overline type | `--t-detail-size` · `--t-detail-w-bold` · `--t-detail-caps-lh` · `--t-detail-caps-ls` · `--t-detail-caps-tt` | 12 · bold · caps | Measured cap-height ≈ 8.9 (~12px, caps). Eyebrow = bold + caps (VS overline default). |
| Headline type | `--t-subhead-size` · `--t-subhead-w` · `--t-subhead-lh` · `--t-subhead-ls` | 18 / 500 | Translated old→new: source old-token **Title/SM** (18) → `--t-subhead` (18). Subhead 18 / Medium. |
| Subcopy type | `--t-minor-size` · `--t-minor-w` · `--t-minor-lh` · `--t-minor-ls` | 14 / 400 | Source 54px / 3 lines ≈ 18 lh. |
| Button | reuse `.vs-btn--outline .vs-btn--sm` | height sm (32) · radius `--vs-radius-xs` (4) | Source 127 × 25, `rx` 3.5 → normalized. Source Buttons anatomy: Size Small · Fill Outline · Base Color White. **Medium weight (`--t-detail-w-med` at sm) and no underline inherit from the base `.vs-btn`** — all app button labels are Medium since July 8 2026 (Vince); no per-use override. |
| Button pressed fill | `--vs-white-10` | `#FFFFFF19` | White @ 10% press overlay on the on-image Outline button (shipped demo). |
| Scrim | `--vs-dark-50` | `#04092C7F` (both themes) | Flat navy @ 50% — solid overlay, not a gradient. |
| Text ink | `--vs-white` | `#FFFFFF` (both themes) | Always white — theme-independent. |

**Type translation (old source token → new √φ token).** The source files use the *old* type tokens; these are translated to the new `--t-*` scale (never carried over by name):

| Source (old) | px | New √φ token |
|---|---|---|
| Overline/Bold | 12 | `--t-detail` + bold + caps |
| Title/SM | 18 | `--t-subhead` (Medium 500) |
| Small/Regular | 14 | `--t-minor` (Regular 400) |

**Zero invented colors / type** — every value resolves to an existing new-system token. No scoped `--vs-mcard-*` vars are minted.

## 4. Variants & modifiers

Per Vince (June 4 2026), this version documents **exactly these eight variants** — all **Image = Yes** (photo present):

| # | Aspect ratio | Alignment | Scrim ("Gradient") | Classes |
|---|---|---|---|---|
| 1 | 5:4 Landscape | Center | On | `vs-mcard--landscape vs-mcard--center vs-mcard--scrim` |
| 2 | 5:4 Landscape | Center | Off | `vs-mcard--landscape vs-mcard--center` |
| 3 | 5:4 Landscape | Left | On | `vs-mcard--landscape vs-mcard--left vs-mcard--scrim` |
| 4 | 5:4 Landscape | Left | Off | `vs-mcard--landscape vs-mcard--left` |
| 5 | 4:5 Portrait | Center | On | `vs-mcard--portrait vs-mcard--center vs-mcard--scrim` |
| 6 | 4:5 Portrait | Center | Off | `vs-mcard--portrait vs-mcard--center` |
| 7 | 4:5 Portrait | Left | On | `vs-mcard--portrait vs-mcard--left vs-mcard--scrim` |
| 8 | 4:5 Portrait | Left | Off | `vs-mcard--portrait vs-mcard--left` |

The source component also defines an **Image = No** solid-fill (`#312784` indigo-500) treatment; it is **out of scope** for v1.0 and is not used in the demo or this spec.

**Choosing along each axis:**

- **Ratio** — `--landscape` (5:4) for wide promo slots; `--portrait` (4:5) for tall/column slots. The card is fluid `width:100%`; the ratio modifier sets its shape.
- **Alignment**
  - **Center (default, `--center`)** — copy block centered horizontally and vertically; text centered.
  - **Left (`--left`)** — copy block **anchored to the bottom of the card and flows upward**; text left-aligned. (Vince, June 4 2026.)
- **Scrim (`--scrim`)** — a **flat `#04092C` @ 50%** overlay (`--vs-dark-50`) for text legibility. The source Figma property is named **"Gradient"** for legacy reasons, but it renders as a **solid 50% navy**, never a literal gradient. (Vince, June 4 2026 — *"We used to use a gradient overlay, now we use a flat #04092C with 50% opacity, which is how the source files read."*) This keeps Marketing Cards compliant with the brand rule that gradients are accents only, never fills/overlays.
  - **Scrim On** (matrix "Gradient = True") — use when the photo is bright/busy and would otherwise wash out the copy.
  - **Scrim Off** (matrix "Gradient = False") — use when the photo is already dark enough behind the copy.

> Naming note: the property is surfaced as **"Gradient"** to match the Figma source, but a rename to **"Scrim"** is recommended for the system since it no longer uses a gradient. Flagged for Vince — not changed unilaterally.

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| Default | — | Static presentation surface; the card itself has no hover/press states. |
| Theme (light/dark) | `[data-theme]` | **Theme-independent.** Text is always white and the surface stays dark in both light and dark mode (it does not theme-resolve). The demo therefore shows a single set, not light/dark pairs. |
| Button pressed | `:active` on `.vs-btn--outline` | White @ 10% fill (`--vs-white-10`) press overlay — per the shipped demo. |
| Button focus | keyboard focus | The Optional Button is a real `<a>`/`<button>` with its own focus ring (inherited from the base Button). |

## 6. Rules — do / don't

- **Photo always present** (Image = Yes) — `cover`, focal biased slightly up so figures stay framed across ratios.
- **Scrim is `--vs-dark-50`, never a gradient** (brand rule: gradients are accents only, never fills/overlays).
- **Button = composition, not a new variant** — reuse the existing **Outline** button (`components-buttons.md`) at the **sm** size; the only addition is white on-image ink (border + label), a documented on-image context override. Medium label weight and no underline come from the base `.vs-btn` (all app button labels Medium since July 8 2026 — Vince; never restate them here). Drop the `<a>` when no button is needed.
- **Photo layer** — the demo reuses `.vs-pcard__ph` (the shared performer photo from Product Card); production uses a real `<img>`.
- **Type / color / radius / spacing — tokens only**; no raw hex, no hardcoded type, no inline shadow.
- **When NOT to use:** a tappable event listing → **Product Card** (`components-product-card.md`); a notice/status/summary block → **Card** (`components-card.md`).
- Platform boundary: this spec is app-only; no web Marketing Card spec exists in the system today.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Photo | Campaign / promo image | Production: real `<img>`, `cover`, focal bias `center 28%`. Performer imagery always resolves through `shared/performer-images.md` (catalog-first; varied sets on dense layouts) — never a hardcoded URL. | Crops via `cover` at both ratios | Not defined in v1.0 (photo is required — Image = Yes); no image-fail state documented — see Open items |
| Overline | Short eyebrow / campaign kicker | Marketing copy | No clamp defined in v1.0 — keep to a single short line | Not defined in v1.0 (shown in all source variants) |
| Headline | Campaign headline | Marketing copy | Clamps at **4 lines** (`-webkit-line-clamp`), matching the source "4 lines max" label | Required |
| Subcopy | Supporting copy | Marketing copy · **optional** | Clamps at **3 lines** (`-webkit-line-clamp`), matching the source "3 lines max" label | Omit the `<p>` when unused |
| Button label | CTA text | Marketing copy · **optional** | Keep to one line (base Button rule) | Drop the `<a>` when no button is needed |

**Never varies:** white ink / theme independence, scrim value (`--vs-dark-50`), radius, padding, item spacing, alignment/anchoring behavior per variant.

## 8. Copy & voice

- **Overline** — authored as a short kicker; rendered ALL CAPS by the token stack (`--t-detail-caps-tt`), never hand-uppercased in content.
- **Headline / Subcopy** — sentence-form marketing copy; no case transform.
- **Button** — CTA, always **Title Case** (brand rule).
- **Tone** — this is a marketing surface: copy follows `shared/brand-guidelines.md` §8 Tone and voice (Relatable · Reliable · Energetic · Entertaining · Plugged in), leaning on the **Super Fan** archetype (fan-to-fan, energized, celebratory, inclusive) with Trusted Partner clarity. Intended connotation: **celebratory-promotional — inspire, never drive FOMO**; urgency messaging belongs to the messaging/urgency components, not this card. Write out "Vivid Seats"; contractions welcome.

## 9. Reference markup & CSS

Production markup uses a real `<img>` for the photo layer; the demo substitutes `<div class="vs-pcard__ph" aria-hidden="true"></div>` (the shared background-image placeholder). The scrim node is kept in every variant and is transparent unless `--scrim` is set (matches the shipped demo).

```html
<!-- 1 · 5:4 Landscape · Center · Scrim On -->
<article class="vs-mcard vs-mcard--landscape vs-mcard--center vs-mcard--scrim">
  <img class="vs-pcard__ph" src="…" alt="">
  <div class="vs-mcard__scrim"></div>
  <div class="vs-mcard__body">
    <p class="vs-mcard__overline">Overline</p>
    <h3 class="vs-mcard__headline">Headline · 4 lines max</h3>
    <p class="vs-mcard__sub">Subcopy goes here. Up to 3 lines.</p>
    <a class="vs-btn vs-btn--outline vs-btn--sm vs-mcard__btn" href="…">Optional Button</a>
  </div>
</article>

<!-- 2 · 5:4 Landscape · Center · Scrim Off -->
<article class="vs-mcard vs-mcard--landscape vs-mcard--center">
  <img class="vs-pcard__ph" src="…" alt="">
  <div class="vs-mcard__scrim"></div>
  <div class="vs-mcard__body">
    <p class="vs-mcard__overline">Overline</p>
    <h3 class="vs-mcard__headline">Headline · 4 lines max</h3>
    <p class="vs-mcard__sub">Subcopy goes here. Up to 3 lines.</p>
    <a class="vs-btn vs-btn--outline vs-btn--sm vs-mcard__btn" href="…">Optional Button</a>
  </div>
</article>

<!-- 3 · 5:4 Landscape · Left · Scrim On -->
<article class="vs-mcard vs-mcard--landscape vs-mcard--left vs-mcard--scrim">
  <img class="vs-pcard__ph" src="…" alt="">
  <div class="vs-mcard__scrim"></div>
  <div class="vs-mcard__body">
    <p class="vs-mcard__overline">Overline</p>
    <h3 class="vs-mcard__headline">Headline · 4 lines max</h3>
    <p class="vs-mcard__sub">Subcopy goes here. Up to 3 lines.</p>
    <a class="vs-btn vs-btn--outline vs-btn--sm vs-mcard__btn" href="…">Optional Button</a>
  </div>
</article>

<!-- 4 · 5:4 Landscape · Left · Scrim Off -->
<article class="vs-mcard vs-mcard--landscape vs-mcard--left">
  <img class="vs-pcard__ph" src="…" alt="">
  <div class="vs-mcard__scrim"></div>
  <div class="vs-mcard__body">
    <p class="vs-mcard__overline">Overline</p>
    <h3 class="vs-mcard__headline">Headline · 4 lines max</h3>
    <p class="vs-mcard__sub">Subcopy goes here. Up to 3 lines.</p>
    <a class="vs-btn vs-btn--outline vs-btn--sm vs-mcard__btn" href="…">Optional Button</a>
  </div>
</article>

<!-- 5 · 4:5 Portrait · Center · Scrim On -->
<article class="vs-mcard vs-mcard--portrait vs-mcard--center vs-mcard--scrim">
  <img class="vs-pcard__ph" src="…" alt="">
  <div class="vs-mcard__scrim"></div>
  <div class="vs-mcard__body">
    <p class="vs-mcard__overline">Overline</p>
    <h3 class="vs-mcard__headline">Headline · 4 lines max</h3>
    <p class="vs-mcard__sub">Subcopy goes here. Up to 3 lines.</p>
    <a class="vs-btn vs-btn--outline vs-btn--sm vs-mcard__btn" href="…">Optional Button</a>
  </div>
</article>

<!-- 6 · 4:5 Portrait · Center · Scrim Off -->
<article class="vs-mcard vs-mcard--portrait vs-mcard--center">
  <img class="vs-pcard__ph" src="…" alt="">
  <div class="vs-mcard__scrim"></div>
  <div class="vs-mcard__body">
    <p class="vs-mcard__overline">Overline</p>
    <h3 class="vs-mcard__headline">Headline · 4 lines max</h3>
    <p class="vs-mcard__sub">Subcopy goes here. Up to 3 lines.</p>
    <a class="vs-btn vs-btn--outline vs-btn--sm vs-mcard__btn" href="…">Optional Button</a>
  </div>
</article>

<!-- 7 · 4:5 Portrait · Left · Scrim On -->
<article class="vs-mcard vs-mcard--portrait vs-mcard--left vs-mcard--scrim">
  <img class="vs-pcard__ph" src="…" alt="">
  <div class="vs-mcard__scrim"></div>
  <div class="vs-mcard__body">
    <p class="vs-mcard__overline">Overline</p>
    <h3 class="vs-mcard__headline">Headline · 4 lines max</h3>
    <p class="vs-mcard__sub">Subcopy goes here. Up to 3 lines.</p>
    <a class="vs-btn vs-btn--outline vs-btn--sm vs-mcard__btn" href="…">Optional Button</a>
  </div>
</article>

<!-- 8 · 4:5 Portrait · Left · Scrim Off -->
<article class="vs-mcard vs-mcard--portrait vs-mcard--left">
  <img class="vs-pcard__ph" src="…" alt="">
  <div class="vs-mcard__scrim"></div>
  <div class="vs-mcard__body">
    <p class="vs-mcard__overline">Overline</p>
    <h3 class="vs-mcard__headline">Headline · 4 lines max</h3>
    <p class="vs-mcard__sub">Subcopy goes here. Up to 3 lines.</p>
    <a class="vs-btn vs-btn--outline vs-btn--sm vs-mcard__btn" href="…">Optional Button</a>
  </div>
</article>
```

```css
.vs-mcard {
  position: relative; width: 100%; overflow: hidden;
  border-radius: var(--vs-radius-sm);          /* 8 */
  color: var(--vs-white);                          /* always white — theme-independent */
  isolation: isolate;
}
.vs-mcard--landscape { aspect-ratio: 5 / 4; }
.vs-mcard--portrait  { aspect-ratio: 4 / 5; }
/* Photo layer — production <img>. (Demo reuses the shared Product Card placeholder,
   a background-image div with background-position: center 28% — same focal bias.) */
.vs-mcard .vs-pcard__ph { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: center 28%; z-index: 0; }
.vs-mcard__scrim { position: absolute; inset: 0; z-index: 1; }
.vs-mcard--scrim .vs-mcard__scrim { background: var(--vs-dark-50); }   /* flat #04092C @ 50% */
.vs-mcard__body {
  position: absolute; inset: 0; z-index: 2; box-sizing: border-box;
  display: flex; flex-direction: column;
  padding: var(--vs-space-lg);                     /* 16 */
}
.vs-mcard--center .vs-mcard__body { align-items: center;     justify-content: center;   text-align: center; }
.vs-mcard--left   .vs-mcard__body { align-items: flex-start; justify-content: flex-end; text-align: left; }
.vs-mcard__overline { margin: 0; font-size: var(--t-detail-size); font-weight: var(--t-detail-w-bold);
  line-height: var(--t-detail-caps-lh); letter-spacing: var(--t-detail-caps-ls); text-transform: var(--t-detail-caps-tt); }
.vs-mcard__headline { margin: var(--vs-space-sm) 0 0; font-size: var(--t-subhead-size); font-weight: var(--t-subhead-w);
  line-height: var(--t-subhead-lh); letter-spacing: var(--t-subhead-ls);
  display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 4; overflow: hidden; }   /* overline → headline 8 */
.vs-mcard__sub { margin: 0; font-size: var(--t-minor-size); font-weight: var(--t-minor-w);
  line-height: var(--t-minor-lh); letter-spacing: var(--t-minor-ls);
  display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 3; overflow: hidden; }   /* headline → subcopy 0 (grouped) */
.vs-mcard__btn { margin-top: var(--vs-space-sm); }   /* group → button 8 */
/* Optional Button = Outline button + white on-image ink; never underlined (Vince).
   Label weight (Medium 500) + text-decoration:none inherit from the base .vs-btn
   (components-buttons.md) — the former per-use medium override was retired July 8 2026
   when the base label weight went Medium system-wide (Vince). */
.vs-mcard .vs-btn--outline { color: var(--vs-white); box-shadow: inset 0 0 0 1.5px var(--vs-white); }
.vs-mcard .vs-btn--outline:active:not(:disabled) { background: var(--vs-white-10); }   /* pressed — per the shipped demo */
```

## 10. Accessibility

- Photo `<img>` is decorative when the overline/headline already carry the message → `alt=""`. If the image conveys unique information, give it a real `alt`.
- White text on the photo: when the photo is bright, **use the scrim** to hold WCAG AA (4.5:1) for the body copy. Scrim-off variants are only safe over sufficiently dark imagery — verify contrast per image.
- The Optional Button is a real `<a>`/`<button>` with its own focus ring; the card is not a single giant link unless product requires it.
- No animation of its own — no reduced-motion behavior to define.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (photo, overline, headline, subcopy, button label / presence), and variant selection from §4 (ratio × alignment × scrim).
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions, line clamps, the white theme-independent ink, the flat `--vs-dark-50` scrim, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Open items (pending Vince eyeball — static-validated only)

1. **Vertical anchoring of the Center variant** — implemented as centered (both axes); Left is bottom-anchored (source = "Bottom left"). Confirm Center should be centered (vs. also bottom-anchored).
2. **"Gradient" → "Scrim" rename** — recommend renaming the source property since it renders as a flat 50% navy; not changed unilaterally.
3. **Headline max width / wrapping** — 4-line clamp set; confirm behavior at very wide fluid widths.
4. No headless renderer in the sandbox → demo is token-resolved + structurally balanced, **pending Vince eyeball**.
5. *(Phase 2, July 6 2026)* No image-fail/empty state is defined for the required photo layer, and the overline has no clamp — undefined in v1.0, recorded rather than invented.

---

## Changelog

- **v1.0 — June 4 2026.** Built from the marketing-cards source set (copy-block geometry measured, not eyeballed). 8 variants (5:4 + 4:5 × center/left × scrim on/off), all Image=Yes. Flat `#04092C@50%` scrim (not a gradient); white text, theme-independent; Outline button reused with white on-image ink. Spec + contact-sheet demo shipped together.
  - *Fix (same day):* tightened the copy lockup to source spacing — item-spacing **8** (overline · headline-block · button), headline→subcopy **0** (grouped) — replacing the too-loose 16/12/16. Optional Button set to **medium** weight and **no underline**.
- **Phase-2 restructure — July 6 2026.** Poured into the component template (layout only — zero value changes). 1:1 ratio dropped from the out-of-scope note (pre-approved, Vince July 4 — not used). §9 aligned to the shipped demo: scoped `text-decoration:none` superseded (base `.vs-btn` owns it), pressed-state `--vs-white-10` rule documented.

## Superseded values (footnote — never build from this section)

| Superseded | Was | Dropped | Why |
|---|---|---|---|
| Scoped underline reset | `.vs-mcard .vs-btn { text-decoration: none; … }` | July 6 2026 | Base `.vs-btn` (`components-buttons.md`) owns `text-decoration:none` ("button-as-`<a>` never underlines") — shared behavior lives on the base, not per-use patches. Rendered result unchanged. |
| Scrim node comment | reference-markup comment "present only when scrim is On" | July 6 2026 | Shipped demo keeps `.vs-mcard__scrim` in all 8 variants (transparent without `--scrim`); anatomy already read "transparent when off". §9 matches the demo. |
