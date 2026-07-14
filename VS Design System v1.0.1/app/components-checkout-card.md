# Checkout Card (App)

**Platform:** APP · **Category:** Containment · checkout summary / navigation row card
**Status:** SOLIDIFIED — v1.0 (June 25 2026, Checkout 2.0 pass) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Screens → **Checkout Card · variants & states** + the assembled "Checkout 2.0 — Full Screen"
**Composes:** Input — outlined CVV field, `.vs-input --outlined` (`components-inputs.md`) · card-brand glyphs `iconCardVisa` / `iconCardAmex`, alert `iconWarningCircle`, CVV reveal `iconEyeOff` ↔ `iconEyeView` (`icons.md`) · type / color / shape / elevation tokens
**Composed by:** Checkout screen (`screen-checkout.md`) — stacked on the `surface-variant` canvas (`#EFEFF6` · `#04092C`) with 12px gaps

> A stacked **summary / navigation row** used on the Checkout screen. Each card surfaces one order facet — Payment · Delivery & Contact · Insurance · Savings — as an overline + content + a right chevron that taps through to edit it. A content-only **`--header`** variant carries the event summary (no overline, no chevron). It is **not** the generic notice **Card** (`components-card.md`, icon-left grid, 4px radius) — different anatomy (overline header, full-row tap-to-edit, optional inline alert), so it is its own component.

> All values use VS design tokens. Raw hex appears only in documentation tables.

---

## 1. Purpose & where used

Presents each editable facet of an order as one tappable row on the Checkout screen (`screen-checkout.md`): the event summary (`--header`, top of the stack), the card-on-file with editable CVV (`--payment`), and navigation rows for Delivery & Contact, Insurance, and Savings. The whole card is the tap target; the chevron is the affordance. First of the Checkout sub-components (the sticky order-summary footer is the Checkout Bar, `components-buttons.md` § Sticky Button).

## 2. Anatomy

```
┌────────────────────────────────────────────────────┐ ← surface-bright · radius-sm (8) · elev-1 · padding 12
│ OVERLINE                                            │   __overline — detail caps · on-surface-2 (optional)
│ [leading]  Content line 1                    ›      │   __body: __leading? · __content (flex:1) · __chevron?
│            Content line 2                           │
│            Content line 3                           │
│ ⚠  Alert message                                   │   __alert — warning row (optional)
└────────────────────────────────────────────────────┘
```

| Part | Class | Role |
|---|---|---|
| Container | `.vs-checkout-card` | `surface-bright` + `--vs-elev-1`, radius `--vs-radius-sm` (8), fluid `100%` width. Renders as `<a>` when navigable (chevron present) → whole-card tap target. |
| Overline | `.vs-checkout-card__overline` | Section label — `--t-detail` bold + caps, `--vs-color-on-surface-2`. Optional (omitted on `--header`). |
| Body row | `.vs-checkout-card__body` | Flex row: optional leading · content (`flex:1`) · optional chevron. |
| Leading | `.vs-checkout-card__leading` | Optional slot — the card-brand glyph (`iconCardVisa` / `iconCardAmex`, Payment leading mark). |
| Content | `.vs-checkout-card__content` | Stacked text lines. `--inline` lays the Payment row out horizontally. |
| Title | `.vs-checkout-card__title` | First/primary line. `--t-body` (summary) or `--t-body` bold (`--header`). `--vs-color-on-surface`. |
| Line | `.vs-checkout-card__line` | Secondary content lines — `--t-body`. `--vs-color-on-surface`. |
| Chevron | `.vs-checkout-card__chevron` | 20×20 right nav affordance (FA *chevron-right*), `--vs-color-on-surface`. Optional. |
| CVV field | **reuses `.vs-input --outlined`** | Payment-only editable CVV — the real Input component (floating "CVV" `__label` + masked `__value` + eye-toggle `__trailing`), width-constrained to the source field. |
| Alert | `.vs-checkout-card__alert` | Optional inline **warning** row — `iconWarningCircle` + message, `--vs-color-warning-line`. |

