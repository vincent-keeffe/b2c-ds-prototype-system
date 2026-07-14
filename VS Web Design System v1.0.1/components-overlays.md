# Overlays (Web) — Dialog · Bottom Sheet · Backdrop · Tooltip · Dropdown Menu

**Platform:** WEB · **Category:** Components (overlay primitives — modal and non-modal floating surfaces)
**Status:** SOLIDIFIED — v1.1 (May 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes; two stale v1.0 snippets moved to Superseded)
**Demo:** `vs-web-contact-sheet.html` → Overlays & Feedback → Containment Overlays panel (Dialog · Bottom Sheet · Backdrop) + Communication Overlays panel (Tooltip · Dropdown Menu)
**Composes:** Buttons (`components-buttons.md` — dialog/sheet footer actions; `.vs-icon-btn` close) · Backdrop (Part C below — required under Dialog and modal Sheet) · icons via `shared/icons.md`
**Composed by:** any surface that opens a modal decision, contextual panel, hover hint, or anchored menu. Toast / Alerts / Banners are NOT in this file — see `messaging.md`.
**Stacking:** the full `--vs-z-*` scale, the backdrop-pairing rules, and the z↔elevation pairing are canonical in `elevation-tokens.md` (Stacking section) — this file only consumes those tokens. Quick reference at the tail of this file.

> Five overlay primitives, one file: **Dialog** (Part A — blocking decision surface), **Bottom Sheet** (Part B — mobile progressive panel), **Backdrop** (Part C — the scrim under any modal-class overlay), **Tooltip** (Part D — non-blocking hover/focus hint), **Dropdown Menu** (Part E — non-blocking anchored action list). Modal-class overlays (Parts A–B) always pair with the Backdrop; non-blocking overlays (Parts D–E) never do.

> All values use VS design tokens. No hardcoded hex, raw pixel values, or arbitrary z-indices in component code.

---

# PART A — Dialog / Modal

## A1. Purpose & where used

Use a dialog when the user must make a decision or acknowledge something before continuing. Dialogs are intentionally disruptive — they block the background.

Use a dialog for:
- Confirmations with consequences ("Cancel your order?")
- Required information capture (quick forms, one-off fields)
- Full-screen detail views on mobile (ticket detail, seat map overlay)

## A2. Anatomy

```
┌─────────────────────────────────────────┐
│  Dialog title                      [✕]  │   ← .vs-dialog__header / .vs-dialog__title / .vs-dialog__close
│─────────────────────────────────────────│
│                                         │
│  Body content (text, form, detail)      │   ← .vs-dialog__body
│                                         │
│─────────────────────────────────────────│
│  [Secondary action]   [Primary action]  │   ← .vs-dialog__footer (.vs-btn children)
└─────────────────────────────────────────┘
        Scrim (full viewport, behind dialog)     ← .vs-backdrop (Part C)
```

| Part | Required |
|---|---|
| Title | Required — always clearly names the decision/content |
| Close button (✕) | Required for dismissible dialogs |
| Body content | Required |
| Action buttons | Required for confirmation dialogs; optional for informational |
| Scrim | Always present when dialog is open |

## A3. Dimensions & tokens

### Sizing

| Property | Value |
|---|---|
| Width (desktop) | 480px default; 560px max; 320px min /* component-locked */ |
| Width (mobile) | `calc(100vw − 32px)` — 16px inset each side |
| Max height | `calc(100vh − 96px)` — allows scrim to show at top and bottom |
| Border radius | `--vs-radius-lg` (16px) |
| Padding (header) | `--vs-space-xl` (24px) top + sides, `--vs-space-md` (12px) bottom |
| Padding (body) | `--vs-space-lg` (16px) sides, `--vs-space-md` (12px) top |
| Padding (footer) | `--vs-space-lg` (16px) all sides |
| Gap between footer buttons | `--vs-space-sm` (8px) |

### Token map

| Property | Token | Value |
|---|---|---|
| Dialog surface | `--vs-color-surface-bright` | `#FFFFFF` |
| Dialog shadow | `--vs-elev-4` | strongest elevation |
| Scrim | `--vs-color-scrim` | `rgba(4,9,44,0.60)` |
| Title color | `--vs-color-on-surface` | `#04092C` |
| Title size | `--t-heading-size` | 20px — `@include t-heading` in SCSS |
| Title weight | `--t-heading-w` | 500 Medium |
| Title line height | `--t-heading-lh` | 125% |
| Body color | `--vs-color-on-surface-2` | `#474B5E` |
| Body size | `--t-body-size` | 16px — `@include t-body` in SCSS |
| Body weight | `--t-body-w` | 400 Regular |
| Body line height | `--t-body-lh` | 150% |
| Divider | `--vs-color-outline-variant` | `#EFEFF6` |
| Close button color | `--vs-color-on-surface-3` | `#717488` |
| Z-index | `--vs-z-modal` | 7000 — canonical in `elevation-tokens.md` |

## A4. Variants & modifiers

No modifier classes — the variants are compositional (which parts render, which button variant sits in the footer).

| Variant | What changes | When to choose it |
|---|---|---|
| Informational (dismissible) | Action buttons optional; ✕ + scrim click + Escape all close | Content the user must acknowledge, no branching decision |
| Confirmation | Action buttons required; scrim click does **not** close; Escape = secondary/cancel action | Decisions with consequences |
| Destructive confirmation | Primary action is filled red (`--vs-color-error` bg), not cobalt | Irreversible actions ("Cancel Order") |

### Footer button layout
- Primary action: right-aligned, filled cobalt button
- Secondary action: left of primary, outlined or text button
- Destructive confirmation: primary action is filled red (`--vs-color-error` bg), not cobalt

## A5. States & behavior

| State | Dialog | Scrim |
|---|---|---|
| Closed | Not in DOM (or `display: none`) | Not rendered |
| Opening | Entering via motion (§A9 CSS) | Fades in simultaneously |
| Open | Full opacity, fully interactive | `rgba(4,9,44,0.60)` |
| Closing | Exiting via motion | Fades out simultaneously |

Scrim tint, fade CSS, and dismissal mechanics are owned by the Backdrop (Part C) — never restyle the scrim locally.

### Dismiss behavior
- Clicking the scrim: dismissible dialogs close; confirmation dialogs with consequences do not close on scrim click (user must explicitly choose an action)
- Pressing Escape: always closes dismissible dialogs; for confirmation dialogs, Escape is equivalent to the secondary/cancel action
- Close (✕) button: always closes

### Scrolling
- Header and footer are sticky — only the body content area scrolls
- When content overflows, show a subtle divider shadow below header and above footer to signal scrollability
- Never make the entire dialog scroll as a block

## A6. Rules — do / don't

- Footer actions are `.vs-btn` variants (`components-buttons.md`) — never hand-rolled buttons. The close ✕ is a `.vs-icon-btn`.
- The scrim is the canonical `.vs-backdrop` (Part C) — one component, never a local re-implementation.
- **When NOT to use a dialog:**
  - Non-critical notifications → use a Toast instead (`messaging.md`)
  - Long scrolling content → use a Bottom Sheet (Part B) or full page
  - Content the user didn't explicitly request → use a Banner (`messaging.md`)
