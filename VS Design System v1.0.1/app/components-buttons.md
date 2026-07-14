# Buttons (App)

**Platform:** APP (React Native — iOS + Android) · **Category:** Components / Actions — labelled action primitive
**Status:** SOLIDIFIED — v1.0 (May 2026) + Loading state & Checkout Bar (June 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes; one shipped-vs-stale disabled value reconciled, see Superseded values) · v1.0.1 label weight → Medium 500 (Vince, July 8 2026 — see Decisions log)
**Demo:** `vs-app-contact-sheet.html` → **Buttons & FABs** tab → **Buttons** section (variants × sizes × states, Sticky Button, Checkout Bar) · Loading state demo: **Feedback** tab → **Loading** section
**Composes:** Spinner (`components-loading.md`) in the loading state · registry icons (`shared/icons.md`) · **Composed by:** Sticky Button / Checkout Bar (this file), `screen-checkout.md`, Feedback Block CTA (`components-feedback-block.md`), Marketing Cards CTA (`components-marketing-cards.md`), Dialog (`components-dialog.md`), screens throughout
**Web counterpart:** `web/components-buttons.md` (web package) — most behavior is shared; this spec documents app-specific deltas: tap states (no hover), Sticky Button composition, Payment Button brand wrappers, and React-Native-flavored CSS notes.

> The labelled tap-action primitive — three variants (Contained · Outline · Text) × three sizes (Large 48 · Medium 40 · Small 32). It is NOT the icon-only circular control — that is the Icon Button (`components-icon-button.md`); pick that when there is no text label.

---

## 1. Purpose & where used

The Button carries every labelled action in the app: screen CTAs ("Find Tickets"), checkout confirmation ("Place Order"), dialog/sheet actions, Feedback Block CTAs, and Marketing Card CTAs. All themes (`light` / `dark`) resolve via tokens — same markup, different visual. For chip-vs-button-vs-tag routing, use the component-selection guide in `00-INDEX.md` §1.5.

## 2. Anatomy

```
┌─────────────────────────────────┐
│  [leading]  Label  [trailing]   │   ← icon + label + icon (default order)
└─────────────────────────────────┘
```

- **Leading icon** — optional; ticket-style glyph at the start of CTA labels (e.g. "Find Tickets").
- **Label** — Title Case. Always. No ALL-CAPS treatment, no sentence-case.
- **Trailing icon** — optional; usually an arrow `→` for forward-progress actions.

Reuse icons from `shared/icons.md` (`iconTicket`, arrow chevrons). Icon size: 16px at Large/Medium, 14px at Small. Icon color always inherits from label (`currentColor`).

| Part | Class | Notes |
|---|---|---|
| Root | `.vs-btn` | Base owns shared behavior only (layout, radius, type family, `text-decoration: none`, `white-space: nowrap` — single-line labels, press motion). **A size modifier is required** — see §4. |
| Label | text node, or `.vs-btn__label` | Wrap in `.vs-btn__label` whenever the button can enter the loading state (§5) — the wrapper is what locks the width. |
| Icon | `.vs-btn__icon` | 16×16 (14×14 at Small), `flex: none`, `currentColor`. |

## 3. Dimensions & tokens

### Size dimensions

Snap to the 8px grid. Heights, paddings, and gap all from `tokens/spacing-tokens.md`.

| Size | Height | Horizontal padding | Icon ↔ label gap | Type |
|---|---|---|---|---|
| **Large** | 48 | `--vs-space-xl` (24) | `--vs-space-sm` (8) | `--t-body-size` (16) · `--t-body-w-med` (500) · `--t-body-ls-med` |
| **Medium** | 40 | `--vs-space-lg` (16) | `--vs-space-sm` (8) | `--t-minor-size` (14) · `--t-minor-w-med` (500) · `--t-minor-ls-med` |
| **Small** | 32 | `--vs-space-md` (12) | `--vs-space-xs` (4) | `--t-detail-size` (12) · `--t-detail-w-med` (500) · `--t-detail-ls-med` |

Label weight is **Medium (500)** at every size — the `--t-{role}-w-med` weight variant with its paired `--t-{role}-ls-med` tracking (Vince, July 8 2026; see Decisions log). The prior Bold value is retired in **Superseded values**.

All sizes use `border-radius: var(--vs-radius-xs)` (4px) per non-negotiable button-radius rule.

