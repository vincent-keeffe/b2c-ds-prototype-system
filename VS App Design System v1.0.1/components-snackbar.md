# Snackbar (App)

**Platform:** APP · **Category:** Feedback · transient confirmation / system message
**Status:** SOLIDIFIED — v1.1 (June 17 2026 — layout matrix expanded per Vince: "not seeing the range of snackbar layout variants"; v1.0 only reproduced a subset of the six layouts) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Feedback → Snackbar
**Composes:** Text-button affordance (`components-buttons.md` Text variant, rendered in inverse ink) · status glyph set per `icons.md` §1.5
**Composed by:** any screen may summon one — it is a floating overlay, never embedded in a parent component; it anchors above the Bottom Tab Bar (`components-bottom-tab-bar.md`)
**Web parity:** `messaging.md` → "Toast / Snackbar" `(web package)` — app is built native with app tokens; naming and behavior parity, not markup parity.

> A brief, non-blocking message anchored to the bottom of the viewport, above the Bottom Tab Bar. It appears, persists for a short duration (~7s), then auto-dismisses. Carries a leading status glyph + message and an optional trailing **Action** (Text button) and/or **dismiss** (✕). It is NOT a Banner (`components-banner.md`) — Banner is in-flow/anchored and persistent; Snackbar is floating + transient.

---

## 1. Purpose & where used

Brief action feedback — "added to cart," "saved," "removed — Undo." Confirms an event the user just caused (or a system event worth a glance) without blocking or persisting. Not for persistent state, blocking errors, or screen-level status (see §6 routing). The component-selection guide (`00-INDEX.md` §1.5) covers Snackbar vs Banner vs Feedback Block.

## 2. Anatomy

**Inline** (short message — controls vertically centered to the text, matrix rows 1–4 in §4):
```
┌──────────────────────────────────────────────────────┐  ← --vs-space-lg (16) padding
│ (icon)  Snackbar text — single line.      Action  ✕  │     icon 20 · gap 12
└──────────────────────────────────────────────────────┘     action: Text button · dismiss: 20 ✕
   align-items: center · radius 4 · elev-3 · max-width 600 · width 100% − gutters
```

**Stacked** (longer / multi-line message — action(+✕) drop to their own trailing row, matrix rows 5–6 in §4):
```
┌──────────────────────────────────────────────────────┐  ← --vs-space-lg (16) padding
│ (icon)  Snackbar text goes in here. Text can be       │     icon 20 · gap 12
│         single-line or multi-line.                    │
│                                          Action   ✕   │     own row, trailing-aligned
└──────────────────────────────────────────────────────┘
   .vs-snackbar--stacked · message claims first row · action row below, right-aligned
```

**Parts**

| Part | Class | Notes |
|---|---|---|
| Container | `.vs-snackbar` | Flex row. Default `align-items: center` (inline). Inverse surface + elev-3. |
| Stacked modifier | `.vs-snackbar--stacked` | `flex-wrap: wrap` + `align-items: flex-start`; message claims the full first row, action(+✕) drop to a trailing-aligned row below. Use for longer/multi-line messages. |
| Leading icon | `.vs-snackbar__icon` | 20×20, `currentColor` set per variant. `align-self: flex-start` so it pins to the first line when the message wraps. Optional (neutral snackbar omits it). |
| Message | `.vs-snackbar__msg` | `--t-minor` (14) regular. Single- or multi-line; no clamp (up to 3 lines shown). `flex: 1 1 auto` inline / `flex-basis: 100%` stacked. |
| Action | `.vs-snackbar__action` | Optional Text button — `--t-minor` medium, `--vs-color-inverse-primary`. `white-space: nowrap`. |
| Dismiss | `.vs-snackbar__dismiss` | Optional ✕ icon button, 20×20 glyph, inherits inverse-on-surface ink. |