- Platform boundary: this spec is web-only; the app equivalent is `components-dialog.md` (app package).

## A7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Title (`.vs-dialog__title`) | Names the decision/content | Task context | No truncation rule established in v1.1 (audit finding — do not infer one) | Never empty — title is required (§A2) |
| Body (`.vs-dialog__body`) | Text, form, or detail content | Task context | Body area scrolls; header/footer sticky (§A5) | Never empty — body is required (§A2) |
| Footer action labels | 1–2 button labels, may carry live values (e.g. "Confirm — $378") | `components-buttons.md` | — | Omit footer only on informational dialogs |

**What never varies:** the anatomy (§A2), token bindings (§A3), scrim pairing, and dismiss mechanics (§A5).

## A8. Copy & voice

- Title: "always clearly names the decision/content" (§A2). Case rule for the title slot is **not established** by v1.1 (reference markup uses sentence case, the shipped demo Title Case — logged as an audit finding; do not infer one).
- Button labels: Title Case, per `components-buttons.md`.
- Body: plain sentence-case prose; state consequences directly and completely (reference copy: "Once cancelled, you'll receive a full refund within 5–7 business days. This can't be undone."). Consequence-clear, never alarmist.
- The component applies no case transformation (no caps variant tokens). Generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know).

## A9. Reference markup & CSS

```html
<!-- Backdrop sits below the dialog in z-stack -->
<div class="vs-backdrop vs-backdrop--visible" aria-hidden="true"></div>

<div
  class="vs-dialog vs-dialog--open"
  role="dialog"
  aria-modal="true"
  aria-labelledby="dlg-title"
  aria-describedby="dlg-body"
>
  <header class="vs-dialog__header">
    <h2 class="vs-dialog__title" id="dlg-title">Cancel your order?</h2>
    <button class="vs-icon-btn vs-dialog__close" aria-label="Close">
      <svg width="20" height="20" viewBox="0 0 30 30" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><!-- iconClose — inlined complete from assets/icons/iconClose.svg --><path d="M6.35195 7.92148C5.91133 7.48086 5.91133 6.76836 6.35195 6.33242C6.79258 5.89648 7.50508 5.8918 7.94102 6.33242L15.0191 13.4105L22.0973 6.33242C22.5379 5.8918 23.2504 5.8918 23.6863 6.33242C24.1223 6.77305 24.127 7.48555 23.6863 7.92148L16.6082 14.9996L23.6863 22.0777C24.127 22.5184 24.127 23.2309 23.6863 23.6668C23.2457 24.1027 22.5332 24.1074 22.0973 23.6668L15.0191 16.5887L7.94102 23.6668C7.50039 24.1074 6.78789 24.1074 6.35195 23.6668C5.91602 23.2262 5.91133 22.5137 6.35195 22.0777L13.4301 14.9996L6.35195 7.92148Z" fill="currentColor"/></svg>
    </button>
  </header>
  <div class="vs-dialog__body" id="dlg-body">
    <p>Once cancelled, you'll receive a full refund within 5–7 business days. This can't be undone.</p>
  </div>
  <footer class="vs-dialog__footer">
    <button class="vs-btn vs-btn--tertiary">Keep Order</button>
    <button class="vs-btn vs-btn--primary">Cancel Order  <!-- destructive variant removed (Vince, July 7 2026); confirm-dialog action renders Primary --></button>
  </footer>
</div>
```

Layout CSS below was composed at the Phase-2 restructure **strictly from the §A3 tables — no new values**. Centering uses `inset: 0; margin: auto` so the motion `transform` stays free for the entrance/exit animation.

```css
/* Layout — every value from §A3 */
.vs-dialog {
  position: fixed;
  inset: 0;
  margin: auto;                                  /* centers a fixed element without a transform */
  height: fit-content;
  width: min(480px, calc(100vw - 32px));         /* 480 desktop default · 16px inset each side on mobile — component-locked */
  min-width: 320px;                              /* component-locked */
  max-width: 560px;                              /* component-locked */
  max-height: calc(100vh - 96px);                /* scrim stays visible top + bottom */
  display: flex;
  flex-direction: column;
  background: var(--vs-color-surface-bright);
  border-radius: var(--vs-radius-lg);
  box-shadow: var(--vs-elev-4);
  z-index: var(--vs-z-modal);
}
.vs-dialog__header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  padding: var(--vs-space-xl) var(--vs-space-xl) var(--vs-space-md);
}
.vs-dialog__title {
  font-size: var(--t-heading-size);
  font-weight: var(--t-heading-w);
  line-height: var(--t-heading-lh);
  color: var(--vs-color-on-surface);
}
.vs-dialog__close { color: var(--vs-color-on-surface-3); }
.vs-dialog__body {
  padding: var(--vs-space-md) var(--vs-space-lg) 0;
  overflow-y: auto;                              /* only the body scrolls — header/footer sticky (§A5) */
  font-size: var(--t-body-size);
  font-weight: var(--t-body-w);
  line-height: var(--t-body-lh);
  color: var(--vs-color-on-surface-2);
}
.vs-dialog__footer {
  display: flex;
  justify-content: flex-end;
  gap: var(--vs-space-sm);
  padding: var(--vs-space-lg);
}

/* Motion — dialog surface (scrim fade is owned by .vs-backdrop, Part C) */
.vs-dialog {
  transform: translateY(16px) scale(0.98);
  opacity: 0;
  transition:
    transform var(--vs-duration-slow)   var(--vs-ease-entrance),
    opacity   var(--vs-duration-slow) var(--vs-ease-entrance);
}
.vs-dialog--open {
  transform: translateY(0) scale(1);
  opacity: 1;
}
.vs-dialog--closing {
  transform: translateY(8px) scale(0.99);
  opacity: 0;
  transition:
    transform var(--vs-duration-fast) var(--vs-ease-exit),
    opacity   var(--vs-duration-fast) var(--vs-ease-exit);
}

/* Reduced motion */
@media (prefers-reduced-motion: reduce) {
  .vs-dialog {
    transform: none !important;
    transition: opacity var(--vs-duration-fast) var(--vs-ease-standard);
  }
}
```

## A10. Accessibility

- `role="dialog"` and `aria-modal="true"` on the dialog container
- `aria-labelledby` pointing to the dialog title ID
- `aria-describedby` pointing to the body content ID (if applicable)
- When dialog opens: move focus to the first focusable element (or the title if no interactive elements)
- Focus is trapped inside the dialog — Tab/Shift+Tab cycle only through dialog elements
- When dialog closes: return focus to the element that triggered it
- Scrim: `aria-hidden="true"` (it is not interactive for AT)
- Escape key: closes or cancels (see §A5 dismiss behavior)

## A11. Anti-drift contract