### Token bindings

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Radius | `--vs-radius-xs` | 4px · 4px | non-negotiable button radius |
| Contained fill | `--vs-color-primary` | Cobalt `#1C6CDC` · `#277CF4` | theme-resolved (Approach A) |
| Contained label | `--vs-color-on-primary` | theme-resolved | icons inherit via `currentColor` |
| Contained pressed fill | `--vs-color-primary-dark` | Cobalt 500 · theme-resolved | |
| Outline border | `inset 0 0 0 1.5px var(--vs-color-primary)` | — | 1.5px stroke via inset box-shadow /* component-locked */ |
| Outline/Text pressed fill | `--vs-color-primary-container` | subtle Cobalt tint · theme-resolved | |
| Disabled fill | `--vs-color-disabled-container` | theme-resolved | all variants (see §5) |
| Disabled label | `--vs-color-disabled-content` | theme-resolved | |
| Button heights | 48 / 40 / 32 /* component-locked */ | — | 8px grid |
| Icon size | 16px (14px Small) /* component-locked */ | — | |
| Press/release motion | `--vs-duration-fast` + `--vs-ease-standard` | — | transform, background-color, box-shadow |
| Loading cross-fade | `--vs-duration-fast`/`--vs-ease-exit` (label out) · `--vs-duration-base`/`--vs-ease-entrance` (spinner in) | — | see §5 Loading |
| Sticky/Checkout elevation | `--vs-elev-3` | — | floats above scroll |
| In-button spinner size | `--spinner-size` / `--spinner-stroke` (scoped vars owned by `components-loading.md`) | — | component-locked per height, see §5 Loading |

**Never hardcode** hex, px radii, font sizes, or shadows. Use tokens.

## 4. Variants & modifiers

Three core variants. Each has Default · Pressed · Disabled. All themes (`light` / `dark`) resolve via tokens — same markup, different visual.

| Variant | Class | Fill | Border | Label | When to choose it |
|---|---|---|---|---|---|
| **Contained** | `.vs-btn--contained` | `--vs-color-primary` | none | `--vs-color-on-primary` | Primary action — one per screen |
| **Outline** | `.vs-btn--outline` | transparent | `--vs-color-primary` 1.5px | `--vs-color-primary` | Secondary action |
| **Text** | `.vs-btn--text` | transparent | none | `--vs-color-primary` | Tertiary / inline action |

Inverse-surface variants (when the button sits on `--vs-color-surface-dark`): same three variants but resolved against `[data-theme="dark"]` tokens — see "Dark surfaces & theming" in §5.

### Size modifiers — REQUIRED

| Size | Class | When to choose it |
|---|---|---|
| Large 48 | `.vs-btn--lg` | The default CTA size — every shipped composition (Sticky Button, Checkout Bar, Feedback Block CTA) uses it |
| Medium 40 | `.vs-btn--md` | Denser in-content actions |
| Small 32 | `.vs-btn--sm` | Compact/inline contexts; tap target must be extended to 44 (§10) |

**The base `.vs-btn` carries no height, padding, or type — a button without one of `--lg` / `--md` / `--sm` collapses.** Always pair one variant class with one size class.

### Payment Buttons (brand-locked)

Vendor-branded checkout entry points. **Their visuals are owned by the brand, not VS.** We wrap them in our system for spacing + accessibility only.

| Button | Brand spec |
|---|---|
| Apple Pay | Apple HIG black/white pill — never restyle |
| Google Pay | Google brand sheet — color-locked logo + label |
| PayPal Checkout | PayPal-yellow fill `#FFC439`, PayPal logotype |
| PayPal Pay Later | PayPal-yellow, "P Pay Later" |
| Klarna Express Checkout | Klarna-pink `#FFA8CD`, Klarna logotype |
| Apple Wallet "Add to Wallet" | Apple-black with wallet glyph |

Wrapper: Large height (48), `--vs-radius-xs` (4px) **only if the brand spec permits** — otherwise honor the brand's radius. Apply 8px vertical gap when stacked. Never tint, never resize logos, never swap fonts.

## 5. States

| State | Contained | Outline | Text |
|---|---|---|---|
| **Default** | fill = `--vs-color-primary` | border = `--vs-color-primary`, fill transparent | label = `--vs-color-primary` |
| **Pressed** | fill = `--vs-color-primary-dark` | fill = `--vs-color-primary-container` (subtle Cobalt tint) | fill = `--vs-color-primary-container` |
| **Disabled** | fill = `--vs-color-disabled-container`, label = `--vs-color-disabled-content` | fill = `--vs-color-disabled-container`, label = `--vs-color-disabled-content`, border removed (`box-shadow: none`) | fill = `--vs-color-disabled-container`, label = `--vs-color-disabled-content` |

Disabled treatment matches the shipped contact sheet (all variants take the disabled-container fill; the Outline ring is removed). An earlier draft value is retired in **Superseded values** at the tail — never build from it.

**No hover state.** Mobile uses press/release. On RN, wire `onPressIn` / `onPressOut` to swap to the Pressed visual; web preview in the contact sheet uses `:active` for parity.

Transition: `transform var(--vs-duration-fast) var(--vs-ease-standard), background-color var(--vs-duration-fast) var(--vs-ease-standard)`. Add a subtle `scale(0.98)` on press to confirm haptic intent — never more aggressive than 2%.

