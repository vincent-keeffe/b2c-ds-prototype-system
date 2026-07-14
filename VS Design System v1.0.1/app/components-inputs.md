# App Inputs — Text Input · Checkbox · Radio / Selector · Switch · Slider / Range

**Platform:** APP · **Category:** Components (form-input primitives) · React Native (iOS + Android)
**Status:** SOLIDIFIED — v1.0 (May–July 2026; PARTs A–E complete, incl. the Price range lockup and the Selector composed content, July 6 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Inputs tab → Text Input + Helper Text · Checkbox (PART B) · Radio (PART C) · Switch (PART D) · Slider / Range (PART E)
**Composes:** status icons from the registry (`icons.md`) — `iconCheckCircle` · `iconErrorCircle` · `iconWarningCircle` · `iconInfoCircle` (helper rows) plus field-slot and payment glyphs (`iconCardVisa` · `iconCardAmex`); the Selector's optional top chip composes the Tag/Chip primitive (`components-tags-chips.md`)
**Composed by:** Checkout (`components-checkout-card.md` — outlined inputs + Selectors), Production Page Filters Panel (`components-filters-panel.md` — Slider + Price range lockup), profile/settings forms — any form on the app platform

> The app form-input primitive family: everything a user types, checks, selects, toggles, or slides on the app platform. It is NOT the app Search Bar (`components-search-bar.md` — the pill-shaped search entry is its own primitive) and NOT chip-based filtering (`components-tags-chips.md`).

> Web counterpart: `web/inputs.md` (web package) — consolidated `# PART A` Text Field, `# PART C` Checkbox, `# PART D` Radio, `# PART E` Switch. The app spec re-uses the same anatomy where possible and documents app-specific deltas — Material-3 floating label animation, mobile chrome heights (64 / 56), 26 × 26 icon glyphs, persistent error + success states that survive blur, no hover state (press / release only).

This file is multi-part. Each `# PART` covers one primitive. Cross-references say "PART B below" / "PART C in this file" — never a standalone filename.

**Part map**

| Part | Primitive(s) |
|---|---|
| **A** | Text Input (Filled · Outlined-Notched) + Helper Text (incl. multi-rule validation) |
| **B** | Checkbox (+ the canonical state-layer halo recipe) |
| **C** | Radio + Selector (bordered selectable card, composed content) |
| **D** | Switch |
| **E** | Slider / Range (+ Price range lockup `.vs-price-slider`) |

---

## Reuse first (all PARTs)

| Need | Where it lives |
|---|---|
| Semantic color (theme-resolved) | `tokens/color-tokens.md` — `--vs-color-on-surface` (ink), `--vs-color-error` / `--vs-color-success` (state-color), `--vs-color-disabled-container` / `--vs-color-disabled-border` / `--vs-color-disabled-content` (disabled tokens). Theme-flips via `[data-theme="dark"]`. |
| Raw ramp tokens used directly | `--vs-gray-200/300/400/500` (label colors per state), `--vs-cobalt-300/600` (focused label — Cobalt 600 light, Cobalt 300 dark). These bypass semantic aliases because the source ties specific gray + cobalt steps to label states. **Dark flip (source-faithful):** the outlined resting border + at-rest label use `--vs-gray-500` (#474B5E) on light but **`--vs-gray-200` (#D3D3DC) on dark** (the #474B5E is invisible on the dark canvas); outlined focused border → `--vs-cobalt-300` on dark. |
| Translucent ramp | `--vs-dark-10` (Filled fill light), `--vs-white-10` (Filled fill dark). |
| Radius | `tokens/shape-tokens.md` — **app inputs bind to `--vs-radius-xs` (4 px)**, not `--vs-radius-sm` (8 px, web). See "Radius — app vs. web" below. |
| Spacing | `--vs-space-xs` (4), `--vs-space-sm` (8), `--vs-space-md` (12), `--vs-space-lg` (16). Field uses `--vs-space-lg` for L/R padding and `--vs-space-md` for icon-↔-center gap. |
| Type | `tokens/typography.md` + `vs-type-tokens.css` — `--t-body` (input value + at-rest label, 16/22), `--t-detail` (lifted label, 12/16), `--t-minor` (helper text, 14/20). |
| Motion | `tokens/motion-tokens.md` — `--vs-duration-fast` (100 ms, color flips), `--vs-duration-base` (200 ms, label float + fill in/out), `--vs-ease-standard` (cubic-bezier(0.2, 0, 0, 1)). |
| Icons | `shared/icons.md` (canonical all-circle status family) — `iconCheckCircle` (success / multi-rule pass), `iconErrorCircle` (multi-rule fail / circle-X), `iconWarningCircle` (warning / circle-!), `iconInfoCircle` (info). Helper-row glyphs render 24 × 24; the field's leading/trailing slots use 26 × 26 glyphs. |

**Never hardcode** hex, px radii, font sizes, or shadows. The only locked numeric values are component-specific geometry — they're commented `/* component-locked */`.

### Radius — app vs. web

App inputs use `--vs-radius-xs` (4 px). Web inputs use `--vs-radius-sm` (8 px). This is intentional — app source measured at rx=4 across every filled and outlined variant. Both reference the pure radius **size scale** directly (`--vs-radius-{none|2xs|xs|sm|md|lg|xl|full}` = 0/2/4/8/12/16/24/9999); there is **no app-specific input radius alias**:

- App spec: `border-radius: var(--vs-radius-xs);` for field containers.
- Web spec: `border-radius: var(--vs-radius-sm);` for field containers.

If a future change merges them, update both bundles in lockstep; never introduce a `--vs-radius-input-app` alias.

### Focus color — rebrand applied

Source SVG renders the focused underline / outline in `#312784` (Indigo 500). Per the April 2026 Indigo → Cobalt rebrand, this re-maps to `--vs-color-primary` (Cobalt 450 light / Cobalt 400 dark). Indigo stays reserved for trust / guarantee / rewards contexts only.

---

# PART A — TEXT INPUT + HELPER TEXT

## A1. Purpose & where used

The primary free-text entry primitive for the app. Two first-class container styles, picked by context: **Filled** is the default — login, checkout, search-with-suggestions, profile edit; **Outlined-Notched** serves form contexts where surrounding density needs the field to recede (settings, secondary panels). Helper Text is part of this primitive: hidden-at-rest guidance and validation rows that animate in when the field is engaged. For "search events / search anything" chrome, the canonical app Search Bar (`components-search-bar.md`) is its own primitive — the Search composition in §A9 covers in-form search-style fields only.

## A2. Anatomy

```
Filled
┌──────────────────────────────────────────────┐
│   [lead]   Label                  [trail]    │   ← Empty: label centered at body size, no fill, no caret
│                                              │
└──────────────────────────────────────────────┘   ← Bottom stroke (1 px gray / 2 px Cobalt / 2 px red / 2 px green)
   ↳ helper-text rows stack below (hidden until focused / error)

Filled — focused or has-value
┌──────────────────────────────────────────────┐
│   [lead]   Label (lifted, detail size)       │   ← Translucent fill (--vs-dark-10 light / --vs-white-10 dark)
│            Input value (body size)           │   ← Input baseline at the bottom
└══════════════════════════════════════════════┘   ← Stroke at 2 px focused-color

Outlined-Notched — empty
┌──────────────────────────────────────────────┐
│   [lead]   Label                  [trail]    │   ← Empty: label centered, body size
│                                              │
└──────────────────────────────────────────────┘   ← 1 px gray border on all four corners (radius 4)

Outlined-Notched — focused or has-value
┌────── Label ─────────────────────────────────┐   ← Top stroke NOTCHES around the floating label
│   [lead]   Input value            [trail]    │   ← Input value centered vertically
└──────────────────────────────────────────────┘   ← 2 px focused-color border
```

### Internal grid

Both styles share the same internal flexbox row. The field is `display: flex; padding: 0 16px; gap: 12px`. From left to right:

1. **Leading slot** (optional) — `flex: 0 0 26px`, icon glyph `26 × 26` (matches source's measured magnifying-glass icon bounds). Vertically centered. Color inherits from `--vs-gray-500` at rest; flips to error/success per state.
2. **Center column** — `flex: 1 1 auto; min-width: 0; position: relative` — anchors the absolute-positioned label. Filled center uses `justify-content: flex-end; padding-bottom: 8px` so the input value sits at the bottom of the field, leaving the top half for the lifted label. Outlined center uses `justify-content: center` so the input value sits vertically centered (the label notches the top BORDER outside the field).
3. **Trailing slot** (optional) — `flex: 0 0 26px`, glyph `26 × 26`. Tappable when interactive (clear button, password reveal toggle, etc.). For pure indicator icons (error exclamation, success check), use a `<div>` not `<button>`.

### Slot content

- **Leading icon.** Optional. Common: `iconSearch`, `iconLock` (password), `iconMail` (FA *envelope* vocabulary — **unregistered**, registration required before use per `icons.md` §2.4). Glyph `26 × 26` `currentColor`.
- **Label.** Required. Title Case for nouns ("Email Address"), sentence-case for prompts ("Enter your address"). Floats above the input value when focused/filled; otherwise sits centered where the input value would be.
- **Input value / placeholder.** Native `placeholder` attribute is HIDDEN (`color: transparent`) — the floating label fills that role. If you need an inline format hint ("(555) 555-5555"), put it in a helper row below the field.
- **Trailing icon.** Common: `iconCloseCircle` (clear when populated), `iconErrorCircle` (error indicator), `iconEye` (password reveal). Glyph `26 × 26` `currentColor`. Hit area meets WCAG 2.1 AA touch (≥ 44 × 44) — the 26 × 26 glyph sits inside the field's 64-tall row giving an effective ~56-tall hit zone vertically.

### Helper stack

`.vs-input__helpers` wraps one or more `.vs-input__helper` rows below the field. **Alignment — aligns with the input value column.** `.vs-input__helpers` has `padding: 0 16px` matching the field's internal padding. For single-row validation helpers (like email format), use **text only** (no leading icon) so the text starts at the same x-coordinate as the input value — visually quiet and aligned. Helper-row icons are reserved for **multi-rule** helpers (e.g., password complexity checklist) where each rule needs its own status indicator.

**Multiple helpers stack:** a field can show several rows simultaneously (e.g., password complexity → "8+ chars ✓", "1 uppercase ✓", "1 number ✗"). Stack gap `--vs-space-xs` (4).

#### Helper severity icons (for multi-row helpers)

When a field has multiple validation rules — each row being independent (e.g., password complexity: "8+ chars", "1 number", "1 uppercase") — use leading status icons:

| Severity | Icon | Ink token | Use |
|---|---|---|---|
| **Error** | `iconErrorCircle` (circle-X, red) | `--vs-color-error` | Validation failure |
| **Success** | `iconCheckCircle` (green) | `--vs-color-success` | Validation passed |
| **Warning** | `iconWarningCircle` (circle-!, yellow) | `--vs-color-warning` | Confirmable but unusual input |
| **Info** | `iconInfoCircle` (or no glyph) | `--vs-color-on-surface-2` | Helper / hint / format guidance |

Helper-text icons are **24 × 24** (matches the helper SVGs in source — distinct from the 26 × 26 trailing icons inside the field).

## A3. Dimensions & tokens

Token bindings (type · spacing · motion · radius · color ramps) live in the file-top "Reuse first" table. Component-locked geometry:

| Property | Value | Note |
|---|---|---|
| Filled field height | **64 px** /* component-locked */ | source filled rects at y=64 |
| Outlined field height | **56 px** /* component-locked */ | source outlined rects at y=56 |
| Leading/trailing glyphs | 26 × 26 | field slots |
| Helper-row glyphs | 24 × 24 | helper stack |

> **Height note:** these heights come from the source SVG directly (filled rects at y=64, outlined rects at y=56). Do not introduce other heights — there's no size ladder for inputs in the app system.

### Spacing — locked values

| Where | Value | Source |
|---|---|---|
| Field padding (L + R) | `var(--vs-space-lg)` (16 px) | source rect insets |
| Field gap (icon ↔ center ↔ icon) | `var(--vs-space-md)` (12 px) | between flex children |
| Filled bottom padding (`.vs-input__center`) | 8 px | component-locked — pushes input value off the bottom stroke |
| Filled label inset on lift | `top: 6 px` (within center) | component-locked |
| Outlined label notch position | `top: -10 px` (above center; sits on the 1 px border at y=0 of field) | component-locked |
| Outlined label notch padding | `0 var(--vs-space-xs)` (4 px) | breathing room for the border-cover |
| Outlined label notch margin-left | `-4 px` | offsets the padding so text aligns with input-value column |
| Helper stack padding (L + R) | `var(--vs-space-lg)` (16 px) | aligns helper text with the input value column |
| Helper row gap | `var(--vs-space-xs)` (4 px) | between stacked helper rows |
| Helper icon ↔ text gap (multi-row) | `var(--vs-space-sm)` (8 px) | within a single helper row |

### Scoped variable — notch background

`--vs-input-notch-bg` (declared on `.vs-input`, defaults to `var(--vs-color-surface-dim)`) — the Outlined label-notch background. A **CONSUMER overrides it to match the parent surface** (e.g. `surface-bright` inside a card). Never minted as a global token.

### Dark theme overrides

Apply via `[data-theme="dark"]` on a parent element. Affected tokens:

| Property | Light | Dark |
|---|---|---|
| Default label color | `--vs-gray-500` (#474B5E) | `--vs-gray-200` (#D3D3DC) |
| Focused label color | `--vs-cobalt-600` (#003B90) | `--vs-cobalt-300` (#75AAF6) — lighter for contrast |
| Disabled label color | `--vs-gray-400` (#717488) | `--vs-gray-300` (#A0A2B3) |
| Filled fill (focused/has-value) | `--vs-dark-10` (rgba(4,9,44,0.10)) | `--vs-white-10` (rgba(255,255,255,0.10)) |
| Disabled container fill | `--vs-color-disabled-container` (#EFEFF6) | rgba(255,255,255,0.10) |
| Disabled border | `--vs-color-disabled-border` (#D3D3DC) | rgba(255,255,255,0.20) |

Error red and Success green stay the same hex in both themes (the colors are already calibrated to read in both). Only ink + chrome neutrals invert.

> **Dark-inversion gotcha (recurring, applies file-wide):** fixed-ramp tokens (`--vs-gray-*`, `--vs-cobalt-*`) do NOT theme-flip on their own — every fixed-ramp binding needs an explicit `[data-theme="dark"]` override (e.g. the #474B5E → #D3D3DC label/border flip above). Semantic `--vs-color-*` tokens flip at the token layer.

## A4. Variants & modifiers

The source matrix shows two container styles. Both are first-class — pick by context:

| Style | Container | Label position | Height | Use |
|---|---|---|---|---|
| **Filled** | translucent ink fill, top corners rounded, flat bottom for underline indicator | floats inside the field, top-left | **64 px** | Default. Login, checkout, search-with-suggestions, profile edit. |
| **Outlined-Notched** | 2 px stroke border, all corners rounded, label notches the top stroke | floats inside the notched top edge | **56 px** | Form contexts where surrounding density needs the field to recede (settings, secondary panels). |

### Modifier classes

| Class | What it does |
|---|---|
| `vs-input--filled` / `vs-input--outlined` | container style (exactly one, required) |
| `vs-input--has-value` | lifted label — toggled by JS from `value.length > 0` |
| `vs-input--focused` | static-demo stand-in for `:focus-within` |
| `vs-input--error` / `vs-input--success` | validation chrome — persist through blur, mutually exclusive |
| `vs-input--disabled` | disabled chrome (pair with `disabled` on the `<input>`) |

### Compositions (applications, not new variants)

Three documented compositions apply the primitive with specific validation, slots, and helper content — full markup + JS contracts in §A9:

| Composition | Validation | Pick when |
|---|---|---|
| **Filled Email** | single-rule, on-blur, persistent success/error | one pass/fail rule; validate after the user finishes |
| **Filled Password** | multi-rule, live on `input`, reveal toggle | independent rules the user actively satisfies while typing |
| **Search (Filled or Outlined)** | none — type-ahead helper + clear button | in-form search-style entry (full search chrome → `components-search-bar.md`) |

## A5. States

The label behaves like a Material-3 floating label. **In the empty / at-rest state** the label sits centered vertically in the field at body size (16 px) — visually it stands in for the input value. **When the field is focused OR contains a value** the label transitions to a smaller floating position at the top of the field, shrinks to detail size (12 px), and the container fill animates in (Filled only).

The full state set is six: **Default-empty · Default-has-value (blurred) · Focused (or focus-within) · Error · Success · Disabled**. Error and Success states **persist through blur** until the user starts editing again. They can combine with focused — in that case the error/success color still wins over Cobalt for the label and stroke.

### Full state matrix — Filled

| State | Container fill | Bottom stroke | Label position | Label color (light) | Caret | Helper row visibility |
|---|---|---|---|---|---|---|
| **Default · empty** | transparent | 1 px `--vs-gray-500` | centered, body size 16 | `--vs-gray-500` (#474B5E) | — | hidden |
| **Default · has value (blurred)** | `--vs-dark-10` | 1 px `--vs-gray-500` | lifted, detail size 12 | `--vs-gray-500` | — | hidden |
| **Focused · empty** | `--vs-dark-10` | 2 px `--vs-cobalt-600` | lifted, detail size 12 | `--vs-cobalt-600` (#003B90) | Cobalt | shown |
| **Focused · has value (typing)** | `--vs-dark-10` | 2 px `--vs-cobalt-600` | lifted, detail size 12 | `--vs-cobalt-600` | Cobalt | shown |
| **Error · has value · blurred** | `--vs-dark-10` | 2 px `--vs-color-error` | lifted, detail size 12 | `--vs-color-error` (#DC1818) | Red | shown (red helper row) |
| **Error · has value · focused** | `--vs-dark-10` | 2 px `--vs-color-error` (wins over Cobalt) | lifted, detail size 12 | `--vs-color-error` (wins) | Red | shown |
| **Success · has value · blurred** | `--vs-dark-10` | 2 px `--vs-color-success` | lifted, detail size 12 | `--vs-color-success` (#19AA61) | Green | **hidden** (no helper for success) |
| **Success · has value · focused** | `--vs-dark-10` | 2 px `--vs-color-success` (wins over Cobalt) | lifted, detail size 12 | `--vs-color-success` (wins) | Green | hidden |
| **Disabled · empty** | `--vs-color-disabled-container` | 1 px `--vs-color-disabled-border` | centered, body size 16 | `--vs-gray-400` | — | hidden |
| **Disabled · has value** | `--vs-color-disabled-container` | 1 px `--vs-color-disabled-border` | lifted, detail size 12 | `--vs-gray-400` | — | hidden |

### Full state matrix — Outlined-Notched

| State | Border | Label position | Label color (light) | Caret | Helper row visibility |
|---|---|---|---|---|---|
| **Default · empty** | 1 px `--vs-gray-500` | centered (inside field), body size 16 | `--vs-gray-500` | — | hidden |
| **Default · has value (blurred)** | 1 px `--vs-gray-500` (notched) | lifted (notches top border), detail size 12 | `--vs-gray-500` | — | hidden |
| **Focused · empty** | 2 px `--vs-cobalt-600` | lifted (notches top), detail size 12 | `--vs-cobalt-600` | Cobalt | shown |
| **Focused · has value (typing)** | 2 px `--vs-cobalt-600` | lifted, detail size 12 | `--vs-cobalt-600` | Cobalt | shown |
| **Error · blurred** | 2 px `--vs-color-error` | lifted, detail size 12 | `--vs-color-error` | Red | shown |
| **Error · focused** | 2 px `--vs-color-error` (wins over Cobalt) | lifted, detail size 12 | `--vs-color-error` (wins) | Red | shown |
| **Success · blurred** | 2 px `--vs-color-success` | lifted, detail size 12 | `--vs-color-success` | Green | hidden |
| **Success · focused** | 2 px `--vs-color-success` (wins over Cobalt) | lifted, detail size 12 | `--vs-color-success` (wins) | Green | hidden |
| **Disabled** | 1 px `--vs-color-disabled-border` | depends on value | `--vs-gray-400` | — | hidden |

### State priority

When multiple state classes are applied simultaneously, the resolution order (highest priority last) is:

1. Default (no modifier classes)
2. `.vs-input--has-value` — applies the lifted label
3. `.vs-input--focused` / `:focus-within` — applies Cobalt to label, stroke, caret
4. `.vs-input--error` — applies error red (wins over Cobalt)
5. `.vs-input--success` — applies success green (wins over Cobalt, treated as terminal positive state)

Error and Success are mutually exclusive. The validation JS removes one when applying the other.

### Why the Filled empty state has no container fill

Source matches this — the filled chrome is an active-state visual, not a resting one. Empty Filled fields appear as just the label + bottom stroke, then bloom into the full filled treatment when the user engages. Cuts visual noise in long forms.

### Caret behavior

The OS-rendered caret matches the field's interactive accent:
- **Focused** (no error/success): `caret-color: var(--vs-cobalt-600)`
- **Error**: `caret-color: var(--vs-color-error)`
- **Success**: `caret-color: var(--vs-color-success)`

On React Native: bind `selectionColor` (Android) / `cursorColor` to the same token.

### No hover state

Mobile uses tap / release. There's no hover. The web preview in the contact sheet maps `:focus-within` to "Focused".

### Helper Text — visibility

**Hidden until the field is engaged.** Helper text is `opacity: 0; max-height: 0` at rest and animates in when the field is focused or in error. It stays hidden in the success state and when the field has a value but is blurred (so calm fields stay calm).

| Wrapper state | Helper visible? |
|---|---|
| Default empty | hidden |
| Default has-value (blurred) | hidden |
| Focused (empty or with value) | shown |
| Error (focused or blurred) | shown |
| Success (focused or blurred) | hidden (explicit) |
| Disabled | hidden |

CSS driver: standalone `.vs-input__helpers` is visible by default (for the severity reference demo); nested-in-`.vs-input` `.vs-input__helpers` is hidden by default and animates open per the rules above.

### Delayed error validation — fire on blur, not on every keystroke

Best practice (Material 3 + WCAG 3.3.1):

| Trigger | Behavior |
|---|---|
| **`focus` event** | Show neutral guidance helper (e.g., "We'll only use this to send order confirmations"). |
| **`input` event** | Never fires new errors. If the field is currently in `--error` or `--success`, **clear both** — the user is editing, return to neutral focused state. |
| **`blur` event** | Validate. Pass → `.vs-input--success` (green chrome, hide helper). Fail → `.vs-input--error` (red chrome, red helper row with message). Empty → clear both. |
| **`focus` while errored** | Keep error showing. First `input` event clears it. |

This pattern gives users space to type without being interrupted, while still catching invalid input before form submission. Both error and success states **persist on blur** — they don't auto-clear when focus leaves. Only an `input` event (user editing) clears them.

### Multi-rule validation — pattern summary

For fields with N independent rules (e.g. password complexity), render N helper rows each with `data-rule="<id>"` and a `.vs-input__helper-icon` slot. Each rule binds to a predicate `(value) => boolean`. As the user types:

- Each row's class flips between `--error` (predicate fails) and `--success` (predicate passes), and its icon swaps between `iconErrorCircle` (circle-X, red) and `iconCheckCircle` (green).
- The wrapper sets `.vs-input--error` while **any** rule fails, `.vs-input--success` when **all** rules pass.

Full markup + JS contract: see **Filled Password** in §A9.

### Animation & transitions

Every state change animates. The choreography:

| Property | Duration | Easing | Triggered by |
|---|---|---|---|
| Label `top` (centered ↔ lifted) | `--vs-duration-base` (200 ms) | `--vs-ease-standard` | `.vs-input--focused`, `.vs-input--has-value`, `:focus-within` |
| Label `transform: translateY()` | `--vs-duration-base` | `--vs-ease-standard` | same as above |
| Label `font-size` (16 ↔ 12) | `--vs-duration-base` | `--vs-ease-standard` | same as above |
| Label `line-height` (22 ↔ 16) | `--vs-duration-base` | `--vs-ease-standard` | same as above |
| Label `padding` (notch padding-on for Outlined) | `--vs-duration-base` | `--vs-ease-standard` | Outlined lifted state |
| Label `background-color` (notch bg-on for Outlined) | `--vs-duration-base` | `--vs-ease-standard` | Outlined lifted state |
| Label `color` (gray ↔ Cobalt ↔ red ↔ green) | `--vs-duration-fast` (100 ms) | `--vs-ease-standard` | state class change |
| Field `background-color` (Filled fill in/out) | `--vs-duration-base` (200 ms) | `--vs-ease-standard` | `.vs-input--has-value`, `:focus-within` |
| Field `border-color` (Outlined) | `--vs-duration-fast` | default | `.vs-input--focused`, `.vs-input--error`, `.vs-input--success` |
| Field `border-width` (Outlined 1 px → 2 px) | none (instant) | — | Outlined focus/error/success |
| Stroke `background-color` (Filled bottom) | `--vs-duration-fast` | default | state class change |
| Stroke `height` (1 px → 2 px) | `--vs-duration-fast` | default | focused / error / success |
| Helper stack `opacity` (0 ↔ 1) | `--vs-duration-fast` | `--vs-ease-standard` | focus / error |
| Helper stack `max-height` (0 ↔ 96 px) | `--vs-duration-base` | `--vs-ease-standard` | focus / error |
| Helper stack `margin-top` (0 ↔ 4 px) | `--vs-duration-base` | `--vs-ease-standard` | focus / error |

#### Why two durations

- **200 ms (medium)** for layout-shifting properties — label moving + resizing, fill appearing, helper opening. These changes affect surrounding content positions, so the user benefits from seeing the motion settle.
- **100 ms (short)** for color-only properties — stroke color, label color, border color. Faster feedback so focus / error feel snappy rather than laggy.

#### Reduced-motion

Inputs are not safety-critical — animations can be disabled without compromising clarity. Apply `@media (prefers-reduced-motion: reduce) { .vs-input * { transition-duration: 0.01ms !important; } }` at the consumer level if needed. (Full reference block in §A10.)

#### React Native parity

In RN, use `Animated.timing` or `react-native-reanimated` to drive the same property changes. Map:
- `--vs-duration-base` → `200` (ms)
- `--vs-duration-fast` → `100`
- `--vs-ease-standard` → `Easing.bezier(0.2, 0, 0, 1)`

Use `useFocused()` + `value.length > 0` as the state inputs. The visual target values from the State Matrix above translate directly.

## A6. Rules — do / don't

- **No size ladder.** Only the two heights exist — Filled 64, Outlined 56. Never introduce others.
- **Placeholder is hidden** (`color: transparent`) — the floating label fills that role. Inline format hints ("(555) 555-5555") go in a helper row, never the placeholder.
- **Single-row helpers are text only** — no leading icon, so the text aligns with the input value column. Helper-row icons are reserved for multi-rule helpers.
- **Success is silent** — no helper text is shown in the success state.
- **Error / Success persist through blur**; only an `input` event (user editing) clears them. Validation fires on `blur`, never on keystroke — except the multi-rule (password-complexity) pattern, which is deliberately live.
- **Trailing pure indicators** (error/success status glyphs) are a `<div>`, not `<button>` — only interactive trailing slots (clear, reveal) are buttons.
- **Cascade order in the Reference CSS is meaningful** — keep the rules in sequence so error/success specificity wins over the gray-override rule.
- **When NOT to use:** full search chrome → the app Search Bar (`components-search-bar.md`); one-of-N choice → Radio/Selector (PART C below); binary opt-in → Checkbox (PART B below); on/off setting → Switch (PART D below).
- Platform boundary: this spec is app-only; the web equivalent is `inputs.md` PART A (web package).

## A7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Label | field name / prompt | product copy (case rule §A8) | not specified in source — see findings log | required |
| Input value | user-typed text | user input, validated per §A4 composition | native single-line `<input>` behavior; no clamp specified | empty = label centered at body size |
| Helper row(s) | guidance / validation message | composition JS contract (§A9 `GUIDANCE` / `INVALID` strings) | stack animates to `max-height: 96px` (fits 2–3 rows) | hidden at rest |
| Leading icon | registry glyph (26 × 26) | `icons.md` — decorative, `aria-hidden` | — | omit slot entirely |
| Trailing slot | clear / reveal button, or status glyph | state-driven (§A9 contracts) | — | `--status:empty` collapses (`display: none`) |

No performer imagery in this component.

## A8. Copy & voice

- **Label:** Title Case for nouns ("Email Address"), sentence-case for prompts ("Enter your address") — per §A2 Slot content.
- **Guidance helper:** reassuring, In-the-Know — states why the data is needed ("We'll only use this to send order confirmations"). Never legalese.
- **Error message:** relatable, never blames the user ("That doesn't look like a valid email") — plain, conversational, no alarm.
- **Success:** silent — the green chrome is the message; no text.
- Generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know) — form copy stays plain, direct, and trustworthy.

## A9. Reference markup & CSS

### Base markup (Filled, with guidance helper)

```html
<div class="vs-input vs-input--filled" data-validate-email>
  <div class="vs-input__field">
    <div class="vs-input__center">
      <span class="vs-input__label" id="email-label">Email Address</span>
      <input class="vs-input__value" type="email"
             aria-labelledby="email-label"
             aria-describedby="email-helper"
             aria-invalid="false">  <!-- JS toggles to "true" on error -->
    </div>
    <div class="vs-input__trailing vs-input__trailing--status" aria-hidden="true"></div>
    <div class="vs-input__stroke"></div>
  </div>
  <div class="vs-input__helpers">
    <div class="vs-input__helper" id="email-helper" data-rule><span data-msg>We'll only use this to send order confirmations</span></div>
  </div>
</div>
```

### Reference CSS — full implementation

This is the production CSS. Cascade order is meaningful — keep the rules in this sequence so error/success specificity wins over the gray-override rule.

```css
/* ─── Reset ─────────────────────────────────────────── */
.vs-input, .vs-input *, .vs-input *::before, .vs-input *::after { box-sizing: border-box; }

.vs-input {
  display: flex; flex-direction: column;
  gap: var(--vs-space-sm);                            /* 8 — field ↔ helper stack */
  font-family: var(--t-family);
  --vs-input-notch-bg: var(--vs-color-surface-dim);   /* Outlined label-notch bg — CONSUMER overrides to match parent surface (e.g. surface-bright inside a card) */
}

/* ─── Field — flexbox row, padding + gap layout ─────── */
.vs-input__field {
  position: relative;
  display: flex; align-items: stretch;
  padding: 0 var(--vs-space-lg);                      /* 16 inset L+R */
  gap: var(--vs-space-md);                            /* 12 icon ↔ center */
  border-radius: var(--vs-radius-xs) var(--vs-radius-xs) 0 0;
  background-clip: padding-box;
  transition: background-color var(--vs-duration-base) var(--vs-ease-standard),
              border-color var(--vs-duration-fast);
}

/* ─── Filled — TRANSPARENT at rest; fills in on focus/has-value ─── */
.vs-input--filled .vs-input__field {
  height: 64px;                                       /* component-locked */
  background: transparent;
  border-radius: var(--vs-radius-xs) var(--vs-radius-xs) 0 0;
}
.vs-input--filled.vs-input--has-value .vs-input__field,
.vs-input--filled.vs-input--focused .vs-input__field,
.vs-input--filled .vs-input__field:focus-within { background: var(--vs-dark-10); }
[data-theme="dark"] .vs-input--filled.vs-input--has-value .vs-input__field,
[data-theme="dark"] .vs-input--filled.vs-input--focused .vs-input__field,
[data-theme="dark"] .vs-input--filled .vs-input__field:focus-within { background: var(--vs-white-10); }

/* ─── Outlined — always bordered (1 px default / 2 px focused) ─── */
.vs-input--outlined .vs-input__field {
  height: 56px;                                       /* component-locked */
  border: 1px solid var(--vs-gray-500);
  border-radius: var(--vs-radius-xs);
}
.vs-input--outlined.vs-input--focused .vs-input__field,
.vs-input--outlined .vs-input__field:focus-within {
  border-color: var(--vs-cobalt-600);
  border-width: 2px;
}

/* ─── Stroke — OUT OF FLOW in ALL variants ─────────────
   Base: absolutely positioned + non-interactive so an empty __stroke
   child never adds a phantom flexbox gap. Outlined uses a full border,
   so its __stroke is inert (present for markup symmetry); Filled paints
   the bottom rule below. Keep this base rule so any variant can carry
   the __stroke child without layout impact. */
.vs-input__stroke { position: absolute; pointer-events: none; }

/* ─── Filled bottom stroke — REAL DOM child, always visible ────── */
.vs-input--filled .vs-input__stroke {
  left: 0; right: 0; bottom: 0;
  height: 1px;                                        /* default 1 px */
  background: var(--vs-gray-500);                     /* default gray-500 */
  transition: background-color var(--vs-duration-fast), height var(--vs-duration-fast);
}
.vs-input--filled.vs-input--focused .vs-input__stroke,
.vs-input--filled .vs-input__field:focus-within .vs-input__stroke {  /* descendant, not sibling */
  height: 2px;
  background: var(--vs-cobalt-600);
}
.vs-input--filled.vs-input--has-value:not(.vs-input--focused):not(:focus-within):not(.vs-input--error):not(.vs-input--success) .vs-input__stroke {
  background: var(--vs-gray-500); height: 1px;        /* at-rest gray (excludes error/success which win) */
}

/* ─── Icons — self-sized, 26 × 26 glyph ─────────────── */
.vs-input__leading, .vs-input__trailing {
  align-self: center;
  display: inline-flex; align-items: center; justify-content: center;
  color: var(--vs-gray-500);
  background: transparent; border: 0; padding: 0;
  cursor: pointer;
}
.vs-input__leading,  .vs-input__leading svg  { width: 26px; height: 26px; flex: 0 0 26px; }
.vs-input__trailing, .vs-input__trailing svg { width: 26px; height: 26px; flex: 0 0 26px; }
.vs-input__trailing--status:empty { display: none; }

/* ─── Center column — alignment differs by style ────── */
.vs-input__center {
  position: relative;
  flex: 1 1 auto; min-width: 0;
  display: flex; flex-direction: column;
}
.vs-input--filled .vs-input__center {
  justify-content: flex-end;                          /* value at bottom; label floats above inside field */
  padding-bottom: 8px;                                /* component-locked */
}
.vs-input--outlined .vs-input__center {
  justify-content: center;                            /* value vertically centered; label notches top BORDER */
}

/* ─── Label — base / empty state: centered, body size ───── */
.vs-input__label {
  position: absolute;
  left: 0;
  top: 50%; transform: translateY(-50%);
  font-size: var(--t-body-size);                      /* 16 at rest */
  line-height: var(--t-body-lh);
  color: var(--vs-gray-500);
  pointer-events: none;
  transition:
    top         var(--vs-duration-base) var(--vs-ease-standard),
    transform   var(--vs-duration-base) var(--vs-ease-standard),
    font-size   var(--vs-duration-base) var(--vs-ease-standard),
    line-height var(--vs-duration-base) var(--vs-ease-standard),
    padding     var(--vs-duration-base) var(--vs-ease-standard),
    color       var(--vs-duration-fast)  var(--vs-ease-standard),
    background-color var(--vs-duration-base) var(--vs-ease-standard);
}
[data-theme="dark"] .vs-input__label { color: var(--vs-gray-200); }

/* ─── LIFTED — Filled ────────────────────────────────── */
.vs-input--filled.vs-input--focused .vs-input__label,
.vs-input--filled.vs-input--has-value .vs-input__label,
.vs-input--filled .vs-input__field:focus-within .vs-input__label {
  top: 6px; transform: translateY(0);                 /* component-locked top */
  font-size: var(--t-detail-size); line-height: var(--t-detail-lh);
  color: var(--vs-cobalt-600);
}
[data-theme="dark"] .vs-input--filled.vs-input--focused .vs-input__label,
[data-theme="dark"] .vs-input--filled .vs-input__field:focus-within .vs-input__label { color: var(--vs-cobalt-300); }
.vs-input--filled.vs-input--has-value:not(.vs-input--focused):not(:focus-within):not(.vs-input--error):not(.vs-input--success) .vs-input__label {
  color: var(--vs-gray-500);                          /* value present, at rest, no error/success */
}

/* ─── LIFTED — Outlined (notches the top border) ────── */
.vs-input--outlined.vs-input--focused .vs-input__label,
.vs-input--outlined.vs-input--has-value .vs-input__label,
.vs-input--outlined .vs-input__field:focus-within .vs-input__label {
  top: -10px; transform: translateY(0);               /* component-locked */
  font-size: var(--t-detail-size); line-height: var(--t-detail-lh);
  padding: 0 var(--vs-space-xs);
  margin-left: calc(-1 * var(--vs-space-xs));
  background: var(--vs-input-notch-bg);               /* token — CONSUMER overrides --vs-input-notch-bg to match parent surface bg */
  color: var(--vs-cobalt-600);
}
[data-theme="dark"] .vs-input--outlined.vs-input--focused .vs-input__label,
[data-theme="dark"] .vs-input--outlined .vs-input__field:focus-within .vs-input__label { color: var(--vs-cobalt-300); }
.vs-input--outlined.vs-input--has-value:not(.vs-input--focused):not(:focus-within):not(.vs-input--error):not(.vs-input--success) .vs-input__label {
  color: var(--vs-gray-500);
}

/* ─── Input value ───────────────────────────────────── */
.vs-input__value {
  font-family: var(--t-family);
  font-size: var(--t-body-size); line-height: var(--t-body-lh);
  color: var(--vs-color-on-surface);
  background: transparent; border: 0; outline: 0; padding: 0;
  width: 100%;
  caret-color: var(--vs-cobalt-600);
  -webkit-appearance: none; appearance: none;
}
.vs-input__value::placeholder { color: transparent; } /* floating label replaces placeholder */

/* ─── Error — wins over focus + persists through blur ─ */
.vs-input--error .vs-input__label,
.vs-input--error .vs-input__field:focus-within .vs-input__label,
.vs-input--error.vs-input--focused .vs-input__label,
.vs-input--error.vs-input--has-value .vs-input__label { color: var(--vs-color-error); }
.vs-input--filled.vs-input--error .vs-input__stroke,
.vs-input--filled.vs-input--error.vs-input--has-value .vs-input__stroke,
.vs-input--filled.vs-input--error .vs-input__field:focus-within .vs-input__stroke,
.vs-input--filled.vs-input--error.vs-input--focused .vs-input__stroke { background: var(--vs-color-error); height: 2px; }
.vs-input--outlined.vs-input--error .vs-input__field,
.vs-input--outlined.vs-input--error.vs-input--has-value .vs-input__field,
.vs-input--outlined.vs-input--error .vs-input__field:focus-within,
.vs-input--outlined.vs-input--error.vs-input--focused .vs-input__field { border-color: var(--vs-color-error); border-width: 2px; }
.vs-input--error .vs-input__trailing { color: var(--vs-color-error); }
.vs-input--error .vs-input__value { caret-color: var(--vs-color-error); }

/* ─── Success — wins over focus + persists through blur ─ */
.vs-input--success .vs-input__label,
.vs-input--success .vs-input__field:focus-within .vs-input__label,
.vs-input--success.vs-input--focused .vs-input__label,
.vs-input--success.vs-input--has-value .vs-input__label { color: var(--vs-color-success); }
.vs-input--filled.vs-input--success .vs-input__stroke,
.vs-input--filled.vs-input--success.vs-input--has-value .vs-input__stroke,
.vs-input--filled.vs-input--success .vs-input__field:focus-within .vs-input__stroke,
.vs-input--filled.vs-input--success.vs-input--focused .vs-input__stroke { background: var(--vs-color-success); height: 2px; }
.vs-input--outlined.vs-input--success .vs-input__field,
.vs-input--outlined.vs-input--success.vs-input--has-value .vs-input__field,
.vs-input--outlined.vs-input--success .vs-input__field:focus-within,
.vs-input--outlined.vs-input--success.vs-input--focused .vs-input__field { border-color: var(--vs-color-success); border-width: 2px; }
.vs-input--success .vs-input__value { caret-color: var(--vs-color-success); }

/* ─── Disabled — explicit tokens, NOT opacity ───────── */
.vs-input--disabled.vs-input--filled .vs-input__field { background: var(--vs-color-disabled-container); }
.vs-input--disabled.vs-input--filled .vs-input__stroke { background: var(--vs-color-disabled-border); }
.vs-input--disabled.vs-input--outlined .vs-input__field { border-color: var(--vs-color-disabled-border); }
.vs-input--disabled .vs-input__label,
.vs-input--disabled .vs-input__value,
.vs-input--disabled .vs-input__leading,
.vs-input--disabled .vs-input__trailing { color: var(--vs-gray-400); }
[data-theme="dark"] .vs-input--disabled .vs-input__label,
[data-theme="dark"] .vs-input--disabled .vs-input__value,
[data-theme="dark"] .vs-input--disabled .vs-input__leading,
[data-theme="dark"] .vs-input--disabled .vs-input__trailing { color: var(--vs-gray-300); }
.vs-input--disabled { pointer-events: none; }

/* ─── Helper text — base (standalone) + nested-in-input (animated) ─ */
.vs-input__helpers {
  display: flex; flex-direction: column;
  gap: var(--vs-space-xs);                            /* 4 */
  padding: 0 var(--vs-space-lg);                      /* 16 — aligns with input value column */
}
.vs-input .vs-input__helpers {
  margin-top: 0;
  opacity: 0; max-height: 0; overflow: hidden;
  transition: opacity var(--vs-duration-fast) var(--vs-ease-standard),
              max-height var(--vs-duration-base) var(--vs-ease-standard),
              margin-top var(--vs-duration-base) var(--vs-ease-standard);
}
.vs-input--focused .vs-input__helpers,
.vs-input--error .vs-input__helpers,
.vs-input:focus-within .vs-input__helpers {
  opacity: 1; max-height: 96px; margin-top: var(--vs-space-xs);
}
.vs-input--success .vs-input__helpers { opacity: 0; max-height: 0; margin-top: 0; } /* explicit hide on success */

.vs-input__helper {
  display: flex; align-items: center;
  gap: var(--vs-space-sm);                            /* 8 */
  font-size: var(--t-minor-size);                     /* 14 */
  line-height: var(--t-minor-lh);
  font-family: var(--t-family);
  color: var(--vs-gray-500);                          /* neutral guidance default */
}
.vs-input__helper-icon {
  display: inline-flex; align-items: center; justify-content: center;
  width: 24px; height: 24px; flex: 0 0 24px;
}
.vs-input__helper-icon svg { width: 24px; height: 24px; }
.vs-input__helper--error   { color: var(--vs-color-error); }
.vs-input__helper--success { color: var(--vs-color-success); }
.vs-input__helper--warning { color: var(--vs-color-warning); }
.vs-input__helper--info    { color: var(--vs-color-on-surface-2); }
```

### Wiring the `has-value` class

The lifted-label CSS triggers on `.vs-input--has-value`. Consumers wire this up by listening to input events and toggling the class:

```js
function wireFloatingLabel(wrapEl) {
  const input = wrapEl.querySelector('.vs-input__value');
  if (!input) return;
  const sync = () => wrapEl.classList.toggle('vs-input--has-value', input.value.length > 0);
  input.addEventListener('input', sync);
  sync();   // initial check (handles autofill / pre-populated values)
}
```

For React: derive `has-value` from `value.length > 0` and apply the class conditionally — no event wiring needed.

For React Native: there's no class-toggling pattern; instead bind animated styles directly using `Animated.timing` or `react-native-reanimated` driven by `useFocused()` and `value.length > 0`. The visual rules in the state matrices (§A5) describe the target states; the transition timing maps to `--vs-duration-base` (200 ms) with the `--vs-ease-standard` cubic-bezier.

### Variant compositions

These are not new component variants — they're **applications** of the Text Input primitive with specific validation, slots, and helper-text content. Each composition documents the exact markup, the JS wiring, and the state behavior.

#### Composition — Filled Email (single-rule, on-blur validation, persistent success/error)

**Markup:**

```html
<div class="vs-input vs-input--filled" data-live data-validate-email>
  <div class="vs-input__field">
    <div class="vs-input__center">
      <span class="vs-input__label">Email Address</span>
      <input class="vs-input__value" type="email" autocomplete="email">
    </div>
    <div class="vs-input__trailing vs-input__trailing--status" aria-hidden="true"></div>
    <div class="vs-input__stroke"></div>
  </div>
  <div class="vs-input__helpers">
    <div class="vs-input__helper" data-rule><span data-msg>We'll only use this to send order confirmations</span></div>
  </div>
</div>
```

**Behavior:**

| Event | What happens |
|---|---|
| `focus` | Helper "We'll only use this to send order confirmations" fades in. Label lifts to Cobalt 600. |
| `input` | Toggles `.vs-input--has-value`. If `.vs-input--error` or `.vs-input--success` is set, both clear (user editing → return to neutral focused state). |
| `blur` (empty value) | Clears `--error` / `--success`. Helper hides. Label returns to centered gray. |
| `blur` (valid email — matches `/^[^\s@]+@[^\s@]+\.[^\s@]+$/`) | Sets `.vs-input--success`. Stroke + label flip to green. **No helper text shown** (success is silent). Persists through subsequent focus until user edits. |
| `blur` (invalid email) | Sets `.vs-input--error`. Stroke + label flip to red. Trailing slot gets red `iconErrorCircle` (circle-X) icon. Helper row turns red with "That doesn't look like a valid email". Persists through subsequent focus until user edits. |

**JS contract — runs once on mount:**

```js
function wireEmailInput(wrap) {
  const input  = wrap.querySelector('.vs-input__value');
  const trail  = wrap.querySelector('.vs-input__trailing--status');
  const helper = wrap.querySelector('[data-rule]');
  const msg    = helper.querySelector('[data-msg]');
  const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  const GUIDANCE = "We'll only use this to send order confirmations";
  const INVALID  = "That doesn't look like a valid email";
  const ICON_FIELD_ERROR = '<svg viewBox="0 0 24 24">…iconErrorCircle…</svg>';

  const setHasValue = () => wrap.classList.toggle('vs-input--has-value', input.value.length > 0);
  const clearStatus = () => {
    wrap.classList.remove('vs-input--error', 'vs-input--success');
    trail.innerHTML = '';
    helper.classList.remove('vs-input__helper--error', 'vs-input__helper--success');
    msg.textContent = GUIDANCE;
  };
  const showError = () => {
    wrap.classList.add('vs-input--error');
    wrap.classList.remove('vs-input--success');
    trail.innerHTML = ICON_FIELD_ERROR;
    helper.classList.add('vs-input__helper--error');
    msg.textContent = INVALID;
  };
  const showSuccess = () => {
    wrap.classList.add('vs-input--success');
    wrap.classList.remove('vs-input--error');
    trail.innerHTML = '';
    helper.classList.remove('vs-input__helper--error');
    /* no helper text shown on success */
  };

  input.addEventListener('input', () => {
    setHasValue();
    if (wrap.classList.contains('vs-input--error') || wrap.classList.contains('vs-input--success')) clearStatus();
  });
  input.addEventListener('blur', () => {
    setHasValue();
    if (!input.value.length) { clearStatus(); return; }
    EMAIL_RE.test(input.value) ? showSuccess() : showError();
  });
  setHasValue();
}
```

#### Composition — Filled Password (multi-rule live validation, password reveal, persistent success/error)

**Markup:**

```html
<div class="vs-input vs-input--filled" data-live data-validate-password>
  <div class="vs-input__field">
    <div class="vs-input__center">
      <span class="vs-input__label">Password</span>
      <input class="vs-input__value" type="password" autocomplete="new-password">
    </div>
    <button class="vs-input__trailing" data-toggle-reveal aria-label="Show password" tabindex="-1">
      <svg viewBox="0 0 24 24"><!-- iconEye (closed by default; toggles to iconEyeOff when revealed) --></svg>
    </button>
    <div class="vs-input__trailing vs-input__trailing--status" aria-hidden="true"></div>
    <div class="vs-input__stroke"></div>
  </div>
  <div class="vs-input__helpers">
    <div class="vs-input__helper" data-rule="len">
      <span class="vs-input__helper-icon" aria-hidden="true"></span>
      <span data-msg>At least 8 characters</span>
    </div>
    <div class="vs-input__helper" data-rule="num">
      <span class="vs-input__helper-icon" aria-hidden="true"></span>
      <span data-msg>Contains a number</span>
    </div>
    <div class="vs-input__helper" data-rule="upper">
      <span class="vs-input__helper-icon" aria-hidden="true"></span>
      <span data-msg>Contains an uppercase letter</span>
    </div>
  </div>
</div>
```

**Differences from Email composition:**

- **Multiple helper rows** (one per rule) — each carries `data-rule="<id>"` and a leading icon slot (`.vs-input__helper-icon`).
- **Live validation on `input`** (not just `blur`) — each rule's row flips between `--error` (red xmark) and `--success` (green check) as the user types each character. This gives immediate feedback for complexity rules where users actively want to satisfy each criterion.
- **Field-level state** — `.vs-input--error` fires while ANY rule fails; `.vs-input--success` fires when ALL rules pass simultaneously.
- **Trailing reveal toggle** — a `<button data-toggle-reveal>` that swaps `input.type` between `password` and `text`, and swaps its icon between `iconEye` / `iconEyeOff`.

**Behavior table:**

| Event | What happens |
|---|---|
| `focus` | Helper stack fades in showing all 3 rules at gray (neutral) with no icons. |
| `input` | Toggles `.vs-input--has-value`. For each rule, evaluates predicate → toggles `.vs-input__helper--success` / `--error` on that row + swaps its icon (xmark ↔ check). Field-level: sets `.vs-input--success` if all rules pass, otherwise `.vs-input--error`. |
| Reveal toggle tap | Flips `input.type` between `password` ↔ `text`; swaps the button's icon. |
| `blur` (with valid password) | Field stays in `.vs-input--success` state (green stroke + label). **Helper stack hides** (success is silent). |
| `blur` (with invalid password) | Field stays in `.vs-input--error`. Helper stack stays visible showing which rules failed. |
| Re-focus while errored | Helper stack reappears. Continue editing → rules re-evaluate live. |

**JS contract:**

```js
function wirePasswordInput(wrap) {
  const input = wrap.querySelector('.vs-input__value');
  const reveal = wrap.querySelector('[data-toggle-reveal]');
  const ICON_X     = '<svg viewBox="0 0 24 24">…iconErrorCircle (circle-X)…</svg>';
  const ICON_CHECK = '<svg viewBox="0 0 24 24">…iconCheckCircle…</svg>';
  const ICON_EYE     = '<svg viewBox="0 0 24 24">…iconEye…</svg>';
  const ICON_EYE_OFF = '<svg viewBox="0 0 24 24">…iconEyeOff…</svg>';

  const RULES = [
    { id: 'len',   test: v => v.length >= 8 },
    { id: 'num',   test: v => /\d/.test(v) },
    { id: 'upper', test: v => /[A-Z]/.test(v) },
  ];

  const sync = () => {
    const v = input.value;
    wrap.classList.toggle('vs-input--has-value', v.length > 0);

    let allPass = true;
    RULES.forEach(r => {
      const row = wrap.querySelector(`[data-rule="${r.id}"]`);
      const iconHost = row.querySelector('.vs-input__helper-icon');
      const pass = r.test(v);
      row.classList.toggle('vs-input__helper--success', pass);
      row.classList.toggle('vs-input__helper--error', !pass && v.length > 0);
      iconHost.innerHTML = v.length === 0 ? '' : (pass ? ICON_CHECK : ICON_X);
      if (!pass) allPass = false;
    });
    if (v.length === 0) {
      wrap.classList.remove('vs-input--error', 'vs-input--success');
    } else if (allPass) {
      wrap.classList.add('vs-input--success');
      wrap.classList.remove('vs-input--error');
    } else {
      wrap.classList.add('vs-input--error');
      wrap.classList.remove('vs-input--success');
    }
  };

  input.addEventListener('input', sync);

  reveal.addEventListener('click', () => {
    const showing = input.type === 'text';
    input.type = showing ? 'password' : 'text';
    reveal.innerHTML = showing ? ICON_EYE : ICON_EYE_OFF;
    reveal.setAttribute('aria-label', showing ? 'Show password' : 'Hide password');
  });

  sync();
}
```

**Accessibility:**

- The reveal toggle button gets `tabindex="-1"` if it's purely decorative reveal — but for full keyboard access leave it focusable (`tabindex="0"` default). Pair with a meaningful `aria-label` that updates between "Show password" and "Hide password" as the state toggles.
- Helper rows are NOT `aria-live` regions by default — the field's own value change is the user-driven action, so they can read the helper at their own pace. If the field's error state should announce, set `aria-invalid="true"` on the input when `.vs-input--error` is on the wrapper.

#### Composition — Outlined / Filled Search (leading icon, no validation, type-ahead helper)

For "search events / search anything" patterns. Single composition that works equally well for Filled or Outlined.

```html
<div class="vs-input vs-input--filled" data-live>
  <div class="vs-input__field">
    <div class="vs-input__leading" aria-hidden="true">
      <svg viewBox="0 0 24 24"><!-- iconSearch (26 × 26) --></svg>
    </div>
    <div class="vs-input__center">
      <span class="vs-input__label">Search Events</span>
      <input class="vs-input__value" type="search" autocomplete="off">
    </div>
    <button class="vs-input__trailing" aria-label="Clear" tabindex="-1">
      <svg viewBox="0 0 24 24"><!-- iconCloseCircle (circle-X clear glyph, 26 × 26) --></svg>
    </button>
    <div class="vs-input__stroke"></div>
  </div>
</div>
```

The clear button is only useful when there's a value — bind its `display` to `.vs-input--has-value`:

```css
.vs-input__trailing[aria-label="Clear"] { display: none; }
.vs-input--has-value .vs-input__trailing[aria-label="Clear"] { display: inline-flex; }
```

`autocomplete="off"` prevents browser suggestion popups for search fields (instead, use your own suggestion UI bound to `input` events).

### Checklist — does the markup have everything?

When building a new field, verify the markup has:

- [ ] `.vs-input` wrapper with style modifier (`--filled` or `--outlined`)
- [ ] `.vs-input__field` containing the row layout
- [ ] `.vs-input__stroke` as the FIRST child of `.vs-input__field` (Filled only — the bottom underline)
- [ ] `.vs-input__leading` (optional) — 26 × 26 SVG icon, `currentColor`
- [ ] `.vs-input__center` containing:
  - [ ] `.vs-input__label` (a `<span>` — not a `<label>` element; the `<input>` is the focusable target)
  - [ ] `.vs-input__value` (the actual `<input>` element with `type`, `autocomplete`, `name`)
- [ ] `.vs-input__trailing` (optional) — usually a `<button>` with `aria-label`, 26 × 26 SVG inside
- [ ] `.vs-input__helpers` (optional) wrapping one or more `.vs-input__helper` rows below the field

Verify the field will receive these state classes via JS or framework logic:

- [ ] `.vs-input--has-value` toggled on input event (or derived from `value.length > 0`)
- [ ] `.vs-input--focused` (optional — used for static demos; real inputs use `:focus-within`)
- [ ] `.vs-input--error` set by validation logic, persists on blur, cleared by edit
- [ ] `.vs-input--success` set by validation logic, persists on blur, cleared by edit
- [ ] `.vs-input--disabled` set when the field is unavailable

## A10. Accessibility

### Label is a `<span>`, not `<label>`

Counterintuitive but deliberate: the visible "label" inside the field is a styled `<span>` so it can be absolutely positioned and animated freely. To preserve the input/label association for screen readers, **wrap with `aria-labelledby` or use the parent label pattern**:

```html
<!-- Option A: aria-labelledby (recommended for the floating-label pattern) -->
<div class="vs-input vs-input--filled">
  <div class="vs-input__field">
    <div class="vs-input__center">
      <span class="vs-input__label" id="email-label">Email Address</span>
      <input class="vs-input__value" type="email" aria-labelledby="email-label">
    </div>
    <div class="vs-input__stroke"></div>
  </div>
</div>

<!-- Option B: visually-hidden <label for=""> if your tooling requires native labels -->
<div class="vs-input vs-input--filled">
  <label for="email-input" class="sr-only">Email Address</label>
  <div class="vs-input__field">
    <div class="vs-input__center">
      <span class="vs-input__label" aria-hidden="true">Email Address</span>
      <input class="vs-input__value" type="email" id="email-input">
    </div>
    <div class="vs-input__stroke"></div>
  </div>
</div>
```

### ARIA state attributes

| Wrapper class | Input attribute |
|---|---|
| `.vs-input--error` | Set `aria-invalid="true"` on the `<input>` |
| `.vs-input--success` | Set `aria-invalid="false"` (or omit — defaults to false) |
| `.vs-input--disabled` | Set `disabled` on the `<input>` (the wrapper class is for styling; `disabled` is the source-of-truth for AT) |
| Helper row associated with the input | `aria-describedby="<helper-row-id>"` on the `<input>` so SR users hear the helper text when the field is announced |

(The §A9 base markup shows the full email wiring with `aria-labelledby` + `aria-describedby` + `aria-invalid`.)

### Keyboard

- **Tab** moves focus to the input (label lifts as `:focus-within` fires; helper text fades in).
- **Tab past** moves to the trailing button (Clear / Reveal). Trailing buttons get explicit `aria-label` since they're icon-only.
- For decorative leading icons, use `aria-hidden="true"` on the `<div class="vs-input__leading">`.

### Touch target

The field is 64 (Filled) or 56 (Outlined) tall — exceeds WCAG 2.1 AA touch min (44 × 44). The trailing button inherits the full field height as its tap zone (the visible 26 × 26 glyph centered inside), so the effective hit area is ~26 × 56-64.

### Reduced motion

```css
@media (prefers-reduced-motion: reduce) {
  .vs-input *,
  .vs-input *::before,
  .vs-input *::after {
    transition-duration: 0.01ms !important;
    transition-delay: 0ms !important;
  }
}
```

The state changes still apply (correct visual state at any moment), but the animations between them are skipped.

### Live announcement of validation result

When validation flips a field to `.vs-input--error` or `.vs-input--success`, the helper row's text changes (or for success, the helper hides entirely). To make this audible:

- Wrap the helper stack with `aria-live="polite"` so AT announces the new message when content changes.
- Avoid `aria-live="assertive"` — would interrupt the user mid-typing.

```html
<div class="vs-input__helpers" aria-live="polite">...</div>
```

## A11. Anti-drift contract

> **You may change:** content in the §A7 slots, and container-style / composition selection from §A4.
> **You may NOT change:** class names, DOM structure, token bindings, states (incl. persist-through-blur and success-is-silent), dimensions (64 / 56 — no size ladder), the hidden-placeholder rule, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART B — CHECKBOX

## B1. Purpose & where used

Binary opt-in / opt-out control — independent choices in forms and lists (e.g. email-preference rows). Ships in two wrapper compositions: a caption + control row (state matrices, list rows) and a control + label + description form field. For one-of-N selection use Radio (PART C below); for an immediate on/off setting use Switch (PART D below). PART B also defines the **state-layer halo recipe** that Switch (PART D) reuses.

Dark theme is extrapolated from the light-only source using Approach A theming (same token names, theme-resolved values via `[data-theme="dark"]`).

## B2. Anatomy

```
.vs-checkbox (label wrapper — the full tap target)
 ├─ .vs-checkbox__native        visually-hidden <input type="checkbox"> (source of truth)
 ├─ .vs-checkbox__chrome        24 × 24 positioning context (stays in flow)
 │   ├─ .vs-checkbox__state-layer   40 × 40 halo circle, behind the box (DOM order)
 │   └─ .vs-checkbox__box           24 × 24 box, 2 px border, radius --vs-radius-xs
 │       └─ svg                     check glyph — 2.4 px-stroked polyline V,
 │                                  (5.5, 12.5) → (10, 17) → (18.5, 7.5) in 24 × 24 viewBox
 └─ label block / meta caption  (per wrapper variant below)
```

Both wrapper variants include the `__chrome` positioning wrapper that hosts the `__state-layer` halo and the `__box`. The chrome stays 24 × 24 in flow; the 40 × 40 halo extends past it via `overflow: visible`.

### `vs-checkbox--row` — caption + control row

For state-matrix demos, list rows that show a label on one side and the control on the other.

```
[ Caption text ]  [ □ ]
```

Layout: `display: flex; align-items: center; gap: 12px` (`--vs-space-md`).

### `vs-checkbox--labelled` — control + label + description

For form fields where the control sits left and the label / description flows right. **App-system convention: the box centers against the whole label block** (title + optional description) — not just the title — so a multi-line label keeps the control visually anchored at the midpoint of the text column. Single-line labels naturally render identically since centering one line is the same as either edge.

```
       Email me order updates
[ □ ]
       Confirmations, delivery and event reminders
```

Layout: `display: grid; grid-template-columns: 24px 1fr; gap: 12px; align-items: center`. No size modifier is needed for the single-line case.

## B3. Dimensions & tokens

### Shipped dimensions vs. source

| Property | Source (SVG path) | Ship | Rationale |
|---|---|---|---|
| Box size | 17.5 × 17.5 px | **24 × 24** (component-locked) | Visual parity with Radio (24 × 24 outer) so mixed forms read coherent. Tap zone also improves. |
| Stroke width | ~2 px | **2 px** (component-locked) | Matches source. |
| Corner radius | ~2.5 px outer | **`--vs-radius-xs`** (4 px) | Button-family token. Stays in the system rather than introducing a one-off `--vs-radius-2xs`. |
| Unchecked stroke (light) | `#04092C` | **`--vs-color-on-surface`** | Dark navy on light surfaces; flips to white in dark via the theme. |
| Checked fill (light) | `#312784` (Indigo 500) | **`--vs-color-primary`** | Indigo → Cobalt rebrand (April 2026). Light = #1C6CDC, dark = #277CF4. |
| Disabled stroke + unchecked-checked disabled (light) | `#717488` (gray-400) | **`--vs-color-disabled-content`** (gray-300, #A0A2B3) | Vince directive — use the canonical disabled-content token rather than the source's gray-400. |
| Disabled-checked fill (dark) | _n/a — source is light-only_ | **`--vs-gray-500`** (#474B5E, solid) | A translucent border (white-30) renders lighter than its translucent fill due to anti-aliasing at the edges; using a solid darker token makes border = fill and the slab reads uniform. Light-mode disabled-checked stays on `--vs-color-disabled-content` since opaque #A0A2B3 doesn't have this artifact. |
| Check glyph | filled `<path>` ≈ 8.8 × 6.3 px in 17.5 box | **2.4 px-stroked polyline**, rounded caps, V from (5.5, 12.5) → (10, 17) → (18.5, 7.5) in 24 × 24 viewBox | Cleaner re-render at the ship size; preserves the source's V proportions (~50 % width, ~36 % height). |
| State-layer halo | 40 × 40 circle (r=20) in the pressed-state source, full-opacity Indigo 500 (about-to-check) or `white-20%` (about-to-uncheck) | **40 × 40 (component-locked)**, theme-resolved tinted token at **20 % / 30 % opacity** (about-to-check) or `--vs-dark-20` / `--vs-white-20` (about-to-uncheck) | Indigo→Cobalt rebrand applied. Source's full-opacity Indigo translates to translucent Cobalt to avoid the brighter rebrand looking too intense on tap. See "State layer" in §B5 for the dark-mode opacity asymmetry rationale. |

### Scoped variables (declared on `.vs-checkbox`, never global)

| Var | Light | Dark |
|---|---|---|
| `--vs-checkbox-size` | `24px` /* component-locked */ | — |
| `--vs-checkbox-stroke` | `2px` /* component-locked */ | — |
| `--vs-checkbox-state-layer-size` | `40px` /* component-locked — 1.67× box */ | — |
| `--vs-checkbox-disabled-fill` | `var(--vs-color-disabled-content)` | `var(--vs-gray-500)` |
| `--vs-checkbox-state-layer-active` | `#003B9033` (cobalt-600 @ 20 %) | `#75AAF64D` (cobalt-300 @ ~30 %) |
| `--vs-checkbox-state-layer-neutral` | `var(--vs-dark-20)` | `var(--vs-white-20)` |

### Why the dark disabled-checked slab is `gray-500`

The standard dark-theme disabled-content token resolves to `rgba(255, 255, 255, 0.30)`. That's correct for **stroke-only** disabled (the unchecked-disabled border) — the translucent line reads as a faded outline on the dark canvas. But when the *same* translucent color is applied to both a 2 px border **and** a 22 × 22 interior fill, sub-pixel anti-aliasing on the border edges produces a marginally different effective alpha than the bulk interior — so the border reads lighter than the fill. The fix is to use a **solid** token for the disabled-checked state, sized to the equivalent perceived luminance of `white-30` over `#04092C`. `--vs-gray-500` (#474B5E) is the nearest ramp step and is already in the system.

A local CSS variable `--vs-checkbox-disabled-fill` carries this divergence cleanly:

```css
.vs-checkbox { --vs-checkbox-disabled-fill: var(--vs-color-disabled-content); }
[data-theme="dark"] .vs-checkbox { --vs-checkbox-disabled-fill: var(--vs-gray-500); }
```

Light mode keeps `--vs-color-disabled-content` (solid #A0A2B3 — no artifact possible). Dark mode swaps to solid `--vs-gray-500`. No new shared token is introduced — the override is scoped to the checkbox.

## B4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Row | `vs-checkbox--row` | flex row: caption left, control right | state matrices, list rows with the control trailing |
| Labelled | `vs-checkbox--labelled` | grid `24px 1fr`: control left, label + description right | form fields |
| Disabled | `vs-checkbox--disabled` (+ `disabled` on the native input) | disabled chrome, halo suppressed, `pointer-events: none` | locked choices |

## B5. States

Per locked v1.0 decision: source-faithful only. No indeterminate / error / pressed cells beyond the four shipped. `:focus-visible` is documented as a keyboard-affordance footnote, not a separate state cell.

| State | Border | Fill | Glyph | Press scale | Helper-text |
|---|---|---|---|---|---|
| **Unchecked · Enabled** | `--vs-color-on-surface` | transparent | hidden (opacity 0, scale 0.6) | 1 → 0.92 on `:active` | — |
| **Checked · Enabled** | `--vs-color-primary` | `--vs-color-primary` | visible (opacity 1, scale 1) — white check | 1 → 0.92 on `:active` | — |
| **Unchecked · Disabled** | `--vs-color-disabled-content` | transparent | hidden | suppressed | — |
| **Checked · Disabled** | `--vs-checkbox-disabled-fill` | `--vs-checkbox-disabled-fill` | visible — white check | suppressed | — |

`--vs-checkbox-disabled-fill` resolves per theme: light = `--vs-color-disabled-content` (#A0A2B3), dark = `--vs-gray-500` (#474B5E). See "Why the dark disabled-checked slab is `gray-500`" in §B3.

### Focus-visible (keyboard nav)

`.vs-checkbox:has(.vs-checkbox__native:focus-visible) .vs-checkbox__box` gets a 2 px Cobalt outline at 2 px offset. Mouse / touch focus does not trigger it (browser `:focus-visible` heuristic). Tab through to verify.

### State layer (tap halo) — the canonical recipe

Per the pressed-state source, a **40 × 40 circle** appears behind the box while the user is pressing it, then fades out when they release (and the check toggles). The halo color flips by direction of travel — primary-tinted when about to check, neutral when about to uncheck — so the user gets a chromatic preview of what's about to happen.

#### Geometry

- Size: 40 × 40 px (1.67 × box). Component-locked.
- Shape: circle (border-radius 50 %).
- Position: centered on the box.
- z-stack: behind the box (DOM order — see §B2 Anatomy).

#### Colors — theme-resolved

| Direction | Light | Dark |
|---|---|---|
| About to **CHECK** (input unchecked, pressed) | `cobalt-600 @ 20 %` (`#003B9033`) | `cobalt-300 @ 30 %` (`#75AAF64D`) |
| About to **UNCHECK** (input checked, pressed) | `--vs-dark-20` (`#04092C33`) | `--vs-white-20` (`#FFFFFF33`) |

#### Why opacity differs by theme on the about-to-check halo

In light mode, the "recess" reading comes from translucent **darker** cobalt over the white canvas — that blend produces a clear pastel-blue ring at 20 %.

In dark mode, the same darker-cobalt @ 20 % blends with the near-black canvas and becomes nearly invisible. The recess direction inverts: a **lighter** cobalt (cobalt-300) is required, and the opacity has to bump to ~30 % to land at the same perceptual weight as the neutral about-to-uncheck halo (white-20).

The principle: **the halo recedes by moving away from the canvas direction**. Light mode = darker. Dark mode = lighter. Opacity tuned so both directional halos read with equal visual weight on each theme.

#### Lifecycle

| Event | Halo |
|---|---|
| Idle (no press) | `opacity: 0` |
| `:active` (finger / mouse held down) | `opacity: 1`, color = active or neutral based on input's current `:checked` state |
| `:active` ends → check state toggles | halo fades out (`opacity: 0`); box transitions to new state |
| Disabled wrapper | halo `display: none` regardless of press |

The halo opacity uses `--vs-duration-fast` (100 ms), matching the box's color flips so the whole press transition feels unified.

### Animation choreography

Every state change animates. Two durations, one easing:

| Property | Token | Trigger |
|---|---|---|
| `background-color` (box) | `--vs-duration-fast` (100 ms) | check toggle, disabled state change |
| `border-color` (box) | `--vs-duration-fast` (100 ms) | same |
| `transform: scale()` (box, 1 ↔ 0.92) | `--vs-duration-fast` (100 ms) | `:active` press / release |
| `opacity` (state-layer halo, 0 ↔ 1) | `--vs-duration-fast` (100 ms) | `:active` press / release |
| `background-color` (state-layer halo) | `--vs-duration-fast` (100 ms) | reactive to `:has(:checked)` flipping after toggle |
| `opacity` (check glyph, 0 ↔ 1) | `--vs-duration-base` (200 ms) | check toggle |
| `transform: scale()` (check glyph, 0.6 ↔ 1) | `--vs-duration-base` (200 ms) | check toggle |
| Easing for all of the above | `--vs-ease-standard` (`cubic-bezier(0.2, 0, 0, 1)`) | — |

#### Why two durations

100 ms (short) for **color** changes — flips feel snappy. 200 ms (medium) for **layout-shifting** transitions (the glyph appearance has perceived layout since it goes from invisible to visible) — gives the eye time to register the new state.

#### Reduced motion

```css
@media (prefers-reduced-motion: reduce) {
  .vs-checkbox *,
  .vs-checkbox *::before,
  .vs-checkbox *::after {
    transition-duration: 0.01ms !important;
    transition-delay: 0ms !important;
  }
}
```

Visual end-states still apply correctly; just the animation between them is skipped.

### State priority — cascade order

Write CSS rules in this order so the disabled state wins over interactive states by source order (not specificity arithmetic):

```
/* 1. Default (unchecked enabled) — base .vs-checkbox__box */
/* 2. Press scale + state-layer reveal — .vs-checkbox:active */
/* 3. Checked — .vs-checkbox:has(.vs-checkbox__native:checked) ... */
/* 4. Focus-visible — .vs-checkbox:has(.vs-checkbox__native:focus-visible) ... */
/* 5. Disabled — .vs-checkbox--disabled (wins, last) — also hides state-layer */
```

This is the same cascade discipline PART A uses for error / success.

#### Why `:has()` instead of `+` adjacency

The `__chrome` DOM wrapper (added for the state-layer halo) sits between the input and the box, breaking the adjacent-sibling selector `input + box`. The state queries are rewritten as `.vs-checkbox:has(.vs-checkbox__native:checked)` so they traverse the new wrapper. `:has()` is universally supported in modern browsers (Chrome 105+, Safari 15.4+, Firefox 121+), well within app-system targets.

## B6. Rules — do / don't

- **Disabled needs both:** `vs-checkbox--disabled` on the wrapper (visual) **and** `disabled` on the native input (accessibility + form behavior).
- **The box centers against the whole label block** (title + description) in the labelled composition — never top-align it against the title only.
- **The state-layer halo is suppressed entirely on disabled** (`display: none`) — no halo on press.
- **This halo recipe is the canonical state-layer pattern** — Switch (PART D below) reuses it; don't fork a new halo treatment.
- **Source-faithful state set only** — do not add indeterminate / error cells (locked v1.0 decision).
- **When NOT to use:** one-of-N selection → Radio (PART C below); immediate on/off setting → Switch (PART D below).
- Platform boundary: this spec is app-only; the web equivalent is `inputs.md` PART B Checkbox (web package).

## B7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Label (`.vs-checkbox__label`) | choice name | product copy (§B8) | multi-line labels wrap; box centers against the whole block (§B2); no clamp specified — see findings log | required |
| Description (`.vs-checkbox__desc`) | supporting detail | product copy | wraps; no clamp specified | optional — omit the element |
| Checked state | boolean | user input / persisted preference | — | unchecked by default |
| Meta caption (`.vs-checkbox__meta`) | demo caption | contact-sheet state matrices only | `min-width: 160px` | demo-only slot |

No performer imagery in this component.

## B8. Copy & voice

- Reference examples render labels in sentence case ("Email me order updates", "Tap to check"); descriptions are plain supporting detail ("Confirmations, delivery and event reminders"). No explicit case rule exists in the source — follow the reference examples.
- Labels state the choice the user is making, not the mechanism ("Email me order updates", never "Enable email flag").
- Generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know) — preference copy stays plain, direct, and trustworthy.

## B9. Reference markup & CSS

### Row variant (state matrix, lists)

```html
<label class="vs-checkbox vs-checkbox--row">
  <span class="vs-checkbox__meta">Tap to check</span>
  <input type="checkbox" class="vs-checkbox__native">
  <span class="vs-checkbox__chrome">
    <span class="vs-checkbox__state-layer" aria-hidden="true"></span>
    <span class="vs-checkbox__box">
      <svg width="24" height="24" viewBox="0 0 24 24" fill="none" aria-hidden="true">
        <path d="M5.5 12.5 L10 17 L18.5 7.5"
              stroke="var(--vs-color-on-primary)" stroke-width="2.4"
              stroke-linecap="round" stroke-linejoin="round"/>
      </svg>
    </span>
  </span>
</label>
```

### Labelled composition (forms)

```html
<label class="vs-checkbox vs-checkbox--labelled">
  <input type="checkbox" class="vs-checkbox__native">
  <span class="vs-checkbox__chrome">
    <span class="vs-checkbox__state-layer" aria-hidden="true"></span>
    <span class="vs-checkbox__box">
      <svg width="24" height="24" viewBox="0 0 24 24" fill="none" aria-hidden="true">
        <path d="M5.5 12.5 L10 17 L18.5 7.5"
              stroke="var(--vs-color-on-primary)" stroke-width="2.4"
              stroke-linecap="round" stroke-linejoin="round"/>
      </svg>
    </span>
  </span>
  <div>
    <div class="vs-checkbox__label">Email me order updates</div>
    <div class="vs-checkbox__desc">Confirmations, delivery and event reminders</div>
  </div>
</label>
```

### Disabled

Add `vs-checkbox--disabled` to the wrapper **and** `disabled` to the native input. The wrapper class drives the visual; the `disabled` attribute drives accessibility + form behavior. The state-layer is hidden entirely on disabled rows (`display: none`), so there's no halo on press.

```html
<label class="vs-checkbox vs-checkbox--row vs-checkbox--disabled">
  ...
  <input type="checkbox" class="vs-checkbox__native" disabled>
  <span class="vs-checkbox__chrome">
    <span class="vs-checkbox__state-layer" aria-hidden="true"></span>
    <span class="vs-checkbox__box">...</span>
  </span>
</label>
```

### Reference CSS

```css
/* Cascade: default < pressed (+ state-layer reveal) < checked < focus-visible < disabled */

.vs-checkbox,
.vs-checkbox * { box-sizing: border-box; }

.vs-checkbox {
  cursor: pointer; user-select: none; -webkit-tap-highlight-color: transparent;
  font-family: var(--t-family);
  --vs-checkbox-size: 24px;                       /* component-locked */
  --vs-checkbox-stroke: 2px;                      /* component-locked */
  --vs-checkbox-state-layer-size: 40px;           /* component-locked — 1.67× box */
  --vs-checkbox-disabled-fill: var(--vs-color-disabled-content);
  /* About-to-CHECK halo: cobalt-600 @ 20 % in light; theme-flipped below. */
  --vs-checkbox-state-layer-active: #003B9033;
  /* About-to-UNCHECK halo: neutral 20 %; theme-flipped below. */
  --vs-checkbox-state-layer-neutral: var(--vs-dark-20);
}
[data-theme="dark"] .vs-checkbox {
  --vs-checkbox-disabled-fill: var(--vs-gray-500);
  /* Halo flips direction in dark — lighter cobalt at higher opacity. */
  --vs-checkbox-state-layer-active: #75AAF64D;    /* cobalt-300 @ ~30 % */
  --vs-checkbox-state-layer-neutral: var(--vs-white-20);
}

.vs-checkbox--row {
  display: flex; align-items: center; gap: var(--vs-space-md);
}
/* Box centers against the WHOLE label block (title + optional description). */
.vs-checkbox--labelled {
  display: grid; grid-template-columns: var(--vs-checkbox-size) 1fr;
  gap: var(--vs-space-md); align-items: center;
}

.vs-checkbox__native {
  position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px;
  overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; border: 0;
}

/* Chrome — positioning context for the state-layer halo + box.
   Stays 24 × 24 in flow; halo extends past via overflow: visible (default). */
.vs-checkbox__chrome {
  position: relative;
  flex: 0 0 var(--vs-checkbox-size);
  width: var(--vs-checkbox-size); height: var(--vs-checkbox-size);
  display: inline-flex; align-items: center; justify-content: center;
}

/* State-layer halo — 40 × 40 circle, behind the box (via DOM order). */
.vs-checkbox__state-layer {
  position: absolute;
  width: var(--vs-checkbox-state-layer-size);
  height: var(--vs-checkbox-state-layer-size);
  top: 50%; left: 50%;
  transform: translate(-50%, -50%);
  border-radius: 50%;
  background: var(--vs-checkbox-state-layer-active);
  opacity: 0;
  pointer-events: none;
  transition: opacity          var(--vs-duration-fast) var(--vs-ease-standard),
              background-color var(--vs-duration-fast) var(--vs-ease-standard);
}

.vs-checkbox__box {
  position: relative;
  width: var(--vs-checkbox-size); height: var(--vs-checkbox-size);
  flex: 0 0 var(--vs-checkbox-size);
  display: inline-flex; align-items: center; justify-content: center;
  background: transparent;
  border: var(--vs-checkbox-stroke) solid var(--vs-color-on-surface);
  border-radius: var(--vs-radius-xs);
  transition: background-color var(--vs-duration-fast) var(--vs-ease-standard),
              border-color     var(--vs-duration-fast) var(--vs-ease-standard),
              transform        var(--vs-duration-fast) var(--vs-ease-standard);
}
.vs-checkbox__box svg {
  display: block; opacity: 0; transform: scale(0.6);
  transition: opacity   var(--vs-duration-base) var(--vs-ease-standard),
              transform var(--vs-duration-base) var(--vs-ease-standard);
}

/* Press feedback — both wrapper variants */
.vs-checkbox:active .vs-checkbox__box { transform: scale(0.92); }
.vs-checkbox:active .vs-checkbox__state-layer { opacity: 1; }

/* Checked — primary fill + check reveal. :has() traverses the __chrome wrapper. */
.vs-checkbox:has(.vs-checkbox__native:checked) .vs-checkbox__box {
  background: var(--vs-color-primary);
  border-color: var(--vs-color-primary);
}
.vs-checkbox:has(.vs-checkbox__native:checked) .vs-checkbox__box svg {
  opacity: 1; transform: scale(1);
}
/* When already checked, halo flips to neutral (about-to-uncheck) */
.vs-checkbox:has(.vs-checkbox__native:checked) .vs-checkbox__state-layer {
  background: var(--vs-checkbox-state-layer-neutral);
}

/* Focus-visible — Cobalt ring */
.vs-checkbox:has(.vs-checkbox__native:focus-visible) .vs-checkbox__box {
  outline: 2px solid var(--vs-color-primary);
  outline-offset: 2px;
}

/* Disabled — wins over interactive states; suppresses halo entirely */
.vs-checkbox--disabled { cursor: not-allowed; pointer-events: none; }
.vs-checkbox--disabled .vs-checkbox__box { border-color: var(--vs-color-disabled-content); }
.vs-checkbox--disabled:has(.vs-checkbox__native:checked) .vs-checkbox__box {
  background: var(--vs-checkbox-disabled-fill);
  border-color: var(--vs-checkbox-disabled-fill);
}
.vs-checkbox--disabled .vs-checkbox__state-layer { display: none; }

.vs-checkbox__meta {
  font-size: 13px;
  color: var(--vs-color-on-surface-2);
  min-width: 160px;
}

.vs-checkbox__label {
  font-size: var(--t-body-size); line-height: var(--t-body-lh);
  color: var(--vs-color-on-surface);
}
.vs-checkbox__desc {
  font-size: var(--t-minor-size); line-height: var(--t-minor-lh);
  color: var(--vs-color-on-surface-3);
  margin-top: 2px;                                /* component-locked */
}
.vs-checkbox--disabled .vs-checkbox__label,
.vs-checkbox--disabled .vs-checkbox__desc { color: var(--vs-color-disabled-content); }
```

### React Native parity

For the RN target, the same state model + token mapping applies; only the rendering primitive differs. Wire:

- `Pressable` (or `TouchableWithoutFeedback`) as the wrapper; pass `disabled` to suppress the press-scale animation.
- Use `useAnimatedValue` / `react-native-reanimated` to drive `transform: scale()` on the box (0.92 on press-in, 1 on press-out) and the check glyph (0.6 → 1 + opacity 0 → 1 on toggle).
- Map durations: `--vs-duration-fast` → `100`, `--vs-duration-base` → `200`. Easing: `Easing.bezier(0.2, 0, 0, 1)`.
- Use `react-native-svg` for the check glyph path; `stroke="white"` with `strokeWidth={2.4}`, `strokeLinecap="round"`, `strokeLinejoin="round"`.
- For accessibility: `accessibilityRole="checkbox"`, `accessibilityState={{ checked, disabled }}`, `accessibilityLabel={label}`.

## B10. Accessibility

### Hidden native input pattern

The checkbox uses a visually-hidden native `<input type="checkbox">` as the source of truth, with a styled `<span>` rendering the visible box. The native input handles:

- **Keyboard:** Tab focuses, Space toggles.
- **Screen readers:** announces "checkbox, checked / unchecked" automatically.
- **Form submission:** the native `name` / `value` participate in form data without extra wiring.
- **`:disabled`, `:checked`, `:focus-visible`:** browser-driven state, no JS class management needed for these.

State CSS reads the native state via pseudo-classes (`:has()` traversing the `__chrome` wrapper — §B5), so the visible box always mirrors truth.

### Touch target

The wrapper `<label>` is the full row / labelled-grid — clicking anywhere on it forwards the click to the native input. The 24 × 24 box is the visible affordance, but the **tap zone is the entire row** (which is at least 44 px tall in the labelled composition once a description wraps, and ~32 px in a single-line row). For standalone tight rows, ensure parent padding or row min-height brings the row to ≥ 44 px to meet WCAG 2.1 AA touch.

### ARIA

The `<input type="checkbox">` provides all the role + state. No additional ARIA attributes are required. If you need to give the checkbox a discoverable name independent of the visible label, pass `aria-label="..."` on the input.

### Reduced motion

Honored via the reduced-motion media query in §B5.

## B11. Anti-drift contract

> **You may change:** content in the §B7 slots, and wrapper-variant selection from §B4.
> **You may NOT change:** class names, DOM structure, token bindings, the state set (source-faithful four — no indeterminate/error), the state-layer halo recipe (geometry, colors, direction-of-travel logic), dimensions, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART C — RADIO + SELECTOR

## C1. Purpose & where used

One-of-N selection. The row variant is the bare ring for state matrices and list rows; the labelled variant **is the Selector** — a bordered selectable card used for payment methods, delivery options, and ticket-protection choices (per the source usage examples; first consumer: Checkout, `components-checkout-card.md`). Source covers 3 explicit ring states (light + dark); the bordered-card treatment (border + selected tint + spacing/height) ships on `vs-radio--labelled`. The card's composed content extras (payment-card glyph + price + description) shipped July 6 2026 — see §C2/§C9.

## C2. Anatomy

```
.vs-radio (label wrapper — the full tap target)
 ├─ .vs-radio__native   visually-hidden <input type="radio"> (source of truth, group via name)
 ├─ .vs-radio__box      24 × 24 ring, 2 px border (2.67 px selected), border-radius 50%
 │   └─ .vs-radio__dot  13.33 × 13.33 primary dot (hidden until selected)
 └─ label block         (per wrapper variant below)
```

### `vs-radio--row` — caption + control row

For state-matrix demos and list rows with a caption beside the control. Layout: `display: flex; align-items: center; gap: 12px`.

### `vs-radio--labelled` — Selector (bordered selectable card)

The labelled radio **is the Selector** (source: the Selector card + usage examples): a **bordered selectable card**, not a borderless row. The ring centers against the whole label block (title + optional description). Layout: `display: grid; grid-template-columns: 24px 1fr; gap: 16px; align-items: center` inside the card.

**Composed content (source usage examples).** Column 2 is a **composition slot**, not just a title+desc. It carries up to three optional slots that compose with every state:

- **Leading payment-card glyph** (`.vs-radio__glyph`) — sits before the label on the main row. Renders `iconCardVisa` (monochrome `currentColor` → follows the ink, so it flips to the warning ink in the warning state) or `iconCardAmex` (full-color brand mark → **never** recolored). ~24px card width.
- **Trailing price** (`.vs-radio__price`) — right-aligned via `margin-left: auto`; `--t-body` **bold**, `--vs-color-on-surface`. **Stays on-surface (dark) in the warning state** — only the labels/glyph take the warning ink, matching the source.
- **Description** (`.vs-radio__desc`) — a second line below the main row; `--t-minor`, `--vs-color-on-surface-2` (source `#474B5E`).

All three are **optional and independent** — a Selector may show glyph-only (`Visa 0101`), price-only (`UPS Basic Delivery … $10.00`), glyph + price + 2-line label + description (the warning example), or none (plain title + desc). The **anatomy** on the main row is: `[ring] · [glyph?] · [label] · …auto… · [price?]`, with `[description?]` beneath.

> **Optional top "Label" chip (source card only).** The source Selector card also shows a small `✓ Label` pill above the title. That is the existing **Tag / chip** primitive composed in (see `components-tags-chips.md`) — **not** a new Selector element. It is not part of this composed-content pass; compose the existing chip if a Selector needs a top label rather than re-specifying one here.

### `vs-radio-group` — wrapper for a logical group

For a stack of related radios sharing a `name`. Layout: `display: flex; flex-direction: column; gap: 12px`. Should carry `role="radiogroup"` and an `aria-labelledby` (or `aria-label`) for screen readers.

## C3. Dimensions & tokens

### Shipped dimensions vs. source

| Property | Source (SVG path) | Ship | Rationale |
|---|---|---|---|
| Outer ring size | 24 × 24 (r=12 outer, r=9.6 inner) | **24 × 24** (component-locked) | Source-faithful. Matches Checkbox 24 × 24 for mixed-form parity. |
| Ring stroke (unselected) | ~2.4 px | **2 px** (component-locked) | Slight refinement of source 2.4 — keeps animation start clean. |
| Ring stroke (selected) | ~2.67 px | **2.67 px** (component-locked, animated thickening) | Source-faithful — Vince's directive to replicate the source thickening on selection. Animated via `border-width` over `--vs-duration-base`. |
| Inner dot | r=6.667 → 13.33 px diameter | **13.33 × 13.33** (component-locked) | Exact source proportion. Sub-pixel value renders cleanly on retina (rounds to 27 device-pixels / 2). |
| Unselected ring (light) | `#04092C` | **`--vs-color-on-surface`** | Dark navy on light surfaces; flips to white in dark via the theme. |
| Selected ring + dot (light) | `#5D50CB` (Indigo 400) | **`--vs-color-primary`** | Indigo → Cobalt rebrand (April 2026). Light = #1C6CDC, dark = #277CF4. Ring + dot share the same color. |
| Disabled ring (light, unselected) | `#717488` @ opacity 0.36 | **`--vs-color-disabled-content`** (#A0A2B3, solid) | Vince directive — token-driven, no opacity multiplier. |
| Disabled selected ring + dot (dark) | _n/a_ (source has no disabled+selected) | **`--vs-gray-500`** (#474B5E, solid) | Same translucent-border AA logic as Checkbox PART B: when both ring and dot share a translucent color, edge AA reads inconsistently. Solid `gray-500` makes ring + dot read uniform. Light keeps `--vs-color-disabled-content` (already solid). |

### Selector geometry (source Selector card rect `342×111 rx≈4`)

| Property | Value | Token | Source |
|---|---|---|---|
| Stroke (resting) | 1px, **inset box-shadow** (not a border) | `--vs-color-outline` | `#D3D3DC` light · white@30 dark. Box-shadow so width changes never reflow the row. |
| Corner radius | **4** | `--vs-radius-xs` | rect `rx≈4` — **confirmed 4px by Vince (June 24)** |
| Padding | 16 all sides | `--vs-space-lg` | content inset (chip top y16, ring x16) |
| Ring → content gap | 16 | `--vs-space-lg` | ring right x80 → content x96 |
| Surface (resting) | white / `#101435` | `--vs-color-surface` | source unselected fill |
| Height | content-driven | — | source `111` is the *fully composed* 3-line card (chip + title + desc); our label+desc card is shorter at the same 16 padding |
| **Selected** — stroke only | stroke color → Cobalt, **width 1px → 2px** | `--vs-color-primary` (source Indigo `#5D50CB` → Cobalt rebrand) | **No background or text change** — selection reads via the stroke alone (mirrors the ring's 2→2.67 thickening). Stroke is an inset box-shadow, so no reflow / no list jump. |
| **Warning** — stroke + labels | warning ink on stroke + label/desc **+ glyph** (no fill) | `--vs-color-warning-line` | `#D54700` light / `#FCD72D` dark (Vince, June 24). Width mirrors selection (1px / 2px). Ring/dot **and price** unchanged. Add `vs-radio--warning` to the card. |
| **Glyph** (leading, optional) | ~24 card width; `--vs-space-sm` (8) gap to label | `iconCardVisa` (`currentColor`) / `iconCardAmex` (full-color) | source usage rows 1–2. Visa follows the ink (navy → warning ink); Amex is a full-color brand mark (fixed). |
| **Price** (trailing, optional) | `margin-left:auto`, `--t-body` **bold**, on-surface | `--vs-color-on-surface` + `--t-body-w-bold` | source usage rows 3–4. Right-aligned; stays dark in warning. |
| **Description** (optional) | `--t-minor`, secondary ink, small gap below main row | `--vs-color-on-surface-2` (source `#474B5E`) + `--t-minor` | source usage row 4 + the Selector card. |

> **Radius — RESOLVED (Vince, June 24): 4px** (`--vs-radius-xs`), source-faithful. (Earlier open question between 4 and the input-family 8 is closed.)

### Scoped variables (declared on `.vs-radio`, never global)

| Var | Light | Dark |
|---|---|---|
| `--vs-radio-size` | `24px` /* component-locked */ | — |
| `--vs-radio-stroke` | `2px` /* component-locked, unselected */ | — |
| `--vs-radio-stroke-selected` | `2.67px` /* component-locked, source thickening */ | — |
| `--vs-radio-dot-size` | `13.33px` /* component-locked, exact source proportion */ | — |
| `--vs-radio-glyph-size` | `24px` /* component-locked, card-aspect payment glyph */ | — |
| `--vs-radio-disabled-fill` | `var(--vs-color-disabled-content)` | `var(--vs-gray-500)` |

### Warning token — `--vs-color-warning-line`

> **Warning Selector state — BUILT (`vs-radio--warning`).** Per Vince (June 24): the **border and labels** take the warning ink — `--vs-color-warning-line` = `#D54700` light / `#FCD72D` dark — with **no fill** (consistent with the stroke-only selected rule). The earlier source `#FFD5C0` / `#FCD72D@25%` *fills* are **not** used. Stroke width mirrors the selection state (1px resting / 2px selected); ring/dot keep their normal color. `--vs-color-warning-line` is a **new general semantic token** (added because no existing general token paired to `#D54700`/`#FCD72D` — only the tag-namespaced `--vs-color-tag-warning-border` did). **Confirmed by Vince (June 24):** token name `--vs-color-warning-line` approved; the semantic is **warning** (not error) — `vs-radio--warning` is correct.

## C4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Row | `vs-radio--row` | flex row: caption + bare ring | state matrices, list rows |
| Selector (labelled) | `vs-radio--labelled` | bordered selectable card (inset-shadow stroke, 16 padding, surface fill) | forms — payment / delivery / protection choices |
| Warning | `vs-radio--warning` (on `--labelled`) | stroke + label/desc/glyph take `--vs-color-warning-line`; no fill; price + ring/dot unchanged | consequence-carrying option (e.g. declining ticket protection) |
| Disabled | `vs-radio--disabled` (+ `disabled` on the native input) | disabled ring/dot + ink, `pointer-events: none` | locked options |
| Group | `vs-radio-group` | column stack, gap 12, `role="radiogroup"` | any set sharing a `name` |

**Composed-content combos (all on `--labelled`, all optional + independent):** glyph-only (`Visa 0101`) · price-only (`UPS Basic Delivery … $10.00`) · full composition (glyph + 2-line label + price + description) · plain (title + desc). See §C9 for exact markup.

> **Composed content — SHIPPED (July 6 2026).** The payment-card **glyph**, trailing **price**, and **description** slots are now built on `.vs-radio--labelled` (see §C2 anatomy + §C9 Reference CSS). All three are optional and compose with default · selected · warning-selected · disabled — no new states. Reuses `iconCardVisa` (Checkout) and adds `iconCardAmex` (full-color as-is). The description ink was corrected from `on-surface-3` → **`on-surface-2`** (source-faithful, `#474B5E`). The only still-optional extra is the top `✓ Label` chip, which composes the existing **Tag / chip** primitive (not re-specified here).
>
> **Source warning FILL still intentionally not used.** The source usage examples and Selector card show a peach `#FFD5C0` (light) / yellow-tint (dark) **fill** on the warning card. Per Vince (June 24) the warning Selector is **stroke + ink only, no fill** — that decision stands for the composed content too. The composed slots sit on the fill-less warning treatment.

## C5. States

Source has 3 explicit states. The 4th — **disabled + selected** — is extrapolated for real-world forms where a pre-selected option is locked (e.g., a tier the user can't change). Listed with that label in the spec so it's clear it's not source-derived.

| State | Ring stroke | Ring color | Dot | Press scale | Notes |
|---|---|---|---|---|---|
| **Unselected · Enabled** | 2 px | `--vs-color-on-surface` | hidden (opacity 0, scale 0.6) | 1 → 0.92 on `:active` | — |
| **Selected · Enabled** | 2.67 px (animated thickening) | `--vs-color-primary` | visible (opacity 1, scale 1) — primary fill | 1 → 0.92 on `:active` | Press scale fires on every tap, including already-selected — selection unchanged but visual feedback acknowledges the touch. |
| **Unselected · Disabled** | 2 px | `--vs-color-disabled-content` | hidden | suppressed | — |
| **Selected · Disabled** _(extrapolated)_ | 2.67 px | `--vs-radio-disabled-fill` | visible — `--vs-radio-disabled-fill` | suppressed | Light: solid #A0A2B3. Dark: solid #474B5E. |

`--vs-radio-disabled-fill` resolves per theme: light = `--vs-color-disabled-content`, dark = `--vs-gray-500`.

### Selector card states (on `--labelled`)

- **Resting:** 1px `--vs-color-outline` inset-shadow stroke on `--vs-color-surface`.
- **Selected:** stroke only — color → Cobalt, width 1px → 2px. No background or text change; no reflow (inset shadow).
- **Warning (`--warning`):** stroke + label/desc/glyph take `--vs-color-warning-line`; width mirrors selection (1px resting / 2px selected); ring/dot and **price** keep their normal color; **no fill**.
- **Disabled:** ring/dot per the table above; label/desc/price → `--vs-color-disabled-content`.

### Focus-visible (keyboard nav)

`.vs-radio__native:focus-visible + .vs-radio__box` gets a 2 px Cobalt outline at 2 px offset. Browser-native: arrow keys cycle group selection when focus is inside a radio group; Tab moves to the next form element (past the whole group).

### Group behavior — browser-native via `name`

Multiple `<input type="radio">` elements with the same `name` attribute form a group. Browser-native rules:

- Only one input in the group is checked at any time.
- Tapping an unchecked input checks it and unchecks the previously-checked sibling.
- Tapping an already-checked input does nothing (selection-wise). The press-scale still fires for tactile feedback.
- Arrow keys (↑↓←→) cycle selection when focus is inside the group.
- Tab leaves the entire group; doesn't tab between radios within it.

No JS group manager is needed for the primitive — wrap the group in `<div class="vs-radio-group" role="radiogroup" aria-labelledby="...">` for screen readers and let the browser handle the rest.

### Animation choreography

| Property | Token | Duration | Trigger |
|---|---|---|---|
| `border-color` (ring) | `--vs-duration-fast` (100 ms) | color flip | selection / disabled |
| `border-width` (ring, 2 ↔ 2.67) | `--vs-duration-base` (200 ms) | layout-shifting | selection |
| `transform: scale()` (ring, 1 ↔ 0.92) | `--vs-duration-fast` (100 ms) | press / release | every tap |
| `opacity` (dot, 0 ↔ 1) | `--vs-duration-base` (200 ms) | reveal | selection |
| `transform: scale()` (dot, 0.6 ↔ 1) | `--vs-duration-base` (200 ms) | reveal | selection |
| `background-color` (dot) | `--vs-duration-fast` (100 ms) | color flip | disabled selected |
| Easing for all | `--vs-ease-standard` (`cubic-bezier(0.2, 0, 0, 1)`) | — | — |

#### Why animate `border-width`

The 2 → 2.67 thickening is a layout-affecting transition (`border-width` triggers reflow of children if box-sizing is content-box). With `box-sizing: border-box` the outer dimension stays fixed at 24 × 24 and only the inner content area shrinks slightly during the thickening — the dot stays visually centered. The 200 ms medium duration gives the eye time to register the thickening as part of the selection signal.

#### Reduced motion

```css
@media (prefers-reduced-motion: reduce) {
  .vs-radio *,
  .vs-radio *::before,
  .vs-radio *::after {
    transition-duration: 0.01ms !important;
    transition-delay: 0ms !important;
  }
}
```

End-states still apply correctly; the transition between them is skipped.

### State priority — cascade order

```
/* 1. Default (unselected enabled) — base .vs-radio__box */
/* 2. Press scale — .vs-radio:active .vs-radio__box */
/* 3. Selected — .vs-radio__native:checked + .vs-radio__box */
/* 4. Focus-visible — .vs-radio__native:focus-visible + .vs-radio__box */
/* 5. Disabled — .vs-radio--disabled .vs-radio__box (wins, last) */
```

## C6. Rules — do / don't

- **The Selector stroke is an inset box-shadow, never a border** — width changes (1px ↔ 2px) must never reflow the row or make a list jump.
- **Selection reads via the stroke alone** — never add a background tint or text-color change on select (mirrors the ring's 2→2.67 thickening).
- **Warning = stroke + ink only, NO fill** — the source's peach/yellow-tint warning fills are intentionally rejected (Vince, June 24). Don't reintroduce them.
- **The price never takes the warning ink** — it stays `--vs-color-on-surface` (source-faithful).
- **`iconCardAmex` is a full-color brand mark — never recolored**; its fills are hardcoded in the asset. `iconCardVisa` is `currentColor` and follows the ink (navy → warning ink).
- **Description ink is `--vs-color-on-surface-2`** (source `#474B5E`) — corrected from `on-surface-3` July 6; don't regress.
- **A top "Label" chip composes the existing Tag/chip primitive** (`components-tags-chips.md`) — never re-spec a pill here.
- **Disabled needs both** the wrapper class and the `disabled` attribute (same rule as Checkbox §B6).
- **When NOT to use:** independent multi-select → Checkbox (PART B above); on/off setting → Switch (PART D below).
- Platform boundary: this spec is app-only; the web equivalent is `inputs.md` PART B Radio (web package).

## C7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Label (`.vs-radio__label`) | option name (e.g. payment method, delivery tier) | product/data copy (§C8) | in `.vs-radio__main`: `flex: 1 1 auto; min-width: 0` — long labels wrap in the left column while the price stays pinned top-right (source warning card) | required |
| Description (`.vs-radio__desc`) | supporting detail / consequence | product copy | wraps; no clamp specified — see findings log | optional — omit the element |
| Glyph (`.vs-radio__glyph`) | payment-card mark — `iconCardVisa` or `iconCardAmex` from the registry (`icons.md`) | data-driven by card brand | fixed 24px slot | optional — omit the element |
| Price (`.vs-radio__price`) | formatted amount (e.g. `$10.00`) | order/pricing data | `white-space: nowrap` — never wraps | optional — omit the element |
| Selected state | one per group | user input / default option | — | group may start unselected |
| Meta caption (`.vs-radio__meta`) | demo caption | contact-sheet state matrices only | `min-width: 160px` | demo-only slot |

No performer imagery in this component.

## C8. Copy & voice

- Reference examples render labels in sentence case ("Express delivery", "No, don't protect my ticket purchase."). No explicit case rule exists in the source — follow the reference examples.
- Payment labels = brand + last-4 ("Visa 0101", "American Express 4852").
- Prices render as `$X.XX` (two decimals) in the composed examples.
- A warning Selector's copy states the consequence plainly and lets the user own the choice ("No, don't protect my ticket purchase.") — direct, never alarmist.
- Generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know) — checkout copy stays plain, direct, and trustworthy.

## C9. Reference markup & CSS

### Row variant (state matrix)

```html
<label class="vs-radio vs-radio--row">
  <span class="vs-radio__meta">Tap to select</span>
  <input type="radio" name="example" class="vs-radio__native">
  <span class="vs-radio__box"><span class="vs-radio__dot"></span></span>
</label>
```

### Labelled composition (single radio with description)

```html
<label class="vs-radio vs-radio--labelled">
  <input type="radio" name="delivery-method" class="vs-radio__native">
  <span class="vs-radio__box"><span class="vs-radio__dot"></span></span>
  <div>
    <div class="vs-radio__label">Express delivery</div>
    <div class="vs-radio__desc">Arrives in 2 business days · $9.99</div>
  </div>
</label>
```

### Group (3 options, shared name)

```html
<div class="vs-radio-group" role="radiogroup" aria-labelledby="delivery-title">
  <span id="delivery-title" class="...">Delivery method</span>
  <label class="vs-radio vs-radio--labelled">
    <input type="radio" name="delivery-method" class="vs-radio__native">
    <span class="vs-radio__box"><span class="vs-radio__dot"></span></span>
    <div><div class="vs-radio__label">Standard</div>...</div>
  </label>
  <label class="vs-radio vs-radio--labelled">
    <input type="radio" name="delivery-method" class="vs-radio__native" checked>
    ...
  </label>
  <label class="vs-radio vs-radio--labelled">
    <input type="radio" name="delivery-method" class="vs-radio__native">
    ...
  </label>
</div>
```

### Composed Selector — glyph · price · description

Column 2 becomes `.vs-radio__content` (a flex column). The main row `.vs-radio__main` holds the optional leading glyph, the label, and the optional right-aligned price; `.vs-radio__desc` is the optional line beneath. Every slot is optional.

```html
<!-- Payment method: glyph + label (Visa — currentColor glyph) -->
<label class="vs-radio vs-radio--labelled">
  <input type="radio" name="pay" class="vs-radio__native" checked>
  <span class="vs-radio__box"><span class="vs-radio__dot"></span></span>
  <div class="vs-radio__content">
    <div class="vs-radio__main">
      <span class="vs-radio__glyph"><svg viewBox="0 0 24 24" aria-hidden="true"><!-- iconCardVisa --></svg></span>
      <span class="vs-radio__label">Visa 0101</span>
    </div>
  </div>
</label>

<!-- Amex — full-color brand mark, inlined as-is (viewBox 0 0 32 32) -->
<label class="vs-radio vs-radio--labelled">
  <input type="radio" name="pay" class="vs-radio__native">
  <span class="vs-radio__box"><span class="vs-radio__dot"></span></span>
  <div class="vs-radio__content">
    <div class="vs-radio__main">
      <span class="vs-radio__glyph"><svg viewBox="0 0 32 32" aria-hidden="true"><!-- iconCardAmex --></svg></span>
      <span class="vs-radio__label">American Express 4852</span>
    </div>
  </div>
</label>

<!-- Delivery option: label + trailing price (no glyph) -->
<label class="vs-radio vs-radio--labelled">
  <input type="radio" name="ship" class="vs-radio__native">
  <span class="vs-radio__box"><span class="vs-radio__dot"></span></span>
  <div class="vs-radio__content">
    <div class="vs-radio__main">
      <span class="vs-radio__label">UPS Basic Delivery</span>
      <span class="vs-radio__price">$10.00</span>
    </div>
  </div>
</label>

<!-- Warning + glyph + 2-line label + price + description (full composition) -->
<label class="vs-radio vs-radio--labelled vs-radio--warning">
  <input type="radio" name="protect" class="vs-radio__native" checked>
  <span class="vs-radio__box"><span class="vs-radio__dot"></span></span>
  <div class="vs-radio__content">
    <div class="vs-radio__main">
      <span class="vs-radio__glyph"><svg viewBox="0 0 24 24" aria-hidden="true"><!-- iconCardVisa --></svg></span>
      <span class="vs-radio__label">No, don’t protect my ticket purchase.</span>
      <span class="vs-radio__price">$10.00</span>
    </div>
    <div class="vs-radio__desc">This is a description.</div>
  </div>
</label>
```

The label is a `<span>` (inline flex item) here rather than the `<div>` used in the plain composition — either works; the `.vs-radio__main` flex row places glyph, label, and `margin-left:auto` price on one line.

### Disabled

Add `vs-radio--disabled` to the wrapper **and** `disabled` to the native input.

```html
<label class="vs-radio vs-radio--labelled vs-radio--disabled">
  <input type="radio" name="locked" class="vs-radio__native" disabled checked>
  <span class="vs-radio__box"><span class="vs-radio__dot"></span></span>
  <div>
    <div class="vs-radio__label">Account tier · Premium</div>
    <div class="vs-radio__desc">Managed by your organization admin</div>
  </div>
</label>
```

### Reference CSS

```css
/* Cascade: default < pressed < selected < focus-visible < disabled */

.vs-radio,
.vs-radio * { box-sizing: border-box; }

.vs-radio {
  cursor: pointer; user-select: none; -webkit-tap-highlight-color: transparent;
  font-family: var(--t-family);
  --vs-radio-size: 24px;                          /* component-locked */
  --vs-radio-stroke: 2px;                         /* component-locked, unselected */
  --vs-radio-stroke-selected: 2.67px;             /* component-locked, source thickening */
  --vs-radio-dot-size: 13.33px;                   /* component-locked, exact source proportion */
  --vs-radio-glyph-size: 24px;                    /* component-locked, card-aspect payment glyph */
  --vs-radio-disabled-fill: var(--vs-color-disabled-content);
}
[data-theme="dark"] .vs-radio { --vs-radio-disabled-fill: var(--vs-gray-500); }

.vs-radio--row {
  display: flex; align-items: center; gap: var(--vs-space-md);
}
/* Selector = bordered selectable card (source: Selector card).
   1px outline on surface; 16 padding all sides; ring→content gap 16.
   Box-sizing: border-box (set on .vs-radio *) keeps width:100% contained. */
.vs-radio--labelled {
  display: grid; grid-template-columns: var(--vs-radio-size) 1fr;
  gap: var(--vs-space-lg); align-items: center;        /* 16 — source ring→content */
  padding: var(--vs-space-lg);                          /* 16 all sides — source — CONSTANT */
  background: var(--vs-color-surface);                  /* white / #101435 — CONSTANT (no change on select) */
  border-radius: var(--vs-radius-xs);                /* 4 — source rx≈4 (confirmed by Vince) */
  /* Stroke is an INSET box-shadow, NOT a border, so changing its width never
     participates in layout — the row (and any list of rows) never reflows/jumps
     on select. Resting = 1px outline. */
  box-shadow: inset 0 0 0 1px var(--vs-color-outline);
  transition: box-shadow var(--vs-duration-fast) var(--vs-ease-standard);
}
/* Selected — STROKE ONLY: color → Cobalt, width 1px → 2px (inset shadow spread).
   No background/text change (mirrors the ring's own 2→2.67 thickening), no reflow.
   :has() targets the card because the native input is a hidden descendant. */
.vs-radio--labelled:has(.vs-radio__native:checked) {
  box-shadow: inset 0 0 0 2px var(--vs-color-primary);
}

/* Warning — the stroke + labels take the warning ink (no fill). Width mirrors
   the selection state (1px resting / 2px selected). Ring/dot keep their normal
   color — only "the border and labels receive these colors" (Vince). */
.vs-radio--labelled.vs-radio--warning {
  box-shadow: inset 0 0 0 1px var(--vs-color-warning-line);
}
.vs-radio--labelled.vs-radio--warning:has(.vs-radio__native:checked) {
  box-shadow: inset 0 0 0 2px var(--vs-color-warning-line);
}
.vs-radio--labelled.vs-radio--warning .vs-radio__label,
.vs-radio--labelled.vs-radio--warning .vs-radio__desc,
.vs-radio--labelled.vs-radio--warning .vs-radio__glyph {
  color: var(--vs-color-warning-line);                  /* #D54700 light / #FCD72D dark */
}
/* Price stays on-surface in warning (source-faithful) — NOT recolored. Amex glyph is
   a full-color brand mark: its fills are hardcoded in the asset, so the warning `color`
   above only affects the currentColor Visa glyph, never Amex. */

/* ── Composed content (source: usage examples) ──────────
   Column 2 is a composition slot: optional leading glyph + label + optional
   right-aligned price on .vs-radio__main, with an optional description below.
   All slots are OPTIONAL and inherit every state above. */
.vs-radio__content { display: flex; flex-direction: column; min-width: 0; }
.vs-radio__main {
  display: flex; align-items: flex-start;              /* top-align glyph/price to line 1 (source, 2-line label) */
  gap: var(--vs-space-sm);                             /* 8 — glyph → label */
}
/* Label fills the row so a long label wraps in the left column while the price
   stays pinned top-right (source warning card). Scoped to the main row — the plain
   composition's block label is unaffected. */
.vs-radio__main .vs-radio__label { flex: 1 1 auto; min-width: 0; }
.vs-radio__glyph {
  flex: 0 0 auto; display: inline-flex; align-items: center;
  color: var(--vs-color-on-surface);                   /* currentColor glyphs (Visa) follow the ink */
}
.vs-radio__glyph svg {
  width: var(--vs-radio-glyph-size); height: var(--vs-radio-glyph-size); display: block;
}
.vs-radio__price {
  margin-left: auto;                                   /* pushes price to the far right */
  padding-left: var(--vs-space-sm);                    /* min gap from label if it grows wide */
  font-size: var(--t-body-size); line-height: var(--t-body-lh);
  font-weight: var(--t-body-w-bold);
  color: var(--vs-color-on-surface); white-space: nowrap;
}
.vs-radio--disabled .vs-radio__price { color: var(--vs-color-disabled-content); }

.vs-radio-group {
  display: flex; flex-direction: column; gap: var(--vs-space-md);
}

.vs-radio__native {
  position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px;
  overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; border: 0;
}

.vs-radio__box {
  position: relative;
  width: var(--vs-radio-size); height: var(--vs-radio-size);
  flex: 0 0 var(--vs-radio-size);
  display: inline-flex; align-items: center; justify-content: center;
  background: transparent;
  border: var(--vs-radio-stroke) solid var(--vs-color-on-surface);
  border-radius: 50%;
  transition: border-color var(--vs-duration-fast)  var(--vs-ease-standard),
              border-width var(--vs-duration-base) var(--vs-ease-standard),
              transform    var(--vs-duration-fast)  var(--vs-ease-standard);
}
.vs-radio__dot {
  width: var(--vs-radio-dot-size); height: var(--vs-radio-dot-size);
  border-radius: 50%;
  background: var(--vs-color-primary);
  opacity: 0; transform: scale(0.6);
  transition: opacity   var(--vs-duration-base) var(--vs-ease-standard),
              transform var(--vs-duration-base) var(--vs-ease-standard),
              background-color var(--vs-duration-fast) var(--vs-ease-standard);
}

.vs-radio:active .vs-radio__box { transform: scale(0.92); }

.vs-radio__native:checked + .vs-radio__box {
  border-color: var(--vs-color-primary);
  border-width: var(--vs-radio-stroke-selected);
}
.vs-radio__native:checked + .vs-radio__box .vs-radio__dot { opacity: 1; transform: scale(1); }

.vs-radio__native:focus-visible + .vs-radio__box {
  outline: 2px solid var(--vs-color-primary);
  outline-offset: 2px;
}

.vs-radio--disabled { cursor: not-allowed; pointer-events: none; }
.vs-radio--disabled .vs-radio__box { border-color: var(--vs-color-disabled-content); }
.vs-radio--disabled .vs-radio__native:checked + .vs-radio__box { border-color: var(--vs-radio-disabled-fill); }
.vs-radio--disabled .vs-radio__native:checked + .vs-radio__box .vs-radio__dot { background: var(--vs-radio-disabled-fill); }

.vs-radio__meta {
  font-size: 13px;
  color: var(--vs-color-on-surface-2);
  min-width: 160px;
}

.vs-radio__label {
  font-size: var(--t-body-size); line-height: var(--t-body-lh);
  color: var(--vs-color-on-surface);
}
.vs-radio__desc {
  font-size: var(--t-minor-size); line-height: var(--t-minor-lh);
  color: var(--vs-color-on-surface-2);                  /* source #474B5E — secondary ink (was -3, corrected July 6) */
  margin-top: var(--vs-space-2xs);                      /* 2 — small gap below the main row */
}
.vs-radio--disabled .vs-radio__label,
.vs-radio--disabled .vs-radio__desc { color: var(--vs-color-disabled-content); }
```

### React Native parity

Mostly the same as Checkbox PART B. Specifics:

- Use `Pressable` as the wrapper.
- Group is managed by lifting `value` state up to the parent: each radio's `checked` is derived from `value === thisRadio.value`. On tap → `setValue(thisRadio.value)`.
- Animate ring `borderWidth` 2 ↔ 2.67 via `react-native-reanimated` `withTiming(targetWidth, { duration: 200, easing: Easing.bezier(0.2, 0, 0, 1) })`. Animate ring `borderColor` via the same library (color interpolation supported).
- Render the dot as a `View` with computed size 13.33; animate its `opacity` (0 ↔ 1) and `transform: [{ scale }]` (0.6 ↔ 1) over 200 ms.
- Accessibility: `accessibilityRole="radio"`, `accessibilityState={{ checked, disabled }}`, `accessibilityLabel`. Wrap the group with `accessibilityRole="radiogroup"` (RN 0.72+).

## C10. Accessibility

### Hidden native input pattern

Same as Checkbox. The native `<input type="radio">` is visually hidden but keyboard-focusable. The styled `<span class="vs-radio__box">` reads the native state via `:checked`, `:focus-visible`, `:disabled` pseudo-classes via adjacent-sibling combinator.

### Group ARIA

```html
<div class="vs-radio-group" role="radiogroup" aria-labelledby="delivery-group-title">
  <span id="delivery-group-title" ...>Delivery method</span>
  <label class="vs-radio vs-radio--labelled">
    <input type="radio" name="delivery-method" class="vs-radio__native">
    ...
  </label>
  ...
</div>
```

- `role="radiogroup"` tells AT this is a group.
- `aria-labelledby` (or `aria-label`) gives the group a name.
- Each `<input>` inherits its label from the surrounding `<label>` element.

### Touch target

Wrapper `<label>` is the full row / labelled-grid. WCAG 2.1 AA touch (44 × 44) is met by the row's natural height (multi-line labels easily exceed 44 px; single-line single-radio rows should pad to ≥ 44 px container height).

### Reduced motion

Honored via the reduced-motion media query in §C5.

## C11. Anti-drift contract

> **You may change:** content in the §C7 slots (label, desc, glyph brand, price, checked option), and variant/composition selection from §C4.
> **You may NOT change:** class names, DOM structure, token bindings, the stroke-only selection rule, the no-fill warning rule, the price-stays-dark rule, glyph recolor rules (Amex as-is / Visa currentColor), states, dimensions, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

## PART C — Open questions (flagged for Vince)

- **Glyph/price top-alignment on multi-line labels.** `.vs-radio__main` uses `align-items: flex-start` so the glyph and price top-align to line 1 of a 2-line label (source warning card), while the ring itself centers against the whole label block. Pending Vince's visual pass on the composed Selector — keep this flag until he confirms.

---

# PART D — SWITCH

## D1. Purpose & where used

Binary on/off control with **immediate effect** — settings that apply the moment they're toggled (push notifications, two-factor authentication, per the reference examples). Source covers the full ON × OFF × Enabled × Disabled crosstab across both themes. For a choice that submits with a form, use Checkbox (PART B above); for one-of-N, Radio (PART C above). Reuses the Checkbox state-layer halo recipe (§B5).

## D2. Anatomy

```
.vs-switch (label wrapper — the full tap target)
 ├─ label block (labelled variant: label LEFT — see below)
 ├─ .vs-switch__native        visually-hidden <input type="checkbox"> (source of truth)
 └─ .vs-switch__track         52 × 31 pill
     ├─ .vs-switch__state-layer   40 × 40 halo, centered on the thumb, slides with it
     └─ .vs-switch__thumb         27 × 27 round thumb, 2 px inset, 21 px travel
```

### `vs-switch--row` — caption + control row

For state-matrix demos. Layout: `display: flex; align-items: center; gap: 12px`. Caption left, switch right.

### `vs-switch--labelled` — label + control (label LEFT, switch RIGHT)

Material 3 convention: label sits on the left, switch on the right. Opposite of Checkbox / Radio where the control sits left. Layout: `display: grid; grid-template-columns: 1fr auto; gap: 12px; align-items: center`.

```
Order updates                                 [ ⚪___ ]
Push notifications for confirmations
```

The whole row is the tap target (the `<label>` element).

## D3. Dimensions & tokens

### Shipped dimensions vs. source

| Property | Source (SVG path) | Ship | Rationale |
|---|---|---|---|
| Track size | 52 × 31 (outer stroked bounds) | **52 × 31** (component-locked) | Source-faithful. Track height 31 = 1 px off the 8-grid; accepted for fidelity. Material 3's 52 × 32 is close but the source is the more authoritative reference. |
| Track radius | 14.5 px (effective pill) | **`border-radius: 9999px`** (pill) | Pill across the full ramp; the radius value itself is irrelevant once height < 2 × radius. |
| Thumb size | 27 × 27 round | **27 × 27** (component-locked) | Source-faithful odd number that yields a clean 2 px inset top/bottom against the 31 px track. |
| Thumb travel | x = 2 → 23 (21 px) | **21 px** (component-locked) | `track-w (52) − inset (2) − thumb (27) = 23` is the ON position; OFF is `inset (2)`. |
| Thumb drop shadow | `<feGaussianBlur stdDeviation="1">` @ 20 % opacity | **`--vs-elev-1`** | Source's 1 px-blur / 20 % alpha matches elev-1 closely. Token-driven so dark mode auto-flips to the `rgba(255,255,255,0.10)` dark-elevation shadow. |
| ON track (light) | `#5D50CB` (Indigo 400) | **`--vs-color-primary`** | Indigo → Cobalt rebrand (April 2026). Light = #1C6CDC, dark = #277CF4. |
| OFF track (light) | `#04092C` (dark navy) | **`--vs-color-on-surface`** | Theme-resolves. Light = dark navy, dark = white. The OFF track is the canvas-opposite so the thumb visually blends with the surface. |
| OFF thumb (light) | `#D3D3DC` (gray-200) | **`--vs-gray-200`** (light) / **`--vs-gray-500`** (dark) | Source-faithful in both themes. Thumb is a muted near-canvas tone. |
| ON thumb | `#FFFFFF` | **`--vs-white`** (both themes) | Source-faithful. |
| Halo (state-layer) | _not in source — added for parity with Checkbox_ | **40 × 40 round**, theme-resolved cobalt tint at 20 % / 30 % opacity (about-to-toggle-ON) or `--vs-dark-20` / `--vs-white-20` (about-to-toggle-OFF) | Same pattern as Checkbox PART B. See "State layer" in §D5. |
| Disabled wrapper | `<g opacity="0.5">` over inverted/colored children | **`opacity: 0.5` on track**, swap pattern on track/thumb | Spec-faithful per source. See "Why the OFF-disabled swap" in §D5. |

### Scoped variables (declared on `.vs-switch`, never global)

| Var | Light | Dark |
|---|---|---|
| `--vs-switch-track-w` | `52px` /* component-locked */ | — |
| `--vs-switch-track-h` | `31px` /* component-locked */ | — |
| `--vs-switch-thumb` | `27px` /* component-locked */ | — |
| `--vs-switch-thumb-inset` | `2px` /* component-locked */ | — |
| `--vs-switch-thumb-on-left` | `23px` (= track-w − inset − thumb) | — |
| `--vs-switch-halo` | `40px` /* component-locked */ | — |
| `--vs-switch-halo-off-x` | `15.5px` (= inset + thumb/2) | — |
| `--vs-switch-halo-on-x` | `36.5px` (= thumb-on-left + thumb/2) | — |
| `--vs-switch-thumb-off` | `var(--vs-gray-200)` | `var(--vs-gray-500)` |
| `--vs-switch-thumb-on-disabled` | `var(--vs-gray-400)` | `var(--vs-gray-300)` |
| `--vs-switch-state-layer-active` | `#003B9033` | `#75AAF64D` |
| `--vs-switch-state-layer-neutral` | `var(--vs-dark-20)` | `var(--vs-white-20)` |

## D4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Row | `vs-switch--row` | flex row: caption left, switch right | state matrices, demo rows |
| Labelled | `vs-switch--labelled` | grid `1fr auto`: label + description LEFT, switch RIGHT (Material 3 convention) | settings rows |
| Disabled | `vs-switch--disabled` (+ `disabled` on the native input) | disabled color pattern (§D5) + `opacity: 0.5` on track, halo suppressed | locked settings |

## D5. States

| State | Track | Thumb | Wrapper |
|---|---|---|---|
| **OFF · Enabled** | `--vs-color-on-surface` (dark-navy light / white dark) | `--vs-gray-200` light / `--vs-gray-500` dark | full opacity |
| **ON · Enabled** | `--vs-color-primary` (cobalt-450 light / cobalt-400 dark) | `--vs-white` (both themes) | full opacity |
| **OFF · Disabled** | `--vs-gray-200` light / `--vs-gray-500` dark _(= enabled OFF thumb)_ | `--vs-color-on-surface` _(= enabled OFF track — colors SWAP)_ | `opacity: 0.5` |
| **ON · Disabled** | `--vs-color-primary` _(unchanged from enabled)_ | `--vs-gray-400` light / `--vs-gray-300` dark _(darkened from enabled white)_ | `opacity: 0.5` |

### Why the OFF-disabled swap

The source disabled-OFF SVGs literally render the track in what was the enabled-OFF thumb color and the thumb in what was the enabled-OFF track color, wrapped in `<g opacity="0.5">`. This isn't a rendering accident — it's how the source defines the disabled OFF look. Replicated to spec.

### Focus-visible (keyboard nav)

`.vs-switch:has(.vs-switch__native:focus-visible) .vs-switch__track` gets a 2 px Cobalt outline at 2 px offset.

### State layer (tap halo)

Same pattern as Checkbox PART B. A 40 × 40 circle centered on the thumb appears while pressing and follows the thumb if the press continues across a toggle.

#### Geometry

- Size: 40 × 40 px (1.48 × track height). Component-locked.
- Position: centered on the thumb. OFF: `left = inset + thumb/2 = 15.5 px`. ON: `left = thumb-on-left + thumb/2 = 36.5 px`. Slides 21 px alongside the thumb.
- z-stack: behind the thumb (DOM order — state-layer first, thumb second).

#### Colors — theme-resolved

| Direction | Light | Dark |
|---|---|---|
| About to **turn ON** (input unchecked, pressed) | `cobalt-600 @ 20 %` (`#003B9033`) | `cobalt-300 @ 30 %` (`#75AAF64D`) |
| About to **turn OFF** (input checked, pressed) | `--vs-dark-20` (`#04092C33`) | `--vs-white-20` (`#FFFFFF33`) |

Light = darker base over white canvas; Dark = lighter base over dark canvas (higher opacity to match the neutral halo's perceptual weight). Same recess-away-from-canvas principle as Checkbox.

#### Lifecycle

| Event | Halo |
|---|---|
| Idle | `opacity: 0` |
| `:active` (press) | `opacity: 1`, color reactive to current `:checked` state |
| Press ends → toggle | halo fades; thumb + halo both slide to the new position |
| Disabled wrapper | `display: none` regardless of press |

### Animation choreography

| Property | Token | Duration | Trigger |
|---|---|---|---|
| Thumb `left` (slide 2 ↔ 23) | `--vs-duration-base` (200 ms) | layout-shifting | toggle |
| Halo `left` (follows thumb) | `--vs-duration-base` (200 ms) | layout-shifting | toggle |
| Track `background-color` | `--vs-duration-fast` (100 ms) | color flip | toggle |
| Thumb `background-color` | `--vs-duration-fast` (100 ms) | color flip | toggle (OFF→ON thumb shift) |
| Thumb `transform: scale()` (1 ↔ 0.92) | `--vs-duration-fast` (100 ms) | tactile | press / release |
| Halo `opacity` (0 ↔ 1) | `--vs-duration-fast` (100 ms) | reveal | press / release |
| Halo `background-color` | `--vs-duration-fast` (100 ms) | color flip | reacts to `:has(:checked)` after toggle |
| Track `opacity` (disabled) | `--vs-duration-fast` (100 ms) | dim | disabled state change |
| Easing for all | `--vs-ease-standard` (`cubic-bezier(0.2, 0, 0, 1)`) | — | — |

#### Why `left` not `transform: translateX()` for the slide

`transform` is GPU-accelerated and is the usual recommendation for slides. But the thumb already uses `transform: translateY(-50%)` for vertical centering, and the press scale adds `scale(0.92)` to that same transform. Layering a horizontal translate on top would require composing all three (vertical, horizontal, scale) under a single transition. Using `left` for the horizontal slide decouples it from the press scale, which lets the slide use `--vs-duration-base` (200 ms) while the press uses `--vs-duration-fast` (100 ms). For a single small element on press, the perf delta is negligible.

#### Reduced motion

```css
@media (prefers-reduced-motion: reduce) {
  .vs-switch *,
  .vs-switch *::before,
  .vs-switch *::after {
    transition-duration: 0.01ms !important;
    transition-delay: 0ms !important;
  }
}
```

### State priority — cascade order

```
/* 1. Default OFF — base .vs-switch__track / __thumb */
/* 2. Press scale + state-layer reveal — .vs-switch:active */
/* 3. ON — .vs-switch:has(.vs-switch__native:checked) ... */
/* 4. Focus-visible — .vs-switch:has(.vs-switch__native:focus-visible) ... */
/* 5. Disabled (default = OFF disabled, with swap) */
/* 6. Disabled + ON (override: keep primary track, darken thumb) */
```

Source order matters between #5 and #6 — disabled+ON is more specific so it wins for ON-disabled. The wrapper `opacity: 0.5` on #5 also carries through to disabled+ON.

## D6. Rules — do / don't

- **Preserve the OFF-disabled color SWAP** — it's the source's definition of disabled OFF, not a bug. Never "fix" it to a simple dim.
- **Disabled needs both** the wrapper class and the `disabled` attribute (same rule as Checkbox §B6).
- **Label LEFT, switch RIGHT** in the labelled composition — opposite of Checkbox/Radio; don't mirror it.
- **The halo is the PART B recipe** — same geometry, colors, direction-of-travel logic; don't fork it.
- **Switch = immediate effect.** A choice that submits with a form belongs to Checkbox (PART B above).
- Standalone switches (no label row) must be wrapped to a ≥ 44 px tap zone (§D10).
- Platform boundary: this spec is app-only; the web equivalent is `inputs.md` PART B Switch (web package).

## D7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Label (`.vs-switch__label`) | setting name | product copy (§D8) | wraps; no clamp specified — see findings log | required in the labelled composition |
| Description (`.vs-switch__desc`) | what the setting does | product copy | wraps; no clamp specified | optional — omit the element |
| Checked state | boolean | persisted user setting | — | product default |
| Meta caption (`.vs-switch__meta`) | demo caption | contact-sheet state matrices only | `min-width: 160px` | demo-only slot |

No performer imagery in this component.

## D8. Copy & voice

- Reference examples render labels as short sentence-case noun phrases naming the setting ("Order updates", "Two-factor authentication"); descriptions state the effect plainly ("Push notifications for confirmations and delivery", "Required by your organization"). No explicit case rule exists in the source — follow the reference examples.
- Generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know) — settings copy stays plain, direct, and trustworthy.

## D9. Reference markup & CSS

### Row variant (state matrix)

```html
<label class="vs-switch vs-switch--row">
  <span class="vs-switch__meta">Tap to toggle</span>
  <input type="checkbox" class="vs-switch__native">
  <span class="vs-switch__track">
    <span class="vs-switch__state-layer" aria-hidden="true"></span>
    <span class="vs-switch__thumb"></span>
  </span>
</label>
```

### Labelled composition (label left, switch right)

```html
<label class="vs-switch vs-switch--labelled">
  <div>
    <div class="vs-switch__label">Order updates</div>
    <div class="vs-switch__desc">Push notifications for confirmations and delivery</div>
  </div>
  <input type="checkbox" class="vs-switch__native" checked>
  <span class="vs-switch__track">
    <span class="vs-switch__state-layer" aria-hidden="true"></span>
    <span class="vs-switch__thumb"></span>
  </span>
</label>
```

### Disabled

Add `vs-switch--disabled` to the wrapper AND `disabled` to the native input.

```html
<label class="vs-switch vs-switch--labelled vs-switch--disabled">
  <div>
    <div class="vs-switch__label">Two-factor authentication</div>
    <div class="vs-switch__desc">Required by your organization</div>
  </div>
  <input type="checkbox" class="vs-switch__native" disabled checked>
  <span class="vs-switch__track">
    <span class="vs-switch__state-layer" aria-hidden="true"></span>
    <span class="vs-switch__thumb"></span>
  </span>
</label>
```

### Reference CSS

```css
/* Cascade: default OFF < pressed (+ halo) < ON < focus-visible < disabled < disabled+ON */

.vs-switch,
.vs-switch * { box-sizing: border-box; }

.vs-switch {
  cursor: pointer; user-select: none; -webkit-tap-highlight-color: transparent;
  font-family: var(--t-family);
  --vs-switch-track-w: 52px;                      /* component-locked */
  --vs-switch-track-h: 31px;                      /* component-locked */
  --vs-switch-thumb: 27px;                        /* component-locked */
  --vs-switch-thumb-inset: 2px;                   /* component-locked */
  --vs-switch-thumb-on-left: 23px;                /* = track-w − inset − thumb */
  --vs-switch-halo: 40px;                         /* component-locked */
  --vs-switch-halo-off-x: 15.5px;                 /* = inset + thumb/2 */
  --vs-switch-halo-on-x: 36.5px;                  /* = thumb-on-left + thumb/2 */
  --vs-switch-thumb-off: var(--vs-gray-200);
  --vs-switch-thumb-on-disabled: var(--vs-gray-400);
  --vs-switch-state-layer-active: #003B9033;
  --vs-switch-state-layer-neutral: var(--vs-dark-20);
}
[data-theme="dark"] .vs-switch {
  --vs-switch-thumb-off: var(--vs-gray-500);
  --vs-switch-thumb-on-disabled: var(--vs-gray-300);
  --vs-switch-state-layer-active: #75AAF64D;
  --vs-switch-state-layer-neutral: var(--vs-white-20);
}

.vs-switch--row { display: flex; align-items: center; gap: var(--vs-space-md); }
/* Material 3 convention: label LEFT, switch RIGHT. */
.vs-switch--labelled {
  display: grid; grid-template-columns: 1fr auto;
  gap: var(--vs-space-md); align-items: center;
}

.vs-switch__native {
  position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px;
  overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; border: 0;
}

.vs-switch__track {
  position: relative;
  width: var(--vs-switch-track-w); height: var(--vs-switch-track-h);
  flex: 0 0 var(--vs-switch-track-w);
  border-radius: 9999px;
  background: var(--vs-color-on-surface);
  transition: background-color var(--vs-duration-fast) var(--vs-ease-standard),
              opacity          var(--vs-duration-fast) var(--vs-ease-standard);
}

.vs-switch__state-layer {
  position: absolute;
  width: var(--vs-switch-halo); height: var(--vs-switch-halo);
  top: 50%; left: var(--vs-switch-halo-off-x);
  transform: translate(-50%, -50%);
  border-radius: 50%;
  background: var(--vs-switch-state-layer-active);
  opacity: 0;
  pointer-events: none;
  transition: opacity          var(--vs-duration-fast)  var(--vs-ease-standard),
              left             var(--vs-duration-base) var(--vs-ease-standard),
              background-color var(--vs-duration-fast)  var(--vs-ease-standard);
}

.vs-switch__thumb {
  position: absolute;
  width: var(--vs-switch-thumb); height: var(--vs-switch-thumb);
  top: 50%; left: var(--vs-switch-thumb-inset);
  transform: translateY(-50%);
  border-radius: 50%;
  background: var(--vs-switch-thumb-off);
  box-shadow: var(--vs-elev-1);
  transition: left             var(--vs-duration-base) var(--vs-ease-standard),
              background-color var(--vs-duration-fast)  var(--vs-ease-standard),
              transform        var(--vs-duration-fast)  var(--vs-ease-standard);
}

.vs-switch:active .vs-switch__thumb { transform: translateY(-50%) scale(0.92); }
.vs-switch:active .vs-switch__state-layer { opacity: 1; }

/* ON enabled */
.vs-switch:has(.vs-switch__native:checked) .vs-switch__track { background: var(--vs-color-primary); }
.vs-switch:has(.vs-switch__native:checked) .vs-switch__thumb {
  left: var(--vs-switch-thumb-on-left);
  background: var(--vs-white);
}
.vs-switch:has(.vs-switch__native:checked) .vs-switch__state-layer {
  left: var(--vs-switch-halo-on-x);
  background: var(--vs-switch-state-layer-neutral);
}

/* Focus-visible */
.vs-switch:has(.vs-switch__native:focus-visible) .vs-switch__track {
  outline: 2px solid var(--vs-color-primary);
  outline-offset: 2px;
}

/* Disabled — default = OFF disabled: SWAP colors + opacity 0.5 */
.vs-switch--disabled { cursor: not-allowed; pointer-events: none; }
.vs-switch--disabled .vs-switch__track {
  background: var(--vs-switch-thumb-off);
  opacity: 0.5;
}
.vs-switch--disabled .vs-switch__thumb {
  background: var(--vs-color-on-surface);
}
/* Disabled + ON: track stays primary, thumb darkens. Opacity 0.5 carried from rule above. */
.vs-switch--disabled:has(.vs-switch__native:checked) .vs-switch__track { background: var(--vs-color-primary); }
.vs-switch--disabled:has(.vs-switch__native:checked) .vs-switch__thumb { background: var(--vs-switch-thumb-on-disabled); }
.vs-switch--disabled .vs-switch__state-layer { display: none; }

/* Labelled composition text */
.vs-switch__label {
  font-size: var(--t-body-size); line-height: var(--t-body-lh);
  color: var(--vs-color-on-surface);
}
.vs-switch__desc {
  font-size: var(--t-minor-size); line-height: var(--t-minor-lh);
  color: var(--vs-color-on-surface-3);
  margin-top: 2px;                                /* component-locked */
}
.vs-switch--disabled .vs-switch__label,
.vs-switch--disabled .vs-switch__desc { color: var(--vs-color-disabled-content); }

.vs-switch__meta {
  font-size: 13px;
  color: var(--vs-color-on-surface-2);
  min-width: 160px;
}
```

### React Native parity

- `Pressable` as wrapper.
- Animate thumb `left` (via `useAnimatedStyle` / `react-native-reanimated`) `2 → 23 → 2` with `withTiming(target, { duration: 200, easing: Easing.bezier(0.2, 0, 0, 1) })`.
- Animate track `backgroundColor` via `useAnimatedStyle` color interpolation (100 ms).
- Animate thumb `transform: [{ scale }]` 1 ↔ 0.92 on `onPressIn` / `onPressOut` (100 ms).
- Halo: `View` positioned absolutely behind the thumb. Animate `opacity` + `left` per the same tokens.
- Accessibility: `accessibilityRole="switch"`, `accessibilityState={{ checked, disabled }}`, `accessibilityLabel`.

## D10. Accessibility

### Hidden native input pattern

Native `<input type="checkbox">` is visually hidden but keyboard-focusable. Tab focuses, Space toggles. Adjacent-state CSS via `.vs-switch:has(.vs-switch__native:checked)` (the `__track` wrapper hosts both halo and thumb so adjacency selectors traverse it).

### Why `<input type="checkbox">` and not `<input type="switch">`

There is no native `<input type="switch">`. The switch is semantically a binary on/off control — `type="checkbox"` is the conventional HTML primitive. Screen readers announce "switch, on/off" when the wrapper has `role="switch"`; without that role, AT announces "checkbox, checked/unchecked" — both convey the binary state. If you need the explicit switch role, add `role="switch"` and `aria-checked` to the wrapper:

```html
<label class="vs-switch" role="switch" aria-checked="false">
  <input type="checkbox" class="vs-switch__native">
  ...
</label>
```

### Touch target

The track is 52 × 31 — below the WCAG 2.1 AA 44 × 44 minimum on its own. The wrapping `<label>` is the tap target; in row + labelled compositions the row height meets or exceeds 44 px naturally. Standalone switches should be wrapped in a container with `min-height: 44px` or `padding: 8px` to bring the tap zone to spec.

### Reduced motion

Honored via the reduced-motion media query in §D5.

## D11. Anti-drift contract

> **You may change:** content in the §D7 slots, and wrapper-variant selection from §D4.
> **You may NOT change:** class names, DOM structure, token bindings, the state matrix (incl. the OFF-disabled color swap), the halo recipe, dimensions (52 × 31 / 27 / 21 travel), the label-left convention, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART E — SLIDER / RANGE

## E1. Purpose & where used

A horizontal value picker — a single thumb for one value, or two thumbs (`--range`) for a min/max band. First consumer: the Production Page **Filters Panel** "Price Per Ticket" range (`components-filters-panel.md`), composed as the **Price range lockup** (`.vs-price-slider`, below in this PART) — a range slider linked two-way to two outlined Min/Max inputs (PART A).

## E2. Anatomy

| Part | Class | Notes |
|---|---|---|
| Strip | `.vs-slider` (+ `.vs-slider--range`) | `position: relative`, 32px tall, `touch-action: none` |
| Inactive track | `.vs-slider__track` | full-width 8px pill, `--vs-color-outline` |
| Active fill | `.vs-slider__fill` | 8px pill, `--vs-color-primary`; single = 0→thumb, range = low→high |
| Thumb(s) | `.vs-slider__thumb` | 32px navy + 3px Cobalt ring; `role="slider"`, `tabindex="0"`, `aria-valuemin/max/now` |

### Price range lockup (`.vs-price-slider`) — layout

The common price-filter pattern — a **range slider linked two-way to two outlined Min/Max inputs**. Composes `.vs-slider--range` + `.vs-input--outlined` (PART A).

- Full-width range slider on top; the **slider row gets `--vs-space-lg` (16) side padding** so the end thumbs (translateX −50%) clear the container edge.
- Below, two **equal-width** outlined inputs (`Minimum` / `Maximum`) with an **`--vs-space-lg` (16) gap**, ~16px under the slider. Source input box ≈ 162.5 × 55 (≈56), radius ~4, border `#474B5E`.

## E3. Dimensions & tokens

### Source geometry → tokens

| Source | Value | Token / resolution |
|---|---|---|
| Track (`<rect h=8 rx=4>`) | **8px**, fully rounded | `height: 8px`, `--vs-radius-full` |
| Thumb (`<circle r=16.5>`) | **32px** circle | `32px` (component-locked) |
| Thumb fill (`#04092C` light / `white` dark) | navy → white knob | `--vs-color-on-surface` (inverts with theme — navy on light, white on dark; no override) |
| Thumb ring (`stroke #5D50CB`, `stroke-width 3`) | 3px indigo → Cobalt | `3px solid --vs-color-primary` (Indigo→Cobalt rebrand) |
| Active track (`#5D50CB`) | Cobalt fill | `--vs-color-primary` |
| Inactive track (`#04092C` @ 50% = `--vs-dark-50`) | translucent navy | **build uses `--vs-color-outline`** (semantic track gray, theme-resolves) — see flag |

> **Inactive-track flag.** Source light track is the darker translucent navy `--vs-dark-50` (#04092C @ 50%). The build uses `--vs-color-outline` (the semantic track/divider gray, `#D3D3DC` light / white-30 dark) for cross-theme legibility and consistency. Switch to `--vs-dark-50` (+ a dark override) if Vince wants the heavier source track.

## E4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Single (default) | `vs-slider` | one thumb; fill runs 0 → thumb | one value (e.g. quantity, volume) |
| Range | `vs-slider--range` | two thumbs; fill runs low → high; thumbs clamp `low ≤ high` | min/max band (e.g. price) |
| Disabled | `vs-slider--disabled` | disabled tokens on track/fill/thumb; `pointer-events: none`, thumbs `tabindex="-1"` + `aria-disabled="true"` — extrapolated (not in source) | locked filter |
| Price range lockup | `.vs-price-slider` (composition) | `--range` slider linked two-way to two outlined Min/Max inputs (PART A) | price filters |

## E5. States

| State | Treatment |
|---|---|
| Default | navy thumb + Cobalt ring; Cobalt fill |
| Grab / drag | `cursor: grab` → `grabbing` |
| Focus-visible | 2px `--vs-color-outline-focus` ring, offset 2px |
| Disabled (`.vs-slider--disabled`; not in source) | thumb + active fill `--vs-color-disabled-content`, inactive track + thumb ring `--vs-color-disabled-border`; `pointer-events: none`, thumbs `tabindex="-1"` + `aria-disabled="true"` — extrapolated. See CSS in §E9. |

### Interaction

- **Pointer:** `pointerdown` on a thumb captures the pointer; `pointermove` maps cursor x within the track to a value; range thumbs clamp `low ≤ high`.
- **Keyboard:** focus a thumb, **← / ↓** decrement, **→ / ↑** increment (1% step); updates `aria-valuenow`.
- Position is `%`-based (no pixel measurement), so it renders correctly even in a hidden panel.

### Price lockup — two-way linkage

- **Thumb → input:** dragging fires a `vssliderchange` event; the matching input shows the formatted value (`$27`; `$4,500+` once the high thumb hits max).
- **Input → thumb:** editing an input (`change`) parses the number and drives the thumb via the slider's exposed `_setThumb`; range still clamps `low ≤ high`.
- Values format with thousands separators; the max value gets a trailing `+`.

## E6. Rules — do / don't

- **Position is %-based** — never measure pixels to place thumbs/fill; this is what keeps the slider correct inside hidden panels.
- **Thumb fill binds `--vs-color-on-surface`** and inverts with the theme (navy knob light / WHITE knob dark, source-faithful both themes) — no dark override; don't pin it navy.
- **Inactive track stays `--vs-color-outline`** unless Vince opts into the heavier source `--vs-dark-50` (see §E3 flag) — don't switch silently.
- **Range thumbs clamp `low ≤ high`** — in both drag and input-driven updates.
- **In the Price lockup, the slider row keeps its 16px side padding** so end thumbs clear the container edge.
- **When NOT to use:** a small set of discrete choices → chips (`components-tags-chips.md`) or Radio (PART C above).
- Platform boundary: this spec is app-only; the web equivalent is `inputs.md` PART B Slider (web package).

## E7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| `min` / `max` bounds | numeric range (e.g. `data-min="27" data-max="4500"`) | product/pricing data | — | required |
| Thumb value(s) | current value / low+high pair | user input, clamped into bounds; range clamps `low ≤ high` | — | initial data attributes |
| `aria-valuenow` | mirrors thumb value | updated on drag + keyboard | — | required per thumb |
| Lockup input values | formatted price strings (`$27`, `$4,500+`) | two-way linkage (§E5) — thousands separators, trailing `+` at max | `inputmode="numeric"` | initial `value` attribute |

No performer imagery in this component.

## E8. Copy & voice

- The slider itself renders no text. Per-thumb `aria-label`s in a range: "Minimum price" / "Maximum price".
- Lockup input labels: "Minimum" / "Maximum" — Title Case nouns per the PART A label rule.
- Values format as `$27` / `$4,500+` — thousands separators; the max value gets a trailing `+`.
- Generated copy follows `shared/brand-guidelines.md` Voice & Tone.

## E9. Reference markup & CSS

### Slider CSS (as shipped — token-bound)

```css
.vs-slider { position: relative; height: 32px; display: flex; align-items: center; width: 100%; touch-action: none; }
.vs-slider__track { position: absolute; left: 0; right: 0; height: 8px; border-radius: var(--vs-radius-full); background: var(--vs-color-outline); }
.vs-slider__fill  { position: absolute; height: 8px; border-radius: var(--vs-radius-full); background: var(--vs-color-primary); }
.vs-slider__thumb {
  position: absolute; top: 50%; width: 32px; height: 32px; transform: translate(-50%, -50%);
  border-radius: var(--vs-radius-full); background: var(--vs-color-on-surface);
  border: 3px solid var(--vs-color-primary); box-sizing: border-box; cursor: grab; touch-action: none;
}
.vs-slider__thumb:active { cursor: grabbing; }
.vs-slider__thumb:focus-visible { outline: 2px solid var(--vs-color-outline-focus); outline-offset: 2px; }
/* thumb fill = --vs-color-on-surface inverts with theme: navy (#04092C) on light, white on dark — matches source both themes, no override */

/* ── Disabled — extrapolated (not in source); token-driven, reduced emphasis + non-interactive ── */
.vs-slider--disabled { pointer-events: none; }
.vs-slider--disabled .vs-slider__track { background: var(--vs-color-disabled-border); }
.vs-slider--disabled .vs-slider__fill  { background: var(--vs-color-disabled-content); }
.vs-slider--disabled .vs-slider__thumb {
  background: var(--vs-color-disabled-content);
  border-color: var(--vs-color-disabled-border);
  cursor: not-allowed;
}
.vs-slider--disabled .vs-slider__thumb:focus-visible { outline: none; }   /* not focusable when disabled */
/* Thumbs also carry aria-disabled="true" + tabindex="-1" so AT skips them; see Accessibility. */
```

### Price range lockup CSS

```css
.vs-price-slider { display: flex; flex-direction: column; gap: var(--vs-space-lg); }
.vs-price-slider__track-row { padding: 0 var(--vs-space-lg); }   /* thumb-radius clearance */
.vs-price-slider__inputs { display: flex; gap: var(--vs-space-lg); }
.vs-price-slider__inputs > .vs-input { flex: 1 1 0; min-width: 0; }
```

### Price range lockup markup

```html
<div class="vs-price-slider">
  <div class="vs-price-slider__track-row">
    <div class="vs-slider vs-slider--range" data-min="27" data-max="4500"> … two thumbs … </div>
  </div>
  <div class="vs-price-slider__inputs">
    <div class="vs-input vs-input--outlined" data-live>
      <div class="vs-input__field"><div class="vs-input__center">
        <span class="vs-input__label">Minimum</span>
        <input class="vs-input__value" data-price-input="low" value="$27" inputmode="numeric">
      </div></div>
    </div>
    <div class="vs-input vs-input--outlined" data-live> … Maximum · data-price-input="high" … </div>
  </div>
</div>
```

### React Native parity

- `react-native-reanimated` + `react-native-gesture-handler` `PanGestureHandler` per thumb; or `@react-native-community/slider` (single) / a range slider lib, styled to these tokens.
- Thumb 32 / ring 3px Cobalt / track 8px; `accessibilityRole="adjustable"`, `accessibilityValue={{ min, max, now }}`.

## E10. Accessibility

- Each thumb is `role="slider"` with `aria-valuemin` / `aria-valuemax` / `aria-valuenow` (+ `aria-label` per thumb in a range, e.g. "Minimum price" / "Maximum price").
- Full keyboard operation; visible focus ring inside the thumb edge.
- Disabled thumbs carry `aria-disabled="true"` + `tabindex="-1"` so AT skips them.
- Price lockup: inputs are real `<input inputmode="numeric">` with the outlined floating label; editing one moves the matching thumb.

## E11. Anti-drift contract

> **You may change:** content in the §E7 slots (bounds, values, formatted strings), and variant selection from §E4.
> **You may NOT change:** class names, DOM structure, token bindings (incl. the theme-inverting thumb and the `--vs-color-outline` inactive track), dimensions (8px track / 32px thumb / 3px ring), the %-based positioning, the `low ≤ high` clamp, or the two-way lockup linkage — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

## PART E — Open questions (flagged for Vince)

- **Inactive track token.** Build uses `--vs-color-outline`; source is the heavier `--vs-dark-50`. Standing flag (§E3) — switch only on Vince's call.

---

## Changelog

- **Phase-2 restructure (July 6 2026)** — poured into the component template per PART (A–E). Layout only — zero value changes. Starting Point provenance stripped to the repo ledger.
- **Selector composed content (July 6 2026)** — glyph / price / description slots shipped on `.vs-radio--labelled`; `iconCardAmex` added (full-color as-is); description ink corrected `on-surface-3` → `on-surface-2`.
- **v1.0 (June 24 2026)** — New primitive (PART E), built for the Production Page Filters Panel. Single + dual-handle range; source-faithful 8px track / 32px navy thumb / 3px Cobalt ring; Indigo→Cobalt applied; inactive track on `--vs-color-outline` (flagged vs source `--vs-dark-50`). Thumb fill = `--vs-color-on-surface` (inverts: navy light / white dark, source-faithful both themes).
- **v1.0 (June 24 2026)** — Added the **Price range lockup** (`.vs-price-slider`): range slider linked two-way to outlined Min/Max inputs.
- **v1.0 (May–June 2026)** — PARTs A–D: Text Input + Helper Text, Checkbox, Radio/Selector, Switch fully specified.