Icon, action, and dismiss are `flex-shrink: 0`; the message takes the remaining width (`min-width: 0`). The first trailing control gets `margin-left: auto` to pin the cluster to the trailing edge; action → dismiss are separated by `--vs-space-md` (12).

## 3. Dimensions & tokens

### The theme rule (why there is no `[data-theme="dark"]` surface override)

The snackbar is an **inverse-surface** component: it always renders on the *opposite* tone of the current page so it reads as a distinct, floating system message.

| Theme | Surface (`--vs-color-inverse-surface`) | Text (`--vs-color-inverse-on-surface`) |
|---|---|---|
| Light | `--vs-dark` (#04092C navy) | white |
| Dark | white | `--vs-dark` (#04092C) |

Both `--vs-color-inverse-*` tokens already theme-resolve via Approach A, so **one** set of CSS rules covers light and dark automatically. The only `[data-theme="dark"]` rule needed is the elevation shadow (white-tinted on dark). Status glyphs keep their semantic colors in both themes (they sit on a white *or* navy surface and stay legible).

### Sizing & layout

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Width | — | `100%` of viewport minus side gutters | mobile-native |
| Max-width | `--vs-snackbar-max-w` | 600px | component-scoped var — caps width on tablet/large; declared in the demo's inline `:root` |
| Min-height | `56px` /* component-locked */ | — | 1-line height |
| Padding | `--vs-space-lg` | 16px all sides | — |
| Icon size | `20px` /* component-locked */ | — | (`--vs-space-xl` × .83 → fixed 20); icon 20×20 viewBox |
| Gap icon → message | `--vs-space-md` | 12px | — |
| Gap message → action/dismiss | `--vs-space-md` | 12px | — |
| Radius | `--vs-radius-xs` | 4px | — |
| Elevation | `--vs-elev-3` | navy-tinted · white-tinted shadow | sticky/popover/snackbar layer |
| Side gutter (placement) | `--vs-space-lg` | 16px each side | — |
| Offset above Bottom Tab Bar | `--vs-snackbar-offset` | 72px (tab bar 56 + 16 gap) | component-scoped var — sits above tab bar; declared in the demo's inline `:root` |
| Stack gap (multiple) | `--vs-space-sm` | 8px | parity w/ web |

### Type tokens

| Element | Token | Resolves |
|---|---|---|
| Message | `--t-minor-size` / `--t-minor-lh` / `--t-minor-w` | 14 / regular |
| Action | `--t-minor-size` / `--t-minor-lh` / `--t-minor-w-med` | 14 / medium 500 |

### Placement

- **Bottom-anchored**, centered horizontally, full width minus `--vs-space-lg` (16) each side, capped at `--vs-snackbar-max-w` (600).
- Sits **above the Bottom Tab Bar** — bottom offset `--vs-snackbar-offset` (72 = 56 tab bar + 16 gap). When no tab bar is present, use `--vs-space-lg` from the bottom (account for safe-area inset).
- Multiple snackbars queue (one at a time preferred); if stacked, `--vs-space-sm` (8) gap, newest at the bottom.

## 4. Variants & modifiers

### Status glyph variants (all-circle family + favorite)

The surface/text are identical across variants (inverse) — **only the glyph and its color change.** This matches the source: status is carried by the glyph, not by tinting the whole bar.

| Variant | Class | Glyph | Glyph color (token) | role / aria-live |
|---|---|---|---|---|
| Success | `.vs-snackbar--success` | circle-check | `--vs-color-success` | `status` / `polite` |
| Error | `.vs-snackbar--error` | circle-xmark (X) | `--vs-color-error` | `alert` / `assertive` |
| Info | `.vs-snackbar--info` | circle-info (i) | `--vs-color-info` | `status` / `polite` |
| Favorite | `.vs-snackbar--favorite` | heart-filled | `--vs-color-secondary` (magenta) | `status` / `polite` |

> **Favorite** is the brand-confirmation variant ("Added to favorites"). It reuses the same magenta "On" affordance as the Product Card favorite toggle (`components-product-card.md`).

A plain **neutral** snackbar (no leading glyph) is also supported for messages without a status — same surface, message starts at the leading edge.

### Layout matrix (the full layout range — 6 layouts)

Each layout varies the trailing controls and the action placement; the leading success check glyph is constant in the demo so the layout differences read clearly.

| # | Layout | Action | Dismiss | Action placement |
|---|---|---|---|---|
| 1 | Text-only | — | — | — |
| 2 | Text + dismiss | — | ✕ | dismiss centered, trailing |
| 3 | Text + inline action | Action | — | centered, trailing |
| 4 | Text + inline action + dismiss | Action | ✕ | both centered, trailing |
| 5 | Multi-line + stacked action | Action | — | own row, bottom-right |
| 6 | Multi-line + stacked action + dismiss | Action | ✕ | own row, bottom-right |

**Reading the matrix as dimensions:**
- **Trailing controls:** {none} · {dismiss only} · {action only} · {action + dismiss}.
- **Action placement:** **inline** (vertically centered to a short message, rows 3–4) vs **stacked** (its own trailing-aligned row beneath a longer message, rows 5–6). Stacked is the source's answer to "the message is too long to share a row with the action."
- **Dismiss:** present or absent at either placement — it always rides with the action when both are shown (same row inline, same row stacked).

> Rows 1–3 are single-line; height grows as the message wraps and again when the action takes its own row. The **inline → stacked** switch is the key layout decision: short message = inline, longer message = stacked (`.vs-snackbar--stacked`).

**Choosing inline vs stacked:** rule of thumb — single-line message → inline; message that wraps to ≥2 lines, or where an inline action would crowd the text → stacked.

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| Hidden (rest) | default | `translateY(--vs-distance-sm)` + `opacity: 0` — off-stage below its slot. |
| Visible | `.vs-snackbar--visible` added on summon | Slides up + fades in; auto-dismiss timer starts (see Timing). |
| Dismissed | `.vs-snackbar--dismissed` (timer, ✕, or action) | Slides down + fades out, then removed. |
| Timer paused | hover or keyboard focus | Auto-dismiss timer pauses while hovered/focused; resumes on leave/blur. |

Theme behavior resolves via the inverse tokens + `[data-theme]` (Approach A) — never side-by-side markup.

### Motion

| Phase | Token | Notes |
|---|---|---|
| Enter | `--vs-duration-base` (220) · `--vs-ease-entrance` | Slide up `--vs-distance-sm` (8) + fade in from bottom. |
| Exit | `--vs-duration-fast` (130) · `--vs-ease-exit` | Slide down `--vs-distance-xs` (4) + fade out. |
| Auto-dismiss | ~7000ms (source label "Duration is 7 seconds") | See Timing below. Pause timer on hover/focus. |
| Reduced motion | `--vs-duration-instant` (70) opacity-only | No translate. |

### Timing (auto-dismiss)

| Type | Auto-dismiss | Notes |
|---|---|---|
| Success / favorite | 7000ms | Source default. |
| Info / neutral | 7000ms | Source default. |
| Error | No auto-dismiss | User should acknowledge — requires dismiss. |
| With Action | No auto-dismiss | Never auto-dismiss while an action is available. |

> The source labels every variant "Duration is 7 seconds," so 7000ms is the source-faithful default (web uses 3–6s). **Open question for Vince** — see tail.

## 6. Rules — do / don't

- **Action is a Text-button affordance** (parity with `components-buttons.md` Text variant) rendered on the inverse surface — it uses `--vs-color-inverse-primary`, never `--vs-color-primary`. Never substitute a contained/outline button.
- **Glyphs** are the all-circle status family + the magenta filled heart, normalized to 20×20 `currentColor` per `icons.md`. The glyph is FIXED per variant — never swap in another icon.
- **Status is carried by the glyph, not the bar** — never tint the surface per variant.
- **Dismiss (✕) is required** when the snackbar is persistent (no auto-dismiss) or has an Action.
- **Never auto-dismiss** error snackbars or any snackbar with an Action.
- **One at a time** — queue rather than pile up (see §3 Placement for the stacking fallback).
- **When NOT to use:** persistent or in-flow status beside content → Banner (`components-banner.md`); screen-filling empty/error state → Feedback Block (`components-feedback-block.md`); blocking decisions → Dialog (`components-dialog.md`).
- **Platform boundary:** this spec is app-only; the web equivalent is `messaging.md` → "Toast / Snackbar" `(web package)` — naming/behavior parity only.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| `.vs-snackbar__msg` | The confirmation / status message | Triggering event (app logic) — required; a snackbar never renders without a message | Wraps freely, no clamp (source shows up to 3 lines); at ≥2 lines or when an inline action would crowd the text, add `.vs-snackbar--stacked` | Required — omit the snackbar, not the message |
| `.vs-snackbar__action` label | Optional action verb (e.g. Undo · View Cart · Retry) | Triggering event; presence disables auto-dismiss (§5 Timing) | `white-space: nowrap` — never wraps; keep to 1–2 words | Omit the `<button>` entirely |
| Leading glyph | FIXED per variant (§4) — never varies with data | Variant selection only | — | Neutral variant omits the icon; message starts at the leading edge |
| Dismiss ✕ | FIXED glyph + fixed `aria-label="Dismiss notification"` | Presence per §6 rules | — | Omit the `<button>` when auto-dismissing with no action |

No performer imagery, prices, or counts render in this component.

## 8. Copy & voice

- **Message:** sentence case, short, plain, actionable — one clause stating what just happened ("Tickets added to cart", "Saved to your account"). No headline, no exclamation pile-up.
- **Action label:** Title Case (Text button — buttons are Title Case), 1–2 words, a verb ("Undo", "View Cart", "Retry").
- **Dismiss:** no visible text; fixed `aria-label="Dismiss notification"`.
- **Voice** (per `brand-guidelines.md` Voice & Tone — Celebratory · Relatable · In-the-Know): confirmations may be warm but brief; error copy states what happened and the next step, never alarmist; favorite/success may carry light celebration ("Added to your favorites") without slowing the read.

## 9. Reference markup & CSS

Glyph `<path>` data below is inlined complete and byte-identical to the shipped demo — never truncate or redraw it.

```html
<!-- 1 · Text-only, single-line, auto-dismiss -->
<div class="vs-snackbar vs-snackbar--success vs-snackbar--visible" role="status" aria-live="polite">
  <svg class="vs-snackbar__icon" viewBox="0 0 20 20" fill="none" aria-hidden="true">
    <path fill="currentColor" d="M10 1.667a8.333 8.333 0 1 1 0 16.666 8.333 8.333 0 0 1 0-16.666Zm0 1.562a6.77 6.77 0 1 0 0 13.541 6.77 6.77 0 0 0 0-13.541Zm3.678 4.41a.78.78 0 0 1 0 1.105l-4.166 4.167a.78.78 0 0 1-1.105 0L6.32 10.825a.781.781 0 1 1 1.105-1.105l1.534 1.534 3.614-3.614a.78.78 0 0 1 1.105 0Z"/>
  </svg>
  <span class="vs-snackbar__msg">Tickets added to cart</span>
</div>

<!-- 2 · Text + dismiss (inline) -->
<div class="vs-snackbar vs-snackbar--success vs-snackbar--visible" role="status" aria-live="polite">
  <svg class="vs-snackbar__icon" viewBox="0 0 20 20" fill="none" aria-hidden="true">
    <path fill="currentColor" d="M10 1.667a8.333 8.333 0 1 1 0 16.666 8.333 8.333 0 0 1 0-16.666Zm0 1.562a6.77 6.77 0 1 0 0 13.541 6.77 6.77 0 0 0 0-13.541Zm3.678 4.41a.78.78 0 0 1 0 1.105l-4.166 4.167a.78.78 0 0 1-1.105 0L6.32 10.825a.781.781 0 1 1 1.105-1.105l1.534 1.534 3.614-3.614a.78.78 0 0 1 1.105 0Z"/>
  </svg>
  <span class="vs-snackbar__msg">Saved to your account</span>
  <button class="vs-snackbar__dismiss" aria-label="Dismiss notification">
    <svg viewBox="0 0 20 20" fill="none" aria-hidden="true">
      <path stroke="currentColor" stroke-width="1.6" stroke-linecap="round" d="m5 5 10 10M15 5 5 15"/>
    </svg>
  </button>
</div>

<!-- 3 · Text + inline action -->
<div class="vs-snackbar vs-snackbar--success vs-snackbar--visible" role="status" aria-live="polite">
  <svg class="vs-snackbar__icon" viewBox="0 0 20 20" fill="none" aria-hidden="true">
    <path fill="currentColor" d="M10 1.667a8.333 8.333 0 1 1 0 16.666 8.333 8.333 0 0 1 0-16.666Zm0 1.562a6.77 6.77 0 1 0 0 13.541 6.77 6.77 0 0 0 0-13.541Zm3.678 4.41a.78.78 0 0 1 0 1.105l-4.166 4.167a.78.78 0 0 1-1.105 0L6.32 10.825a.781.781 0 1 1 1.105-1.105l1.534 1.534 3.614-3.614a.78.78 0 0 1 1.105 0Z"/>
  </svg>
  <span class="vs-snackbar__msg">Removed from cart</span>
  <button class="vs-snackbar__action" type="button">Undo</button>
</div>

<!-- 4 · Text + inline action + dismiss -->
<div class="vs-snackbar vs-snackbar--success vs-snackbar--visible" role="status" aria-live="polite">
  <svg class="vs-snackbar__icon" viewBox="0 0 20 20" fill="none" aria-hidden="true">
    <path fill="currentColor" d="M10 1.667a8.333 8.333 0 1 1 0 16.666 8.333 8.333 0 0 1 0-16.666Zm0 1.562a6.77 6.77 0 1 0 0 13.541 6.77 6.77 0 0 0 0-13.541Zm3.678 4.41a.78.78 0 0 1 0 1.105l-4.166 4.167a.78.78 0 0 1-1.105 0L6.32 10.825a.781.781 0 1 1 1.105-1.105l1.534 1.534 3.614-3.614a.78.78 0 0 1 1.105 0Z"/>
  </svg>
  <span class="vs-snackbar__msg">List updated</span>
  <button class="vs-snackbar__action" type="button">Undo</button>
  <button class="vs-snackbar__dismiss" aria-label="Dismiss notification">
    <svg viewBox="0 0 20 20" fill="none" aria-hidden="true">
      <path stroke="currentColor" stroke-width="1.6" stroke-linecap="round" d="m5 5 10 10M15 5 5 15"/>
    </svg>
  </button>
</div>

<!-- 5 · Multi-line + STACKED action (own trailing row) -->
<div class="vs-snackbar vs-snackbar--success vs-snackbar--stacked vs-snackbar--visible" role="status" aria-live="polite">
  <svg class="vs-snackbar__icon" viewBox="0 0 20 20" fill="none" aria-hidden="true">
    <path fill="currentColor" d="M10 1.667a8.333 8.333 0 1 1 0 16.666 8.333 8.333 0 0 1 0-16.666Zm0 1.562a6.77 6.77 0 1 0 0 13.541 6.77 6.77 0 0 0 0-13.541Zm3.678 4.41a.78.78 0 0 1 0 1.105l-4.166 4.167a.78.78 0 0 1-1.105 0L6.32 10.825a.781.781 0 1 1 1.105-1.105l1.534 1.534 3.614-3.614a.78.78 0 0 1 1.105 0Z"/>
  </svg>
  <span class="vs-snackbar__msg">Your tickets are saved. We’ll hold them in your cart for the next 10 minutes while you decide.</span>
  <button class="vs-snackbar__action" type="button">View Cart</button>
</div>

<!-- 6 · Multi-line + STACKED action + dismiss -->
<div class="vs-snackbar vs-snackbar--success vs-snackbar--stacked vs-snackbar--visible" role="status" aria-live="polite">
  <svg class="vs-snackbar__icon" viewBox="0 0 20 20" fill="none" aria-hidden="true">
    <path fill="currentColor" d="M10 1.667a8.333 8.333 0 1 1 0 16.666 8.333 8.333 0 0 1 0-16.666Zm0 1.562a6.77 6.77 0 1 0 0 13.541 6.77 6.77 0 0 0 0-13.541Zm3.678 4.41a.78.78 0 0 1 0 1.105l-4.166 4.167a.78.78 0 0 1-1.105 0L6.32 10.825a.781.781 0 1 1 1.105-1.105l1.534 1.534 3.614-3.614a.78.78 0 0 1 1.105 0Z"/>
  </svg>
  <span class="vs-snackbar__msg">Your tickets are saved. We’ll hold them in your cart for the next 10 minutes while you decide.</span>
  <button class="vs-snackbar__action" type="button">View Cart</button>
  <button class="vs-snackbar__dismiss" aria-label="Dismiss notification">
    <svg viewBox="0 0 20 20" fill="none" aria-hidden="true">
      <path stroke="currentColor" stroke-width="1.6" stroke-linecap="round" d="m5 5 10 10M15 5 5 15"/>
    </svg>
  </button>
</div>

<!-- Error, persistent (inline action + dismiss) -->
<div class="vs-snackbar vs-snackbar--error vs-snackbar--visible" role="alert" aria-live="assertive">
  <svg class="vs-snackbar__icon" viewBox="0 0 20 20" fill="none" aria-hidden="true">
    <path fill="currentColor" d="M10 1.667a8.333 8.333 0 1 1 0 16.666 8.333 8.333 0 0 1 0-16.666Zm0 1.225a7.108 7.108 0 1 0 0 14.216 7.108 7.108 0 0 0 0-14.216Zm2.322 3.088a.78.78 0 0 1 1.105 1.105L11.105 9.41l2.322 2.322a.781.781 0 1 1-1.105 1.105L10 10.515l-2.322 2.322a.781.781 0 0 1-1.105-1.105L8.895 9.41 6.573 7.085a.781.781 0 0 1 1.105-1.105L10 8.305l2.322-2.325Z"/>
  </svg>
  <span class="vs-snackbar__msg">Couldn’t complete checkout — your session expired.</span>
  <button class="vs-snackbar__action" type="button">Retry</button>
  <button class="vs-snackbar__dismiss" aria-label="Dismiss notification">
    <svg viewBox="0 0 20 20" fill="none" aria-hidden="true">
      <path stroke="currentColor" stroke-width="1.6" stroke-linecap="round" d="m5 5 10 10M15 5 5 15"/>
    </svg>
  </button>
</div>

<!-- Info -->
<div class="vs-snackbar vs-snackbar--info vs-snackbar--visible" role="status" aria-live="polite">
  <svg class="vs-snackbar__icon" viewBox="0 0 20 20" fill="none" aria-hidden="true">
    <path fill="currentColor" d="M10 2.5a7.5 7.5 0 1 1 0 15 7.5 7.5 0 0 1 0-15Zm0 1.294a6.206 6.206 0 1 0 0 12.412A6.206 6.206 0 0 0 10 3.794Zm-.001 4.416a.648.648 0 0 1 .647.648v3.92h.495a.648.648 0 0 1 0 1.295H8.86a.648.648 0 0 1 0-1.295h.494V9.504h-.494a.648.648 0 0 1 0-1.294h1.139Zm0-2.852a.933.933 0 1 1 0 1.865.933.933 0 0 1 0-1.865Z"/>
  </svg>
  <span class="vs-snackbar__msg">Your session will expire in 5 minutes.</span>
</div>

<!-- Favorite confirmation -->
<div class="vs-snackbar vs-snackbar--favorite vs-snackbar--visible" role="status" aria-live="polite">
  <svg class="vs-snackbar__icon" viewBox="0 0 20 20" fill="none" aria-hidden="true">
    <path fill="currentColor" fill-rule="evenodd" clip-rule="evenodd" d="M10 16.457 3.609 9.79c-1.152-1.151-1.437-2.91-.708-4.367a3.617 3.617 0 0 1 2.766-2.04 3.617 3.617 0 0 1 3.276 1.058L10 5.75l1.057-1.309a3.617 3.617 0 0 1 3.277-1.058 3.617 3.617 0 0 1 2.766 2.04c.728 1.456.443 3.214-.708 4.365L10 16.457Z"/>
  </svg>
  <span class="vs-snackbar__msg">Added to your favorites</span>
</div>
```

```css
.vs-snackbar {
  --vs-snackbar-max-w: 600px;                       /* component-locked — caps width on tablet/large */
  display: flex;
  align-items: center;                              /* inline: controls centered to message */
  gap: var(--vs-space-md);                          /* 12 */
  width: 100%;
  max-width: var(--vs-snackbar-max-w);              /* 600 */
  padding: var(--vs-space-lg);                      /* 16 */
  border-radius: var(--vs-radius-xs);            /* 4 */
  background: var(--vs-color-inverse-surface);      /* navy (light) / white (dark) */
  color: var(--vs-color-inverse-on-surface);
  box-shadow: var(--vs-elev-3);
  font-size: var(--t-minor-size);                   /* 14 — sub-props, no font: shorthand */
  line-height: var(--t-minor-lh);
  font-weight: var(--t-minor-w);
  letter-spacing: var(--t-minor-ls);
}

.vs-snackbar__icon {
  flex-shrink: 0;
  width: 20px;
  height: 20px;
  align-self: flex-start;                           /* pins to first line on wrap */
}
.vs-snackbar--success  .vs-snackbar__icon { color: var(--vs-color-success); }
.vs-snackbar--error    .vs-snackbar__icon { color: var(--vs-color-error); }
.vs-snackbar--info     .vs-snackbar__icon { color: var(--vs-color-info); }
.vs-snackbar--favorite .vs-snackbar__icon { color: var(--vs-color-secondary); }

.vs-snackbar__msg { flex: 1 1 auto; min-width: 0; }

.vs-snackbar__action {
  flex-shrink: 0;
  align-self: center;
  background: none;
  border: none;
  padding: 0;
  cursor: pointer;
  font-family: inherit;                             /* no font: shorthand */
  font-size: var(--t-minor-size);
  line-height: var(--t-minor-lh);
  font-weight: var(--t-minor-w-med);                /* medium 500 */
  letter-spacing: var(--t-minor-ls-med);
  color: var(--vs-color-inverse-primary);           /* Cobalt — rebrand (source drew indigo) */
  white-space: nowrap;
}

.vs-snackbar__dismiss {
  flex-shrink: 0;
  align-self: center;
  width: 20px;
  height: 20px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: none;
  border: none;
  padding: 0;
  cursor: pointer;
  color: inherit;
}
.vs-snackbar__dismiss svg { width: 20px; height: 20px; display: block; }

/* Trailing cluster — first trailing control pins to the edge; action→✕ gap 12 */
.vs-snackbar__action,
.vs-snackbar__dismiss { margin-left: 0; }
.vs-snackbar__msg ~ .vs-snackbar__action,
.vs-snackbar__msg + .vs-snackbar__dismiss { margin-left: auto; }
.vs-snackbar__action + .vs-snackbar__dismiss { margin-left: var(--vs-space-md); }

/* STACKED layout — message claims first row; action(+✕) drop to a trailing row */
.vs-snackbar--stacked { flex-wrap: wrap; align-items: flex-start; }
.vs-snackbar--stacked .vs-snackbar__msg { flex: 1 1 100%; }
.vs-snackbar--stacked .vs-snackbar__action { margin-left: auto; align-self: center; }
.vs-snackbar--stacked .vs-snackbar__icon ~ .vs-snackbar__msg {
  flex-basis: calc(100% - 20px - var(--vs-space-md));   /* room for leading glyph */
}

/* Enter / exit motion — all timing from motion tokens, no raw ms/s */
.vs-snackbar { transform: translateY(var(--vs-distance-sm)); opacity: 0; }
.vs-snackbar--visible {
  transform: translateY(0); opacity: 1;
  transition: transform var(--vs-duration-base) var(--vs-ease-entrance),
              opacity   var(--vs-duration-base) var(--vs-ease-entrance);
}
.vs-snackbar--dismissed {
  transform: translateY(var(--vs-distance-xs)); opacity: 0;
  transition: transform var(--vs-duration-fast) var(--vs-ease-exit),
              opacity   var(--vs-duration-fast) var(--vs-ease-exit);
}

/* Dark theme — only the shadow flips (surface/text resolve via inverse tokens) */
[data-theme="dark"] .vs-snackbar { box-shadow: var(--vs-elev-3); }

@media (prefers-reduced-motion: reduce) {
  .vs-snackbar,
  .vs-snackbar--visible,
  .vs-snackbar--dismissed {
    transform: none;
    transition: opacity var(--vs-duration-instant) var(--vs-ease-standard);
  }
}
```

> `[data-theme="dark"] .vs-elev-3` already resolves to the white-tinted shadow (`rgba(255,255,255,0.10)`) via the inline dark `:root`, so no extra shadow rule is strictly required; it is listed for clarity.

## 10. Accessibility

- `role="status"` + `aria-live="polite"` for success / info / favorite / neutral (non-urgent, announced politely).
- `role="alert"` + `aria-live="assertive"` for error (announced immediately).
- Icon is `aria-hidden="true"` — status is conveyed by the message text, never color/glyph alone.
- Dismiss button: `aria-label="Dismiss notification"`; reachable by keyboard (Tab → Enter/Space).
- Action is a real `<button>`; keyboard-operable.
- **Never auto-dismiss** error snackbars or any snackbar with an Action — the user must act/acknowledge.
- **Pause** the auto-dismiss timer while the snackbar has hover or keyboard focus.
- Color contrast: white-on-navy (light) and navy-on-white (dark) both far exceed 4.5:1. Status glyphs (success/error/info/magenta) read AA on both surfaces.
- Reduced motion: opacity-only transition at `--vs-duration-instant`, no translate (see §9).

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (message text, action label, control presence per §6 rules), and variant/layout selection from §4.
> **You may NOT change:** class names, DOM structure, token bindings, glyph artwork, states, dimensions, timing values, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Open questions

- **Auto-dismiss duration:** the source labels every variant "Duration is 7 seconds," so 7000ms is the source-faithful default — adopt source 7s, or align to the web 3/4/6s ladder? (For Vince.)

## Changelog

| Date | Change |
|---|---|
| 2026-06-17 | v1.1 — layout matrix expanded to the full 6-layout range (per Vince: "not seeing the range of snackbar layout variants"); v1.0 only reproduced a subset. Static-validated; pending Vince eyeball. |
| 2026-07-06 | Phase-2 restructure — template layout only, zero value changes; provenance stripped to the repo ledger. |