## 3. Dimensions & tokens

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Width | `100%` (fluid) | — | Fluid width of the screen column — source frame 343 wide on a 375 screen = 16px side gutters. |
| Corner radius | `--vs-radius-sm` | 8px | Source-measured 8 — source-faithful. |
| Padding (all sides) | `--vs-space-md` | 12px | Source ~13 (sub-grid) → **12** (Vince, June 25 2026). |
| Card-to-card gap | `--vs-space-md` | 12px | Set by the screen, not the card. |
| Surface | `--vs-color-surface-bright` | white · `#242947` | Elevated card surface. |
| Elevation | `--vs-elev-1` | navy-ink shadow | Source drop shadow `dy 4, blur 2, ink @ 25%` → mapped to the canonical navy-ink elevation; same as Card "Neutral". |
| Content ink | `--vs-color-on-surface` | navy · white | Theme-flips via `[data-theme]`. |
| Overline type | `--t-detail-size` · `--t-detail-w-bold` · `--t-detail-caps-ls/lh/tt` | 12 / 700 / caps | Source cap-height ~8.4 ≈ 12px. |
| Overline ink | `--vs-color-on-surface-2` | `#474B5E` · white-70 | Dark source = `#D3D3DC` (gray-200); on-surface-2 resolves white-70 — close (flag; see gotcha below). |
| Overline → body gap | `--vs-space-sm` | 8px | `margin-bottom`. |
| Body row gap | `--vs-space-md` | 12px | Leading → content (also the `--inline` content gap). |
| Summary title + lines | `--t-body-size/w/lh/ls` | 16 / 400 | Source 3 lines / 60px = 20/line = 16px. Mobile Ticket / email / phone, etc. |
| Header title | `--t-body-w-bold` · `--t-body-ls-bold` | 16 / 700 | Event-info `--header` — Body Bold (Vince, June 25). |
| Header meta lines | `--t-body` | 16 / 400 | Body Regular — same size as title (Vince, June 25). |
| Header line stack | `--vs-space-2xs` | 2px | Tight line stack (`--header`). |
| Leading card mark | `iconCardVisa` (`currentColor` → on-surface) · `iconCardAmex` (full-color, as-is) | ~24px wide | Registry glyphs (`icons.md`). Amex is a full-color brand mark — **never recolored**, never theme-flipped. |
| CVV field | **reuse `.vs-input --outlined`**, `width: 100px` /* component-locked */ | — | Source field rect 99×63, rx 3.5 — **a full outlined Input**; compose it (floating "CVV" label + masked value + eye reveal), don't re-spec. |
| CVV notch bg override | `--vs-input-notch-bg: var(--vs-color-surface-bright)` | white · `#242947` | The Input's consumer-overridable var (`components-inputs.md`) — the lifted-label notch must match the **card**, not the input default `surface-dim`. |
| Chevron box | 20×20 /* component-locked */ | — | FA *chevron-right* (~8px source glyph); ink `--vs-color-on-surface`. |
| Alert icon | `iconWarningCircle` | 20×20 render | Registry glyph. |
| Alert text | `--t-minor-size` · `--t-minor-w-med` · `--t-minor-lh` · `--t-minor-ls-med` | 14 / 500 | — |
| Alert ink | `--vs-color-warning-line` | `#D54700` · `#FCD72D` | **Warning** treatment (not error); theme-flips. |
| Alert row gap · top margin | `--vs-space-sm` · `--vs-space-md` | 8px · 12px | — |
| Pressed background | `--vs-color-surface-container-low` | — | `:active`. |
| Focus ring | `2px solid var(--vs-color-primary)`, offset 2 | — | `:focus-visible`. |
| Press transition | `--vs-duration-fast` · `--vs-ease-standard` | — | `background-color` only. |

> **Inverting-gray note (gotcha).** The overline source pair is `#474B5E` (light) ↔ `#D3D3DC` (dark, gray-200). `--vs-color-on-surface-2` resolves gray-500 → white-70 in dark, which reads close but not identical to `#D3D3DC`. Left on the semantic token for v1.0; add a scoped `[data-theme="dark"]` override only if the visual pass flags drift.

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| **Navigation (default)** | — | Overline + content + chevron. Whole card taps through to edit. Payment / Delivery / Insurance / Savings. | Any editable order facet summarized as stacked text lines (Delivery & Contact, Insurance, Savings). Renders as `<a>`. |
| **Payment** | `.vs-checkout-card--payment` | Content lays out as a row: card-brand glyph + last-4 + the **editable** CVV input; chevron trails. The card is a `<div>` (holds an input), not a link. | The card-on-file row — the only card with an inline editable field. |
| **Header** | `.vs-checkout-card--header` | Content-only event summary (title + meta lines). **No overline, no chevron, not tappable.** | The event summary at the top of the checkout stack. |

