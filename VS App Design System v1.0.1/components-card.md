# Card (App)

**Platform:** APP · **Category:** Cards & Lists · semantic notice / status card
**Status:** SOLIDIFIED — v1.1 (June 2026; open items resolved June 4 2026 — icons reconciled, width/truncation/tap target locked) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Cards & Lists → Card
**Composes:** Status glyphs — the reconciled circle family from `icons.md` §1.5 (`iconCheckCircle` · `iconWarningCircle` · `iconErrorCircle` · `iconInfoCircle`) · type / color / elevation tokens only
**Composed by:** — (generic notice/status container; no shipped in-system consumers yet)

> A compact, self-contained block that carries a short title + body and an optional action — the generic *notice / status* container. It is NOT the image-led, tappable **Product Card** (`components-product-card.md`) and NOT a promo cell (**Marketing Cards**, `components-marketing-cards.md`) — pick via the component-selection guide, `00-INDEX.md` §1.5. Five semantic **families** × three **layouts**.

> All values use VS design tokens. Raw hex appears only in documentation tables.

---

## 1. Purpose & where used

Carries a short notice, status message, or summary on any app surface: a success/warning/error/info message with an optional follow-up action, or (Neutral) a branded content block such as a service connection (brand-mark slot). For picking between this and its siblings — image-led promo (Marketing Cards), tappable product (Product Card), list rows (List Items) — use the component-selection guide, `00-INDEX.md` §1.5.

## 2. Anatomy

```
┌─────────────────────────────────────────┐  ← --vs-space-lg (16) padding all sides
│ [icon]  Card Title                       │     icon 24 · gap 12 · title on-{family}-container
│         Card Content                     │     body --t-minor · on-surface
│                              Label  →     │  ← footer: label + arrow, bottom-right, on-surface
└─────────────────────────────────────────┘
   radius 4 (--vs-radius-xs)
```

**Parts**

| Part | Class | Notes |
|---|---|---|
| Container | `.vs-card` | Grid: `24px 1fr` (icon column · content column). |
| Leading icon | `.vs-card__icon` | 24×24. Status families = feedback glyph; **Neutral = brand-mark slot** (source shows the Spotify mark). `currentColor`. |
| Title | `.vs-card__title` | `--t-body` / bold. |
| Body | `.vs-card__body` | `--t-minor` / regular. |
| Footer | `.vs-card__footer` | Block/Stacked only. Holds label + arrow, pinned bottom-right. |
| Label | `.vs-card__label` | `--t-minor` / medium. |
| Arrow | `.vs-card__arrow` | 20×20 stroked chevron-arrow, `currentColor`. In Compact it is a direct child (no label). |

## 3. Dimensions & tokens

All values measured from the source design. Where a measured value is off the 8px grid it is normalized to the nearest token (flagged below).

| Property | Source (measured) | Token | Note |
|---|---|---|---|
| Width | 339px | — | **Fluid `100%` of the container** (confirmed Vince, June 4 2026); the 339px source frame is not a fixed width. Demo pins a 320px stage container so the card has something to fill. |
| Corner radius | 4px | `--vs-radius-xs` | Source-faithful. Treats Card as a notice/message container. |
| Padding (all sides) | left 20 · top 16 · btm ~12–16 | `--vs-space-lg` (16) | **Source left = 20px (off-grid, no token); normalized to 16** (matches List Items + Product Card). Vince, June 4 2026. |
| Icon size | 24×24 | — | 24px /* component-locked */ (status glyph / brand-mark slot). |
| Icon → title gap | 12px | `--vs-space-md` | |
| Title → body gap | ~8px | `--vs-space-sm` | Compact tightens to `--vs-space-2xs` (2). |
| Label → arrow gap | ~4px | `--vs-space-xs` | |
| Arrow size | 20×20 | — | 20px /* component-locked */ stroked chevron-arrow. |
| Title type | cap-height 11.8 ≈ 16px / 700 | `--t-body-size` · `--t-body-w-bold` · `--t-body-lh` · `--t-body-ls-bold` | |
| Body type | cap-height 10.2 ≈ 14px / 400 | `--t-minor-size` · `--t-minor-w` · `--t-minor-lh` · `--t-minor-ls` | |
| Label type | 14px / 500 | `--t-minor-size` · `--t-minor-w-med` · `--t-minor-lh` · `--t-minor-ls-med` | Action weight. |
| Elevation (Neutral) | `0 1px ~4px` ink @ 25% | `--vs-elev-1` | Source drew the shadow with gray ink; mapped to the canonical navy-ink `--vs-elev-1` per `elevation-tokens.md`. |