> **You may change:** content in the §A7 slots, and the compositional variant from §A4.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions, or copy-case rules — unless the task input directly specifies the change.
> **Icons:** registry SVGs (`shared/icons.md`) only, inlined as-is — never a hand-authored ✕ glyph.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART B — Bottom Sheet

## B1. Purpose & where used

A bottom sheet slides up from the bottom of the screen. It is the mobile equivalent of a dialog or panel — but less disruptive, since it reveals content progressively without fully blocking the page.

Use a bottom sheet for:
- Mobile filter panels ("Sort & Filter")
- Secondary selection flows (seat options, delivery methods)
- Context menus triggered from a bottom action
- Brief detail views (ticket info, event details)

## B2. Anatomy

```
░░░░░░░░░░░░░░░░░░░░   ← Scrim (.vs-backdrop, Part C)
┌──────────────────────┐
│        ──────        │ ← Drag handle (.vs-sheet__handle)
│                      │
│  Sheet title         │ ← .vs-sheet__header / .vs-sheet__title / .vs-sheet__close
│──────────────────────│
│                      │
│  Content             │ ← .vs-sheet__body
│                      │
│  [Action button]     │ ← .vs-sheet__footer (.vs-btn children)
└──────────────────────┘   ← Anchored to viewport bottom
```

## B3. Dimensions & tokens

### Sizing

| Property | Value |
|---|---|
| Width | 100% of viewport |
| Max height | 92vh (leaves a strip of scrim visible at top) |
| Default height | Content-driven; can be snapped to 50vh or 92vh |
| Border radius (top corners) | `--vs-radius-xl` (24px) |
| Bottom corners | 0 (flush with viewport bottom) |
| Drag handle size | 32×4px, `--vs-radius-full`, `--vs-color-outline` /* component-locked dims */ |
| Drag handle margin | `--vs-space-sm` (8px) auto, centered |
| Padding (content) | `--vs-space-lg` (16px) sides, `--vs-space-md` (12px) top |
| Z-index | `--vs-z-sheet` (6050) — canonical in `elevation-tokens.md` |

### Token map

| Property | Token | Value |
|---|---|---|
| Sheet surface | `--vs-color-surface-bright` | `#FFFFFF` |
| Sheet shadow | `--vs-elev-4` | — |
| Scrim | `--vs-color-scrim-light` | `rgba(4,9,44,0.40)` |
| Drag handle | `--vs-color-outline` | `#D3D3DC` |
| Title size | `--t-heading-size` | 20px — `@include t-heading` in SCSS |
| Title weight | `--t-heading-w` | 500 Medium |
| Title color | `--vs-color-on-surface` | `#04092C` |
| Body size | `--t-body-size` | 16px — `@include t-body` in SCSS |
| Body color | `--vs-color-on-surface-2` | `#474B5E` |

## B4. Variants & modifiers

No modifier classes in v1.1 — the variants are behavioral.

| Variant | What changes | When to choose it |
|---|---|---|
| Content-driven height (default) | Sheet hugs its content, up to 92vh | Most cases |
| Snapped | Height snaps to 50vh or 92vh | Longer browsing content with a predictable resting point |
| Modal (default) | Backdrop required (Part C) | Sheet takes the user's focus |
| Non-blocking | Backdrop optional (Part C "When to use") | Sheet supplements the page without taking focus |

## B5. States & behavior

### Drag behavior
- Drag handle is always visible at the top of the sheet
- Dragging down past 40% of sheet height triggers close
- Releasing drag above 40% snaps sheet back to open position
- Velocity matters: a fast flick down always closes regardless of distance

### Dismiss behavior
- Drag handle drag-to-close
- Scrim tap closes the sheet
- If a close button (✕) is present: closes the sheet
- Escape key closes the sheet

### Scrolling
- Sheet content scrolls internally when it exceeds the sheet height
- Scroll begins only after the user reaches the top of content — prevents accidental scroll-to-close

Open/closing motion lives in §B9; the scrim fade is owned by `.vs-backdrop` (Part C).

## B6. Rules — do / don't

- Footer actions are `.vs-btn` variants (`components-buttons.md`); sheet content composes existing primitives (chips, inputs, list items) — never local re-implementations.
- The scrim is the canonical `.vs-backdrop` (Part C).
- **When NOT to use a bottom sheet:**
  - Desktop — use a dialog, side panel, or inline expansion instead
  - Content that requires the user's full focus — use a full-screen modal instead
- Platform boundary: this spec is web-only; the app equivalent is `components-sheet.md` (app package — note the tracked app-vs-web top-radius divergence flagged there).

## B7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Title (`.vs-sheet__title`) | Names the panel's task (e.g. "Filter results") | Task context | No truncation rule established in v1.1 (audit finding — do not infer one) | Required — sheet is labelled by it (§B10) |
| Body (`.vs-sheet__body`) | Filter rows, option lists, brief detail | Composes existing components | Internal scroll (§B5) | — |
| Footer action labels | Button labels; may carry a live count (reference: "Apply 12 Filters") | `components-buttons.md` | — | Footer optional |

**What never varies:** anatomy (§B2), token bindings (§B3), drag/dismiss mechanics (§B5).

## B8. Copy & voice

- Button labels: Title Case, per `components-buttons.md`. The live-count pattern "Apply {n} Filters" comes from the reference markup.
- Title case rule: **not established** by v1.1 (logged as an audit finding — do not infer one).
- The component applies no case transformation (no caps variant tokens). Generated copy follows `shared/brand-guidelines.md` Voice & Tone.

## B9. Reference markup & CSS

```html
<!-- Scrim sits below the sheet in z-stack -->
<div class="vs-backdrop vs-backdrop--visible" aria-hidden="true"></div>

<div
  class="vs-sheet vs-sheet--open"
  role="dialog"
  aria-modal="true"
  aria-labelledby="sheet-title"
>
  <div class="vs-sheet__handle" role="separator" aria-orientation="horizontal" aria-hidden="true"></div>
  <header class="vs-sheet__header">
    <h2 class="vs-sheet__title" id="sheet-title">Filter results</h2>
    <button class="vs-icon-btn vs-sheet__close" aria-label="Close">
      <svg width="20" height="20" viewBox="0 0 30 30" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><!-- iconClose — inlined complete from assets/icons/iconClose.svg --><path d="M6.35195 7.92148C5.91133 7.48086 5.91133 6.76836 6.35195 6.33242C6.79258 5.89648 7.50508 5.8918 7.94102 6.33242L15.0191 13.4105L22.0973 6.33242C22.5379 5.8918 23.2504 5.8918 23.6863 6.33242C24.1223 6.77305 24.127 7.48555 23.6863 7.92148L16.6082 14.9996L23.6863 22.0777C24.127 22.5184 24.127 23.2309 23.6863 23.6668C23.2457 24.1027 22.5332 24.1074 22.0973 23.6668L15.0191 16.5887L7.94102 23.6668C7.50039 24.1074 6.78789 24.1074 6.35195 23.6668C5.91602 23.2262 5.91133 22.5137 6.35195 22.0777L13.4301 14.9996L6.35195 7.92148Z" fill="currentColor"/></svg>
    </button>
  </header>
  <div class="vs-sheet__body">
    <!-- Filter row, list of options, etc. -->
  </div>
  <footer class="vs-sheet__footer">
    <button class="vs-btn vs-btn--tertiary">Clear All</button>
    <button class="vs-btn vs-btn--primary">Apply 12 Filters</button>
  </footer>
</div>
```