**Billing-alert state** (not a variant — a state any navigation card can enter): add a trailing-block `__alert` warning row (no leading control). Source shows it on the Delivery & Contact card ("Re-enter Billing Address"). It is **absent on the default screen** and only appears in the needs-attention breakout — so it is an opt-in needs-attention state. **No checkbox** — the card stays overline + content + chevron, with the warning row beneath (Vince, June 25 2026). Behavior in §5.

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| Default | — | Elevated `surface-bright` row. |
| Pressed | `:active` (app uses press/release — no hover) | Background → `--vs-color-surface-container-low`; no scale. |
| Focus | `:focus-visible` | `2px solid var(--vs-color-primary)` outline, offset 2. |
| Billing-alert (opt-in) | Needs-attention data (e.g. billing address must be re-entered) | Trailing `__alert` warning row appended beneath the content — `iconWarningCircle` + message in `--vs-color-warning-line`. Card structure otherwise unchanged; **no checkbox**. |
| CVV reveal (`--payment` only) | Eye toggle tap (`aria-pressed`) | Swaps the input `password↔text` (masked↔shown) + the icon slash↔open-eye. |
| Payment press suppression (`--payment` only) | `:active:not(:has(.vs-input :active))` | The card's press state is suppressed while the CVV input/eye is active — the card tap (change/select card) and the CVV field are **separate tap targets** (RN wires this via `stopPropagation` on the input). |
| Header | — | Static — no press, no focus (not tappable). |

Light/dark resolve via `[data-theme]` (Approach A) — never side-by-side markup.

## 6. Rules — do / don't

- **CVV composes the real Input** (`.vs-input --outlined`, `components-inputs.md`) — floating label + masked value + eye-off trailing; this component only width-constrains it and overrides the notch background. **Never build a bespoke field — no `vs-checkout-card__cvv-*` classes exist or may be minted** (harness reuse-denylist enforces this).
- **Data semantics — consult the spec, never invent.** Checkout shows prices/fees/totals/contact strings as **page data**, never fabricated here. Savings amounts use `--vs-color-on-success-container` (in the Checkout Bar, `components-buttons.md`); the billing alert uses `--vs-color-warning-line`. **Checkout has no Deal Score — do not place one.**
- **Card-brand marks are registry assets, as-is.** `iconCardVisa` is monochrome `currentColor` (→ on-surface); `iconCardAmex` is a **full-color brand mark inlined as-is — never recolored**, never theme-flipped (`icons.md` §2.3).
- The billing alert is a **warning** (`iconWarningCircle` + `--vs-color-warning-line`), not an error — don't restyle it with error tokens.
- Card-to-card spacing (12px) is owned by the screen, not the card — never add outer margins.
- **When NOT to use:** a semantic notice / info container → **Card** (`components-card.md`, icon-left grid, 4px radius); an order in the My Tickets list → **Order Card** (`components-order-card.md`). Don't conflate.
- Platform boundary: this spec is app-only; no web equivalent is registered.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| `__overline` | Section label — fixed set: Payment · Delivery & Contact · Insurance · Savings | Screen-defined facet names, not free copy | Single line | Omitted entirely on `--header` |
| `__title` (summary) | Primary line — delivery method ("Mobile Ticket"), last-4 ("4111"), or a call-to-action line | Page data | Truncates with ellipsis (nowrap) — don't shrink type | Insurance/Savings show a single-line CTA title when nothing is added yet ("Browse Ticket Insurance Offers" / "Add Promo, Gift Card or Reward") |
| `__line` (summary) | Contact strings — email, phone | Page data, verbatim | Truncates with ellipsis | Omit line when no data |
| `__title` + `__line` (`--header`) | Event name · seats · date/time/qty · venue/city | Page data | **Wraps** (no truncation) | — |
| `__leading` (`--payment`) | Card-brand glyph for the card on file | Registry card-brand family only: `iconCardVisa` (currentColor) / `iconCardAmex` (full-color as-is, never recolored) — `icons.md` | Fixed ~24px | — |
| CVV `__value` (`--payment`) | User-entered security code | Masked `<input type="password">`, `inputmode="numeric"`, `maxlength="4"` | Field is fixed 100px | Empty field, floating label per Input spec |
| `__alert-msg` | Warning message ("Re-enter Billing Address") | Page needs-attention data | Single line | Row absent by default (opt-in state) |

Never varies: chevron glyph, alert icon, class structure, section order (owned by the screen). No performer imagery in this component (the checkout hero image belongs to the screen). Prices/fees/totals do **not** render on this card — they live in the Checkout Bar.

## 8. Copy & voice

- **Overline:** authored in Title Case ("Delivery & Contact"); rendered uppercase by the caps tokens — never hand-type caps.
- **CTA titles** (Insurance/Savings empty states): Title Case, action-led ("Browse Ticket Insurance Offers", "Add Promo, Gift Card or Reward").
- **Data lines:** verbatim page data (emails, phone numbers, event names) — no case transformation.
- **Alert message:** Title Case, direct and actionable ("Re-enter Billing Address") — a **warning, never alarmist**; factual In-the-Know tone per `brand-guidelines.md` Voice & Tone.
- **A11y strings:** CVV input `aria-label="Card security code"`; eye toggle `aria-label` "Show CVV" ↔ "Hide CVV".

