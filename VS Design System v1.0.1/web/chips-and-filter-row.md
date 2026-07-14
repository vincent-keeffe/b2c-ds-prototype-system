# Chips & Filter Row (Web)

**Platform:** WEB · **Category:** Inputs & Selection (toggle / filter primitives)
**Status:** SOLIDIFIED — v1.0 (May 2026 Option A merge of the former Chips v1.2 + Filter Row v1.1 specs → Part A · Part B of this file) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-web-contact-sheet.html` → Inputs & Selection → Chips · Chips — Rounded Rectangle · Filter Row
**Composes:** Icons from the `icons.md` registry (`iconFilter.svg`; dimension icons on action chips) · tokens (`color-tokens.md` · `spacing-tokens.md` · `shape-tokens.md` · `elevation-tokens.md` · `state-tokens.md` · `motion-tokens.md` · `vs-type-tokens.css`)
**Composed by:** Part B (Filter Row) composes the Part A chip; filter strips above result sets on category-landing, listing, map, and detail pages

> **Part A — Chip:** a small, interactive surface that represents a discrete value the user can toggle on/off, remove, or trigger. **Part B — Filter Row:** a horizontal strip of filter affordances composed entirely from Part A chips. A chip is NOT a Badge (`components-badges.md` — static, non-interactive labels) and NOT a Button (`components-buttons.md` — one-shot actions with no sticky selected state). The app-platform chip is `components-tags-chips.md` (app package) — its geometry and selected treatment differ; never cross-apply values between platforms.

> All values use VS design tokens. Filter Row is built from `.vs-chip` primitives — every interactive cell in a Filter Row is a chip, never a parallel "filter button" component. Type uses `--t-minor-*` tokens. Color uses `--vs-color-*`. Hover lift uses the elevation system's `--vs-shadow-control` token. Focus rings use the tokens in `state-tokens.md`.

> **Why Chips + Filter Row live in one file.** Filter Row composes the Chip primitive — they share state model, tokens, hover/focus behavior, and a11y wiring. Consolidating keeps the source of truth contiguous and avoids drift between the two specs.

---

# PART A — CHIPS

## 1. Purpose & where used

A chip is a small, interactive surface that represents a discrete value the user can toggle on/off, remove, or trigger. Chips appear in filter strips, applied-filter rows, multi-select tag inputs, and suggestion strips — anywhere the user manipulates a set of discrete values inline. Part B below composes chips into the Filter Row pattern.

### Mental model

A VS chip is **one component** with two **shapes**, three **variants**, and six **states** — not multiple component types.

| Axis | Options |
|---|---|
| Shape | **Rounded Rectangle** (`.vs-chip--rect`, `border-radius: 4px` — **favored** shape, Vince July 7 2026) · **Pill** (base-class geometry, `border-radius: 9999px` — secondary, kept where the pill is iconic) |
| Variant | **Neutral** · **Primary (Cobalt)** · **Teal** |
| State | **Default** · **Hover** · **Focus-visible** · **Pressed** · **Pressed + Hover** · **Disabled** |

"Filter chip" and "Input chip" are **use patterns**, not separate components — both are the Teal variant in production, distinguished only by interaction (`aria-pressed` toggle vs. remove `✕` action).

## 2. Anatomy

```
┌─────────────────────────────────────┐
│  ┌───┐  ┌───────────────┐  ┌───┐    │
│  │ I │  │ Label          │  │ ✕ │   │  ← .vs-chip (button)
│  └───┘  └───────────────┘  └───┘    │
│   ↑           ↑              ↑      │
│ Leading    Label           Close    │
│ icon       (required)      icon     │
│ (optional)                 (optional, Input chip pattern)
└─────────────────────────────────────┘
   ↑                        ↑
  4px gap                 4px gap
   |                        |
   └─── 12px horizontal padding (--vs-space-md) on both sides
   |
  height: 32px
  border: 1px solid (variant color)
  border-radius: 4px (Rect, .vs-chip--rect — favored) or 9999px (Pill)
```

| Part | Required? | Source |
|---|---|---|
| Label | Required | `t-minor` (14px); weight changes Reg→Med on selection (see §3.2) |
| Surface (bg + border) | Required | One of three variants (Neutral / Cobalt / Teal); border 1px at all states |
| Leading icon | Optional | 16×16 SVG with `currentColor`; precedes label by 4px gap |
| Close icon (`✕`) | Optional (Input chip only) | Trails the label; `opacity: 0.55` so it reads as a discrete affordance |
| Ghost label (`::after`) | Required | Hidden Medium-weight twin of the label that reserves width — prevents jitter on selection |

## 3. Dimensions & tokens

### 3.1 Sizing & shape

| Property | Value |
|---|---|
| Height | **32px** (fixed across all variants and shapes) /* component-locked */ |
| Horizontal padding | `--vs-space-md` (12px) left and right |
| Internal gap (label ↔ icon) | **4px** (`--vs-space-xs`, uniform at all sizes) |
| Border | **1px solid** at all states — never changes weight |
| Radius — Rect (**favored** — Vince, July 7 2026) | `--vs-radius-xs` (4px) — applied via `.vs-chip--rect` modifier |
| Radius — Pill (secondary) | `9999px` (full pill) |
| Touch target | 32px height meets touch min when given 8px vertical hit-area buffer; for true 48×48 add a `::before` hit area in mobile contexts |

> **Shape is the only thing `.vs-chip--rect` changes.** All states, variants, transitions, and interaction model are inherited from `.vs-chip` and its variant + `aria-pressed` modifiers.

**Component-locked exceptions** (each carries its comment in the CSS):

| Exception | Where | Justification |
|---|---|---|
| `line-height: 1` | chip label | overrides `--t-minor-lh` because chips are single-line controls |
| `0 1px 2px rgba(4,9,44,0.08)` pressed glow | `[aria-pressed="true"]` | spec'd inline — "settled glow" exception; see `elevation-tokens.md` "Control shadow" section, "Chip on pressed" row |

### 3.2 Type — chip labels

> **Critical:** Chip label weight changes only on the **selection** axis (Default → Pressed). It does **not** change on hover. Layout shift is prevented by a hidden `::after` ghost element that reserves the wider Medium-weight width so the chip's box never reflows.

> **Why weight = selection (Pattern A):**
> Chips have two orthogonal semantic axes:
>
> - **Selection axis** — Default ↔ Pressed (sticky, the chip stays in its new state until clicked again)
> - **Hover axis** — On ↔ Off (transient, follows the cursor)
>
> Mapping weight to selection (Reg → Med on press) and light to hover (flat → ambient lift) keeps each axis on its own visual channel. The earlier model that used Medium on hover conflated the two: when you clicked a chip, the cursor stayed inside it, so the chip moved Default → Hover (Med) → Pressed+Hover. If hover and pressed both used Med, the only weight change at the click moment had to come from one of them — and reverting Med → Reg at click moment read as deactivation, not commitment.
>
> Pattern A removes that ambiguity: the click trajectory is Reg (default) → Reg (hover) → Med (pressed+hover), with weight only ever increasing on selection. Hover communicates "this is interactive" via light; selection communicates "this is now committed" via weight.

| State | Weight token | Resolved | Letter-spacing token | Resolved |
|---|---|---|---|---|
| Default | `--t-minor-w` | **400 Regular** | `--t-minor-ls` | `0.00561em` |
| Hover | `--t-minor-w` | **400 Regular** | `--t-minor-ls` | `0.00561em` |
| Focus-visible | `--t-minor-w` | **400 Regular** | `--t-minor-ls` | `0.00561em` |
| Pressed | `--t-minor-w-med` | **500 Medium** | `--t-minor-ls-med` | `0.01061em` |
| Pressed + Hover | `--t-minor-w-med` | **500 Medium** | `--t-minor-ls-med` | `0.01061em` |
| Disabled | `--t-minor-w` | **400 Regular** | `--t-minor-ls` | `0.00561em` |

Size is `--t-minor-size` (14px) at all states. Line-height is **1** (overrides `--t-minor-lh` because chips are single-line controls).

> The ghost label still pre-reserves the Medium-weight width even though hover doesn't trigger the weight swap — this keeps Default and Pressed widths identical so toggling never causes neighbors to shift.

#### SCSS — recommended pattern

```scss
.vs-chip {
  // ... layout ...
  font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w);     // 400 Regular — default
  letter-spacing: var(--t-minor-ls);
  line-height: 1;                     // chips are single-line
  box-shadow: none;
}