Layout CSS below was composed at the Phase-2 restructure **strictly from the §B3 tables — no new values**.

```css
/* Layout — every value from §B3 */
.vs-sheet {
  position: fixed;
  left: 0; right: 0; bottom: 0;
  width: 100%;
  max-height: 92vh;                              /* strip of scrim stays visible at top */
  display: flex;
  flex-direction: column;
  background: var(--vs-color-surface-bright);
  border-radius: var(--vs-radius-xl) var(--vs-radius-xl) 0 0;  /* top corners only — bottom flush */
  box-shadow: var(--vs-elev-4);
  z-index: var(--vs-z-sheet);
}
.vs-sheet__handle {
  width: 32px; height: 4px;                      /* component-locked — source drag-handle size */
  border-radius: var(--vs-radius-full);
  background: var(--vs-color-outline);
  margin: var(--vs-space-sm) auto;               /* 8px auto, centered */
  flex: 0 0 auto;
}
.vs-sheet__header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 var(--vs-space-lg);                 /* content side padding (§B3) */
}
.vs-sheet__title {
  font-size: var(--t-heading-size);
  font-weight: var(--t-heading-w);
  color: var(--vs-color-on-surface);
}
.vs-sheet__body {
  padding: var(--vs-space-md) var(--vs-space-lg) 0;
  overflow-y: auto;                              /* internal scroll (§B5) */
  font-size: var(--t-body-size);
  color: var(--vs-color-on-surface-2);
}
.vs-sheet__footer {
  display: flex;
  gap: var(--vs-space-sm);
  padding: var(--vs-space-lg);
}

/* Motion — sheet enters from bottom (scrim fade is owned by .vs-backdrop, Part C) */
.vs-sheet {
  transform: translateY(100%);
}
.vs-sheet--open {
  transform: translateY(0);
  transition: transform var(--vs-duration-slow) var(--vs-ease-entrance);
}
.vs-sheet--closing {
  transform: translateY(100%);
  transition: transform var(--vs-duration-fast) var(--vs-ease-exit);
}

/* Reduced motion */
@media (prefers-reduced-motion: reduce) {
  .vs-sheet {
    transform: none !important;
    transition: opacity var(--vs-duration-fast) var(--vs-ease-standard);
  }
}
```

## B10. Accessibility

- `role="dialog"` and `aria-modal="true"`
- `aria-labelledby` pointing to sheet title
- Focus moves into sheet when it opens
- Focus trapped within sheet while open
- Focus returns to trigger element on close
- Drag handle: `role="separator"` or omit from tab order; close button is the keyboard dismiss mechanism

## B11. Anti-drift contract

> **You may change:** content in the §B7 slots, and the behavioral variant from §B4.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions, or copy-case rules — unless the task input directly specifies the change.
> **Icons:** registry SVGs (`shared/icons.md`) only, inlined as-is — never a hand-authored ✕ glyph.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART C — Backdrop (Scrim)

## C1. Purpose & where used

A backdrop is the dimmed surface that sits behind a modal-class overlay (Dialog, Bottom Sheet, full-screen Drawer, blocking spinner). It signals that the page beneath is **inert** until the overlay is dismissed, and provides a click-target for outside-dismiss patterns.

Always pair a backdrop with:
- Dialog / Modal (required)
- Bottom Sheet (required when modal; optional for non-blocking sheets)
- Side drawer / nav drawer on mobile (required)
- Blocking spinner (required — communicates "wait")

## C2. Anatomy

```
┌──────────────────────────────────────────────────────────────┐
│  Page content (inert when backdrop visible)                  │
│                                                              │
│        ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░           │
│        ░░░░░░░░░  Backdrop (60% navy scrim)  ░░░░░░░░       │
│        ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░           │
│        ░░░░ ┌────────────────────────────┐ ░░░░░░░░         │
│        ░░░░ │     Modal / Sheet          │ ░░░░░░░░         │
│        ░░░░ └────────────────────────────┘ ░░░░░░░░         │
│        ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░           │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

## C3. Dimensions & tokens

| Property | Token | Value |
|---|---|---|
| Color (standard) | `--vs-color-scrim` | `rgba(4,9,44,0.60)` |
| Color (heavy) | `--vs-color-scrim-heavy` | `rgba(4,9,44,0.80)` |
| Color (light) | `--vs-color-scrim-light` | `rgba(4,9,44,0.40)` |
| Z-index | `--vs-z-backdrop` | 5000 — canonical in `elevation-tokens.md` |
| Enter duration | `--vs-duration-slow` | 240ms |
| Exit duration | `--vs-duration-fast` | 160ms |
| Easing (enter) | `--vs-ease-entrance` | — |
| Easing (exit) | `--vs-ease-exit` | — |
| Blur (Blur variant only) | `backdrop-filter: blur(4px)` | component-locked — brand moments only |

The backdrop sits **below** its host overlay in the z-stack (modal: 7000, sheet: 6050, backdrop: 5000) but **above** all page content. The host overlay raises its own z-index so the backdrop dims everything except the focused overlay surface. Full pairing rules: `elevation-tokens.md` (Stacking).

## C4. Variants & modifiers

| Variant | Token | Use |
|---|---|---|
| **Standard** (default) | `--vs-color-scrim` (`rgba(4,9,44,0.60)`) | Dialogs, sheets, drawers — the canonical case |
| **Heavy** | `--vs-color-scrim-heavy` (`rgba(4,9,44,0.80)`) | Full-screen image / seat-map overlays where the underlying page would distract |
| **Light** | `--vs-color-scrim-light` (`rgba(4,9,44,0.40)`) | Non-blocking drawers (e.g., nav drawer that doesn't fully take focus on tablet) |
| **Blur** (optional) | adds `backdrop-filter: blur(4px)` to standard | Brand moments only — checkout success, reward redemption — never default |

> Stick with **Standard** unless there's an explicit reason. The scale is intentionally small.

## C5. States & behavior

| Trigger | Result |
|---|---|
| Click on backdrop | Dismiss host overlay (unless overlay opted out via `data-dismiss-on-backdrop="false"`) |
| `Escape` key | Same as backdrop click |
| Page scroll | Locked while backdrop is visible (`overflow: hidden` on `<body>`) |
| Background tab interaction | Blocked — page beneath is `aria-hidden="true"` and `inert` |

Visibility states: hidden (not rendered / `opacity: 0`) → `--visible` (fade in) → `--closing` (fade out) — CSS in §C9.

## C6. Rules — do / don't

- One backdrop component for every modal-class host — dialogs, sheets, and drawers never ship their own scrim classes.
- Do **not** use a backdrop for:
  - Tooltips, dropdown menus, popovers — these are non-blocking; clicking outside should dismiss without dimming the page
  - Toasts / snackbars — transient, non-blocking (`messaging.md`)
- Platform boundary: this spec is web-only; the app equivalent is `components-backdrop.md` (app package).

## C7. Dynamic data slots

Static component — no data slots.

## C8. Copy & voice

No text slots.

## C9. Reference markup & CSS

```html
<!-- Standard backdrop pairs with a dialog or sheet -->
<div class="vs-backdrop vs-backdrop--visible" aria-hidden="true" data-host="dlg-1"></div>