## 9. Reference markup & CSS

**Navigation card** (Delivery & Contact):

```html
<a class="vs-checkout-card" href="#edit-delivery">
  <span class="vs-checkout-card__overline">Delivery &amp; Contact</span>
  <div class="vs-checkout-card__body">
    <div class="vs-checkout-card__content">
      <p class="vs-checkout-card__title">Mobile Ticket</p>
      <p class="vs-checkout-card__line">test.user@gmail.com</p>
      <p class="vs-checkout-card__line">(415) 654-8977</p>
    </div>
    <span class="vs-checkout-card__chevron" aria-hidden="true">
      <svg viewBox="0 0 20 20" width="20" height="20"><path d="M7.5 4.5 13 10l-5.5 5.5" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/></svg>
    </span>
  </div>
</a>
```

**Navigation card, single-line** (Insurance / Savings empty-state CTA) — same DOM, one `__title`, no `__line`s:

```html
<a class="vs-checkout-card" href="#edit-insurance">
  <span class="vs-checkout-card__overline">Insurance</span>
  <div class="vs-checkout-card__body">
    <div class="vs-checkout-card__content">
      <p class="vs-checkout-card__title">Browse Ticket Insurance Offers</p>
    </div>
    <span class="vs-checkout-card__chevron" aria-hidden="true">
      <svg viewBox="0 0 20 20" width="20" height="20"><path d="M7.5 4.5 13 10l-5.5 5.5" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/></svg>
    </span>
  </div>
</a>
```

**Payment card** (`--payment`): leading card-brand glyph + last-4 + **editable** CVV input. The card is a **`<div>`, not an `<a>`** — it holds a focusable `<input>`, so it can't be wrapped in a link. The card surface itself taps to change / select the saved card (an RN `Pressable`); the CVV input is a separate focusable field. The chevron is the visual "change card" affordance. Icon artwork below is inlined complete + unmodified from `assets/icons/` (harness byte-matched); swap the Visa glyph for `iconCardAmex.svg` (inlined as-is, full-color, never recolored) when the card on file is Amex.

