# Messaging (Web) — Alerts · Feedback · Urgency

**Platform:** WEB · **Category:** Components (system-to-user messaging — merged multi-part file)
**Status:** SOLIDIFIED — v1.1 (May 2026 merge; the pre-merge Alerts v1.1, Feedback v1.1, and Urgency v1.1 specs are now Parts A, B, C below; per-primitive v1.2 notes inline) · Phase-2 restructure July 6 2026 (layout only) · v1.1 July 7 2026 sheet-parity pass (Vince-approved — see Changelog) · v1.2 July 7 2026 visual pass (uniform 1px alert/banner stroke — left accent removed) · v1.3 July 7 2026 round 2 (Urgency eye static — no pulsing eye, both platforms)
**Demo:** `vs-web-contact-sheet.html` → Communication tab → "Alerts & Banners", "Toast / Snackbar", "Progress Indicators" panels · Marketing & Trust tab → "Urgency Banners" panel
**Covers:** Part A — Inline Alert · Page Banner · Inline Field Error | Part B — Spinner · Toast / Snackbar · Skeleton · Progress Bar | Part C — Urgency Banner (Price Drop · Recently Purchased · Live)
**Composes:** status + urgency icons from `assets/icons/` (registry: `icons.md`) · **Composed by:** Buttons (`components-buttons.md` — the `.vs-btn--loading` state composes the `sm` Spinner) · Inputs (`inputs.md` — every field pairs with the Inline Field Error) · event/listing pages (Part C)

> Messaging components are the bridge between the system and the user — they confirm, warn, instruct, and provide social proof. All values use VS design tokens (`--vs-color-*`, `--t-*`, `--vs-z-*`). Motion uses `--vs-duration-*` / `--vs-ease-*` tokens with `prefers-reduced-motion` fallbacks.

> **Why Alerts + Feedback + Urgency live in one file.** All three are "the system speaks to the user" patterns. They share container/icon/aria-live conventions, color-role tokens (info/success/warning/error containers), and the question of *when* to use each is a single decision tree (system event → Toast; needs acknowledgement → Alert; persuasion/social proof → Urgency).

---

# PART A — ALERTS (Inline Alert · Page Banner · Inline Field Error)

## 1. Purpose & where used

Three acknowledgement-oriented message surfaces, scoped by blast radius:

- **Inline Alert** — placed directly within the content it relates to. It draws attention without interrupting the user's flow out of context.
- **Page Banner** — a full-width banner anchored below the top app bar. Used for site-wide or page-level announcements that apply to the entire screen, not a specific section.
- **Inline Field Error** — the smallest feedback unit — placed directly below a single form input when that field fails validation. This is distinct from an alert (which covers a section or form-level error summary).

### When to use — Inline Alert
- Form submission error summary ("3 errors found — review the fields below")
- Contextual warning within a section ("This event is postponed")
- Info that applies to a specific card or section ("Prices may vary at checkout")
- Success state after an inline action (not a form submit — use toast for that)

### When to use — Page Banner
- Maintenance / service degradation notices
- Promotional announcements ("Buy now — limited seats")
- Account-level warnings ("Your session will expire in 10 minutes")
- Legal or policy notices

**When NOT to use a Page Banner:** section-specific feedback → use Inline Alert · action confirmation → use Toast (Part B below) · a modal-level interruption → use Dialog (`components-overlays.md`).

### Decision tree

```
Message needs user attention
        │
        ├─ Does it apply to the whole page / site?
        │       └─ YES → Page Banner (sticky below nav)
        │
        ├─ Does it apply to a specific section or form?
        │       └─ YES → Inline Alert (within content)
        │
        ├─ Does it apply to a single field?
        │       └─ YES → Inline Field Error (below input)
        │
        └─ Is it a transient confirmation / event?
                └─ YES → Toast / Snackbar (see Part B below)
```

## 2. Anatomy

### Inline Alert

```
┌─────────────────────────────────────────────────────────┐
│  [icon]  Title (optional)                     [✕ opt]   │
│          Message body text.                             │
│          [Optional action link]                         │
└─────────────────────────────────────────────────────────┘
   .vs-alert__icon   .vs-alert__title / __body / __action   .vs-alert__dismiss
   (all inside .vs-alert; text column = .vs-alert__content)
```

| Part | Required |
|---|---|
| Icon | Required — never rely on color alone |
| Message body | Required |
| Title | Optional — use when the message needs context beyond the body |
| Dismiss (✕) | Optional — include when the user can acknowledge and move on |
| Action link | Optional — one action max |

### Page Banner

```
┌──────────────────────────────────────────────────────────────────────┐
│  [icon]  Banner message text                [Action]       [✕ opt]   │
└──────────────────────────────────────────────────────────────────────┘
   .vs-page-banner — full viewport width; content centered to --vs-bp-xl
```

### Inline Field Error

```
[ Text Field input            ]    ← the field itself is `.vs-field` (inputs.md) — never hand-rolled
⚠ Error message here.              ← .vs-field-error (+ .vs-field-error__icon)
```

## 3. Dimensions & tokens

### Inline Alert — layout

| Property | Token | Resolves (light) | Note |
|---|---|---|---|
| Border radius | `--vs-radius-sm` | 8px | |
| Padding | `--vs-space-md` vertical · `--vs-space-lg` horizontal | 12px · 16px | |
| Border | `1px solid` — uniform on all four edges | — | variant's line color (§4); **no left accent** — nothing thicker on any edge (Vince, July 7 2026) |
| Icon size | 20×20px /* component-locked */ | — | aligned top of first text line |
| Gap (icon to text) | `--vs-space-sm` | 8px | |
| Gap (title to body) | `--vs-space-2xs` | 2px | |
| Gap (body to action) | `--vs-space-xs` | 4px | |
| Width | fills container | — | no min/max width constraint |

### Page Banner — layout

| Property | Token | Resolves (light) | Note |
|---|---|---|---|
| Height | 48px single line /* component-locked */ | — | auto-height for multi-line (rare — keep banners short) |
| Border | `1px solid` — uniform on all four edges | — | variant's line color (§4); no left accent (Vince, July 7 2026) |
| Width | 100% viewport width | — | |
| Content max width | `--vs-bp-xl` | 1440px | centered |
| Horizontal padding | `--vs-space-xl` desktop · `--vs-space-lg` mobile | 24px · 16px | |
| Z-index | `--vs-z-banner` | 5050 | sits below sticky nav (`--vs-z-nav` 6000) and above page content. See `elevation-tokens.md` Stacking section for the full scale. |

### Inline Field Error — layout + tokens

| Property | Token | Resolves (light) | Note |
|---|---|---|---|
| Margin top | `--vs-space-xs` | 4px | above error text |
| Icon | `assets/icons/iconErrorCircle.svg` | 14×14 | small, inline with text baseline; inherits `currentColor` |
| Gap (icon to text) | `--vs-space-2xs` | 2px | |
| Icon color | `--vs-color-error` | `#DC1818` | |
| Text color | `--vs-color-error` | `#DC1818` | |
| Text size | `--t-detail-size` | 12px | |
| Text weight | `--t-detail-w` | 400 Regular (per `vs-type-tokens.css`) | see Superseded values — the pre-merge gloss claimed "500 Medium"; binding kept verbatim, intended weight is an open question |

Web is light-only (Vince, July 7 2026); dark theming is an APP concern.

### Typography — Inline Alert

| Element | Token | Value |
|---|---|---|
| Title | `--t-minor-size` (14px), `--t-minor-w-med` (500 Medium) | Short, scannable |
| Body text | `--t-minor-size` (14px), `--t-minor-w` (400 Regular — minor role default) | Supporting detail |
| Action link | `--t-minor-size` (14px), `--t-minor-w-med` (500 Medium), underlined | One action max |

Action link uses the `on-container` token of the variant (e.g., `--vs-color-on-info-container` for info). It is underlined to signal interactivity against the tinted background.

### Typography — Page Banner

| Element | Token | Value |
|---|---|---|
| Message | `--t-minor-size` (14px), `--t-body-w` (400) | Keep under ~120 chars |
| Action | `--t-minor-size` (14px), `--t-minor-w` (500), underlined | "Learn more", "View details" |

> **[FLAG — July 6 2026, do not resolve here]** Two weight-token/gloss disagreements are carried verbatim from the source: (a) the Inline Alert action-link CSS binds `var(--t-minor-w)` while its table row, SCSS include (`t-minor-medium-link`) and inline comment say 500 Medium; (b) the Page Banner action row binds `--t-minor-w` glossed "(500)". `--t-minor-w` resolves to 400. Bindings and glosses are both preserved; reconciliation is logged as a finding.

## 4. Variants & modifiers

### Inline Alert — four semantic variants

Pick by meaning, never by color preference: **Info** = neutral system context · **Success** = positive outcome confirmation · **Warning** = caution, act soon · **Error** = something failed, act now.

#### Info *(v1.2 — `--vs-color-info` is now Cobalt-400 `#277CF4`, was Cobalt-500 `#0951B6` in v1.1)*
```
Background: --vs-color-info-container      (#D6E6FD)
Text:       --vs-color-on-info-container   (#003B90)
Border:     1px --vs-color-info            (#277CF4) — uniform, all edges
Icon:       iconInfoCircle.svg, color: --vs-color-info
```

#### Success
```
Background: --vs-color-success-container      (#E6FFED)
Text:       --vs-color-on-success-container   (#008442)
Border:     1px --vs-color-success            (#19AA61) — uniform, all edges
Icon:       iconCheckCircle.svg, color: --vs-color-success
```

#### Warning *(v1.2 — orange, was yellow in v1.1)*
```
Background: --vs-color-warning-container      (#FFF5F0)
Text:       --vs-color-warning-dark           (#D54700)
Border:     1px --vs-color-warning            (#FE894E) — uniform, all edges
Icon:       iconWarningTriangle.svg, color: --vs-color-warning
```

*(`--vs-color-warning-dark` and `--vs-color-on-warning-container` both resolve to orange-600 `#D54700`; the token map summary and Reference CSS bind the `on-container` name.)*

#### Error
```
Background: --vs-color-error-container      (#FEECEC)
Text:       --vs-color-on-error-container   (#9D0706)
Border:     1px --vs-color-error            (#DC1818) — uniform, all edges
Icon:       iconErrorCircle.svg, color: --vs-color-error
```

#### Token map summary

| Variant | Class | Container bg | On-container text | Border color (1px, uniform) |
|---|---|---|---|---|
| Info | `vs-alert--info` | `--vs-color-info-container` | `--vs-color-on-info-container` | `--vs-color-info` |
| Success | `vs-alert--success` | `--vs-color-success-container` | `--vs-color-on-success-container` | `--vs-color-success` |
| Warning | `vs-alert--warning` | `--vs-color-warning-container` | `--vs-color-on-warning-container` | `--vs-color-warning` |
| Error | `vs-alert--error` | `--vs-color-error-container` | `--vs-color-on-error-container` | `--vs-color-error` |

### Icon set (variant-locked)

All four icons live in `assets/icons/` and are authored to inherit `currentColor` so the variant-specific token cascades naturally. Render at 20×20 inside alerts; 14×14 inside Inline Field Error (warning & error icons only).

