# Progress Indicators (Stepper · Pagination) (Web)

**Platform:** WEB · **Category:** Components — sequence-rendering primitives (wayfinding)
**Status:** SOLIDIFIED — v1.0 (May 2026, Option A merge) · Phase-2 restructure July 6 2026 (layout only — zero value changes) · July 7 2026 demo-to-spec alignment (SVG glyphs from the icon registry, `::before` hit-target extenders, reduced-motion selectors retargeted)
**Demo:** `vs-web-contact-sheet.html` → Navigation tab → Stepper section · Pagination section
**Composes:** — (primitives; color / type / motion / focus tokens only) · **Composed by:** checkout & sign-up flows (Part A), search-result / listing / history pages (Part B)

> Both components are sequence-rendering primitives that use the same FLIP-style sliding-pill technique with `--vs-color-primary` (Cobalt) selection state and the `--vs-duration-*` / `--vs-ease-*` motion tokens. They're paired here because they share the implementation pattern even though their semantics differ — Stepper communicates **progress through a flow** (one task), Pagination communicates **navigation through a list** (many results).

> **Why Stepper + Pagination live in one file.** They share the FLIP/sliding-pill motion recipe, the same focus-ring + state-layer model, the same sequencing (compute → animate → settle) JS pattern, and the same `prefers-reduced-motion` collapse-to-single-frame behavior. The implementation patterns are nearly identical even though the components communicate different things. Consolidating keeps the motion recipe in one place.

> **When to use which:** Stepper for "I'm walking the user through a multi-step task" (checkout, account setup, multi-page form). Pagination for "I'm letting the user navigate a list that doesn't fit on one screen" (search results, listings, account history).

---

# PART A — STEPPER

## 1. Purpose & where used

The Stepper communicates **progress through a sequential, finite set of steps** the user must complete in order. The user always knows three things:

1. Where they are now (active step).
2. What they have already completed (completed steps).
3. What is still ahead (pending steps).

Use a Stepper for:
- Linear checkout (Delivery → Billing → Place Order).
- Multi-step sign-up or onboarding (Account → Profile → Verification).
- Claim or refund wizards.
- Any flow where steps are ordered and completion is gated.

## 2. Anatomy

```
[ ●1 ]──────[ ○2 ]──────[ ○3 ]
 Delivery    Billing   Place Order
```

A Stepper is built from three pieces, repeated per step:

| Part | Class | Description |
|---|---|---|
| **Node** | `.vs-step__node` | A circle that holds either the step number (pending / active) or a checkmark (completed). Always centered on the connector line. Holds three layered glyph spans: `.vs-step__num`, `.vs-step__check`, `.vs-step__err`. |
| **Connector** | `.vs-step__connector` | A 2px horizontal line linking adjacent nodes. Renders Cobalt left of the active node (completed segment) and outline-variant grey right of the active node (pending segment). |
| **Label** | `.vs-step__label` | The step name. Sits below the node (compact) or beside it (inline) per the layout rule in §4. Always present — never icon-only. |

A Stepper requires **2 to 6 steps**. Below 2 there is no progression to communicate; above 6 the bar becomes too dense to scan at typical container widths and you should split the flow into discrete pages (each with its own internal stepper if needed).

## 3. Dimensions & tokens

### Sizing

| Property | Token / Value | Note |
|---|---|---|
| Node diameter | 32px /* component-locked */ | 44×44 touch target via transparent `::before` extender, inset −6px (§9) — see Superseded values |
| Node radius | `--vs-radius-full` (9999px) | perfect circle |
| Node border (pending state) | `1px --vs-color-outline` | |
| Connector height | 2px /* component-locked */ | |
| Connector radius | `--vs-radius-full` | rounded ends — softens the join with the node |
| Connector min-width (inline) | `--vs-space-2xl` (32px) | minimum strut |
| Number glyph | `--t-minor-size` (14px) `--t-w-medium` (500) | |
| Check / error glyph | 14×14px SVG, currentColor | check = `assets/icons/iconCheck.svg` inlined complete (native viewBox `0 0 16 16`, rendered 14×14); error `!` = the component-local 14×14 recipe in §9 |
| Label (compact / mobile) | `@include t-detail` (12px) | sits `--vs-space-xs` (4px) below node — see Superseded values |
| Label (inline / tablet+) | `@include t-minor` (14px) | sits `--vs-space-sm` (8px) right of node — see Superseded values |
| Hit target | 44×44px square centered on node (per WCAG 2.5.5) | |
| Z-index | local stacking context only — Stepper is in-flow | |

### Node

| Property | Token | Resolves |
|---|---|---|
| Pending — fill | `--vs-color-surface` | `#FFFFFF` |
| Pending — border | `1px solid --vs-color-outline` | `#D3D3DC` |
| Pending — glyph color | `--vs-color-on-surface` | `#04092C` |
| Active — fill | `--vs-color-primary` | `#1C6CDC` |
| Active — glyph color | `--vs-color-on-primary` | `#FFFFFF` |
| Completed — fill | `--vs-color-primary` | `#1C6CDC` |
| Completed — glyph color | `--vs-color-on-primary` | `#FFFFFF` |
| Disabled — fill | `--vs-color-surface-container` | `#EFEFF6` |
| Disabled — border | `1px solid --vs-color-outline-variant` | `#EFEFF6` |
| Disabled — glyph color | `--vs-color-on-surface-4` | `#A0A2B3` |
| Error — fill | `--vs-color-error` | `#DC1818` |
| Error — glyph color | `--vs-color-on-error` | `#FFFFFF` |
| Focus ring | `var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color)`, offset 2px (`--vs-focus-ring-offset`) | 2px solid `#1C6CDC` |
| Radius | `--vs-radius-full` | 9999px |

### Connector

| Property | Token | Resolves |
|---|---|---|
| Background — completed segment | `--vs-color-primary` | `#1C6CDC` |
| Background — pending segment | `--vs-color-outline-variant` | `#EFEFF6` |
| Background — error segment (left of error node) | `--vs-color-error` | `#DC1818` |
| Height | 2px /* component-locked */ | — |
| Radius | `--vs-radius-full` | 9999px |

### Label

| Property | Token | Resolves |
|---|---|---|
| Compact size | `--t-detail-size` (12px) — `@include t-detail` | 0.75rem |
| Inline size | `--t-minor-size` (14px) — `@include t-minor` | 0.875rem |
| Pending color | `--vs-color-on-surface-3` | `#717488` |
| Active color | `--vs-color-primary` | `#1C6CDC` |
| Completed color | `--vs-color-on-surface` | `#04092C` |
| Disabled color | `--vs-color-on-surface-4` | `#A0A2B3` |
| Error color | `--vs-color-error` | `#DC1818` |
| Weight — all states | `--t-w-medium` (500) | consistent across states (no weight-snap mid-transition) — see Superseded values |

### Motion tokens (timing summary — full recipe in §9)

| Animation | Duration | Ease | Starts at |
|---|---|---|---|
| Connector fill (scaleX) | `--vs-duration-slow` (340ms) | `--vs-ease-standard` | t = 0 |
| Node fill / border / color | `--vs-duration-base` (220ms) | `--vs-ease-standard` | t = `--vs-duration-slow` |
| Node glyph swap (number ↔ check) | `--vs-duration-fast` (130ms) | `--vs-ease-standard` | t = `--vs-duration-slow` |
| Number pulse on activation | `--vs-duration-base` (220ms) | `--vs-ease-standard` | t = `--vs-duration-slow` |
| Label gradient slide | `--vs-duration-slow` (340ms) | `--vs-ease-standard` | t = `--vs-duration-slow` |