```html
<div class="vs-checkout-card vs-checkout-card--payment" role="button" tabindex="0">
  <span class="vs-checkout-card__overline">Payment</span>
  <div class="vs-checkout-card__body">
    <span class="vs-checkout-card__leading" aria-hidden="true">
      <!-- iconCardVisa — registry glyph, currentColor -->
      <svg width="24" height="24" viewBox="0 0 24 24" fill="none"><path d="M19.1133 11.0352C19.1133 11.0352 19.4102 12.4883 19.4766 12.793H18.1719C18.3008 12.4453 18.7969 11.0938 18.7969 11.0938C18.7891 11.1055 18.9258 10.7383 19.0039 10.5117L19.1133 11.0352ZM23.25 5.125V18.875C23.25 19.9102 22.4102 20.75 21.375 20.75H2.625C1.58984 20.75 0.75 19.9102 0.75 18.875V5.125C0.75 4.08984 1.58984 3.25 2.625 3.25H21.375C22.4102 3.25 23.25 4.08984 23.25 5.125ZM6.70703 14.9375L9.17578 8.875H7.51562L5.98047 13.0156L5.8125 12.1758L5.26562 9.38672C5.17578 9 4.89844 8.89062 4.55469 8.875H2.02734L2 8.99609C2.61719 9.15234 3.16797 9.37891 3.64844 9.66406L5.04688 14.9375H6.70703ZM10.3945 14.9453L11.3789 8.875H9.80859L8.82812 14.9453H10.3945ZM15.8594 12.9609C15.8672 12.2695 15.4453 11.7422 14.543 11.3086C13.9922 11.0312 13.6562 10.8438 13.6562 10.5586C13.6641 10.3008 13.9414 10.0352 14.5586 10.0352C15.0703 10.0234 15.4453 10.1445 15.7266 10.2656L15.8672 10.332L16.082 9.01953C15.7734 8.89844 15.2812 8.76172 14.6758 8.76172C13.125 8.76172 12.0352 9.58984 12.0273 10.7695C12.0156 11.6406 12.8086 12.125 13.4023 12.418C14.0078 12.7148 14.2148 12.9102 14.2148 13.1719C14.207 13.5781 13.7227 13.7656 13.2734 13.7656C12.6484 13.7656 12.3125 13.668 11.8008 13.4414L11.5938 13.3438L11.375 14.707C11.7422 14.875 12.4219 15.0234 13.125 15.0312C14.7734 15.0352 15.8477 14.2188 15.8594 12.9609ZM21.375 14.9453L20.1094 8.875H18.8945C18.5195 8.875 18.2344 8.98437 18.0742 9.37891L15.7422 14.9453H17.3906C17.3906 14.9453 17.6602 14.1953 17.7188 14.0352H19.7344C19.7812 14.25 19.9219 14.9453 19.9219 14.9453H21.375Z" fill="currentColor"/></svg>
    </span>
    <div class="vs-checkout-card__content vs-checkout-card__content--inline">
      <span class="vs-checkout-card__title">4111</span>
      <!-- CVV = the real Input component (outlined) — full standard structure.
           __stroke is out-of-flow in ALL variants (base rule in components-inputs.md),
           so it's inert here (outlined draws a full border) and adds no flex gap. -->
      <div class="vs-input vs-input--outlined vs-input--has-value">
        <div class="vs-input__field">
          <div class="vs-input__stroke"></div>
          <div class="vs-input__center">
            <span class="vs-input__label">CVV</span>
            <input class="vs-input__value" type="password" inputmode="numeric" maxlength="4" value="483" aria-label="Card security code">
          </div>
          <!-- Reveal toggle: swaps the input type password↔text (masked↔shown) + the icon slash↔open-eye. -->
          <button class="vs-input__trailing vs-cvv-toggle" type="button" aria-label="Show CVV" aria-pressed="false"
                  onclick="var f=this.closest('.vs-input__field').querySelector('.vs-input__value'),s=f.type==='password';f.type=s?'text':'password';this.setAttribute('aria-pressed',s);this.setAttribute('aria-label',s?'Hide CVV':'Show CVV');">
            <!-- iconEyeOff (slash) — registry glyph -->
            <svg class="vs-cvv-icon-off" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12.0001 9.67505C12.0501 9.67505 12.1001 9.68488 12.1601 9.69472L13.2001 8.67162C12.8201 8.5339 12.4201 8.4552 12.0101 8.4552C10.1201 8.4552 8.59009 9.93082 8.59009 11.7606C8.59009 12.1934 8.68009 12.5968 8.83009 12.9706L9.87009 11.9475C9.87009 11.8885 9.85009 11.8196 9.85009 11.7606C9.85009 10.6096 10.8201 9.67505 12.0101 9.67505H12.0001Z" fill="currentColor"/><path d="M12.0001 13.8362C11.9501 13.8362 11.9001 13.8264 11.8501 13.8165L10.8101 14.8396C11.1801 14.9773 11.5801 15.056 12.0001 15.056C13.8901 15.056 15.4201 13.5804 15.4201 11.7507C15.4201 11.3276 15.3301 10.9243 15.1801 10.5406L14.1401 11.5637C14.1401 11.6228 14.1601 11.6916 14.1601 11.7507C14.1601 12.9016 13.1901 13.8362 12.0001 13.8362V13.8362Z" fill="currentColor"/><path d="M20.52 10.5407C19.65 9.61595 18.67 8.79944 17.63 8.13049L16.72 9.0257C17.74 9.6553 18.72 10.4521 19.58 11.367C19.79 11.5834 19.79 11.9278 19.58 12.1442C17.42 14.4363 14.52 16.03 12.01 15.9906C11.34 16.0005 10.65 15.8923 9.94997 15.6955L8.96997 16.6596C9.98997 17.0236 11.02 17.2302 12.02 17.2105C14.93 17.2597 18.15 15.4889 20.53 12.9607C21.17 12.2721 21.17 11.2293 20.53 10.5407H20.52Z" fill="currentColor"/><path d="M9.09989 15.4101L10.0599 14.4657L10.9699 13.5705L13.8699 10.7177L14.7799 9.82244L16.0199 8.6026L16.9299 7.70739L17.7299 6.92039C17.9199 6.73348 17.8899 6.399 17.6699 6.18258C17.4499 5.96616 17.1099 5.93664 16.9199 6.12356L15.8499 7.17617L14.9099 8.10089L13.9499 9.04528L13.0399 9.94049L10.1399 12.7934L9.22989 13.6886L7.98989 14.9084L7.07989 15.8036L6.27989 16.5906C6.08989 16.7775 6.11989 17.112 6.33989 17.3284C6.55989 17.5449 6.89989 17.5744 7.08989 17.3875L8.14989 16.3447L9.08989 15.42L9.09989 15.4101Z" fill="currentColor"/><path d="M7.28 14.4855C6.26 13.8559 5.28 13.0591 4.42 12.1442C4.21 11.9278 4.21 11.5835 4.42 11.3671C6.58 9.0651 9.5 7.48126 11.99 7.52061H12.01C12.67 7.51078 13.36 7.61899 14.06 7.81574L15.04 6.85167C14.02 6.48768 12.99 6.28109 12 6.29093C9.09 6.25158 5.86 8.01249 3.48 10.5407C2.84 11.2293 2.84 12.2721 3.48 12.9607C4.35 13.8855 5.33 14.702 6.37 15.3709L7.28 14.4757V14.4855Z" fill="currentColor"/></svg>
            <!-- iconEyeView (OUTLINED open eye — NOT the filled iconEye) — registry glyph -->
            <svg class="vs-cvv-icon-on" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M11.999 6.00103C14.906 5.95743 18.1335 7.74487 20.5195 10.3204C21.16 11.0185 21.1599 12.0792 20.5176 12.7793C18.2106 15.272 15.121 17.0351 12.2832 17.0987H11.7334C8.87625 17.0349 5.78703 15.2715 3.48046 12.7774C2.83998 12.0793 2.84012 11.0185 3.48241 10.3184C5.86321 7.74568 9.09163 5.95737 11.999 6.00103ZM11.9883 7.24224C9.4996 7.20102 6.57894 8.81713 4.41894 11.1514C4.21173 11.3773 4.21243 11.7204 4.41796 11.9444C6.57567 14.2776 9.47864 15.8998 12.0088 15.8584C14.5177 15.8999 17.4221 14.2781 19.5801 11.9463C19.787 11.7206 19.7869 11.3779 19.582 11.1543C17.4169 8.81723 14.4972 7.20102 12.0088 7.24224H11.9883ZM11.999 8.19048C12.9066 8.19035 13.7773 8.54468 14.4189 9.17485C15.0605 9.80508 15.4204 10.6598 15.4199 11.5508C15.4193 13.4059 13.8875 14.9096 11.998 14.9092C10.1087 14.9088 8.57723 13.4048 8.57714 11.5499C8.57731 9.69469 10.1097 8.19055 11.999 8.19048ZM11.999 9.43169C10.8078 9.43176 9.84189 10.3803 9.84179 11.5499C9.84188 12.7191 10.8071 13.6676 11.998 13.668C13.1891 13.6682 14.1556 12.7201 14.1562 11.5508C14.1565 10.9889 13.929 10.4491 13.5244 10.0518C13.1199 9.65473 12.5712 9.43161 11.999 9.43169Z" fill="currentColor"/></svg>
          </button>
        </div>
      </div>
    </div>
    <span class="vs-checkout-card__chevron" aria-hidden="true"><svg viewBox="0 0 20 20" width="20" height="20"><path d="M7.5 4.5 13 10l-5.5 5.5" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
  </div>
</div>
```