| Variant | Icon file | Visual |
|---|---|---|
| Info | `assets/icons/iconInfoCircle.svg` | filled circle with lowercase "i" |
| Success | `assets/icons/iconCheckCircle.svg` | filled circle with checkmark |
| Warning | `assets/icons/iconWarningTriangle.svg` | filled triangle with exclamation |
| Error | `assets/icons/iconErrorCircle.svg` | filled circle with X (reconciled June 2026; the circle-exclamation art now lives at `iconWarningCircle.svg`) |

> Do not swap, recolor, or substitute these icons per surface. The icon-to-variant binding is fixed so users learn the visual shorthand across the product.

> **Open question (documented — do not resolve while building):** the shared status-glyph family is all-circle (`icons.md`); the web warning glyph is still the triangle (`iconWarningTriangle.svg`). The triangle is the shipped binding here — keep it until Vince closes the question.

### Page Banner — variants

#### Info (default)
```
Background: --vs-color-info-container    (#D6E6FD)
Text:       --vs-color-on-info-container (#003B90)
Border:     1px --vs-color-info          (#277CF4) — uniform, all edges
```

#### Warning *(v1.2 — orange, was yellow in v1.1)*
```
Background: --vs-color-warning-container    (#FFF5F0)
Text:       --vs-color-warning-dark         (#D54700)
Border:     1px --vs-color-warning          (#FE894E) — uniform, all edges
```

#### Error / Critical
```
Background: --vs-color-error-container    (#FEECEC)
Text:       --vs-color-on-error-container (#9D0706)
Border:     1px --vs-color-error          (#DC1818) — uniform, all edges
```

#### Promotional (brand)
```
Background: --vs-color-secondary         (#CE3197)   (magenta — brand expression)
Text:       --vs-color-on-secondary      (#FFFFFF)
```
Use the Promotional variant only for intentional brand marketing moments (sales, new features). Never for system/error states.

> **Banner stroke (Vince, July 7 2026):** uniform `1px solid` on all four edges in the variant's line color — nothing thicker on any edge, no left accent. Promotional carries no border (brand fill; it has no semantic line color).

### Inline Field Error — variants

Single variant (error only). Warning-toned field annotations are not a thing — a field either validates or it doesn't.

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| Entering | mount → add `--visible` | Inline Alert: fade + 4px translate-up (`--vs-transition-enter`) · Page Banner: slides down from top edge (`--vs-duration-slow` / `--vs-ease-entrance`) · Field Error: **instant — no enter animation** |
| Visible | `--visible` class held | resting state |
| Dismissing | swap `--visible` → `--dismissing` | Inline Alert: fade + 2px translate (`--vs-transition-exit`) · Page Banner: slides back up (`--vs-duration-fast` / `--vs-ease-exit`) · Field Error: quick opacity fade (`--vs-duration-fast` / `--vs-ease-standard`) |
| Dismiss button hover | `:hover` | opacity 0.7 → 1 |
| Dismiss button focus | `:focus-visible` | `--vs-focus-ring-width` / `--vs-focus-ring-style` ring in `currentColor`, offset 2px |
| Reduced motion | `prefers-reduced-motion: reduce` | all transforms drop; opacity-only at `--vs-duration-fast` / `--vs-ease-standard` |

Web is light-only (Vince, July 7 2026); dark theming is an APP concern.

> **Why Field Errors don't enter-animate.** A user just submitted a form and there's a problem — they need to read the message *now*, not wait 200ms for it to slide in. Treat the validation failure as the user's signal and skip ceremony.

## 6. Rules — do / don't

- The field under an Inline Field Error is `.vs-field` (`inputs.md`) — never a hand-rolled control. The error element is a sibling below it; it never restyles the field (the field's own error border/state lives in `inputs.md`).
- Icon is required on every variant — never rely on color alone; the icon, border, and text must all reinforce the variant meaning.
- Don't stack more than one Page Banner at a time. If two would apply, prioritize and show the higher-severity one.
- Don't include code snippets, log lines, or stack traces in alerts visible to fans. Those are debugging artifacts, not user messages.
- Don't dismiss-only alerts ("Got it" with no other action) for errors that need user action — make the corrective action available inline.
- Do not remove a field error message until the field is valid — screen readers won't re-announce if the message flickers.
- **When NOT to use:** transient confirmation → Toast (Part B below) · modal interruption → Dialog (`components-overlays.md`) · persuasion / social proof → Urgency Banner (Part C below).
- Platform boundary: this spec is web-only; the app equivalents are `components-banner.md` (app package) and `components-feedback-block.md` (app package).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Alert title | short context line | authored per message | Title ≤ 6 words recommended | omit element entirely (title is optional) |
| Alert body | the message | authored per message | body ≤ 24 words / ~140 chars recommended; 50 words hard ceiling — past the ceiling, link out to a full page | required — no message, no alert |
| Alert action | one link label + href | authored; one action max | keep to a short verb phrase | omit element |
| Banner message | one sentence | authored per announcement | ≤ 12 words recommended; 18-word hard ceiling — if the message needs more, it's a Dialog or a full page; keep under ~120 chars | required |
| Banner action | link label | authored ("Learn more", "View details") | single short label | omit element |
| Field error message | validation failure text | validation layer | ≤ 12 words; 16-word hard ceiling; must be specific: "Card number must be 16 digits" not "Invalid input" | element absent when field is valid |
| Icon | — | **variant-locked, never varies** (§4 icon set) | — | — |

Content-length table (consolidated):

| Variant | Recommended length | Hard ceiling | Notes |
|---|---|---|---|
| Inline Alert (title + body) | Title ≤ 6 words; body ≤ 24 words / ~140 chars | 50 words | Past the ceiling, link out to a full page |
| Page Banner | ≤ 12 words; one sentence | 18 words | If the message needs more, it's a Dialog or a full page |
| Field Error | ≤ 12 words; one phrase or sentence | 16 words | Must be specific: "Card number must be 16 digits" not "Invalid input" |

## 8. Copy & voice

Alerts are short by spec — they scan in one read. Generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know); alert copy leans Relatable/plain — it informs, it never markets (the Promotional banner is the single sanctioned brand-voice slot in this Part).

- **Lead with the problem, not the system.** ✅ "Your card was declined." ❌ "An error occurred." ❌ "We couldn't process your request."
- **Tell the user what to do next.** ✅ "Card declined — try a different payment method." ❌ "Card declined."
- **Use plain language.** Drop technical jargon (status codes, internal field names) unless the user is a developer in a developer-facing context.
- **Past tense for completed events** ("Saved", "Removed"); **present tense for ongoing state** ("Loading", "Saving"); **imperative for actions to take** ("Add a payment method").
- **Don't apologize unless the system is at fault.** "Sorry, we couldn't connect" — fine. "Sorry, the card you entered is invalid" — wrong, the user did that, just say "Card number doesn't match."

Case rules: alert titles render Title Case in the shipped demo ("Payment Failed", "Order Confirmed"); body and field-error copy are sentence case. Banner action labels are sentence case per this spec's examples ("Learn more", "View details"). *(An explicit case rule for action labels was never locked in the source — logged as a finding.)*

## 9. Reference markup & CSS

### Reference markup — Inline Alert (all four variants)

Copy verbatim from the shipped demo; icons inline the complete, unmodified registry SVG (never hand-typed or truncated).

```html
<!-- Error — role="alert" announces immediately -->
<div class="vs-alert vs-alert--error vs-alert--visible" role="alert">
  <svg class="vs-alert__icon" aria-hidden="true"><!-- inline assets/icons/iconErrorCircle.svg — complete, unmodified --></svg>
  <div class="vs-alert__content">
    <div class="vs-alert__title">Payment Failed</div>
    <div class="vs-alert__body">Your card was declined. Please check your payment details and try again.</div>
  </div>
  <button class="vs-alert__dismiss" aria-label="Dismiss">✕</button>
</div>

<!-- Warning -->
<div class="vs-alert vs-alert--warning vs-alert--visible" role="alert">
  <svg class="vs-alert__icon" aria-hidden="true"><!-- inline assets/icons/iconWarningTriangle.svg — complete, unmodified --></svg>
  <div class="vs-alert__content">
    <div class="vs-alert__title">Only 3 Tickets Left</div>
    <div class="vs-alert__body">This section is almost sold out. Complete your order to secure your seats.</div>
  </div>
</div>

<!-- Info — role="status" announces politely; with optional action link -->
<div class="vs-alert vs-alert--info vs-alert--visible" role="status">
  <svg class="vs-alert__icon" aria-hidden="true"><!-- inline assets/icons/iconInfoCircle.svg — complete, unmodified --></svg>
  <div class="vs-alert__content">
    <div class="vs-alert__title">Price Drop Alert</div>
    <div class="vs-alert__body">Prices in your saved event have dropped by 22% since you last checked.</div>
    <a class="vs-alert__action" href="#">View details</a>
  </div>
</div>

<!-- Success -->
<div class="vs-alert vs-alert--success vs-alert--visible" role="status">
  <svg class="vs-alert__icon" aria-hidden="true"><!-- inline assets/icons/iconCheckCircle.svg — complete, unmodified --></svg>
  <div class="vs-alert__content">
    <div class="vs-alert__title">Order Confirmed</div>
    <div class="vs-alert__body">Your tickets have been emailed to you. See you at the show!</div>
  </div>
</div>
```

### Reference markup — Inline Field Error

The field is the Inputs component (`.vs-field` — `inputs.md`), composed as-is; only the `.vs-field-error` element below it is owned by this spec.

```html
<div class="vs-field vs-field--error">
  <label class="vs-field__label" for="card-number">Card number</label>
  <div class="vs-field__input-wrap">
    <input id="card-number" class="vs-field__input" type="text" aria-invalid="true" aria-describedby="err-card">
  </div>
  <p class="vs-field-error" id="err-card" role="alert">
    <svg class="vs-field-error__icon" aria-hidden="true"><!-- inline assets/icons/iconErrorCircle.svg — complete, unmodified --></svg>
    Card number must be 16 digits.
  </p>
</div>
```

### Reference markup — Page Banner

```html
<!-- Place immediately after the <header> in DOM order -->
<div class="vs-page-banner vs-page-banner--visible" role="status" aria-live="polite">
  <svg aria-hidden="true"><!-- inline assets/icons/iconInfoCircle.svg — complete, unmodified --></svg>
  <span>Buy now — limited seats</span>
  <a href="#">Learn more</a>
  <button aria-label="Dismiss notification">✕</button>
</div>
```

> **[FLAG]** The source defines Page Banner variant token bindings (§4) and motion classes, but never locked variant class names or full structural CSS for the banner — only the motion rules below exist. Logged as a finding; do not invent class names beyond `.vs-page-banner` + its motion modifiers.

### Reference CSS — Inline Alert