Resolved ms values reflect the shipped motion tokens (`--vs-duration-fast` 130ms · `--vs-duration-base` 220ms · `--vs-duration-slow` 340ms, `--vs-ease-standard` `cubic-bezier(0.3, 0, 0, 1)`) — see Superseded values for the pre-migration annotations.

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Inline (default) | `vs-stepper` | Label sits **beside** the node; connector is the full strut between this label's right edge and the next node; connectors are flex siblings between steps. | Tablet+ widths (≥ 480px). |
| Compact | `vs-stepper--compact` | Label sits **below** the node; steps are evenly distributed; connector is absolutely positioned to span the inter-node gap; the last step's connector is hidden. | Narrow / mobile widths (< 480px). |

```
Inline:   [●1] Delivery ───────── [○2] Billing ───────── [○3] Place Order

Compact:  ●─────●─────○
          1     2     3
          Del.  Bill. Place
```

Pick the layout by container width: **compact below 480px, inline at 480px and up.** The shipped model is modifier-driven — the consuming page applies `.vs-stepper--compact` at narrow widths (the earlier media-query auto-switch language is superseded; see Superseded values).

## 5. States

Each state is a modifier on the `.vs-step` list item: `.vs-step--pending`, `.vs-step--active`, `.vs-step--completed`, `.vs-step--disabled`, `.vs-step--error`.

| State (class) | Meaning | Node fill | Node border | Glyph | Label color |
|---|---|---|---|---|---|
| **Pending** (`vs-step--pending`) | Not yet reached | `--vs-color-surface` (white) | `1px --vs-color-outline` | Number, `--vs-color-on-surface` | `--vs-color-on-surface-3` |
| **Active** (`vs-step--active`) | Current step | `--vs-color-primary` (Cobalt 450) | none | Number, `--vs-color-on-primary` (white) | `--vs-color-primary` |
| **Completed** (`vs-step--completed`) | Behind the user | `--vs-color-primary` | none | Checkmark, `--vs-color-on-primary` | `--vs-color-on-surface` |
| **Disabled** (`vs-step--disabled`) | Out of reach (rare — gated future step) | `--vs-color-surface-container` | `1px --vs-color-outline-variant` | Number, `--vs-color-on-surface-4` | `--vs-color-on-surface-4` |
| **Error** (`vs-step--error`) | Step the user must return to | `--vs-color-error` | none | `!` glyph, `--vs-color-on-error` | `--vs-color-error` |

Label weight is `--t-w-medium` (500) in **every** state — the single-element gradient label (§9) keeps weight constant so there is no weight-snap mid-transition (see Superseded values for the dropped per-state weights).

**Connector color rule:** A connector segment between two nodes is **Cobalt** (`--vs-color-primary`) when the **left** node is completed; otherwise it is **outline-variant grey** (`--vs-color-outline-variant`). The connector to the right of the active node is therefore always grey — the active step is "in flight," not yet completed.

Web is light-only (Vince, July 7 2026); dark theming is an APP concern.

## 6. Rules — do / don't

- A Stepper requires **2 to 6 steps** (§2). Split longer flows into discrete pages.
- **Page placement** — Stepper sits at the top of the working area, **below** the page title and **above** the form region. Margin below the stepper before form content begins: `--vs-space-2xl` (32px).
- **Persistence** — Once visible, the Stepper stays visible across all steps in the flow (no fade or collapse on advance). Only the state of its nodes changes.
- **Form action buttons** at the bottom of each step (Back / Continue) advance the stepper — they are the only way state changes. Do not allow the user to click a future (pending) node to skip ahead; only completed nodes are clickable to revisit.
- **Brand expression** — never tint the Stepper with magenta, gradients, or accent colors. The Cobalt-on-grey progress bar IS the visual identity for this component.
- The error state must pair with a visible error message in the form region (§10) — never color alone.

**When NOT to use — route to the sibling component:**
- Parallel views of the same content set — use **Tabs** (`components-navigation.md`) instead.
- Optional or skippable filters / facets — use **Chips** (`chips-and-filter-row.md`) or **Toggles** (`inputs.md`).
- Single-screen forms — use field grouping with `--t-heading` section labels.
- Page-hierarchy navigation — use **Breadcrumb** (`components-navigation.md`).
- Free-form, non-linear navigation between unrelated areas — use the **Top App Bar** (`components-navigation.md`).
- Determinate loading / task progress on one screen — use **Progress** in `messaging.md`.

Platform boundary: this spec is web-only; there is no app-package Stepper equivalent.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Step count | 2–6 `.vs-step` items | Flow definition (checkout, onboarding, wizard) | > 6 steps → split the flow into discrete pages (§2) | < 2 steps → don't render a Stepper |
| Step label | Step name text in `.vs-step__label` | Flow definition | Wraps — the gradient fill sweeps every wrapped line in lockstep (§9); keep labels short (1–3 words) | Label is always present — never icon-only (§2) |
| Node number | Step index (1…N) in `.vs-step__num` | Position in the `<ol>` | Never varies beyond the index | — |
| State classes | One of the five §5 modifiers per step + `aria-current="step"` on the active step | Flow controller JS | — | Initial render = step 1 active, rest pending |

Everything else (node size, connector, colors, motion) NEVER varies with data.

## 8. Copy & voice

- **Step labels:** Title Case, short noun phrases naming the step's task (demo: "Delivery", "Payment & Billing", "Place Order"). 1–3 words; never icon-only.
- Node glyphs (number / check / `!`) are decorative (`aria-hidden="true"`) — the label carries the meaning.
- Generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know). Stepper copy is wayfinding: plain and confident, never playful mid-checkout. The error step's paired form message states what to fix — urgent but never alarmist.

## 9. Reference markup & CSS

### Markup — inline layout (animated; connectors are flex siblings between steps)

The check glyph is `assets/icons/iconCheck.svg` inlined **complete** (path byte-matches the registry asset; native viewBox `0 0 16 16`, rendered 14×14). The error `!` is a component-local 14×14 SVG recipe — a 1.6px-wide bar + dot on `currentColor` — canonical here (no registry `!` icon exists; never extract the exclamation sub-path from `iconWarningCircle.svg` — that would be a truncated asset).

```html
<ol class="vs-stepper" aria-label="Checkout progress">
  <li class="vs-step vs-step--completed" data-step-index="0">
    <span class="vs-step__node">
      <span class="vs-step__num">1</span>
      <span class="vs-step__check" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 16 16" fill="none"><path d="M6.4 11.05L3.35 8L4.4 6.95L6.4 8.95L11.6 3.75L12.65 4.8L6.4 11.05Z" fill="currentColor"/></svg></span>
      <span class="vs-step__err" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 14 14" fill="none"><path d="M6.2 2.5H7.8V8.5H6.2V2.5ZM6.2 10.2H7.8V11.8H6.2V10.2Z" fill="currentColor"/></svg></span>
    </span>
    <span class="vs-step__label">Delivery</span>
  </li>
  <span class="vs-step__connector is-filled" data-connector-index="0" aria-hidden="true"></span>
  <li class="vs-step vs-step--active" aria-current="step" data-step-index="1">
    <span class="vs-step__node">
      <span class="vs-step__num">2</span>
      <span class="vs-step__check" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 16 16" fill="none"><path d="M6.4 11.05L3.35 8L4.4 6.95L6.4 8.95L11.6 3.75L12.65 4.8L6.4 11.05Z" fill="currentColor"/></svg></span>
      <span class="vs-step__err" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 14 14" fill="none"><path d="M6.2 2.5H7.8V8.5H6.2V2.5ZM6.2 10.2H7.8V11.8H6.2V10.2Z" fill="currentColor"/></svg></span>
    </span>
    <span class="vs-step__label">Billing</span>
  </li>
  <span class="vs-step__connector" data-connector-index="1" aria-hidden="true"></span>
  <li class="vs-step vs-step--pending" data-step-index="2">
    <span class="vs-step__node">
      <span class="vs-step__num">3</span>
      <span class="vs-step__check" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 16 16" fill="none"><path d="M6.4 11.05L3.35 8L4.4 6.95L6.4 8.95L11.6 3.75L12.65 4.8L6.4 11.05Z" fill="currentColor"/></svg></span>
      <span class="vs-step__err" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 14 14" fill="none"><path d="M6.2 2.5H7.8V8.5H6.2V2.5ZM6.2 10.2H7.8V11.8H6.2V10.2Z" fill="currentColor"/></svg></span>
    </span>
    <span class="vs-step__label">Place Order</span>
  </li>
</ol>
```