### Loading state (`.vs-btn--loading`)

A button awaiting an async result (submitting an order, checking availability) enters a **loading state** — it is **not** a separate variant. Any variant/size can be put into loading.

- **Label is hidden, width is locked.** The visible label is wrapped in `<span class="vs-btn__label">` and set to `visibility: hidden` (not `display:none`) so the button keeps its intrinsic width — **no resize, no layout shift** when loading toggles.
- **A Spinner is centered on top** (the Loading component, `components-loading.md` → Spinner). Inside **Contained**, add `.vs-spinner--on-primary` so the arc renders in `--vs-color-on-primary` (white). Inside **Outline/Text**, the bare Spinner keeps its `--vs-color-primary` (Cobalt) arc.
- **In-button spinner is sized to the button, not the standalone scale.** The standalone Spinner ships Small 16 / Default 24, but a Small-16 dot reads as too small inside a 48-tall button. The loading state therefore **component-locks** the in-button spinner size per button height so it reads as a balanced control: `--lg` 48 → **24**, `--md` 40 → **20**, `--sm` 32 → **16**. Markup keeps `.vs-spinner--sm` only as a sensible fallback; the `.vs-btn--loading` rules override the size variables.
- **Centering technique — box-model, not `transform`.** Center with `position:absolute; inset:0; margin:auto;` and an explicit `width/height` on the spinner — **never** `transform: translate(-50%,-50%)`. The spinner's own spin animation drives the `transform` property (`@keyframes vs-spin → rotate(360deg)`), so any centering `transform` is **overwritten the instant the animation runs** and the spinner drifts down-and-right of center. `inset:0; margin:auto` centers via the box model and leaves `transform` free for the spin. This is the root-cause fix for the off-center spinner.
- **Not interactive while busy.** Set `aria-busy="true"` and `pointer-events: none` (the modifier handles the latter). Do not also set `disabled` — the disabled visual would override the variant fill; `aria-busy` + locked pointer events is sufficient.

#### CTA → loading transition (motion-tokened)

Toggling `.vs-btn--loading` cross-fades the label out and the spinner in **without a layout shift** (the label keeps its box via `visibility`). The transition is fully token-bound:

- **Label out:** `opacity 1 → 0` + `scale(1) → scale(0.96)` over `--vs-duration-fast` / `--vs-ease-exit` (a quick, decisive departure).
- **Spinner in:** `opacity 0 → 1` over `--vs-duration-base` / `--vs-ease-entrance` (a settled arrival). The spinner sits in the markup at all times at `opacity:0`, so there is no insert flash and the box never reflows.
- Reverting (remove `.vs-btn--loading`) plays the same transitions in reverse for free.

```html
<button class="vs-btn vs-btn--lg vs-btn--contained" aria-busy="false"
        onclick="this.classList.add('vs-btn--loading'); this.setAttribute('aria-busy','true');
                 setTimeout(()=>{ this.classList.remove('vs-btn--loading'); this.setAttribute('aria-busy','false'); }, 2000);">
  <span class="vs-spinner vs-spinner--on-primary" aria-hidden="true">
    <svg viewBox="0 0 24 24"><circle class="vs-spinner__track" cx="12" cy="12" r="10"></circle><circle class="vs-spinner__arc" cx="12" cy="12" r="10" pathLength="100"></circle></svg>
  </span>
  <span class="vs-btn__label">Place Order</span>
</button>
```

```css
/* Loading state — label hidden (width locked), spinner box-model centered, token-fade */
.vs-btn--loading { pointer-events: none; }     /* not interactive while busy */
.vs-btn { position: relative; }                /* positioning context for the absolute spinner */

/* Spinner always in the DOM; hidden until loading so the box never reflows + no insert flash */
.vs-btn .vs-spinner {
  position: absolute; inset: 0; margin: auto;  /* box-model centering — leaves transform free for spin */
  opacity: 0;
  transition: opacity var(--vs-duration-base) var(--vs-ease-entrance);
}
.vs-btn--loading .vs-spinner { opacity: 1; }

/* Label fades + lightly scales out; visibility flip on transitionend keeps it click-safe */
.vs-btn__label {
  transition:
    opacity   var(--vs-duration-fast) var(--vs-ease-exit),
    transform var(--vs-duration-fast) var(--vs-ease-exit);
}
.vs-btn--loading .vs-btn__label {
  opacity: 0;
  transform: scale(0.96);    /* component-locked — ≤4% per the press-scale ceiling */
  visibility: hidden;        /* keeps its box → width locked, no layout shift */
}

/* In-button spinner size, component-locked per button height (overrides standalone 16/24) */
.vs-btn--lg .vs-spinner { --spinner-size: 24px; --spinner-stroke: 2.5px; }  /* component-locked */
.vs-btn--md .vs-spinner { --spinner-size: 20px; --spinner-stroke: 2.25px; } /* component-locked */
.vs-btn--sm .vs-spinner { --spinner-size: 16px; --spinner-stroke: 2px; }    /* component-locked */
```