```css
.vs-alert {
  display: flex;
  gap: var(--vs-space-sm);
  align-items: flex-start;
  padding: var(--vs-space-md) var(--vs-space-lg);
  border-radius: var(--vs-radius-sm);
  border: 1px solid;       /* uniform stroke, all four edges — no left accent (Vince, July 7 2026); color set per variant */
  position: relative;
}

/* Variant: info */
.vs-alert--info {
  background-color: var(--vs-color-info-container);
  border-color: var(--vs-color-info);
  color: var(--vs-color-on-info-container);
}
/* Variant: success */
.vs-alert--success {
  background-color: var(--vs-color-success-container);
  border-color: var(--vs-color-success);
  color: var(--vs-color-on-success-container);
}
/* Variant: warning */
.vs-alert--warning {
  background-color: var(--vs-color-warning-container);
  border-color: var(--vs-color-warning);
  color: var(--vs-color-on-warning-container);
}
/* Variant: error */
.vs-alert--error {
  background-color: var(--vs-color-error-container);
  border-color: var(--vs-color-error);
  color: var(--vs-color-on-error-container);
}

.vs-alert__icon {
  width: 20px;
  height: 20px;
  flex-shrink: 0;
  margin-top: 1px;  /* optical alignment with text cap-height */
}

/* §4 icon-to-variant color bindings (variant-locked). Previously carried as inline styles in the
   shipped demo; promoted to CSS July 7 2026 when the demo dropped inline styles — values unchanged. */
.vs-alert--info    .vs-alert__icon { color: var(--vs-color-info); }
.vs-alert--success .vs-alert__icon { color: var(--vs-color-success); }
.vs-alert--warning .vs-alert__icon { color: var(--vs-color-warning); }
.vs-alert--error   .vs-alert__icon { color: var(--vs-color-error); }

.vs-alert__content {
  flex: 1;
  min-width: 0;
}

/* type — SCSS: @include t-minor-medium */
.vs-alert__title {
  font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w-med);    /* 500 Medium */
  letter-spacing: var(--t-minor-ls-med);
  line-height: var(--t-minor-lh);
  margin: 0 0 var(--vs-space-2xs);
}

/* type — SCSS: @include t-minor */
.vs-alert__body {
  font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w);    /* 400 Regular — minor role default */
  line-height: var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls);
  margin: 0;
}

/* type — SCSS: @include t-minor-medium-link */
.vs-alert__action {
  display: inline-block;
  margin-top: var(--vs-space-xs);
  font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w);    /* 500 Medium */
  text-decoration: var(--t-minor-link-td);
  text-decoration-thickness: var(--t-minor-link-tdt);
  text-underline-offset: var(--t-minor-link-tdo);
  text-decoration-skip-ink: var(--t-minor-link-tdsi);
  color: inherit;
}

.vs-alert__dismiss {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 20px;
  height: 20px;
  border: none;
  background: transparent;
  color: inherit;
  opacity: 0.7;
  cursor: pointer;
  flex-shrink: 0;
  border-radius: var(--vs-radius-full);
  padding: 0;
}
.vs-alert__dismiss:hover { opacity: 1; }
.vs-alert__dismiss:focus-visible {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) currentColor;
  outline-offset: 2px;
}
```

### Reference CSS — Inline Field Error

> **SCSS:** Use `@include t-detail` for field error text. *(Weight gloss carried from source — see §3 note; `--t-detail-w` resolves 400 Regular.)*

```css
.vs-field-error {
  display: flex;
  align-items: center;
  gap: var(--vs-space-2xs);
  margin-top: var(--vs-space-xs);
  color: var(--vs-color-error);
  /* type — SCSS: @include t-detail */
  font-size: var(--t-detail-size);
  font-weight: var(--t-detail-w);
  line-height: var(--t-detail-lh);
  letter-spacing: var(--t-detail-ls);
}

.vs-field-error__icon {
  width: 14px;
  height: 14px;
  flex-shrink: 0;
}
```

### Reference CSS — motion (enter / exit)

Alerts mount and unmount with a short fade-and-translate. Page Banners animate in from the top; Inline Alerts cross-fade in place; Field Errors render instantly so the user sees them as soon as validation fires.

```css
/* Inline Alert — appears below or beside a form region */
.vs-alert {
  transform: translateY(4px);
  opacity: 0;
}
.vs-alert--visible {
  transform: translateY(0);
  opacity: 1;
  transition: var(--vs-transition-enter);
}
.vs-alert--dismissing {
  transform: translateY(2px);
  opacity: 0;
  transition: var(--vs-transition-exit);
}

/* Page Banner — slides down from the top edge below nav */
.vs-page-banner {
  transform: translateY(-100%);
  opacity: 0;
}
.vs-page-banner--visible {
  transform: translateY(0);
  opacity: 1;
  transition:
    transform var(--vs-duration-slow) var(--vs-ease-entrance),
    opacity   var(--vs-duration-base) var(--vs-ease-entrance);
}
.vs-page-banner--dismissing {
  transform: translateY(-100%);
  opacity: 0;
  transition:
    transform var(--vs-duration-fast) var(--vs-ease-exit),
    opacity   var(--vs-duration-fast) var(--vs-ease-exit);
}

/* Field Error — instant; no enter animation. Disappears with a quick fade. */
.vs-field-error {
  /* Visible state has no transition — the message must be readable on first paint. */
  opacity: 1;
}
.vs-field-error--dismissing {
  opacity: 0;
  transition: opacity var(--vs-duration-fast) var(--vs-ease-standard);
}

@media (prefers-reduced-motion: reduce) {
  .vs-alert,
  .vs-alert--visible,
  .vs-alert--dismissing,
  .vs-page-banner,
  .vs-page-banner--visible,
  .vs-page-banner--dismissing {
    transform: none;
    transition: opacity var(--vs-duration-fast) var(--vs-ease-standard);
  }
}
```

## 10. Accessibility

### Inline Alert
- `role="alert"` for error and warning variants (announces immediately to screen readers).
- `role="status"` for info and success variants (announces politely).
- Icon is `aria-hidden="true"` — meaning is communicated through text.
- Dismiss button: `aria-label="Dismiss"`.
- If the alert appears after a user action, ensure focus management — move focus to the alert or to the first error field.
- Do not rely on color alone — the icon, left border, and text must all reinforce the variant meaning.

### Page Banner
- `role="banner"` is reserved for the page `<header>`. Use `role="alert"` or `role="status"` on the notification banner itself.
- `aria-live="assertive"` for error/warning; `aria-live="polite"` for info/promo.
- Dismiss button: `aria-label="Dismiss notification"`.
- Banner must be reachable by keyboard — place it immediately after the `<header>` in DOM order.

### Inline Field Error
- The field error element has `role="alert"` so it announces immediately on validation failure.
- The input has `aria-invalid="true"` and `aria-describedby` pointing to the error element's `id`.
- Do not remove the error message until the field is valid — screen readers won't re-announce if the message flickers.

Container/on-container pairs are pre-validated in `color-tokens.md`.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (title, body, message, action label, error text), and variant selection from §4.
> **You may NOT change:** class names, DOM structure, token bindings, icon-to-variant bindings, states, dimensions, or copy-case rules — unless the task input directly specifies the change.
> **Icons:** registry SVGs from `assets/icons/` only, inlined complete and unmodified (harness byte-matched) — never hand-authored, truncated, or recolored glyphs.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only (the Promotional banner variant is the sanctioned starting point).

---

# PART B — FEEDBACK (Spinner · Toast · Skeleton · Progress)

## 1. Purpose & where used

Transitional-state primitives — they cover the gap between a user action and the system's answer. Spinner = unknown/short waits; Skeleton = content loading with a known layout; Progress Bar = measurable progress; Toast/Snackbar = transient confirmation of a completed event.

### Decision tree

```
User triggers an action
        │
        ├─ Process duration unknown or short?
        │       └─ YES → Spinner
        │
        ├─ Content loading with known layout?
        │       └─ YES → Skeleton loader
        │
        ├─ Progress measurable as percentage?
        │       └─ YES → Progress bar (determinate)
        │               NO → Progress bar (indeterminate) or Spinner
        │
        └─ Action complete / system event?
                └─ YES → Toast/Snackbar
                          ├─ Error requiring action? → No auto-dismiss
                          └─ Confirmation? → Auto-dismiss (3–4s)
```

### When two primitives could apply

| Scenario | Use this | Not this | Why |
|---|---|---|---|
| Loading a list of search results | Skeleton (one per result row) | Spinner centered above the list | Skeleton preserves layout; spinner causes a jump when results arrive |
| Submitting a form | Spinner inside the submit button | Toast saying "submitting…" | Inline feedback at the action point is faster to perceive than a toast |
| File upload | Progress bar (determinate) | Spinner | Upload progress is measurable; show the user how much is left |
| Loading a single hero image | Skeleton at the image's aspect ratio | Spinner centered on the empty space | Avoids the layout-shift jump when the image arrives |
| Confirmation that an action succeeded | Toast (success variant) | Modal with OK button | Toast doesn't break the user's flow; modal is overkill for "confirmed" |

## 2. Anatomy

### Spinner

```
        ┌─────┐
       ╱       ╲     ← Active arc (rotating)  .vs-spinner__arc
      │  ╲      │      • stroke-width per size
      │    ╲   │      • color = --vs-color-primary
       ╲       ╱
        └─────┘       ← Track ring (static, --vs-color-outline)  .vs-spinner__track
        ↑
      Diameter (16/24/40/56 px)   — root element .vs-spinner
```

### Toast / Snackbar

```
┌─────────────────────────────────────────────────┐
│  ┌─┐                                       ┌─┐  │
│  │I│   Message text                       │ ✕│  │
│  └─┘                                       └─┘  │
│        Optional action link                     │
└─────────────────────────────────────────────────┘
   ↑          ↑              ↑                ↑
  Icon     Message        Action          Dismiss
  (req)    (req)          (optional)      (req if persistent)
  .vs-toast__icon  __body  __action       __dismiss   — root .vs-toast
```

| Part | Required |
|---|---|
| Message text | Required |
| Icon | Required (never color-only) |
| Dismiss button (✕) | Required for persistent toasts; optional for auto-dismiss |
| Action link/button | Optional |

### Skeleton Loader

A skeleton is a placeholder that mirrors the shape and approximate size of the content it will replace. It uses a gentle opacity pulse (the "shimmer", `vs-shimmer`) to communicate activity — pulse-not-gradient per VS Motion `progress.skeleton` (adopted July 7 2026).

```
Event card skeleton:
┌────────────────────────┐
│                        │  ← Image placeholder (aspect ratio preserved)
│   [shimmer block]      │       --vs-radius-lg (16px)   .vs-skeleton--image
│                        │
└────────────────────────┘
  ████████████████ ←──── Title line (80% width, 16px tall, --vs-radius-sm)  .vs-skeleton--line-lg
  ████████████ ←──────── Subtitle line (60% width, 14px tall, --vs-radius-sm)  .vs-skeleton--line
  ██████ ←────────────── Price (40% width, 14px tall, --vs-radius-sm)  .vs-skeleton--line
```

### Progress Bar

```
Determinate:
┌────────────────────────────────────────────┐
│████████████████████░░░░░░░░░░░░░░░░░░░░░░░│  ← 4px (default) or 8px (prominent)
└────────────────────────────────────────────┘
 ↑                  ↑                       ↑
 0%               valuenow                100%

 Track (--vs-color-surface-container)   .vs-progress
 Fill  (--vs-color-primary, animates width)   .vs-progress__fill
 Both  --vs-radius-full

Indeterminate:
┌────────────────────────────────────────────┐
│        ████████████████░░░░░░░░░░░░░░░░░░░│  ← Animated 40%-wide block sliding L→R
└────────────────────────────────────────────┘
```

## 3. Dimensions & tokens

### Sizing logic across the family (no generic "small" variant)

Feedback components scale across desktop and mobile but do not have a generic "small" variant — each component has its own size logic:

| Component | Sizing logic |
|---|---|
| **Spinner** | Choose by surrounding chrome: `sm` (16) inside buttons, `md` (24) for inline section loading, `lg` (40) for full-panel, `xl` (56) only for full-screen route blocking. Don't pick by viewport — pick by what the spinner sits next to. |
| **Toast** | Width adapts to viewport: max 480px desktop, full-width minus 32px gutter on mobile. Toasts don't ship in two sizes. |
| **Skeleton** | Mirrors the dimensions of the content it replaces — there is no separate small variant. |
| **Progress bar** | Default 4px track for inline progress; Prominent 8px track for full-page or critical operations (file upload). The 8px track is always desktop-friendly; the 4px track works on every viewport. |

### Spinner — token map

| Property | Token | Resolves (light) | Note |
|---|---|---|---|
| Track color (background arc) | `--vs-color-outline` | `#D3D3DC` | |
| Active arc color (default) | `--vs-color-primary` | `#1C6CDC` | |
| Active arc color (on dark bg) | `--vs-color-on-surface-dark` | `#FFFFFF` | `--on-dark` modifier |
| Active arc color (on primary bg) | `--vs-color-on-primary` | `#FFFFFF` | `--on-primary` modifier |
| Animation duration | `--vs-duration-loop-spin` | 900ms | bound July 7 2026 (Vince-approved motion-token pass) — was raw `800ms`, see Superseded values; `motion-tokens.md` names this token for the spinner revolution (`progress.indeterminate`) |
| Animation easing | `--vs-ease-linear` | `linear` | |

Note: Spinner rotation uses `linear` easing — any other easing creates a "pulsing" effect that implies content is loading unevenly. Keep it constant.

### Toast — layout + token map

| Property | Token | Resolves (light) | Note |
|---|---|---|---|
| Min width | 280px /* component-locked */ | — | |
| Max width | 480px desktop /* component-locked */ | — | mobile: 100% of viewport − 32px padding |
| Padding | `--vs-space-md` vertical · `--vs-space-lg` horizontal | 12px · 16px | |
| Border radius | `--vs-radius-sm` | 8px | |
| Elevation | `--vs-elev-4` | — | toasts/snack bars sit on the modal layer — see `elevation-tokens.md` |
| Z-index | `--vs-z-toast` | 1100 | |
| Position (desktop) | bottom-left, `--vs-space-xl` from screen edges | 24px | |
| Position (mobile) | bottom, full width minus `--vs-space-lg` each side, `--vs-space-lg` from bottom | 16px | |
| Stack gap | `--vs-space-sm` between stacked toasts | 8px | |

### Skeleton — token map

| Property | Token | Resolves (light) | Note |
|---|---|---|---|
| Base color | `--vs-color-surface-container` | `#EFEFF6` | |
| Fill (static) | `--vs-color-surface-container` → `--vs-color-surface-dim` gradient stops | static fill | the background-position sweep is retired (see §5 motion note + Superseded values); the near-flat two-tone fill remains |
| Border radius (text lines) | `--vs-radius-sm` | 8px | |
| Border radius (image block) | matches component it replaces | `--vs-radius-lg` (16px) for cards | |
| Animation duration | `1200ms` /* recipe-local — VS Motion `progress.skeleton` (~1200ms); no loop token exists yet */ | — | adopted July 7 2026 with the pulse recipe (was 1500ms with the sweep — see Superseded values) |
| Animation easing | `--vs-ease-standard` | — | pulse pairing (as the loop-pulse family); was `--vs-ease-linear` with the sweep |

### Progress Bar — token map

| Property | Token | Resolves (light) | Note |
|---|---|---|---|
| Track height | 4px default · 8px prominent /* component-locked */ | — | |
| Track bg | `--vs-color-surface-container` | `#EFEFF6` | |
| Fill (default) | `--vs-color-primary` | `#1C6CDC` | |
| Fill (success) | `--vs-color-success` | `#19AA61` | |
| Fill (error) | `--vs-color-error` | `#DC1818` | |
| Track + fill radius | `--vs-radius-full` | 9999px | |

Web is light-only (Vince, July 7 2026); dark theming is an APP concern.

## 4. Variants & modifiers

### Spinner — sizes + surface variants

| Size | Class | Diameter | Stroke width | Use |
|---|---|---|---|---|
| `sm` | `vs-spinner--sm` | 16px | 2px | Inline, inside buttons |
| `md` | `vs-spinner--md` (default) | 24px | 2.5px | Default — contained area loading |
| `lg` | `vs-spinner--lg` | 40px | 3px | Full-page or large panel loading |
| `xl` | `vs-spinner--xl` | 56px | 4px | Critical full-screen blocking state |

| Surface variant | Class | What changes |
|---|---|---|
| On dark background | `vs-spinner--on-dark` | arc → `--vs-color-on-surface-dark` |
| On primary background | `vs-spinner--on-primary` | arc → `--vs-color-on-primary` (inside Cobalt buttons) |

**When to use a Spinner:** a process is running and the duration is unknown or short (< ~10 seconds) · the entire view or a contained area is loading · an action (button click, form submit) is processing. Do not use a spinner for content that can be progressively loaded — use a skeleton loader instead.

### Toast — semantic variants

Pick Default (neutral, dark surface) for undo prompts and neutral confirmations; pick a functional variant when the event carries semantic weight.

#### Default (neutral)
| Property | Token | Value |
|---|---|---|
| Background | `--vs-color-inverse-surface` | `#04092C` |
| Text | `--vs-color-inverse-on-surface` | `#FFFFFF` |
| Icon | white, informational | — |

#### Success
| Property | Token | Value |
|---|---|---|
| Background | `--vs-color-success-container` | `#E6FFED` |
| Text | `--vs-color-on-success-container` | `#008442` |
| Border (1px) | `--vs-color-success` | `#19AA61` |
| Icon | `--vs-color-success` (checkmark) | — |

#### Error
| Property | Token | Value |
|---|---|---|
| Background | `--vs-color-error-container` | `#FEECEC` |
| Text | `--vs-color-on-error-container` | `#9D0706` |
| Border (1px) | `--vs-color-error` | `#DC1818` |
| Icon | `--vs-color-error` (X or alert) | — |

#### Warning *(updated v1.2 — orange, was yellow in v1.1)*
| Property | Token | Value |
|---|---|---|
| Background | `--vs-color-warning-container` | `#FFF5F0` |
| Text | `--vs-color-warning-dark` | `#D54700` |
| Border (1px) | `--vs-color-warning` | `#FE894E` |
| Icon | `--vs-color-warning` (triangle alert) | — |

#### Info *(updated v1.2 — cobalt-400, was cobalt-500 in v1.1)*
| Property | Token | Value |
|---|---|---|
| Background | `--vs-color-info-container` | `#D6E6FD` |
| Text | `--vs-color-info-dark` | `#003B90` |
| Border (1px) | `--vs-color-info` | `#277CF4` |
| Icon | `--vs-color-info` (i) | — |

**Use a toast for:** confirmation of an action ("Tickets added to cart") · non-critical system messages ("Your session will expire soon") · undo prompts ("Order cancelled — Undo"). **Do not use a toast for:** errors that require user action (use an inline error or dialog instead) · information the user needs to read carefully · multiple simultaneous messages — queue them.

### Skeleton — block shapes

| Shape | Class | What it is |
|---|---|---|
| Image block | `vs-skeleton--image` | `aspect-ratio: 4/3`, `--vs-radius-lg` |
| Circle | `vs-skeleton--circle` | `--vs-radius-full` (avatars/icons) |
| Text line | `vs-skeleton--line` | height 14px |
| Large text line | `vs-skeleton--line-lg` | height 16px |

Recipes (dimensions mirror the content they replace):

```
Event card skeleton:
Image block:    aspect-ratio 4/3, border-radius --vs-radius-lg
Title line:     height 16px, width 80%, margin-top --vs-space-sm
Subtitle line:  height 14px, width 60%, margin-top --vs-space-xs
Price line:     height 14px, width 40%, margin-top --vs-space-xs

List item skeleton:
Avatar/icon:  40×40px circle (border-radius full)
Title line:   height 16px, width 70%
Subtitle:     height 14px, width 50%, margin-top --vs-space-xs
```

**Use a skeleton when:** content is loading and the final layout is predictable · loading state will persist for more than ~300ms (shorter: show nothing; longer: show skeleton) · preserving layout stability is important (prevents cumulative layout shift). **Do not use a skeleton for:** unknown or variable content structure — use a spinner instead · short inline actions (button loading states — use spinner).

### Progress Bar — variants

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Determinate (default) | `vs-progress` | fill width = percentage | progress can be measured |
| Prominent | `vs-progress--prominent` | 8px track | full-page or critical operations (file upload) |
| Indeterminate | `vs-progress--indeterminate` | animated 40%-wide block slides L→R | progress can't be measured but the "thing in progress" rhythm matters |
| Success | `vs-progress--success` | fill → `--vs-color-success` | completion confirmation |
| Error | `vs-progress--error` | fill → `--vs-color-error` | failed operation |

**Use a progress bar when:** progress can be measured and expressed as a percentage · a process runs long enough that step-by-step feedback helps (uploads, multi-step checkout) · the user should be able to gauge how much is left. Do not use a progress bar for indeterminate loading — use a spinner instead, unless the bar is part of a larger flow where the visual rhythm of "thing in progress" matters.

For multi-step flows (search → select seats → checkout → confirmation), use a Stepper rather than a progress bar. Steppers show discrete named stages — see `progress-indicators.md` (Part A — Stepper).

## 5. States

| Component | State | Trigger | Behavior |
|---|---|---|---|
| Spinner | spinning | mounted | 360° rotation, `--vs-duration-loop-spin` (900ms), `--vs-ease-linear`, infinite |
| Spinner | reduced motion | `prefers-reduced-motion` | spin replaced by opacity pulse (1 → 0.3, 1200ms alternate) |
| Toast | entering | mount → `--visible` | translateY(8px→0) + fade via `--vs-transition-enter` |
| Toast | dismissed | `--dismissed` | translateY(4px) + fade via `--vs-transition-exit` |
| Toast | dismiss hover | `:hover` on `__dismiss` | opacity 0.7 → 1 (`--vs-transition-overlay`) |
| Toast | timer paused | hover or keyboard focus on toast | auto-dismiss timer pauses |
| Skeleton | pulsing | mounted | opacity pulse 1 ↔ 0.45, 1200ms, `--vs-ease-standard`, infinite (`vs-shimmer` — pulse-not-gradient, adopted July 7 2026) |
| Skeleton | reduced motion | `prefers-reduced-motion` | static `--vs-color-surface-container`, no pulse |
| Skeleton | content arrives | swap | skeleton fades out and real content fades in **simultaneously, not sequentially** — `opacity` at `--vs-duration-fast` (150ms) |
| Progress | fill update | `aria-valuenow` change | width transition `--vs-duration-base` / `--vs-ease-standard` |
| Progress | indeterminate | `--indeterminate` | 40% block slides, 1500ms infinite; reduced motion → full-width static pulsing fill |

### Toast — auto-dismiss timing

| Type | Auto-dismiss | Notes |
|---|---|---|
| Default / info | 4000ms | Standard non-urgent message |
| Success | 3000ms | Confirmation — user already knows what happened |
| Warning | 6000ms | Warrants slightly more reading time |
| Error (non-blocking) | No auto-dismiss | User should acknowledge errors |
| With action | No auto-dismiss | Never auto-dismiss when action is available |