> **Payment card is clickable.** Tapping the card changes / adds a card (`role="button"` here; an RN `Pressable` in production). The CVV `<input>` and its eye toggle are separate focusable controls that **stop propagation** so tapping them edits the CVV without triggering the card's change-card action. Notes: (1) the CVV composes the real Input with its full standard structure (incl. `__stroke`) — the `__stroke` is out-of-flow in all variants (base rule in `components-inputs.md`), so it's inert on outlined and adds no flex gap; (2) the lifted-label notch background must match the card, so the card overrides one token: `--vs-input-notch-bg: var(--vs-color-surface-bright)` — otherwise the input default (`surface-dim`) shows as a visible rectangle behind "CVV" (esp. in dark). Handled by the `.vs-checkout-card--payment .vs-input` rule.

**Header** (event summary, `--header`): no overline, no chevron, not a link.

```html
<article class="vs-checkout-card vs-checkout-card--header">
  <div class="vs-checkout-card__body">
    <div class="vs-checkout-card__content">
      <p class="vs-checkout-card__title">Billie Eilish</p>
      <p class="vs-checkout-card__line">Lower Level 128 · Row 14</p>
      <p class="vs-checkout-card__line">Sat Nov 22 · 7:00 PM · 2 Tickets</p>
      <p class="vs-checkout-card__line">Chase Center · San Francisco, CA</p>
    </div>
  </div>
</article>
```

**Billing-alert state** — append a trailing `__alert` row inside a navigation card (no leading control):