// Hover (un-pressed): no weight change — chip lifts via ambient shadow
.vs-chip:hover:not([aria-pressed="true"]):not(:disabled) {
  box-shadow: var(--vs-shadow-control);
}

// Focus-visible — keyboard ring only, no weight change
.vs-chip:focus-visible {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color);
  outline-offset: var(--vs-focus-ring-offset);
}

// Pressed (active): 500 Medium — signals committed selection
// Subtle glow keeps the chip "lit" once selected.
.vs-chip[aria-pressed="true"] {
  font-weight: var(--t-minor-w-med);
  letter-spacing: var(--t-minor-ls-med);
  box-shadow: 0 1px 2px rgba(4, 9, 44, 0.08);  /* spec'd inline — "settled glow" exception in elevation-tokens.md */
}

// Pressed + Hover: stay Medium, return to full ambient lift
.vs-chip[aria-pressed="true"]:hover:not(:disabled) {
  box-shadow: var(--vs-shadow-control);
}
```

#### Layout-stability ghost label

Because `font-weight` is a discrete (non-animatable) property, switching from Regular → Medium causes visible width jitter. The fix is a hidden `::after` ghost on the label that always reserves the wider Medium-weight width:

```css
.vs-chip__label {
  position: relative;
  display: inline-block;
}
.vs-chip__label::after {
  content: attr(data-label);
  display: block;
  font-weight: var(--t-minor-w-med);
  letter-spacing: var(--t-minor-ls-med);
  font-size: var(--t-minor-size);
  font-family: inherit;
  height: 0;
  overflow: hidden;
  visibility: hidden;
  white-space: nowrap;
  pointer-events: none;
}
```

Markup pattern:
```html
<button class="vs-chip">
  <span class="vs-chip__label" data-label="Chicago Bulls">Chicago Bulls</span>
</button>
```

The `data-label` attribute is required — it's what the ghost reads to reserve width.

### 3.3 Transitions

All chip transitions run for **200ms** with `--vs-ease-standard` on the following properties:

```css
transition:
  letter-spacing var(--vs-duration-base) var(--vs-ease-standard),
  background     var(--vs-duration-base) var(--vs-ease-standard),
  box-shadow     var(--vs-duration-base) var(--vs-ease-standard),
  color          var(--vs-duration-base) var(--vs-ease-standard),
  border-color   var(--vs-duration-base) var(--vs-ease-standard);