> **Skeleton motion note (RESOLVED — July 7 2026, Vince approval).** The skeleton now animates as an **opacity pulse** (1 ↔ 0.45, ~1200ms) per the VS Motion `progress.skeleton` recipe (`motion-tokens.md` recipe map: "opacity pulse 1↔0.45, ~1200ms — NOT a gradient sweep"; brand rule: gradients are accents, never fills-in-motion). The former background-position sweep is retired — see Superseded values. The keyframe name `vs-shimmer` is retained as the skeleton's loading-animation name.

## 6. Rules — do / don't

- **Button loading state composes, never restyles.** When a button triggers an async action, replace the label with an `sm` spinner and lock interaction. **This is the Button component's own state — do not restyle it here.** The `.vs-btn--loading` rule (locks `pointer-events`, preserves width via `--vs-btn-min-width` to prevent layout shift) is defined in `components-buttons.md`; messaging only supplies the spinner that composes inside it. Always preserve the button's visual footprint during loading to prevent layout shift — the spinner replaces the label; the button does not resize.
- **Full-page loading:** center the `lg` or `xl` spinner vertically and horizontally within the viewport. Place an `aria-live="polite"` region with a visually hidden text label ("Loading…") so screen readers announce the state.
- Don't keep a spinner running past ~10 seconds — show a retry affordance instead (see empty/no-data table below).
- One toast at a time — queue multiples; stack with `--vs-space-sm` gap only while transitioning.
- **When NOT to use:** message needs acknowledgement in context → Inline Alert (Part A above) · discrete named stages → Stepper (`progress-indicators.md`) · persuasion/social proof → Urgency Banner (Part C below).
- Platform boundary: this spec is web-only; the app equivalents are `components-snackbar.md`, `components-loading.md`, and `components-progress-bar.md` (app package).

### Empty / no-data states

| Scenario | Treatment |
|---|---|
| Search returned 0 results | Render an empty state — illustration + headline + suggested action. Don't show a spinner indefinitely. |
| Loading expected but timed out | Show a retry affordance (Toast with action: "Couldn't load — Retry"). Don't keep the spinner running past ~10 seconds. |
| User has no items yet (e.g., empty wishlist) | Empty state with illustration + value-prop copy + CTA to populate. |
| Loaded but data is null/undefined unexpectedly | Render a generic error toast with retry; don't render a partially-empty card or list with skeleton stuck on. |

Empty states are not covered in this spec — they live in the surface that owns the data (e.g., search results page, wishlist page). Feedback components (spinner, skeleton, progress) are *transitional* states only.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Toast message | one-line event confirmation | authored per event | keep to one line within max-width 480px | required — no message, no toast |
| Toast action label | short verb ("Undo", "Retry", "View Cart") | authored; presence disables auto-dismiss | single short label, `white-space` behavior per CSS | omit element |
| Spinner SR label | "Loading" / "Loading tickets" / "Submitting…" | `aria-label` / visually hidden text | — | never empty — a spinner without a label is invisible to screen readers |
| Progress value | percentage 0–100 | `aria-valuenow` + inline fill width | — | indeterminate: omit `aria-valuenow` (its absence is what announces "indeterminate") |
| Skeleton geometry | widths/heights mirroring the replaced content | §4 recipes | mirrors content — never freestyle shapes | replaced by real content on load (§5 swap rule) |

The spinner arc, skeleton shimmer colors, and progress track are **never** data-driven. No performer imagery renders in this part (skeletons only mirror where imagery will land; the real image resolves through `shared/performer-images.md` in the consuming component).

## 8. Copy & voice

Toast messages and SR labels follow the Part A §8 voice rules (lead with the event, plain language; past tense for completed events — "Tickets added to cart", "Order cancelled"; present tense for ongoing state — "Loading…", "Saving"). Generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know) — a success toast may be lightly celebratory ("See you at the show!"), never shouty. Spinner, Skeleton, and Progress render no visible text of their own (SR labels only). *(Toast action-label case is not locked in the source — shipped demo shows "View Cart", spec examples show "Undo"/"Retry" — logged as a finding.)*

## 9. Reference markup & CSS

### Reference CSS — Spinner

```css
.vs-spinner {
  --spinner-size: 24px;
  --spinner-stroke: 2.5px;
  width: var(--spinner-size);
  height: var(--spinner-size);
  display: inline-block;
  vertical-align: middle;
  position: relative;
  animation: vs-spin var(--vs-duration-loop-spin) var(--vs-ease-linear) infinite;
}

.vs-spinner svg {
  width: 100%;
  height: 100%;
}

.vs-spinner__track {
  stroke: var(--vs-color-outline);
  stroke-width: var(--spinner-stroke);
  fill: none;
}

.vs-spinner__arc {
  stroke: var(--vs-color-primary);
  stroke-width: var(--spinner-stroke);
  stroke-linecap: round;
  fill: none;
  /* Visible arc length: ~25% of circumference (90° arc) — requires pathLength="1" as an SVG
     ATTRIBUTE on the arc <circle> (see markup below; pathLength is not a CSS property — the
     former CSS declaration was inert, see Superseded values) */
  stroke-dasharray: 0.25 1;
  stroke-dashoffset: 0;
}

/* Sizes */
.vs-spinner--sm { --spinner-size: 16px; --spinner-stroke: 2px; }
.vs-spinner--md { --spinner-size: 24px; --spinner-stroke: 2.5px; }
.vs-spinner--lg { --spinner-size: 40px; --spinner-stroke: 3px; }
.vs-spinner--xl { --spinner-size: 56px; --spinner-stroke: 4px; }

/* Surface variants */
.vs-spinner--on-dark .vs-spinner__arc { stroke: var(--vs-color-on-surface-dark); }
.vs-spinner--on-primary .vs-spinner__arc { stroke: var(--vs-color-on-primary); }

@keyframes vs-spin {
  from { transform: rotate(0deg); }
  to   { transform: rotate(360deg); }
}

/* Reduced motion — fade pulse instead of spin (1200ms/ease-in-out component-locked in source).
   Keyframes namespaced per component July 7 2026 (was the shared name `vs-pulse` — collided with
   the Progress reduced-motion pulse; see Superseded values). */
@media (prefers-reduced-motion: reduce) {
  .vs-spinner {
    animation: vs-spinner-pulse 1200ms ease-in-out infinite alternate; /* component-locked in source */
  }
  @keyframes vs-spinner-pulse {
    from { opacity: 1; }
    to   { opacity: 0.3; }
  }
}
```

### Reference markup — Spinner

```html
<!-- Default md spinner with screen reader label. pathLength="1" on the arc normalizes the
     circumference so stroke-dasharray 0.25 1 renders the 90° arc. -->
<span class="vs-spinner" role="status" aria-label="Loading">
  <svg viewBox="0 0 24 24" aria-hidden="true">
    <circle class="vs-spinner__track" cx="12" cy="12" r="10"></circle>
    <circle class="vs-spinner__arc"   cx="12" cy="12" r="10" pathLength="1"></circle>
  </svg>
</span>

<!-- Small spinner inside a button — see components-buttons.md for the button + loading state -->
<button class="vs-btn vs-btn--primary vs-btn--loading" aria-busy="true">
  <span class="vs-spinner vs-spinner--sm vs-spinner--on-primary" aria-hidden="true">
    <svg viewBox="0 0 24 24"><circle class="vs-spinner__track" cx="12" cy="12" r="10"></circle><circle class="vs-spinner__arc" cx="12" cy="12" r="10" pathLength="1"></circle></svg>
  </span>
  <span class="vs-sr-only">Submitting…</span>
</button>

<!-- Large spinner for full-panel loading -->
<div class="vs-loading-region" aria-busy="true" aria-live="polite">
  <span class="vs-spinner vs-spinner--lg" role="status" aria-label="Loading tickets"></span>
</div>
```

### Reference CSS — Toast

```css
.vs-toast {
  display: flex;
  align-items: flex-start;
  gap: var(--vs-space-sm);
  min-width: 280px;
  max-width: 480px;
  padding: var(--vs-space-md) var(--vs-space-lg);
  border-radius: var(--vs-radius-sm);
  background: var(--vs-color-inverse-surface);
  color: var(--vs-color-inverse-on-surface);
  box-shadow: var(--vs-elev-4);
  font-size: var(--t-minor-size);
  line-height: var(--t-minor-lh);
  position: fixed;
  left: var(--vs-space-xl);
  bottom: var(--vs-space-xl);
  z-index: var(--vs-z-toast);

  /* Enter state — translates into view */
  transform: translateY(8px);
  opacity: 0;
}

.vs-toast--visible {
  transform: translateY(0);
  opacity: 1;
  transition: var(--vs-transition-enter);
}

.vs-toast--dismissed {
  transform: translateY(4px);
  opacity: 0;
  transition: var(--vs-transition-exit);
}

.vs-toast__icon {
  flex-shrink: 0;
  width: 20px;
  height: 20px;
}

.vs-toast__body {
  flex: 1;
  min-width: 0;
}

.vs-toast__action {
  display: inline-block;
  margin-top: var(--vs-space-xs);
  font-weight: var(--t-minor-w-med);
  text-decoration: underline;
  color: var(--vs-color-inverse-primary);  /* default neutral toast */
  cursor: pointer;
  background: none;
  border: none;
  padding: 0;
}

.vs-toast__dismiss {
  flex-shrink: 0;
  width: 24px;
  height: 24px;
  border: none;
  background: none;
  color: inherit;
  cursor: pointer;
  opacity: 0.7;
  transition: var(--vs-transition-overlay);
}
.vs-toast__dismiss:hover { opacity: 1; }

/* Functional variants */
.vs-toast--success { background: var(--vs-color-success-container); color: var(--vs-color-on-success-container); border: 1px solid var(--vs-color-success); }
.vs-toast--error   { background: var(--vs-color-error-container);   color: var(--vs-color-on-error-container);   border: 1px solid var(--vs-color-error); }
.vs-toast--warning { background: var(--vs-color-warning-container); color: var(--vs-color-warning-dark);          border: 1px solid var(--vs-color-warning); }
.vs-toast--info    { background: var(--vs-color-info-container);    color: var(--vs-color-info-dark);             border: 1px solid var(--vs-color-info); }

/* §4 icon-to-variant color bindings (default neutral toast icon inherits white).
   Promoted from the §4 variant tables into CSS July 7 2026 — values unchanged. */
.vs-toast--success .vs-toast__icon { color: var(--vs-color-success); }
.vs-toast--error   .vs-toast__icon { color: var(--vs-color-error); }
.vs-toast--warning .vs-toast__icon { color: var(--vs-color-warning); }
.vs-toast--info    .vs-toast__icon { color: var(--vs-color-info); }

/* On functional variants, action link uses on-container color, not inverse-primary */
.vs-toast--success .vs-toast__action,
.vs-toast--error   .vs-toast__action,
.vs-toast--warning .vs-toast__action,
.vs-toast--info    .vs-toast__action { color: inherit; }

/* Mobile — full width minus gutter */
@media (max-width: 599px) {
  .vs-toast {
    left: var(--vs-space-lg);
    right: var(--vs-space-lg);
    bottom: var(--vs-space-lg);
    max-width: none;
  }
}

@media (prefers-reduced-motion: reduce) {
  .vs-toast,
  .vs-toast--visible,
  .vs-toast--dismissed {
    transform: none;
    transition: opacity var(--vs-duration-fast) var(--vs-ease-standard);
  }
}
```

