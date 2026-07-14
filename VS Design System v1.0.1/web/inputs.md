# Inputs (Web) — Text Field · Text Area · Checkbox · Radio · Switch · Slider · Toggle Button · Segmented Toggle

**Platform:** WEB · **Category:** Components (form-input primitives)
**Status:** SOLIDIFIED — v1.5 (July 7 2026 — Radio selected inner dot matched to the canonical Radio spec: dot Ø = 50% of the OUTER ring Ø, `calc(var(--rd-size)/2)` → 10px/20 · 8px/16; the old `%`-sized dot rendered 8px/6px — Superseded) · v1.4 (July 7 2026 — Vince visual pass, round 2: 48px is THE standard Text Field height, Small demoted to exception-only; password reveal = app-parity icon-only glyph swap, outline eyes, no Show/Hide text) · v1.3 (July 7 2026) Part A Text Field RESTORED to the canonical "Text Field" Figma export + pre-July-7 rendering (Vince) · v1.2 same-day rulings: Switch geometry · Toggle Button / Segmented Toggle new canon · Phase-2 restructure July 6 2026 (layout only)
**Demo:** `vs-web-contact-sheet.html` → Form Controls tab → Text Field · Text Field — Patterns · Checkbox · Radio Button · Switch · Toggle Button · Segmented Toggle · Slider sections
**Composes:** — (base primitives). Field errors pair with the Field Error pattern (`messaging.md`); search-style entry routes to the Search Bar (`components-navigation.md`)
**Composed by:** checkout forms, account settings, filter panels, preference/settings surfaces — any form on the web platform

> The form-input primitive family: everything a user types, checks, selects, toggles, or slides. It is NOT search (Search Bar, `components-navigation.md`), not one-of-N content navigation (Tabs, `components-navigation.md`), and not multi-select filtering (Filter Chips, `chips-and-filter-row.md`) — Part E below carries the cross-primitive decision rules.