**Zero invented colors** — every fill and ink resolves to an existing `--vs-color-*` semantic token (family bindings in §4.2).

## 4. Variants & modifiers

### 4.1 Layouts

| Layout | Modifier | Min-height | Body alignment | Action | When to choose it |
|---|---|---|---|---|---|
| **Block** | `.vs-card--block` | 133px | Spans both columns — returns to the **padding edge** (left of the title). | `Label →` footer, bottom-right | Body copy gets the full card width — the default notice layout. |
| **Stacked** | `.vs-card--stacked` | 120px | Stays in the content column — **indented under the title**. | `Label →` footer, bottom-right | Body should read as a block under the title (icon column stays clear). |
| **Compact** | `.vs-card--compact` | 73px | Title over body in the content column, vertically centered. | **Trailing arrow only** (no label), centered right | The whole card is one tappable link (arrow = affordance) and copy fits 2 lines. |

The single grid (`24px 1fr` icon · content) drives all three: Block puts the body in `grid-column: 1 / -1` (full width); Stacked keeps it in `grid-column: 2` (indented); Compact reflows to `24px 1fr auto` with the icon and arrow spanning both text rows and vertically centered.

### 4.2 Families — the color rule (held across all 15 source cards)

**Icon + title take the family `on-{family}-container` ink. Body + label + arrow stay neutral (`--vs-color-on-surface`).** Only the leading icon and the title are tinted; everything else is the default ink for the surface.

| Family | Modifier | Container background | Icon + title ink (`on-…-container`) | Elevation |
|---|---|---|---|---|
| **Neutral** | *(none — base `.vs-card`)* | `--vs-color-surface-bright` (white / `#242947`) | `--vs-color-on-surface` (`#04092C` / white) | `--vs-elev-1` (**elevated**) |
| **Success** | `.vs-card--success` | `--vs-color-success-container` — light `#E6FFED` (green-100) / dark `#008442 @ 25%` (green-600) | `--vs-color-on-success-container` — light `#008442` / dark `#85E8A1` | none (flat) |
| **Warning** | `.vs-card--warning` | `--vs-color-warning-container` — light `#FFD5C0` (orange-200) / dark `#FCD72D @ 25%` (yellow-400) | `--vs-color-on-warning-container` — light `#D54700` / dark `#FFE75C` | none (flat) |
| **Error** | `.vs-card--error` | `--vs-color-error-container` — light `#FEECEC` (red-100) / dark `#DC1818 @ 25%` (red-500) | `--vs-color-on-error-container` — light `#9D0706` / dark `#FF7079` | none (flat) |
| **Info** | `.vs-card--info` | `--vs-color-info-container` — light `#D6E6FD` (cobalt-100) / dark `#277CF4 @ 25%` (cobalt-400) | `--vs-color-on-info-container` — light `#003B90` / dark `#AFCEFB` | none (flat) |

Dark-theme values resolve automatically through Approach-A theming — components never write theme-specific color. The dark container tints are the canonical brand color @ 25% over the navy canvas (same pattern as Tags / messaging).

**Neutral is the only elevated family.** In the source, only the three Neutral cards carry a drop shadow (`dy 1, blur ~4, ink @ 25%` → `--vs-elev-1`); the tonal families are flat. (Decision confirmed by Vince, June 4 2026.)