The optional action in a toast uses `--vs-color-inverse-primary` for the default dark-surface toast, and the appropriate `on-container` color (inherited from the toast text) for functional variants. Text is `--t-minor-w-med` (Medium 500), underlined.

### Reference markup — Toast

```html
<!-- Success toast (auto-dismiss) -->
<div class="vs-toast vs-toast--success vs-toast--visible" role="status" aria-live="polite">
  <svg class="vs-toast__icon" aria-hidden="true"><!-- checkmark --></svg>
  <div class="vs-toast__body">Tickets added to cart</div>
  <button class="vs-toast__dismiss" aria-label="Dismiss notification">✕</button>
</div>

<!-- Error toast (no auto-dismiss) -->
<div class="vs-toast vs-toast--error vs-toast--visible" role="alert" aria-live="assertive">
  <svg class="vs-toast__icon" aria-hidden="true"><!-- X --></svg>
  <div class="vs-toast__body">
    Couldn't complete checkout — your session expired.
    <button class="vs-toast__action">Retry</button>
  </div>
  <button class="vs-toast__dismiss" aria-label="Dismiss notification">✕</button>
</div>

<!-- Default neutral toast with undo action -->
<div class="vs-toast vs-toast--visible" role="status" aria-live="polite">
  <svg class="vs-toast__icon" aria-hidden="true"><!-- info --></svg>
  <div class="vs-toast__body">
    Order cancelled
    <button class="vs-toast__action">Undo</button>
  </div>
  <button class="vs-toast__dismiss" aria-label="Dismiss notification">✕</button>
</div>
```

### Reference CSS — Skeleton

```css
.vs-skeleton {
  display: block;
  /* Static fill — the spec's gradient stops kept as a near-flat two-tone texture;
     the sweep animation is retired (pulse-not-gradient, July 7 2026). */
  background: linear-gradient(
    90deg,
    var(--vs-color-surface-container) 25%,
    var(--vs-color-surface-dim) 50%,
    var(--vs-color-surface-container) 75%
  );
  background-size: 200% 100%;
  /* recipe-local loop cadence ~1200ms (motion-tokens.md recipe map) — no loop token exists yet */
  animation: vs-shimmer 1200ms var(--vs-ease-standard) infinite;
  border-radius: var(--vs-radius-sm);
}

.vs-skeleton--image  { aspect-ratio: 4 / 3; border-radius: var(--vs-radius-lg); }
.vs-skeleton--circle { border-radius: var(--vs-radius-full); }
.vs-skeleton--line   { height: 14px; }
.vs-skeleton--line-lg{ height: 16px; }

@keyframes vs-shimmer {
  /* opacity pulse 1 ↔ 0.45 — VS Motion progress.skeleton, NOT a gradient sweep */
  0%, 100% { opacity: 1; }
  50%      { opacity: 0.45; }
}

/* Reduced motion — static, no pulse */
@media (prefers-reduced-motion: reduce) {
  .vs-skeleton {
    animation: none;
    background: var(--vs-color-surface-container);
  }
}
```

### Reference markup — Skeleton

```html
<!-- Event card skeleton -->
<article class="vs-card-skeleton" aria-busy="true" aria-label="Loading event">
  <span class="vs-skeleton vs-skeleton--image"></span>
  <span class="vs-skeleton vs-skeleton--line-lg" style="width: 80%; margin-top: 8px;"></span>
  <span class="vs-skeleton vs-skeleton--line"    style="width: 60%; margin-top: 4px;"></span>
  <span class="vs-skeleton vs-skeleton--line"    style="width: 40%; margin-top: 4px;"></span>
  <span class="vs-sr-only">Loading event details…</span>
</article>

<!-- List item skeleton -->
<li class="vs-list-skeleton" aria-busy="true" aria-label="Loading">
  <span class="vs-skeleton vs-skeleton--circle" style="width: 40px; height: 40px;"></span>
  <span class="vs-skeleton vs-skeleton--line-lg" style="width: 70%;"></span>
  <span class="vs-skeleton vs-skeleton--line"    style="width: 50%; margin-top: 4px;"></span>
</li>
```

### Reference CSS — Progress Bar

```css
.vs-progress {
  --progress-track-h: 4px;
  width: 100%;
  height: var(--progress-track-h);
  background: var(--vs-color-surface-container);
  border-radius: var(--vs-radius-full);
  overflow: hidden;
  position: relative;
}

.vs-progress--prominent { --progress-track-h: 8px; }

.vs-progress__fill {
  height: 100%;
  background: var(--vs-color-primary);
  border-radius: var(--vs-radius-full);
  transition: width var(--vs-duration-base) var(--vs-ease-standard);
}

/* Variants */
.vs-progress--success .vs-progress__fill { background: var(--vs-color-success); }
.vs-progress--error   .vs-progress__fill { background: var(--vs-color-error); }

/* Indeterminate — sliding block */
.vs-progress--indeterminate .vs-progress__fill {
  width: 40%;
  animation: vs-progress-slide 1500ms var(--vs-ease-standard) infinite;
}

@keyframes vs-progress-slide {
  from { transform: translateX(-100%); }
  to   { transform: translateX(350%); }
}

/* Reduced motion — indeterminate becomes static pulsing fill (1200ms/ease-in-out component-locked
   in source). Keyframes namespaced per component July 7 2026 (was the shared name `vs-pulse`). */
@media (prefers-reduced-motion: reduce) {
  .vs-progress--indeterminate .vs-progress__fill {
    animation: vs-progress-pulse 1200ms ease-in-out infinite alternate; /* component-locked in source */
    width: 100%;
    transform: none;
  }
  @keyframes vs-progress-pulse {
    from { opacity: 1; }
    to   { opacity: 0.4; }
  }
}
```

> **Integration note (RESOLVED — July 7 2026).** The source declared `@keyframes vs-pulse` in both the Spinner and Progress reduced-motion blocks with different end opacities (0.3 vs 0.4) — the later declaration won in a single stylesheet. The keyframes are now namespaced per component (`vs-spinner-pulse` 1→0.3 · `vs-progress-pulse` 1→0.4) in this spec and the contact sheet; the shared name is in Superseded values.

### Reference markup — Progress Bar

```html
<!-- Determinate progress -->
<div
  class="vs-progress"
  role="progressbar"
  aria-valuenow="60"
  aria-valuemin="0"
  aria-valuemax="100"
  aria-label="Upload progress"
>
  <div class="vs-progress__fill" style="width: 60%;"></div>
</div>

<!-- Prominent track for full-page upload -->
<div class="vs-progress vs-progress--prominent" role="progressbar" aria-valuenow="35" aria-valuemin="0" aria-valuemax="100" aria-label="Saving order">
  <div class="vs-progress__fill" style="width: 35%;"></div>
</div>

<!-- Indeterminate -->
<div class="vs-progress vs-progress--indeterminate" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-label="Loading">
  <div class="vs-progress__fill"></div>
</div>

<!-- Success completion variant -->
<div class="vs-progress vs-progress--success" role="progressbar" aria-valuenow="100" aria-valuemin="0" aria-valuemax="100" aria-label="Upload complete">
  <div class="vs-progress__fill" style="width: 100%;"></div>
</div>
```

## 10. Accessibility

### Spinner
- Spinner itself carries `role="status"` and `aria-label="Loading"`.
- For button loading states, add `aria-busy="true"` to the button.
- For section loading, add `aria-busy="true"` to the container element.
- When loading completes, update `aria-busy="false"` and announce result via `aria-live`.
- Reduced motion: replace spin with opacity pulse (§9).

### Toast
- `role="status"` for informational/success toasts (polite announcement).
- `role="alert"` for error/warning toasts (immediate announcement).
- `aria-live="polite"` (or `"assertive"` for errors) on the toast container region.
- Dismiss button has `aria-label="Dismiss notification"`.
- Toasts must be reachable by keyboard (Tab to dismiss button, Enter/Space to activate).
- Never auto-dismiss error toasts — the user must acknowledge.
- Pause auto-dismiss timer when user is hovering or has keyboard focus on the toast.

### Skeleton
- Skeleton containers get `aria-busy="true"` while loading.
- Add a visually hidden text inside the skeleton container: "Loading [content name]…"
- When content arrives, update `aria-busy="false"` and remove the hidden text.
- Do not use `aria-hidden="true"` on the skeleton — screen readers need to know loading is occurring.

### Progress Bar
- `role="progressbar"` on the container element.
- `aria-valuenow`, `aria-valuemin="0"`, `aria-valuemax="100"` for determinate.
- For indeterminate: omit `aria-valuenow` (its absence is what announces "indeterminate").
- `aria-label` describing what is progressing: `aria-label="Ticket search progress"`.
- Do not rely on color alone to communicate completion — pair with a percentage label or step text.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (toast message/action, SR labels, progress values, skeleton geometry mirroring your content), and variant selection from §4.
> **You may NOT change:** class names, DOM structure, token bindings, animation recipes, timing values, states, dimensions, or copy-case rules — unless the task input directly specifies the change.
> **Icons:** registry SVGs from `assets/icons/` only, inlined complete and unmodified (harness byte-matched) — never hand-authored, truncated, or recolored glyphs.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART C — URGENCY BANNERS

## 1. Purpose & where used

A small, single-line banner that surfaces a numeric social-proof signal next to a product (event, listing, ticket group). Three variants map to three signal types. The visual language is intentionally restrained — these run alongside pricing and listings, where shouty treatments harm trust.

### When to use

Render an urgency banner when:
- The page is a **listing detail** (event page, ticket group, performer page) and there is a meaningful, recent, real number to report.
- Showing the number would help a hesitant shopper feel social validation or scarcity.
- The signal can be refreshed during the session (live viewer count) **or** is recent enough to be honest (sales in the last hour).

Do **not** use an urgency banner when:
- The number is < 2 — a single-data-point urgency banner reads as fabricated.
- The signal is older than 24 hours.
- The number is being repurposed across pages (e.g. site-wide "fans shopping") — that's a brand banner, not urgency.
- The page is a checkout, account, or system surface — never push urgency at users mid-task.

> **Compliance:** the [x] number is page-bound and must reflect a true count for that listing. Never hardcode a placeholder, decorative, or randomized number. If the data is unavailable, hide the banner — do not show a fallback.

## 2. Anatomy

```
┌──────────────────────────────────────────────────────────────────┐
│                  [icon]  [x] fans recently purchased             │  ← icon + text centered horizontally
└──────────────────────────────────────────────────────────────────┘
                         ↑ centered as one inline group
                           (display: flex; justify-content: center)
   root .vs-urgency · icon .vs-urgency__icon · number .vs-urgency__count

Variant phrasing (locked — do not paraphrase):
  Price Drop:           "Prices dropped [x]% in the last 24 hours"
  Recently Purchased:   "[x] fans recently purchased"
  Live (Viewing):       "[x] fans viewing this event"
```