```

`font-weight` is not animated (discrete property) — `letter-spacing` carries the visual cushion during the weight swap.

## 4. Variants & modifiers

Three variants ship — each defined by **border color + pressed-tint background + interaction text color**. Default-state text color is unified at `var(--vs-color-on-surface)` across all variants for consistency. Variant identity stays in the border at all states; the hover shadow is the system shadow ink (`--vs-color-shadow`) so the affordance reads as physical light, not as variant decoration.

| Variant | Class | Border | Pressed tint bg | Hover/Pressed text |
|---|---|---|---|---|
| Neutral | `.vs-chip` (base) | `--vs-color-outline` | `--vs-color-surface-dim` | `--vs-color-on-surface` |
| Primary (Cobalt) | `.vs-chip--primary` | `--vs-color-primary` | `--vs-color-primary-container` | `--vs-color-primary` |
| Teal | `.vs-chip--teal` | `--vs-color-accent` | `--vs-color-accent-container` | `--vs-color-on-accent-container` |

> **Cobalt is the new primary as of April 2026.** Earlier system used Magenta — those references are deprecated. Magenta is now Secondary / brand expression only and is not used for chip variants.

Shape modifier: `.vs-chip--rect` (border-radius `--vs-radius-xs` 4px — the **favored** shape, Vince July 7 2026) — shape is the only change; see §3.1.

### 4.1 Variant selection guidance

| Use | Variant |
|---|---|
| Filter strips, applied filters, multi-select tag input | **Teal** |
| Primary action surface — single-select category, primary-call action | **Primary (Cobalt)** |
| Neutral/secondary tag display, low-emphasis classification | **Neutral** |

Avoid mixing variants in the same strip — pick one variant per row to read as a unified group.

### 4.2 Use patterns

**Filter chips (Teal variant).** Toggle filters on/off via `aria-pressed`. Pressed state = active filter. Use Teal variant for filter strips. Filter strips on mobile scroll horizontally — never wrap to a second row. Fade trailing edge with a gradient mask. (Markup → §9.2.)

**Input chips (Teal variant + close icon).** Represent a value entered into a field (tags). Always shown as `aria-pressed="true"` (active selection) with a `✕` close icon. Click removes. (Markup → §9.3.)

**Rounded Rectangle (favored shape — Vince, July 7 2026).** Add `.vs-chip--rect` to the base chip — same variants, states, and interaction model. (Markup → §9.4.)

### 4.3 Rect vs Pill — shape decision rule

Both shapes share variants, states, and interaction model. The only thing they differ on is `border-radius`. **Rect (4px) is the favored/default recommendation** (Vince, July 7 2026); Pill remains the secondary shape for the roles where the full radius is iconic. Choose by role:

| Context | Use | Why |
|---|---|---|
| Default — chip strips, applied filters, suggestion strips, and any standalone chip without a stronger pull below | **Rect** (4px / `--vs-radius-xs`) — **favored** | Reads structured and in-system beside the 4px button/input shape family (Vince, July 7 2026). |
| Chips sitting *inline* with form controls (text fields, selects, dropdowns) | **Rect** (4px) | The chip's radius matches the 4px form-control radius; the row reads as a unified form surface, not as two competing shape families. |
| Chips inside a card or panel | **Rect** (4px) | Echoes the container system's structured shape; pill chips nested inside a panel feel like floating bubbles. |
| Filter Row **action row** — chips beside the pill icon-only toggle (Part B §4.1–§4.2) | **Pill** | The 32×32 icon-only toggle is pill (Vince-confirmed — unchanged); chips in the same row match its geometry. Never mix shapes in one row. |
| Chips on a marketing surface, hero, or branded moment | **Pill** | Branded surfaces use the rounder, friendlier shape — pill reads as approachable, rect reads as utilitarian. |
| Chips that act as "tags" alongside a heading or above content | **Pill** | Tags are visual punctuation; the pill's full radius is iconic for that role. |

**When unsure:** default to **Rect** (favored — Vince, July 7 2026). Pill is the deliberate choice for tag-punctuation, brand-expressive, and pill-toggle-anchored contexts.

**Don't:**

- Mix Pill and Rect in the same row. Pick one shape per surface.
- Use Pill inside a card or panel — the shape contrast reads as a mistake.

## 5. States

Six states across all variants (Default, Hover, Focus-visible, Pressed, Pressed+Hover, Disabled). Hover lift is communicated via the elevation system's `--vs-shadow-control` token. Pressed retains a subtle glow (`0 1px 2px rgba(4,9,44,0.08)` — spec'd inline, see `elevation-tokens.md` "Control shadow" section, "Chip on pressed" row) so the chip stays "lit" once committed; pressed+hover returns to the full ambient shadow. Border weight (1px) and color (variant) never change. Focus-visible is variant-agnostic — the same cobalt outline ring at 2px offset.

### Neutral

| State | Background | Border | Text | Shadow | Weight | Outline (focus) |
|---|---|---|---|---|---|---|
| Default | `--vs-color-surface` | 1px `--vs-color-outline` | `--vs-color-on-surface` | none | 400 Regular | — |
| Hover | `--vs-color-surface` | 1px `--vs-color-outline` | `--vs-color-on-surface` | `--vs-shadow-control` | 400 Regular | — |
| Focus-visible | `--vs-color-surface` | 1px `--vs-color-outline` | `--vs-color-on-surface` | none | 400 Regular | 2px `--vs-color-outline-focus`, offset 2px |
| Pressed | `--vs-color-surface-dim` | 1px `--vs-color-outline` | `--vs-color-on-surface` | `0 1px 2px rgba(4,9,44,0.08)` | 500 Medium | — |
| Pressed + Hover | `--vs-color-surface-dim` | 1px `--vs-color-outline` | `--vs-color-on-surface` | `--vs-shadow-control` | 500 Medium | — |
| Disabled | `--vs-color-surface` | 1px `--vs-color-outline` | `--vs-color-disabled-content` | none | 400 Regular | — |

### Primary (Cobalt)

| State | Background | Border | Text | Shadow | Weight | Outline (focus) |
|---|---|---|---|---|---|---|
| Default | `--vs-color-surface` | 1px `--vs-color-primary` | `--vs-color-on-surface` | none | 400 Regular | — |
| Hover | `--vs-color-surface` | 1px `--vs-color-primary` | `--vs-color-primary` | `--vs-shadow-control` | 400 Regular | — |
| Focus-visible | `--vs-color-surface` | 1px `--vs-color-primary` | `--vs-color-on-surface` | none | 400 Regular | 2px `--vs-color-outline-focus`, offset 2px |
| Pressed | `--vs-color-primary-container` | 1px `--vs-color-primary` | `--vs-color-primary` | `0 1px 2px rgba(4,9,44,0.08)` | 500 Medium | — |
| Pressed + Hover | `--vs-color-primary-container` | 1px `--vs-color-primary` | `--vs-color-primary` | `--vs-shadow-control` | 500 Medium | — |
| Disabled | `--vs-color-surface` | 1px `--vs-color-outline` | `--vs-color-disabled-content` | none | 400 Regular | — |

### Teal

| State | Background | Border | Text | Shadow | Weight | Outline (focus) |
|---|---|---|---|---|---|---|
| Default | `--vs-color-surface` | 1px `--vs-color-accent` | `--vs-color-on-surface` | none | 400 Regular | — |
| Hover | `--vs-color-surface` | 1px `--vs-color-accent` | `--vs-color-on-accent-container` | `--vs-shadow-control` | 400 Regular | — |
| Focus-visible | `--vs-color-surface` | 1px `--vs-color-accent` | `--vs-color-on-surface` | none | 400 Regular | 2px `--vs-color-outline-focus`, offset 2px |
| Pressed | `--vs-color-accent-container` | 1px `--vs-color-accent` | `--vs-color-on-accent-container` | `0 1px 2px rgba(4,9,44,0.08)` | 500 Medium | — |
| Pressed + Hover | `--vs-color-accent-container` | 1px `--vs-color-accent` | `--vs-color-on-accent-container` | `--vs-shadow-control` | 500 Medium | — |
| Disabled | `--vs-color-surface` | 1px `--vs-color-outline` | `--vs-color-disabled-content` | none | 400 Regular | — |

> **Why focus-visible doesn't change the bg.** A keyboard focus ring is supplemental — the chip is already at its rest visual; the ring just announces "you can press Enter to toggle this." Avoid combining hover and focus-visible affordances; they are separate intent signals.

Web is light-only (Vince, July 7 2026); dark theming is an APP concern.

## 6. Rules — do / don't

**Do:**
- Use Teal for filters and input chips — this is the established pattern.
- Lead with an icon when the chip triggers an action (vs. toggles a filter).
- Use the `data-label` attribute on every chip — it's required for the layout-stable weight shift.
- Pick one variant per chip row.
- Match shape to context: Rect (4px) is the favored default; Pill for tag-punctuation, branded moments, and pill-toggle-anchored rows (§4.3).

**Don't:**
- Mix variants within the same row (Neutral + Primary together looks like one selects and another doesn't).
- Mix shapes within the same row (Pill + Rect together reads as a system mistake).
- Use chips where a radio group or checkbox list would be clearer — chips are space-efficient, not always more scannable.
- Use more than ~8 chips in a strip before offering a "More filters" overflow.
- Wrap chip strips to a second row on mobile — scroll instead.
- Override `font-weight` independently of `letter-spacing` — they move together by design (Reg → Med on selection only).
- Add a hover ring or border thickening — hover is communicated by the ambient shadow alone; doubling the affordance makes the chip feel heavy.
- Tint the hover shadow with the variant color — the shadow ink is the system's `--vs-color-shadow` across all variants per the elevation system's "one shadow ink" rule.

**When NOT to use this:** static, non-interactive labels are Badges (`components-badges.md`); one-shot actions with no sticky selected state are Buttons (`components-buttons.md`); mutually-exclusive form choices with more than a handful of options are radio groups (`inputs.md`).

**Platform boundary:** this spec is web-only; the app equivalent is `components-tags-chips.md` (app package) — do not carry values across.

### 6.1 Responsive

Chips are **size-stable across breakpoints** — height stays at 32px on every viewport. What changes:

| Breakpoint | Behavior |
|---|---|
| Mobile (< 480px) | Chip strips scroll horizontally — never wrap to a second row. Trailing edge fades with a gradient mask. Add a `::before` hit-area buffer to bring the touch target to 48×48 (48 − 32 = 16px split top/bottom = 8px each side). |
| Tablet (480 – 1023px) | Chip strips can either scroll or wrap based on container — but never both in the same surface (pick one for visual rhythm). |
| Desktop (≥ 1024px) | Chip rows wrap by default. If the row exceeds ~8 chips, surface a "More filters" overflow button rather than a deep wrap stack. |

Chips do not change variant by viewport — a Teal filter chip on mobile is the same Teal filter chip on desktop. Density (gap between chips) stays at 8px on every viewport unless the parent component (e.g., Filter Row) overrides.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Label (`.vs-chip__label`) | The discrete value the chip represents — a filter value ("Floor Seats", "Under $100"), an entered tag ("Section 114"), a category | Filter/search/input state. `data-label` **must mirror the visible label text exactly** — the `::after` ghost reads it to reserve the Medium-weight width (§3.2) | `white-space: nowrap` — the label never wraps or truncates; the chip hugs its content and resizes when the label changes. Long strips scroll (§6.1) | Label is required — never render a label-less chip (the icon-only toggle is a Part B pattern with its own `aria-label`) |
| Leading icon | Optional 16×16 SVG, `currentColor` | `icons.md` registry SVG, inlined complete — never hand-authored or truncated | Fixed size, `flex-shrink: 0` | Omit when the chip toggles a filter (icons lead action-triggering chips, §6) |
| Close icon (`.vs-chip__icon`) | Fixed `✕` glyph — Input chip pattern only | Static (this spec) | — | Omit outside the Input chip pattern |

**What never varies:** the anatomy (§2), 32px height, 1px border, state treatments (§5), token bindings (§3–§4) — those are structure, not data.

## 8. Copy & voice

- Chip labels render the value they represent verbatim — the component applies **no case transformation** (no caps variant tokens anywhere in the chip). Shipped demos use short Title Case values ("Floor Seats", "Under $100", "Section 114", "E-Ticket").
- Keep labels compact — a chip is a scannable value, not a sentence; strips cap at ~8 chips before a "More filters" overflow (§6).
- Chip copy is utility copy — persuasion and urgency language live in the Badge/messaging families, never in chip labels. Any generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know).

## 9. Reference markup & CSS

### 9.1 Base chip

```html
<button class="vs-chip">
  <span class="vs-chip__label" data-label="Chicago Bulls">Chicago Bulls</span>