### Markup — compact layout (connector INSIDE each step; last step's connector hidden by CSS)

```html
<ol class="vs-stepper vs-stepper--compact" aria-label="Checkout progress">
  <li class="vs-step vs-step--completed" data-step-index="0">
    <span class="vs-step__node"><span class="vs-step__num">1</span><span class="vs-step__check" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 16 16" fill="none"><path d="M6.4 11.05L3.35 8L4.4 6.95L6.4 8.95L11.6 3.75L12.65 4.8L6.4 11.05Z" fill="currentColor"/></svg></span><span class="vs-step__err" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 14 14" fill="none"><path d="M6.2 2.5H7.8V8.5H6.2V2.5ZM6.2 10.2H7.8V11.8H6.2V10.2Z" fill="currentColor"/></svg></span></span>
    <span class="vs-step__label">Delivery</span>
    <span class="vs-step__connector is-filled" data-connector-index="0" aria-hidden="true"></span>
  </li>
  <li class="vs-step vs-step--active" aria-current="step" data-step-index="1">
    <span class="vs-step__node"><span class="vs-step__num">2</span><span class="vs-step__check" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 16 16" fill="none"><path d="M6.4 11.05L3.35 8L4.4 6.95L6.4 8.95L11.6 3.75L12.65 4.8L6.4 11.05Z" fill="currentColor"/></svg></span><span class="vs-step__err" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 14 14" fill="none"><path d="M6.2 2.5H7.8V8.5H6.2V2.5ZM6.2 10.2H7.8V11.8H6.2V10.2Z" fill="currentColor"/></svg></span></span>
    <span class="vs-step__label">Billing</span>
    <span class="vs-step__connector" data-connector-index="1" aria-hidden="true"></span>
  </li>
  <li class="vs-step vs-step--pending" data-step-index="2">
    <span class="vs-step__node"><span class="vs-step__num">3</span><span class="vs-step__check" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 16 16" fill="none"><path d="M6.4 11.05L3.35 8L4.4 6.95L6.4 8.95L11.6 3.75L12.65 4.8L6.4 11.05Z" fill="currentColor"/></svg></span><span class="vs-step__err" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 14 14" fill="none"><path d="M6.2 2.5H7.8V8.5H6.2V2.5ZM6.2 10.2H7.8V11.8H6.2V10.2Z" fill="currentColor"/></svg></span></span>
    <span class="vs-step__label">Place Order</span>
  </li>
</ol>
```

**Note:** `aria-current="step"` is set on the **active** step only. Completed steps drop it. The markup above is correct: only the Billing step carries `aria-current="step"`; the Delivery (completed) step does not.

### CSS — structure & states

```css
.vs-stepper {                              /* base = inline layout */
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  align-items: center;
  gap: var(--vs-space-md);
}
.vs-step {
  display: flex;
  align-items: center;
  gap: var(--vs-space-sm);                 /* node-to-label gap */
  flex: 0 0 auto;
}

/* Node — anchor for the layered glyphs */
.vs-step__node {
  position: relative;
  width: 32px;                             /* component-locked */
  height: 32px;
  border-radius: var(--vs-radius-full);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: var(--vs-color-surface);
  color: var(--vs-color-on-surface);
  border: 1px solid var(--vs-color-outline);
  font-size: var(--t-minor-size);
  font-weight: var(--t-w-medium);
  line-height: 1;
  transition:
    background-color var(--vs-duration-base) var(--vs-ease-standard),
    border-color     var(--vs-duration-base) var(--vs-ease-standard),
    color            var(--vs-duration-fast)  var(--vs-ease-standard);
}
/* Hit target — 44×44 (WCAG 2.5.5): transparent ::before extender (same pattern
   as .vs-icon-btn::before) — never inflates the visual 32px node. */
.vs-step__node::before {
  content: '';
  position: absolute;
  inset: -6px;                             /* 32px visual + 6px ring each side = 44×44 */
}

/* State fills */
.vs-step--active .vs-step__node,
.vs-step--completed .vs-step__node {
  background: var(--vs-color-primary);
  border-color: var(--vs-color-primary);
  color: var(--vs-color-on-primary);
}
.vs-step--disabled .vs-step__node {
  background: var(--vs-color-surface-container);
  border-color: var(--vs-color-outline-variant);
  color: var(--vs-color-on-surface-4);
}
.vs-step--disabled .vs-step__label { color: var(--vs-color-on-surface-4); -webkit-text-fill-color: var(--vs-color-on-surface-4); }
/* Error — step the user must return to; the "!" glyph (.vs-step__err) swaps in
   for the number, mirroring the completed check; pair with a visible form error */
.vs-step--error .vs-step__node { background: var(--vs-color-error); border-color: var(--vs-color-error); color: var(--vs-color-on-error); }
.vs-step--error .vs-step__label { color: var(--vs-color-error); -webkit-text-fill-color: var(--vs-color-error); }

/* Compact (label below node) — used at narrow widths (< 480px) */
.vs-stepper--compact { gap: 0; align-items: flex-start; }
.vs-stepper--compact .vs-step {
  flex: 1 1 0;
  flex-direction: column;
  align-items: center;
  gap: var(--vs-space-xs);
  position: relative;
}
.vs-stepper--compact .vs-step__connector {
  position: absolute;
  top: 15px;                               /* (32 − 2) / 2 — vertically centered on node */
  left: calc(50% + 16px + var(--vs-space-2xs));    /* = 50% + 18px */
  right: calc(-50% + 16px + var(--vs-space-2xs));
  min-width: 0;
}
.vs-stepper--compact .vs-step:last-child .vs-step__connector { display: none; }
.vs-stepper--compact .vs-step__label {
  font-size: var(--t-detail-size);
  text-align: center;
}
```

### Motion — three layered animations on advance

The Stepper's advance transition is composed of three coordinated animations. Every duration and ease comes from a motion token; nothing is hardcoded.

**1. Connector fills L→R with Cobalt** — the gray base stays in place; a `::after` pseudo with the Cobalt fill scales horizontally from `scaleX(0)` to `scaleX(1)` with `transform-origin: left center`. The class `.is-filled` is toggled when the connector's LEFT step becomes completed.

```css
.vs-step__connector {
  flex: 1 1 auto;
  height: 2px;                             /* component-locked */
  min-width: var(--vs-space-2xl);          /* 32px minimum strut (inline layout) */
  position: relative;
  background: var(--vs-color-outline-variant);
  border-radius: var(--vs-radius-full);
  overflow: hidden;
}
.vs-step__connector::after {
  content: '';
  position: absolute;
  inset: 0;
  background: var(--vs-color-primary);
  border-radius: inherit;
  transform-origin: left center;
  transform: scaleX(0);
  transition: transform var(--vs-duration-slow) var(--vs-ease-standard);
}
.vs-step__connector.is-filled::after { transform: scaleX(1); }
```

**2. Node glyph cross-fade + pulse** — the node holds layered, absolutely-positioned glyphs (number, check, and error `!`). They swap via `opacity` + `scale(0.5 ↔ 1)`. The number additionally pulses on activation via `@keyframes vs-step-num-pop` to draw the eye. The error `!` glyph swaps in exactly like the completed check.