> The Spinner geometry/animation lives in `components-loading.md`. This spec owns the `.vs-btn--loading` composition: label hidden (width locked), spinner box-model centered + sized per button height, and the token-bound CTA→loading cross-fade.

### Dark surfaces & theming

Two paths — pick based on what the system needs:

1. **App-level dark mode** (`[data-theme="dark"]` on `<body>`): Buttons rendered in any dark-themed context use the dark-resolved tokens automatically. No additional class needed.

2. **Local dark island** on a light-themed page (rare in app, common in marketing screens): Wrap the button (or any subtree) in `<View dataSet={{ theme: 'dark' }}>` / `data-theme="dark"`. Tokens re-resolve for that subtree only.

With Approach A theming, dark-island use on light is just `data-theme="dark"` on the local subtree — no new CSS variants required.

## 6. Rules — do / don't

- **One Contained button per screen** — it marks the single primary action.
- **Always pair one variant class + one size class.** The base `.vs-btn` owns shared behavior only (including `text-decoration: none`, so a button rendered as `<a>` never underlines); without a size modifier the button collapses. Never patch these per-use — shared behavior belongs on the base.
- **Never hardcode** hex, px radii, font sizes, or shadows — tokens only (§3).
- Labels are **Title Case. Always.** (§8). Solid fills only, no gradients; radius is 4px (`--vs-radius-xs`) — non-negotiable.
- **Buttons are ALWAYS a single line of text — never two lines** (universal rule, Vince 2026-07-07). The base sets `white-space: nowrap` (§9); if a label doesn't fit, **shorten the label — never wrap** (§8). Applies to every variant, size, and composition on every platform.
- Icons come from the registry (`shared/icons.md`), inlined complete, `currentColor` — never hand-typed or recolored.
- Press feedback is `scale(0.98)` max — never more aggressive than 2%.
- Loading is a **state** (`.vs-btn--loading`), not a variant — do not build a separate "loading button".
- Sticky Button / Checkout Bar are **compositions** that reuse the Large Contained Button — never fork a new button variant for a footer (see Compositions below).
- Payment Buttons are brand-locked — wrap for spacing + a11y only; never restyle (§4).
- **When NOT to use:** icon-only action → Icon Button (`components-icon-button.md`); filter/selection control → Chips (`components-tags-chips.md`, Part B); inline body-copy link → link styling, not a Text button.
- Platform boundary: this spec is app-only; the web equivalent is `web/components-buttons.md` (web package).

---

## Compositions — Sticky Button & Checkout Bar

### Sticky Button (composition)

A footer treatment for checkout-style screens. **It's not a new button variant — it's a layout composition** that uses the Large Contained Button plus a disclaimer block.

```
┌──────────────────────────────────────────────────────┐
│                                                      │
│    ╔══════════════════════════════════════════╗      │   ← Large Contained Button
│    ║                Label →                   ║      │     (full-width minus 16 inset on each side)
│    ╚══════════════════════════════════════════╝      │
│                                                      │
│  By placing order, you agree to our sales terms      │   ← `--t-detail` (12px), `--vs-color-on-surface-2`
│  and Reward Program terms. All sales are final…      │
│                                                      │
└──────────────────────────────────────────────────────┘
```

- Sits **fixed at bottom of viewport** above the bottom safe-area inset.
- Container: `--vs-color-surface`, `--vs-elev-3` (above scrolling content), top border `--vs-color-outline-variant`.
- 2-button variant (Outline secondary + Contained primary) splits the row 1:1 with 8px gap.
- Disclaimer text is **always** `--t-detail`, two underlined links (`sales terms`, `Reward Program terms`) using `--vs-color-link`.

```html
<!-- Single-CTA face -->
<div class="vs-sticky">
  <div class="vs-sticky__row">
    <button class="vs-btn vs-btn--lg vs-btn--contained">Place Order
      <svg class="vs-btn__icon" viewBox="0 0 20 20" aria-hidden="true"><!-- trailing arrow — registry icon (shared/icons.md), inlined complete --></svg>
    </button>
  </div>
  <p class="vs-sticky__legal">
    By placing order, you agree to our <a href="#">sales terms</a> and <a href="#">Reward Program terms</a>. All sales are final and are in USD.
  </p>
</div>

<!-- 2-button face (Outline secondary + Contained primary, 1:1) -->
<div class="vs-sticky">
  <div class="vs-sticky__row">
    <button class="vs-btn vs-btn--lg vs-btn--outline">Cancel</button>
    <button class="vs-btn vs-btn--lg vs-btn--contained">Place Order</button>
  </div>
  <p class="vs-sticky__legal">
    By placing order, you agree to our <a href="#">sales terms</a> and <a href="#">Reward Program terms</a>. All sales are final and are in USD.
  </p>
</div>
```