</button>
```

### 9.2 Filter chips (Teal variant)

```html
<button class="vs-chip vs-chip--teal" aria-pressed="true">
  <span class="vs-chip__label" data-label="Floor Seats">Floor Seats</span>
</button>
<button class="vs-chip vs-chip--teal" aria-pressed="false">
  <span class="vs-chip__label" data-label="Under $100">Under $100</span>
</button>
```

### 9.3 Input chips (Teal variant + close icon)

```html
<button class="vs-chip vs-chip--teal" aria-pressed="true" onclick="this.remove()">
  <span class="vs-chip__label" data-label="Section 114">Section 114</span>
  <span class="vs-chip__icon">✕</span>
</button>
```

### 9.4 Rounded Rectangle

```html
<button class="vs-chip vs-chip--rect vs-chip--teal" aria-pressed="true">
  <span class="vs-chip__label" data-label="E-Ticket">E-Ticket</span>
</button>
```

### 9.5 Production base CSS

This is the working CSS pattern from the contact sheet. Pattern A weight model + Ambient light hover. Use as the starting point for component implementation. (Ghost-label CSS → §3.2.)

```css
.vs-chip {
  display: inline-flex;
  align-items: center;
  gap: var(--vs-space-xs);            /* 4px — icon↔label gap, uniform at all sizes */
  height: 32px;
  padding: 0 var(--vs-space-md);
  border-radius: 9999px;
  font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w);      /* 400 Regular — default, hover, disabled */
  letter-spacing: var(--t-minor-ls);
  line-height: 1;
  cursor: pointer;
  border: 1px solid var(--vs-color-outline);
  background: var(--vs-color-surface);
  color: var(--vs-color-on-surface);
  font-family: inherit;
  white-space: nowrap;
  box-shadow: none;
  transition:
    letter-spacing var(--vs-duration-base) var(--vs-ease-standard),
    background     var(--vs-duration-base) var(--vs-ease-standard),
    box-shadow     var(--vs-duration-base) var(--vs-ease-standard),
    color          var(--vs-duration-base) var(--vs-ease-standard),
    border-color   var(--vs-duration-base) var(--vs-ease-standard);
}

/* Focus ring — variant-agnostic, keyboard only */
.vs-chip:focus-visible {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color);
  outline-offset: var(--vs-focus-ring-offset);
}

/* Neutral — hover (un-pressed): ambient lift, no weight change */
.vs-chip:hover:not(:disabled):not([aria-pressed="true"]):not(.vs-chip--primary):not(.vs-chip--teal) {
  box-shadow: var(--vs-shadow-control);
}
/* Neutral — pressed: Medium weight (committed selection) + subtle glow */
.vs-chip[aria-pressed="true"]:not(.vs-chip--primary):not(.vs-chip--teal) {
  background: var(--vs-color-surface-dim);
  font-weight: var(--t-minor-w-med);
  letter-spacing: var(--t-minor-ls-med);
  box-shadow: 0 1px 2px rgba(4, 9, 44, 0.08);
}
/* Neutral — pressed + hover: stay Medium, return to full ambient lift */
.vs-chip[aria-pressed="true"]:hover:not(:disabled):not(.vs-chip--primary):not(.vs-chip--teal) {
  background: var(--vs-color-surface-dim);
  box-shadow: var(--vs-shadow-control);
}

/* Primary (Cobalt) variant */
.vs-chip--primary { border-color: var(--vs-color-primary); }
/* Hover (un-pressed): ambient lift, color shift only on hover */
.vs-chip--primary:hover:not(:disabled):not([aria-pressed="true"]) {
  color: var(--vs-color-primary);
  box-shadow: var(--vs-shadow-control);
}
/* Pressed: Medium weight + subtle glow */
.vs-chip--primary[aria-pressed="true"] {
  background: var(--vs-color-primary-container);
  color: var(--vs-color-primary);
  font-weight: var(--t-minor-w-med);
  letter-spacing: var(--t-minor-ls-med);
  box-shadow: 0 1px 2px rgba(4, 9, 44, 0.08);
}
/* Pressed + hover: stay Medium, full ambient lift */
.vs-chip--primary[aria-pressed="true"]:hover:not(:disabled) {
  background: var(--vs-color-primary-container);
  color: var(--vs-color-primary);
  box-shadow: var(--vs-shadow-control);
}

/* Teal variant */
.vs-chip--teal { border-color: var(--vs-color-accent); }
/* Hover (un-pressed): ambient lift, color shift only on hover */
.vs-chip--teal:hover:not(:disabled):not([aria-pressed="true"]) {
  color: var(--vs-color-on-accent-container);
  box-shadow: var(--vs-shadow-control);
}
/* Pressed: Medium weight + subtle glow */
.vs-chip--teal[aria-pressed="true"] {
  background: var(--vs-color-accent-container);
  color: var(--vs-color-on-accent-container);
  font-weight: var(--t-minor-w-med);
  letter-spacing: var(--t-minor-ls-med);
  box-shadow: 0 1px 2px rgba(4, 9, 44, 0.08);
}
/* Pressed + hover: stay Medium, full ambient lift */
.vs-chip--teal[aria-pressed="true"]:hover:not(:disabled) {
  background: var(--vs-color-accent-container);
  color: var(--vs-color-on-accent-container);
  box-shadow: var(--vs-shadow-control);
}

/* Disabled — applies across all variants */
.vs-chip:disabled {
  background: var(--vs-color-surface);
  border-color: var(--vs-color-outline);
  color: var(--vs-color-disabled-content);
  box-shadow: none;
  cursor: not-allowed;
  pointer-events: none;
}

/* Rounded Rectangle shape — only border-radius changes. Favored shape (Vince, July 7 2026). */
.vs-chip--rect {
  border-radius: var(--vs-radius-xs);  /* 4px */
}

