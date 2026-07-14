# Tags & Chips (App)

**Platform:** APP · **Category:** Labels & Selection — PART A: Tags (inline pill · Deal Score Tag · Pulse Notification Dot) · PART B: Chips (Action · Multi-Select · Single-Select · Avatar)
**Status:** SOLIDIFIED — v1.0 (May 2026 build · June 1 2026 tags-rebuild correction pass baked in) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Chips & Tags → PART A — Tags · PART B — Chips
**Composes:** foundation tokens (`color-tokens.md` · `shape-tokens.md` · `motion-tokens.md` · `vs-type-tokens.css`) · optional 12px icon slot from the `icons.md` registry
**Composed by:** Tags/Deal Score ← Product Card (`components-product-card.md`), Performer Card (`components-performer-card.md`), List Items (`components-list-items.md`), Seat Listing (`components-seat-listing.md`), Order Card (`components-order-card.md`), Recently Viewed (`components-recent-card.md`) · Chips ← Filter Row (`components-filter-row.md`), Section Filters (`components-section-filters.md`), Filters Panel (`components-filters-panel.md`), Shop category rail (`screen-shop.md`)
**Shared logic:** Deal Score score→tier classification → `deal-score.md`; this file owns only the **app styling** of those tiers.

> **Tags** are small (20px) non-interactive pill labels for category/status/metadata; **Chips** are taller (34px) interactive pill controls for filtering and selecting. Tapping never does anything on a Tag; a Chip is always a `<button>`. Component-selection guide: `00-INDEX.md` §1.5. The web equivalents are Badges (`components-badges.md` (web package)) and web Chips (`chips-and-filter-row.md` (web package)) — do not carry values across.

> **Indigo → Cobalt rebrand scope (Q2-A, May 2026 — corrected June 1 2026):** The rebrand applies only to **interactive controls** (Chips, Buttons, Inputs), which use `--vs-color-primary-container` / `--vs-color-on-primary-container`. **Tags are semantic labels, not controls — they keep all SEVEN original families, with Indigo and Cobalt as SEPARATE families.** They do not merge. Tags reference the dedicated `--vs-color-tag-*` token set (see `color-tokens.md`).
>
> **Dark-mode contrast** for tags is evaluated against `--vs-color-surface` (`#101435`, the raised card surface tags sit on), **not** the `#04092C` page canvas. (Vince, June 1 2026.)

---

# PART A — TAGS

## 1. Purpose & where used

Tags are non-interactive (or lightly interactive) inline labels that convey category, status, or metadata. They sit inside cards, list items, and search results. They are **smaller and lighter** than Chips (20px vs 34px — Part B below) and do not carry the full press/focus affordances of interactive controls. Part A also covers two specialised label primitives that ride along with tags everywhere they ship: the **Deal Score Tag** (ticket-listing deal quality) and the **Pulse Notification Dot** (new/time-sensitive listing signal).

## 2. Anatomy

### 2.1 Tag

```
┌──────────────────────┐
│  [icon?]  Label       │  ← .vs-tag
└──────────────────────┘
   ↑
  8px H padding (--vs-space-sm)
  20px height (component-locked)
  border-radius: --vs-radius-full (pill)
  font: --t-detail-w-med (12/500)
  [icon?] = OPTIONAL 12×12 glyph (.vs-tag__icon), gap --vs-space-xs (4px)
```

### 2.2 Deal Score Tag

A score row = a **`__badge`** (the number, a 25×18 rounded rect, `--t-nano` bold) + a **label** (`--t-detail-w-med`). The perfect tier (Fantastic) is a single gradient block with no inner badge.

```
┌──────┐
│ 9.4  │ Excellent            ← .vs-tag-deal
└──────┘
   ↑ .vs-tag-deal__badge — 25×18 rect (component-locked),
     radius --vs-radius-xs (4px — matches badge rx, NOT pill),
     number --t-nano-size / --t-detail-w-bold
   gap badge → label: --vs-space-2xs (2px)

┌────────────────┐
│ 10.0 Fantastic │            ← .vs-tag-deal--fantastic — single 18px-high
└────────────────┘              gradient block, radius --vs-radius-xs (4px),
                                NO inner __badge
```

### 2.3 Pulse Notification Dot

A 12×12 animated box that signals a new or time-sensitive listing. Composed of a tiny **3×3 solid dot** centered in the box (`.vs-pulse__dot`) plus an **expanding ring** (`.vs-pulse__ring`) that repeatedly grows from the center out to the full 12px box while fading, inside the `.vs-pulse` box (`display: inline-block`). **3px is canon** (Vince, July 7 2026).

## 3. Dimensions & tokens

### 3.1 Tag