```css
/* As shipped in the contact sheet (demo framing lines annotated) */
.vs-sticky {
  background: var(--vs-color-surface);
  border-top: 1px solid var(--vs-color-outline-variant);
  box-shadow: var(--vs-elev-3);
  padding: var(--vs-space-lg);                              /* 16 */
  border-radius: var(--vs-radius-lg);   /* contact-sheet demo framing — production: full-width, fixed bottom, no radius */
  max-width: 360px;                     /* contact-sheet demo framing */
}
.vs-sticky__row {
  display: flex;
  gap: var(--vs-space-sm);                                  /* 8 */
  margin-bottom: var(--vs-space-md);                        /* 12 */
}
.vs-sticky__row .vs-btn { flex: 1; }
.vs-sticky__legal {
  font-size: var(--t-detail-size);
  font-weight: var(--t-detail-w);
  letter-spacing: var(--t-detail-ls);
  line-height: var(--t-detail-lh);
  color: var(--vs-color-on-surface-2);
  text-align: center;
}
.vs-sticky__legal a { color: var(--vs-color-on-surface-2); text-decoration: underline; }
/* ^ shipped demo ink — the prose rule above designates --vs-color-link for these links; mismatch is FLAGGED in the audit findings, do not resolve silently */
```

### Checkout / Order-Summary variant (`.vs-checkout-bar`)

The **Checkout 2.0** footer is the Sticky Button composition carrying an **order summary** above the CTA (in place of, or alongside, the legal disclaimer). Measured 1:1 from the checkout source art. It is the **only** sticky footer that owns price/savings structure; it still reuses the **Large Contained Button** for the action — no new button variant.

```
┌────────────────────────────────────────────────────┐ ← surface-bright · elev-3 · top border outline-variant · 16 padding
│ Total $525.80   Fees Incl.                    (i)   │   __summary: __prices (total + fees) · __info (right, centered)
│ $̶5̶3̶5̶.̶8̶0̶ ̶U̶S̶D̶   You Saved $10.00                     │   __savings: __was (struck) · __saved (green)
│ ╔════════════════════════════════════════════════╗ │
│ ║                  Place Order                   ║ │   reused .vs-btn--lg .vs-btn--contained (Cobalt), full-width
│ ╚════════════════════════════════════════════════╝ │
└────────────────────────────────────────────────────┘
```

| Part | Class | Tokens (measured → mapped) |
|---|---|---|
| Container | `.vs-checkout-bar` | `--vs-color-surface-bright` (white / `#242947`) · `--vs-elev-3` · top border `--vs-color-outline-variant` · padding `--vs-space-lg` (16) · sticky bottom |
| Total label + amount | `__total-label` · `__total-amount` | `--t-body` · `--t-body-w-bold` (16/700) · `--vs-color-on-surface` (navy / white) |
| Fees note | `__fees` | `--t-minor` · `--vs-color-on-surface-2` ("Fees Incl.", `#474B5E` / `#D3D3DC`) |
| Info | `__info` | `iconInfoCircle` 20px · `--vs-color-on-surface` · right, vertically centered against the price column |
| Was-price (struck) | `__was` | `--t-minor` · `--vs-color-on-surface-2` · `text-decoration: line-through` |
| Savings | `__saved` | `--t-minor` · **`--vs-color-on-success-container`** (`#008442` / `#85E8A1`) — measured exact both themes |
| Action | reused `.vs-btn--lg .vs-btn--contained` | full-width; Cobalt (source indigo `#5D50CB` → `--vs-color-primary` per rebrand); radius 4 (measured) |

**Data semantics — page data, never invented.** Total, fees, was-price, and savings are bound to the order at runtime. The savings line uses the **success on-container** token (a positive financial signal), never a generic green; the strikethrough was-price uses secondary ink. **No Deal Score on checkout.**

```html
<div class="vs-checkout-bar">
  <div class="vs-checkout-bar__summary">
    <div class="vs-checkout-bar__prices">
      <p class="vs-checkout-bar__total">
        <span class="vs-checkout-bar__total-label">Total</span>
        <span class="vs-checkout-bar__total-amount">$525.80</span>
        <span class="vs-checkout-bar__fees">Fees Incl.</span>
      </p>
      <p class="vs-checkout-bar__savings">
        <span class="vs-checkout-bar__was">$535.80 USD</span>
        <span class="vs-checkout-bar__saved">You Saved $10.00</span>
      </p>
    </div>
    <button class="vs-checkout-bar__info" type="button" aria-label="Price details">
      <svg viewBox="0 0 22 22" width="20" height="20" aria-hidden="true"><!-- iconInfoCircle --></svg>
    </button>
  </div>
  <button class="vs-btn vs-btn--lg vs-btn--contained"><span class="vs-btn__label">Place Order</span></button>
</div>
```