**Choosing a family:** the four semantic families state a status — success confirms, warning cautions, error reports a failure, info orients. **Neutral** is the non-status content block; its icon slot is the brand-mark slot (§7).

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| Default | — | Static tonal / elevated surface. Light↔dark resolves via `[data-theme]` (Approach A) — never side-by-side markup. |
| Tap (Compact only) | whole-card tap | **The entire card is the tap target** — the trailing arrow is the visual affordance, not the only hit area. In production render the Compact card as an `<a>` (or `<button role="link">`) wrapping the content. (Vince, June 4 2026.) No pressed-state visual treatment is documented. |
| Focus (Compact only) | `:focus-visible` | `outline: 2px solid var(--vs-color-primary); outline-offset: 2px` — token-bound. |
| Hover | — | None — app platform (press/release, no hover). |
| Disabled | — | Not defined for this component. Note: **Error is a family (§4.2), not a state** — there is no error *state* on a Card. |

Block / Stacked actions remain the `Label →` footer link; only Compact is whole-card interactive.

## 6. Rules — do / don't

- **Type** — `--t-body-*` / `--t-minor-*` only. No hardcoded type.
- **Color** — semantic container + on-container tokens only; never raw hex; never write theme-specific color (Approach A).
- **The color rule (§4.2)** — only the icon + title take the family ink; body, label, and arrow always stay `--vs-color-on-surface`. Never tint them.
- **Elevation** — `--vs-elev-1` token on Neutral only; never an inline shadow; never add a shadow to the tonal families.
- **Icons** — the leading status glyph is the family's feedback icon from the reconciled **circle family** (June 2026): `iconCheckCircle` = success · `iconWarningCircle` = warning (circle-exclamation) · `iconErrorCircle` = error (circle-X) · `iconInfoCircle` = info. Render 24px in `currentColor` so the family ink drives it. `iconWarningTriangle` is the high-emphasis / page-banner variant and is **not** used here — see `icons.md` → *Status glyph set*. Inline registry paths complete and unmodified — never hand-typed, truncated, or recolored.
- **Neutral brand-mark slot** — accepts any 24px brand logo / custom mark, colored `on-surface`. Source example = Spotify.
- **Body copy** — author to the ≤2-line design target; the 5-line clamp (§7) only prevents catastrophic overflow.
- **When NOT to use:** an image-led, tappable product → **Product Card** (`components-product-card.md`); a campaign/promo cell → **Marketing Cards** (`components-marketing-cards.md`); rows in a vertical list → **List Items** (`components-list-items.md`).
- **Platform boundary:** this spec is app-only. There is no web equivalent of this notice Card; web's `components-cards.md` `(web package)` covers image-led Performer/Production cards — and that different component independently uses a `.vs-card__*` element namespace. Never mix the two vocabularies across platforms.

## 7. Dynamic data slots

No imagery slots — this component never carries performer/production photos (that's Product Card).

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| `.vs-card__icon` | **Status families:** the family's circle glyph (§6) — FIXED per family, never varies. **Neutral:** brand-mark slot — any 24px brand logo / custom mark, `on-surface` ink | Registry SVG from `icons.md` §1.5, inlined complete, 24px `currentColor`; brand marks inlined as-is | — (fixed 24×24 box) | Neutral only: drop the icon `<span>` entirely if no mark is needed |
| `.vs-card__title` | Short notice title | Authored / task input — demo placeholder "Card Title" | No truncation rule shipped — author short titles | Required |
| `.vs-card__body` | Notice / status copy | Authored / task input — demo placeholder "Card Content" | Hard ceiling **5 lines** (`-webkit-line-clamp: 5`), **design target ≤2 lines**; **Compact clamps to 2** (height-bound, 73px). (Vince, June 4 2026.) | Required |
| `.vs-card__label` | Action label (Block/Stacked footer only) | Authored / task input — demo placeholder "Label" | No truncation rule shipped — single short phrase | Omit the whole `__footer` when the card carries no action |
| `.vs-card__arrow` | **NEVER varies** — fixed 20×20 stroked chevron-arrow, `currentColor` | Reference markup (§9) | — | Present wherever an action exists (footer arrow in Block/Stacked; trailing arrow in Compact) |

## 8. Copy & voice

Generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know). Card copy is a short, factual notice — state the status plainly in the family's register (success confirms, warning cautions, error explains what happened, info orients); never alarmist.