**Version history**
- **1.4 — July 7 2026 (Vince visual pass, round 2)** — Part A only. **(a) 48px is THE standard Text Field height — period.** The "Medium" size framing is dropped (it implied a size choice; it's just the Text Field). `--sm` (32px) stays documented but is demoted to **exception-only** — Vince: "We don't use small text fields — call in only if essential for something to work well." The "Medium vs Small" co-equal guidance → Superseded values. **(b) Password show/hide now works exactly like mobile** (mirrors the app pattern, `components-inputs.md` Part A — app package): a **single icon-only trailing toggle that swaps glyphs — one eye at a time, no visible Show/Hide text.** Masked state shows the **outlined `iconEyeView`** (the reveal affordance); revealed state shows `iconEyeOff`; **never the filled `iconEye`** (reserved for live-urgency states per `shared/icons.md`). `aria-label` ("Show password"/"Hide password") + `aria-pressed` carry the action and state. The `.vs-field__trailing--reveal` glyph-plus-text button → Superseded values.
- **1.3 — July 7 2026 (Text Field restore — Vince: "it looks all wrong now; we had it right before")** — Part A re-measured 1:1 from the canonical "Text Field" Figma export (July 7 2026 upload) and cross-checked against the pre-July-7 archive rendering; the same-day drifted reading → Superseded values. Canon: **floating label notched into the top border** is the base `.vs-field` pattern (resting at the value position when empty; floated ink stays on-surface — no Cobalt on focus) · **Medium 48px + Small 32px** (`--sm`) · **1px border in EVERY state — color-only changes** · radius `--vs-radius-xs` (4px) · text inset `--vs-space-md` (12px) · **Success state added** (`--success`, `--vs-color-success` border/label/helper) · hover = border → `--vs-color-on-surface`, **border-only** (the phantom `--vs-color-overlay-dark-8` hover-overlay promise formally superseded — the token never existed) · disabled keeps the surface bg (source draws no fill) · helper neutral ink = `--vs-color-on-surface` · password reveal = `iconEye`/`iconEyeOff` + visible **Show/Hide** text at `--vs-color-on-surface`. (The export's FOCUS row was pre-rebrand magenta artwork — rendered Cobalt per the April 2026 rebrand; Cobalt focus CONFIRMED by Vince July 7 2026.)
- **1.2 — July 7 2026 (Vince rulings)** — Switch re-specced to the shipped **overhanging-thumb web geometry** (Default 34×14 track / ⌀20 thumb · Small 26×10 / ⌀16; thumb ⌀ = track height + 6px, overhangs 3px top/bottom) — the earlier 48×28 contained-thumb geometry → Superseded values ("overhanging thumb is the web design; app differs"); base Switch CSS OFF-track corrected to the variant @ 40% binding (was `--vs-color-surface-container`, contradicting the §B3 table). **Part C Toggle Button new canon:** labelled rounded rectangle — `--vs-radius-xs` (4px) corners, padding `--vs-space-sm` (8px) top/bottom × `--vs-space-md` (12px) sides; Teal selected treatment kept; the icon-only circular model → Superseded values. **Part D Segmented Toggle re-specced as a composition of adjacent Toggle Buttons** — edge-to-edge with overlapping borders (one shared 1px stroke), touching corners square, outer corners 4px; may hold more than two buttons when all actions are directly related; the standalone container model + the sheet's pill/`.square` variants → Superseded values. **Toggle state changes are color-only; geometry never moves** — the selected Medium weight bump (changed button width) → Superseded values; constant 1px border / padding / `--t-detail-w` in every state. **Hovered/selected background = `--vs-color-accent-container`** (`#DAFAFB` teal-100 — Vince, July 7 2026 visual pass: "background is accent-container #DAFAFB"; the interim color-mix teal-600 fills → Superseded values). **Web is light-only (Vince, July 7 2026)** — dark-mode content removed (the interim dark-theme toggle-selected overrides → Superseded values). Part A: prefix/suffix reference CSS + markup added (`.vs-field__prefix` / `.vs-field__suffix`).
- **1.1 — May 2026** — Switch fully expanded: 4-variant matrix [Primary/Cobalt, Neutral, Accent/Teal, Error] with corrected naming — was "Secondary/Teal" pre-rebrand; added Loading, Error-flash, Read-only states; per-variant CSS via `--switch-on-color` custom property; state-layer overlays now reference `--vs-state-hover` / `--vs-state-pressed`; added keyboard model, content/label-length rule, responsive rule, do/don't list.
- **1.0 — May 2026** — consolidated from the former standalone Text Field and Form Controls component specs; added Toggle Button + Segmented Toggle sections that previously lived only in the contact sheet.

> All values reference VS design tokens. No hardcoded hex or pixel values in component code — always use `var(--vs-*)` or `var(--t-*)` tokens.

> **Why Text Field + Form Controls live in one file.** Both are form-input primitives. They share label/helper/error patterns, validation semantics, and accessibility wiring. A builder implementing a form needs both side-by-side; consolidating them here keeps the source of truth contiguous.

**Part map**

| Part | Primitive(s) |
|---|---|
| **A** | Text Field · Text Area · Character Count · Field Group Patterns |
| **B** | Checkbox · Radio Button · Switch · Slider (+ shared form-control patterns) |
| **C** | Toggle Button |
| **D** | Segmented Toggle |
| **E** | Cross-cutting decision rules (which primitive when) |

---

# PART A — TEXT FIELD · TEXT AREA

> **Restored July 7 2026 (Vince: "it looks all wrong now — we had it right before").** This Part was re-measured 1:1 from the canonical "Text Field" Figma export (July 7 2026 upload) and cross-checked against the pre-July-7 shipped rendering. The same-day drifted reading (static above-field label, 8px radius, 16px padding, 2px focus/error borders, hover overlay, "no small variant") → Superseded values at the end of this file. **Where the export and the pre-July-7 rendering disagreed: the SVG wins on geometry, the shipped rendering wins on post-rebrand color mappings.**

## A1. Purpose & where used

The text field is the primary data-entry component in VS. It is used wherever a user needs to type free text: checkout flows (name, address, card details), account settings, filters, and search-adjacent inputs. Because checkout is the highest-stakes flow in a ticket marketplace, text field clarity and error handling directly affect purchase completion rates.

VS uses a single **outlined** text field pattern with a **floating label notched into the top border** (the canonical Figma design) — no filled/underline variants, no separate static-label pattern. This keeps the input unambiguous on any surface.

## A2. Anatomy

```
With value (or focused) — label floats to the top border:

    ┌─ Label ─────────────────────────────────────┐   ← 12px floated label, notched INTO the 1px border
    │                                             │
    │  Value                     [trailing action]│   ← value vertically centered
    └─────────────────────────────────────────────┘
    Helper text                          47 / 120     ← helper row (+ optional character count)

Empty + unfocused — label rests at the value position:

    ┌─────────────────────────────────────────────┐
    │  Label                                      │   ← value-size type, --vs-color-on-surface-3
    └─────────────────────────────────────────────┘
```

| Part | Required |
|---|---|
| Input area | Required |
| Label | Required (visually or via `aria-label`) |
| Placeholder text | Optional — visible **only while focused** (the resting label occupies the empty field); supplement, never replace, the label |
| Trailing icon / action | Optional (clear ✕, password reveal, copy, etc.) |
| Helper text | Optional — persistent secondary information |
| Error / success message | Conditional — replaces helper text when the field is validated |
| Character count | Optional — shown when max length is relevant |
| Required indicator (*) | Conditional — shown for required fields in a form with optional fields |

There is **no leading-icon slot** — the source draws none. Search-style entry (which leads with a glyph) routes to the Search Bar (`components-navigation.md`).

### Label behavior (floating, notched — THE pattern)

- **Empty + unfocused:** the label rests inside the field at the value position — value-size type (`--t-body-size`; `--t-minor-size` in the exceptional `--sm`), `--vs-color-on-surface-3` ink.
- **Focused or has-value:** the label floats up to sit **vertically centered on the 1px top border** at `--t-detail-size` (12px). Its own `--vs-color-surface` background forms the notch (the source draws a 38×2 white mask over the border); side padding `--vs-space-xs` (4px); the notch starts at the 12px text inset.
- **Floated ink stays `--vs-color-on-surface`** — the label does **not** take Cobalt on focus (the source FOCUS row keeps the floated label dark navy). Error/success float with the state ink (§A5).
- `<label for>` is always associated; the float is CSS (`:focus-within`) + a JS-synced `.vs-field--has-value` class so the label stays up when filled.
- ⚑ **Source-fidelity note:** the export's "no value" columns draw the *resting* label in every state row — including FOCUS. The live component floats the label on focus so the caret has room to type; the static focus-empty drawing is reproduced in the contact-sheet matrix via the `--focused` demo modifier (border only). Flag to Vince if the literal resting-label-while-focused reading was intended.

## A3. Dimensions & tokens

Measured 1:1 from the "Text Field" Figma export (1px-inside-stroke boxes; midline geometry converted to outer box).

| Property | Value |
|---|---|
| Height — **THE standard, every text field** | **48px** |
| Height — Small (`--sm`) — **exception-only** (§A4) | 32px |
| Border | **1px solid — every state.** State changes are color-only; the weight never changes (no 2px focus/error bump) |
| Border radius | `--vs-radius-xs` (4px) — measured 4px ⚑ (see note) |
| Horizontal text inset | `--vs-space-md` (12px) — value, resting label, notch position, helper alignment |
| Value / resting label | `--t-body-size` (16px) / `--t-body-w` (400) |
| Value / resting label — Small exception | `--t-minor-size` (14px) / `--t-minor-w` (400) |
| Floated label (both heights) | `--t-detail-size` (12px) / `--t-detail-w` (400) |
| Notch side padding | `--vs-space-xs` (4px; measured text run-inset ≈5px incl. glyph sidebearing) |
| Helper / message text | `--t-detail-size` (12px) / `--t-detail-w` (400), `--vs-space-xs` (4px) below the field, indented `--vs-space-md` |
| Min width | 160px |
| Trailing icon slot | 20×20px registry glyph in a 40×40px action target |

> **SCSS type mixins:** value + resting label `@include t-body` (`@include t-minor` in the exceptional `--sm`) · floated label + helper `@include t-detail`.

> ⚑ **Radius flag:** `shape-tokens.md`'s usage column still says "Web text inputs/selects = `--vs-radius-sm` (8px)" — the canonical export measures **4px** (`--vs-radius-xs`). The tokens file's usage note needs a one-line update (tokens are outside this fix's write scope) — flagged for Vince.

State-resolved color bindings live in §A5.

## A4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Text Field — **the 48px standard** | `.vs-field` | — | Every form — checkout, settings, account, filters. There is no everyday size choice to make. |
| Small — **exception-only** | `.vs-field--sm` | 32px height; value + resting label drop to `--t-minor-size` (14px); floated label stays 12px | **Only when essential to make a layout work** (Vince, July 7 2026) — never a default pick |
| Has value | `.vs-field--has-value` | label floated (JS-toggled; `:focus-within` also floats) | applied by JS, not by hand |
| Text Area | `.vs-field--area` + `<textarea class="vs-field__input">` (`.vs-textarea--autogrow` optional) | auto-height wrap, min 96px, `resize: vertical` | free-form multi-sentence text |
| Character count | `.vs-field__count` (+ `--near` / `--over`; `.vs-field__helper--count-only`) | count readout on the helper row | field has a hard `maxlength` users will bump against |
| Trailing action | `.vs-field__trailing` | 40×40 icon button inside the field | clear ✕, copy — interactive glyphs |
| Password reveal | `.vs-field__trailing` (glyph swap) | single icon-only toggle — outlined `iconEyeView` ↔ `iconEyeOff`, no visible text | password fields |
| Input with button | field + adjacent `.vs-btn--lg` | inline action beside the field | subscribe / apply-code patterns |
| Prefix/suffix | `.vs-field__prefix` / `.vs-field__suffix` | unit or currency annotation; label pinned floated | value-defining annotations — see decision table below |
| Static state demos | `--hover` / `--focused` | border color only — docs/demo use | contact sheet and specs only, never production |

### Size — 48px is the standard (Small = exception-only)

**The Text Field is 48px tall — period** (Vince, July 7 2026: "We don't use small text fields — call in only if essential for something to work well"). There is no everyday size decision: every checkout, account, settings, and filter form uses the 48px field.

`--sm` (32px) stays documented as an **exception** — reach for it only when a dense composed surface genuinely cannot work at 48px (e.g. an inline table edit), and treat that as a flag-worthy call, not a preference. The export's SMALL column documents this exception, not a co-equal size (the old "Medium vs Small" guidance → Superseded values). Never invent other heights.

### Trailing actions & password reveal

Trailing actions are real `<button>` elements inside `.vs-field__input-wrap` — never decorative.

| Use case | Glyph (registry) | Treatment |
|---|---|---|
| Clear field | `iconClose` | icon-only `.vs-field__trailing`, `aria-label="Clear"` |
| Password reveal | `iconEyeView` (masked) / `iconEyeOff` (revealed) | icon-only `.vs-field__trailing` that swaps glyphs — **one eye at a time, no visible text**; `aria-label` "Show password"/"Hide password", `aria-pressed` |
| Copy value | copy glyph | icon-only, `aria-label="Copy to clipboard"` |

- Trailing ink = `--vs-color-on-surface` (the source password rows draw the glyph dark navy).
- Icons inline the **complete, unmodified** registry SVG (`shared/assets/icons/`) — the harness byte-matches them. Rendered at the 20px web slot. (The export's eye glyphs are Figma-library drawings at inconsistent optical sizes ~16/~24px — the registry glyphs at 20px are the system rendering.)
- **Reveal behavior — exactly like mobile (Vince, July 7 2026; mirrors the app pattern, `components-inputs.md` Part A — app package):** one trailing `<button>` toggles `type="password"` ↔ `type="text"` and swaps its glyph. Masked state shows the **outlined `iconEyeView`** (the reveal affordance); revealed state shows `iconEyeOff`. **No visible "Show"/"Hide" text** — `aria-label` swaps "Show password" ↔ "Hide password" and `aria-pressed` mirrors the revealed state.
- **Never the filled `iconEye`** — that glyph is reserved for high-emphasis live-urgency states (`shared/icons.md`); the input toggle uses the outlined eyes only.

### Text Area (multi-line)

| Property | Text Field | Text Area |
|---|---|---|
| Height | 48px fixed (32px only in the exceptional `--sm`) | auto; min 96px (3 rows of 16px text × 1.5 lh + padding) |
| Resize | not applicable | `resize: vertical` (allow taller, not wider) |
| Padding | `0 var(--vs-space-md)`, value centered | `var(--vs-space-md)` all sides, text starts at top |
| Label | floats to the top border | same — resting position is the first text line |
| Character count | optional | recommended for max-length inputs |

**Auto-grow pattern (optional).** For chat-style message inputs, `.vs-textarea--autogrow` grows to fit content rather than scrolling internally. Cap at 6 rows, then scroll. (JS: set height to `scrollHeight` on input.)

### Character count

Displayed when the input has a defined character maximum.

| State | Color | Token |
|---|---|---|
| Under limit | `--vs-color-on-surface-3` | `#717488` |
| Near limit (>80%) | `--vs-color-warning-dark` | `#D54700` — text-safe warning ink (see Superseded values) |
| At/over limit | `--vs-color-error` | `#DC1818` |

Layout: right-aligned on the helper row — helper text left, count right (`justify-content: space-between`; `.vs-field__helper--count-only` when no helper text). Typography: `--t-detail-size` / `--t-detail-w`, `tabular-nums`.

### Field group patterns

**Input with button (inline action).** Button height matches the field: the 48px field pairs with `.vs-btn--lg` (48px). Keep them separate with a `--vs-space-sm` (8px) gap — the accessibility-preferred form (avoids visual merging).

**Input with prefix/suffix (unit or currency).** Prefix/suffix text: `--vs-color-on-surface-2`, `--t-body-size`, separated from the value by `--vs-space-sm` and a `1px --vs-color-outline` vertical divider inside the field. **The label renders floated at all times** (`--has-value` pinned) — the annotation occupies the resting position.

**Prefix/suffix vs trailing icon.**

| Use **prefix/suffix text** when… | Use **trailing icon/action** when… |
|---|---|
| The annotation is unit-of-measure or currency (`$`, `lbs`, `%`) | The annotation is interactive (clear ✕, password reveal, copy) |
| The annotation is value-defining (`https://`, `+1`, `@`) | The glyph's appearance changes with state |
| Display is read-only and won't change with state | — |

**When to add a character count.** The field has a hard maximum (`maxlength`) users are likely to reach (60-char display name). Don't add it for generous limits (5000-char description) or for fields with no max.

## A5. States

Measured per state row of the "Text Field" Figma export; every border is **1px** — color is the only thing that changes. Web is light-only (Vince, July 7 2026) — no dark logic.

| State | Border (1px) | Floated label | Resting label | Value ink | Helper |
|---|---|---|---|---|---|
| Enabled | `--vs-color-outline` `#D3D3DC` | `--vs-color-on-surface` `#04092C` | `--vs-color-on-surface-3` `#717488` | `--vs-color-on-surface` | `--vs-color-on-surface` `#04092C` |
| Hover | `--vs-color-on-surface` `#04092C` — **border-only** | unchanged | unchanged | unchanged | unchanged |
| Focus | `--vs-color-outline-focus` `#1C6CDC` ⚑ rebrand | `--vs-color-on-surface` — **never Cobalt** | (floats on focus — §A2 note) | `--vs-color-on-surface` | unchanged |
| Disabled | `--vs-color-disabled-border` (`#D3D3DC` — same ramp value as enabled) | `--vs-color-disabled-content` `#A0A2B3` | `--vs-color-disabled-content` | `--vs-color-disabled-content` | — |
| Error | `--vs-color-outline-error` `#DC1818` | `--vs-color-error` | `--vs-color-on-surface-3` (unchanged) | `--vs-color-on-surface` ⚑ | `--vs-color-error` |
| Success | `--vs-color-success` `#19AA61` | `--vs-color-success` | `--vs-color-on-surface-3` | `--vs-color-on-surface` ⚑ | `--vs-color-success` ⚑ AA |

- **Focus color = Cobalt, CONFIRMED (Vince, July 7 2026).** The source export's magenta focus row was pre-rebrand artwork; Cobalt (`--vs-color-outline-focus`) is canonical — closed, no open call.
- ⚑ **Value ink:** the export is internally inconsistent — the small-ERROR and both SUCCESS cells tint the value text with the state color, while the medium-ERROR cell keeps it dark navy. Restored render keeps the **value at `--vs-color-on-surface` in every non-disabled state** (the pre-July-7 mapping; also the AA-safe reading — green value text on white is ~2.9:1). One-line change if Vince wants state-tinted values.
- ⚑ **Success helper AA:** `--vs-color-success` `#19AA61` on white is ~2.9:1 — source-faithful but below the 4.5:1 text minimum. If AA-safe ink is preferred, `--vs-color-on-success-container` `#008442` is the existing passing token — flagged, not applied.
- **Hover is border-only.** The previously promised `--vs-color-overlay-dark-8` hover overlay is formally superseded — that token never existed in `color-tokens.md`, and the source draws no fill change on hover. This closes that open question.
- **Disabled keeps the surface background** — the source draws no fill change; only the inks drop to `--vs-color-disabled-content` (border stays the `#D3D3DC` ramp value via `--vs-color-disabled-border`). Cursor `not-allowed`.
- **Filled (has value, not focused):** enabled treatment with the label floated — no other change.
- Error/success border persists through hover and focus (validation outranks interaction states).
- Placeholder ink `--vs-color-on-surface-4`; visible **only while focused** — at rest the resting label occupies the field.

## A6. Rules — do / don't

- The floating notched label **is** the pattern — never add a second label above the field, and never disable the float.
- **State changes are color-only** — the border is 1px in every state; never bump to 2px on focus or error.
- Placeholder text is a supplement, **never** a replacement for the label; it only shows while focused (§A5).
- Character count only on fields with a hard, reachable `maxlength` (§A4).
- **48px is the standard height — period.** `--sm` (32px) is exception-only: call it in only when essential to make a layout work (Vince, July 7 2026). Never invent other heights.
- Field = `.vs-field` — never hand-rolled. The field's own error border/label/helper treatment lives here; the icon-bearing **Inline Field Error** message pattern is `messaging.md` Part A (this component's helper row is plain text — the source draws no message icon).
- Hover = border-color change only — no background overlay.
- Web is light-only (Vince, July 7 2026) — no dark-theme logic in this component; dark theming is an APP concern.
- **When NOT to use this:** searching/filtering routes to the Search Bar (`components-navigation.md`); discrete choices route to Part B–D controls (see Part E).
- Platform boundary: this spec is web-only; the app equivalent is `components-inputs.md` (app package).

### Text field decision tree

```
User needs to enter text
        │
        ├─ Single line, structured data (name, email, card)?
        │       └─ YES → Text Field (single-line)
        │
        ├─ Free-form multi-sentence text (notes, message)?
        │       └─ YES → Text Area
        │
        ├─ Fixed-length code (promo code, CVV)?
        │       └─ YES → Text Field, width constrained to expected length
        │
        └─ Searching/filtering?
                └─ YES → Search Bar (see Navigation spec)
                         (search has distinct enter/suggestion behavior)
```

## A7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Label | field name | product copy | single line; floated label truncates with ellipsis inside the notch | required; visually or via `aria-label` (§A2) |
| Value | user-typed text | user input | single-line: native input scroll; Text Area: grows/`resize: vertical`, auto-grow caps at 6 rows then scrolls (§A4) | resting label occupies the empty field |
| Placeholder | example / format hint | product copy — supplements, never replaces, the label | visible only while focused (§A5) | optional |
| Helper text | persistent secondary information | product copy | not specified — see findings log | optional; **replaced by the error/success message when validated** |
| Error / success message | validation result | validation logic; conditional — replaces helper text | not specified — see findings log | absent when not validated |
| Character count | `n / max` (e.g. `47 / 120`) | live count of value length; `--near` at >80% of max, `--over` at/over max (§A4) | `tabular-nums` prevents digit-width jitter | rendered only when max length is relevant |
| Prefix / suffix | unit or currency annotation | static per field (§A4) | — | optional |
| Password-reveal `aria-label` | "Show password" / "Hide password" | fixed pair, swaps with `aria-pressed` — the toggle is icon-only, no visible text (§A4) | — | — |

No performer imagery or media slots in this component. The frame (borders, radius, heights, notch) NEVER varies with data.

## A8. Copy & voice

- **Labels, helper text, and error messages render in sentence case in every reference example in this spec and the shipped demo** ("Email address", "Password", "Helper text provides context or formatting guidance"). No explicit case rule exists in the source — recorded in the findings log; follow the reference examples.
- The password reveal is **icon-only — no visible Show/Hide text** (Vince, July 7 2026). The action name lives in `aria-label`, exactly **"Show password"** / **"Hide password"**.
- Placeholder copy is an example or format hint, not an instruction the user must retain (§A2, §A7).
- Error copy names the fix (shipped demo example: "Please enter a valid email address") and renders in the error treatment of §A5 — the message carries the meaning.
- Generated copy follows `shared/brand-guidelines.md` Voice & Tone. Form copy stays plain and helpful — clarity over celebration in data entry; urgency styling belongs to the urgency banners in `messaging.md`, never to field text.

## A9. Reference markup & CSS

### Base field (floating notched label)

```html
<!-- Text Field — Medium. JS contract: toggle .vs-field--has-value on input
     so the label stays floated when filled. -->
<div class="vs-field">
  <div class="vs-field__input-wrap">
    <label class="vs-field__label" for="fld-name">Full name</label>
    <input id="fld-name" class="vs-field__input" type="text" autocomplete="name">
  </div>
  <div class="vs-field__helper"><span>First and last name, as on your ID</span></div>
</div>

<!-- Small — EXCEPTION-ONLY (Vince, July 7 2026): use only when essential to make a layout work -->
<div class="vs-field vs-field--sm">
  <div class="vs-field__input-wrap">
    <label class="vs-field__label" for="fld-zip">ZIP code</label>
    <input id="fld-zip" class="vs-field__input" type="text" inputmode="numeric" autocomplete="postal-code">
  </div>
</div>
```

```css
/* Text field — canonical "Text Field" Figma-export geometry restored July 7 2026.
   1px border EVERY state · radius --vs-radius-xs · text inset --vs-space-md ·
   label notched into the top border (notch = the label's own surface background). */
.vs-field {
  display: flex;
  flex-direction: column;
  min-width: 160px;
}
.vs-field__input-wrap {
  position: relative;
  display: flex;
  align-items: center;
  height: 48px;
  border: 1px solid var(--vs-color-outline);
  border-radius: var(--vs-radius-xs);
  background-color: var(--vs-color-surface);
  transition: border-color var(--vs-duration-fast) var(--vs-ease-standard);
}
/* Resting label — sits at the value position (value-size type, on-surface-3) */
.vs-field__label {
  position: absolute;
  top: 50%;
  left: var(--vs-space-md);
  transform: translateY(-50%);
  max-width: calc(100% - (2 * var(--vs-space-md)));
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
  font-size: var(--t-body-size);
  font-weight: var(--t-body-w);
  line-height: var(--t-body-lh);
  letter-spacing: var(--t-body-ls);
  color: var(--vs-color-on-surface-3);
  pointer-events: none;
  transition: top var(--vs-duration-fast) var(--vs-ease-standard),
              font-size var(--vs-duration-fast) var(--vs-ease-standard),
              color var(--vs-duration-fast) var(--vs-ease-standard);
}
/* Small — EXCEPTION-ONLY (Vince, July 7 2026: only when essential to make a layout work).
   32px; value + resting label drop to t-minor. Floated label stays t-detail. */
.vs-field--sm .vs-field__input-wrap { height: 32px; }
.vs-field--sm .vs-field__input,
.vs-field--sm .vs-field__label {
  font-size: var(--t-minor-size);
  line-height: var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls);
}
/* Floated label — notched into the top border (focus or has-value). Ink stays
   on-surface: the label does NOT take Cobalt on focus (source). Keep this block
   AFTER the --sm rules (equal specificity — order carries the float). */
.vs-field__input-wrap:focus-within .vs-field__label,
.vs-field--has-value .vs-field__label {
  top: 0;                                       /* translateY(-50%) centers it ON the 1px border */
  padding: 0 var(--vs-space-xs);                /* 4px notch side padding (source: 38×2 mask) */
  background-color: var(--vs-color-surface);    /* the notch — masks the border behind the label */
  font-size: var(--t-detail-size);
  font-weight: var(--t-detail-w);
  line-height: var(--t-detail-lh);
  letter-spacing: var(--t-detail-ls);
  color: var(--vs-color-on-surface);
}
/* type — SCSS: @include t-body (Medium) / t-minor (Small) */
.vs-field__input {
  flex: 1;
  height: 100%;
  padding: 0 var(--vs-space-md);
  border: none;
  background: transparent;
  font-size: var(--t-body-size);
  font-weight: var(--t-body-w);
  line-height: var(--t-body-lh);
  letter-spacing: var(--t-body-ls);
  color: var(--vs-color-on-surface);
  outline: none;
  min-width: 0;
  font-family: inherit;
}
/* Placeholder — only visible while focused; the resting label occupies the empty field */
.vs-field__input::placeholder {
  color: var(--vs-color-on-surface-4);
  opacity: 0;
  transition: opacity var(--vs-duration-fast) var(--vs-ease-standard);
}
.vs-field__input:focus::placeholder { opacity: 1; }
/* Hover — border-only, dark navy (no overlay). --hover = static demo modifier. */
.vs-field__input-wrap:hover,
.vs-field--hover .vs-field__input-wrap { border-color: var(--vs-color-on-surface); }
/* Focus — 1px Cobalt, never 2px. Source SVG draws pre-rebrand magenta #CE3197 —
   kept Cobalt per the April 2026 rebrand. --focused = static demo modifier. */
.vs-field__input-wrap:focus-within,
.vs-field--focused .vs-field__input-wrap { border-color: var(--vs-color-outline-focus); }
/* type — SCSS: @include t-detail. Neutral helper ink = on-surface (source), aligned to the text inset */
.vs-field__helper {
  display: flex;
  justify-content: space-between;
  gap: var(--vs-space-sm);
  margin-top: var(--vs-space-xs);
  padding: 0 var(--vs-space-md);
  font-size: var(--t-detail-size);
  font-weight: var(--t-detail-w);
  line-height: var(--t-detail-lh);
  letter-spacing: var(--t-detail-ls);
  color: var(--vs-color-on-surface);
}
/* Error / Success — border + floated label + helper take the state ink; value stays on-surface */
.vs-field--error .vs-field__input-wrap,
.vs-field--error .vs-field__input-wrap:hover,
.vs-field--error .vs-field__input-wrap:focus-within { border-color: var(--vs-color-outline-error); }
.vs-field--error .vs-field__input-wrap:focus-within .vs-field__label,
.vs-field--error.vs-field--has-value .vs-field__label { color: var(--vs-color-error); }
.vs-field--error .vs-field__helper { color: var(--vs-color-error); }
.vs-field--success .vs-field__input-wrap,
.vs-field--success .vs-field__input-wrap:hover,
.vs-field--success .vs-field__input-wrap:focus-within { border-color: var(--vs-color-success); }
.vs-field--success .vs-field__input-wrap:focus-within .vs-field__label,
.vs-field--success.vs-field--has-value .vs-field__label { color: var(--vs-color-success); }
.vs-field--success .vs-field__helper { color: var(--vs-color-success); }
/* Disabled — bg stays surface (source draws no fill change); inks drop to disabled-content */
.vs-field--disabled .vs-field__input-wrap {
  border-color: var(--vs-color-disabled-border);
  cursor: not-allowed;
}
.vs-field--disabled .vs-field__input { cursor: not-allowed; color: var(--vs-color-disabled-content); }
.vs-field--disabled .vs-field__label { color: var(--vs-color-disabled-content); }
```

### Trailing action + password reveal

```css
/* Trailing action — icon-only 40×40; ink = on-surface (source password rows) */
.vs-field__trailing {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  margin-right: var(--vs-space-xs);
  border: none;
  border-radius: var(--vs-radius-full);
  background: transparent;
  color: var(--vs-color-on-surface);
  cursor: pointer;
  flex-shrink: 0;
  position: relative;
  transition: var(--vs-transition-state);
}
.vs-field__trailing::after {
  content: '';
  position: absolute;
  inset: 0;
  border-radius: inherit;
  background-color: currentColor;
  opacity: 0;
  transition: var(--vs-transition-overlay);
  pointer-events: none;
}
.vs-field__trailing:hover::after  { opacity: var(--vs-state-hover); }
.vs-field__trailing:active::after { opacity: var(--vs-state-pressed); }
.vs-field__trailing:focus-visible {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color);
  outline-offset: var(--vs-focus-ring-offset);
}
.vs-field__trailing:disabled {
  color: var(--vs-color-disabled-content);
  cursor: not-allowed;
  pointer-events: none;
}
.vs-field__trailing svg { width: 20px; height: 20px; }
.vs-field__trailing svg[hidden] { display: none; }  /* `hidden` is not reliably honored on inline <svg>; this guarantees one eye at a time */
/* Password reveal — no extra CSS: the toggle IS the base 40×40 icon-only trailing button.
   Behavior = glyph swap (masked shows the outlined iconEyeView, revealed shows iconEyeOff —
   one eye at a time; see the markup + JS contract below). No visible Show/Hide text
   (Vince, July 7 2026 — exactly like mobile; the old --reveal text button → Superseded values). */
```

```html
<!-- Field with clear (✕) trailing action -->
<div class="vs-field vs-field--has-value">
  <div class="vs-field__input-wrap">
    <label class="vs-field__label" for="email-1">Email address</label>
    <input id="email-1" class="vs-field__input" type="email" value="user@example.com" autocomplete="email">
    <button class="vs-field__trailing" type="button" aria-label="Clear">
      <svg aria-hidden="true"><!-- inline assets/icons/iconClose.svg — complete, unmodified --></svg>
    </button>
  </div>
</div>

<!-- Password reveal — icon-only glyph swap, exactly like mobile (app components-inputs.md (app package)
     Part A). JS: toggle type password↔text, swap the visible glyph (ONE eye at a time —
     masked = outlined iconEyeView, revealed = iconEyeOff), swap aria-label
     "Show password"/"Hide password", keep aria-pressed in sync. NEVER the filled iconEye
     (reserved for live-urgency states — shared/icons.md). -->
<div class="vs-field vs-field--has-value">
  <div class="vs-field__input-wrap">
    <label class="vs-field__label" for="pass-1">Password</label>
    <input id="pass-1" class="vs-field__input" type="password" autocomplete="new-password">
    <button class="vs-field__trailing" type="button" aria-label="Show password" aria-pressed="false">
      <svg aria-hidden="true"><!-- inline assets/icons/iconEyeView.svg — complete, unmodified (masked state) --></svg>
      <svg hidden aria-hidden="true"><!-- inline assets/icons/iconEyeOff.svg — complete, unmodified (revealed state) --></svg>
    </button>
  </div>
</div>
```

### Text Area

```css
/* Text Area — auto-height wrap, 12px padding, min 96px, vertical resize.
   Resting label sits at the first text line; floats to the border like the field. */
.vs-field--area .vs-field__input-wrap { height: auto; }
.vs-field--area .vs-field__input {
  min-height: 96px;
  padding: var(--vs-space-md);
  resize: vertical;
}
.vs-field--area .vs-field__label { top: var(--vs-space-md); transform: none; }
.vs-field--area .vs-field__input-wrap:focus-within .vs-field__label,
.vs-field--area.vs-field--has-value .vs-field__label { top: 0; transform: translateY(-50%); }
.vs-textarea--autogrow { overflow-y: hidden; resize: none; }
/* JS required for autogrow: set height to scrollHeight on input event */
```

```html
<div class="vs-field vs-field--area">
  <div class="vs-field__input-wrap">
    <label class="vs-field__label" for="notes-1">Delivery notes</label>
    <textarea id="notes-1" class="vs-field__input" rows="3" maxlength="120"></textarea>
  </div>
  <div class="vs-field__helper">
    <span>Optional. Visible to staff only.</span>
    <span class="vs-field__count" aria-live="polite">0 / 120</span>
  </div>
</div>
```

### Character count — helper + count row

```css
.vs-field__count {
  /* Inherits .vs-field__helper type — color shifts by class state */
  color: var(--vs-color-on-surface-3);
  font-variant-numeric: tabular-nums;  /* prevent digit-width jitter as value changes */
}
.vs-field__count--near  { color: var(--vs-color-warning-dark); }   /* near limit (>80%) */
.vs-field__count--over  { color: var(--vs-color-error); }          /* at / over limit */

/* When helper text is absent but count is present, push the count to the right */
.vs-field__helper--count-only {
  justify-content: flex-end;
}
```

```html
<!-- Helper + count -->
<div class="vs-field__helper">
  <span class="vs-field__helper-text" id="note-help">Optional. Visible to staff only.</span>
  <span class="vs-field__count" id="note-count" aria-live="polite">47 / 120</span>
</div>

<!-- Count only (no helper text) -->
<div class="vs-field__helper vs-field__helper--count-only">
  <span class="vs-field__count vs-field__count--near" aria-live="polite">110 / 120</span>
</div>
```

### Prefix / suffix (unit or currency annotation)

Static in-field text per §A4 — the field pins `--has-value` (label always floated; the annotation occupies the resting position).

```css
.vs-field__prefix,
.vs-field__suffix {
  display: flex;
  align-items: center;
  align-self: stretch;
  flex-shrink: 0;
  color: var(--vs-color-on-surface-2);
  font-size: var(--t-body-size);
  letter-spacing: var(--t-body-ls);
}
.vs-field__prefix { padding: 0 var(--vs-space-sm) 0 var(--vs-space-md); border-right: 1px solid var(--vs-color-outline); }
.vs-field__suffix { padding: 0 var(--vs-space-md) 0 var(--vs-space-sm); border-left: 1px solid var(--vs-color-outline); }
/* trim the input's own padding on the annotated side */
.vs-field__prefix + .vs-field__input { padding-left: var(--vs-space-sm); }
.vs-field__input:has(+ .vs-field__suffix) { padding-right: var(--vs-space-sm); }
```

```html
<!-- Currency prefix — label pinned floated -->
<div class="vs-field vs-field--has-value">
  <div class="vs-field__input-wrap">
    <label class="vs-field__label" for="amt-1">Amount</label>
    <span class="vs-field__prefix" aria-hidden="true">$</span>
    <input id="amt-1" class="vs-field__input" type="text" inputmode="decimal" value="50.00">
  </div>
</div>

<!-- Unit suffix -->
<div class="vs-field vs-field--has-value">
  <div class="vs-field__input-wrap">
    <label class="vs-field__label" for="wt-1">Weight</label>
    <input id="wt-1" class="vs-field__input" type="text" inputmode="decimal" value="12">
    <span class="vs-field__suffix" aria-hidden="true">lbs</span>
  </div>
</div>
```

### Has-value sync (JS contract)

```html
<script>
  // Keep .vs-field--has-value in sync so the label stays floated when filled.
  // Prefix/suffix fields pin the class permanently (annotation occupies the resting position).
  document.querySelectorAll('.vs-field__input').forEach(function (el) {
    var f = el.closest('.vs-field');
    if (!f) return;
    if (f.querySelector('.vs-field__prefix, .vs-field__suffix')) { f.classList.add('vs-field--has-value'); return; }
    var sync = function () { f.classList.toggle('vs-field--has-value', el.value !== ''); };
    el.addEventListener('input', sync);
    sync();
  });
</script>
```

## A10. Accessibility

- `<label>` must be associated with `<input>` via `for`/`id` — the floating label is a real `<label>`, not a placeholder.
- Placeholder text is not a substitute for a label — it only appears on focus in this pattern (§A5).
- Error state: `aria-invalid="true"` on `<input>`, `aria-describedby="[error-id]"` pointing to the error message.
- Helper text: `aria-describedby="[helper-id]"` — screen readers read label then helper.
- If both helper text and error message exist, `aria-describedby` should list both IDs (space-separated).
- Required fields: `required` attribute on native `<input>` — supplement with visible `*` and label "required" text.
- Password fields: `<input type="password">` with the icon-only reveal toggle. When showing, switch to `type="text"` — never remove password masking without the toggle. The toggle has **no visible text** — its `aria-label` ("Show password" / "Hide password") is the accessible name; keep it and `aria-pressed` in sync with the state.
- The floated label + focus border together satisfy focus visibility; trailing actions carry their own `:focus-visible` ring.
- `autocomplete` attribute: use appropriate values (`name`, `email`, `tel`, `street-address`, `cc-number`, etc.) in checkout flows — critical for mobile users.
- ⚑ Success helper ink fails 4.5:1 on white (source-faithful — §A5 flag).

## A11. Anti-drift contract

> **You may change:** content in the §A7 slots, and variant selection from §A4.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions (1px border · 4px radius · **the 48px standard height** · 12px inset), the exception-only status of `--sm` (32px — only when essential to make a layout work), the notched-label behavior, the icon-only password reveal (outlined `iconEyeView`/`iconEyeOff` swap — never the filled `iconEye`, never visible Show/Hide text), or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART B — FORM CONTROLS (Checkbox · Radio · Switch · Slider)

## B1. Purpose & where used

The four selection/toggle primitives of every VS form and settings surface: **Checkbox** (independent options, zero-to-many), **Radio** (mutually exclusive choice), **Switch** (immediate on/off setting), **Slider** (continuous numeric value or range). Picking the right one is a decision rule, not a preference — see §B6 and Part E below.

## B2. Anatomy

### Checkbox

```
┌──────────────────────────────────┐
│ ┌─────┐                          │
│ │  ✓  │  Label text              │  ← .vs-checkbox (label wrapping input)
│ └─────┘                          │
│   ↑       ↑                      │
│ Control  Label                   │
│ (.vs-checkbox__control)          │
│  ├─ border 2px (rest)            │
│  ├─ checkmark glyph (checked)    │
│  └─ ::before hit area (48×48)    │
└──────────────────────────────────┘
   ↑                ↑
  Native <input>   8px gap (--vs-space-sm)
  visually hidden
```

### Radio Button

```
┌──────────────────────────────────┐
│ ┌─────┐                          │
│ │  ●  │  Label text              │  ← .vs-radio (label wrapping input)
│ └─────┘                          │
│   ↑       ↑                      │
│ Control  Label                   │
│ (.vs-radio__control)             │
│  ├─ outer ring 2px (always)      │
│  ├─ inner dot (when selected)    │
│  └─ ::before hit area (48×48)    │
└──────────────────────────────────┘
```

Radio buttons are always used in groups — a set of mutually exclusive options. A single radio button is never used alone.

### Switch (Toggle)

```
┌─────────────────────────────────┐
│ ┌──────────┐                    │
│ │ ●        │  OFF label         │  ← OFF: white thumb left
│ └──────────┘                    │
│ ┌──────────┐                    │
│ │        ● │  ON label          │  ← ON: variant-color thumb right
│ └──────────┘                    │
│   ↑    ↑                        │
│  Track Thumb                    │
│ (pill, (circle, slides —        │
│  14px   ⌀ = track h + 6px,      │
│  tall)  OVERHANGS 3px top+btm)  │
└─────────────────────────────────┘
```

A switch represents an immediate on/off action that takes effect without requiring a form submit — use for settings, preferences, and feature toggles. For form selections that require a submit, use a checkbox.

### Slider

```
┌─────────────────────────────────────────────────────┐
│  Label                                  Value: $50  │  ← Label row (above)
│                                                     │
│  ●━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━○   │  ← Track + thumbs
│  ↑                ↑                            ↑    │
│ Min            Active fill                    Max   │
│ ($0)          (left of thumb)                 ($500)│
│                                                     │
│      [ Min input ]                  [ Max input ]   │  ← Range with numeric inputs (paired)
└─────────────────────────────────────────────────────┘
```

## B3. Dimensions & tokens

### Checkbox

| Size | Control box | Touch target | Label size token | SCSS mixin |
|---|---|---|---|---|
| Default | 20×20px | 48×48px (via hit area) | `--t-body-size` (16px) | `@include t-body` |
| Small | 16×16px | 48×48px (via hit area) | `--t-minor-size` (14px) | `@include t-minor` |

Touch target is always 48×48px minimum, achieved via padding or `::before` hit-area pseudo-element. The visual control size does not change.

| Property | Token | Value |
|---|---|---|
| Control border (rest) | `--vs-color-outline` | `#D3D3DC` |
| Control border width | `2px` | — |
| Control border radius | `--vs-radius-xs` | `4px` |
| Control bg (rest, unchecked) | `--vs-color-surface` | `#FFFFFF` |
| Control bg (checked) | `--vs-color-primary` | `#1C6CDC` |
| Control border (checked) | `--vs-color-primary` | `#1C6CDC` |
| Checkmark color | `--vs-color-on-primary` | `#FFFFFF` |
| Label color | `--vs-color-on-surface` | `#04092C` |
| Focus ring color | `--vs-focus-ring-color` | `#1C6CDC` |
| Focus ring width | `--vs-focus-ring-width` | `2px` |
| Focus ring offset | `--vs-focus-ring-offset` | `2px` |
| Transition | `--vs-transition-state` | 150ms standard |

### Radio Button

| Size | Control circle | Touch target | Label size token | SCSS mixin |
|---|---|---|---|---|
| Default | 20×20px | 48×48px | `--t-body-size` (16px) | `@include t-body` |
| Small | 16×16px | 48×48px | `--t-minor-size` (14px) | `@include t-minor` |

| Property | Token | Value |
|---|---|---|
| Control border (rest) | `--vs-color-outline` | `#D3D3DC` |
| Control border width | `2px` | — |
| Control border radius | `--vs-radius-full` | `9999px` (always circle) |
| Control bg (rest) | `--vs-color-surface` | `#FFFFFF` |
| Control border (selected) | `--vs-color-primary` | `#1C6CDC` |
| Selection dot color | `--vs-color-primary` | `#1C6CDC` |
| Selection dot size | **50% of the outer ring Ø** — `10px` default / `8px` small | measured from the canonical Radio spec SVG (Vince, July 7 2026): dot ⌀ = exactly half the outer ring Ø at every size (10/20 Medium · 8.33/16.67 Small · 11.67/23.33 Large); CSS sizes it `calc(var(--rd-size) / 2)` |
| Label color | `--vs-color-on-surface` | `#04092C` |
| Focus ring | `--vs-focus-ring-color` | `#1C6CDC` |

### Switch

| Size | Track | Thumb | Touch target | When to use |
|---|---|---|---|---|
| Default (Medium) | 34×14 px | ⌀20 px — overhangs the track 3px top/bottom | 48×48 px minimum (via expanded ::before) | Desktop and tablet (≥ 768px) settings; standalone Switch contexts on any breakpoint |
| Small | 26×10 px | ⌀16 px — overhangs the track 3px top/bottom | 48×48 px (via expanded ::before) | Mobile (< 768px) settings; dense settings tables / multi-row preferences on any breakpoint |

> **Overhanging thumb — the web Switch design (Vince, July 7 2026).** The thumb is a circle larger than the track (⌀ = track height + 6px) that overhangs it top and bottom. This is deliberate and web-only — the app Switch (`components-inputs.md`, app package) uses a different, contained design; web and app Switch designs intentionally differ. The earlier 48×28 contained-thumb geometry is superseded (see Superseded values).

Per-variant token map — the Default size CSS uses CSS custom properties on `.vs-switch__track` so variants can override only the color values without rewriting the geometry.

| Property | Primary (default) | Neutral | Accent | Error |
|---|---|---|---|---|
| Track bg (OFF) | `--vs-color-primary` @ 40% | `--vs-color-surface-container` | `--vs-color-accent` @ 40% | `--vs-color-error` @ 40% |
| Track bg (ON) | `--vs-color-primary` | `--vs-color-on-surface-2` | `--vs-color-accent` | `--vs-color-error` |
| Thumb bg (OFF) | `--vs-color-surface` | `--vs-color-surface` | `--vs-color-surface` | `--vs-color-surface` |
| Thumb bg (ON) | `--vs-color-primary` | `--vs-color-on-surface-2` | `--vs-color-accent` | `--vs-color-error` |
| Track border radius | `--vs-radius-full` | `--vs-radius-full` | `--vs-radius-full` | `--vs-radius-full` |
| Thumb border radius | `--vs-radius-full` | `--vs-radius-full` | `--vs-radius-full` | `--vs-radius-full` |
| Thumb shadow (rest) | `--vs-shadow-control` | `--vs-shadow-control` | `--vs-shadow-control` | `--vs-shadow-control` |
| Focus ring | `--vs-focus-ring-color` (Cobalt) | `--vs-focus-ring-color` | `--vs-focus-ring-color` | `--vs-color-outline-error` |
| Disabled track | `--vs-color-disabled-container` | `--vs-color-disabled-container` | `--vs-color-disabled-container` | `--vs-color-disabled-container` |
| Disabled thumb | `--vs-color-disabled-content` | `--vs-color-disabled-content` | `--vs-color-disabled-content` | `--vs-color-disabled-content` |

> **State-layer overlays.** Hover/pressed overlays use `--vs-state-hover` (8%) and `--vs-state-pressed` (12%) from `state-tokens.md` — the same tokens used by buttons, chips, and other interactive controls. Dark overlay on light track when OFF; white overlay on saturated track when ON.

### Slider

| Part | Size |
|---|---|
| Track height | 4px |
| Thumb diameter | 20px (Default), 16px (Small) |
| Touch target on thumb | 48×48px |
| Track active portion | `primary` fill, left of thumb |
| Track inactive portion | `outline` or `surface-container`, right of thumb |

| Property | Token |
|---|---|
| Track (inactive) | `--vs-color-surface-container` |
| Track (active / filled) | `--vs-color-primary` |
| Track border radius | `--vs-radius-full` |
| Thumb bg | `--vs-color-primary` |
| Thumb border | `2px solid var(--vs-color-on-primary)` (white ring for contrast) |
| Thumb shadow (rest) | `--vs-elev-0` + `1px outline` (small-chrome treatment) |
| Thumb shadow (drag/active) | `--vs-shadow-control` |
| Focus ring | `--vs-focus-ring-color` |
| Disabled track | `--vs-color-disabled-container` |
| Disabled thumb | `--vs-color-disabled-content` |
| Value label bg | `--vs-color-inverse-surface` |
| Value label text | `--vs-color-inverse-on-surface` |

### Surrounding text (label + helper + error — all four controls)

Every form control follows this structure:

```
Label text                          [optional required indicator *]
[  Control  ]
Helper text (optional)
Error message (when invalid)
```

| Element | Token | Value | SCSS mixin |
|---|---|---|---|
| Label | `--t-minor-size` (14px), `--t-minor-w` (500) | Medium weight | `@include t-minor-medium` |
| Required indicator | `--vs-color-error` | Red asterisk | — |
| Helper text | `--t-detail-size` (12px), `--t-detail-w` (500) | Gray, 12px | `@include t-detail` |
| Error message | `--t-detail-size` (12px), `--vs-color-error` | Red, 12px | `@include t-detail` |
| Gap: label → control | `--vs-space-xs` (4px) | — | — |
| Gap: control → helper/error | `--vs-space-xs` (4px) | — | — |

> **Note:** Helper text and error messages use `--t-detail-size` (12px), not `--t-minor-size` (14px). The smaller size maintains clear hierarchy between the control label and its supporting annotation text.

## B4. Variants & modifiers

### When to use Default vs Small (size rule — all four controls)

Form controls ship in two sizes. Pick by **viewport class**, not by personal preference.

| Size | Control | Label | When to use |
|---|---|---|---|
| **Default** (Large) | 20×20 (checkbox/radio) · 34×14 track / ⌀20 thumb (switch) · 20px thumb (slider) | `--t-body-size` (16px) | Desktop and tablet (≥ 768px). Larger control reads at desk-distance and is comfortable at mouse precision. |
| **Small** | 16×16 (checkbox/radio) · 26×10 track / ⌀16 thumb (switch) · 16px thumb (slider) | `--t-minor-size` (14px) | Mobile (< 768px) and dense tabular contexts (settings tables, multi-column forms) on any breakpoint. |

Touch target is **always 48×48px minimum** at both sizes — small controls expand the hit area via `::before` pseudo-element, not by enlarging the visual control. The visible difference is purely in chrome density.

> **Rule of thumb:** if the user is touching the control with a finger, use Default for primary actions and Small only when the form has already-larger affordances nearby (e.g., a Small checkbox is fine inside a 56px-tall list row that's tappable everywhere). If the user is using a mouse, default to Default size; choose Small for compact dashboards, settings tables, or any "more controls per row" context.

Size classes: `.vs-checkbox--sm` · `.vs-radio--sm` · `.vs-switch--sm` · `.vs-slider--sm`.

### Switch color variants

The Switch ships in **four color variants**. Cobalt (Primary) is the default — pick a non-default variant only when the underlying setting maps to that brand role.

| Variant | Class | Track ON color | Thumb ON color | When to use |
|---|---|---|---|---|
| **Primary (Cobalt)** — default | `.vs-switch` (no modifier) | `--vs-color-primary` (`#1C6CDC`) | `--vs-color-primary` | All standard preferences, account settings, feature toggles. The default. |
| **Neutral (Gray)** | `.vs-switch--neutral` | `--vs-color-on-surface-2` (`#474B5E`) | `--vs-color-on-surface-2` | Muted on/off without action emphasis — visibility toggles in admin views, "show as draft" filters, dev-tool flags. Reads as administrative, not user-facing. |
| **Accent (Teal)** | `.vs-switch--accent` | `--vs-color-accent` (`#13BDC3`) | `--vs-color-accent` | Trust / accent contexts — "verified-only filter", optional Buyer Guarantee opt-in, accessibility-mode toggles. Pairs visually with the Filter Row's leading-icon Teal-600 (`--vs-teal-600`) ink. |
| **Error (Red)** | `.vs-switch--error` | `--vs-color-error` (`#DC1818`) | `--vs-color-error` | Destructive-context toggles where the ON state itself is dangerous — "Delete after 30 days", "Auto-cancel duplicate orders". Use sparingly; the Switch isn't a destructive button, it's a setting with consequence. |

> **Naming correction (May 2026).** Earlier drafts referred to the Teal variant as "Secondary/Teal." This was a pre-rebrand artifact — `--vs-color-secondary` is now Magenta (brand expression), not Teal. The Teal variant uses `--vs-color-accent`. There is **no Magenta Switch variant** — Magenta is brand expression, never an interactive control color.

### Switch responsive rule

Switch uses the system-wide size rule: **Default on desktop / tablet, Small on mobile.** Pick by viewport at the surface level — once the surface is rendered, every Switch on it uses the same size for visual rhythm.

Exception: when the Switch sits inside a dense settings table (rows ≤ 56px tall) at any breakpoint, use Small even on desktop. The container's density wins.

### Slider variants

**Value label (optional).** A tooltip-style value label can appear above the thumb on press/drag. Uses `--vs-color-inverse-surface` background with `--vs-color-inverse-on-surface` text, `--vs-radius-sm` border radius.

**Range slider.** When two thumbs are used (min/max range), the active track fills between the two thumbs. Both thumbs follow the same state rules independently.

**Range with numeric inputs.** For precision entry (price ranges, seat counts, date windows), a range slider can be paired with two numeric `<input>` fields — one left of the track for the minimum, one right for the maximum. Inputs are 32px tall, 8px radius, use `--t-minor-size` (14px, 400), and are centered text. Typing in an input moves the corresponding thumb; dragging a thumb updates the input. Width is content-driven (min 72px); long values (e.g. `$29,356`) may widen to ~88–104px.

> **Slider color role (April 2026).** The slider track fill and thumb were previously magenta. They are now **Cobalt 450** (`#1C6CDC`) via `--vs-color-primary`, matching the primary CTA rebrand. No component code change is required — the token already resolves to Cobalt. Contact-sheet demos have been updated.

## B5. States

Web is light-only (Vince, July 7 2026); dark theming is an APP concern.

### Checkbox

| State | Control box | Label |
|---|---|---|
| Rest unchecked | White bg, `outline` border, **no glyph** | `on-surface` |
| Rest checked | `primary` bg + border, **white ✓ checkmark always visible** | `on-surface` |
| Hover unchecked | 8% dark overlay on white bg | `on-surface` |
| Hover checked | 8% white overlay on `primary` bg, checkmark remains | `on-surface` |
| Focus (any) | Focus ring around control | `on-surface` |
| Pressed | 12% overlay (same color logic as hover) | `on-surface` |
| Disabled unchecked | `disabled-container` bg, `disabled-border` | `disabled-content` |
| Disabled checked | `disabled-container` bg, `disabled-content` border + `disabled-content` ✓ checkmark | `disabled-content` |
| Error unchecked | `outline-error` border | `on-surface` |
| Error checked | `error` bg + border, white ✓ checkmark | `on-surface` |
| Indeterminate | `primary` bg, **white horizontal dash (−)** instead of checkmark | `on-surface` |

> **Glyph rendering rule.** A checked checkbox **must** display a visible white ✓ checkmark inside the box — there is no "color-only" checked state. Indeterminate displays a white dash. This is enforced by the demo's pseudo-element rendering (positioned absolutely, sized as a fraction of the control box so the glyph scales) — see `vs-web-contact-sheet.html` `.vs-checkbox__control::after`.

### Radio Button

| State | Control | Label |
|---|---|---|
| Rest unselected | White bg, `outline` border, **no inner dot** | `on-surface` |
| Rest selected | `primary` border, **solid `primary`-filled dot in the centre** (always visible) | `on-surface` |
| Hover unselected | 8% dark overlay | `on-surface` |
| Hover selected | 8% dark overlay (on white bg of control), inner dot remains | `on-surface` |
| Focus | Focus ring | `on-surface` |
| Pressed | 12% overlay | `on-surface` |
| Disabled unselected | `disabled-container` bg, `disabled-border` | `disabled-content` |
| Disabled selected | `disabled-border` ring, **`disabled-content`-filled dot** | `disabled-content` |
| Error | `outline-error` border | `on-surface` |

> **Glyph rendering rule.** A selected radio **must** display a solid filled circle in the middle of the control. The outer ring stays white (or surface) when selected — only the border + the inner dot take `primary`. Dot diameter = exactly **50% of the OUTER control diameter** (10px in a 20px control, 8px in a 16px control — canonical Radio spec, Vince July 7 2026), sized `calc(var(--rd-size) / 2)` so it scales with `--rd-size` — see `.vs-radio__control::after` in `vs-web-contact-sheet.html`. Never size the dot with a `%` — an absolutely-positioned percentage resolves against the padding box *inside* the 2px border and renders the dot undersized (8px/6px — see Superseded values).

### Switch — full matrix

Per variant, the eight runtime states + three meta states:

| State | Track | Thumb | When |
|---|---|---|---|
| **Off, rest** | variant ON-color @ 40% (Neutral: `--vs-color-surface-container`) | white circle, left-aligned | Default OFF |
| Off, hover | track + `--vs-state-hover` dark overlay | thumb unchanged | Cursor over while OFF |
| Off, focus-visible | track unchanged | thumb unchanged + cobalt focus ring on track | Keyboard focus while OFF |
| Off, pressed | track + `--vs-state-pressed` dark overlay | thumb unchanged | Mouse-down / touch while OFF |
| **On, rest** | variant ON color (full) | filled variant-color circle, right-aligned | Default ON |
| On, hover | track + `--vs-state-hover` white overlay | thumb unchanged | Cursor over while ON |
| On, focus-visible | track unchanged | thumb unchanged + cobalt focus ring on track | Keyboard focus while ON |
| On, pressed | track + `--vs-state-pressed` white overlay | thumb unchanged | Mouse-down / touch while ON |
| **Disabled (Off)** | `--vs-color-disabled-container` track | `--vs-color-disabled-content` thumb, no shadow | `disabled` attribute, OFF |
| **Disabled (On)** | `--vs-color-disabled-container` track *(not variant color — disabled is variant-agnostic)* | `--vs-color-disabled-content` thumb, no shadow | `disabled` attribute, ON |
| **Loading (in-flight)** | track at variant ON or OFF color, slightly desaturated (60% opacity) | thumb replaced with 12px spinner (`--vs-color-on-primary` for ON, `--vs-color-on-surface-2` for OFF), `pointer-events: none` | Server save/load in progress |
| **Error (revert)** | track flashes `--vs-color-error` for `--vs-duration-slow`, then snaps back to previous state | thumb returns to previous position | Server rejected the toggle — pair with a Toast (see `messaging.md`) |
| **Read-only** | track at variant ON or OFF color, full saturation (legible) | thumb unchanged but `cursor: default`, `pointer-events: none` | Permission allows view but not change |

> **Glyph rendering rule (April 2026 update).** The thumb is the primary state cue: **ON = filled variant-color circle**; **OFF = white circle**. Track colour reinforces the cue but is secondary to thumb fill. This inverts the prior rule (where the thumb was white-on / colored-off) and aligns with the way the rest of the system communicates active selection — filled = on. This applies to all four variants. See the `.vs-switch` rules in `vs-web-contact-sheet.html`.

> **Disabled is variant-agnostic.** A disabled Error Switch and a disabled Cobalt Switch look identical — both fall back to the disabled gray. Variant identity is reserved for active states.

### Slider

| State | Track | Thumb |
|---|---|---|
| Rest | Active = `primary`, Inactive = `surface-container` | `primary`, white border ring |
| Hover | — | 8% white overlay state layer |
| Focus | Focus ring on thumb | — |
| Pressed / dragging | — | `--vs-shadow-control` lift, optional value label appears |
| Disabled | Both segments = `disabled-container` | `disabled-content` |

### Slider interaction (required behavior)

Sliders **must** be interactive in any rendered context (demos, prototypes, production). A static visual representation is not a slider — it is an illustration of one and should be labeled as such.

| Input | Behavior |
|---|---|
| **Mouse drag on thumb** | Thumb follows cursor along the track within `[min, max]`. Cursor: `grab` at rest, `grabbing` while dragging. |
| **Click on track** | Thumb jumps to the click position; for range sliders, the nearer thumb moves. |
| **Touch drag** | Same as mouse drag; uses native touch handling. |
| **Tab** | Focus moves onto the thumb; focus ring renders. |
| **Arrow Left / Down** | Decrement by `step` (default 1). |
| **Arrow Right / Up** | Increment by `step` (default 1). |
| **Page Up / Page Down** | Decrement / increment by ~10× step (browser-native for `<input type="range">`). |
| **Home / End** | Jump to `min` / `max`. |
| **Type in numeric input** (paired variant) | On `change`, parses the value, clamps into range, and moves the corresponding thumb. |

**Range-slider clamping:** when two thumbs are paired, the low thumb cannot exceed the high thumb's value, and vice versa — values clamp at parity (overlap allowed) but never cross. Implement with two layered native `<input type="range">` elements wired together via JS, or use a library that enforces the same constraint.

**Live readout (recommended):** for stand-alone sliders, render the current value next to the track via `aria-valuetext` and a visual `<span>` that updates on `input`. For paired numeric-input variants, the inputs themselves are the live readout.

**Disabled:** track, fill, and thumb desaturate to `--vs-color-disabled-container` / `--vs-color-disabled-content`; cursor becomes `not-allowed`; thumb shadow is removed. The control does not respond to drag, click, or keyboard.

## B6. Rules — do / don't

### Checkbox label placement

- Label is always to the **right** of the control by default.
- Label and control are vertically centered when label is single line.
- Multi-line labels: control aligns to the top of the first line.
- Gap between control and label: `--vs-space-sm` (8px).

### Radio group rules

- Wrap in `<fieldset>` with `<legend>` for screen readers.
- Exactly one option should be pre-selected when a default exists.
- If no option should be default, all start unselected.
- Users cannot deselect a radio button by clicking it again — use a checkbox if "none" is a valid option.
- Vertical stacking is preferred; horizontal only for 2–3 very short options.
- Gap between items: `--vs-space-md` (12px) vertical.

### Grouping (fieldset/legend)

Checkbox and radio groups always use:
```html
<fieldset>
  <legend>Group label</legend>
  <!-- controls -->
</fieldset>
```
`<fieldset>` has `border: none` — the default browser border is removed. `<legend>` uses the same label token styling.

### Switch label behavior

- Optional labels ("On" / "Off") appear to the right of the switch.
- The label reflects the current state: "Notifications on" when toggled on.
- Microcopy uses `--t-body-size` (16px) at `--t-body-w` (400 Regular) by default; `--t-minor-size` (14px) on Small variant. Color: `--vs-color-on-surface`.
- **Length cap:** label ≤ 60 characters (one line). Don't write a Switch label that wraps to two lines — split into a heading + setting label, or use a Checkbox + form pattern.
- If there is no visible label, a visually hidden label or `aria-label` is required.

### Switch — Do / Don't

**Do:**
- Use Cobalt (default) unless the underlying setting maps to a specific brand role.
- Use immediate-effect language: "Notifications on" reads better than "Enable notifications" because the Switch toggles state, not actions.
- Pair Switch state with `aria-checked` updates and an optional Toast for confirmation on writes that succeed silently.
- Use Loading state (`vs-switch--loading`) when a server write is in flight — the user shouldn't be able to toggle again before the previous request resolves.

**Don't:**
- Use a Switch in a form that requires submit. That's a Checkbox. Switches imply "this just changed your account state."
- Use the Error variant for general destructive flows — that's a Destructive Button. Error Switch is reserved for *settings whose ON state is itself dangerous*.
- Add Magenta as a Switch variant. Magenta is brand expression; controls don't use it.
- Hide the Loading state. If the toggle takes more than ~200ms to resolve, surface the in-flight state — silent latency erodes trust.
- Use Enter to toggle. Per `role="switch"` ARIA convention, only Space activates.
- Drag the thumb. The Switch is not a slider.

### Usage guidance — picking the right control

The four controls are not interchangeable. This is the decision rule.

| Question | Use this | Not this |
|---|---|---|
| Is each option independent and the user can pick zero, one, or many? | **Checkbox** | Radio (mutually exclusive only) |
| Is each option mutually exclusive — exactly one selection at a time? | **Radio** | Checkbox; Switch (Switches are immediate, Radios commit on submit) |
| Is the action immediate (a setting, not a form field) — toggling it takes effect now? | **Switch** | Checkbox (Checkboxes typically commit on form submit) |
| Is the value continuous along a numeric range? | **Slider** | Numeric input (use input alone for precise typed values; slider for tactile selection) |
| Is the value a numeric range (min and max)? | **Range slider** with paired numeric inputs | Two separate sliders (cannot enforce min ≤ max constraint visually) |

**Common mistakes:**

- **Switch instead of Checkbox** for "Email me marketing offers" inside a checkout form → Checkboxes commit on submit; Switches imply "this just changed your account state." Wrong primitive for an unsaved form.
- **Radio for "Select all that apply"** → Radio enforces mutual exclusion; Checkbox is what's needed.
- **Slider for a 4-option choice** → Sliders are continuous. Use Segmented Toggle (Part D in this file) or Radio for discrete values.
- **Slider with no live readout** → Users need to know the current value; provide either a paired numeric input or a live `aria-valuetext` + visible value span.

Platform boundary: this spec is web-only; the app equivalent is `components-inputs.md` (app package).

## B7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Control label | option / setting name | product copy | Switch: ≤ 60 characters, one line — never wrap (§B6); checkbox multi-line labels top-align the control (§B6) | required — visible, or visually hidden / `aria-label` |
| `<legend>` (group label) | group name | product copy | not specified — see findings log | required for checkbox/radio groups |
| Checked / selected / on state | boolean per control | user input or persisted setting | — | see per-control defaults (§B6: radio pre-selection rules) |
| Slider value(s) | current numeric value / min+max pair | user input, clamped into `[min, max]`; range thumbs never cross (§B5) | numeric inputs widen content-driven, min 72px → ~88–104px for long values (§B4) | initial `value` attribute |
| Slider live readout | formatted value (e.g. `$50`) | mirrors `aria-valuetext` + visible span, updates on `input` (§B5) | `tabular-nums` where rendered | recommended — required for stand-alone sliders |
| Helper / error text | supporting annotation | product copy / validation | not specified — see findings log | optional / conditional |

### Empty / loading / no-data states (form context)

Form controls don't have a true "empty" state — a checkbox without a label is malformed. But surrounding form contexts do:

| Scenario | Treatment |
|---|---|
| Form is loading data and controls aren't ready yet | Render a skeleton in place of the control + label, not a disabled control. Disabled implies "available but not now"; skeleton implies "data is in flight." |
| Form submission is in flight | Disable all controls + show a spinner near the submit button. Don't lock fields with a loading spinner replacing them. |
| Form succeeded | Replace the form with a success state (Toast, Alert, or full-surface confirmation per `messaging.md`). Don't re-render disabled fields. |
| No options to choose from (e.g., empty radio group) | Render a single-line empty state ("No delivery options for this venue"), not an empty `<fieldset>`. |

## B8. Copy & voice

- Control labels and legends render in sentence case in every reference example in this spec ("I agree to the terms", "Delivery method", "Email notifications"). No explicit case rule exists in the source — recorded in the findings log; follow the reference examples.
- Switch copy uses **immediate-effect, state-reflecting language**: "Notifications on" reads better than "Enable notifications" because the Switch toggles state, not actions (§B6).
- Switch labels cap at 60 characters, one line (§B6).
- Generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know) — settings and form copy stays plain, direct, and trustworthy; consequence-carrying toggles (Error variant) name the consequence plainly ("Auto-cancel duplicate orders"), never alarmist.

## B9. Reference markup & CSS

### Checkbox

```css
.vs-checkbox {
  display: inline-flex;
  align-items: center;
  gap: var(--vs-space-sm);          /* 8px */
  position: relative;
  cursor: pointer;
}

/* Visually hide the native input but keep it focusable */
.vs-checkbox input {
  position: absolute;
  width: 1px; height: 1px;
  opacity: 0;
  pointer-events: none;
}

.vs-checkbox__control {
  width: 20px;
  height: 20px;
  border: 2px solid var(--vs-color-outline);
  border-radius: var(--vs-radius-xs);
  background-color: var(--vs-color-surface);
  position: relative;
  transition: var(--vs-transition-state);
  flex-shrink: 0;
  display: inline-block;
}

/* Checkmark glyph — visible only when checked */
.vs-checkbox__control::after {
  content: '';
  position: absolute;
  inset: 0;
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'><path d='M5 10.5l3.5 3.5L15 7' stroke='white' stroke-width='2.5' fill='none' stroke-linecap='round' stroke-linejoin='round'/></svg>");
  background-size: 60% 60%;
  background-position: center;
  background-repeat: no-repeat;
  opacity: 0;
  transition: var(--vs-transition-overlay);
}

/* Hit area */
.vs-checkbox__control::before {
  content: '';
  position: absolute;
  inset: -14px;  /* expands to 48×48 touch target */
}

/* Checked */
.vs-checkbox input:checked ~ .vs-checkbox__control {
  background-color: var(--vs-color-primary);
  border-color: var(--vs-color-primary);
}
.vs-checkbox input:checked ~ .vs-checkbox__control::after {
  opacity: 1;
}

/* Indeterminate */
.vs-checkbox input:indeterminate ~ .vs-checkbox__control {
  background-color: var(--vs-color-primary);
  border-color: var(--vs-color-primary);
}
.vs-checkbox input:indeterminate ~ .vs-checkbox__control::after {
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'><line x1='5' y1='10' x2='15' y2='10' stroke='white' stroke-width='2.5' stroke-linecap='round'/></svg>");
  opacity: 1;
}

/* Hover state layer */
.vs-checkbox:hover .vs-checkbox__control {
  background-color: color-mix(in srgb, var(--vs-color-on-surface) calc(var(--vs-state-hover) * 100%), var(--vs-color-surface));
}

/* Focus-visible */
.vs-checkbox input:focus-visible ~ .vs-checkbox__control {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color);
  outline-offset: var(--vs-focus-ring-offset);
}

/* Disabled */
.vs-checkbox input:disabled ~ .vs-checkbox__control {
  background-color: var(--vs-color-disabled-container);
  border-color: var(--vs-color-disabled-border);
}
.vs-checkbox input:disabled:checked ~ .vs-checkbox__control {
  background-color: var(--vs-color-disabled-container);
  border-color: var(--vs-color-disabled-content);
}
.vs-checkbox input:disabled ~ .vs-checkbox__label {
  color: var(--vs-color-disabled-content);
}

/* Error */
.vs-checkbox--error .vs-checkbox__control {
  border-color: var(--vs-color-outline-error);
}
.vs-checkbox--error input:checked ~ .vs-checkbox__control {
  background-color: var(--vs-color-error);
  border-color: var(--vs-color-error);
}

/* Small size variant — mobile/dense */
.vs-checkbox--sm .vs-checkbox__control { width: 16px; height: 16px; }
.vs-checkbox--sm .vs-checkbox__label { font-size: var(--t-minor-size); }
```

```html
<!-- Default: standalone checkbox -->
<label class="vs-checkbox">
  <input type="checkbox">
  <span class="vs-checkbox__control"></span>
  <span class="vs-checkbox__label">I agree to the terms</span>
</label>

<!-- Checked + small variant -->
<label class="vs-checkbox vs-checkbox--sm">
  <input type="checkbox" checked>
  <span class="vs-checkbox__control"></span>
  <span class="vs-checkbox__label">Save my preferences</span>
</label>

<!-- Error state with message -->
<label class="vs-checkbox vs-checkbox--error">
  <input type="checkbox" aria-invalid="true" aria-describedby="terms-err">
  <span class="vs-checkbox__control"></span>
  <span class="vs-checkbox__label">I agree to the terms</span>
</label>
<div id="terms-err" class="vs-form-error">You must accept the terms to continue.</div>

<!-- Group with fieldset -->
<fieldset class="vs-checkbox-group">
  <legend>Notification preferences</legend>
  <label class="vs-checkbox"><input type="checkbox" checked><span class="vs-checkbox__control"></span><span class="vs-checkbox__label">Email</span></label>
  <label class="vs-checkbox"><input type="checkbox"><span class="vs-checkbox__control"></span><span class="vs-checkbox__label">SMS</span></label>
  <label class="vs-checkbox"><input type="checkbox"><span class="vs-checkbox__control"></span><span class="vs-checkbox__label">Push</span></label>
</fieldset>
```

### Radio Button

```css
.vs-radio {
  display: inline-flex;
  align-items: center;
  gap: var(--vs-space-sm);
  position: relative;
  cursor: pointer;
}

/* Visually hide native input */
.vs-radio input {
  position: absolute;
  width: 1px; height: 1px;
  opacity: 0;
  pointer-events: none;
}

.vs-radio__control {
  --rd-size: 20px;
  width: var(--rd-size);
  height: var(--rd-size);
  border: 2px solid var(--vs-color-outline);
  border-radius: var(--vs-radius-full);
  background-color: var(--vs-color-surface);
  position: relative;
  transition: var(--vs-transition-state);
  flex-shrink: 0;
  display: inline-block;
}

/* Inner dot — visible only when selected. Dot Ø = 50% of the OUTER ring Ø
   (canonical Radio spec, Vince July 7 2026): 10px in the 20px control, 8px in the
   16px small. calc(), never % — a % here resolves against the padding box inside
   the 2px border and renders the dot undersized. */
.vs-radio__control::after {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  width: calc(var(--rd-size) / 2);
  height: calc(var(--rd-size) / 2);
  border-radius: var(--vs-radius-full);
  background-color: var(--vs-color-primary);
  transform: translate(-50%, -50%) scale(0);
  transition: transform var(--vs-duration-fast) var(--vs-ease-standard);
}

/* Hit area */
.vs-radio__control::before {
  content: '';
  position: absolute;
  inset: -14px;
}

/* Selected */
.vs-radio input:checked ~ .vs-radio__control {
  border-color: var(--vs-color-primary);
}
.vs-radio input:checked ~ .vs-radio__control::after {
  transform: translate(-50%, -50%) scale(1);
}

/* Hover */
.vs-radio:hover .vs-radio__control {
  background-color: color-mix(in srgb, var(--vs-color-on-surface) calc(var(--vs-state-hover) * 100%), var(--vs-color-surface));
}

/* Focus-visible */
.vs-radio input:focus-visible ~ .vs-radio__control {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color);
  outline-offset: var(--vs-focus-ring-offset);
}

/* Disabled */
.vs-radio input:disabled ~ .vs-radio__control {
  background-color: var(--vs-color-disabled-container);
  border-color: var(--vs-color-disabled-border);
}
.vs-radio input:disabled:checked ~ .vs-radio__control::after {
  background-color: var(--vs-color-disabled-content);
}
.vs-radio input:disabled ~ .vs-radio__label {
  color: var(--vs-color-disabled-content);
}

/* Error */
.vs-radio--error .vs-radio__control {
  border-color: var(--vs-color-outline-error);
}

/* Small variant */
.vs-radio--sm .vs-radio__control { --rd-size: 16px; }
.vs-radio--sm .vs-radio__label { font-size: var(--t-minor-size); }

/* prefers-reduced-motion — drop the dot scale-in */
@media (prefers-reduced-motion: reduce) {
  .vs-radio__control::after { transition-duration: 0.01ms; }
}
```

```html
<!-- Group of radio options -->
<fieldset class="vs-radio-group">
  <legend>Delivery method</legend>
  <label class="vs-radio">
    <input type="radio" name="delivery" value="electronic" checked>
    <span class="vs-radio__control"></span>
    <span class="vs-radio__label">Electronic transfer</span>
  </label>
  <label class="vs-radio">
    <input type="radio" name="delivery" value="mobile">
    <span class="vs-radio__control"></span>
    <span class="vs-radio__label">Mobile entry</span>
  </label>
  <label class="vs-radio">
    <input type="radio" name="delivery" value="paper">
    <span class="vs-radio__control"></span>
    <span class="vs-radio__label">Paper tickets</span>
  </label>
</fieldset>

<!-- Small variant in a dense settings table -->
<label class="vs-radio vs-radio--sm">
  <input type="radio" name="delivery" value="email">
  <span class="vs-radio__control"></span>
  <span class="vs-radio__label">Email delivery</span>
</label>
```

### Switch

```css
.vs-switch {
  display: inline-flex;
  align-items: center;
  gap: var(--vs-space-sm);
  cursor: pointer;
  position: relative;
}

.vs-switch input {
  position: absolute;
  width: 1px; height: 1px;
  opacity: 0;
  pointer-events: none;
}

.vs-switch__track {
  --tr-w: 34px;                                        /* Default (Medium) — web overhanging-thumb geometry */
  --tr-h: 14px;
  --switch-on-color: var(--vs-color-primary);          /* override per variant */
  --switch-focus-color: var(--vs-focus-ring-color);    /* override per variant */
  --switch-off-track: color-mix(in srgb, var(--switch-on-color) 40%, transparent);  /* OFF track = variant @ 40% (§B3) */
  width: var(--tr-w);
  height: var(--tr-h);
  border-radius: var(--vs-radius-full);
  background-color: var(--switch-off-track);
  position: relative;
  transition: var(--vs-transition-state);
  flex-shrink: 0;
}

/* Hit area — expands the track to a 48×48 target at either size */
.vs-switch__track::before {
  content: '';
  position: absolute;
  inset: calc((48px - var(--tr-h)) / -2) calc((48px - var(--tr-w)) / -2);
}

/* State-layer overlay (hover/pressed). Color is currentColor so it inherits
   the right ink: dark on light track when OFF, white on saturated track when ON. */
.vs-switch__track::after {
  content: '';
  position: absolute;
  inset: 0;
  border-radius: inherit;
  background-color: var(--vs-color-on-surface);
  opacity: 0;
  transition: var(--vs-transition-overlay);
  pointer-events: none;
}
.vs-switch:hover .vs-switch__track::after            { opacity: var(--vs-state-hover); }
.vs-switch input:active ~ .vs-switch__track::after   { opacity: var(--vs-state-pressed); }

.vs-switch__thumb {
  --thumb-size: calc(var(--tr-h) + 6px);      /* ⌀20 on the 14px track — overhangs 3px top/bottom */
  width: var(--thumb-size);
  height: var(--thumb-size);
  border-radius: var(--vs-radius-full);
  background-color: var(--vs-color-surface);  /* OFF: white circle */
  position: absolute;
  top: 50%;
  left: 0;                                    /* OFF: thumb at the track's left end */
  transform: translateY(-50%);
  box-shadow: var(--vs-shadow-control);
  z-index: 1;                                 /* stays above the track's state-layer overlay */
  transition:
    left              var(--vs-duration-base) var(--vs-ease-standard),
    background-color  var(--vs-duration-fast)  var(--vs-ease-standard);
}

/* On state — filled variant color thumb on full-color track */
.vs-switch input:checked ~ .vs-switch__track {
  background-color: var(--switch-on-color);
}
.vs-switch input:checked ~ .vs-switch__track .vs-switch__thumb {
  left: calc(100% - var(--thumb-size));        /* slides to the track's right end */
  background-color: var(--switch-on-color);    /* filled color circle */
}

/* When ON, the state-layer overlay should be white (light ink on saturated track) */
.vs-switch input:checked ~ .vs-switch__track::after {
  background-color: var(--vs-color-on-primary);  /* white */
}

/* Focus-visible */
.vs-switch input:focus-visible ~ .vs-switch__track {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--switch-focus-color);
  outline-offset: var(--vs-focus-ring-offset);
}

/* Disabled (variant-agnostic — always disabled gray) */
.vs-switch input:disabled ~ .vs-switch__track {
  background-color: var(--vs-color-disabled-container) !important;
  cursor: not-allowed;
}
.vs-switch input:disabled ~ .vs-switch__track .vs-switch__thumb {
  background-color: var(--vs-color-disabled-content) !important;
  box-shadow: none;
}
.vs-switch input:disabled ~ .vs-switch__track::after { display: none; }

/* ─── Variants ─── (Small variant keeps these too — they only change colors) */
.vs-switch--neutral .vs-switch__track {
  --switch-on-color: var(--vs-color-on-surface-2);
  --switch-off-track: var(--vs-color-surface-container);  /* Neutral OFF track is the flat container gray (§B3) */
}
.vs-switch--accent  .vs-switch__track { --switch-on-color: var(--vs-color-accent); }
.vs-switch--error   .vs-switch__track {
  --switch-on-color: var(--vs-color-error);
  --switch-focus-color: var(--vs-color-outline-error);
}

/* ─── Loading state (in-flight server save) ─── */
.vs-switch--loading .vs-switch__track {
  opacity: 0.6;
  pointer-events: none;
}
.vs-switch--loading .vs-switch__thumb {
  background: transparent;
  box-shadow: none;
}
.vs-switch--loading .vs-switch__thumb::before {
  content: '';
  display: block;
  width: 12px;
  height: 12px;
  margin: calc((var(--thumb-size) - 12px) / 2);
  border: 2px solid currentColor;
  border-right-color: transparent;
  border-radius: var(--vs-radius-full);
  animation: vs-spin 800ms var(--vs-ease-linear) infinite;
}

/* ─── Error state — track flashes red, then reverts ─── */
.vs-switch--error-flash .vs-switch__track {
  background-color: var(--vs-color-error);
  animation: vs-switch-error-flash var(--vs-duration-slow) var(--vs-ease-standard);
}
@keyframes vs-switch-error-flash {
  0%   { background-color: var(--vs-color-error); }
  100% { background-color: var(--switch-off-track); }
}

/* ─── Read-only state ─── */
.vs-switch--readonly .vs-switch__track {
  cursor: default;
  pointer-events: none;
}
.vs-switch--readonly .vs-switch__track::after { display: none; }

/* Small size variant — 26×10 track; thumb auto-derives to ⌀16 (track h + 6px) */
.vs-switch--sm .vs-switch__track { --tr-w: 26px; --tr-h: 10px; }
.vs-switch--sm .vs-switch__label { font-size: var(--t-minor-size); }

/* Default label type */
.vs-switch__label {
  font-size: var(--t-body-size);
  font-weight: var(--t-body-w);
  line-height: var(--t-body-lh);
  color: var(--vs-color-on-surface);
}

/* prefers-reduced-motion — keep slide visible but instant */
@media (prefers-reduced-motion: reduce) {
  .vs-switch__thumb { transition-duration: 0.01ms; }
  .vs-switch--loading .vs-switch__thumb::before { animation: none; }
  .vs-switch--error-flash .vs-switch__track { animation: none; }
}
```

```html
<!-- Default switch -->
<label class="vs-switch">
  <input type="checkbox" role="switch" checked>
  <span class="vs-switch__track">
    <span class="vs-switch__thumb"></span>
  </span>
  <span class="vs-switch__label">Email notifications</span>
</label>

<!-- Off, with state-reflecting label -->
<label class="vs-switch">
  <input type="checkbox" role="switch">
  <span class="vs-switch__track">
    <span class="vs-switch__thumb"></span>
  </span>
  <span class="vs-switch__label">Push notifications off</span>
</label>

<!-- Small variant in a dense settings table -->
<label class="vs-switch vs-switch--sm">
  <input type="checkbox" role="switch" checked>
  <span class="vs-switch__track">
    <span class="vs-switch__thumb"></span>
  </span>
  <span class="vs-switch__label">Auto-save drafts</span>
</label>

<!-- Neutral variant — admin / muted toggle -->
<label class="vs-switch vs-switch--neutral">
  <input type="checkbox" role="switch">
  <span class="vs-switch__track"><span class="vs-switch__thumb"></span></span>
  <span class="vs-switch__label">Show as draft</span>
</label>

<!-- Accent (Teal) variant — trust / verified-only toggle -->
<label class="vs-switch vs-switch--accent">
  <input type="checkbox" role="switch" checked>
  <span class="vs-switch__track"><span class="vs-switch__thumb"></span></span>
  <span class="vs-switch__label">Verified sellers only</span>
</label>

<!-- Error variant — destructive-context toggle -->
<label class="vs-switch vs-switch--error">
  <input type="checkbox" role="switch">
  <span class="vs-switch__track"><span class="vs-switch__thumb"></span></span>
  <span class="vs-switch__label">Auto-cancel duplicate orders</span>
</label>

<!-- Loading state (preference save in flight) -->
<label class="vs-switch vs-switch--loading" aria-busy="true">
  <input type="checkbox" role="switch" checked disabled>
  <span class="vs-switch__track"><span class="vs-switch__thumb"></span></span>
  <span class="vs-switch__label">Email notifications <span class="vs-sr-only">— saving</span></span>
</label>

<!-- Read-only state — visible but not changeable -->
<label class="vs-switch vs-switch--readonly">
  <input type="checkbox" role="switch" checked aria-readonly="true" tabindex="0">
  <span class="vs-switch__track"><span class="vs-switch__thumb"></span></span>
  <span class="vs-switch__label">Two-factor authentication (managed by your admin)</span>
</label>
```

### Slider

```css
.vs-slider {
  --track-h: 4px;
  --thumb-size: 20px;
  width: 100%;
  position: relative;
  padding: calc((48px - var(--thumb-size)) / 2) 0;  /* 48×48 hit area */
}

.vs-slider__label-row {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: var(--vs-space-xs);
  font-size: var(--t-minor-size);
}

.vs-slider__label-row .vs-slider__value {
  font-weight: var(--t-minor-w-med);
  color: var(--vs-color-on-surface);
}

/* Native <input type="range"> as the slider */
.vs-slider__input {
  -webkit-appearance: none;
  appearance: none;
  width: 100%;
  height: var(--track-h);
  background: linear-gradient(
    to right,
    var(--vs-color-primary) 0%,
    var(--vs-color-primary) var(--vs-slider-progress, 50%),
    var(--vs-color-surface-container) var(--vs-slider-progress, 50%),
    var(--vs-color-surface-container) 100%
  );
  border-radius: var(--vs-radius-full);
  outline: none;
  cursor: pointer;
  transition: background var(--vs-duration-fast) var(--vs-ease-standard);
}

/* Thumb — WebKit */
.vs-slider__input::-webkit-slider-thumb {
  -webkit-appearance: none;
  width: var(--thumb-size);
  height: var(--thumb-size);
  border-radius: var(--vs-radius-full);
  background: var(--vs-color-primary);
  border: 2px solid var(--vs-color-on-primary);
  cursor: grab;
  transition: box-shadow var(--vs-duration-fast) var(--vs-ease-standard);
  box-shadow: 0 0 0 1px var(--vs-color-outline);  /* rest */
}
.vs-slider__input::-webkit-slider-thumb:active {
  cursor: grabbing;
  box-shadow: var(--vs-shadow-control);
}

/* Thumb — Firefox */
.vs-slider__input::-moz-range-thumb {
  width: var(--thumb-size);
  height: var(--thumb-size);
  border-radius: var(--vs-radius-full);
  background: var(--vs-color-primary);
  border: 2px solid var(--vs-color-on-primary);
  cursor: grab;
  box-shadow: 0 0 0 1px var(--vs-color-outline);
}
.vs-slider__input::-moz-range-thumb:active {
  cursor: grabbing;
  box-shadow: var(--vs-shadow-control);
}

/* Focus ring on thumb */
.vs-slider__input:focus-visible::-webkit-slider-thumb {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color);
  outline-offset: var(--vs-focus-ring-offset);
}
.vs-slider__input:focus-visible::-moz-range-thumb {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color);
  outline-offset: var(--vs-focus-ring-offset);
}

/* Disabled */
.vs-slider__input:disabled {
  background: var(--vs-color-disabled-container);
  cursor: not-allowed;
}
.vs-slider__input:disabled::-webkit-slider-thumb {
  background: var(--vs-color-disabled-content);
  border-color: var(--vs-color-disabled-container);
  box-shadow: none;
  cursor: not-allowed;
}
.vs-slider__input:disabled::-moz-range-thumb {
  background: var(--vs-color-disabled-content);
  border-color: var(--vs-color-disabled-container);
  box-shadow: none;
  cursor: not-allowed;
}

/* Small variant */
.vs-slider--sm { --thumb-size: 16px; }

/* prefers-reduced-motion */
@media (prefers-reduced-motion: reduce) {
  .vs-slider__input,
  .vs-slider__input::-webkit-slider-thumb,
  .vs-slider__input::-moz-range-thumb { transition-duration: 0.01ms; }
}
```

```html
<!-- Single-thumb slider with label and value -->
<div class="vs-slider">
  <div class="vs-slider__label-row">
    <label for="price-slider">Max price</label>
    <span class="vs-slider__value" id="price-value">$50</span>
  </div>
  <input
    type="range"
    id="price-slider"
    class="vs-slider__input"
    min="0" max="500" step="5" value="50"
    aria-valuetext="$50"
    style="--vs-slider-progress: 10%;"
    oninput="document.getElementById('price-value').textContent = '$' + this.value;
             this.style.setProperty('--vs-slider-progress', (this.value / this.max * 100) + '%');"
  >
</div>

<!-- Range slider with two numeric inputs -->
<div class="vs-slider vs-slider--range">
  <div class="vs-slider__label-row">
    <label>Price range</label>
  </div>
  <div class="vs-slider__range-row">
    <input type="number" class="vs-slider__num" min="0" max="500" value="50" aria-label="Minimum price">
    <div class="vs-slider__track-wrapper">
      <input type="range" class="vs-slider__input vs-slider__input--low"  min="0" max="500" step="5" value="50"  aria-label="Minimum price slider">
      <input type="range" class="vs-slider__input vs-slider__input--high" min="0" max="500" step="5" value="350" aria-label="Maximum price slider">
    </div>
    <input type="number" class="vs-slider__num" min="0" max="500" value="350" aria-label="Maximum price">
  </div>
</div>
```

## B10. Accessibility

### Checkbox

- `<input type="checkbox">` — native element preferred over ARIA.
- `aria-checked="true"` / `"false"` / `"mixed"` for indeterminate.
- Group related checkboxes in `<fieldset>` with `<legend>`.
- Label must always be associated via `<label for="">` or wrapping `<label>`.
- Error state: `aria-invalid="true"` + `aria-describedby` pointing to error message.
- Disabled: `disabled` attribute (not `aria-disabled` alone — native disabled removes from tab order).

### Radio Button

- `<input type="radio" name="groupname">` — native element preferred.
- All radios in a group share the same `name` attribute.
- `<fieldset>` + `<legend>` is required for screen reader group context.
- Error: `aria-invalid="true"` on inputs, `aria-describedby` pointing to error message.

### Switch

- Use `role="switch"` + `aria-checked="true"/"false"`.
- Native `<input type="checkbox">` styled as a switch is also acceptable (most accessible — gets keyboard, focus, and ARIA for free).
- Must have an accessible name via `<label>`, `aria-label`, or `aria-labelledby`.
- Changing state is immediate — do not require a separate submit action.
- Announce state change to screen readers via `aria-live` or `aria-checked` update.
- For Loading state, set `aria-busy="true"` on the Switch and announce "Saving…" via an `aria-live="polite"` region near the control.
- For Error state, set `aria-invalid="true"` until the user acknowledges; pair with a `role="alert"` Toast or inline Field Error (see `messaging.md`).
- Read-only state: use `aria-readonly="true"` and `tabindex="0"` (focusable but inert) — do NOT use `disabled`, which removes from tab order entirely.

**Switch keyboard model**

| Key | Action |
|---|---|
| Tab / Shift+Tab | Move focus to / away from the Switch. Focus ring renders on the track. |
| Space | Toggle the Switch. Native `<input type="checkbox">` handles this; `role="switch"` on a `<div>` requires an explicit handler. |
| Enter | **Does nothing** — per `role="switch"` ARIA convention, only Space activates. (This differs from `role="checkbox"`, where Enter also works in some UAs.) |

Touch / pointer:
- **Tap** the track or thumb to toggle. Drag is **not supported** — the Switch is not a slider. If you need drag, you've picked the wrong primitive.
- Hit area is ≥ 48×48 via `::before` expansion on the track, regardless of visual size.

### Slider

- Native `<input type="range">` is preferred — it gets keyboard, focus, and ARIA roles for free.
- `aria-label`, `aria-labelledby`, or visible `<label>` required.
- `aria-valuemin`, `aria-valuemax`, `aria-valuenow` required.
- `aria-valuetext` recommended when the raw number needs context (e.g. "$50" not "50").
- Keyboard: Arrow keys adjust value. Home/End jump to min/max. Page Up/Down adjust by larger step.

Reduced-motion behavior is in the §B9 CSS (`prefers-reduced-motion` blocks per control).

## B11. Anti-drift contract

> **You may change:** content in the §B7 slots, and size/variant selection from §B4 (per the size rule and Switch variant table).
> **You may NOT change:** class names, DOM structure, token bindings, states, glyph rendering rules (✓ checkmark always visible · filled radio dot · switch ON = filled color thumb / OFF = white thumb · sliders always interactive), dimensions, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** these components may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART C — TOGGLE BUTTON

## C1. Purpose & where used

A labelled button that snaps between two visual states (off ↔ on) with immediate effect — no form submit. Toggle Buttons live inline with content on filter/option surfaces: popular listing perks ("Super Seller", "Instant Delivery"), view options, and binary choices that read best as a short label.

> **New canon (Vince, July 7 2026).** The Toggle Button is a **labelled rounded rectangle** — `--vs-radius-xs` (4px) corners, padding `--vs-space-sm` (8px) top/bottom and `--vs-space-md` (12px) sides. This replaces the earlier icon-only circular model (see Superseded values). The Teal selected treatment (June 5 2026 exception) carries over, **re-anchored to teal-600 `#086E88` for hovered/selected** (Vince, July 7 2026 — see §C5).

Use a Toggle Button when:
- The user is toggling a single self-contained option that applies **immediately** and persists.
- A short text label carries the meaning — the label IS the control.
- The option may sit next to directly-related options — adjacent related toggles compose into a Segmented Toggle (Part D below).

## C2. Anatomy

```
┌──────────────────┐             ┌──────────────────┐
│   Super Seller   │  ← Off      │▒  Super Seller  ▒│  ← On (selected)
└──────────────────┘             └──────────────────┘
  ↑                                ↑
  Rounded rectangle:               Same geometry — teal-600 @ 12% fill,
  radius --vs-radius-xs (4px)      teal-600 border + teal-600 label
  1px --vs-color-outline border
  padding: --vs-space-sm (8px) top/bottom · --vs-space-md (12px) sides
```

Each Toggle Button is a real `<button>` carrying `aria-pressed`. The label is required and visible. No icon slot is documented — the retired demo's emoji glyphs were dropped July 7 2026; if a leading-icon toggle is needed, register the glyph in `shared/icons.md` and surface the slot spec (size/gap) to Vince before building.

## C3. Dimensions & tokens

| Property | Token | Value |
|---|---|---|
| Padding (top/bottom) | `--vs-space-sm` | 8px |
| Padding (sides) | `--vs-space-md` | 12px |
| Border radius | `--vs-radius-xs` | 4px |
| Border | 1px `--vs-color-outline` | `#D3D3DC` |
| Height | padding-driven | no fixed height — label line-height + 16px |
| Label size | `--t-detail-size` | 12px |
| Label weight | `--t-detail-w` | constant in EVERY state — never bumps when selected (geometry never moves; Vince, July 7 2026) |
| Background (rest) | `--vs-color-surface` | `#FFFFFF` |
| Label ink (rest) | `--vs-color-on-surface-2` | `#474B5E` |
| Transition | `--vs-transition-state` | 150ms standard |

Selected-state color bindings are in §C5.

## C4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Default | `.vs-toggle` | — | any standalone immediate-effect labelled toggle |
| Segmented member | `.vs-seg > .vs-toggle` | corners/borders collapse per Part D | the toggle is directly related to its neighbors |

One size — the padding recipe is the size. No `--sm`/`--lg` modifiers.

## C5. States

| State | Background | Border | Label |
|---|---|---|---|
| Off (rest) | `--vs-color-surface` | 1px `--vs-color-outline` | `--vs-color-on-surface-2` |
| Off (hover) | `--vs-color-accent-container` | `--vs-color-on-accent-container` | `--vs-color-on-accent-container` |
| Off (focus-visible) | `--vs-color-surface` | 1px `--vs-color-outline` + cobalt focus ring | `--vs-color-on-surface-2` |
| **On / selected (rest)** | `--vs-color-accent-container` | `--vs-color-on-accent-container` | `--vs-color-on-accent-container` |
| On (hover) | `--vs-color-accent-container` | `--vs-color-on-accent-container` | `--vs-color-on-accent-container` |
| On (focus-visible) | `--vs-color-accent-container` | `--vs-color-on-accent-container` + cobalt focus ring | `--vs-color-on-accent-container` |
| Disabled | `--vs-color-surface` | `--vs-color-disabled-border` | `--vs-color-disabled-content` |

> **Teal selected state — deliberate exception (Vince, June 5 2026; re-anchored July 7 2026).** Toggle Button and Segmented Toggle use **Teal** for the hovered and selected states — Vince, July 7 2026 (verbatim): *"The toggles should be #086E88 when hovered/selected."* `#086E88` = `--vs-teal-600` = `--vs-color-on-accent-container` (the semantic on-container role). Ink + border = `--vs-color-on-accent-container`; hovered **and** selected fill = `--vs-color-accent-container` (`#DAFAFB` = `--vs-teal-100`) — the proper container / on-container pair (Vince, July 7 2026 visual pass: "background is accent-container #DAFAFB"; ink on the fill 5.3:1 ✓ AA, on white 5.8:1 ✓). This stays an intentional exception to the system-wide "selection = Cobalt" rule (which still governs nav, chips, pickers, tabs). These two controls express selection in the teal accent family; everything else stays Cobalt.

> **State changes are color-only; geometry never moves (Vince, July 7 2026).** Toggling on/off must NEVER change the button's width or shift its neighbors: border stays 1px in every state, padding never changes, and the label weight stays `--t-detail-w` — the selected state does NOT go Medium (the old weight bump changed text width; see Superseded values).

> **Web is light-only (Vince, July 7 2026).** The web package carries no dark mode — dark theming is an APP concern. The interim dark-theme toggle-selected overrides shipped earlier the same day were removed (see Superseded values) — do not add dark logic to this component.

## C6. Rules — do / don't

- Label required, Title Case ("Super Seller", "Instant Delivery") — Toggle Buttons are real `<button>`s; the system button label rule applies (including single-line: labels never wrap).
- **State changes are color-only; geometry never moves.** Toggling on/off must NEVER change the button's width — buttons stay in place (Vince, July 7 2026). Constant 1px border in ALL states, constant padding, constant font-weight/letter-spacing (`--t-detail-w` / `--t-detail-ls` — no Medium bump when selected). Only fill, border **color**, and ink change between states.
- Immediate effect only — if the choice commits on form submit, use a **Checkbox** (Part B).
- A system-wide setting with state-reflecting copy ("Notifications on") is a **Switch** (Part B), not a Toggle Button.
- Icon-only toggling affordances (favorite, mute, show/hide) belong to the Icon Button's `aria-pressed` pattern (`components-buttons.md`) — not this component.
- Two or more DIRECTLY-RELATED toggles compose edge-to-edge as a Segmented Toggle (Part D) — never hand-space related toggles to fake the composition, and never join unrelated ones.

Platform boundary: this spec is web-only; the app equivalent lives in `components-inputs.md` (app package).

## C7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Label | option name (1–3 words) | product copy, Title Case (§C8) | `white-space: nowrap` — never wraps | required |
| `aria-pressed` | `true` / `false` | component state | — | required |

The geometry and state treatments NEVER vary with data.

## C8. Copy & voice

- Labels render in **Title Case** in every reference example ("Super Seller", "Instant Delivery", "Front of Section") — consistent with the system-wide button label rule.
- Labels are short option nouns — one to three words; the `white-space: nowrap` rule in §C9 assumes it.
- Generated copy follows `shared/brand-guidelines.md` Voice & Tone — toggle labels are plain option names, not brand expression.

## C9. Reference markup & CSS

```css
/* Toggle Button — labelled rounded rectangle (new canon, Vince July 7 2026) */
.vs-toggle {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: var(--vs-space-sm) var(--vs-space-md);   /* 8px top/bottom · 12px sides */
  border: 1px solid var(--vs-color-outline);
  border-radius: var(--vs-radius-xs);               /* 4px */
  background: var(--vs-color-surface);
  font-size: var(--t-detail-size);
  font-weight: var(--t-detail-w);
  letter-spacing: var(--t-detail-ls);
  line-height: var(--t-detail-lh);
  color: var(--vs-color-on-surface-2);
  cursor: pointer;
  font-family: inherit;
  transition: var(--vs-transition-state);
  white-space: nowrap;
}

.vs-toggle:hover {
  background: var(--vs-color-accent-container);      /* #DAFAFB teal-100 — Vince, July 7 2026 */
  border-color: var(--vs-color-on-accent-container); /* #086E88 teal-600 — Vince, July 7 2026 */
  color: var(--vs-color-on-accent-container);        /* 5.3:1 on the fill ✓ AA (5.8:1 on white) */
}

/* On state — Teal selected, the accent container/on-container pair (deliberate exception to Cobalt
   selection; Vince June 5 2026, re-anchored July 7 2026: "The toggles should be #086E88 when
   hovered/selected."; fill ruling same day: "background is accent-container #DAFAFB").
   Color-only: border-width, padding, and font-weight/letter-spacing NEVER change with state —
   toggling must not move the button (Vince, July 7 2026).
   Web is light-only (Vince, July 7 2026) — no dark-theme rules for this component. */
.vs-toggle[aria-pressed="true"] {
  background: var(--vs-color-accent-container);      /* #DAFAFB teal-100 — Vince, July 7 2026 */
  border-color: var(--vs-color-on-accent-container); /* #086E88 teal-600 — Vince, July 7 2026 */
  color: var(--vs-color-on-accent-container);        /* 5.3:1 on the fill ✓ AA */
}

/* Focus-visible */
.vs-toggle:focus-visible {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color);
  outline-offset: var(--vs-focus-ring-offset);
}

/* Disabled */
.vs-toggle:disabled {
  color: var(--vs-color-disabled-content);
  border-color: var(--vs-color-disabled-border);
  background: var(--vs-color-surface);
  cursor: not-allowed;
  pointer-events: none;
}
```

```html
<!-- Off (rest) -->
<button class="vs-toggle" type="button" aria-pressed="false">Instant Delivery</button>

<!-- On (selected) -->
<button class="vs-toggle" type="button" aria-pressed="true">Super Seller</button>

<!-- Disabled -->
<button class="vs-toggle" type="button" aria-pressed="false" disabled>Front of Section</button>
```

## C10. Accessibility

- Each Toggle Button is a real `<button>` — Space and Enter both activate natively.
- State is communicated via `aria-pressed="true|false"` — this is what makes it a toggle rather than a regular button.
- The visible label is the accessible name. Don't swap the label text when the state flips — `aria-pressed` already communicates it.
- Focus ring on `:focus-visible` only (system focus tokens — cobalt).
- The control is compact (~34px tall). Where a 48×48 touch target is required, expand the hit area via the system `::before` pattern rather than growing the visual control.

## C11. Anti-drift contract

> **You may change:** the label and `aria-pressed` state (§C7).
> **You may NOT change:** class names, DOM structure, token bindings, the rounded-rectangle geometry (radius/padding), the Teal hovered/selected treatment (`--vs-color-on-accent-container` `#086E88` ink/border + `--vs-color-accent-container` `#DAFAFB` fill — the container/on-container pair), or states — unless the task input directly specifies the change. Web is light-only — never add dark-theme rules here.
> **State changes are color-only; geometry never moves** — never reintroduce a state-dependent border-width, padding, or font-weight change: toggling must never change the button's width (Vince, July 7 2026).
> **Email/marketing use:** may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART D — SEGMENTED TOGGLE

## D1. Purpose & where used

The Segmented Toggle is **not a separate control — it is a composition of Toggle Buttons (Part C)**. When two toggles are DIRECTLY RELATED, they sit edge-to-edge with overlapping borders so they read as one continuous control, still separated by a stroke. The composition may hold MORE than two buttons when all the actions are directly related.

Reference examples:
- **Start Date / End Date** — a directly-related pair (date-range bounds).
- **Popular listing perks** — Super Seller · Instant Delivery · Front of Section (independent toggles that read as one control).
- **Home / Away** — a one-of-two view choice.

> **New canon (Vince, July 7 2026).** Replaces the standalone `.vs-segmented` container model (fixed height, internal dividers, one-always-selected radio semantics) and the sheet's pill-default/`.square` variants — see Superseded values.

## D2. Anatomy

```
┌──────────────┬──────────────────┬──────────────────┐
│ Super Seller │ Instant Delivery │ Front of Section │
└──────────────┴──────────────────┴──────────────────┘
 ↑ outer corners keep the Toggle    ↑ touching corners are NOT
   Button's 4px radius                rounded (inner radii = 0)
   (--vs-radius-xs)
 Adjacent buttons OVERLAP their 1px borders (margin-left: -1px)
 → one shared stroke separates the segments
```

Container: `.vs-seg` (`role="group"` + `aria-label`). Members: unmodified `.vs-toggle` buttons (Part C) — the composition changes only corners and border overlap, never the buttons' own states or styling.

## D3. Dimensions & tokens

Everything — padding, type, colors, states — inherits from the Toggle Button (§C3, §C5). The composition adds no new dimensions, only:

| Property | Value |
|---|---|
| Touching (inner) corner radius | `0` — not rounded |
| Outer corner radius | `--vs-radius-xs` (4px) — first child's left corners, last child's right corners |
| Segment separation | the adjacent 1px `--vs-color-outline` borders overlap (`margin-left: -1px`) → one shared stroke |
| Active-member stacking | `z-index: var(--vs-z-raised)` — the teal state border wins the shared stroke |

## D4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Default | `.vs-seg` | — | any 2+ directly-related Toggle Buttons |

No size or shape variants — members are always standard Toggle Buttons. Count: 2 or more, all directly related (§D6).

## D5. States

Member states are the Toggle Button states (§C5), unchanged — including the **color-only rule**: toggling a member on/off never changes its width, so segments never shift (Vince, July 7 2026). Composition-level behavior:

| Behavior | Treatment |
|---|---|
| Selected / hovered / focused member | raised via `z-index: var(--vs-z-raised)` so its teal state border (§C5 — teal-600 `#086E88`) renders over the shared stroke — paint order only, zero layout movement |
| Selection semantics | **per-member `aria-pressed`** — the composition supports one-of-N (view choices: Home / Away) AND independent multi-select (perks: several may be on at once). Semantics are wired per use in JS; the chrome is identical. |
| Disabled member | Toggle Button disabled state (§C5); disable the whole group by disabling every member |

## D6. Rules — do / don't

- **Compose only DIRECTLY-RELATED actions.** The edge-to-edge join asserts a relationship — if two toggles aren't directly related, render them as separate Toggle Buttons with normal spacing.
- May hold more than two buttons ONLY when every action is directly related (e.g. the listing-perks set).
- Don't restyle members inside the composition — corner collapse and border overlap are the only composition effects.
- The choice swaps a fundamentally different content panel → use **Tabs** (`components-navigation.md`).
- Multi-select filtering across a category set → use **Filter Chips** (`chips-and-filter-row.md`); the Segmented composition is for a small set of directly-related named actions.
- If "none selected" must be prevented (a one-always-active view choice), enforce it in JS — the chrome doesn't enforce it.

Platform boundary: this spec is web-only; the app equivalent lives in `components-inputs.md` (app package).

## D7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Member labels | 2+ directly-related option names | product copy, Title Case (§C8) | `white-space: nowrap` — segments never wrap | never empty — the composition always renders all its members |
| `aria-pressed` (per member) | `true` / `false` | component state; one-of-N or multi-select per use (§D5) | — | required on every member |
| `aria-label` (container) | what the group controls | product copy (e.g. "Listing perks", "Date range bounds") | — | required |

The chrome (shared stroke, corner treatment) NEVER varies with data.

## D8. Copy & voice

- Member labels follow the Toggle Button copy rules (§C8): Title Case, short option nouns ("Start Date", "End Date", "Super Seller", "Instant Delivery", "Front of Section").
- Generated copy follows `shared/brand-guidelines.md` Voice & Tone — segment labels are plain wayfinding words, not brand expression.

## D9. Reference markup & CSS

```css
/* Segmented Toggle — a composition of adjacent Toggle Buttons (Part C).
   Members keep every .vs-toggle style; the composition only collapses corners
   and overlaps borders so the set reads as one continuous control. */
.vs-seg { display: inline-flex; }

.vs-seg .vs-toggle { border-radius: 0; }                /* touching corners are NOT rounded */
.vs-seg .vs-toggle + .vs-toggle { margin-left: -1px; }  /* overlap the 1px borders — one shared stroke */
.vs-seg .vs-toggle:first-child {
  border-top-left-radius: var(--vs-radius-xs);          /* outer corners keep the 4px radius */
  border-bottom-left-radius: var(--vs-radius-xs);
}
.vs-seg .vs-toggle:last-child {
  border-top-right-radius: var(--vs-radius-xs);
  border-bottom-right-radius: var(--vs-radius-xs);
}

/* The teal state border must win the shared stroke on the active/hovered/focused member */
.vs-seg .vs-toggle:hover,
.vs-seg .vs-toggle:focus-visible,
.vs-seg .vs-toggle[aria-pressed="true"] {
  position: relative;
  z-index: var(--vs-z-raised);
}
```

```html
<!-- Directly-related pair — date-range bounds -->
<div class="vs-seg" role="group" aria-label="Date range bounds">
  <button class="vs-toggle" type="button" aria-pressed="true">Start Date</button>
  <button class="vs-toggle" type="button" aria-pressed="false">End Date</button>
</div>

<!-- More than two — popular listing perks (independent multi-select) -->
<div class="vs-seg" role="group" aria-label="Listing perks">
  <button class="vs-toggle" type="button" aria-pressed="true">Super Seller</button>
  <button class="vs-toggle" type="button" aria-pressed="false">Instant Delivery</button>
  <button class="vs-toggle" type="button" aria-pressed="true">Front of Section</button>
</div>

<!-- One-of-two view choice (one-always-active enforced in JS) -->
<div class="vs-seg" role="group" aria-label="Team view">
  <button class="vs-toggle" type="button" aria-pressed="true">Home</button>
  <button class="vs-toggle" type="button" aria-pressed="false">Away</button>
</div>
```

## D10. Accessibility

- Container: `role="group"` with `aria-label` describing what the set controls.
- Every member is a real `<button>` with `aria-pressed` — for one-of-N uses, JS keeps exactly one `true`; for multi-select uses, members toggle independently.
- Keyboard: Tab moves through members (each is individually focusable); Space/Enter toggle. Arrow keys are NOT remapped — Tab is enough at this scale.
- Disabled: `disabled` on each member (leaves the tab order); if the whole group is disabled, also set `aria-disabled="true"` on the container.
- The focus ring renders per member (`:focus-visible`), raised above the shared stroke via `--vs-z-raised`.

## D11. Anti-drift contract

> **You may change:** member labels and count (2+, all directly related), per-member `aria-pressed`, and the container `aria-label` (§D7).
> **You may NOT change:** class names, DOM structure, token bindings, the Teal selected treatment, the corner/shared-stroke geometry, or the Title Case label rule — unless the task input directly specifies the change.
> **State changes are color-only; geometry never moves** — member toggling never changes a segment's width or shifts its neighbors (§C6 rule applies to every member; Vince, July 7 2026).
> **Email/marketing use:** may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART E — CROSS-CUTTING

*(Decision-rule appendix — not a component; the §1–§11 template applies to Parts A–D.)*

## Cross-input usage decision rules

When the user needs to enter, select, or toggle data, multiple primitives in this file could apply. The canonical decision is:

| User intent | Primitive |
|---|---|
| Type free text (any length) | **Text Field** (single-line) or **Text Area** (multi-line) |
| Pick zero, one, or many from a static list | **Checkbox** group |
| Pick exactly one from a static list (2–5 options) | **Radio** group |
| Toggle 2+ directly-related options that should read as ONE control (one-of-N or multi-select) | **Segmented Toggle** (adjacent Toggle Buttons — Part D) |
| Toggle a setting on/off, immediate effect | **Switch** |
| Toggle a short labelled option, immediate effect (listing perks, view options) | **Toggle Button** |
| Toggle an icon-level affordance (mute, favorite, show/hide) | **Icon Button** with `aria-pressed` (`components-buttons.md`) |
| Pick a value along a continuous numeric range | **Slider** |
| Pick a numeric range (min and max) | **Range Slider** with paired numeric inputs |

> **Switch vs Checkbox vs Toggle Button confusion** — these are easy to mix up. The canonical distinction is *immediacy*: Switch and Toggle Button take effect *now* (no submit); Checkbox stages a value that commits on form submit.

> **Segmented Toggle vs Tabs vs Filter Chips** — these are the three "pick one of N" primitives. See the Tabs section in `components-navigation.md` for the cross-component decision rule.

---

## Superseded values (footnote — never build from this section)

| Dropped value | Where it lived | Superseded by | Date / reason |
|---|---|---|---|
| Character-count near-limit color `--vs-color-warning` (`#FE894E`) | Part A character-count state table | `--vs-color-warning-dark` (`#D54700`) | July 6 2026 — the spec's own Reference CSS (`.vs-field__count--near`) and `color-tokens.md` both bind warning **text** to `--vs-color-warning-dark`; `--vs-color-warning` on white is ~3.1:1 (fails text AA). Earlier history: near-limit was yellow `#E8A93A` in v1.1, then noted "updated v1.2" to `#FE894E` — version numbering inconsistency flagged in the findings log. |
| Segmented Toggle selected binding `background: var(--vs-color-primary-container); color: var(--vs-color-primary);` | Part D Reference CSS | `background: color-mix(in srgb, var(--vs-color-accent) 12%, transparent); color: var(--vs-color-accent);` | July 6 2026 — stale pre-June-5 draft CSS contradicted Part D's own state tables, the Teal selected-state decision (Vince, June 5 2026), and the shipped contact-sheet demo (teal @ 12% + teal ink). |
| Switch geometry: 48×28 track / 20px contained thumb (Default) · 40×24 / 16 (Small); thumb inset 4px; base-CSS OFF track `--vs-color-surface-container` | Part B Switch tables + Reference CSS (v1.0–1.1) | 34×14 track / ⌀20 overhanging thumb (Default) · 26×10 / ⌀16 (Small); thumb ⌀ = track height + 6px, `left: 0` ↔ `left: calc(100% - thumb)`; OFF track = variant @ 40% | July 7 2026 — Vince: the shipped sheet's overhanging thumb IS the web design; web and app Switch designs deliberately differ. |
| Toggle Button icon-only circular model — 40×40 container / 24px icon (`--sm` 32/20, `--lg` 48/24), `--vs-radius-full`, transparent rest bg, `.vs-toggle-btn` classes | Part C (v1.0–1.1) | `.vs-toggle` labelled rounded rectangle — `--vs-radius-xs` (4px) corners, padding `--vs-space-sm` (8px) / `--vs-space-md` (12px), 1px `--vs-color-outline` border; Teal selected treatment carried over | July 7 2026 — Vince: new canon (verbatim ruling). |
| Segmented Toggle standalone container model — `.vs-segmented` / `.vs-segmented__btn`, 40px height (`--sm` 32), min segment 80/64px, `--vs-radius-sm` container, internal 1px dividers, one-always-selected radio semantics, `--t-minor` labels | Part D (v1.0–1.1) | `.vs-seg` composition of adjacent `.vs-toggle` buttons — overlapping 1px borders (one shared stroke), touching corners square, outer corners `--vs-radius-xs`; per-member `aria-pressed`, one-of-N or multi-select per use | July 7 2026 — Vince: Segmented Toggle = adjacent Toggle Buttons. |
| Contact-sheet segmented pill-default + `.square` variant model (`.fc-toggle-group` / `.fc-seg`, `--vs-radius-full` default) | contact-sheet demo (pre-July 2026) | `.vs-seg` composition — outer corners `--vs-radius-xs` only; no pill/square split | July 7 2026 — Vince. |
| Toggle Button selected weight bump — `font-weight: var(--t-detail-w-med)` + `letter-spacing: var(--t-detail-ls-med)` on `[aria-pressed="true"]` ("selected reads Medium") | Part C §C3/§C5/§C9 + contact-sheet CSS | Constant `--t-detail-w` / `--t-detail-ls` in every state — state changes are color-only; geometry never moves | July 7 2026 — Vince: toggling on/off must NEVER change the button's width (the weight bump changed text width and shifted segments). |
| Toggle Button dark-theme selected binding — inherited light treatment: `--vs-color-accent` (teal-400 `#13BDC3`) @ 12% fill + accent border + accent ink, no dark override | Part C §C5/§C9 (implicit — accent resolves teal-400 in both themes) | Dark-theme rebind (same-day interim; itself removed by the light-only ruling — see the removal row below) | July 7 2026 — Vince: dark-mode toggle ON color was wrong — should be DARKER. Superseded the same day by "web is light-only." |
| Toggle Button / Segmented teal-400 (accent) hovered+selected bindings — light: ink/border `--vs-color-accent` (`#13BDC3`) + fill accent @ 12%; dark: fill `--vs-color-accent-dark` @ 25% (≈ `#133451`) | Part C §C5/§C9 + Part D + contact-sheet CSS (June 5 – July 7 2026 rounds) | Ink/border `--vs-color-on-accent-container` (`#086E88` teal-600) + fill `--vs-color-accent-container` (`#DAFAFB`) — see the two rows below for the same-day fill + dark corrections | July 7 2026 — Vince (verbatim): "The toggles should be #086E88 when hovered/selected." |
| Toggle Button / Segmented hovered+selected **fill** = `color-mix(in srgb, var(--vs-teal-600) 12%, transparent)` on selected (≈ `#E1EEF1` over white; hover fill stayed transparent) | Part C §C5/§C9 + Part D + contact-sheet CSS (July 7 2026, earlier round) | Hover **and** selected fill = `--vs-color-accent-container` (`#DAFAFB` = `--vs-teal-100`, the container pair of `--vs-color-on-accent-container`); ink + border unchanged (`#086E88`) | July 7 2026 — Vince: background is accent-container `#DAFAFB`; the color-mix fill was not asked for and looked wrong. |
| Dark-theme Toggle overrides (interim, same-day) — hover ink/border pinned to `--vs-color-accent`; selected fill + border + ink dark rebinds | Part C §C5/§C9 + contact-sheet CSS (July 7 2026, earlier round) | Removed entirely — no dark rules for this component | July 7 2026 — Dark-mode content removed — web is light-only (Vince, July 7 2026). |
| Text Field **static above-field label** as the default + `.vs-field--float` opt-in variant (label outside the wrap at `t-minor-medium` `--vs-color-on-surface-2`; float target `top: 8px` INSIDE the field with `padding-top: 20px` input compensation; focus label → `--vs-color-primary`; resting float ink `--vs-color-on-surface-4`) + leading-icon slot + Read-only state (`--vs-color-surface-container` bg) | Part A §A2/§A4/§A5/§A9 (July 7 2026 morning rebuild) | Floating label **notched into the top border** IS the base `.vs-field` pattern — label lives inside the wrap; rests at the value position (`--vs-color-on-surface-3`, value-size type) when empty; floats to sit centered ON the 1px border at `--t-detail-size` with a `--vs-color-surface` notch (`--vs-space-xs` side padding); floated ink stays `--vs-color-on-surface` on focus; no leading-icon slot (source draws none); Read-only dropped (no source evidence) | July 7 2026 — restored to canonical "Text Field" Figma export + pre-July-7 rendering, Vince ("I'm not sure what happened to text fields — it looks all wrong now. We had it right before"). |
| Text Field drifted geometry + state inks: radius `--vs-radius-sm` (8px) · padding `--vs-space-lg` (16px) · focus = **2px** `--vs-color-outline-focus` border · error = **2px** `--vs-color-error` border · hover border `--vs-color-on-surface-2` + a promised `--vs-color-overlay-dark-8` hover overlay (token never defined in `color-tokens.md`) · disabled bg `--vs-color-disabled-container` · helper `--vs-color-on-surface-3` · trailing ink `--vs-color-on-surface-3` · single 48px size ("no small text field") · no success state | Part A §A3/§A5/§A9 + sheet CSS (July 7 2026 morning rebuild) | Radius `--vs-radius-xs` (4px) · inset `--vs-space-md` (12px) · **1px border in every state, color-only changes** (focus `--vs-color-outline-focus`, error `--vs-color-outline-error`, success `--vs-color-success`) · hover = border → `--vs-color-on-surface`, border-only (closes the hover-overlay open question) · disabled keeps the surface bg · helper `--vs-color-on-surface` · trailing `--vs-color-on-surface` · Medium 48 + Small 32 · Success state restored | July 7 2026 — measured 1:1 from the "Text Field" Figma export; archive cross-check. |
| July-1 archive `.vs-input` rendering details not carried forward: **1.5px** border · cobalt focus ring `box-shadow: 0 0 0 2px rgba(28,108,220,.2)` · top label 14/500 · disabled `--vs-color-disabled-container` bg | pre-July-7 sheet (`_archive/backup-2026-07-01-pre-guidelines`, "Text Input" section) | 1px border, no halo, notched floating label — the export draws a plain 1px box per state | July 7 2026 — SVG wins on geometry; the archive wins on post-rebrand color mapping (Cobalt focus kept over the export's magenta). |
| "Medium vs Small" as co-equal canonical Text Field sizes ("Both sizes are canonical"; the Medium/Small use-when guidance table; "Medium (default)" variant framing) | Part A §A3/§A4/§A6 + sheet matrix framing (v1.3, July 7 2026 earlier round) | **48px is THE standard Text Field height — period**; the "Medium" framing dropped (it's just the Text Field); `--sm` (32px) demoted to exception-only — use only when essential to make a layout work | July 7 2026 — Vince (visual pass, round 2): "We don't use small text fields — call in only if essential for something to work well." |
| Password reveal as a glyph-plus-text button — filled `iconEye`/`iconEyeOff` + visible **Show**/**Hide** text at `--t-body-size`; `.vs-field__trailing--reveal` (width auto, 8px gap/padding, 4px radius, body type); §A3 "Gap: reveal glyph to Show/Hide text = `--vs-space-sm`" row; §A8 copy rule "exactly Show / Hide — Title Case single words" | Part A §A3/§A4/§A7/§A8/§A9/§A10 + sheet password demos (v1.3, July 7 2026 earlier round) | Icon-only glyph-swap toggle mirroring the app pattern (`components-inputs.md` Part A — app package): masked = **outlined `iconEyeView`**, revealed = `iconEyeOff`, one eye at a time, **no visible text**; `aria-label` "Show password"/"Hide password" + `aria-pressed`; the filled `iconEye` is reserved for live-urgency states (`shared/icons.md`) and never appears here | July 7 2026 — Vince (visual pass, round 2): password show/hide works exactly like mobile — outline eyes only, one eye at a time, no Show/Hide text. |
| Radio inner dot sized `width/height: 50%` on the absolutely-positioned `::after` — the `%` resolved against the padding box *inside* the 2px border, so the dot rendered ⌀8px (default) / ⌀6px (small), visibly too small | Part B Radio Reference CSS + contact-sheet CSS | `width/height: calc(var(--rd-size) / 2)` — ⌀10px in the 20px control / ⌀8px in the 16px control; dot Ø = exactly 50% of the OUTER ring Ø | July 7 2026 — Vince: inner dot matched to canonical Radio spec (`the canonical Radio spec (source-repo)` measures: Medium ring ⌀20 / stroke 2 / dot ⌀10 · Small ⌀16.67 / 1.67 / ⌀8.33 · Large ⌀23.33 / 2.33 / ⌀11.67 — dot = half the outer Ø, stroke = a tenth, at every size). |