**Centering rule (May 2026):** the icon + count + message render as a single centered inline group within the banner — they do NOT flow to the left edge. The banner itself fills its parent container width; the content (icon + text) sits centered horizontally. This matches the persuasion read: the banner is a unified statement, not a left-anchored label.

| Part | Required |
|---|---|
| Icon | Required — variant-locked (no swapping) |
| Number `[x]` | Required — page-data driven |
| Message text | Required — variant-locked phrasing |
| Trailing action | **Not allowed** — these are not interactive |
| Dismiss `✕` | **Not allowed** — these are not user-acknowledged |

## 3. Dimensions & tokens

### Reuse note (HARD RULE)
- Type: `--t-minor` for the message line. No hardcoded sizes/weights.
- Color: token-only. The variant tints below come from existing semantic / brand-container tokens.
- Icons: pulled from `assets/icons/` — `iconTrendingDown.svg`, `iconFlame.svg`, `iconEye.svg`. Do not introduce new icons or recolor existing ones. *(The pre-merge note listed `iconCheck.svg` — superseded; see the tail section.)*
- Radius: `--vs-radius-sm` (8px), matching alerts. Do **not** invent a new radius for these.

### Sizing & layout

| Property | Value |
|---|---|
| Height | Single line (`--t-minor-lh` line-height + vertical padding) |
| Padding (vertical) | `--vs-space-sm` (8px) |
| Padding (horizontal) | `--vs-space-lg` (16px) |
| Border radius | `--vs-radius-sm` (8px) |
| Icon size | 16×16px |
| Icon-to-text gap | `--vs-space-sm` (8px) |
| Width | Fills the parent (typically the price-area or right rail of an event page); no min/max |
| Text wrapping | None — message is short enough to fit; if it wraps, the page is too narrow for this component (use the inline ticker variant instead — future scope) |

### Type map

| Element | Type token | Treatment |
|---|---|---|
| Number `[x]` | `--t-minor-size` (14px), `--t-w-medium` (500) | Bold-ish to draw the eye to the count |
| Message text | `--t-minor-size` (14px), `--t-minor-w` (400 Regular) | Calm; reads as a second-person observation |

The number and message share a line and a baseline — only the weight differs. No color split between number and message.

## 4. Variants & modifiers

| Variant | Icon | Message family | Tint family | Use when |
|---|---|---|---|---|
| **Price Drop** | `iconTrendingDown.svg` | "Prices dropped [x]% in the last 24 hours" | Success container (green) | Listing's lowest current ask is materially below 24h trailing average |
| **Recently Purchased** | `iconFlame.svg` | "[x] fans recently purchased" | Brand-secondary container (magenta tint) | Confirmed transactions for this listing in trailing window |
| **Live — Viewing** | `iconEye.svg` | "[x] fans viewing this event" | Info container (blue) | Real-time concurrent viewers right now |