| Text slot | Case rule |
|---|---|
| Title | No case transform documented — demo placeholder is "Card Title". Keep it a short noun phrase. |
| Body | No case transform documented — sentence copy authored to fit the ≤2-line target. |
| Label | No case transform documented — demo placeholder is "Label"; a single short action word/phrase. |

## 9. Reference markup & CSS

**Neutral Block** (base `.vs-card`, no family modifier — brand-mark slot):

```html
<article class="vs-card vs-card--block">
  <span class="vs-card__icon"><!-- 24×24 brand mark, currentColor / as-is --></span>
  <h3 class="vs-card__title">Card Title</h3>
  <p class="vs-card__body">Card Content</p>
  <div class="vs-card__footer">
    <span class="vs-card__label">Label</span>
    <span class="vs-card__arrow"><!-- 20×20 arrow --></span>
  </div>
</article>
```

**Block / Stacked, semantic family** (identical markup; the layout modifier flips body alignment + height):

```html
<article class="vs-card vs-card--block vs-card--success">
  <span class="vs-card__icon"><!-- 24×24 currentColor glyph — inline iconCheckCircle complete --></span>
  <h3 class="vs-card__title">Card Title</h3>
  <p class="vs-card__body">Card Content</p>
  <div class="vs-card__footer">
    <span class="vs-card__label">Label</span>
    <span class="vs-card__arrow"><!-- 20×20 arrow --></span>
  </div>
</article>
```

**Compact** (trailing arrow, no label/footer — whole card is the tap target):

```html
<article class="vs-card vs-card--compact vs-card--info">
  <span class="vs-card__icon"><!-- 24×24 glyph — inline iconInfoCircle complete --></span>
  <h3 class="vs-card__title">Card Title</h3>
  <p class="vs-card__body">Card Content</p>
  <span class="vs-card__arrow"><!-- 20×20 arrow --></span>
</article>
```

**Neutral** = base `.vs-card` with no family modifier. Drop the icon `<span>` if no mark is needed. Fill the icon comments with the complete registry glyph paths from `assets/icons/` (§6) — never truncated. The contact-sheet's `.vs-card-stack` (320px column) is demo scaffolding only, not part of the component.

**Reference CSS (as shipped — token-bound).** The single grid (`24px 1fr`) drives all three layouts. Neutral is the base `.vs-card` (surface-bright + `--vs-elev-1`); the four semantic families flip the container background + icon/title ink and drop the shadow. Size-scale radius only (`--vs-radius-xs` = 4).