```html
<a class="vs-checkout-card" href="#edit-delivery">
  <span class="vs-checkout-card__overline">Delivery &amp; Contact</span>
  <div class="vs-checkout-card__body">
    <div class="vs-checkout-card__content">
      <p class="vs-checkout-card__title">Mobile Ticket</p>
      <p class="vs-checkout-card__line">test.user@gmail.com</p>
      <p class="vs-checkout-card__line">(415) 654-8977</p>
    </div>
    <span class="vs-checkout-card__chevron" aria-hidden="true"><svg viewBox="0 0 20 20" width="20" height="20"><path d="M7.5 4.5 13 10l-5.5 5.5" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
  </div>
  <div class="vs-checkout-card__alert">
    <!-- iconWarningCircle — registry glyph, rendered 20×20 -->
    <span class="vs-checkout-card__alert-icon" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 22 22" fill="none"><path d="M10.0833 13.75H11.9166V15.5833H10.0833V13.75ZM10.0833 6.41666H11.9166V11.9167H10.0833V6.41666ZM10.9908 1.83333C5.93081 1.83333 1.83331 5.93999 1.83331 11C1.83331 16.06 5.93081 20.1667 10.9908 20.1667C16.06 20.1667 20.1666 16.06 20.1666 11C20.1666 5.93999 16.06 1.83333 10.9908 1.83333ZM11 18.3333C6.94831 18.3333 3.66665 15.0517 3.66665 11C3.66665 6.94833 6.94831 3.66666 11 3.66666C15.0516 3.66666 18.3333 6.94833 18.3333 11C18.3333 15.0517 15.0516 18.3333 11 18.3333Z" fill="currentColor"/></svg></span>
    <span class="vs-checkout-card__alert-msg">Re-enter Billing Address</span>
  </div>
</a>
```

### Reference CSS (token-bound)

```css
/* ── Container — elevated surface-bright card ── */
.vs-checkout-card {
  display: block;
  box-sizing: border-box;
  width: 100%;                                   /* fluid */
  padding: var(--vs-space-md);                   /* 12 (Vince, June 25) */
  border-radius: var(--vs-radius-sm);            /* 8 */
  background: var(--vs-color-surface-bright);    /* white / #242947 */
  box-shadow: var(--vs-elev-1);
  color: var(--vs-color-on-surface);             /* content ink (theme-flips) */
  text-decoration: none;
  transition: background-color var(--vs-duration-fast) var(--vs-ease-standard);
}
/* Whole-card tap (navigation cards are <a>) */
.vs-checkout-card[href]:active { background: var(--vs-color-surface-container-low); }
.vs-checkout-card[href]:focus-visible { outline: 2px solid var(--vs-color-primary); outline-offset: 2px; }

/* ── Overline ── */
.vs-checkout-card__overline {
  display: block;
  margin-bottom: var(--vs-space-sm);             /* 8 */
  font-size: var(--t-detail-size);               /* 12 */
  font-weight: var(--t-detail-w-bold);           /* 700 */
  letter-spacing: var(--t-detail-caps-ls);
  line-height: var(--t-detail-caps-lh);
  text-transform: var(--t-detail-caps-tt);       /* uppercase */
  color: var(--vs-color-on-surface-2);
}

/* ── Body row ── */
.vs-checkout-card__body {
  display: flex;
  align-items: center;
  gap: var(--vs-space-md);                        /* 12 — leading → content */
}
.vs-checkout-card__leading { flex: none; display: inline-flex; align-items: center; color: var(--vs-color-on-surface); }
.vs-checkout-card__leading svg { display: block; }
.vs-checkout-card__content { flex: 1 1 auto; min-width: 0; }
.vs-checkout-card__content--inline { display: flex; align-items: center; gap: var(--vs-space-md); }

.vs-checkout-card__title {
  margin: 0;
  font-size: var(--t-body-size);                  /* 16 */
  font-weight: var(--t-body-w);                   /* 400 */
  line-height: var(--t-body-lh);
  letter-spacing: var(--t-body-ls);
  color: var(--vs-color-on-surface);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.vs-checkout-card__line {
  margin: 0;
  font-size: var(--t-body-size);                  /* 16 — summary content */
  font-weight: var(--t-body-w);
  line-height: var(--t-body-lh);
  letter-spacing: var(--t-body-ls);
  color: var(--vs-color-on-surface);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}

/* ── Chevron ── */
.vs-checkout-card__chevron { flex: none; width: 20px; height: 20px; display: inline-flex; align-items: center; justify-content: center; color: var(--vs-color-on-surface); }
.vs-checkout-card__chevron svg { display: block; }

/* ── Header variant — content-only event summary: Body 16 Bold title, Body 16 Regular lines ── */
.vs-checkout-card--header .vs-checkout-card__title { font-weight: var(--t-body-w-bold); letter-spacing: var(--t-body-ls-bold); white-space: normal; }
.vs-checkout-card--header .vs-checkout-card__line  { white-space: normal; }   /* stays Body 16 Regular (base) */
.vs-checkout-card--header .vs-checkout-card__content > * + * { margin-top: var(--vs-space-2xs); }   /* 2 — tight line stack */

/* ── Payment card: clickable (change/add card) + CVV = the REAL Input component ──
   Compose the outlined field from components-inputs.md (floating "CVV" __label +
   masked __value + __trailing eye-off). This component only: (a) makes the card
   clickable, (b) width-constrains the field, (c) matches the label notch to the card. ── */
.vs-checkout-card--payment { cursor: pointer; }
/* card press state is suppressed while the CVV input/eye is active → the two are separate taps */
.vs-checkout-card--payment:active:not(:has(.vs-input :active)) { background: var(--vs-color-surface-container-low); }
.vs-checkout-card--payment:focus-visible { outline: 2px solid var(--vs-color-primary); outline-offset: 2px; }
.vs-checkout-card--payment .vs-input {
  flex: none; width: 100px; cursor: auto;             /* source CVV field 99w × 63h; field is its own control */
  --vs-input-notch-bg: var(--vs-color-surface-bright); /* notch = card color, not the input default surface-dim */
}
/* CVV reveal toggle: eye ink = on-surface (navy / WHITE in dark); tap swaps masked↔shown + slash↔open-eye */
.vs-checkout-card--payment .vs-input__trailing { color: var(--vs-color-on-surface); }
.vs-cvv-toggle .vs-cvv-icon-on { display: none; }
.vs-cvv-toggle[aria-pressed="true"] .vs-cvv-icon-off { display: none; }
.vs-cvv-toggle[aria-pressed="true"] .vs-cvv-icon-on { display: block; }

/* ── Inline alert (billing) — warning row ── */
.vs-checkout-card__alert {
  display: flex; align-items: center; gap: var(--vs-space-sm);   /* 8 */
  margin-top: var(--vs-space-md);                 /* 12 */
  color: var(--vs-color-warning-line);            /* #D54700 / #FCD72D — theme-flips */
}
.vs-checkout-card__alert-icon { flex: none; display: inline-flex; }
.vs-checkout-card__alert-icon svg { display: block; width: 20px; height: 20px; }
.vs-checkout-card__alert-msg {
  font-size: var(--t-minor-size); font-weight: var(--t-minor-w-med); line-height: var(--t-minor-lh); letter-spacing: var(--t-minor-ls-med);
}

/* Dark values resolve via [data-theme="dark"] — no theme-specific color here. */
```