<!-- Heavy variant — blocks high-stakes operations -->
<div class="vs-backdrop vs-backdrop--heavy vs-backdrop--visible" aria-hidden="true"></div>

<!-- Blur variant — preserves spatial context (settings → quick edit) -->
<div class="vs-backdrop vs-backdrop--blur vs-backdrop--visible" aria-hidden="true"></div>
```

```css
.vs-backdrop {
  position: fixed;
  inset: 0;
  background-color: var(--vs-color-scrim);
  z-index: var(--vs-z-backdrop);
  opacity: 0;
  transition: opacity var(--vs-duration-slow) var(--vs-ease-entrance);
}
.vs-backdrop--visible { opacity: 1; }
.vs-backdrop--closing {
  opacity: 0;
  transition: opacity var(--vs-duration-fast) var(--vs-ease-exit);
}

.vs-backdrop--heavy { background-color: var(--vs-color-scrim-heavy); }
.vs-backdrop--light { background-color: var(--vs-color-scrim-light); }
.vs-backdrop--blur  { backdrop-filter: blur(4px); }

@media (prefers-reduced-motion: reduce) {
  .vs-backdrop {
    transition: none;
  }
}
```

JavaScript handler for outside-click dismissal:

```js
backdropEl.addEventListener('click', (e) => {
  if (e.target === backdropEl) {
    closeHostOverlay(backdropEl.dataset.host);
  }
});
// Escape key fallback (keyboard equivalent)
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') closeTopOverlay();
});
```

## C10. Accessibility

- The backdrop itself is **not focusable** and has no role — its only purpose is to dim the page and capture outside clicks.
- The host overlay (dialog/sheet) carries `role="dialog"` + `aria-modal="true"` and is the focus target.
- When backdrop is visible, all sibling content of the host overlay should be `aria-hidden="true"` and `inert` so screen readers and keyboard navigation can't escape the modal context.
- Outside-click dismissal must have a keyboard equivalent (Escape).

## C11. Anti-drift contract

> **You may change:** the tint variant per §C4 (Standard unless there's an explicit reason).
> **You may NOT change:** class names, token bindings, z-index binding, durations/easings, or dismissal behavior — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART D — Tooltip

## D1. Purpose & where used

A tooltip reveals a brief label or description when a user hovers over or focuses an element. It never contains interactive content.

Use a tooltip for:
- Icon button labels (the accessible name for a 24×24 icon with no visible text)
- Abbreviations or truncated text that needs full context
- Optional detail that doesn't fit inline

## D2. Anatomy

```
          ┌─────────────────┐
          │  Tooltip text   │   ← .vs-tooltip
          └────────▼────────┘   ← .vs-tooltip__arrow (8×8 rotated square)
         [  trigger element  ]
```

Arrow points toward the trigger element. Tooltip position is calculated dynamically to stay within viewport. The arrow is generated as an 8×8px square rotated 45° (so its hypotenuse aligns with the tooltip edge). Arrow inherits the tooltip's background and elevation shadow.

## D3. Dimensions & tokens

### Sizing

| Property | Value |
|---|---|
| Max width | 240px /* component-locked */ |
| Padding | `--vs-space-xs` (4px) vertical, `--vs-space-sm` (8px) horizontal |
| Border radius | `--vs-radius-xs` (4px) |
| Arrow size | 8×8px square (rendered as 6px visible after rotation) /* component-locked */ |
| Offset from trigger | 8px |

### Token map

| Property | Token | Value |
|---|---|---|
| Background | `--vs-color-inverse-surface` | `#04092C` |
| Text color | `--vs-color-inverse-on-surface` | `#FFFFFF` |
| Text size | `--t-minor-size` | 14px — `@include t-minor` in SCSS |
| Text weight | `--t-minor-w` | 400 Regular |
| Text line height | `--t-minor-lh` | 150% |
| Shadow | `--vs-elev-2` | — |
| Z-index | `--vs-z-tooltip` | 2000 — canonical in `elevation-tokens.md` |

## D4. Variants & modifiers

Five arrow placements cover all reasonable layouts. The arrow always points back at the trigger.

| Variant | Class | Arrow position | Use when |
|---|---|---|---|
| Bottom (default) | `vs-tooltip--bottom` | Bottom-center, points down | Trigger has space above (most common) |
| Top | `vs-tooltip--top` | Top-center, points up | Trigger near top of viewport (e.g., header icons) |
| Right | `vs-tooltip--right` | Right edge, points right | Trigger in a left-side rail |
| Left | `vs-tooltip--left` | Left edge, points left | Trigger in a right-side rail |
| None | `vs-tooltip--no-arrow` | (no arrow rendered) | Tooltip floats over a moving cursor or is decoupled visually from one specific element |

### Positioning priority
1. **Bottom-arrow / above the trigger** (default) — arrow points down at trigger.
2. **Top-arrow / below** if insufficient space above.
3. **Right-arrow / left side** or **Left-arrow / right side** if insufficient vertical space (e.g., trigger pinned to the left rail of the viewport).
4. **No-arrow** is reserved for cursor-following or detached cases — never the default.

## D5. States & behavior

| State | Trigger | Behavior |
|---|---|---|
| Hidden (default) | — | `opacity: 0`, `pointer-events: none` |
| Visible | Hover **or** keyboard focus on the trigger | `--visible` class; fades/slides in per §D9 CSS |
| Dismissed | Escape, blur, or cursor leaves | Returns to hidden |

| Behavior constant | Value | Why |
|---|---|---|
| Show delay | 300ms /* component-locked behavior value */ | Prevents tooltip flicker on quick passes |
| Hide delay | 100ms /* component-locked behavior value */ | Allows cursor to move to tooltip |

## D6. Rules — do / don't

- Do not use a tooltip for:
  - Error messages — use inline error text (`messaging.md` Field Error)
  - Required information — users may miss it
  - Long content — use a popover or inline expansion
  - Mobile as primary pattern — hover doesn't exist on touch; ensure icon buttons always have visible labels on mobile or use `aria-label` directly
- Never use tooltip as the only accessible name for an element — it is supplemental description, not the primary label.
- Non-blocking: never pair with a backdrop (Part C).
- Platform boundary: this spec is web-only; the app equivalent is `components-tooltip.md` (app package).