```css
/* ── Base (Neutral) — elevated surface-bright card ── */
.vs-card {
  display: grid;
  grid-template-columns: 24px 1fr;            /* icon column · content column */
  grid-template-rows: auto auto 1fr;          /* title · body · footer (bottom) */
  column-gap: var(--vs-space-md);             /* 12 — icon → title */
  row-gap: var(--vs-space-sm);                /* 8 — title → body */
  box-sizing: border-box;
  width: 100%;                                /* fluid — fills its container */
  padding: var(--vs-space-lg);                /* 16 */
  border-radius: var(--vs-radius-xs);         /* 4 */
  background: var(--vs-color-surface-bright);  /* Neutral default: white / #242947 */
  box-shadow: var(--vs-elev-1);               /* Neutral = the only elevated family */
  color: var(--vs-color-on-surface);          /* body · label · arrow ink */
}
.vs-card__icon {
  grid-column: 1; grid-row: 1;
  width: 24px; height: 24px;                  /* component-locked — status glyph / brand-mark slot */
  color: var(--vs-color-on-surface);
}
.vs-card__icon svg { display: block; width: 100%; height: 100%; }
.vs-card__title {
  grid-column: 2; grid-row: 1; align-self: center; margin: 0;
  font-size: var(--t-body-size);              /* 16 */
  font-weight: var(--t-body-w-bold);          /* 700 */
  line-height: var(--t-body-lh);
  letter-spacing: var(--t-body-ls-bold);
  color: var(--vs-color-on-surface);
}
.vs-card__body {
  margin: 0;
  font-size: var(--t-minor-size);             /* 14 */
  font-weight: var(--t-minor-w);              /* 400 */
  line-height: var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls);
  color: var(--vs-color-on-surface);
  /* Truncation: hard ceiling 5 lines; design target ≤2 */
  display: -webkit-box;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 5;
  overflow: hidden;
}
.vs-card__footer {
  grid-column: 1 / -1; grid-row: 3;
  align-self: end; justify-self: end;
  display: inline-flex; align-items: center; gap: var(--vs-space-xs);  /* 4 — label → arrow */
  margin-top: var(--vs-space-sm);
  color: var(--vs-color-on-surface);
}
.vs-card__label {
  font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w-med);          /* 500 — action label */
  line-height: var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls-med);
}
.vs-card__arrow { width: 20px; height: 20px; flex-shrink: 0; color: var(--vs-color-on-surface); }
.vs-card__arrow svg { display: block; width: 100%; height: 100%; }

/* ── Layout: BLOCK (133) — body spans full width at the padding edge ── */
.vs-card--block { min-height: 133px; }
.vs-card--block .vs-card__body { grid-column: 1 / -1; grid-row: 2; }

/* ── Layout: STACKED (120) — body indented under the title ── */
.vs-card--stacked { min-height: 120px; }
.vs-card--stacked .vs-card__body { grid-column: 2; grid-row: 2; }

/* ── Layout: COMPACT (73) — icon + (title/body) + trailing arrow, centered ── */
.vs-card--compact {
  grid-template-columns: 24px 1fr auto;
  grid-template-rows: auto auto;
  align-items: center;
  min-height: 73px;
  row-gap: var(--vs-space-2xs);               /* 2 — tighter title/body */
}
.vs-card--compact .vs-card__icon  { grid-column: 1; grid-row: 1 / -1; align-self: center; }
.vs-card--compact .vs-card__title { grid-column: 2; grid-row: 1; align-self: end; }
.vs-card--compact .vs-card__body  { grid-column: 2; grid-row: 2; align-self: start; -webkit-line-clamp: 2; }  /* height-bound */
.vs-card--compact .vs-card__arrow { grid-column: 3; grid-row: 1 / -1; align-self: center; }
/* Compact action = whole card is the tap target. In production render the card as <a> / <button role="link">. */
.vs-card--compact { cursor: pointer; }
.vs-card--compact:focus-visible { outline: 2px solid var(--vs-color-primary); outline-offset: 2px; }

/* ── Families — tonal container + on-container ink for icon & title; flat (no shadow) ── */
.vs-card--success { background: var(--vs-color-success-container); box-shadow: none; }
.vs-card--success .vs-card__icon,
.vs-card--success .vs-card__title { color: var(--vs-color-on-success-container); }
.vs-card--warning { background: var(--vs-color-warning-container); box-shadow: none; }
.vs-card--warning .vs-card__icon,
.vs-card--warning .vs-card__title { color: var(--vs-color-on-warning-container); }
.vs-card--error   { background: var(--vs-color-error-container); box-shadow: none; }
.vs-card--error   .vs-card__icon,
.vs-card--error   .vs-card__title { color: var(--vs-color-on-error-container); }
.vs-card--info    { background: var(--vs-color-info-container); box-shadow: none; }
.vs-card--info    .vs-card__icon,
.vs-card--info    .vs-card__title { color: var(--vs-color-on-info-container); }
/* Neutral = base .vs-card (surface-bright + elev-1, on-surface ink). Dark values resolve via [data-theme="dark"] — no theme-specific color here. */
```