```css
.vs-step__num,
.vs-step__check,
.vs-step__err {
  position: absolute; inset: 0;
  display: flex; align-items: center; justify-content: center;
  transition: opacity   var(--vs-duration-fast) var(--vs-ease-standard),
              transform var(--vs-duration-fast) var(--vs-ease-standard);
}
.vs-step__check,
.vs-step__err                         { opacity: 0; transform: scale(0.5); }
.vs-step--completed .vs-step__num     { opacity: 0; transform: scale(0.5); }
.vs-step--completed .vs-step__check   { opacity: 1; transform: scale(1);   }
.vs-step--error     .vs-step__num     { opacity: 0; transform: scale(0.5); }
.vs-step--error     .vs-step__err     { opacity: 1; transform: scale(1);   }
.vs-step--active    .vs-step__num     { animation: vs-step-num-pop var(--vs-duration-base) var(--vs-ease-standard); }

@keyframes vs-step-num-pop {
  0%   { transform: scale(0.7); }
  60%  { transform: scale(1.1); }
  100% { transform: scale(1);   }
}
```

**3. Label color fills L→R via `background-clip: text`** — a single label element renders the text once, with a 200%-wide horizontal gradient (Cobalt half on the left, gray half on the right) clipped to the text shape. At rest, `background-position: 100% 0` shows the gray half. On active **and** completed, `background-position: 0 0` slides the gradient so the colored half is now visible — sweeping the fill across every wrapped line simultaneously. **Single element = no risk of two layers wrapping at different break points** (which was the symptom of the earlier two-layer approach where short labels filled but multi-word labels showed the second word stuck in gray).

**Both active and completed labels share the same Cobalt fill.** Background-image colors are **not** transition-animated by default — swapping the gradient color mid-cycle (e.g., active → completed = Cobalt → ink) would produce a visible snap. Instead, the distinction between active and completed is carried by the node glyph (number ↔ check) and the `aria-current="step"` attribute, both of which animate cleanly.

```css
.vs-step__label {
  display: inline-block;            /* gradient must span the whole element */
  font-weight: var(--t-w-medium);   /* consistent across states — no weight-snap mid-transition */
  background-image: linear-gradient(
    to right,
    var(--vs-color-primary) 0%, var(--vs-color-primary) 50%,
    var(--vs-color-on-surface-3) 50%, var(--vs-color-on-surface-3) 100%
  );
  background-size: 200% 100%;
  background-repeat: no-repeat;
  background-position: 100% 0;      /* show right half = gray */
  -webkit-background-clip: text;
          background-clip: text;
  -webkit-text-fill-color: transparent;
          color: transparent;
  transition: background-position var(--vs-duration-slow) var(--vs-ease-standard);
}
.vs-step--active    .vs-step__label,
.vs-step--completed .vs-step__label { background-position: 0 0; }    /* show left half = colored */
```

### Sequencing the cycle (cause → effect)

Best-practice staged motion: the connector line should **clearly lead** the next step's fill. The connector is the cause ("the user has reached the next step"); the step's node + label fill is the effect. Two phases:

```js
// Phase 1 (t=0): connector .is-filled toggles → CSS transitions transform
//                 (scaleX 0↔1) over --vs-duration-slow.
// Phase 2 (t=--vs-duration-slow): step state classes update → CSS transitions
//                 the node fill, glyph cross-fade, and label gradient.
const longMs = parseFloat(
  getComputedStyle(document.documentElement).getPropertyValue('--vs-duration-slow')
) || 340;

// Capture mutating state BY VALUE before scheduling async work. Phase 2 fires
// asynchronously via setTimeout, by which point the outer activeIdx may have
// been mutated for the next cycle — reading the closure variable inside the
// timeout would paint the WRONG step active (off-by-one).
const targetIdx = activeIdx;

connectors.forEach(c => c.classList.toggle('is-filled', cIdx < targetIdx));

if (firstPaint || isWrap) applyStepStates();      // see exceptions below
else                      setTimeout(applyStepStates, longMs);
```

**Two exceptions where Phase 2 fires immediately, in the same frame as Phase 1:**

1. **First paint** — there is no connector to wait for; the user expects the initial state visible right away.
2. **Cycle wrap (last step → first step)** — the connectors UNFILL during a "rewind." Keeping the steps in their old (completed) states for 340ms while the connectors empty looks like the UI is stuck. Resetting the steps in the same frame keeps the rewind cohesive.

Detect wrap via the previously-rendered index: `isWrap = prevIdx > activeIdx`.

### Reduced motion

All three layers respect `prefers-reduced-motion`. The connector fill, glyph cross-fade + pop, and label gradient sweep all collapse to instant transitions; the staged sequencing logic above also collapses to a single frame so completed/active states apply atomically.

```css
@media (prefers-reduced-motion: reduce) {
  .vs-step__connector::after,
  .vs-step__num,
  .vs-step--active .vs-step__num,   /* outranks the pop-animation rule (0-2-0) */
  .vs-step__check,
  .vs-step__err,
  .vs-step__label {
    transition-duration: 0.01ms;
    animation: none;
  }
}
```

```js
// In JS: when the user prefers reduced motion, fire Phase 2 in the same frame as Phase 1
const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
if (firstPaint || isWrap || reducedMotion) applyStepStates();
else                                       setTimeout(applyStepStates, longMs);
```

## 10. Accessibility

- Wrap the Stepper in `<ol aria-label="…">` — the order matters semantically and the list role gives screen readers the count.
- The active step carries `aria-current="step"`.
- Completed steps that link back to a previous screen are real `<a>` or `<button>` elements with an accessible name like `aria-label="Edit step 1, Delivery"`. Pending and disabled steps are non-interactive `<span>`s.
- Connectors are `aria-hidden="true"` — they are decorative.
- Number/check glyphs inside nodes are also `aria-hidden="true"` — the step label and `aria-current` already convey state.
- Focus order follows visual order; left-to-right (or right-to-left in RTL).
- The error state must not rely on color alone — the `!` glyph plus the label color shift together carry the meaning, and a visible error message must appear in the form region for the affected step.
- 44×44px hit target on each interactive node, achieved with a transparent `::before` extender around the visual 32px circle (do not inflate the visual node).

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (step count 2–6, step labels, state assignment), and layout selection (inline vs `--compact`) from §4.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions, connector color rule, motion sequencing, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART B — PAGINATION

## 1. Purpose & where used

Pagination breaks a long, ordered result set into discrete pages and gives the user a deterministic way to move between them. Use pagination when:

- The result set is **finite, ordered, and ranked / sorted by a stable rule** (search results, browse listings, order history, sales history).
- The user benefits from being able to **jump ahead or back** rather than scroll.
- A direct link to a specific page is meaningful (deep links, share, bookmark).

## 2. Anatomy

```
[ < ]  [ 1 ]  [ 2 ]  [ 3 ]  [ 4 ]  [ 5 ]  [ > ]      ← short range, ≤ 7 pages
[ < ]  [ 1 ]  [ … ]  [ 4 ]  [ 5 ]  [ 6 ]  [ … ]  [ 37 ]  [ > ]      ← long range, mid-window
```

| Part | Class | Role |
|---|---|---|
| **Prev (`<`)** | `.vs-pagination__chevron.vs-pagination__chevron--prev` | Move one page back. Disabled on page 1. `--prev` flips the inlined chevron svg via `scaleX(-1)`. |
| **Next (`>`)** | `.vs-pagination__chevron` | Move one page forward. Disabled on page N. |
| **Page number** | `.vs-pagination__item` | Numeric `<button>` or `<a>`. Selected page renders in the active state. |
| **Ellipsis (`…`)** | `.vs-pagination__ellipsis` | Non-interactive `<span>` that signals collapsed page range. Renders only when the total page count exceeds the visible window. |

Interactive builds add three machinery elements (§9): `.vs-pagination__strip` (positioning wrapper), `.vs-pagination__pill` (shared sliding Cobalt pill), and `.vs-pagination__items--white` (masked white mirror layer).

## 3. Dimensions & tokens

### Sizing

| Property | Large (default) | Small |
|---|---|---|
| Item diameter | 32×32px /* component-locked */ | 26×26px /* component-locked */ |
| Item radius | `--vs-radius-full` | `--vs-radius-full` |
| Inter-item gap | `--vs-space-xs` (4px) — see Superseded values | `--vs-space-2xs` (2px) — see Superseded values |
| Label / number role | `@include t-minor` (14px / 400) | `@include t-detail` (12px / 400) |
| Selected weight override | `--t-w-medium` (500) — explicit weight token, not the role default | `--t-w-medium` (500) |
| Chevron glyph | 12×12px SVG, currentColor | 10×10px SVG, currentColor |
| Hit target | 44×44px (`::before` extender, inset −6px) | 40×40px (`::before` extender, inset −7px) |