## D7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Tooltip text | Brief label or description of the trigger | Supplemental description (`aria-describedby`); never interactive content; never the only accessible name | Max-width 240px; text wraps. Long content → popover or inline expansion instead (§D6) | Never render an empty tooltip — omit it entirely |

**What never varies:** anatomy (§D2), token bindings (§D3), arrow geometry, delays (§D5).

## D8. Copy & voice

- One brief, plain phrase — a label or description, never a call to action (tooltips hold no interactive content).
- Reference copy uses sentence case ("Add to favorites"); the component applies no case transformation (no caps variant tokens).
- Generated copy follows `shared/brand-guidelines.md` Voice & Tone.

## D9. Reference markup & CSS

```html
<!-- Trigger with associated tooltip -->
<button class="vs-icon-btn" aria-describedby="tip-fav" aria-label="Add to favorites">
  <svg aria-hidden="true"><!-- heart icon — inline a registry SVG per shared/icons.md --></svg>
</button>
<div class="vs-tooltip vs-tooltip--bottom" role="tooltip" id="tip-fav">
  Add to favorites
  <span class="vs-tooltip__arrow" aria-hidden="true"></span>
</div>

<!-- Visible state — class toggled on hover/focus -->
<div class="vs-tooltip vs-tooltip--bottom vs-tooltip--visible" role="tooltip" id="tip-fav">
  Add to favorites
  <span class="vs-tooltip__arrow" aria-hidden="true"></span>
</div>
```

```css
.vs-tooltip {
  position: absolute;
  max-width: 240px;
  padding: var(--vs-space-xs) var(--vs-space-sm);
  background: var(--vs-color-inverse-surface);
  color: var(--vs-color-inverse-on-surface);
  border-radius: var(--vs-radius-xs);
  box-shadow: var(--vs-elev-2);
  font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w);
  line-height: var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls);
  z-index: var(--vs-z-tooltip);
  opacity: 0;
  pointer-events: none;
  transition:
    opacity   var(--vs-duration-instant) var(--vs-ease-entrance),
    transform var(--vs-duration-instant) var(--vs-ease-entrance);
}
.vs-tooltip--visible { opacity: 1; }

/* Arrow — rendered as a rotated square sharing the tooltip background */
.vs-tooltip__arrow {
  position: absolute;
  width: 8px;
  height: 8px;
  background: var(--vs-color-inverse-surface);
  transform: rotate(45deg);
}

/* Variant: bottom arrow (tooltip ABOVE trigger — default) */
.vs-tooltip--bottom        { transform: translateY(4px); }
.vs-tooltip--bottom.vs-tooltip--visible { transform: translateY(0); }
.vs-tooltip--bottom .vs-tooltip__arrow { bottom: -4px; left: 50%; margin-left: -4px; }

/* Variant: top arrow (tooltip BELOW trigger) */
.vs-tooltip--top           { transform: translateY(-4px); }
.vs-tooltip--top.vs-tooltip--visible    { transform: translateY(0); }
.vs-tooltip--top .vs-tooltip__arrow    { top: -4px; left: 50%; margin-left: -4px; }

/* Variant: right arrow (tooltip to LEFT of trigger) */
.vs-tooltip--right         { transform: translateX(4px); }
.vs-tooltip--right.vs-tooltip--visible  { transform: translateX(0); }
.vs-tooltip--right .vs-tooltip__arrow  { right: -4px; top: 50%; margin-top: -4px; }

/* Variant: left arrow (tooltip to RIGHT of trigger) */
.vs-tooltip--left          { transform: translateX(-4px); }
.vs-tooltip--left.vs-tooltip--visible   { transform: translateX(0); }
.vs-tooltip--left .vs-tooltip__arrow   { left: -4px; top: 50%; margin-top: -4px; }

/* Variant: no arrow */
.vs-tooltip--no-arrow .vs-tooltip__arrow { display: none; }

@media (prefers-reduced-motion: reduce) {
  .vs-tooltip { transform: none !important; }
}
```

## D10. Accessibility

- Tooltip content is associated to the trigger via `aria-describedby`
- Tooltip element has `role="tooltip"` and a unique `id`
- Tooltip appears on both hover AND keyboard focus
- Tooltip dismisses on Escape, on blur, or when cursor leaves
- Never use tooltip as the only accessible name for an element — it is supplemental description, not the primary label

## D11. Anti-drift contract

> **You may change:** the tooltip text (§D7) and the arrow variant per §D4 positioning priority.
> **You may NOT change:** class names, DOM structure, token bindings, arrow geometry, delays, or max-width — unless the task input directly specifies the change.
> **Icons:** trigger icons are registry SVGs (`shared/icons.md`), inlined as-is.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART E — Dropdown Menu

## E1. Purpose & where used

A dropdown menu reveals a list of options when a trigger is activated. Options are actions or navigation destinations.

Use a dropdown for:
- "Sort by" controls
- Account/profile menu ("My Account", "Rewards", "Sign Out")
- Context menus triggered by a ⋮ or ▾ button
- Selection within a constrained option set (when a native `<select>` is insufficient for visual reasons)

## E2. Anatomy

```
[ Trigger button ▾ ]        ← .vs-btn trigger (aria-haspopup)
┌─────────────────────┐     ← .vs-menu
│  Option 1           │     ← .vs-menu__item
│  Option 2           │
│─────────────────────│     ← .vs-menu__divider (optional group separator)
│  Option 3 (danger)  │     ← .vs-menu__item--destructive
└─────────────────────┘
```

## E3. Dimensions & tokens

### Sizing

| Property | Value |
|---|---|
| Min width | Width of trigger element (CSS floor: `min-width: 200px`) |
| Max width | 280px |
| Item height | 44px (meets touch target minimum) |
| Item padding | `--vs-space-sm` (8px) vertical, `--vs-space-lg` (16px) horizontal |
| Border radius | `--vs-radius-sm` (8px) |
| Elevation | `--vs-elev-3` |
| Z-index | `--vs-z-dropdown` (4000) — canonical in `elevation-tokens.md` |

### Token map

| Property | Token | Value |
|---|---|---|
| Menu surface | `--vs-color-surface-bright` | `#FFFFFF` |
| Menu shadow | `--vs-elev-3` | — |
| Menu border | `1px --vs-color-outline-variant` | `#EFEFF6` |
| Item text (default) | `--vs-color-on-surface` | `#04092C` |
| Item text size | `--t-body-size` | 16px — `@include t-body` in SCSS |
| Item text weight | `--t-body-w` | 400 Regular |
| Item hover overlay | `--vs-color-on-surface` @ `--vs-state-hover` | 8% dark state layer (`::after`, §E9) |
| Item focus overlay | `--vs-color-on-surface` @ `--vs-state-focus` | 12% dark state layer (`::after`, §E9) |
| Item selected text | `--vs-color-primary` | `#1C6CDC` |
| Item selected bg | `--vs-color-primary-container` | `#D6E6FD` |
| Item icon color | `--vs-color-on-surface-3` | `#717488` |
| Divider | `--vs-color-outline-variant` | `#EFEFF6` |
| Divider height | 1px | — |
| Danger item text | `--vs-color-error` | `#DC1818` |
| Disabled item text | `--vs-color-disabled-content` | `#A0A2B3` |