```css
.vs-checkout-bar {
  position: sticky; bottom: 0; z-index: var(--vs-z-sticky);
  display: flex; flex-direction: column; gap: var(--vs-space-md);   /* 12 — summary → button */
  box-sizing: border-box;
  padding: var(--vs-space-lg);                       /* 16 */
  background: var(--vs-color-surface-bright);        /* white / #242947 */
  box-shadow: var(--vs-elev-3);                      /* floats above scroll */
  border-top: 1px solid var(--vs-color-outline-variant);
}
.vs-checkout-bar__summary { display: flex; align-items: center; justify-content: space-between; gap: var(--vs-space-md); }
.vs-checkout-bar__prices  { display: flex; flex-direction: column; gap: var(--vs-space-2xs); min-width: 0; }   /* total row · savings row */
.vs-checkout-bar__total,
.vs-checkout-bar__savings { margin: 0; display: flex; align-items: baseline; gap: var(--vs-space-sm); }
.vs-checkout-bar__total-label,
.vs-checkout-bar__total-amount {
  font-size: var(--t-body-size); font-weight: var(--t-body-w-bold);
  line-height: var(--t-body-lh); letter-spacing: var(--t-body-ls-bold);
  color: var(--vs-color-on-surface);
}
.vs-checkout-bar__fees {
  font-size: var(--t-minor-size); font-weight: var(--t-minor-w); line-height: var(--t-minor-lh);
  color: var(--vs-color-on-surface-2);
}
.vs-checkout-bar__was {
  font-size: var(--t-minor-size); line-height: var(--t-minor-lh);
  color: var(--vs-color-on-surface-2); text-decoration: line-through;
}
.vs-checkout-bar__saved {
  font-size: var(--t-minor-size); font-weight: var(--t-minor-w-med); line-height: var(--t-minor-lh);
  color: var(--vs-color-on-success-container);       /* #008442 / #85E8A1 — positive financial signal */
}
.vs-checkout-bar__info {
  flex: none; display: inline-flex; align-items: center; justify-content: center;
  width: 20px; height: 20px; padding: 0; border: 0; background: transparent;
  color: var(--vs-color-on-surface); cursor: pointer;
}
.vs-checkout-bar__info svg { display: block; width: 20px; height: 20px; }
.vs-checkout-bar .vs-btn { width: 100%; }
```

> The disclaimer block and the order-summary block are two faces of the **same** Sticky Button composition — a screen uses whichever its flow needs (Checkout 2.0 uses the order summary). Both float above scroll on `--vs-elev-3` and reuse the Large Contained Button.

---

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Label (`.vs-btn__label` / text node) | Action phrase, Title Case | Flow copy per §8 | **Single line ALWAYS** — base sets `white-space: nowrap`; overflow means the copy is too long → shorten the label, never wrap (Vince 2026-07-07) | Never empty — a label-less action is an Icon Button (`components-icon-button.md`) |
| Leading / trailing icon | Optional registry glyph (16/14px) | `shared/icons.md`, inlined complete, `currentColor` | Fixed size, never scales with label | Omit — label-only is the default |
| `aria-busy` + `.vs-btn--loading` | Async state, not data | Wired to the pending request (§5) | Width locked while loading | `aria-busy="false"` at rest |
| Sticky `__legal` | Legal disclaimer with 2 links (`sales terms`, `Reward Program terms`) | The flow's legal copy — always `--t-detail` | Wraps naturally, multi-line | Omit block only when the flow carries no legal copy |
| Checkout `__total-amount` / `__fees` | Order total + fees note | **Page data, never invented** — bound to the order at runtime | Not established (`__prices` sets `min-width: 0`; no clamp specified) | Not established (see findings) |
| Checkout `__was` / `__saved` | Struck was-price · "You Saved $X" | Page data; savings ink is always `--vs-color-on-success-container` | — | No-savings behavior not established (see findings) |
| Everything else | Classes, structure, tokens, icon geometry | NEVER varies | — | — |

**No Deal Score on checkout.** No performer imagery in this component (imagery rules live in `shared/performer-images.md`).

## 8. Copy & voice