## 10. Accessibility

- **Compact tap target** — the whole card (min-height 73px ≥ 48px target) is interactive; render it as an `<a>` (or `<button role="link">`) wrapping the content, with the token-bound `:focus-visible` outline (`--vs-color-primary`). The arrow alone is never the hit area.
- **Block / Stacked action** — the `Label →` footer is the interactive element; keep label + arrow inside one link so they share a single hit area.
- Status glyphs and the arrow are decorative — mark their SVGs `aria-hidden="true"` (as shipped in the demo); the title + body carry the meaning.
- Title ships as `<h3>` — adjust heading level to the page outline without changing classes.
- All family ink pairs resolve to semantic `on-…-container` tokens; dark contrast is evaluated on `--vs-color-surface` (`#101435`), per system rule.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (title, body, label, Neutral brand mark), and layout/family selection from §4.
> **You may NOT change:** class names, DOM structure, token bindings, the §4.2 color rule, states, dimensions (padding 16 / radius 4 / icon 24 / arrow 20 / min-heights 133·120·73), clamp values, or the Compact whole-card tap behavior — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-06-04 | Padding normalized **20 → 16** (`--vs-space-lg`) | Source left padding 20px is off-grid with no token; 16 matches List Items + Product Card. (Vince) |
| 2026-06-04 | Width **fluid `100%`** — 339px source frame is not a fixed width | Card fills its container; demo pins a 320px stage only so the card has something to fill. (Vince) |
| 2026-06-04 | **Neutral is the only elevated family** (`--vs-elev-1`); tonal families flat | Only the three Neutral source cards carry a drop shadow. (Vince) |
| 2026-06-04 | Body truncation: **hard ceiling 5 lines, design target ≤2; Compact clamps 2** | The 5-line clamp only prevents catastrophic overflow; author copy to two lines; Compact is height-bound (73px). (Vince) |
| 2026-06-04 | **Compact action = whole-card tap** — render as `<a>`/`<button role="link">` | The trailing arrow is the affordance, not the only hit area; Block/Stacked keep the `Label →` footer link. (Vince) |
| 2026-06 | **Icon system reconciled** to the all-circle status family: success `iconCheckCircle` · warning `iconWarningCircle` (circle-exclamation) · error `iconErrorCircle` (now a true circle-X) · info `iconInfoCircle`. The former `iconErrorCircle` (circle-exclamation) art was renamed to `iconWarningCircle`; `iconWarningTriangle` is retained as the high-emphasis / page-banner variant. Demo wired to these named assets. | One consistent status set VS-wide — see `icons.md` → *Status glyph set*. **Web note:** because `iconErrorCircle`'s art changed circle-! → circle-X, web messaging's error glyph also becomes a circle-X (intended VS-wide standardization); web's *warning* glyph still uses the triangle pending Vince's call on whether web adopts the circle-! default. |

## Changelog

- **v1.1 — June 4 2026.** Resolved the four open items: icon system reconciled to the all-circle status family (success/warning-circle/error-X/info; triangle = emphasis variant) and demo wired to named assets; width confirmed fluid `100%`; body truncation set (5-line ceiling, ≤2 target; Compact 2); Compact tap target = whole card. Spec + contact-sheet demo updated together.
- **v1.0 — June 4 2026.** Built from the source design. 5 families × 3 layouts, light + dark. Padding normalized 20→16 (off-grid); radius 4 source-faithful; Neutral elevated / semantic flat; brand-mark slot for Neutral. All values tokenized; spec + contact-sheet demo shipped together.