Chevron source: `assets/icons/iconChevronRight.svg` inlined **complete** (native viewBox `0 0 14 14`), sized via CSS to 12×12 (10×10 small). Prev is the **same asset** flipped with `transform: scaleX(-1)` on the svg wrapper (`.vs-pagination__chevron--prev`) — the path is never altered.

### Token map

| Property | Token | Resolves |
|---|---|---|
| Item — enabled fill | `transparent` | — |
| Item — enabled glyph color | `--vs-color-on-surface` | `#04092C` |
| Item — hover ring | `1px solid --vs-color-outline` | `#D3D3DC` |
| Item — selected fill | `--vs-color-primary` | `#1C6CDC` |
| Item — selected glyph color | `--vs-color-on-primary` | `#FFFFFF` |
| Item — disabled ring | `1px solid --vs-color-outline-variant` | `#EFEFF6` |
| Item — disabled glyph color | `--vs-color-on-surface-4` | `#A0A2B3` |
| Item — focus ring | `var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color)`, offset 2px (`--vs-focus-ring-offset`) | 2px solid `#1C6CDC` |
| Item — radius | `--vs-radius-full` | 9999px |
| Ellipsis color | `--vs-color-on-surface-3` | `#717488` |
| Container background | inherits from page surface — pagination has no chrome of its own | — |

### Motion tokens (timing summary — full recipe in §9)

| Animation | Duration | Ease |
|---|---|---|
| Pill translate + mask follow | `--vs-duration-base` (220ms) | `--vs-ease-standard` |
| Hover ring (border-color) | `--vs-duration-fast` (130ms) | `--vs-ease-standard` |
| Slot fade-in (changed slots only) | `--vs-duration-fast` w/ `0.5×` delay | `--vs-ease-standard` |

Resolved ms values reflect the shipped motion tokens — see Superseded values for the pre-migration annotations.

## 4. Variants & modifiers

VS ships **one canonical pagination variant** — compact, with Prev / Next chevrons and adaptive numbered window. There are two **size** options for surface fit:

| Size | Class | Item diameter | When to use |
|---|---|---|---|
| **Large** (default) | `vs-pagination` | 32×32px | Default — page-level pagination on result and listing pages. |
| **Small** | `vs-pagination--small` | 26×26px | Dense surfaces — pagination embedded in a card, sidebar, or toolbar where vertical rhythm is tight. |

There is **no "with first/last button" variant**. Prev and Next are always present (and always rendered as chevrons, never as the words "Previous" / "Next"). For long ranges, the ellipsis pattern in §7 replaces explicit first / last buttons by always anchoring page 1 and page N in the visible window.

**Static vs interactive rendering:** interactive builds carry `data-pagination-interactive` and use the sliding-pill machinery (§9). When the pagination is not interactive (no `data-pagination-interactive`), the active item carries its own per-item Cobalt fill — the pill / mask machinery is not used. This keeps the static state matrix readable in isolation.

### Responsive

| Breakpoint | Behavior |
|---|---|
| Desktop / tablet (≥ 768px) | Use the **Large** size (44×44 hit). Default 7-slot ellipsis window. |
| Mobile (< 768px) | Use the **Small** size (40×40 hit). The ellipsis window collapses from 7 slots to **5 slots** to keep the row inside the viewport without horizontal scroll. Truncation logic: `[Prev] · [1] [...] [active] [...] [N] · [Next]`. The active page is always centered when middle-of-range; first/last position pins to the edge as on desktop. |
| Mobile, very narrow (< 360px) | Drop number labels entirely and show only `[Prev] · Page X of Y · [Next]` as a compact summary. Same accessibility model — Prev/Next are the only interactive controls; the summary is a non-interactive `<span>` with `aria-current="page"` semantics. |

> **Don't make the row scroll horizontally on mobile.** Pagination is meta-navigation; horizontal scroll inside it makes pages feel hidden, not findable. Collapse instead.

**Size-rule recap.** Per the system-wide convention: **Large is desktop, Small is mobile.** Pick the size by viewport, not by personal preference. A "small pagination on desktop" should only appear inside dense in-page widgets (e.g., a paginated table inside a settings tab), never as the page-level pagination.

## 5. States

| State | Page-number item | Prev / Next chevron |
|---|---|---|
| **Enabled** (default, unselected) | Number, no fill, color `--vs-color-on-surface` | Chevron, no fill, color `--vs-color-on-surface` |
| **Hover** | `1px --vs-color-outline` ring, no fill | `1px --vs-color-outline` ring, no fill |
| **Pressed / Selected** | `--vs-color-primary` fill, `--vs-color-on-primary` glyph | (Pressed only — momentary feedback) `--vs-color-primary` fill, `--vs-color-on-primary` glyph |
| **Disabled** | `1px --vs-color-outline-variant` ring, glyph at `--vs-color-on-surface-4` | Same — used on Prev (page 1) and Next (page N) |
| **Ellipsis** | Static `…` glyph at `--vs-color-on-surface-3`, no border, non-interactive | n/a |

> **Selected = Pressed visually.** A page-number's "selected" state and its momentary "pressed" feedback share the same visual treatment — Cobalt fill with white glyph. The user cannot press the currently-selected page (it has no action), so the two states never collide. This collapses the spec.

Web is light-only (Vince, July 7 2026); dark theming is an APP concern.

## 6. Rules — do / don't

- **Page placement** — pagination sits **below** the result list, centered or right-aligned per the page template's content alignment. Margin above: `--vs-space-2xl` (32px); margin below before page footer: `--vs-space-3xl` (40px).
- **Result count** — pair pagination with a "Showing 41–60 of 740 results" caption (uses `@include t-minor` at `--vs-color-on-surface-3`). The caption sits **above** the pagination, left-aligned to the result list. Pagination on its own is a navigation control; the caption gives it scale.
- **Loading state** — when a page change is in flight, disable the entire pagination (set every interactive `disabled`) and overlay the result list with a skeleton grid (`messaging.md`); do not show a spinner inside the pagination itself.
- **No "Jump to page" input** — VS pagination intentionally omits a free-form page input. The ellipsis pattern + Prev / Next + the result-count caption gives the user enough to navigate without an extra control.
- **Brand expression** — never tint pagination with magenta, gradients, or accent colors. The Cobalt selected pill IS the visual identity for this component.

**When NOT to use — route to the sibling component:**
- Continuous content feeds (concert recommendations, "for you" rails) — use **infinite scroll** or **Load more**.
- Carousels of cards — use the **Carousel** component (`components-carousel.md`) with its own dot/page indicator.
- Multi-step wizards — use the **Stepper** (Part A above).
- Grouped, filterable taxonomies — use **Tabs** (`components-navigation.md`) + filter chips (`chips-and-filter-row.md`).

Platform boundary: this spec is web-only; there is no app-package Pagination equivalent.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Total pages (N) | Page count of the result set | Result-set data | N > 7 → ellipsis truncation (window of 7, below) | See empty / single-page table below |
| Active page (P) | Current page, `aria-current="page"` | Router / controller state | Clamped 1…N | Initial = 1 (or deep-linked page) |
| Visible slots | 7 slots of numbers + ellipses | Computed from P and N per the table below | Mobile window collapses to 5 slots (§4 Responsive) | — |
| Result-count caption | "Showing 41–60 of 740 results" | Result-set data | — | Fetch failed → `"Couldn't load results"` + retry link |

### Truncation logic — when total pages > 7

The visible window is **always 7 slots** (Prev and Next are not counted in this 7). The 7 slots are filled with a mix of page numbers and ellipses according to the position of the active page:

| Active page (P) within total (N) | Slot pattern (left → right) |
|---|---|
| **P ≤ 4** | `1  2  3  4  5  …  N` |
| **5 ≤ P ≤ N − 4** (mid range) | `1  …  P−1  P  P+1  …  N` |
| **P ≥ N − 3** | `1  …  N−4  N−3  N−2  N−1  N` |

**Examples (N = 37 total pages):**
- Active = 1: `1 2 3 4 5 … 37`
- Active = 3: `1 2 3 4 5 … 37`
- Active = 5: `1 … 4 5 6 … 37`
- Active = 18: `1 … 17 18 19 … 37`
- Active = 34: `1 … 33 34 35 36 37`
- Active = 37: `1 … 33 34 35 36 37`

Anchor rules:
1. **Page 1 is always visible** (left anchor) — gives the user an unambiguous "go home in this list" target.
2. **Page N is always visible** (right anchor) — gives the user a one-tap jump to the end.
3. **Active page is centered** in the mid-range pattern with one neighbor on each side.
4. Ellipses are non-interactive; if a user wants to land between the anchors and the window, they use Prev / Next or click an adjacent number to scroll the window one step.

When **N ≤ 7**, no ellipses appear and all pages render as numbered slots.

### Empty / single-page state

| Scenario | Treatment |
|---|---|
| Total pages = 1 | **Don't render the pagination component at all.** Single-page result lists don't need navigation chrome. The result-count caption ("Showing 1–18 of 18 results") still renders. |
| Total pages = 0 (no results) | Render the empty state for the parent surface (e.g., search) — pagination is suppressed because there's nothing to paginate through. |
| Total pages unknown (data fetch failed) | Render the result-count caption as `"Couldn't load results"` with a retry link, and suppress pagination. |

> **Rule of thumb:** if the user can't act on it (single page, no pages, or load failed), don't show it.

## 8. Copy & voice

- Page items render **digits only**; each carries `aria-label="Page N"` (selected: `aria-label="Page N, current page"`).
- Prev / Next are **always chevron glyphs, never the words "Previous" / "Next"** in the visible UI; their accessible names are `aria-label="Previous page"` / `aria-label="Next page"`.
- Result-count caption: sentence case, pattern `Showing 41–60 of 740 results`.
- Fetch-failure caption: `Couldn't load results` + retry link.
- Voice per `shared/brand-guidelines.md` (Celebratory · Relatable · In-the-Know): pagination copy is purely functional wayfinding — neutral and terse, no exclamation, no urgency.

## 9. Reference markup & CSS

### Markup — static (per-item active fill; no pill machinery)

```html
<nav class="vs-pagination" aria-label="Search results pagination">
  <button class="vs-pagination__chevron vs-pagination__chevron--prev" aria-label="Previous page" disabled>
    <!-- assets/icons/iconChevronRight.svg inlined complete; --prev flips it via CSS scaleX(-1) -->
    <svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M3.40398 2.33776C3.01345 1.98114 3.01345 1.39566 3.40398 1.03904C3.78537 0.690763 4.39786 0.690763 4.77925 1.03904L10.596 6.35069C10.9865 6.70731 10.9865 7.2928 10.596 7.64942L4.77925 12.9611C4.39786 13.3093 3.78537 13.3093 3.40398 12.9611C3.01345 12.6045 3.01345 12.019 3.40398 11.6623L8.50959 7.00005L3.40398 2.33776Z" fill="currentColor"/></svg>
  </button>

  <button class="vs-pagination__item" aria-current="page" aria-label="Page 1, current page">1</button>
  <button class="vs-pagination__item" aria-label="Page 2">2</button>
  <button class="vs-pagination__item" aria-label="Page 3">3</button>
  <button class="vs-pagination__item" aria-label="Page 4">4</button>
  <button class="vs-pagination__item" aria-label="Page 5">5</button>
  <span class="vs-pagination__ellipsis" aria-hidden="true">…</span>
  <button class="vs-pagination__item" aria-label="Page 37">37</button>

  <button class="vs-pagination__chevron" aria-label="Next page">
    <svg width="14" height="14" viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M3.40398 2.33776C3.01345 1.98114 3.01345 1.39566 3.40398 1.03904C3.78537 0.690763 4.39786 0.690763 4.77925 1.03904L10.596 6.35069C10.9865 6.70731 10.9865 7.2928 10.596 7.64942L4.77925 12.9611C4.39786 13.3093 3.78537 13.3093 3.40398 12.9611C3.01345 12.6045 3.01345 12.019 3.40398 11.6623L8.50959 7.00005L3.40398 2.33776Z" fill="currentColor"/></svg>
  </button>
</nav>
```

### Markup — interactive (JS-built; sliding pill + mirror layer)

```html
<nav class="vs-pagination" data-pagination-interactive data-total="37" data-active="1"
     aria-label="Search results pagination"></nav>

<!-- The controller renders this DOM on every page change:
<nav class="vs-pagination" data-pagination-interactive>
  [chevron ‹]
  <span class="vs-pagination__strip">
    <span class="vs-pagination__pill" aria-hidden="true"></span>
    <div class="vs-pagination__items"> …7 slots of __item / __ellipsis… </div>
    <div class="vs-pagination__items vs-pagination__items--white" aria-hidden="true">
      …mirror of the same 7 slots; active mirror item gets __item--mirror-active;
      mirror items carry aria-hidden + tabindex="-1"…
    </div>
  </span>
  [chevron ›]
</nav>
Chevrons sit OUTSIDE the strip — the pill never appears under them. -->
```

### CSS — layout & states

```css
.vs-pagination {
  display: flex;
  align-items: center;
  gap: var(--vs-space-xs);            /* large default */
  /* container sets justification — usually centered or end-aligned beneath a result list */
}
.vs-pagination--small { gap: var(--vs-space-2xs); }

.vs-pagination__item,
.vs-pagination__chevron {
  position: relative;                 /* anchor for the ::before hit-target extender */
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 32px;                        /* large — component-locked */
  height: 32px;
  border-radius: var(--vs-radius-full);
  background: transparent;
  color: var(--vs-color-on-surface);
  font-family: inherit;               /* buttons don't inherit font by default */
  font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w);
  letter-spacing: var(--t-minor-ls);
  line-height: 1;
  border: 1px solid transparent;      /* reserved for hover/disabled — keeps item size constant */
  cursor: pointer;
  box-sizing: border-box;             /* 32px includes the reserved 1px border */
  /* transition list MUST include `transform` so FLIP's release animates */
  transition:
    background-color var(--vs-duration-fast)  var(--vs-ease-standard),
    border-color     var(--vs-duration-fast)  var(--vs-ease-standard),
    color            var(--vs-duration-fast)  var(--vs-ease-standard),
    transform        var(--vs-duration-base) var(--vs-ease-standard);
}
.vs-pagination--small .vs-pagination__item,
.vs-pagination--small .vs-pagination__chevron {
  width: 26px;
  height: 26px;
  font-size: var(--t-detail-size);
}

/* Hit targets — 44×44 Large / 40×40 Small (WCAG 2.5.5): transparent ::before
   extender (same pattern as .vs-icon-btn::before) — never inflates the visual circle. */
.vs-pagination__item::before,
.vs-pagination__chevron::before {
  content: '';
  position: absolute;
  inset: -6px;                        /* 32px visual + 6px ring each side = 44×44 */
}
.vs-pagination--small .vs-pagination__item::before,
.vs-pagination--small .vs-pagination__chevron::before {
  inset: -7px;                        /* 26px visual + 7px ring each side = 40×40 */
}

/* Chevron glyph — iconChevronRight.svg inlined complete (viewBox 0 0 14 14),
   rendered 12×12 (10×10 small) via CSS; --prev flips the svg wrapper only. */
.vs-pagination__chevron svg { width: 12px; height: 12px; }
.vs-pagination--small .vs-pagination__chevron svg { width: 10px; height: 10px; }
.vs-pagination__chevron--prev svg { transform: scaleX(-1); }

.vs-pagination__item:hover:not([aria-current]):not(:disabled):not([aria-hidden="true"]),
.vs-pagination__chevron:hover:not(:disabled) {
  border-color: var(--vs-color-outline);
}

/* Static (non-interactive): per-item Cobalt fill on the active page.
   Interactive: the active item drops its own background — the pill provides it. */
.vs-pagination:not([data-pagination-interactive]) .vs-pagination__item[aria-current="page"] {
  background: var(--vs-color-primary);
  color: var(--vs-color-on-primary);
  font-weight: var(--t-w-medium);     /* explicit weight override per typography rule */
  cursor: default;
}
.vs-pagination[data-pagination-interactive] .vs-pagination__item[aria-current="page"] {
  background: transparent;
  color: var(--vs-color-on-surface);
  font-weight: var(--t-w-medium);
  cursor: default;
}

.vs-pagination__item:disabled,
.vs-pagination__chevron:disabled {
  border-color: var(--vs-color-outline-variant);
  color: var(--vs-color-on-surface-4);
  cursor: not-allowed;
}

.vs-pagination__ellipsis {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 32px;
  color: var(--vs-color-on-surface-3);
  font-size: var(--t-minor-size);
  user-select: none;
}
.vs-pagination--small .vs-pagination__ellipsis {
  min-width: 26px;
  font-size: var(--t-detail-size);
}
```

