# Screen — Checkout 2.0 (App)

**Platform:** APP · **Status:** SOLIDIFIED — v1.0 (June 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Screens → **Checkout 2.0 — Full Screen** (component breakouts: **Checkout Card · variants & states** + **Sticky Button — Checkout / Order Summary**)

> Screens are COMPOSITIONS — they assemble existing components and fill their dynamic slots. A screen spec introduces new primitives only when explicitly flagged as screen-local.

Checkout 2.0 is the **order-review screen**: the shopper confirms event, payment, delivery, insurance, and savings, sees the running **total**, and taps **Place Order**. It is a **composition**, not a new component — chrome reuses the App Bar, the summary rows are **Checkout Cards**, and the footer is the **Checkout Bar** (Sticky Button order-summary variant). This doc is the assembly blueprint: what stacks where, which component each region is, and the screen-only scaffold that glues them together.

**Reuse rule:** This screen mints **no** component styling. The only new CSS it owns is layout scaffolding (`.vs-checkout`, `.vs-checkout__scroll`, `.vs-checkout__hero`/`__zoom`/`__dots`) and a handful of screen-scoped overrides (full-bleed flat App Bar, top-band surface). All visual primitives — App Bar, Checkout Card, Checkout Bar, Button, status bar — live in their own specs and are not re-specified here.

---

## 1. Composition manifest

| # | Region (top → bottom) | Component | Spec | Variant / modifiers | Slots filled |
|---|---|---|---|---|---|
| 1 | **Native status bar** | `.vs-statusbar` | screen-local (§2) — markup shared with the Production Page (`screen-production-page.md`) | — | Time "9:41" + signal/wifi/battery inline SVGs (`currentColor`, theme-flip) — static demo chrome |
| 2 | **App Bar** | App Bar | `components-app-bar.md` | **Default 3-slot config:** left `__spacer` · centered single-line `__title` · right **close** icon-button (FA *xmark*). Full-width + flat (App Bar default — no `--preview` chrome); background overridden to the page canvas (§3). | `__title` authored "Checkout" → renders "CHECKOUT" (caps applied by token, never typed); close `aria-label="Close"` |
| 3 | **Hero** | `.vs-checkout__hero` | screen-local (§2) | — | **Seat-view** image (343 × 135) `shared/assets/images/UpperBox322_322.jpeg` · **Zoom** pill (bottom-right, FA *magnifying-glass-plus*) · 3-dot carousel indicator below. Interactive zoom/swipe deferred. |
| 4 | **Event header** | Checkout Card | `components-checkout-card.md` | `--header` — content-only summary: no overline, no chevron, not tappable | `__title` "Billie Eilish" · `__line` × 3 (seat · date/time/qty · venue/city) |
| 5 | **Payment** | Checkout Card | `components-checkout-card.md` | `--payment` | `__leading` `iconCardVisa` · `__title` masked last-4 "4111" · CVV `__value` (real `.vs-input --outlined`, eye reveal `iconEyeOff` ↔ `iconEyeView`) |
| 6 | **Delivery & Contact** | Checkout Card | `components-checkout-card.md` | default (navigation) · optional **billing-alert** state (warning row only, no checkbox) when billing needs re-entry | `__overline` "Delivery & Contact" · `__title` "Mobile Ticket" · `__line` email + phone · (`__alert-msg` "Re-enter Billing Address") |
| 7 | **Insurance** | Checkout Card | `components-checkout-card.md` | default (navigation), single-line | `__overline` "Insurance" · `__title` "Browse Ticket Insurance Offers" |
| 8 | **Savings** | Checkout Card | `components-checkout-card.md` | default (navigation), single-line | `__overline` "Savings" · `__title` "Add Promo, Gift Card or Reward" |
| 9 | **Checkout Bar** | Sticky Button → Checkout / Order-Summary variant (`.vs-checkout-bar`) | `components-buttons.md` § Compositions — Sticky Button & Checkout Bar | Fixed footer, `flex:none`, `--vs-elev-3` | Total "$525.80" · "Fees Incl." · struck was-price "$535.80 USD" · **"You Saved $10.00"** · CTA "Place Order" (Large Contained Button) |

Cards 4–8 scroll on the **page canvas** (`--vs-color-surface-variant` = `#EFEFF6` / `#04092C`); each card is `--vs-color-surface-bright` (white / `#242947`) + `--vs-elev-1`, separated by 12px gaps, inset 16px.

### Composition / reuse map

```
Checkout 2.0
├─ .vs-statusbar ............... screen-local (time + OS glyphs)
├─ .vs-app-bar ................. App Bar (spacer · "CHECKOUT" centered · close icon-btn)
├─ .vs-checkout__scroll ........ scrolling summary
│  ├─ .vs-checkout__hero ....... event image asset + Zoom pill + dots
│  ├─ .vs-checkout-card--header  event summary (Billie Eilish · seat · date · venue)
│  ├─ .vs-checkout-card--payment iconCardVisa · last-4 · CVV mini-field (iconEyeOff)
│  ├─ .vs-checkout-card ........ Delivery & Contact (opt. billing-alert: iconWarningCircle warning row, no checkbox)
│  ├─ .vs-checkout-card ........ Insurance
│  └─ .vs-checkout-card ........ Savings
└─ .vs-checkout-bar ............ order summary (Total · Fees · was/saved) + Place Order (.vs-btn--lg --contained)
```

## 2. Screen-local elements

Everything in this section is **screen-local** — scoped to `.vs-checkout`, not a system component. (The status bar already recurs on the other app screens — promotion candidate, flagged in the audit findings.)

### 2.1 Scaffold — `.vs-checkout`

A fixed **375 × 812** device frame, `display:flex; flex-direction:column`. The status bar + App Bar are `flex:none` (top), the summary content **scrolls** in the middle, and the **Checkout Bar is `flex:none`** at the bottom. The frame background is the **canvas** token so the bright cards read against it.

```css
.vs-checkout {
  width: 375px; max-width: 100%; margin: 0 auto;
  background: var(--vs-color-surface-variant);     /* page canvas: #EFEFF6 / #04092C */
  border: 1px solid var(--vs-color-outline);
  border-radius: var(--vs-radius-lg); overflow: hidden;
  display: flex; flex-direction: column;
  height: 812px;
}
.vs-checkout > .vs-statusbar,
.vs-checkout > .vs-app-bar,
.vs-checkout > .vs-checkout-bar { flex: none; }
.vs-checkout__scroll { flex: 1 1 auto; min-height: 0; overflow-y: auto;
  display: flex; flex-direction: column; gap: var(--vs-space-md);   /* 12 */
  padding: var(--vs-space-lg); }                                     /* 16 gutters */
```

### 2.2 Native status bar — `.vs-statusbar`

Reused from the screen system (same markup as the Production Page, `screen-production-page.md`): time (Minor 14 Bold) + signal/wifi/battery inline SVGs (`currentColor`, theme-flip). It carries `--vs-color-surface-variant` (the page-canvas color, matching the App Bar) so the whole top reads as one continuous full-width surface with the page.

### 2.3 Hero — `.vs-checkout__hero`

The hero is a **seat-view** image carousel with a Zoom affordance. On this screen it is the seat-view asset (`shared/assets/images/UpperBox322_322.jpeg`, 1920×1440) in a **343 × 135** frame (source dims; full content width × 135, `object-fit: cover`) — interactive swipe/zoom is deferred.

```css
.vs-checkout__hero { position: relative; flex: none; height: 135px;   /* flex:none + explicit height so the <img> can't be collapsed by the flex column */
  border-radius: var(--vs-radius-sm); overflow: hidden; }
.vs-checkout__hero img { display: block; width: 100%; height: 100%; object-fit: cover; }   /* fills the 343×135 frame */
/* 2px stroke, INSET, painted ON TOP of the image so the image never clips it */
.vs-checkout__hero::after { content: ""; position: absolute; inset: 0; border-radius: inherit;
  box-shadow: inset 0 0 0 2px var(--vs-color-primary); pointer-events: none; }
/* Zoom — translucent pill (bottom-right, hug 93×28). NO frosting/blur.
   pad 2 (top/btm) · 12 (sides) · radius 4 · white@50 / navy@50 fill · icon 24 · label Body-16 medium */
.vs-checkout__zoom { position: absolute; right: var(--vs-space-sm); bottom: var(--vs-space-sm);
  display: inline-flex; align-items: center; gap: var(--vs-space-xs);
  padding: var(--vs-space-2xs) var(--vs-space-md); border-radius: var(--vs-radius-xs);
  background: var(--vs-white-50); color: var(--vs-color-on-surface);
  font-size: var(--t-body-size); font-weight: var(--t-body-w-med); line-height: var(--t-body-lh); }
[data-theme="dark"] .vs-checkout__zoom { background: var(--vs-dark-50); }
.vs-checkout__zoom svg { width: 24px; height: 24px; flex: none; }
.vs-checkout__dots { display: flex; justify-content: center; gap: var(--vs-space-xs); }
.vs-checkout__dot { width: 6px; height: 6px; border-radius: var(--vs-radius-full); background: var(--vs-color-on-surface-4); }  /* 6px component-locked dot */
.vs-checkout__dot--active { background: var(--vs-color-primary); }
```

- **Hero stroke** — a **2px** Cobalt stroke, **inset** (inside the frame) and painted **on top of the image** via a `::after` overlay + `inset` box-shadow, so the image never clips or covers it. Source draws it as a 1px `#5D50CB` line → 2px `--vs-color-primary` (Indigo→Cobalt rebrand). **Kept (Vince, June 25).**
- **Zoom pill** — bottom-right, **hug 93 × 28** (pad 2 top/btm · 12 sides), **radius 4** (`--vs-radius-xs`), **no frosting/blur**. Fill `--vs-white-50` (light) / `--vs-dark-50` (dark), ink `--vs-color-on-surface` (#04092C / #FFFFFF). FA *magnifying-glass-plus* **24px** + "Zoom" **Body 16 medium**.
- **Dots** — 3-dot carousel indicator; active dot = `--vs-color-primary`, inactive = `--vs-color-on-surface-4`. The dot diameter (6px) is a component-locked raw value.
- **Glyphs** — the App Bar close (FA *xmark*) and the Zoom magnifier-plus are inlined complete in the demo (no FA kit there); the close-glyph reconciliation is recorded in `icons.md` (decisions log, 2026-06-25). The Visa mark is the registry `iconCardVisa` (= FA *cc-visa*). Never redraw or substitute these paths.

## 3. Layout & chrome rules

- **Canvas** = `--vs-color-surface-variant` (`#EFEFF6` / `#04092C`) — the page canvas the bright cards lift off. Cards/bar = `--vs-color-surface-bright`.
- **Full-width page header.** The status bar + App Bar are full-width and flat (App Bar default — no `--preview` chrome, so no width/shape/shadow override is needed). This screen overrides **only** the `background`. Principle: **the page header = the page canvas.**

| Screen-scoped override | Reason |
|---|---|
| `.vs-checkout > .vs-statusbar, .vs-checkout .vs-app-bar { background: var(--vs-color-surface-variant); }` | The status bar + App Bar take the **page-canvas** color (`--vs-color-surface-variant` = `#EFEFF6` / `#04092C`) so the header reads as one continuous surface with the page — no distinct white band. |
| `.vs-checkout .vs-app-bar__title { text-align:center; }` | "CHECKOUT" is centered between the left spacer and the right close button (the default centered-title behavior). |

- **Scroll & stacking.** Only `.vs-checkout__scroll` scrolls; the Checkout Bar is pinned by the flex column (`flex:none`) — no `--vs-z-*` tokens are needed; `--vs-elev-3` floats the bar above the scroll (cards sit on `--vs-elev-1`). In RN the bar is `position:sticky`/fixed above the safe-area inset.
- **Dynamic theme.** The whole screen renders once and follows `[data-theme]`. Canvas `#EFEFF6`→`#04092C`, cards/top-band `#FFFFFF`→`#242947`. Dark contrast is judged against the raised card surface (`#242947`), not the canvas.
- **Inverting-gray.** Overline + Fees + struck-price use `--vs-color-on-surface-2` (`#474B5E` light); the dark source is `#D3D3DC` (gray-200) while on-surface-2 resolves to white-70 — close; add a scoped override only if the visual pass flags it. **Open (visual pass):** overline dark inverting-gray (on-surface-2 white-70 vs source `#D3D3DC`).
- **Targets & a11y.** App Bar close = 48 tap / 32 glyph; cards are full-row taps; the info + zoom controls have `aria-label`s.
- **Token summary.** Canvas + page header `--vs-color-surface-variant` (one continuous surface) · cards/bar `--vs-color-surface-bright` · ink `--vs-color-on-surface` / `-on-surface-2` · savings `--vs-color-on-success-container` · billing alert `--vs-color-warning-line` · CTA + hero frame + active dot `--vs-color-primary` · spacing `--vs-space-*` (16 gutters, 12 gaps) · radii `--vs-radius-*` (frame/hero/cards `sm`/`lg`, pill `full`) · type `--t-*` · elevation `--vs-elev-1` (cards) / `--vs-elev-3` (bar). The single component-locked raw value is the **6px carousel dot**.

## 4. Data contract

**Data semantics — page data, never invented.** Total / fees / was-price / savings are bound at runtime; savings uses `--vs-color-on-success-container`, the billing alert uses `--vs-color-warning-line`. **Checkout has no Deal Score** — none is placed (score→tier logic in `deal-score.md` is not consumed by this screen).

| Data | Demo value (contact sheet) | Source / rule |
|---|---|---|
| Event summary | Billie Eilish · Lower Level 128 · Row 14 · Sat Nov 22 · 7:00 PM · 2 Tickets · Chase Center · San Francisco, CA | Order page data, verbatim — fills the `--header` Checkout Card §7 slots |
| Card on file | Visa (registry `iconCardVisa`) · last-4 "4111" · CVV masked | Payment page data; card-brand glyph from the registry family only (`iconCardVisa` / `iconCardAmex`) |
| Contact | test.user@gmail.com · (415) 654-8977 · Mobile Ticket | Delivery page data, verbatim |
| Order summary | Total $525.80 · Fees Incl. · was $535.80 USD · You Saved $10.00 | Runtime totals — never fabricated; savings line renders only when a saving exists |
| Billing alert | "Re-enter Billing Address" | Needs-attention page data — opt-in state, absent on the default screen |
| Hero image | `shared/assets/images/UpperBox322_322.jpeg` (seat view) | A **venue seat-view photo**, not performer imagery — `performer-images.md` routing does not apply here. Any performer asset elsewhere always routes through that catalog. |

## 5. Reference markup

Assembly-order skeleton — component blocks are **referenced, not restated** (full markup: Checkout Card §9 in `components-checkout-card.md`; Checkout Bar in `components-buttons.md` § Compositions; App Bar in `components-app-bar.md` §9).

```html
<div class="vs-checkout">                                        <!-- 375×812 scaffold (§2.1) -->

  <div class="vs-statusbar" aria-hidden="true">…</div>           <!-- §2.2 — markup shared with screen-production-page.md -->

  <header class="vs-app-bar">                                    <!-- components-app-bar.md — default 3-slot -->
    <span class="vs-app-bar__spacer" aria-hidden="true"></span>
    <div class="vs-app-bar__title">Checkout</div>                <!-- caps applied by token → CHECKOUT -->
    <button class="vs-app-bar__icon-btn" aria-label="Close">…</button>  <!-- FA xmark — icons.md decisions log -->
  </header>

  <div class="vs-checkout__scroll">

    <div class="vs-checkout__hero">                              <!-- §2.3 — seat-view image + Zoom -->
      <img src="shared/assets/images/UpperBox322_322.jpeg"
           alt="Seat view from your section — Billie Eilish at Chase Center">
      <button class="vs-checkout__zoom" type="button" aria-label="Zoom event image">…Zoom</button>
    </div>
    <div class="vs-checkout__dots" aria-hidden="true">
      <span class="vs-checkout__dot vs-checkout__dot--active"></span>
      <span class="vs-checkout__dot"></span>
      <span class="vs-checkout__dot"></span>
    </div>

    <!-- Checkout Cards — components-checkout-card.md §9 -->
    <article class="vs-checkout-card vs-checkout-card--header">…</article>          <!-- event summary -->
    <div class="vs-checkout-card vs-checkout-card--payment" role="button" tabindex="0">…</div>  <!-- Visa · 4111 · CVV -->
    <a class="vs-checkout-card" href="#edit-delivery">…</a>                          <!-- Delivery & Contact (opt. billing-alert) -->
    <a class="vs-checkout-card" href="#edit-insurance">…</a>                         <!-- Insurance -->
    <a class="vs-checkout-card" href="#edit-savings">…</a>                           <!-- Savings -->

  </div>

  <!-- Checkout Bar — components-buttons.md § Compositions (order summary + Place Order) -->
  <div class="vs-checkout-bar">…</div>

</div>
```

## 6. Anti-drift contract

> **You may change:** slot content (§1 rightmost column) with real page data.
> **You may NOT change:** the composition (region order, §1), component variants, or any component's internals — component fixes happen in the component's own spec, never patched at the screen level (base owns shared behavior). Screen-local values in §2 (375×812 scaffold, hero 343×135 + 2px Cobalt inset stroke, Zoom pill metrics, 6px dots) and the §3 overrides are locked unless the task input directly specifies the change.
> **Icons:** registry SVGs from `assets/icons/` only, inlined complete and unmodified (`iconCardVisa`, `iconCardAmex`, `iconWarningCircle`, `iconEyeOff`, `iconEyeView`); the App Bar close (FA *xmark*) and Zoom (FA *magnifying-glass-plus*) are the screen's component-local paths — never redraw or substitute them.
> **Email/marketing use:** this screen may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-06-25 | **Resolved (Vince):** Checkout Card padding = **12**; card gap = **12**; CVV = **editable input** + the Payment card surface taps to change/select the card; header title = **Body 16 Bold** / details Body 16 Regular; **no** billing checkbox; **page header full-width** on `--vs-color-surface-variant` (matches the page canvas — one continuous surface); hero = **seat-view** image (343×135, `flex:none` so it can't collapse); hero **2px Cobalt stroke KEPT**; CVV eye ink = on-surface (white in dark) + working reveal toggle. | Checkout 2.0 review pass. Card-level items also recorded in `components-checkout-card.md`. |
| 2026-06-25 | App Bar close uses FA *xmark* — the source trailing artwork was a magnifier-with-slash, not a clean X (glyph misidentified). | Standard close vocabulary; reconciliation prose lives in `icons.md` (decisions log). |
| 2026-06-25 | Canvas = `--vs-color-surface-variant`; dark re-themed `#211A58` → `#04092C` (zero prior consumers). | Neutral checkout canvas; savings = `on-success-container`, alert = `warning-line`, **no Deal Score** on Checkout. |

**Open (visual pass):** overline dark inverting-gray (on-surface-2 white-70 vs source `#D3D3DC`) — see §3.

---

## Superseded values (footnote — never build from this section)

- **Hero "1px Cobalt frame"** (v1.0 anatomy table, June 2026) — a stale annotation; the shipped stroke is **2px** `--vs-color-primary`, inset, painted on top of the image (source drew 1px `#5D50CB`; upgraded 2px Cobalt in the Indigo→Cobalt rebrand, **kept** by Vince June 25 2026). Corrected to 2px everywhere else in this spec + the shipped contact sheet. Moved here during the Phase-2 restructure (July 6 2026).