| Property | Token | Resolves | Note |
|---|---|---|---|
| Height | `20px` /* component-locked */ | — | Not on 8px grid; matches badge scale |
| Horizontal padding | `--vs-space-sm` | 8px | Each side |
| Gap icon → label | `--vs-space-xs` | 4px | Optional leading icon / check only |
| Border-radius | `--vs-radius-full` | 9999px | Always pill shape |
| Border width | `1px` | — | Reserved transparent on base (so Outline doesn't reflow); colored only on `--outline` |
| Type | `--t-detail-size` · `--t-detail-w-med` | 12px / 500 | Weight is fixed — no regular variant |
| Icon size | `12 × 12px` /* component-locked */ | — | Leading icon / check glyph |

### 3.2 Color families — 7 families

Tags carry **seven** semantic families. Each family defines four color roles via the dedicated `--vs-color-tag-{family}-{role}` tokens (defined per theme in `color-tokens.md`):

| Role | Where it applies |
|---|---|
| `-bg` | Contained-variant fill |
| `-on` | Contained label **and** optional leading icon (readable on `-bg`) |
| `-border` | Outline-variant border **and** the optional leading icon in Outline / Text variants |
| `-label` | Label **text** in Outline / Text variants |

| Family | Modifier | bg token | on token | border token | label token |
|---|---|---|---|---|---|
| Magenta | `--magenta` | `--vs-color-tag-magenta-bg` | `--vs-color-tag-magenta-on` | `--vs-color-tag-magenta-border` | `--vs-color-tag-magenta-label` |
| Indigo | `--indigo` | `--vs-color-tag-indigo-bg` | `--vs-color-tag-indigo-on` | `--vs-color-tag-indigo-border` | `--vs-color-tag-indigo-label` |
| Success | `--success` | `--vs-color-tag-success-bg` | `--vs-color-tag-success-on` | `--vs-color-tag-success-border` | `--vs-color-tag-success-label` |
| Error | `--error` | `--vs-color-tag-error-bg` | `--vs-color-tag-error-on` | `--vs-color-tag-error-border` | `--vs-color-tag-error-label` |
| Cobalt | `--cobalt` | `--vs-color-tag-cobalt-bg` | `--vs-color-tag-cobalt-on` | `--vs-color-tag-cobalt-border` | `--vs-color-tag-cobalt-label` |
| Inverse | `--inverse` | `--vs-color-tag-inverse-bg` | `--vs-color-tag-inverse-on` | `--vs-color-tag-inverse-border` | `--vs-color-tag-inverse-label` |
| Warning | `--warning` | `--vs-color-tag-warning-bg` | `--vs-color-tag-warning-on` | `--vs-color-tag-warning-border` | `--vs-color-tag-warning-label` |

> **Indigo and Cobalt are separate families.** The Indigo→Cobalt interactive rebrand does **not** apply to tags (Q2-A). Indigo tags stay indigo; Cobalt tags are cobalt.

#### Resolved values — LIGHT theme

| Family | bg | on (text) | border | label (outline/text) |
|---|---|---|---|---|
| Magenta | `#FBE5F3` magenta-100 | `#440C36` magenta-600 | `#CE3197` magenta-400 | `#CE3197` magenta-400 |
| Indigo | `#D9D6FD` indigo-200 | `#211A58` indigo-600 | `#5D50CB` indigo-400 | `#312784` indigo-500 |
| Success | `#E6FFED` green-100 | `#008442` green-600 | `#008442` green-600 | `#008442` green-600 |
| Error | `#FEECEC` red-100 | `#9D0706` red-600 | `#DC1818` red-500 | `#9D0706` red-600 |
| Cobalt | `#D6E6FD` cobalt-100 | `#003B90` cobalt-600 | `#277CF4` cobalt-400 | `#003B90` cobalt-600 |
| Inverse | `#04092C` @ 10% | `#04092C` dark | `#04092C` dark | `#04092C` dark |
| Warning | `#FFD5C0` orange-200 | `#D54700` orange-600 | `#D54700` orange-600 | `#D54700` orange-600 |

#### Resolved values — DARK theme (contrast tested on `#101435`)

| Family | bg | on (text) | border | label (outline/text) |
|---|---|---|---|---|
| Magenta | `#F7B4DF` magenta-200 (solid) | `#440C36` magenta-600 | `#CE3197` magenta-400 | `#CE3197` magenta-400 |
| Indigo | `#A69FE2` indigo-300 (solid) | `#211A58` indigo-600 | `#5D50CB` indigo-400 | `#9B83F7` indigo-325 |
| Success | `#008442` @ 25% | `#85E8A1` green-300 | `#4AC76D` green-400 | `#85E8A1` green-300 |
| Error | `#DC1818` @ 25% | `#FF7079` red-300 | `#F93C3A` red-400 | `#FF7079` red-300 |
| Cobalt | `#277CF4` @ 25% | `#AFCEFB` cobalt-200 | `#277CF4` cobalt-400 | `#AFCEFB` cobalt-200 |
| Inverse | `#FFFFFF` @ 10% | `#FFFFFF` white | `#FFFFFF` white | `#FFFFFF` white |
| Warning | `#FCD72D` @ 25% | `#FFE75C` yellow-300 | `#FCD72D` yellow-400 | `#FFE75C` yellow-300 |

> The dark mix is deliberate: Magenta/Indigo go **solid** tint fills; Success/Error/Cobalt/Warning go color **@ 25%** translucent fills; Inverse goes white **@ 10%**.

> `#9B83F7` (dark Indigo outline/text label) is now the named ramp step **`--vs-indigo-325`** (added June 1 2026) — it is the app's RNP secondary-dark accent. The tag-indigo-label token references it.

**Per-family icon/label split.** In the Outline and Text variants the optional leading icon uses `-border` (the accent) while the label uses `-label`. For most families `-label` equals `-border`, but where the label needs different contrast against its background the two differ — Indigo/Error/Cobalt in light; Indigo/Success/Error/Cobalt/Warning in dark. This split is replicated from the source exactly.

### 3.3 Deal Score Tag

| Property | Token | Resolves | Note |
|---|---|---|---|
| Badge size | `25 × 18px` /* component-locked */ | — | The number rect |
| Badge radius | `--vs-radius-xs` | 4px | Matches badge rx, **NOT pill** (shipped value) |
| Gap badge → label | `--vs-space-2xs` | 2px | Per Vince; was 8px |
| Badge number type | `--t-nano-size` · `--t-detail-w-bold` | 10px / 700 | |
| Label type | `--t-detail-size` · `--t-detail-w-med` | 12px / 500 | |
| Fantastic height | `18px` /* component-locked */ | — | Single gradient block; padding `0 --vs-space-sm` (8px); radius `--vs-radius-xs` (4px); no inner badge |

### 3.4 Pulse Notification Dot

| Property | Token | Resolves | Note |
|---|---|---|---|
| Box | `12 × 12px` /* component-locked */ | — | `.vs-pulse`, `display: inline-block` |
| Dot | `3 × 3px` /* component-locked */ | — | `.vs-pulse__dot`, centered in the box — **3px is canon** (Vince, July 7 2026) |
| Color (dot + ring) | `--vs-color-secondary` | `#CE3197` magenta (both themes) | See color decision in §4.3 |
| Ring animation | `1600ms` `--vs-ease-standard` infinite | — | Expanding ring: opacity 0.4 → 0 · scale 0.25 → 1 of the box |

## 4. Variants & modifiers

### 4.1 Tag variants

Three variants — matching the source contact sheet. (There is **no** "Filled" variant.)

| Variant | Modifier | bg | border | label + icon |
|---|---|---|---|---|
| Contained | *(default)* | `-bg` tonal fill | none | label = `-on`, icon = `-on` |
| Outline | `.vs-tag--outline` | transparent | `-border` | label = `-label`, icon = `-border` |
| Text | `.vs-tag--text` | none | none | label = `-label`, icon = `-border` |

> Rules apply uniformly to all 7 families. A filled (Contained) tag never has a stroke; an Outline tag never has a fill.

> **All 7 families follow the same rules** — including Warning. (The source contact sheet drew Warning with a border on its Contained fill and a fill on its Outline; per Vince June 1 2026 those were artifacts and are **not** reproduced: a filled Warning tag has no stroke, and an outline Warning tag has no fill.)

**Choosing a family (semantic, not decorative):** Magenta = brand expression · Indigo = price / get-in ("From $X") and trust accents · Success = positive status (Delivered, Deal) · Error = negative status (Cancelled) · Cobalt = Time-Limited event tag (§4.2) · Inverse = neutral metadata on a surface (ticket counts, order numbers) · Warning = needs attention (Action Required). Never pick a family for its color alone.

#### Time-Limited event tag — "Presale" / "Just Released" (Cobalt)

The app's **Time-Limited** event tag is the **Cobalt** family (`vs-tag vs-tag--cobalt`) — **monochromatic in the cobalt scale** (`cobalt-100` bg / `cobalt-600` label in light; `cobalt` @ 25% / `cobalt-200` in dark). The only labels in use are **"Presale"** and **"Just Released."**

This is the app counterpart to the web Production Listing "Time-Limited" badge in `components-badges.md` (web package), which is indigo (`--vs-color-trust-container`) **plus an animated magenta scarcity dot** with labels like "Newly Released" / "Presale Now." The app version drops the two-color indigo+magenta treatment for a single cobalt scale (Vince, July 4 2026). It is the semantic event tag used on **newly-listed** Product Cards (e.g. the Just Added carousel) — see `components-product-card.md`.

### 4.2 Deal Score Tag tiers (4 visual styles)

A specialised badge showing ticket deal quality. Not a general-purpose tag — used only in ticket-listing contexts. This section documents the **app tag styling**; the score→tier logic is **shared**.

> **Classification → shared `deal-score.md`.** The score→tier ranges, the no-tag threshold, and the "≈ one Fantastic per production" frequency rule are SHARED logic — they live in **`deal-score.md`** (single source of truth, web + app). **Do not restate or invent them here; look the tier up there before placing any score.** Everything below is the **app-specific styling** of those tiers.

| Tier | Modifier | Badge bg | Number color | Label color |
|---|---|---|---|---|
| Excellent | `.vs-tag-deal--excellent` | `--vs-color-on-success-container` solid (`#008442` light / `green-400` `#4AC76D` dark) | white (light) / `--vs-dark-1` `#101435` (dark) | `--vs-color-on-success-container` (light) / `green-400` (dark) |
| Great | `.vs-tag-deal--great` | *(same as Excellent)* | *(same)* | *(same)* |
| Very Good | `.vs-tag-deal--very-good` | `--vs-color-tag-success-bg` (`#E6FFED` light / `#008442` @ 25% dark) | `--vs-color-tag-success-on` (`#008442` light / `#85E8A1` dark) | green label |
| Fantastic | `.vs-tag-deal--fantastic` | gradient `--vs-color-secondary` → `--vs-color-primary` block, **no inner badge** | white (`--vs-color-on-primary`) — **both themes, never green** (§6) | — |

Scores below the tier floor render **no tag at all** (threshold in `deal-score.md`).

> **Very Good** reuses the **Success tag** tokens (`--vs-color-tag-success-bg` / `-on`) so it resolves correctly in both themes — light: pale green badge + green number; dark: `#008442 @ 25%` badge + `#85E8A1` number. (Earlier dark bug: badge bg was set to the light `on-success-container`, hiding the number — fixed June 1 2026.)

> **Fantastic weight.** Medium (`--t-detail-w-med`), **not bold** — matches source (corrected June 1 2026).

> **Gradient direction.** Magenta (`--vs-color-secondary` `#CE3197`) → cobalt (`--vs-color-primary` `#1C6CDC`), left-to-right. **D1-A stands** (Vince June 1 2026): indigo endpoint replaced with Cobalt for rebrand alignment. (Source shows pre-rebrand magenta→indigo; intentionally overridden.)

### 4.3 Pulse Notification Dot

No variants — one size, one color.

> **Color (corrected June 1 2026).** The source pulse is **magenta `#CE3197`** (`--vs-color-secondary`) in both themes — *not* cobalt. This aligns with Q4-A: magenta is the brand-expression / "loved · new · saved" signal. The source renders the dot solid at full opacity with layered concentric rings at ~15% and ~5% opacity.

> **Reuse note.** Same visual recipe as the web "Newly Released" badge pulse — see `components-badges.md` (web package), Time-Limited family. The app version is rendered standalone (not embedded in a badge label) and uses a **3px solid dot centered in a 12px box, with a ring that expands from the center to the box edge while fading** — not the web's 8px inner dot. **3px is canon** (Vince, July 7 2026).

## 5. States

Tags are **static** — no hover, press, focus, or disabled states, and no theme-specific markup: every color role resolves via the theme-scoped `--vs-color-tag-*` tokens, so `[data-theme]` flips them with **zero dark-mode CSS overrides** (Approach A).

| Primitive | State behavior |
|---|---|
| Tag | None — render once, tokens theme-resolve |
| Deal Score Tag | None interactive; dark theme re-inks Excellent/Great badge + label via `[data-theme="dark"]` rules (§9.3) — Fantastic is exempt: gradient + white label in both themes (§6) |
| Pulse Dot | Continuous ring animation (1600ms loop); ring removed under `prefers-reduced-motion` (§10) |

## 6. Rules — do / don't

- **Family via modifier only** — never restyle a family locally or mint new tag colors; the four role tokens per family are the whole contract.
- A Contained tag **never** has a stroke; an Outline tag **never** has a fill (uniform across all 7 families, including Warning).
- **Time-Limited events (Presale / Just Released) = Cobalt family** — never indigo, never magenta (semantic rule, §4.1).
- **Deal scores come from data via `deal-score.md`** — never invent a score, a tier, or a tier boundary. Below the tier floor, render nothing.
- **Fantastic is never green; it always includes the gradient** (Vince, July 7 2026) — the dark-theme green re-ink applies only to the tiered rows (Excellent/Great/Very Good); Fantastic keeps its magenta→cobalt gradient block + white (`--vs-color-on-primary`) label in both themes (§9.3 dark override).
- The leading icon is **optional** and may be any registered 12×12 glyph from `icons.md` — the checkmark in demos is a placeholder, not semantic.
- Tags are `<span>`s — no tab stop, no cursor, no press affordance.
- **When NOT to use:** anything tappable that filters/selects → **Chip** (Part B below); an action that commits → **Button** (`components-buttons.md`); text entry → **Input** (`components-inputs.md`). See `00-INDEX.md` §1.5.
- **Platform boundary:** this spec is app-only; the web equivalent is Badges — `components-badges.md` (web package).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Tag label | 1–3-word status/category/price string (e.g. "From $100", "Delivered", "Presale") | Event/order/listing data; family chosen by semantics (§4.1) | `white-space: nowrap` — never wraps; keep labels short (row layout owns any row wrapping) | No label → don't render the tag |
| Tag leading icon | Optional 12×12 glyph | `icons.md` registry only, inlined as-is | — (fixed size) | Omit the `<svg>` — label-only is the common case |
| Deal score number | One-decimal score (e.g. `9.4`) | Listing data; **never invented** — tier via `deal-score.md` | Fixed 25×18 badge fits the format | Below tier floor → render no tag |
| Deal tier label | Fixed string per tier: `Fantastic` · `Excellent` · `Great` · `Very Good` | Derived from score via `deal-score.md` | Fixed vocabulary — never freeform | — |
| Pulse dot | — | — | — | Static signal — no data slots |

**What never varies:** heights (20px tag / 18px deal elements), pill radius, family role-token bindings, the 12px icon slot, type bindings.

## 8. Copy & voice

- **Tag labels:** Title Case, 1–3 words, factual fragments — never sentences, never terminal punctuation or exclamation (shipped vocabulary: "Just Released", "Presale", "Selling Fast", "Just Announced", "From $100", "3 Tickets", "Delivered", "Action Required", "Processing", "Cancelled").
- **Time-Limited labels are a closed set:** "Presale" and "Just Released" only (§4.1).
- **Deal tier labels are a closed set:** "Fantastic" / "Excellent" / "Great" / "Very Good" — canonical strings, never paraphrased.
- Voice (per `brand-guidelines.md`): In-the-Know — tags state facts the fan wants at a glance; informative, never alarmist or salesy.
- Pulse Dot renders no text (its accessible name lives in `aria-label`, e.g. "New listing").

## 9. Reference markup & CSS

### 9.1 Tag markup

```html
<!-- Contained (default) -->
<span class="vs-tag vs-tag--magenta">Concert</span>
<span class="vs-tag vs-tag--success">Deal</span>
<span class="vs-tag vs-tag--indigo">From $100</span>
<span class="vs-tag vs-tag--inverse">3 Tickets</span>
<span class="vs-tag vs-tag--warning">Action Required</span>

<!-- Time-Limited event tag — ALWAYS Cobalt (§4.1) -->
<span class="vs-tag vs-tag--cobalt">Presale</span>
<span class="vs-tag vs-tag--cobalt">Just Released</span>

<!-- Outline -->
<span class="vs-tag vs-tag--indigo vs-tag--outline">From $100</span>

<!-- Text -->
<span class="vs-tag vs-tag--error vs-tag--text">Cancelled</span>

<!-- With OPTIONAL leading icon (any registered 12px glyph; checkmark shown as example) -->
<span class="vs-tag vs-tag--success">
  <svg class="vs-tag__icon" viewBox="0 0 12 12" aria-hidden="true">
    <path d="M10 3.2 4.8 8.4 2 5.6l.9-.9 1.9 1.9L9.1 2.3z"/>
  </svg>
  Deal
</span>
<!-- No icon (the icon is optional) -->
<span class="vs-tag vs-tag--magenta">Concert</span>
```

### 9.2 Tag CSS

```css
/* ─ Tag base ─ (cascade: base → family modifier → variant modifier) */
.vs-tag {
  display: inline-flex;
  align-items: center;
  gap: var(--vs-space-xs);             /* 4px — icon → label */
  height: 20px;                        /* component-locked */
  padding: 0 var(--vs-space-sm);       /* 8px H */
  border-radius: var(--vs-radius-full);
  border: 1px solid transparent;       /* reserve 1px so Outline doesn't reflow */
  font-size: var(--t-detail-size);     /* 12px */
  font-weight: var(--t-detail-w-med);  /* 500 — fixed */
  line-height: 1;
  white-space: nowrap;
  /* default = Contained */
  background: var(--vs-tag-bg, var(--vs-color-tag-magenta-bg));
  color:      var(--vs-tag-on, var(--vs-color-tag-magenta-on));
}

/* ─ Family modifiers — each sets the 4 local role vars ─ */
.vs-tag--magenta { --vs-tag-bg: var(--vs-color-tag-magenta-bg); --vs-tag-on: var(--vs-color-tag-magenta-on); --vs-tag-border: var(--vs-color-tag-magenta-border); --vs-tag-label: var(--vs-color-tag-magenta-label); }
.vs-tag--indigo  { --vs-tag-bg: var(--vs-color-tag-indigo-bg);  --vs-tag-on: var(--vs-color-tag-indigo-on);  --vs-tag-border: var(--vs-color-tag-indigo-border);  --vs-tag-label: var(--vs-color-tag-indigo-label); }
.vs-tag--success { --vs-tag-bg: var(--vs-color-tag-success-bg); --vs-tag-on: var(--vs-color-tag-success-on); --vs-tag-border: var(--vs-color-tag-success-border); --vs-tag-label: var(--vs-color-tag-success-label); }
.vs-tag--error   { --vs-tag-bg: var(--vs-color-tag-error-bg);   --vs-tag-on: var(--vs-color-tag-error-on);   --vs-tag-border: var(--vs-color-tag-error-border);   --vs-tag-label: var(--vs-color-tag-error-label); }
.vs-tag--cobalt  { --vs-tag-bg: var(--vs-color-tag-cobalt-bg);  --vs-tag-on: var(--vs-color-tag-cobalt-on);  --vs-tag-border: var(--vs-color-tag-cobalt-border);  --vs-tag-label: var(--vs-color-tag-cobalt-label); }
.vs-tag--inverse { --vs-tag-bg: var(--vs-color-tag-inverse-bg); --vs-tag-on: var(--vs-color-tag-inverse-on); --vs-tag-border: var(--vs-color-tag-inverse-border); --vs-tag-label: var(--vs-color-tag-inverse-label); }
.vs-tag--warning { --vs-tag-bg: var(--vs-color-tag-warning-bg); --vs-tag-on: var(--vs-color-tag-warning-on); --vs-tag-border: var(--vs-color-tag-warning-border); --vs-tag-label: var(--vs-color-tag-warning-label); }

/* ─ Variant: Outline ─ */
.vs-tag--outline {
  background: transparent;
  border-color: var(--vs-tag-border);
  color: var(--vs-tag-label);          /* label text = -label */
}

/* ─ Variant: Text ─ */
.vs-tag--text {
  background: transparent;
  border-color: transparent;
  color: var(--vs-tag-label);
}

/* ─ Optional leading icon ─
   The leading icon is OPTIONAL and may be any 12×12 glyph (the source/
   contact sheet shows a checkmark only as a placeholder — it is not
   semantically a check). When present it follows the same color rule as
   the label's companion: -on in Contained, -border (accent) in Outline/Text. */
.vs-tag__icon {
  width: 12px;
  height: 12px;
  flex-shrink: 0;
  fill: var(--vs-tag-on);              /* Contained: icon = -on */
}
.vs-tag--outline .vs-tag__icon,
.vs-tag--text    .vs-tag__icon {
  fill: var(--vs-tag-border);          /* Outline/Text: icon = accent */
}
```

### 9.3 Deal Score Tag

```html
<!-- Tiered (Excellent / Great / Very Good): badge number + label -->
<span class="vs-tag-deal vs-tag-deal--excellent">
  <span class="vs-tag-deal__badge">9.4</span>Excellent</span>
<span class="vs-tag-deal vs-tag-deal--great">
  <span class="vs-tag-deal__badge">8.5</span>Great</span>
<span class="vs-tag-deal vs-tag-deal--very-good">
  <span class="vs-tag-deal__badge">7.5</span>Very Good</span>

<!-- Fantastic: single gradient block, NO inner badge -->
<span class="vs-tag-deal vs-tag-deal--fantastic">10.0 Fantastic</span>
```

```css
.vs-tag-deal {
  display: inline-flex;
  align-items: center;
  gap: var(--vs-space-2xs);           /* 2px badge → label (per Vince; was 8px) */
  font-size: var(--t-detail-size);
  font-weight: var(--t-detail-w-med);
  line-height: 1;
  white-space: nowrap;
  color: var(--vs-color-on-success-container);   /* label; dark → green-400 */
}
.vs-tag-deal__badge {
  display: inline-flex; align-items: center; justify-content: center;
  width: 25px; height: 18px;          /* component-locked */
  border-radius: var(--vs-radius-xs); /* 4px — matches badge rx, NOT pill */
  font-size: var(--t-nano-size);
  font-weight: var(--t-detail-w-bold);
  flex-shrink: 0;
}
/* Excellent / Great — solid success badge, white number */
.vs-tag-deal--excellent .vs-tag-deal__badge,
.vs-tag-deal--great     .vs-tag-deal__badge {
  background: var(--vs-color-on-success-container);
  color: var(--vs-color-on-success);
}
/* Very Good — tonal success badge (Success tag tokens; theme-correct) */
.vs-tag-deal--very-good .vs-tag-deal__badge {
  background: var(--vs-color-tag-success-bg);
  color: var(--vs-color-tag-success-on);
}
/* Fantastic — gradient block, medium weight */
.vs-tag-deal--fantastic {
  display: inline-flex; align-items: center;
  height: 18px; padding: 0 var(--vs-space-sm);
  border-radius: var(--vs-radius-xs);
  background: linear-gradient(45deg, var(--vs-color-secondary), var(--vs-color-primary));
  color: var(--vs-color-on-primary);
  font-size: var(--t-detail-size);
  font-weight: var(--t-detail-w-med);  /* medium, not bold */
  gap: 0;
}
/* Dark — Excellent/Great solid badge + green label */
[data-theme="dark"] .vs-tag-deal { color: var(--vs-green-400); }
[data-theme="dark"] .vs-tag-deal--excellent .vs-tag-deal__badge,
[data-theme="dark"] .vs-tag-deal--great     .vs-tag-deal__badge {
  background: var(--vs-green-400);
  color: var(--vs-dark-1);
}
/* Fantastic is NEVER green — explicit white override so the dark-theme
   green-label rule above doesn't win (Vince, July 7 2026) */
[data-theme="dark"] .vs-tag-deal--fantastic { color: var(--vs-color-on-primary); }
```

### 9.4 Pulse Notification Dot

```html
<span class="vs-pulse" role="img" aria-label="New listing">
  <span class="vs-pulse__dot"></span>
  <span class="vs-pulse__ring"></span>
</span>
```

```css
.vs-pulse {
  position: relative;
  display: inline-block;
  width: 12px;
  height: 12px;
  flex-shrink: 0;
}
.vs-pulse__dot {
  position: absolute;
  width: 3px;
  height: 3px;
  top: 50%; left: 50%;
  transform: translate(-50%, -50%);
  border-radius: 50%;
  background: var(--vs-color-secondary);   /* magenta #CE3197 */
}
.vs-pulse__ring {
  position: absolute;
  inset: 0;
  border-radius: 50%;
  background: var(--vs-color-secondary);   /* magenta #CE3197 */
  opacity: 0;
  animation: vs-pulse-expand 1600ms var(--vs-ease-standard) infinite;
}
@keyframes vs-pulse-expand {
  0%   { opacity: 0.4; transform: scale(0.25); }
  100% { opacity: 0;   transform: scale(1); }
}
@media (prefers-reduced-motion: reduce) { .vs-pulse__ring { animation: none; } }
```

## 10. Accessibility

- Tags are non-interactive `<span>`s — no role, no tab stop; the label text is the content.
- Meaning is never color alone: every family carries a text label; the Deal Score number + tier label carry the deal meaning.
- Dark contrast is evaluated on `--vs-color-surface` `#101435` (the raised card surface), per the header note.
- Pulse Dot: `role="img"` + `aria-label` (e.g. "New listing") when it conveys meaning; the ring animation stops entirely under `prefers-reduced-motion` (dot remains).

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (labels, scores via `deal-score.md`), family selection from §4.1 (by semantics), variant selection (Contained/Outline/Text), and whether the optional icon is present.
> **You may NOT change:** class names, DOM structure, token bindings, the 20px/18px heights, pill vs 4px-rect radii, family role assignments, the Time-Limited=Cobalt rule, the closed label sets, or the magenta pulse color — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART B — CHIPS

## 1. Purpose & where used

Chips are interactive control surfaces for filtering, selecting, or triggering actions. They share the pill **shape** of tags but are taller, carry full press/focus affordances, use `<button>`/`<input>` semantics, and — unlike tags — follow the **Indigo→Cobalt rebrand** (selected = `--vs-color-primary-container`). They do **not** use the `--vs-color-tag-*` token set. They appear in the Filter Row, Section Filters, and Filters Panel (`components-filter-row.md` · `components-section-filters.md` · `components-filters-panel.md`) and the Shop category rail (`screen-shop.md`). Selection guide: `00-INDEX.md` §1.5.

### Chip vs Tag

| Dimension | Tag (Part A above) | Chip |
|---|---|---|
| Height | 20px | 34px |
| Interactive | No (label only) | Yes (button / toggle) |
| Color model | `--vs-color-tag-*` (7 families) | Cobalt primary (selected) + surface/outline (default) |
| Focus ring | Not applicable | 2px `--vs-color-outline-focus` (Cobalt) at 2px offset |
| Press state | None | Scale 0.96 + bg shift |
| Semantics | `<span>` | `<button>` or `<label>` |

## 2. Anatomy

```
┌────────────────────────────────────┐
│ [__leading?] Label [__chevron?]     │  ← .vs-chip (base: 34px pill, 12px H padding)
└────────────────────────────────────┘
┌────────────────────────────────────┐
│ [__check*] Label                    │  ← Multi-Select (*check renders only when selected)
└────────────────────────────────────┘
┌──────────────────────────────────────────────┐
│ [__check*] (__av + __av-badge) Name [__chevron] │  ← .vs-chip--avatar (26px avatar circle)
└──────────────────────────────────────────────┘
```

Sub-elements: `.vs-chip__leading` 16×16 filter icon · `.vs-chip__check` 16×16 selected checkmark · `.vs-chip__chevron` 14×14 dropdown chevron · `.vs-chip__av` 26×26 avatar circle · `.vs-chip__av-badge` 12×12 verified-badge overlay. Gaps between elements: `--vs-space-xs` (4px).

## 3. Dimensions & tokens

| Property | Token | Resolves | Note |
|---|---|---|---|
| Height | `34px` /* component-locked */ | — | Off-grid, like the 20px tag and 48×24 tab pill; matches the shipped sheet (source draws 33–34) |
| Horizontal padding | `--vs-space-md` | 12px | Each side. Action chip overrides **right** padding to `--vs-space-sm` (8px) for the chevron. Avatar chip overrides **left** padding to `--vs-space-xs` (4px). |
| Gap (icon/check/avatar → label) | `--vs-space-xs` | 4px | |
| Border-radius | `--vs-radius-full` | 9999px | Always full pill |
| Border | `1px solid` | — | Present on **default** only; **removed** (transparent) when selected |
| Type | `--t-minor-size` · `--t-minor-w` | 14px / 400 | Weight shifts to 500 when selected (`--t-minor-w-med`) |
| Font family | `--t-family` | GT Walsheim | REQUIRED on the button — see the `/* component-locked */`-style comment in §9 CSS |
| Leading icon | `16 × 16px` | — | `__leading` |
| Checkmark | `16 × 16px` | — | `__check`, selected only |
| Chevron | `14 × 14px` | — | `__chevron` |
| Avatar | `26 × 26px` /* component-locked */ | — | `__av` |
| Motion | `--vs-duration-fast` · `--vs-ease-standard` | — | bg / border / color / transform transitions |

## 4. Variants & modifiers

Four patterns. All share the base chip shape, states, and color model; they differ in their internal elements and selection affordance.

| Type | Modifier | Internal elements | Selection affordance |
|---|---|---|---|
| **Action** | `.vs-chip--action` | leading filter icon (`__leading`) + label + trailing chevron (`__chevron`) | Always a dropdown trigger; toggles open/active. No checkmark. |
| **Multi-Select** | *(base)* | optional check (`__check`) + label | Checkmark **appears only when selected**; click toggles. |
| **Single-Select** | *(base, in a `role="group"`)* | label only | Tonal bg when selected, **no checkmark**; one active at a time (radio-like). |
| **Avatar** | `.vs-chip--avatar` | check (`__check`, when selected) + avatar (`__av` + `__av-badge`) + name + chevron (`__chevron`) | Checkmark **prepended** when selected. |

**Choosing a pattern:** opens a filter overlay/menu → **Action**; independent on/off filters (several can be active) → **Multi-Select**; mutually-exclusive options (sort order, one category) → **Single-Select** in a `role="group"`; a followed/favorited performer with identity → **Avatar**.

## 5. States

| State | Fill | Border | Text | Notes |
|---|---|---|---|---|
| Default | `--vs-color-surface` (white) | `--vs-color-outline` (`#D3D3DC`) | `--vs-color-on-surface` | Unselected resting state |
| Selected (light) | `--vs-color-primary-container` (`#D6E6FD`) | **none** (transparent) | `--vs-color-on-primary-container` (`#003B90`) | `aria-pressed="true"` / `aria-selected="true"`; weight 500. Source shows **no stroke** on selected. |
| Selected (dark) | `--vs-cobalt-200` (`#AFCEFB`) | none | `--vs-cobalt-600` (`#003B90`) | Dark override — `primary-container` resolves to a deep `#003B90` in dark, too dark for a small pill; source selected chip is a light tint, so dark selected uses the brighter cobalt-200. |
| Pressed | `--vs-color-surface-dim` | *(state border)* | *(state text)* | scale(0.96) on `:active` |
| Selected + Pressed | selected bg @ 90% opacity | none | on-primary-container | scale(0.96) |
| Focus-visible | *(inherits state bg)* | `--vs-color-outline-focus` (Cobalt) | *(inherits)* | 2px outline, 2px offset |
| Disabled | `--vs-color-disabled-container` | `--vs-color-disabled-border` | `--vs-color-disabled-content` | `disabled` attribute |

No hover — app is touch-first (press/release only). All theme behavior resolves via `[data-theme]` — never side-by-side markup.

## 6. Rules — do / don't

- **Selected = NO border** — the 1px outline is a default-state affordance only; selected chips drop it (transparent), never restyle it.
- Selected fill stays a **light** tint in both themes (cobalt-100 light / cobalt-200 dark) with **dark cobalt type — never white type**. Leading icons stay LINE style.
- A filter/select control is a `.vs-chip` — never a hand-rolled pill button (Reuse Rule). Composing screens may only re-ink the label (e.g. the Filter Row's Cobalt label override) — they never change chip structure or states.
- Chips never carry `--vs-color-tag-*` tokens; tags never carry chip selection states.
- Leading icons come from the `icons.md` registry, inlined as-is.
- **When NOT to use:** static labels → **Tag** (Part A above); committing an action → **Button** (`components-buttons.md`); switching parallel panels → **Tabs** (`components-tabs.md`). See `00-INDEX.md` §1.5.
- **Platform boundary:** this spec is app-only; the web equivalent is `chips-and-filter-row.md` (web package) — do not carry values across (web chips are 32px, rect-capable, Teal-variant).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Label | Filter/category/sort name, 1–2 words | Filter model / category taxonomy | Not specified in source — all shipped labels are 1–2 short words; chip hugs its content | A chip never renders without a label |
| Selection state | `aria-pressed` (or `aria-selected`) | Filter model | — | Defaults to `"false"` |
| Leading icon (Action) | Registered filter glyph | `icons.md` registry | Fixed 16×16 | Action chips always carry it |
| Avatar (`__av`) | Performer photo, initials fallback | Performer imagery resolves through `performer-images.md` (catalog-first; varied sets on dense layouts) — never a hardcoded URL. Initials fallback per §9 CSS. | Fixed 26×26 circle, image cropped to circle | Initials on image-fail (built into `__av`) |
| Avatar badge (`__av-badge`) | Verified/imported-source badge overlay | See §9 note — the shipped sheet composes the shared favorite badge here | Fixed 12×12 | Omit when not verified/imported |
| Avatar name | Performer proper name | Performer data | Not specified in source — shipped names are short proper nouns | — |

**What never varies:** 34px height, pill radius, state model (§5), token bindings, internal element sizes.

## 8. Copy & voice

- Labels: Title Case, 1–2 words ("Filters", "Sports", "Concerts", "Pop", "Relevance", "Date"); sort options may use the compact range form "Price: Low–High". No terminal punctuation.
- Avatar chips: the performer's proper name, as-is ("Taylor Swift").
- Voice (per `brand-guidelines.md`): In-the-Know and effortless — chips name the filter, nothing more; no marketing adjectives inside a control.

## 9. Reference markup & CSS

### 9.1 Markup — all four patterns

```html
<!-- ACTION chip — leading filter icon + label + trailing chevron (dropdown trigger) -->
<button class="vs-chip vs-chip--action" aria-pressed="false">
  <svg class="vs-chip__leading" viewBox="0 0 16 16" aria-hidden="true"><!-- filter glyph — icons.md registry, inlined as-is --></svg>
  Filters
  <svg class="vs-chip__chevron" viewBox="0 0 16 16" aria-hidden="true"><!-- chevron-down — icons.md registry, inlined as-is --></svg>
</button>

<!-- MULTI-SELECT chip — checkmark appears only when selected; toggles independently -->
<button class="vs-chip" aria-pressed="false">
  <svg class="vs-chip__check" viewBox="0 0 16 16" aria-hidden="true">
    <path fill="currentColor" d="M13.3 4.3 6.5 11.1 2.7 7.3l1.4-1.4 2.4 2.4 5.4-5.4 1.4 1.4z"/>
  </svg>
  Pop
</button>

<!-- SINGLE-SELECT group — one active at a time, NO checkmark -->
<div role="group" aria-label="Sort by">
  <button class="vs-chip" aria-pressed="false">Relevance</button>
  <button class="vs-chip" aria-pressed="true">Price: Low–High</button>
  <button class="vs-chip" aria-pressed="false">Date</button>
</div>

<!-- AVATAR chip — check (when selected) + avatar w/ verified badge + name + chevron -->
<button class="vs-chip vs-chip--avatar" aria-pressed="false">
  <svg class="vs-chip__check" viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M13.3 4.3 6.5 11.1 2.7 7.3l1.4-1.4 2.4 2.4 5.4-5.4 1.4 1.4z"/></svg>
  <span class="vs-chip__av" aria-hidden="true">TS
    <span class="vs-chip__av-badge"><!-- 12px white disc + #008442 verified check --></span>
  </span>
  Taylor Swift
  <svg class="vs-chip__chevron" viewBox="0 0 16 16" aria-hidden="true"><!-- chevron-down — icons.md registry, inlined as-is --></svg>
</button>
```

> **Avatar badge composition note:** the shipped contact-sheet avatar-chip demo composes the shared favorite badge (`.vs-fav-badge` with platform modifiers, styled with the Product Card family — `components-product-card.md`) inside `.vs-chip__av`; the `.vs-chip__av-badge` element below is this spec's original slot definition. See findings — flagged for reconciliation, not changed here.

### 9.2 Single-select behavior (helper)

```js
/* Radio-like: activating one chip clears its siblings in the same group */
function vsChipSingle(btn, groupId) {
  document.getElementById(groupId).querySelectorAll('.vs-chip')
    .forEach(function(b) { b.setAttribute('aria-pressed', 'false'); });
  btn.setAttribute('aria-pressed', 'true');
}
```

### 9.3 Chip CSS

```css
/* ─ Chip base ─ */
/* Cascade: default < pressed < selected < focus-visible < disabled */
.vs-chip {
  display: inline-flex;
  align-items: center;
  gap: var(--vs-space-xs);
  height: 34px;                      /* component-locked (source 33–34) */
  padding: 0 var(--vs-space-md);     /* 12px H */
  border-radius: var(--vs-radius-full);
  border: 1px solid var(--vs-color-outline);
  background: var(--vs-color-surface);
  color: var(--vs-color-on-surface);
  font-family: var(--t-family);      /* REQUIRED: <button> does NOT inherit font-family, so without this chips fall back to the UA button font and font-weight:500 won't render as GT Walsheim Medium */
  font-size: var(--t-minor-size);    /* 14px */
  font-weight: var(--t-minor-w);     /* 400 — base weight; 500 (--t-minor-w-med) when selected */
  line-height: 1;
  cursor: pointer;
  transition:
    background var(--vs-duration-fast) var(--vs-ease-standard),
    border-color var(--vs-duration-fast) var(--vs-ease-standard),
    color var(--vs-duration-fast) var(--vs-ease-standard),
    transform var(--vs-duration-fast) var(--vs-ease-standard);
  user-select: none;
}

/* Pressed */
.vs-chip:active:not(:disabled) {
  transform: scale(0.96);
  background: var(--vs-color-surface-dim);
}

/* Selected — tonal bg, NO border (source has no stroke on selected) */
.vs-chip[aria-pressed="true"],
.vs-chip[aria-selected="true"] {
  background: var(--vs-color-primary-container);
  border-color: transparent;
  color: var(--vs-color-on-primary-container);
  font-weight: var(--t-minor-w-med); /* 500 on selection */
}
.vs-chip[aria-pressed="true"]:active,
.vs-chip[aria-selected="true"]:active {
  opacity: 0.9;
  transform: scale(0.96);
}

/* Selected — DARK override (primary-container is too deep for a small pill in dark) */
[data-theme="dark"] .vs-chip[aria-pressed="true"],
[data-theme="dark"] .vs-chip[aria-selected="true"] {
  background: var(--vs-cobalt-200);   /* #AFCEFB */
  border-color: transparent;
  color: var(--vs-cobalt-600);        /* #003B90 */
}

/* Focus */
.vs-chip:focus-visible {
  outline: 2px solid var(--vs-color-outline-focus);
  outline-offset: 2px;
}

/* Disabled */
.vs-chip:disabled,
.vs-chip[aria-disabled="true"] {
  background: var(--vs-color-disabled-container);
  border-color: var(--vs-color-disabled-border);
  color: var(--vs-color-disabled-content);
  cursor: not-allowed;
  pointer-events: none;
}

/* ─ Action chip — leading filter icon + trailing chevron ─ */
.vs-chip--action { padding-right: var(--vs-space-sm); } /* 8px — tighter for chevron */
.vs-chip__leading { width: 16px; height: 16px; flex-shrink: 0; color: inherit; }
.vs-chip__chevron { width: 14px; height: 14px; flex-shrink: 0; color: var(--vs-color-on-surface-3); }
.vs-chip[aria-pressed="true"] .vs-chip__chevron { color: var(--vs-color-on-primary-container); }
[data-theme="dark"] .vs-chip[aria-pressed="true"] .vs-chip__chevron { color: var(--vs-cobalt-600); }

/* ─ Multi-select / Avatar checkmark — visible only when selected ─ */
.vs-chip__check { width: 16px; height: 16px; flex-shrink: 0; display: none; }
.vs-chip[aria-pressed="true"] .vs-chip__check,
.vs-chip[aria-selected="true"] .vs-chip__check { display: block; }

/* ─ Avatar chip — leading initials/image circle + verified badge ─ */
.vs-chip--avatar { padding-left: var(--vs-space-xs); } /* 4px */
.vs-chip__av {
  width: 26px; height: 26px;           /* component-locked */
  border-radius: 50%;
  background: var(--vs-color-surface-container);
  flex-shrink: 0;
  display: inline-flex; align-items: center; justify-content: center;
  font-size: 10px; font-weight: 700;   /* initials fallback */
  color: var(--vs-color-on-surface-2);
  position: relative;
}
.vs-chip__av-badge {                    /* verified badge overlay */
  position: absolute; top: -4px; right: -4px;
  width: 12px; height: 12px;
  display: block; flex-shrink: 0;       /* white disc + success-green check (#008442) */
}
```

## 10. Accessibility

- **Toggle** chips (Action, Multi-Select, Avatar) flip their own `aria-pressed` on click — each is independent.
- **Single-Select** chips live in a `role="group"`; activating one clears the others (radio-like) — the `vsChipSingle(el, groupId)` helper in §9.2.
- Selected state is conveyed by `aria-pressed`/`aria-selected` (not color alone); the checkmark reinforces it for Multi-Select/Avatar.
- Focus is a 2px Cobalt `--vs-color-outline-focus` ring at 2px offset; chips are reachable and operable by keyboard as native `<button>`s.
- Decorative SVGs (icon, chevron, check, avatar, badge) are `aria-hidden="true"`; the label text carries the accessible name.
- The 34px pill is the visual control; ensure the touch row it sits in provides comfortable spacing between adjacent chips.
- Motion (press scale, color transitions) is subtle and non-essential; it degrades gracefully under `prefers-reduced-motion`.

## 11. Anti-drift contract

> **You may change:** label/avatar content per §7, the chip pattern per §4, and selection state via `aria-pressed`.
> **You may NOT change:** class names, DOM structure, token bindings, the 34px height, the selected-drops-its-border rule, the light-tint-selected fill (never white type), states, or the focus treatment — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Token axis summary

| Axis | Tag | Chip |
|---|---|---|
| Color | `--vs-color-tag-{family}-{bg\|on\|border\|label}` (7 families) | Selected: `--vs-color-primary-container` (light) / `--vs-cobalt-200` (dark); default: `--vs-color-surface` + `--vs-color-outline` |
| Type | `--t-detail-w-med` (12 / 500) | `--t-minor` (14 / 400) → `--t-minor-w-med` (500) on selected |
| Shape | `--vs-radius-full` | `--vs-radius-full` |
| Height | 20px (component-locked) | 34px (component-locked) |
| Motion | Not applicable | `--vs-duration-fast` + `--vs-ease-standard` |
| Focus | Not applicable | 2px `--vs-color-outline-focus` at 2px offset |

---

## Open questions

- **Chip height 34 vs 32:** the contact sheet renders 34px (component-locked, off-grid — like the 20px tag and 48×24 tab pill); an earlier draft said 32px (grid-snapped). Confirm 34 vs 32 with Vince. Until then, 34 is the shipped value — build to 34.

## Superseded values (footnote — never build from this section)

| Stale value | Where it lived | Superseded | Why |
|---|---|---|---|
| Deal Score Tag anatomy as a **24px-high pill** (`border-radius: 9999px`, `[icon]` slot) | Deal Score Tag anatomy diagram | July 6 2026 (Phase-2 restructure; stale since the June 1 2026 correction pass) | Contradicted the spec's own Reference CSS and the shipped contact sheet, which build a **25×18 badge / 18px Fantastic block at 4px radius** (`--vs-radius-xs` — "matches badge rx, NOT pill") with no icon slot. Shipped rect values kept in §2.2/§3.3/§9.3. |
| Chips described as **32px** tall (Part A intro comparison + earlier draft dimension) | Part A intro · Part B dimensions note | July 6 2026 (Phase-2 restructure) | The shipped sheet renders **34px** (component-locked); 34 kept everywhere. Open question above tracks the Vince confirmation. |
| Pulse Dot as an **8px inner dot** (`.vs-pulse__dot { inset: 2px }`) + `vs-pulse-ring` keyframes (ring at rest scale 1 → 2, opacity 0.30 → 0), and the prose "12px diameter instead of the web's 8px inner dot" | §2.3 anatomy · §4.3 reuse note · §9.4 Reference CSS | July 7 2026 | **Vince — the sheet's 3px implementation is canon:** a 3×3 dot centered in the 12px box + `vs-pulse-expand` keyframes (ring scale 0.25 → 1, opacity 0.4 → 0) + `display: inline-block` on `.vs-pulse`, adopted verbatim from the shipped contact sheet. |