### Motion — sliding pill + clipping mask

The active page treatment is a **single shared Cobalt pill** that translates between page positions. A duplicated white-digit layer sits over the items, masked to a circle at the pill's current x — that mask is the **clipping mask** that lets each digit read white-on-Cobalt only when the pill is centered on it. Both the pill's transform AND the mask's center are driven by one registered custom property, `--pill-x`, which transitions over `--vs-duration-base`.

**Why this approach.** A per-item background fill is cheaper but produces a hard swap when the user clicks a new page — there's no continuity. A single moving pill animates smoothly between positions, and using it as a mask on a duplicated white layer gives correct contrast for whichever digit happens to be under the pill mid-transit, without manually toggling each item's color.

**Custom property registration:**

```css
@property --pill-x {
  syntax: '<length>';
  inherits: true;
  initial-value: 16px;
}
.vs-pagination[data-pagination-interactive] {
  --pill-x: 16px;
  /* Animating --pill-x drives BOTH the pill's transform AND the white
     layer's mask position simultaneously. Single source of truth. */
  transition: --pill-x var(--vs-duration-base) var(--vs-ease-standard);
}
```

**The pill** translates via `--pill-x`. Subtract half the pill diameter so `--pill-x` represents the center, not the leading edge:

```css
.vs-pagination__pill {
  position: absolute;
  top: 50%; left: 0;
  width: 32px; height: 32px;
  border-radius: var(--vs-radius-full);
  background: var(--vs-color-primary);
  transform: translate(calc(var(--pill-x) - 16px), -50%);
  transition: transform var(--vs-duration-base) var(--vs-ease-standard);
  z-index: 0;
  pointer-events: none;
}
.vs-pagination--small .vs-pagination__pill {
  width: 26px; height: 26px;
  transform: translate(calc(var(--pill-x) - 13px), -50%);
}
```

**The white mirror layer** — same items, same widths, in white, masked to the pill's circle. The radial-gradient mask centered at `var(--pill-x)` is the clipping mask:

```css
.vs-pagination__items--white {
  position: absolute;
  inset: 0;
  pointer-events: none;
  z-index: 2;                                /* above the dark digits */
  -webkit-mask-image: radial-gradient(circle 16px at var(--pill-x) 50%, black 99%, transparent 100%);
          mask-image: radial-gradient(circle 16px at var(--pill-x) 50%, black 99%, transparent 100%);
  -webkit-mask-repeat: no-repeat;
          mask-repeat: no-repeat;
}
.vs-pagination--small .vs-pagination__items--white {
  -webkit-mask-image: radial-gradient(circle 13px at var(--pill-x) 50%, black 99%, transparent 100%);
          mask-image: radial-gradient(circle 13px at var(--pill-x) 50%, black 99%, transparent 100%);
}
.vs-pagination__items--white .vs-pagination__item {
  color: var(--vs-color-on-primary);         /* white digits */
  background: transparent;
  border-color: transparent;
  cursor: default;
}
.vs-pagination__items--white .vs-pagination__item--mirror-active {
  font-weight: var(--t-w-medium);            /* match the active weight in real layer */
}
.vs-pagination__items--white .vs-pagination__ellipsis {
  color: transparent;                        /* hide ellipsis in mirror — never under pill */
}
```

**Sequencing — three concurrent animations on click:**

1. **Pill slides** to the new active item's x via `--pill-x` (handled by `@property` transition).
2. **Persistent number items slide between positions** via FLIP — captured below.
3. **Brand-new items fade in** via `.vs-pag-item--in` opacity-only keyframe.

**FLIP (First / Last / Invert / Play) for sliding numbers.** In the mid-range pattern (`1 … P-1 P P+1 … N`), the active item is **always at slot 3** — so going `5 → 6 → 7 …` keeps `--pill-x` mathematically constant and the pill doesn't translate. Without a separate motion for the items, those clicks have no visible feedback. FLIP solves this by capturing each persistent number's x in the OLD DOM, applying the inverse delta as an instant transform after the new DOM lands (so the item visually starts where it used to be), and animating the transform back to identity:

```js
// 1. First — capture old x of every numbered item (skip ellipses; their text
//    "…" would collide between two ellipsis slots).
const oldPositions = new Map();
oldRealItems.querySelectorAll('.vs-pagination__item').forEach(item => {
  const text = item.textContent;
  if (/^\d+$/.test(text)) oldPositions.set(text, item.getBoundingClientRect().left);
});

// 2. Last + Invert — after rebuilding the DOM, for each persistent number
//    apply translateX(oldX − newX) with transition disabled.
realItems.querySelectorAll('.vs-pagination__item').forEach((item, i) => {
  const oldX = oldPositions.get(item.textContent);
  if (oldX === undefined) return;
  const delta = oldX - item.getBoundingClientRect().left;
  if (Math.abs(delta) < 0.5) return;
  item.style.transition = 'none';
  item.style.transform = `translateX(${delta}px)`;
});

// 3. Play — next frame, drop the inline overrides; the CSS transition on
//    `transform` (--vs-duration-base) animates each item to translateX(0).
requestAnimationFrame(() => flipped.forEach(el => {
  el.style.transition = '';
  el.style.transform = '';
}));
```

Match items by digit text (each numbered slot value is unique in a 7-slot window). Apply the same delta to the corresponding mirror item at the same slot index so the white digits inside the pill mask slide along with the real ones — mid-range clicks now show the new active digit *physically arriving* under the pill, not a snap.