- **Labels: Title Case. Always. No ALL-CAPS treatment, no sentence-case.** Applies to every variant, size, and composition.
- **One line, always.** A button label never wraps to a second line (Vince, 2026-07-07 — enforced by `white-space: nowrap` on the base, §9). If a label doesn't fit its container, **shorten the copy** ("Find Tickets", not "Find Tickets for This Event") — never wrap, never shrink type.
- Labels are short action-outcome phrases, as shipped: "Find Tickets", "Place Order", "Browse Events", "Try Again", "Got It". Direct and specific — the button names what happens next.
- Voice per `shared/brand-guidelines.md` (Celebratory · Relatable · In-the-Know): on buttons this lands as **confident directness** — no exclamation marks, no hype; celebration lives in surrounding content, not the CTA label.
- Sticky disclaimer: legal copy verbatim from the flow at `--t-detail`; the two link phrases are `sales terms` and `Reward Program terms`.
- Checkout savings line reads "You Saved $X.XX" with the real order amount — a positive financial signal, never invented.

## 9. Reference markup & CSS

Variant × size markup (label-only default; wrap the label in `.vs-btn__label` whenever the button can enter loading — see §5):

```html
<!-- Contained — primary action, one per screen -->
<button class="vs-btn vs-btn--lg vs-btn--contained">Find Tickets</button>

<!-- Outline — secondary action -->
<button class="vs-btn vs-btn--lg vs-btn--outline">Cancel</button>

<!-- Text — tertiary / inline action -->
<button class="vs-btn vs-btn--lg vs-btn--text">See All</button>

<!-- Sizes: swap the size modifier (REQUIRED — never omit) -->
<button class="vs-btn vs-btn--md vs-btn--contained">Find Tickets</button>
<button class="vs-btn vs-btn--sm vs-btn--contained">Label</button>

<!-- With trailing icon (registry glyph, inlined complete, currentColor) -->
<button class="vs-btn vs-btn--lg vs-btn--contained">Find Tickets
  <svg class="vs-btn__icon" viewBox="0 0 20 20" aria-hidden="true"><!-- registry arrow (shared/icons.md), inlined complete --></svg>
</button>

<!-- Disabled -->
<button class="vs-btn vs-btn--lg vs-btn--contained" disabled>Label</button>

<!-- Button-as-link — base text-decoration:none keeps it underline-free -->
<a class="vs-btn vs-btn--md vs-btn--outline" href="#" role="button">View Tickets</a>
```

Full token-bound CSS (light theme + tokens):

```css
/* Base — shared behavior ONLY; a size modifier (--lg/--md/--sm) is REQUIRED */
.vs-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--vs-space-sm);                       /* 8 — overridden on Small */
  border-radius: var(--vs-radius-xs);
  border: 0;
  font-family: var(--t-family);
  text-decoration: none;                         /* button-as-<a> never underlines */
  white-space: nowrap;                           /* single-line label ALWAYS — shorten the label, never wrap (Vince 2026-07-07) */
  cursor: pointer;
  transition:
    transform        var(--vs-duration-fast) var(--vs-ease-standard),
    background-color var(--vs-duration-fast) var(--vs-ease-standard),
    box-shadow       var(--vs-duration-fast) var(--vs-ease-standard);
}
.vs-btn:active { transform: scale(0.98); }
.vs-btn[disabled],
.vs-btn[aria-disabled="true"] {
  pointer-events: none;
  background: var(--vs-color-disabled-container);
  color: var(--vs-color-disabled-content);
  box-shadow: none;          /* outline ring removed when disabled — matches the shipped sheet */
}

/* Sizes — height locked; padding from --vs-space-*; type from --t-{role}-* */
.vs-btn--lg {
  height: 48px;
  padding: 0 var(--vs-space-xl);                 /* 24 */
  font-size: var(--t-body-size);                  /* 16 */
  font-weight: var(--t-body-w-med);               /* 500 — all labels Medium (Vince, July 8 2026) */
  letter-spacing: var(--t-body-ls-med);
  line-height: var(--t-body-lh);
}
.vs-btn--md {
  height: 40px;
  padding: 0 var(--vs-space-lg);                  /* 16 */
  font-size: var(--t-minor-size);                 /* 14 */
  font-weight: var(--t-minor-w-med);              /* 500 — all labels Medium (Vince, July 8 2026) */
  letter-spacing: var(--t-minor-ls-med);
  line-height: var(--t-minor-lh);
}
.vs-btn--sm {
  height: 32px;
  padding: 0 var(--vs-space-md);                  /* 12 */
  gap: var(--vs-space-xs);                        /* 4 */
  font-size: var(--t-detail-size);                /* 12 */
  font-weight: var(--t-detail-w-med);             /* 500 — all labels Medium (Vince, July 8 2026) */
  letter-spacing: var(--t-detail-ls-med);
  line-height: var(--t-detail-lh);
}

/* Variants */
.vs-btn--contained {
  background: var(--vs-color-primary);
  color: var(--vs-color-on-primary);
}
.vs-btn--contained:active { background: var(--vs-color-primary-dark); }

.vs-btn--outline {
  background: transparent;
  color: var(--vs-color-primary);
  box-shadow: inset 0 0 0 1.5px var(--vs-color-primary);
}
.vs-btn--outline:active { background: var(--vs-color-primary-container); }

.vs-btn--text {
  background: transparent;
  color: var(--vs-color-primary);
  padding: 0 8px;       /* tighter — no fill to anchor padding */
}
.vs-btn--text:active { background: var(--vs-color-primary-container); }

/* Icon hint */
.vs-btn__icon { width: 16px; height: 16px; flex: none; }
.vs-btn--sm .vs-btn__icon { width: 14px; height: 14px; }
```