## 10. Accessibility

- **Whole-card tap.** Navigation cards (Delivery / Insurance / Savings) render as `<a>` (or `<button role="link">`) wrapping the content; the chevron is the affordance, the whole card is the hit area. `:focus-visible` shows a token-bound outline. The `--header` card is static (no link). **Payment is a `<div>`** because it contains the editable CVV `<input>` — its surface taps (RN `Pressable`) to change/select the saved card, and the CVV input is separately focusable (no nested-interactive).
- **Pressed feedback.** `:active` swaps to `--vs-color-surface-container-low` (no scale). Mobile uses press/release.
- **Text overflow.** Summary lines truncate with ellipsis (don't shrink type). Header lines wrap.
- **Alert state.** The billing-alert is conveyed by `iconWarningCircle` **and** the `--vs-color-warning-line` ink (color-independent) — a warning row beneath the content, no leading control.
- **Theme.** Renders once; light/dark resolve via `[data-theme]`. Dark contrast is judged against the raised card surface (`#242947`), not the page canvas.
- **Reduced motion.** The only motion is the press `background-color` transition (`--vs-duration-fast`) — no movement or scale; nothing further to disable.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots, and variant selection from §4 (navigation · `--payment` · `--header`, plus the opt-in billing-alert state from §5).
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions, or copy-case rules — unless the task input directly specifies the change.
> **Icons:** registry SVGs from `assets/icons/` only, inlined complete and unmodified (`iconCardVisa`, `iconCardAmex`, `iconWarningCircle`, `iconEyeOff`, `iconEyeView`); `iconCardAmex` is a full-color brand mark — **never recolored**. The nav chevron is the component-local FA *chevron-right* path in §9 — never redraw or substitute it. The CVV is the real `.vs-input` — never mint `vs-checkout-card__cvv-*` classes.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Decisions log — Resolved (Vince, June 25 2026)

1. **Padding → 12px** (`--vs-space-md`); card-to-card gap is also 12 (set by the screen).
2. **Header title = Body 16 Bold**, details = Body 16 Regular (`--header` variant).
3. **CVV = editable masked `<input>`** with `iconEyeOff` reveal; the Payment card itself (a `<div>`) taps to change/select the saved card.
4. **No checkbox** — the Delivery & Contact card never carries a checkbox in any state; the billing-alert is the warning row alone.

No open items remain on this component.

---

## Superseded values (footnote — never build from this section)

- **Anatomy sketch "padding 16"** — a stale pre-decision annotation in the v1.0 anatomy diagram; padding was resolved to **12** (`--vs-space-md`, Vince June 25 2026) everywhere else in the spec and in the shipped contact sheet. Corrected to 12 in §2 during the Phase-2 restructure (July 6 2026).