**Brand-new items (fade only, no FLIP).** Items whose text is **not present** in `oldPositions` (e.g., a `…` newly appearing, or a number that wasn't visible in the previous window) get the `.vs-pag-item--in` class and fade in on opacity. Items that disappear (e.g., `2` and `3` leaving the window when transitioning from `1 2 3 4 5 … N` to `1 … 4 5 6 … N`) are dropped from the DOM with no exit animation.

```css
@keyframes vs-pag-slot-in {
  from { opacity: 0; }
  to   { opacity: 1; }
}
.vs-pag-item--in {
  animation: vs-pag-slot-in var(--vs-duration-fast) var(--vs-ease-standard);
  animation-delay: calc(var(--vs-duration-fast) * 0.5);   /* let the pill lead */
  animation-fill-mode: backwards;
}
```

**Layering specificity.** The strip's items rule must scope to non-white items only — otherwise the white mirror inherits `position: relative` and falls into the flex flow, doubling the strip's width and snapping the chevrons outward. Use `:not()`:

```css
.vs-pagination__strip > .vs-pagination__items:not(.vs-pagination__items--white) {
  position: relative;
  z-index: 1;
}
.vs-pagination__items--white { position: absolute; inset: 0; }   /* must stay absolute */
```

**Browser support note.** `@property` requires Chrome 85+, Firefox 128+, Safari 16.4+. In older browsers the pill snaps to its new position (no smooth transition); the contact-sheet demo degrades gracefully.

### Reduced motion

The sliding-pill animation carries the entire visual story of "page changed." Under `prefers-reduced-motion: reduce`, the pill slide, the `--pill-x` drive on the interactive nav, the item FLIP `transform` transition, and the slot fade-in all collapse to instant transitions; the JS sequencing (compute pill geometry → animate → settle) collapses to a single frame. (Retargeted July 7 2026 — the original block hit dead selectors; see Superseded values.)

```css
@media (prefers-reduced-motion: reduce) {
  .vs-pagination[data-pagination-interactive],   /* --pill-x transition */
  .vs-pagination__pill,
  .vs-pagination__item,
  .vs-pag-item--in {
    transition-duration: 0.01ms !important;
    animation: none !important;
  }
}
```

```js
// In the pagination JS controller:
const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
if (reducedMotion) {
  // Skip the staged transition: snap pill and digit colors atomically
  applyActiveState(targetIdx);
} else {
  animatePillTo(targetIdx);
}
```

The `aria-current="page"` attribute updates synchronously regardless — assistive tech announces the new page even when the visual transition is suppressed.

## 10. Accessibility

- Wrap in `<nav aria-label="…">` so the landmark is identifiable and skippable.
- Each page item is a real `<button>` (or `<a>` if pages are hyperlink-routed). Selected: `aria-current="page"`. Each item carries an `aria-label="Page N"` for screen-reader clarity, since the visible label is just a digit.
- Prev / Next: explicit `aria-label="Previous page"` / `aria-label="Next page"`. `disabled` attribute (not just visual styling) on first / last respectively.
- Ellipsis is a `<span>` with `aria-hidden="true"` — it is decorative and the surrounding numbered slots already convey the gap. Never make the ellipsis a button (even though some systems treat it as "expand" — VS does not, because Prev/Next is the deterministic affordance).
- The white mirror layer and pill are `aria-hidden="true"` with `tabindex="-1"` on mirror items — only the real items layer is in the accessibility tree.
- Focus ring on each interactive item, offset 2px, never suppressed.
- Keyboard: Tab moves between items; Enter or Space activates. The current page is focusable but its action is a no-op.
- Touch target is 44×44px on large, 40×40px on small (achieved with a transparent `::before` extender — do not inflate the visual circle).

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (total pages, active page, computed window, caption values), and size selection (Large vs `--small`) + static vs interactive rendering from §4.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions, truncation / anchor rules, motion machinery, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Superseded values (footnote — never build from this section)

| Date dropped | Superseded value | Where it lived | Why |
|---|---|---|---|
| 2026-07-07 | Dark-theme resolution columns + theme-resolution notes + dark-contrast rules | Both parts (token maps, §5, §10) | Dark-mode content removed — web is light-only (Vince, July 7 2026). |
| 2026-07-06 | Pending / Disabled label weight `--t-w-regular` (400) | Part A States table + Label token map | Contradicted the label CSS (`font-weight: var(--t-w-medium)` — "consistent across states, no weight-snap mid-transition"); shipped contact sheet renders every state at medium. |
| 2026-07-06 | Inline label "sits 12px right of node" | Part A Sizing table | Contradicted the CSS (`gap: var(--vs-space-sm)` = 8px); shipped contact sheet uses `--vs-space-sm`. |
| 2026-07-06 | Compact label "sits 8px below node" / `--vs-space-xs` annotated "(8px)" | Part A Sizing + compact CSS comment | `--vs-space-xs` resolves to 4px on the shipped scale (`spacing-tokens.md`); token binding unchanged. |
| 2026-07-06 | Pagination inter-item gap annotations `--vs-space-xs` "(8px)" / `--vs-space-2xs` "(4px)" | Part B Sizing table | Tokens resolve to 4px / 2px on the shipped scale; token bindings unchanged. |
| 2026-07-06 | Motion annotations `--vs-duration-fast` "(150ms)" / `--vs-duration-base` "(200ms)" / `--vs-duration-slow` "(300ms)" | Both parts' animation tables | Shipped tokens resolve 130ms / 220ms / 340ms (June 5 2026 motion migration); token bindings unchanged. |
| 2026-07-06 | Pagination item transition list **without** `transform` | Part B Layout CSS | Contradicted the Motion section ("transition list MUST include `transform` so FLIP's release animates") and the shipped contact sheet, both of which include `transform`. |
| 2026-07-06 | Unscoped `.vs-pagination__item[aria-current="page"]` Cobalt fill | Part B Layout CSS | Contradicted the spec's own static-vs-interactive rule and the shipped sheet: the static fill is scoped `:not([data-pagination-interactive])`; interactive active items are transparent (the pill provides the fill). |
| 2026-07-06 | Stepper switch rule: `.vs-stepper` "defaults to compact," auto-upgrades via a 480px media query ("authors do not opt in"), `.vs-stepper--inline` class, `.vs-stepper--force-inline` escape hatch | Part A Layout section | Contradicted the spec's own modifier-class CSS and the shipped contact sheet: base `.vs-stepper` IS the inline layout; `--compact` is an authored modifier; no `--inline` / `--force-inline` class and no media query ship. The 480px threshold survives as the §4 layout-selection guidance. |
| 2026-07-06 | Compact stepper layout as CSS grid (`display: grid; grid-auto-flow: column; grid-auto-columns: 1fr` on the list; `grid-template-rows: 32px auto` on steps) | Part A Layout section | Shipped contact sheet implements the same geometry with flex (`flex: 1 1 0; flex-direction: column`) + absolute connector (`top: 15px; left/right: calc(±50% ± 18px)`) + last-child hide; connector offset formula `16px + var(--vs-space-2xs)` = 18px is identical in both. |
| 2026-07-07 | Pagination reduced-motion selectors `.vs-pagination__digit-real` / `.vs-pagination__digit-clip` | Part B §9 Reduced motion | Dead selectors — those classes exist nowhere in the spec or the shipped sheet. Retargeted to the real animated elements: `.vs-pagination__pill`, `.vs-pagination__item` (FLIP `transform`), the `--pill-x` transition on `.vs-pagination[data-pagination-interactive]`, and `.vs-pag-item--in`. |
| 2026-07-07 | Hit-target mechanism annotations: stepper "8px padding ring around the node" / pagination "padding ring around visual" / "achieved with surrounding padding" | Part A + B Sizing tables, §10 | 8px ring math gave 48×48, contradicting the specified 44×44; padding would also inflate the visual circle (background paints the padding box). Both parts now use the transparent `::before` extender (`.vs-icon-btn::before` pattern): inset −6px (44×44) / −7px small (40×40). Target sizes unchanged. |
| 2026-07-07 | Stepper JS fallback `\|\| 300` + "300ms" prose in the sequencing notes | Part A §9 Sequencing | Pre-migration remnant of `--vs-duration-slow` = 300ms; shipped token resolves 340ms (June 5 2026 motion migration). Fallback and prose now read 340ms; sheet demo dwell comment corrected 1800ms → 2040ms (6 × 340ms). |
| 2026-07-07 | Text glyphs in the shipped demo (`&#10003;` check, `!`, `‹` / `›` chevrons) + the §3 "shipped demo renders text glyphs" FLAG note | Part A §3/§9 · Part B §9 · contact sheet | Demo brought to spec: check = `assets/icons/iconCheck.svg` inlined complete (byte-matching); error `!` = the canonical 14×14 recipe now in §9; chevrons = `assets/icons/iconChevronRight.svg` inlined complete, 12×12 (10×10 small) via CSS, Prev flipped `scaleX(-1)` on the svg wrapper (new `.vs-pagination__chevron--prev` modifier). |