*(An earlier token-map draft bound item hover/focus backgrounds to `--vs-color-overlay-dark-8`/`-12` — superseded by the shipped state-layer mechanism; see Superseded values.)*

## E4. Variants & modifiers — item types

| Item type | Class / attribute | What changes | When to choose it |
|---|---|---|---|
| **Default** | `vs-menu__item` | — | Selectable option or action |
| **Selected** | `vs-menu__item--selected` + `aria-checked="true"` | Checkmark icon + `primary` text + `primary-container` bg | Currently active option |
| **With icon** | `.vs-menu__icon` child | Icon (24×24) to the left of label with `--vs-space-sm` (8px) gap | Glyph reinforces the action |
| **Destructive** | `vs-menu__item--destructive` | Uses `--vs-color-error` text | Confirm before executing |
| **Disabled** | `aria-disabled="true"` | Uses `disabled-content` text; excluded from keyboard navigation | Temporarily unavailable option |
| **Divider** | `vs-menu__divider` | 1px `outline-variant` line | Between groups of related items |

## E5. States & behavior

Item interaction states ride the neutral state layer (hover 8% / focus-visible 12% `--vs-color-on-surface` overlay — §E9 CSS); open/closing motion below.

### Positioning
- Default: opens below and left-aligned to the trigger
- Flips above trigger when insufficient space below
- Stays within viewport bounds with `--vs-space-sm` (8px) margin from edges

### Dismiss behavior
- Selecting an item closes the menu
- Pressing Escape closes the menu and returns focus to trigger
- Clicking outside the menu closes it
- Pressing Tab closes the menu and moves focus forward

### Keyboard navigation

| Key | Action |
|---|---|
| Enter / Space | Opens menu from trigger; selects focused item |
| Arrow Down | Moves focus to next item |
| Arrow Up | Moves focus to previous item |
| Home | Moves focus to first item |
| End | Moves focus to last item |
| Escape | Closes menu, returns focus to trigger |
| Tab | Closes menu, moves focus forward in page |

## E6. Rules — do / don't

- The trigger is a `.vs-btn` variant (`components-buttons.md`) — never a hand-rolled control.
- Non-blocking: never pair with a backdrop (Part C); clicking outside dismisses without dimming the page.
- Do not use a dropdown for:
  - Long lists (> ~8 items) — consider a bottom sheet (Part B) or separate page
  - Multi-select — use checkboxes instead (`inputs.md`)
  - Navigating to distinct pages — use inline nav or a full nav component (`components-navigation.md`)
- Platform boundary: this spec is web-only.

## E7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Trigger label | Reflects the current selection (reference: "Sort by: Best Match") | Updates on selection; `.vs-btn` label | — | — |
| Item labels | Action or option names | One per `role="menuitem*"` child | No truncation rule established in v1.1 (menu max-width 280px — audit finding, do not infer one) | An empty menu never opens |
| Selected state | Which item carries `--selected` + `aria-checked="true"` | Exactly one for `menuitemradio` groups | — | — |
| Item icon (optional) | 24×24 leading glyph | Registry SVGs via `shared/icons.md` — inlined as-is | — | Omit when unused |
| Dividers | Group separators | Optional, between related groups | — | Omit when unused |

**What never varies:** anatomy (§E2), token bindings (§E3), item-type treatments (§E4), keyboard behavior (§E5).

## E8. Copy & voice

- Item labels: **Title Case** — every shipped example uses it ("Best Match", "Lowest Price", "Account Settings", "Sign Out", "Reset Sort").
- Labels are short verb/noun phrases naming the action or option — no punctuation, no persuasion.
- Destructive items name the action explicitly ("Reset Sort") — never a vague "Remove".
- The component applies no case transformation (no caps variant tokens). Generated copy follows `shared/brand-guidelines.md` Voice & Tone.

## E9. Reference markup & CSS

```html
<!-- Trigger -->
<button
  id="sort-trigger"
  class="vs-btn vs-btn--tertiary"
  aria-haspopup="menu"
  aria-expanded="false"
  aria-controls="sort-menu"
>
  Sort by: Best Match
  <svg width="14" height="14" viewBox="0 0 14 14" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" style="transform:rotate(90deg)"><!-- iconChevronRight — inlined complete; rendered chevron-down via a 90° style rotation (asset untouched) --><path d="M3.40398 2.33776C3.01345 1.98114 3.01345 1.39566 3.40398 1.03904C3.78537 0.690763 4.39786 0.690763 4.77925 1.03904L10.596 6.35069C10.9865 6.70731 10.9865 7.2928 10.596 7.64942L4.77925 12.9611C4.39786 13.3093 3.78537 13.3093 3.40398 12.9611C3.01345 12.6045 3.01345 12.019 3.40398 11.6623L8.50959 7.00005L3.40398 2.33776Z" fill="currentColor"/></svg>
</button>

<!-- Menu (open state) -->
<div
  id="sort-menu"
  class="vs-menu vs-menu--open"
  role="menu"
  aria-labelledby="sort-trigger"
>
  <button class="vs-menu__item vs-menu__item--selected" role="menuitemradio" aria-checked="true">
    <svg class="vs-menu__icon" aria-hidden="true"><!-- check --></svg>
    Best Match
  </button>
  <button class="vs-menu__item" role="menuitemradio" aria-checked="false">
    Lowest Price
  </button>
  <button class="vs-menu__item" role="menuitemradio" aria-checked="false">
    Best Deal
  </button>
  <button class="vs-menu__item" role="menuitemradio" aria-checked="false">
    Closest to Stage
  </button>
  <hr class="vs-menu__divider" role="separator">
  <button class="vs-menu__item vs-menu__item--destructive" role="menuitem">
    Reset Sort
  </button>
</div>
```