/* Close icon (Input chip pattern) */
.vs-chip__icon {
  display: inline-flex;
  align-items: center;
  flex-shrink: 0;
  font-size: 10px;
  opacity: 0.55;
  /* gap to label comes from the chip's 4px flex gap — no extra margin */
}
```

### 9.6 Static-state pattern (for design docs / Storybook)

`.vs-chip--static` plus pseudo-class modifiers (`.is-hover`, `.is-focus`, `.is-pressed`, `.is-pressed-hover`, `.is-disabled`) lets you render any state non-interactively for documentation and visual specs. Production uses `aria-pressed` toggling on a real `<button>`.

```css
.vs-chip--static {
  cursor: default;
  pointer-events: none;
}
.vs-chip--static.is-hover { /* same as :hover state */ }
.vs-chip--static.is-focus { /* same as :focus-visible state */ }
.vs-chip--static.is-pressed { /* same as [aria-pressed="true"] */ }
.vs-chip--static.is-pressed-hover { /* both combined */ }
.vs-chip--static.is-disabled { /* same as :disabled */ }
```

## 10. Accessibility

- Use `<button>` with `aria-pressed="true|false"` for toggle chips (filter chips, input chips). The `aria-pressed` value carries selection semantics — color is supplemental.
- For input chips with a close action: the close icon is part of the same button (clicking anywhere removes). For independent close affordances, use a nested `<button aria-label="Remove [label]">`.
- Group related filter chips in `<fieldset>` with `<legend>` ("Filter by category").
- Disabled chips must use `disabled` attribute on the `<button>` — `pointer-events: none` alone is not accessible.
- When a chip is removed via close action, move focus to the previous chip or the parent input field.
- Use `aria-live="polite"` on the chip container to announce additions/removals.
- Focus ring uses `:focus-visible` (keyboard only), not `:focus` (which fires on mouse clicks too).

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (labels, optional leading icon per §7), and shape/variant selection from §4.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions (32px height, 1px border, 12px padding), the Pattern A weight model, or the `data-label` ghost contract — unless the task input directly specifies the change.
> **Icons:** registry SVGs from `assets/icons/` only, inlined as-is (harness byte-matched) — never hand-authored, truncated, or recolored glyphs.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART B — FILTER ROW

## 1. Purpose & where used

A row of filter affordances arranged horizontally above a result set. Three building blocks compose into two row patterns. Every interactive cell is a Part A chip — never a parallel "filter button" component.

Two production patterns ship:

1. **Action row** — `[Toggle] [Action chip + icon] [Action chip + icon] …` — used when each chip jumps to a single dimension's picker (date, price band, deal availability, home/away). Used on category landing / event-list pages.
2. **Dropdown row** — `[Toggle?] [Dropdown chip ▾] [Dropdown chip ▾] … [Clear]` — used when each chip exposes a menu with multiple values (price range, ticket count, ticket type). Used on listing / map / detail pages.

Mixing the two patterns in one row is **allowed** but should be rare — when it happens, group action chips first, dropdown chips after, and never alternate. Action chips read as "tap to change one thing"; dropdown chips read as "tap to pick from a list" — interleaving them muddles the affordance.

## 2. Anatomy

```
┌ .vs-filter-row ────────────────────────────────────────────────────────────┐
│ (⛭)   (icon Any Date)   (icon Home / Away)   [ $132 – $532 ▾ ]     Clear   │
│  ↑          ↑                                       ↑                 ↑     │
│ Filter    Action chip (pill, leading icon)     Dropdown chip       Clear    │
│ toggle                                         (rect, chevron)   (magenta)  │
└─────────────────────────────── 8px gaps · scrolls horizontally, never wraps ┘
```

| Block | What it is | Built from |
|---|---|---|
| **Filter toggle** (optional, leftmost) | Icon-only chip; opens a full filter overlay (sheet on mobile, drawer/menu on desktop) | `.vs-chip` + `.vs-chip--icon-only` |
| **Action chip** | Pill chip with leading icon + label; tap opens a focused control (date picker, single-dimension menu) | `.vs-chip` + `.vs-chip__icon-leading` |
| **Dropdown chip** | Rect chip with label + trailing chevron; menu trigger that surfaces filter values | `.vs-chip vs-chip--rect` + `.vs-chip__chevron` |
| **Clear** (optional, rightmost) | Magenta text link; resets all applied filters in this row | Plain `<button>` styled per §4.4 |

## 3. Dimensions & tokens

| Property | Value | Token |
|---|---|---|
| Row height | **32px** (chip-driven; row has no intrinsic height) | — |
| Inter-chip gap | **8px** | `--vs-space-sm` |
| Vertical padding above/below row | **8px** (when row sits inside a card or section) | `--vs-space-sm` |
| Horizontal padding (mobile, inside scroll container) | **16px** start padding (so first chip clears the viewport edge) + **24px** end padding (fade reveals next chip) | `--vs-space-lg` / `--vs-space-xl` |
| Wrap behavior | **Never wrap** — single line, horizontally scrollable on overflow | — |
| Edge fade (mobile, when overflowing) | 16px linear-gradient mask on trailing edge | — |

> **Why no wrap:** filter rows are scannable indices, not content. Wrapping a strip of filters to a second row turns a 32px-tall element into 72px, pushes the result set down, and breaks the "everything I can filter by lives in this thin strip" mental model. On mobile, the user expects to swipe — match that expectation.

### Token map (recap)

| Where | Token / value |
|---|---|
| Row gap | `--vs-space-sm` (8px) |
| Row vertical padding | `--vs-space-sm` (8px) |
| Mobile container padding-left | `--vs-space-lg` (16px) |
| Trailing fade width | `--vsfr-fade-width` (24px — component-scoped local token; tuned to ~75% of chip height) |
| Toggle chip width | 32px (matches chip height) |
| Leading-icon size | 20×20 (icons.md default) |
| Leading-icon → label gap | 4px (chip's `--vs-space-xs` flex gap) |
| Leading-icon color (in Filter Row) | `#086E88` (teal-600) — explicit override |
| Chevron size | 16×16 |
| Chevron → label gap | 4px (chip's `--vs-space-xs` flex gap) |
| Chevron rotation duration | `--vs-duration-base` (200ms) |
| Chevron easing | `--vs-ease-standard` |
| Clear color (rest) | `--vs-color-secondary` (`#CE3197`) |
| Clear color (hover) | `--vs-color-secondary-dark` (`#8F1564`) |
| Clear weight | `--t-minor-w-bold` (700) |
| Clear size | `--t-minor-size` (14px) |

## 4. Variants & building blocks

Every cell inherits the full Part A chip system — the blocks below add only a slot or a modifier each.

### 4.1 Block 1 — Filter toggle (icon-only chip)

A square icon-only chip that opens the full filter UI (bottom sheet on mobile, side drawer or popover on desktop).

| Property | Value |
|---|---|
| Shape | Pill chip (32×32 — `border-radius: 9999px`, equal width/height makes it a circle visually) |
| Variant | **Neutral** — quiet, never competes with the chips it's introducing |
| Icon | `iconFilter.svg` at **20×20**, color = chip text color (so it follows hover/pressed cascade) |
| Modifier | `.vs-chip--icon-only` (overrides padding to be square) |
| State | Inherits all 5 standard chip states from `.vs-chip` (Default · Hover · Pressed · Pressed+Hover · Disabled) |

> **Why Neutral, not Cobalt-filled:** the toggle is wayfinding furniture for the row, not a primary CTA. The Cobalt-filled square that appeared in early reference images was a stale hover state from a prior model — superseded by the chip system's ambient-light hover (April 2026, Pattern A). Using a primary-styled control would visually shout louder than the actual filter chips beside it.

**Pressed = filter overlay open.** The chip's standard `[aria-pressed="true"]` state (Neutral tint bg `#F6F6FB` + Medium-weight implied / N/A here because icon has no weight) signals the overlay is open. Toggle both `aria-pressed` and `aria-expanded` together when the overlay opens/closes.

### 4.2 Block 2 — Action chip with leading icon

Pill chip that displays a filter dimension's current state inline (e.g. "Any Date" / "Tickets under $100" / "Deals Available"). Tap opens a focused single-dimension control.

| Property | Value |
|---|---|
| Shape | Pill (base `.vs-chip` geometry) — matches the icon-only toggle's pill geometry; a legitimate Pill role per Part A §4.3 (Rect is the system-wide favored shape, but shapes never mix within a row) |
| Variant | **Neutral** when no value applied, **Teal** when a value is applied |
| Leading icon | 20×20 SVG at start, **4px** gap to label, color **`#086E88` (teal-600)** — see "Leading-icon color" below |
| Label | Standard chip label, ghost-reserved Medium width |
| Trailing chevron | None |
| State | Inherits all 5 standard chip states |

#### Leading-icon color — explicit teal-600

Inside `.vs-filter-row`, leading icons render at **teal-600 (`#086E88`)** regardless of the chip's variant. This is a deliberate cross-variant convention so the row reads as a unified filter strip even when chips are mixed Neutral (no value applied) + Teal (value applied). Outside Filter Row, leading icons inherit `currentColor` per the standard icon system.

The override is applied at the row level on the icon class, not on the icon SVG itself (CSS → §9.1).

> **Why the row overrides:** if the icon inherited the chip's text color, a Neutral chip would render an Ink-colored calendar and a Teal chip would render a teal-600 calendar. That inconsistency reads as "the icons are status badges" rather than "the icons are dimension labels." Pinning to teal-600 makes the icon a stable wayfinding cue across the whole row.

### 4.3 Block 3 — Dropdown chip with chevron

Rect chip with label + trailing chevron, behaves as a menu button (opens a popover/menu of values).

| Property | Value |
|---|---|
| Shape | **Rect** (`.vs-chip vs-chip--rect`) — `border-radius: 4px` (`--vs-radius-xs`) reads more like a select control |
| Variant | **Neutral** when no value applied, **Teal** when a value is applied |
| Trailing chevron | 16×16 SVG at end, **4px** gap to label, color = chip text color (inherits) |
| ARIA | `aria-haspopup="menu"` + `aria-expanded` reflecting menu open state |
| State | Inherits all 5 standard chip states; `[aria-expanded="true"]` adds chevron rotation |

> **Why rect, not pill:** the chevron suffix gives the chip an asymmetric "this opens something" affordance that pairs naturally with rect geometry — pill + chevron reads as a navigation pill (left/right), whereas rect + chevron reads as a select control (open/closed). The system already uses rect for chips that sit alongside form controls; the dropdown chip extends that convention.

> **Chevron is inline, not a library icon.** It's a 4-point path, used in 3+ components (dropdown chip, select, accordion). Until the icon registry (`icons.md`) ships a shared chevron-down icon, inline this small path. When the icon ships, swap to `<svg><use href="#iconChevronDown"/></svg>`.

### 4.4 Block 4 — Clear action (right-aligned)

A text-only link at the right edge of a filter row that resets every applied filter in that row.

| Property | Value | Token |
|---|---|---|
| Type | `<button>` styled as text link | — |
| Color | **Magenta** (`var(--vs-color-secondary)` = `#CE3197`) | `--vs-color-secondary` |
| Type | `--t-minor-w-bold` (700), `--t-minor-size` (14px), Title Case "Clear" | — |
| Underline | None at rest; underline + Cobalt color appear together on hover (per chrome-link hover-reveal pattern) | — |
| Position | `margin-left: auto` — pushes Clear to the row's far right | — |
| Visibility | **Only render when ≥ 1 filter has a value applied** — never show with an empty row | — |

**Why magenta, not Cobalt or red.** Clear is a **soft destructive** action — it removes the user's filter selections (recoverable, reversible) but isn't a system-level error. The system's three options:

| Color | Read |
|---|---|
| **Cobalt** (primary CTA) | Implies "the recommended next step" — wrong, the user picked filters intentionally |
| **Error red** | Implies "danger / cannot be undone" — wrong, clearing filters has no consequence beyond reload |
| **Magenta** (brand secondary) | "Brand pop, attention without alarm" — correct read for a row-scoped reset |

Magenta also visually rhymes with the row's underlying brand color identity without competing with the Teal pressed-state chips beside it.

When clicked, programmatically reset every applied filter in the row, set every action chip back to Neutral + `aria-pressed="false"`, every dropdown chip back to Neutral + `aria-pressed="false"`, and remove the Clear button from the DOM (or hide it).

### 4.5 Sticky filter row modifier

When the filter row sits above a long result list, it can stick to the top of the viewport on scroll (`.vs-filter-row--sticky`, CSS → §9.6). `background` must be opaque to mask scrolled content. `border-bottom` is hairline — heavier separators compete with chip borders. Do **not** add a drop shadow under a sticky filter row — the chip ambient hover shadows would visually collide with it.

## 5. States

All cells inherit the Part A chip states unchanged. The row adds two orthogonal ARIA-driven axes:

### 5.1 Action chip — active vs. inactive

| Filter has value? | Variant | aria-pressed | Visual |
|---|---|---|---|
| No value applied | `.vs-chip` (Neutral) | `false` | White bg, neutral border, leading icon at teal-600 |
| Value applied | `.vs-chip vs-chip--teal` | `true` | Teal-tint bg, Teal border, label Medium-weight, leading icon at teal-600 |

Tapping an action chip opens its picker; the chip itself does not toggle on tap — its `aria-pressed` state is set programmatically based on whether the underlying filter has a value.

### 5.2 Dropdown chip — open-menu state

When the menu is open, set `aria-expanded="true"` (chevron flips). Set `aria-pressed="true"` only when the chip's *value* is applied — the two attributes track orthogonal concerns:

| State | `aria-pressed` | `aria-expanded` | Visual |
|---|---|---|---|
| Closed, no value | `false` | `false` | Neutral default |
| Open menu, no value | `false` | `true` | Neutral default + chevron rotated 180° |
| Closed, value applied | `true` | `false` | Teal pressed (tint bg, border, Medium label) + chevron down |
| Open menu, value applied | `true` | `true` | Teal pressed + chevron rotated 180° |

### 5.3 Filter toggle — overlay open

When the filter sheet/drawer is open, set `aria-expanded="true"` and `aria-pressed="true"` (the chip's pressed visual confirms the overlay is active) — see §4.1.

## 6. Rules — do / don't

**Do:**
- Reuse `.vs-chip` for every interactive cell — never invent a parallel "filter button" component.
- Pin leading icons to teal-600 inside Filter Row — across-row consistency is more valuable than per-chip color theming.
- Switch a chip from Neutral → Teal (`vs-chip--teal` + `aria-pressed="true"`) when its underlying filter has a value applied.
- Use the icon-only chip toggle on mobile to surface an "all filters" sheet — never try to fit every dimension into a single visible row.
- Hide the Clear button when no filter has a value applied.

**Don't:**
- Wrap a filter row to a second visual line — scroll horizontally instead.
- Mix action chips and dropdown chips arbitrarily — group by type within the row.
- Use a Cobalt-filled solid square as the toggle — that's a stale interaction model superseded by the chip system's ambient-light hover.
- Add a drop shadow to sticky filter rows — chip hover shadows already carry the elevation language.
- Omit `aria-haspopup` on chips that open overlays — the screen reader experience collapses to "button" with no hint of what tap does.
- Use error red for Clear — clearing filters is recoverable; magenta carries the right "soft destructive" weight.

**Platform boundary:** this spec is web-only; the app equivalent chip/filter primitives live in `components-tags-chips.md` (app package).

### 6.1 Responsive behavior

**Mobile (< 480px):**
- Single horizontal scrollable row, never wraps.
- 16px container padding-left so first chip clears the screen edge.
- 24px trailing fade reveals "more chips off-screen" affordance.
- Filter toggle pinned to start; Clear (when present) pinned to end via `margin-left: auto` — both stay visible without scrolling only when row is narrow enough; otherwise they scroll with the rest.

**Tablet / Desktop (≥ 480px):**
- Same flex row, may stop overflowing at wide breakpoints.
- Trailing fade still applied; invisible when row doesn't overflow.
- Filter toggle is optional — when filters fit in their entirety with chips visible side-by-side, the toggle can be omitted (clicking a chip opens its individual picker).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Action chip label | Dimension's current state — rest label ("Any Date") or applied value ("Mar 15 – Apr 12") | Filter state, set programmatically (§5.1). The label width changes when the value populates — that's expected (the chip resizes); the ghost label inside `.vs-chip__label` keeps the *current* label's Default↔Pressed transition layout-stable | `white-space: nowrap`; row scrolls | Rest label shows the dimension's "any" state ("Any Date", "Home / Away") — never an empty chip |
| Dropdown chip label | Dimension's current state — rest label ("Any Type") or applied value ("$132 – $532", "2 Tickets") | Same contract as action chips (§5.2) | Same | Same |
| Leading icon (action chips) | One registry icon per dimension (e.g. a calendar for date) | `icons.md` registry, inlined complete; pinned teal-600 by the row override (§4.2) | Fixed 20×20 | Action chips always lead with their dimension icon |
| Toggle icon | `iconFilter.svg` | Static (registry) | Fixed 20×20 | — |
| Clear | Fixed string "Clear" | Static (this spec) | — | **Rendered only when ≥ 1 filter has a value applied** (§4.4) |

**What never varies:** the block anatomy (§2), 32px row height, 8px gaps, chip state model, the teal-600 icon override, Clear's color/weight — structure, not data.

## 8. Copy & voice

- **Clear** is Title Case, exact copy `Clear` (§4.4) — visible text, no `aria-label` needed.
- Dimension rest labels are short Title Case phrases naming the dimension's open state, as shipped in the demos: "Any Date", "Home / Away", "Tickets under $100", "Deals Available", "Any Type".
- Applied-value labels render formatted data, following the demo formats: date ranges "Mar 15 – Apr 12", price ranges "$132 – $532", counts "2 Tickets".
- Row `aria-label` describes what's being filtered: "Filter results", "Filter listings" (§10).
- Filter copy is utility wayfinding — no persuasion or urgency language in chips; generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know).

## 9. Reference markup & CSS

### 9.1 Container + row-level CSS

```css
.vs-filter-row {
  display: flex;
  align-items: center;
  gap: var(--vs-space-sm);            /* 8px between chips */
  padding: var(--vs-space-sm) 0;      /* 8px above/below */
  overflow-x: auto;
  overflow-y: visible;                /* keep ambient hover shadow visible */
  scrollbar-width: none;              /* Firefox */
}
.vs-filter-row::-webkit-scrollbar { display: none; }

/* Trailing fade on overflow (mobile-first).
   --vsfr-fade-width is a component-scoped local token; tuned to ~75% of the chip
   height (32 × 0.75 ≈ 24) so the fade visibly cuts the next chip without obscuring it. */
.vs-filter-row {
  --vsfr-fade-width: 24px;
  mask-image: linear-gradient(
    to right,
    #000 0,
    #000 calc(100% - var(--vsfr-fade-width)),
    transparent 100%
  );
}

/* In-row override: leading icons render at teal-600 across all chip variants */
.vs-filter-row .vs-chip__icon-leading {
  color: #086E88;        /* teal-600 — row-level override */
}

/* Optional Clear sticks right; everything else flows left */
.vs-filter-row__clear {
  margin-left: auto;
}
```

> The `mask-image` fade is applied unconditionally — when the row doesn't overflow, the 24px tail simply ends in empty space and the fade is invisible. This avoids a JS overflow-detection toggle.

### 9.2 Filter toggle (`.vs-chip--icon-only`)

```css
.vs-chip--icon-only {
  width: 32px;
  padding: 0;
  justify-content: center;
}
```

That's the entire modifier. Variant (Neutral), shape, states, transitions, hover lift, focus ring — all inherited from `.vs-chip` unchanged.

```html
<button class="vs-chip vs-chip--icon-only"
        aria-label="Show filters"
        aria-haspopup="dialog"
        aria-expanded="false">
  <svg aria-hidden="true" width="20" height="20" viewBox="0 0 20 20">
    <path d="…" fill="currentColor"/>
  </svg>
</button>
```

### 9.3 Action chip (`.vs-chip__icon-leading`)

```css
.vs-chip__icon-leading {
  display: inline-flex;
  align-items: center;
  flex-shrink: 0;
  margin-left: -2px;     /* optical balance against the chip's left padding (gap to label = chip's 4px flex gap) */
  color: currentColor;   /* default outside Filter Row */
}
```

Markup — no value applied:

```html
<button class="vs-chip" aria-haspopup="dialog" aria-expanded="false">
  <svg class="vs-chip__icon-leading" aria-hidden="true" width="20" height="20" viewBox="0 0 20 20">
    <path d="…" fill="currentColor"/>
  </svg>
  <span class="vs-chip__label" data-label="Any Date">Any Date</span>
</button>
```

Markup — value applied (e.g. "Mar 15 – Apr 12"):

```html
<button class="vs-chip vs-chip--teal" aria-pressed="true" aria-haspopup="dialog" aria-expanded="false">
  <svg class="vs-chip__icon-leading" aria-hidden="true" width="20" height="20" viewBox="0 0 20 20">
    <path d="…" fill="currentColor"/>
  </svg>
  <span class="vs-chip__label" data-label="Mar 15 – Apr 12">Mar 15 – Apr 12</span>
</button>
```

### 9.4 Dropdown chip (`.vs-chip__chevron`)

```css
.vs-chip__chevron {
  display: inline-flex;
  align-items: center;
  flex-shrink: 0;
  margin-right: -2px;            /* optical balance against right padding (gap to label = chip's 4px flex gap) */
  color: currentColor;
  transition: transform var(--vs-duration-base) var(--vs-ease-standard);
}

/* Open menu: chevron flips up */
.vs-chip[aria-expanded="true"] .vs-chip__chevron {
  transform: rotate(180deg);
}
```

Markup — no value applied:

```html
<button class="vs-chip vs-chip--rect"
        aria-haspopup="menu"
        aria-expanded="false">
  <span class="vs-chip__label" data-label="Any Type">Any Type</span>
  <svg class="vs-chip__chevron" aria-hidden="true" width="16" height="16" viewBox="0 0 20 20">
    <path d="M5 7.5L10 12.5L15 7.5" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
  </svg>
</button>
```

Markup — value applied:

```html
<button class="vs-chip vs-chip--rect vs-chip--teal"
        aria-pressed="true"
        aria-haspopup="menu"
        aria-expanded="false">
  <span class="vs-chip__label" data-label="$132 – $532">$132 – $532</span>
  <svg class="vs-chip__chevron" aria-hidden="true" width="16" height="16" viewBox="0 0 20 20">
    <path d="M5 7.5L10 12.5L15 7.5" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
  </svg>
</button>
```

### 9.5 Clear action

```css
.vs-filter-row__clear {
  margin-left: auto;
  padding: 0 var(--vs-space-xs);
  background: none;
  border: none;
  color: var(--vs-color-secondary);          /* #CE3197 */
  font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w-bold);
  letter-spacing: var(--t-minor-ls-bold);
  font-family: inherit;
  cursor: pointer;
  text-decoration: none;
  transition:
    color var(--vs-duration-base) var(--vs-ease-standard),
    text-decoration-color var(--vs-duration-base) var(--vs-ease-standard);
}
.vs-filter-row__clear:hover,
.vs-filter-row__clear:focus-visible {
  color: var(--vs-color-secondary-dark);     /* #8F1564 */
  text-decoration: underline;
  text-underline-offset: 3px;
}
```

```html
<button class="vs-filter-row__clear" type="button">Clear</button>
```

### 9.6 Sticky filter row

```css
.vs-filter-row--sticky {
  position: sticky;
  top: 0;
  z-index: 10;
  background: var(--vs-color-surface);
  border-bottom: 1px solid var(--vs-color-outline);
  padding-left: var(--vs-space-md);
  padding-right: var(--vs-space-md);
}
```

### 9.7 Pattern 1: Action row (icon-led) — full markup

Used on category landing / event-list pages where each filter chip jumps to one dimension's picker.

```html
<div class="vs-filter-row" role="group" aria-label="Filter results">
  <button class="vs-chip vs-chip--icon-only" aria-label="Show all filters" aria-haspopup="dialog" aria-expanded="false">
    <svg aria-hidden="true" width="20" height="20" viewBox="0 0 20 20"><path d="…" fill="currentColor"/></svg>
  </button>

  <button class="vs-chip" aria-haspopup="dialog" aria-expanded="false">
    <svg class="vs-chip__icon-leading" aria-hidden="true" width="20" height="20" viewBox="0 0 20 20"><path d="…" fill="currentColor"/></svg>
    <span class="vs-chip__label" data-label="Any Date">Any Date</span>
  </button>

  <button class="vs-chip" aria-haspopup="dialog" aria-expanded="false">
    <svg class="vs-chip__icon-leading" aria-hidden="true" width="20" height="20" viewBox="0 0 20 20"><path d="…" fill="currentColor"/></svg>
    <span class="vs-chip__label" data-label="Home / Away">Home / Away</span>
  </button>

  <button class="vs-chip" aria-haspopup="dialog" aria-expanded="false">
    <svg class="vs-chip__icon-leading" aria-hidden="true" width="20" height="20" viewBox="0 0 20 20"><path d="…" fill="currentColor"/></svg>
    <span class="vs-chip__label" data-label="Tickets under $100">Tickets under $100</span>
  </button>

  <button class="vs-chip" aria-haspopup="dialog" aria-expanded="false">
    <svg class="vs-chip__icon-leading" aria-hidden="true" width="20" height="20" viewBox="0 0 20 20"><path d="…" fill="currentColor"/></svg>
    <span class="vs-chip__label" data-label="Deals Available">Deals Available</span>
  </button>
</div>
```

### 9.8 Pattern 2: Dropdown row (menu triggers) — full markup

Used on listing / map / detail pages where each chip opens a popover menu of values for one dimension.

```html
<div class="vs-filter-row" role="group" aria-label="Filter listings">
  <button class="vs-chip vs-chip--icon-only" aria-label="Show all filters" aria-haspopup="dialog" aria-expanded="false">
    <svg aria-hidden="true" width="20" height="20" viewBox="0 0 20 20"><path d="…" fill="currentColor"/></svg>
  </button>

  <!-- Applied value: Teal variant + aria-pressed -->
  <button class="vs-chip vs-chip--rect vs-chip--teal" aria-pressed="true" aria-haspopup="menu" aria-expanded="false">
    <span class="vs-chip__label" data-label="$132 – $532">$132 – $532</span>
    <svg class="vs-chip__chevron" aria-hidden="true" width="16" height="16" viewBox="0 0 20 20"><path d="M5 7.5L10 12.5L15 7.5" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>
  </button>

  <button class="vs-chip vs-chip--rect" aria-haspopup="menu" aria-expanded="false">
    <span class="vs-chip__label" data-label="2 Tickets">2 Tickets</span>
    <svg class="vs-chip__chevron" aria-hidden="true" width="16" height="16" viewBox="0 0 20 20"><path d="M5 7.5L10 12.5L15 7.5" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>
  </button>

  <button class="vs-chip vs-chip--rect" aria-haspopup="menu" aria-expanded="false">
    <span class="vs-chip__label" data-label="Any Type">Any Type</span>
    <svg class="vs-chip__chevron" aria-hidden="true" width="16" height="16" viewBox="0 0 20 20"><path d="M5 7.5L10 12.5L15 7.5" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>
  </button>

  <button class="vs-filter-row__clear" type="button">Clear</button>
</div>
```

## 10. Accessibility

- The row container is `role="group"` with an `aria-label` describing what's being filtered ("Filter results", "Filter listings").
- Every chip is a `<button>`. Action chips and the toggle use `aria-haspopup="dialog"`; dropdown chips use `aria-haspopup="menu"`.
- `aria-expanded` reflects whether the chip's overlay is currently open.
- `aria-pressed` reflects whether the chip's filter has a value applied. Both can be true simultaneously (open menu showing a chip whose value is already applied).
- The Clear button has visible text "Clear" — no `aria-label` needed.
- When focus is inside an open menu/dialog and the user dismisses it (Escape, click-outside), focus returns to the chip that opened it.
- Horizontal scroll regions must be reachable by keyboard: tab order follows DOM order; left/right arrow keys do **not** scroll (browser default for horizontal-scroll containers requires explicit `tabindex` + key handlers, which would conflict with chip focus). Sliders / scroll snap are out of scope.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (dimension labels, applied values, dimension icons from the registry), which blocks a given row composes (§4), and pattern selection (action vs dropdown row, §1).
> **You may NOT change:** class names, DOM structure, token bindings, the teal-600 leading-icon override, Clear's color/copy/visibility rule, gaps/padding, or the never-wrap rule — unless the task input directly specifies the change.
> **Icons:** registry SVGs from `assets/icons/` only, inlined as-is (harness byte-matched) — never hand-authored, truncated, or recolored glyphs. The dropdown chevron is the documented inline-path exception (§4.3).
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Superseded values (footnote — never build from this section)

| Dropped value | Where it sat | Date dropped | Reason |
|---|---|---|---|
| `.vs-chip__icon { margin-left: 2px; }` | Part A Reference CSS, close-icon rule | 2026-07-06 | Contradicted the Anatomy's 4px label↔close gap (flex gap 4px + 2px margin = 6px) and the shipped contact sheet, which has no extra margin ("gap to label comes from the chip's 4px flex gap"). Sheet value kept. |
| `--vs-space-md` cited as 16px · `--vs-space-lg` cited as 24px | Part B sizing table + token map (mobile container padding / end padding) | 2026-07-06 | Token misattribution — `spacing-tokens.md`: md = 12, lg = 16, xl = 24. The px design values (16px start · 24px end) are unchanged; attributions corrected to `--vs-space-lg` / `--vs-space-xl`. |
| `.vs-chip--rect` radius = `--vs-radius-sm` (8px) | Part A §1 mental model · §2 anatomy · §3.1 · §4 modifier line · §9.5 CSS · Part B §4.3 (dropdown chip) | 2026-07-07 | Vince ruling July 7 2026 — web rect chips are **4px** (`--vs-radius-xs`), matching the 4px button/input shape family. |
| "Pill (default)" shape lean — pill favored for standalone strips; "When unsure: default to Pill"; Don't-row "Use Rect for filter chips above a list of results" | Part A §1 · §4.3 | 2026-07-07 | Vince ruling July 7 2026 — **Rounded Rectangle is the favored chip shape**; Pill is secondary, kept for tag-punctuation, branded moments, and pill-toggle-anchored rows (the Filter Row icon-only toggle stays pill — Vince-confirmed, unchanged). |

## Changelog

| Version | Date | Changes |
|---|---|---|
| Rect 4px · Rect favored | July 7 2026 | `.vs-chip--rect` radius `--vs-radius-sm` (8px) → `--vs-radius-xs` (4px); shape guidance flipped — Rect is the favored/default chip shape, Pill secondary for iconic pill roles (Vince, July 7 2026). Filter Row after the change: dropdown chips inherit the 4px rect; action chips + icon-only toggle stay pill per Part B (toggle Vince-confirmed, untouched). |
| Light-only ruling | July 7 2026 | Dark-mode content removed — web is light-only (Vince, July 7 2026). |
| Phase-2 restructure | July 6 2026 | Poured both PARTs into the Phase-2 component template — hierarchy/layout only, zero value changes. §7 Dynamic data slots + §8 Copy & voice derived from existing content. Stale "Teal-700" labels corrected to **teal-600** (`#086E88` = `--vs-teal-600`; no teal-700 exists — hex/binding unchanged). Pre-merge filenames replaced with Part language. Two stale values moved to Superseded (see table above). |
| 1.0 | May 2026 | Consolidated from the former Chips v1.2 + Filter Row v1.1 specs (Option A merge). |

---

*Promotion path: 01 Working → 02 Updated (after Vince review) → 03 Final*