> **Note on dark theme:** No separate `--dark` modifier needed. Place the button anywhere under `[data-theme="dark"]` and every `var(--vs-color-*)` reference re-resolves to its dark value. This is Approach A — single token namespace.

Loading-state markup + CSS: §5. Sticky Button / Checkout Bar markup + CSS: Compositions section above.

## 10. Accessibility

- **Minimum tap target:** 44×44px (Apple HIG); 48×48px (Material). Small button is 32 tall — add `padding-block` or a transparent hit area extender to reach 44.
- **Color independence:** Disabled state is conveyed by fill AND label color drop, not just opacity. WCAG-compliant.
- **VoiceOver / TalkBack:** Provide `accessibilityLabel` matching the visible label; trailing arrows are decorative (`accessibilityElementsHidden`).
- **Loading:** `aria-busy="true"` while pending; the control stays in the DOM at locked width (§5) so focus is not lost.
- **Reduce Motion:** Press scale is `2%`. If user has Reduce Motion enabled, replace with a 100ms `opacity: 0.96` flash.
- Dark-theme contrast is evaluated on `--vs-color-surface` (`#101435`), the raised surface components sit on.

## 11. Anti-drift contract

> **You may change:** the label copy and optional icons in the §7 slots, variant + size selection from §4, and the runtime order values in the Checkout Bar slots.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions, or copy-case rules — **Title Case labels, single-line labels (never two lines — `white-space: nowrap` on the base, Vince 2026-07-07), 4px radius (`--vs-radius-xs`), and solid fills (no gradients) are non-negotiable** — unless the task input directly specifies the change. Never ship a `.vs-btn` without a size modifier; never restyle Payment Buttons; never patch base behavior per-use. A label that overflows is a copy problem — shorten it, never wrap.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Migration delta — current app → this spec

| What | Before (current app) | After (this spec) | Reason |
|---|---|---|---|
| Primary fill (light) | Indigo `#5D50CB` | Cobalt `#1C6CDC` | Cobalt migration (April 2026) |
| Primary fill (dark) | Indigo `#5D50CB` or `#0951B6` | Cobalt `#277CF4` | Same migration, dark-theme resolution |
| Pressed tint | Indigo darker step | `--vs-color-primary-dark` (Cobalt 500) | Token alignment |
| Disabled | Various | `--vs-color-disabled-*` | Cross-platform consistency |

## Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-07-08 | **ALL App button labels use Medium weight (500)** — every size binds `--t-{role}-w-med` + the paired `--t-{role}-ls-med` tracking (Large `--t-body-w-med`, Medium `--t-minor-w-med`, Small `--t-detail-w-med`). App-only; web buttons unchanged. | Vince, July 8 2026 (v1.0.1 backlog). Applies to the label of every variant × size × state and every composition that reuses `.vs-btn` (Sticky Button, Checkout Bar, Feedback Block CTA, Marketing Card CTA, Dialog/Sheet actions) — they inherit from the base, no per-use weight. |

## Superseded values (footnote — never build from this section)

| Dropped value | Was | Superseded (date · reason) |
|---|---|---|
| Outline disabled = `border: var(--vs-color-disabled-border)` + transparent fill; Text disabled = label-only | v1.0 States table | July 6 2026 Phase-2 audit — the shipped contact sheet (and the spec's own Reference CSS) give **all** variants the `--vs-color-disabled-container` fill + `--vs-color-disabled-content` label when disabled; the sheet additionally removes the Outline ring (`box-shadow: none`). The table value was never implemented; kept the shipped behavior per the Phase-2 reconciliation rule. Flagged in the audit findings. |
| Label weight **Bold 700** — `--t-body-w-bold` / `--t-minor-w-bold` / `--t-detail-w-bold` (+ the paired `--t-{role}-ls-bold` tracking) on `--lg` / `--md` / `--sm` | §3 size table + §9 Reference CSS, v1.0–Phase 2 | July 8 2026 — Vince: ALL App button labels use **Medium 500** (`--t-{role}-w-med` + `--t-{role}-ls-med`). Note: the v1.0.1 backlog phrased this as "not Regular 400", but the shipped app value was Bold 700; the Medium target is unambiguous either way. Checkout Bar `__total-amount` (16/700) is summary text, not a button label — unchanged. |