> **Color logic note (locked April 2026, per Vince):** green is reserved for **system success / positive outcome** semantics. Urgency must respect that — so the green-tinted urgency banner cannot be a sales/purchase counter (that's just normal market activity, not a "good outcome for the user"). It is repurposed for **price drops**, which genuinely signal good news for the user (something was favorable). The magenta variant carries the purchase-momentum signal instead, where its brand-warmth color cleanly distinguishes "lots of activity" from "system success".

> The three variants are **not interchangeable**. Each maps to a distinct underlying data source. Picking the wrong variant ("flame" when the data is "currently viewing") misrepresents what the number means.

> **Icon registry note:** the filled `iconEye` is the documented high-emphasis "live" glyph (`icons.md`) — this banner is its sanctioned use-case. No new filled assets may be introduced here without a user check-in.

### Variant — Price Drop

```
Background: --vs-color-success-container       (#E6FFED)
Text:       --vs-color-on-success-container    (#008442)
Icon:       iconTrendingDown.svg, color --vs-color-on-success-container
Message:    "Prices dropped [x]% in the last 24 hours"
Data:       (current_lowest_ask − 24h_trailing_average) / 24h_trailing_average · 100, abs
Render rule: only render when drop ≥ 5% (anything smaller feels manufactured)
```

### Variant — Recently Purchased

```
Background: --vs-color-secondary-container     (#FBE5F3)
Text:       --vs-color-on-secondary-container  (#8F1564)
Icon:       iconFlame.svg, color --vs-color-on-secondary-container
Message:    "[x] fans recently purchased"
Data:       confirmed transactions for this listing in trailing window (default 24h)
```

> **Token note (May 2026 — reverted to original spec):** text uses `--vs-color-on-secondary-container`, rendering as `#8F1564` per the original Urgency spec. Note that `--vs-color-on-secondary-container` is currently bound to magenta-600 (`#440C36`) in `color-tokens.md`; the `#8F1564` annotation here reflects the design intent (magenta-500) of the original spec. If a future build wires the token map literally, either (a) update `--vs-color-on-secondary-container` in color-tokens.md to map to `--vs-magenta-500`, or (b) introduce an alias token for this specific use. Decision flagged for follow-up.

### Variant — Live (Viewing)

```
Background: --vs-color-info-container          (#D6E6FD)
Text:       --vs-color-on-info-container       (#003B90)
Icon:       iconEye.svg, color --vs-color-on-info-container
Message:    "[x] fans viewing this event"
Data:       concurrent active viewers on this event page right now
```

## 5. States

Static, non-interactive component — no hover/press/focus states, never focusable. Two behaviors only:

| State | Trigger | Behavior |
|---|---|---|
| Icon — static, always | any variant mounted | **no animation on any urgency-banner icon.** The `--live` eye glyph renders static (Vince, July 7 2026 — no pulsing eye on urgency banners, both platforms; the former breathe + its reduced-motion block → Superseded values) |
| Data refresh | per cadence below | `live`: refreshes every 15s while the user is on the page (debounced; never animates on every tick) · `recently-purchased`: refreshes on view; does not poll · `price-drop`: server-rendered with the page; does not refresh client-side |

## 6. Rules — do / don't

### Placement guidance

| Surface | Recommended variant | Notes |
|---|---|---|
| Event detail page — pricing column | Live or Recently Purchased | Highest-intent surface; one banner only — never stack |
| Performer page — top of listings | Recently Purchased | Generic page-level signal; live not appropriate (no single event) |
| Ticket group detail | Recently Purchased or Price Drop | If price has dropped meaningfully, prefer Price Drop (it's good news for the user) |
| Search results | None | Too noisy; never use urgency in a list |
| Checkout / cart | None | Hard rule — see "When NOT to use" (§1) |

**Stacking:** at most **one** urgency banner per surface. If multiple signals are available, priority is **Price Drop > Live > Recently Purchased** — prefer the variant that most directly benefits the user (a price drop is good news; a live count is contextual; a purchase count is social proof).

### Mobile vs desktop placement

Same banner, different placement by viewport — pick by where the user's eye naturally lands.

| Breakpoint | Placement | Notes |
|---|---|---|
| **Desktop (≥ 1024px)** | Right rail of the event detail page, directly above the pricing column / Buy Tickets CTA. Inside the right rail's container width — not full-bleed. | Sits where decision-making happens (price + CTA); reads as supporting evidence, not as page chrome. |
| **Tablet (768–1023px)** | Below the hero image, above the listings grid. Full-width within the page-content max width (`--vs-bp-xl`). | Hero is dominant on tablet; the banner reinforces decision-making before the listings. |
| **Mobile (< 768px)** | Directly above the listings, below the event title block and before the seat-map / filter row. Full-width minus `--vs-space-md` (16px) gutter on each side. *(Token/gloss mismatch carried from source — `--vs-space-md` resolves 12px; logged as a finding.)* | Mobile users scroll quickly; placing the banner above the listings catches the moment they decide to buy. **Don't** place it in a sticky header — it competes with the nav and looks coercive. |

### Don't place urgency banners in:
- The cart, checkout, or any post-add-to-cart surface — the user already decided; pressure here erodes trust.
- Search results (lists of events) — too noisy across many cards.
- Site footer, account pages, or system surfaces.

**When NOT to use this component:** system feedback → Inline Alert / Page Banner (Part A above) · transient confirmation → Toast (Part B above). Platform boundary: this spec is web-only (no app urgency-banner equivalent is specced to date).

## 7. Dynamic data slots

The `[x]` token is populated server-side or via a hydration prop. The component never fetches its own data.

```ts
type UrgencyBannerData =
  | { variant: 'price-drop';          dropPercent: number; window: '24h' | '7d' }
  | { variant: 'recently-purchased';  count: number;       window: '24h' | '7d' }
  | { variant: 'live';                count: number };
```

Render rules:
1. **`recently-purchased` / `live`** — if `count < 2`, render nothing. Cap and render `400+`, `1,000+`, `999+` in the appropriate band so values feel real (never round one-decimal counts).
2. **`price-drop`** — if `dropPercent < 5`, render nothing. Round to whole percent; never show fractional percentages. Cap display at `50%` (anything beyond that signals data quality issues — investigate before showing).
3. Always pluralize to "fans" — do not branch to "1 fan" because rule 1 already filters that out.
4. The number / percent is the **only** dynamic part of the string. Do not interpolate venue names, performer names, or other content.

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| `[x]` count / percent | integer count or whole percent | server-rendered / hydration prop, page-bound true data | band caps: `400+` / `1,000+` / `999+`; percent capped at `50%` | below threshold or data unavailable → **render nothing** (never a fallback number) |
| Everything else | icon, phrasing, tint | **variant-locked — never varies** | — | — |

## 8. Copy & voice

Variant phrasing is **locked — do not paraphrase** (§2). The intended connotation is **urgent but never alarmist** (`shared/brand-guidelines.md` Voice & Tone — In-the-Know, never pushy): the banner does the urgency work via its presence and number, not via the verb.

> **Voice note:** the Recently Purchased copy is intentionally compact — "fans recently purchased" reads as observed market behavior, not a high-pressure pitch. Avoid loaded synonyms ("snatched up", "grabbed") in production; the banner does the urgency work via its presence and number, not via the verb.

Case: message lines are sentence case, exactly as locked in §2; the only styled span is the count (`--t-w-medium` weight, no color split).

## 9. Reference markup & CSS

### Reference CSS

```css
.vs-urgency {
  display: flex;                       /* full-width container */
  align-items: center;
  justify-content: center;             /* center icon + text horizontally */
  gap: var(--vs-space-sm);
  padding: var(--vs-space-sm) var(--vs-space-lg);
  border-radius: var(--vs-radius-sm);
  width: 100%;                         /* fills the parent (price column / right rail) */
  text-align: center;                  /* center any wrapping text within the message span */
  /* type — SCSS: @include t-minor */
  font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w);
  line-height: var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls);
}

.vs-urgency__count {
  font-weight: var(--t-w-medium);  /* 500 */
}

.vs-urgency__icon {
  width: 16px;
  height: 16px;
  flex-shrink: 0;
}

/* Variant: price-drop — green/success container; communicates "good news" outcome */
.vs-urgency--price-drop {
  background: var(--vs-color-success-container);
  color: var(--vs-color-on-success-container);
}

/* Variant: recently-purchased — magenta/secondary container; brand-warm, urgency-momentum */
.vs-urgency--recently-purchased {
  background: var(--vs-color-secondary-container);
  color: var(--vs-color-on-secondary-container);  /* renders #8F1564 per original spec — see token note in §4 */
}

/* Variant: live (viewing) — info container; cool, real-time signal */
.vs-urgency--live {
  background: var(--vs-color-info-container);
  color: var(--vs-color-on-info-container);
}

/* The --live eye icon is STATIC — no pulse (Vince, July 7 2026: no pulsing eye on
   urgency banners, both platforms). The former vs-urgency-pulse keyframes + their
   reduced-motion block → Superseded values. */
```

### Reference markup

```html
<!-- Variant: price-drop -->
<div class="vs-urgency vs-urgency--price-drop" role="status" aria-live="polite">
  <svg class="vs-urgency__icon" aria-hidden="true"><!-- inline assets/icons/iconTrendingDown.svg — complete, unmodified --></svg>
  <span>Prices dropped <span class="vs-urgency__count">22%</span> in the last 24 hours</span>
</div>

<!-- Variant: recently-purchased -->
<div class="vs-urgency vs-urgency--recently-purchased" role="status" aria-live="polite">
  <svg class="vs-urgency__icon" aria-hidden="true"><!-- inline assets/icons/iconFlame.svg — complete, unmodified --></svg>
  <span><span class="vs-urgency__count">400+</span> fans recently purchased</span>
</div>

<!-- Variant: live -->
<div class="vs-urgency vs-urgency--live" role="status" aria-live="polite">
  <svg class="vs-urgency__icon" aria-hidden="true"><!-- inline assets/icons/iconEye.svg — complete, unmodified --></svg>
  <span><span class="vs-urgency__count">1,000+</span> fans viewing this event</span>
</div>
```

## 10. Accessibility

- `role="status"` + `aria-live="polite"` so screen readers announce updates without interrupting.
- Icon is `aria-hidden="true"` — meaning is carried by the text.
- The component is **not focusable** and is **not interactive**. Do not wrap it in a link or button.
- The icon is fully static on every variant — no animation, so no reduced-motion handling is needed (the pulse was removed July 7 2026; see Superseded values).
- Color contrast: every variant uses an established `*-container` / `on-*-container` pair — these are pre-validated against WCAG AA at `--t-minor` size (see `color-tokens.md` accessibility table).

## 11. Anti-drift contract

> **You may change:** the `[x]` count/percent per the §7 data contract, and variant selection from §4 (driven by the underlying data source, never by color preference).
> **You may NOT change:** the locked variant phrasing, icon-to-variant bindings, class names, DOM structure, token bindings, dimensions, render-rule thresholds, or placement rules — unless the task input directly specifies the change.
> **Icons:** registry SVGs from `assets/icons/` only, inlined complete and unmodified (harness byte-matched) — never hand-authored, truncated, or recolored glyphs.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only; the compliance rule (§1) still applies verbatim — never a fabricated number.

---

## Open questions

| # | Question | Status |
|---|---|---|
| 1 | Web warning glyph is `iconWarningTriangle.svg` while the shared status family is all-circle (`icons.md`) | Documented open question — keep the triangle until Vince closes it |
| 2 | `--vs-color-on-secondary-container` binding (magenta-600 `#440C36`) vs the Urgency design intent (magenta-500 `#8F1564`) — alias token or re-bind? | Flagged for follow-up (May 2026, Part C §4 token note) |
| 3 | Inline Alert action-link weight: CSS binds `--t-minor-w` (400) while table/SCSS-include say 500 Medium; Page Banner action row has the same gloss pattern | Carried verbatim — needs Vince's call |
| 4 | Inline Field Error text weight: binding `--t-detail-w` resolves 400 Regular; pre-merge gloss claimed 500 Medium | Carried; see Superseded values |
| 5 | Skeleton shimmer (gradient) vs motion-system pulse-not-gradient recipe | **RESOLVED July 7 2026 (Vince approval)** — opacity pulse adopted (1 ↔ 0.45, ~1200ms per `progress.skeleton`); sweep retired to Superseded values |

## Superseded values (footnote — never build from this section)

| Dropped value | Where it lived | Superseded by | Date / reason |
|---|---|---|---|
| `iconCheck.svg` listed among Part C urgency icons | pre-merge Urgency reuse note | `iconTrendingDown.svg` (variant table, Reference markup, and the shipped contact-sheet demo all use trending-down for Price Drop; `iconCheck` is used by no urgency variant) | July 6 2026 — internal contradiction resolved to the shipped sheet |
| "500 Medium" as the resolution gloss for `--t-detail-w` (Field Error text; incl. the "Detail is 12px / 500 Medium" SCSS note) | pre-merge Field Error token map | `--t-detail-w` = 400 Regular per `vs-type-tokens.css` (binding unchanged) | July 6 2026 — gloss contradicted the canonical token file; intended weight logged as Open question 4 |
| Left-border-only alert treatment (4px left border, no full 1px container border; `--t-minor-w-bold` title on `--vs-color-on-surface` ink; `--vs-space-md` icon gap; font-size-based icon; inline variant styles) | shipped contact-sheet demo (never this spec) | This spec's full container treatment: 1px variant border + 4px left accent, on-container ink structure, `--vs-space-sm` gap, `--t-minor-w-med` title, `__content`/`__action`/`__dismiss` structure *(the 4px left accent was itself retired later the same day — see the uniform-stroke row below)* | July 7 2026 — Vince confirmed the sheet's left-border-only treatment is NOT part of spec; sheet brought to spec |
| Spinner rotation duration raw `800ms` (and the sheet's 32px border-spinner build) | pre-merge Feedback spec + shipped sheet | `--vs-duration-loop-spin` (900ms) + this spec's SVG track/arc recipe with `--sm/--md/--lg/--xl` sizes | July 7 2026 — Vince-approved motion-token pass; `motion-tokens.md` names the token for the spinner revolution |
| `pathLength: 1;` as a CSS declaration on `.vs-spinner__arc` | pre-merge Spinner Reference CSS | `pathLength="1"` SVG **attribute** on the arc `<circle>` in the reference markup | July 7 2026 — pathLength is an SVG attribute, not a CSS property; the declaration was inert and the 90° arc never rendered |
| Skeleton background-position sweep (`vs-shimmer` keyframes animating `background-position`, 1500ms, `--vs-ease-linear`; the sheet's `shimmer` keyframe name + `outline-variant`/`outline` stops) | pre-merge Feedback spec + shipped sheet | Opacity pulse 1 ↔ 0.45, 1200ms, `--vs-ease-standard` (`vs-shimmer` name retained); fill = the spec-stop gradient, now static | July 7 2026 — pulse-not-gradient per VS Motion `progress.skeleton` (Vince approval); Open question 5 closed |
| Shared `@keyframes vs-pulse` name (Spinner 1→0.3 vs Progress 1→0.4 collision) | pre-merge Spinner + Progress reduced-motion blocks | `vs-spinner-pulse` / `vs-progress-pulse` (namespaced per component) | July 7 2026 — later declaration silently won when both blocks shared a stylesheet |
| `.vs-input` as the composed-field class under the Inline Field Error (§2/§6/§9) | pre-merge Alerts spec | `.vs-field` (+ `__label`/`__input-wrap`/`__input`) — the canonical Inputs classes per `inputs.md`; `.vs-input` exists nowhere in the web package | July 7 2026 — Reuse Rule: compose the real base component |
| 4px left accent bar on Inline Alert + Page Banner (§3 layout row, §4 "Accent bar" bindings + token-map column, §9 CSS `border-left-width: 4px`) | Part A §3/§4/§9 + shipped sheet demo (July 7 2026, earlier round) | Uniform `1px solid` border on all four edges in the variant's line color — nothing thicker on any edge (Promotional banner: no border) | July 7 2026 — Vince (visual pass): "still has the heavier left border… should be a uniform stroke all the way around." |
| Urgency live-pulse raw `2.4s` | pre-merge Urgency spec | `--vs-duration-loop-pulse` (2400ms) *(the pulse itself was retired later the same day — see the next row)* | July 7 2026 — `motion-tokens.md` names the token for the urgency-banner eye breathe |
| Live-variant eye pulse — `@keyframes vs-urgency-pulse` (opacity 1 → 0.55 → 1) on `.vs-urgency--live .vs-urgency__icon`, `--vs-duration-loop-pulse` (2400ms) + `--vs-ease-standard` infinite, plus its `prefers-reduced-motion` `animation: none` block | Part C §5/§9/§10 + shipped contact-sheet demo | Static eye icon — no animation on any urgency banner, **both platforms** (the app `components-banner.md` `--live` was corrected the same day) | July 7 2026 — Vince: no pulsing eye on urgency banners | (app package)
| Toast bg `--vs-color-on-surface`, `--vs-elev-3`, max-width 360px, teal action (sheet only) | shipped contact-sheet demo (never this spec) | This spec's bindings: `--vs-color-inverse-surface`, `--vs-elev-4`, 480/280 widths, `--vs-color-inverse-primary` action | July 7 2026 — sheet brought to spec (C6 principle: spec wins) |

## Changelog

| Version | Date | Change |
|---|---|---|
| Light-only ruling | July 7 2026 | Dark-mode content removed — web is light-only (Vince, July 7 2026). |
| 1.3 | July 7 2026 | Vince visual pass, round 2: **Urgency Banner eye is static — no pulsing eye on urgency banners, both platforms.** The `--live` eye keeps the filled `iconEye` glyph but never animates; `vs-urgency-pulse` keyframes + the reduced-motion block that only served them removed from §5/§9/§10 and the sheet demo (app mirror: `app/components-banner.md`). Old pulse → Superseded values. | (app package)
| 1.2 | July 7 2026 | Vince visual pass: Inline Alert + Page Banner stroke made **uniform 1px on all four edges** — the 4px left accent removed everywhere (§3 layout rows, §4 variant blocks + token-map column, §9 CSS, sheet demos); banner Info/Error variants now carry their 1px line-color border explicitly (Warning already did; Promotional stays borderless). Old accent treatment → Superseded values. |
| 1.1 | July 7 2026 | Sheet-to-spec parity pass (Vince approval: "go" on the recommendation). Sheet rebuilt to this spec: Inline Alert full container treatment restored (left-border-only confirmed NOT spec), spec markup structure + inlined registry icons, Toast to inverse-surface/elev-4/480-280/variant classes, Spinner SVG recipe + sizes, Progress surface-container track + variants, Skeleton to spec tokens; Page Banner + Inline Field Error demos added. Spec-side: `--vs-duration-loop-spin`/`--vs-duration-loop-pulse` bound (raw 800ms/2.4s retired); Skeleton motion → opacity pulse 1↔0.45 (Open question 5 closed); `vs-pulse` keyframes namespaced per component; `pathLength` moved to an SVG attribute; Field Error composes `.vs-field`; §4 icon-color bindings promoted into Reference CSS. All retired values in Superseded values. |
| Phase-2 restructure | July 6 2026 | Poured into the Phase-2 component template per PART — hierarchy/layout only, zero value changes. §7 Dynamic data slots + §8 Copy & voice derived from existing content + shipped demo; added copy-paste reference markup for Inline Alert / Field Error / Page Banner; pre-merge filename references converted to Part language; Superseded values + Open questions consolidated at tail. |
| 1.0 | May 2026 | Consolidated merge — the pre-merge Alerts v1.1, Feedback v1.1, and Urgency v1.1 specs became Parts A, B, C of this file. Per-primitive v1.2 updates noted inline (info → cobalt-400; warning → orange). |