```css
.vs-menu {
  background: var(--vs-color-surface-bright);
  border: 1px solid var(--vs-color-outline-variant);
  border-radius: var(--vs-radius-sm);
  box-shadow: var(--vs-elev-3);
  z-index: var(--vs-z-dropdown);
  min-width: 200px;
  padding: var(--vs-space-xs) 0;
  list-style: none;
}

.vs-menu__item {
  display: flex;
  align-items: center;
  gap: var(--vs-space-sm);
  width: 100%;
  padding: var(--vs-space-sm) var(--vs-space-lg);
  border: none;
  background: transparent;
  font-size: var(--t-body-size);
  font-weight: var(--t-body-w);
  color: var(--vs-color-on-surface);
  text-align: left;
  cursor: pointer;
  position: relative;
}

.vs-menu__item::after {
  content: '';
  position: absolute;
  inset: 0;
  background-color: var(--vs-color-on-surface);
  opacity: 0;
  transition: var(--vs-transition-overlay);
  pointer-events: none;
}
.vs-menu__item:hover::after { opacity: var(--vs-state-hover); }
.vs-menu__item:focus-visible::after { opacity: var(--vs-state-focus); }
.vs-menu__item:focus-visible {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color);
  outline-offset: -2px;  /* inset focus ring inside menu items so it doesn't poke beyond the menu edge */
}

.vs-menu__item--selected {
  background: var(--vs-color-primary-container);
  color: var(--vs-color-primary);
}
.vs-menu__item--destructive { color: var(--vs-color-error); }
.vs-menu__item[aria-disabled="true"] {
  color: var(--vs-color-disabled-content);
  pointer-events: none;
}

.vs-menu__icon { width: 24px; height: 24px; color: var(--vs-color-on-surface-3); flex-shrink: 0; }
.vs-menu__divider {
  height: 1px;
  background: var(--vs-color-outline-variant);
  border: none;
  margin: var(--vs-space-xs) 0;
}

/* Open / closing motion */
.vs-menu {
  transform: scaleY(0.95) translateY(-4px);
  transform-origin: top;
  opacity: 0;
  pointer-events: none;
}
.vs-menu--open {
  transform: scaleY(1) translateY(0);
  opacity: 1;
  pointer-events: auto;
  transition:
    transform var(--vs-duration-slow)  var(--vs-ease-entrance),
    opacity   var(--vs-duration-fast) var(--vs-ease-entrance);
}
.vs-menu--closing {
  transform: scaleY(0.97) translateY(-2px);
  opacity: 0;
  pointer-events: none;
  transition:
    transform var(--vs-duration-fast) var(--vs-ease-exit),
    opacity   var(--vs-duration-fast) var(--vs-ease-exit);
}

/* Position below trigger by default; flip above if viewport clips */

@media (prefers-reduced-motion: reduce) {
  .vs-menu { transform: none !important; }
}
```

## E10. Accessibility

- Trigger button: `aria-haspopup="menu"` and `aria-expanded="true/false"`
- Menu container: `role="menu"`
- Each item: `role="menuitem"` (action) or `role="menuitemradio"` (selection) or `role="menuitemcheckbox"`
- Selected item: `aria-checked="true"` for radio/checkbox items
- Disabled items: `aria-disabled="true"` and excluded from tab order
- Menu is labeled by its trigger: `aria-labelledby` pointing to trigger ID
- Keyboard navigation: full map in §E5

## E11. Anti-drift contract

> **You may change:** content in the §E7 slots, and item types per §E4.
> **You may NOT change:** class names, DOM structure, token bindings, state-layer mechanics, keyboard behavior, or copy-case rules — unless the task input directly specifies the change.
> **Icons:** item/trigger glyphs are registry SVGs (`shared/icons.md`), inlined as-is — never hand-authored checks or chevrons.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Overlay stacking (z-index quick reference)

The full `--vs-z-*` scale, the host↔backdrop pairing rules, and the z↔elevation pairing are defined in `elevation-tokens.md` (Stacking section) — that file is the canonical source; this table is a convenience mirror for the primitives in this file.

| Overlay | Token | Value |
|---|---|---|
| Backdrop / scrim | `--vs-z-backdrop` | `5000` |
| Bottom sheet | `--vs-z-sheet` | `6050` |
| Dialog / modal | `--vs-z-modal` | `7000` |
| Tooltip | `--vs-z-tooltip` | `2000` |
| Dropdown menu | `--vs-z-dropdown` | `4000` |
| Toast (in `messaging.md`) | `--vs-z-toast` | `1100` |

**Rule:** Never hardcode z-index values in component CSS. Always reference the tokens defined in `elevation-tokens.md`. If a new stacking context is needed, propose a new token there — don't add a literal here.

---

## Superseded values (footnote — never build from this section)

**Dialog/Sheet-local scrim classes — dropped July 6 2026.** The v1.0 draft shipped `.vs-dialog-scrim` / `.vs-sheet-scrim` fade CSS alongside each host. The v1.1 reference markup pairs both hosts with the canonical `.vs-backdrop` (Part C), whose fade CSS binds the identical tokens — the local classes duplicated the base component (Reuse Rule). Original snippets:

```css
/* SUPERSEDED — do not build from this; use .vs-backdrop (Part C) */
.vs-dialog-scrim {
  opacity: 0;
  transition: opacity var(--vs-duration-slow) var(--vs-ease-entrance);
}
.vs-dialog-scrim--open { opacity: 1; }
.vs-dialog-scrim--closing {
  opacity: 0;
  transition: opacity var(--vs-duration-fast) var(--vs-ease-exit);
}
.vs-sheet-scrim {
  opacity: 0;
  transition: opacity var(--vs-duration-slow) var(--vs-ease-entrance);
}
.vs-sheet-scrim--open { opacity: 1; }
/* v1.0 reduced-motion blocks also named these classes:
   .vs-dialog, .vs-dialog-scrim { transform: none !important; transition: opacity var(--vs-duration-fast) var(--vs-ease-standard); }
   .vs-sheet,  .vs-sheet-scrim  { transition: opacity var(--vs-duration-fast) var(--vs-ease-standard); } */
```

**Menu item hover/focus background tokens — dropped July 6 2026.** The v1.0 token map bound item hover/focus backgrounds to `--vs-color-overlay-dark-8` / `--vs-color-overlay-dark-12`. The shipped contact sheet and this file's own Reference CSS implement the neutral **state layer** instead (`::after` overlay of `--vs-color-on-surface` at `--vs-state-hover` 8% / `--vs-state-focus` 12%) — same visual result, different mechanism; the state layer is canonical (`state-tokens.md`). Original rows:

| Item hover bg | `--vs-color-overlay-dark-8` | 8% dark overlay |
| Item focus bg | `--vs-color-overlay-dark-12` | 12% dark overlay |

---

## Changelog

| Version | Date | Changes |
|---|---|---|
| Phase-2 restructure | July 6 2026 | Poured into the Phase-2 component template (Parts A–E, §1–§11 each) — hierarchy/layout only, zero value changes. §7/§8 derived from existing content. Dialog + Sheet layout CSS composed strictly from the §3 tables (previously motion-only). `.vs-dialog-scrim`/`.vs-sheet-scrim` and the menu `overlay-dark` rows moved to Superseded. Duplicate header version line consolidated. |
| 1.1 | May 2026 | Added reference HTML markup for Dialog, Bottom Sheet, Backdrop, Tooltip, and Dropdown Menu; added full CSS for `.vs-menu` and `.vs-menu__item`; updated z-index reference to defer to `elevation-tokens.md`. |
| 1.0 | April 2026 | Initial spec — Dialog / Modal · Bottom Sheet · Backdrop (Scrim) · Tooltip · Dropdown Menu. |

---

*Promotion path: 01 Working → 02 Updated (after Vince review) → 03 Final*
