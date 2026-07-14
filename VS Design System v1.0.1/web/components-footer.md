# Footer (Web)

**Platform:** WEB · **Category:** Components (page chrome — end-of-page surface)
**Status:** SOLIDIFIED — v1.1 (May 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-web-contact-sheet.html` → Footer tab → Site Footer — Desktop · Site Footer — Tablet & Mobile
**Composes:** Canonical logo assets via `shared/logos.md` — wordmark-only white raster (`assets/logos/Wordmark White/vs-wordmark-white.png`) + brandmark accent (`assets/logos/logo-mark.svg`) · caps + link type-variant groups from `vs-type-tokens.css`
**Composed by:** Every product page (end-of-page chrome); bookends the Top App Bar (`components-navigation.md`)

> The persistent end-of-page surface. It carries the VS lockup, four link columns of utility / company / services / shop links, the legal row (copyright + policy links), and a brandmark gradient accent. It is NOT a general navigation component — top-of-page chrome is the Top App Bar (`components-navigation.md`) — and it is never rendered in a degraded inline form (see §1).

> All values use VS design tokens. No hardcoded hex, raw pixels, or inline shadows in component code. The brandmark gradient triangle is the **only** gradient permitted in this component, and it is used as an accent — never as a fill, overlay, or spotlight on top of solid content.

---

## 1. Purpose & where used

The footer is the persistent end-of-page surface. It carries the VS lockup, four link columns of utility / company / services / shop links, the legal row (copyright + policy links), and a brandmark gradient accent. It anchors the dark navy chrome of the product so that header and footer feel like a continuous frame.

The footer renders on **every product page** unless the page is a focused flow that intentionally minimizes chrome (checkout, ticket detail modal, full-screen seat map). For those exceptions, omit the footer entirely — do not render a degraded version inline.

## 2. Anatomy

Class map (full CSS in §9):

| Part | Class | Notes |
|---|---|---|
| Surface | `.vs-footer` | `--vs-color-surface-dark`, `overflow: hidden` (contains accent bleed) |
| Accent | `.vs-footer__accent` | inline brandmark SVG, absolute top-right, bleeds off the corner (§3.5) |
| Content grid | `.vs-footer__inner` | max-width `--vs-bp-xl`, `z-index: 1` above the accent |
| Brand cell / lockup | `.vs-footer__brandmark-cell` / `.vs-footer__brandmark` | wordmark-only white `<img>`, sized via `--vs-logo-height` |
| Link column | `<nav aria-labelledby>` → `.vs-footer__column-heading` + `.vs-footer__list` | one `<nav>` per column |
| Link | `.vs-footer__link` | `minor` role at rest; underline on hover only |
| Legal row | `.vs-footer__legal` + `.vs-footer__legal-links` | below the divider; copyright + policy links |

### 2.1 Desktop (≥ 1024px) — wide layout

```
┌──────────────────────────────────────────────────────────────────────────┐
│                                                                          │
│  [logo]   CONNECT       OUR COMPANY     OUR SERVICES     SHOP            │
│           Contact Us    About Us        Affiliate        Gift Cards      │
│           Event News    Buyer Guarantee Fan Forecast™    Refer a Friend  │
│           Facebook      Careers         Partners         Rewards         │
│           Instagram     Press           Sell Tickets     Vivid Seats App │
│           Twitter       Investors                                        │
│                                                                          │
│  ──────────────────────────────────────────────────────────────────  ◣◤  │  ← gradient
│                                                                      ◢◣  │    triangle
│  ©2026 Vivid Seats LLC.            Accessibility · Privacy · Site …  ◢◤  │    accent
│                                                                          │
└──────────────────────────────────────────────────────────────────────────┘
```

The gradient triangle anchors the **top-right** of the footer and bleeds to the right edge. It is purely brand — no copy overlays it.

### 2.2 Tablet (480 – 1023px) — 2-column

```
┌────────────────────────────────────────────────┐
│  [logo]                                        │
│                                              ◣◤│
│  CONNECT             OUR COMPANY             ◢◣│
│  Contact Us          About Us                ◢◤│
│  Event News          Buyer Guarantee           │
│  Facebook            Careers                   │
│  Instagram           Press                     │
│  Twitter             Investors                 │
│                                                │
│  OUR SERVICES        SHOP                      │
│  Affiliate Program   Gift Cards                │
│  Fan Forecast™       Refer a Friend            │
│  Partners            Rewards                   │
│  Sell Tickets        Vivid Seats App           │
│                                                │
│  ──────────────────────────────────────        │
│  Accessibility · Privacy Policy and Rights     │
│  Site Map · Terms of Use                       │
│  ©2026 Vivid Seats LLC. All Rights Reserved.   │
└────────────────────────────────────────────────┘
```

### 2.3 Mobile (< 480px) — stacked

```
┌──────────────────────────────┐
│  [logo]                      │
│                            ◣◤│
│                            ◢◣│
│                            ◢◤│
│  CONNECT                     │
│  Contact Us                  │
│  Event News                  │
│  Facebook                    │
│  Instagram                   │
│  Twitter                     │
│                              │
│  OUR COMPANY                 │
│  …                           │
│                              │
│  OUR SERVICES                │
│  …                           │
│                              │
│  SHOP                        │
│  …                           │
│  ──────────────────────────  │
│  Site Map                    │
│  Accessibility               │
│  Privacy Policy              │
│  Terms of Use                │
│  Do Not Sell or Share        │
│  Privacy Preferences         │
│                              │
│  ©2026 Vivid Seats LLC.      │
│  All Rights Reserved.        │
└──────────────────────────────┘
```

The accent triangle reappears at the top-right of the footer surface across all breakpoints. Each link column collapses to a single stacked block; legal links become a vertical list above the copyright.

## 3. Dimensions & tokens

### 3.1 Sizing

| Property | Desktop | Tablet | Mobile |
|---|---|---|---|
| Footer top padding | `--vs-space-3xl` (40px) | `--vs-space-2xl` (32px) | `--vs-space-2xl` (32px) |
| Footer bottom padding | `--vs-space-2xl` (32px) | `--vs-space-xl` (24px) | `--vs-space-xl` (24px) |
| Horizontal padding | `--vs-space-2xl` (32px) | `--vs-space-xl` (24px) | `--vs-space-lg` (16px) |
| Max content width | `--vs-bp-xl` (1440px) — centered | full | full |
| Logo height | 32px (`--vs-logo-height`) | 32px | 32px |
| Logo clear-space | `--vs-logo-clearspace` (16px) below + right | same | same |
| Column gap (between link cols) | `--vs-space-2xl` (32px) | `--vs-space-xl` (24px) | n/a (stacked) |
| Row gap (logo to columns) | `--vs-space-3xl` (40px) | `--vs-space-2xl` (32px) | `--vs-space-2xl` (32px) |
| Row gap (columns to legal) | `--vs-space-2xl` (32px) | `--vs-space-xl` (24px) | `--vs-space-xl` (24px) |
| Row gap (links within a column) | `--vs-space-md` (12px) | `--vs-space-md` (12px) | `--vs-space-md` (12px) |
| Divider above legal row | `1px solid --vs-color-surface-dark-dim` | same | same |
| Padding above divider | `--vs-space-xl` (24px) | `--vs-space-lg` (16px) | `--vs-space-lg` (16px) |
| Accent triangle width | ~160px | ~120px | ~80px |
| Accent triangle position | top-right; bleeds 24px past right edge | top-right; flush | top-right; flush |

Component-scoped variable: `--vs-logo-height: 32px` is declared on `.vs-footer` itself (see §9 CSS) — a scoped lockup-height variable, constant across all breakpoints, not a global token. `--vs-logo-clearspace` (16px) appears in the table above but is not yet bound anywhere in the §9 Reference CSS.

### 3.2 Color & focus tokens

| Property | Token | Value |
|---|---|---|
| Surface | `--vs-color-surface-dark` | `#04092C` |
| On-surface (link default) | `--vs-color-on-surface-dark` | `#FFFFFF` |
| On-surface (column heading) | `--vs-color-on-surface-dark` | `#FFFFFF` (uppercase, medium) |
| On-surface (legal links) | `--vs-color-on-surface-dark-2` | `rgba(255,255,255,0.70)` |
| On-surface (copyright) | `--vs-color-on-surface-dark-2` | `rgba(255,255,255,0.70)` |
| Hover link | `--vs-color-on-surface-dark` + `text-decoration: underline` | — |
| Focus ring | `--vs-focus-ring-color-on-dark` | `#FFFFFF` |
| Divider | `--vs-color-surface-dark-dim` | `#211A58` |
| Z-index | none — flows in normal order | — |

**Header parity:** the footer uses the same surface/on-surface tokens as the Top App Bar so the page is bookended by matching chrome.

### 3.3 Type map

The footer is a high-density chrome surface. Two type variants from the type system carry the load: the **caps variant** of `detail` for column headings and the **link variant** of `minor` for hover states.

| Element | Role | Token stack | Treatment |
|---|---|---|---|
| Column heading (e.g., "CONNECT") | `detail` (bold + caps variant) | `--t-detail-size` · `--t-detail-caps-tt` · `--t-detail-caps-ls` · `--t-detail-caps-lh` · `--t-detail-w-bold` (700) | Bold + uppercase via the role-bound bold weight token and the caps `tt` token. Caps tracking and compressed line-height come from the type system. Never `text-transform: uppercase` hardcoded; never `font-weight: 700` hardcoded. |
| Link text — at rest | `minor` (base) | `--t-minor-size` · `--t-minor-w` · `--t-minor-lh` · `--t-minor-ls` | No underline at rest. Density rule. |
| Link text — hover | `minor` (link variant) | `--t-minor-link-td` · `--t-minor-link-tdt` · `--t-minor-link-tdo` · `--t-minor-link-tdsi` | Underline appears with proper thickness, offset, and skip-ink — all token-bound. Never `text-decoration: underline;` alone. |
| Link text — focus-visible | `minor` + focus-ring tokens | `--vs-focus-ring-color-on-dark` · `--vs-focus-ring-width` · `--vs-focus-ring-style` | Outline 2px solid white, 2px offset, radius `--vs-radius-2xs` |
| Legal link | `minor` (base) | same as link at rest | Color shifts to `--vs-color-on-surface-dark-2` (70% white) — passes 4.5:1 at 14px |
| Copyright line | `minor` (base) | same | Muted via `--vs-color-on-surface-dark-2` |

> Footer links are deliberately **not** underlined at rest — this is a high-density link block where underlines would create visual noise. The `:hover` and `:focus-visible` states bring the underline back via the official `--t-minor-link-*` token group. Inside running text or breadcrumbs, links remain underlined per the type-token defaults.

> **Why caps tokens, not `text-transform`?** The caps variants in `vs-type-tokens.css` ship a φ-tuned letter-spacing and a compressed line-height that compensates for the optical weight of all-caps. A plain `text-transform: uppercase` does neither, and ad-hoc tracking values drift from the rest of the system. Always reach for the `caps-*` token group — same role, capitalized variant.

### 3.4 Brand assets

The footer carries **two** brand marks — both sourced from canonical assets (`shared/logos.md`). Do not author new gradients.

1. **Lockup (left)** — the **wordmark-only** white logo (no brandmark in this slot, since the brandmark appears at large scale as the corner accent). Source: `assets/logos/Wordmark White/vs-wordmark-white.png`. Rendered as `<img>`, sized via `--vs-logo-height`.
2. **Accent (top-right)** — the canonical 4-color brandmark inlined as an `<svg>`, scaled larger than the lockup, positioned to bleed off the top-right corner of the footer surface. Source: `assets/logos/logo-mark.svg`.

```html
<!-- 1) Lockup: brand identity at the left -->
<img class="vs-footer__brandmark"
     src="assets/logos/Wordmark White/vs-wordmark-white.png"
     alt="Vivid Seats"
     width="160" height="40" />

<!-- 2) Accent: brandmark bleeding off the top-right corner. ALWAYS inline SVG —
     do not crop the lockup PNG with background-position. The PNG-crop approach
     was tried and produced clipping artifacts. Inline SVG keeps the brandmark
     resolution-clean and lets the parent's overflow:hidden produce the natural
     bleed effect. -->
<svg class="vs-footer__accent" viewBox="0 0 26 26" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">
  <path d="M26 1.44434L4.31781 8.91577L0 1.4451L26 1.44434Z"                              fill="#CE3197"/> <!-- magenta -->
  <path d="M26 1.44434L4.31494 8.91714H21.6823L26 1.44434Z"                                fill="#0951B6"/> <!-- cobalt -->
  <path d="M17.1232 16.8103L4.31592 8.91797H21.6825L17.1232 16.8103Z"                      fill="#0983B6"/> <!-- mid blue -->
  <path d="M4.3204 8.92787L4.31494 8.91797L17.1229 16.8108L12.9972 23.952L4.3204 8.92787Z" fill="#13BDC3"/> <!-- teal -->
</svg>
```

### 3.5 Accent placement constraints (locked April 2026, per Vince's reference)

Two specific points of the brandmark must land on two specific edges of the footer:

1. **Magenta strip's top edge** (SVG y ≈ 1.44) → footer's **top edge**.
2. **Teal vertex / bottom-most point of the brandmark** (SVG (12.99, 23.95)) → footer's **right edge**.

The right half of the brandmark bleeds off the right edge of the footer surface; the visible portion is the left half (plus a touch more — the teal vertex at x ≈ 13 sits just past the centerline). Container has `overflow: hidden` so the bleed is clipped naturally.

**Offset math.** For a square SVG of side `S`:

```
right_offset = −(26 − 12.99) / 26 × S  ≈ −0.5004 × S
top_offset   = −1.44 / 26 × S          ≈ −0.0554 × S
```

| Breakpoint | Size | Top offset | Right offset |
|---|---|---|---|
| Desktop (≥1024) | 320×320 | `-18px` | `-160px` |
| Tablet (480–1023) | 220×220 | `-12px` | `-110px` |
| Mobile (<480)    | 144×144 | `-8px`  | `-72px`  |

**Placement rules:**

- Use the formula above for any new size — never eyeball the offsets.
- Do **not** anchor with `right: 0` — that puts the cobalt right-wedge on the right edge, not the teal point. Vince has explicitly rejected this placement.
- Do **not** anchor with a positive `top` (inset). The magenta strip must touch the footer's top edge.
- The link columns sit on a higher z-index (`z-index: 1`) so they're never obscured by the visible portion of the accent — the visible accent occupies the upper-right region of the footer surface, but Shop/Rewards links read on top of it.

**Accent rules:**

- It is **decorative only**. Always `aria-hidden="true"`.
- No copy overlays it.
- The footer surface is `overflow: hidden` so the bleed is clipped at the corner; do not clip via `clip-path` or pre-crop the artwork.
- Never recolor any of the four paths. Never animate the accent. Never repeat it elsewhere on the page (the accent is a footer-only mark of brand presence).

## 4. Variants & modifiers

One component, three responsive layouts. The layouts are **media-query driven** (see §9) — there are no modifier classes to choose; the viewport picks the layout.

| Layout | Trigger | What changes |
|---|---|---|
| Desktop wide (default) | ≥ 1024px | 5-track grid (`auto repeat(4, 1fr)`): brand cell + 4 link columns side by side; legal row spans full width with copyright left / links right; accent 320×320 bleeding 24px past the right edge |
| Tablet 2-col | 480 – 1023px | `1fr 1fr` grid; brand cell spans full width (`.vs-footer__brandmark-cell` → `grid-column: 1 / -1`); columns pair up in two rows; accent 220×220 flush |
| Mobile stack | < 480px | Single column; every link column stacks; legal row becomes a vertical list above the copyright; accent 144×144 flush |

> The contact sheet renders tablet + mobile side-by-side using demo-only static modifiers (`.vs-footer-demo--tablet` / `--mobile`) so all three layouts are visible at once — those modifier classes are **not** part of the shipped component; production uses the §9 media queries.

## 5. States

The footer surface itself is static. Interactive states live on the links:

| State | Trigger | Behavior |
|---|---|---|
| Rest | — | No underline (density rule, §3.3); color `--vs-color-on-surface-dark` (links) / `--vs-color-on-surface-dark-2` (legal + copyright) |
| Hover | pointer over link | Underline appears via the full `--t-minor-link-*` group (thickness, offset, skip-ink); transitions on `--vs-duration-fast` / `--vs-ease-standard` |
| Focus-visible | keyboard focus | `--vs-focus-ring-width` `--vs-focus-ring-style` `--vs-focus-ring-color-on-dark` outline, 2px offset, radius `--vs-radius-2xs` |

No pressed/disabled states are defined for footer links. The footer binds the fixed dark-chrome token family (`--vs-color-*-dark`) — fixed navy chrome colors, not a theme. Web is light-only (Vince, July 7 2026).

## 6. Rules — do / don't

- **Lockup (left):** uses the **wordmark-only** white logo from `assets/logos/Wordmark White/vs-wordmark-white.png`. The full lockup (brandmark + wordmark) is **not** used here — the brandmark already appears at large scale as the corner accent, and using both would double-stamp the mark. Wordmark + accent is the intended footer pairing. Do not re-render or re-color the wordmark.
- **Accent (top-right):** the canonical 4-color brandmark, scaled large and bled off the corner. Do not re-create the gradient triangle as a separate decoration; the brandmark SVG is the asset. Placement + accent rules in §3.5 are hard constraints.
- **Type:** every value is a `--t-{role}` token. No hardcoded sizes/weights.
- **Colors:** dark-navy surface is `--vs-color-surface-dark`; on-dark text uses the `--vs-color-on-surface-dark*` family. The accent triangle inherits from the logo asset.
- **Header parity:** the footer uses the same surface/on-surface tokens as the Top App Bar (`components-navigation.md`) so the page is bookended by matching chrome.
- **When NOT to use:** focused flows that intentionally minimize chrome (checkout, ticket detail modal, full-screen seat map) omit the footer **entirely** — never render a degraded version inline (§1).
- Platform boundary: this spec is web-only. The app has no footer — persistent bottom chrome on app is the Bottom Tab Bar `(app package)`.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Column headings + link lists | 4 columns of chrome links | Canonical set below — fixed navigation data, not generated | No truncation rule defined; labels are short fixed strings | Not specified |
| Legal links | Policy link list | Canonical legal row below; mobile renders it as a vertical list (§2.3) | `flex-wrap: wrap` on the row (§9) | Not specified |
| Copyright year | `©{year}` | **Year is dynamic** — rest of the line is fixed | — | — |
| Lockup + accent | Brand assets | NEVER vary — canonical assets only (§3.4) | — | — |

### Canonical link data

```text
CONNECT          | OUR COMPANY         | OUR SERVICES     | SHOP
Contact Us       | About Us            | Affiliate Program| Gift Cards
Event News       | Buyer Guarantee     | Fan Forecast™    | Refer a Friend
Facebook         | Careers             | Partners         | Rewards
Instagram        | Press               | Sell Tickets     | Vivid Seats App
Twitter          | Investors           |                  |
```

Legal row (renders below the divider):
- Accessibility · Privacy Policy and Rights · Site Map · Terms of Use · Do Not Sell or Share My Personal Information · Privacy Preferences
- Copyright: `©{year} Vivid Seats LLC. All Rights Reserved.` — year is dynamic.

## 8. Copy & voice

- **Column headings** are authored in Title Case in markup ("Connect", "Our Company") and render uppercase via the `--t-detail-caps-tt` token — never retype them in caps and never hardcode `text-transform` (§3.3).
- **Link labels** are Title Case, fixed chrome strings from the §7 canonical set — footer copy is navigation data, not generated copy. Preserve trademarks exactly ("Fan Forecast™").
- **Copyright** follows the exact template `©{year} Vivid Seats LLC. All Rights Reserved.`
- Any new link label follows `shared/brand-guidelines.md` Voice & Tone — footer copy is quiet utility chrome: plain and functional, never celebratory or promotional.

## 9. Reference markup & CSS

```html
<footer class="vs-footer" role="contentinfo">
  <!-- Accent: canonical brandmark, ALWAYS inline SVG (see §3.4) -->
  <svg class="vs-footer__accent" viewBox="0 0 26 26" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">
    <path d="M26 1.44434L4.31781 8.91577L0 1.4451L26 1.44434Z"                              fill="#CE3197"/> <!-- magenta -->
    <path d="M26 1.44434L4.31494 8.91714H21.6823L26 1.44434Z"                                fill="#0951B6"/> <!-- cobalt -->
    <path d="M17.1232 16.8103L4.31592 8.91797H21.6825L17.1232 16.8103Z"                      fill="#0983B6"/> <!-- mid blue -->
    <path d="M4.3204 8.92787L4.31494 8.91797L17.1229 16.8108L12.9972 23.952L4.3204 8.92787Z" fill="#13BDC3"/> <!-- teal -->
  </svg>
  <div class="vs-footer__inner">
    <div class="vs-footer__brandmark-cell">
      <img class="vs-footer__brandmark"
           src="assets/logos/Wordmark White/vs-wordmark-white.png"
           alt="Vivid Seats" />
    </div>

    <nav aria-labelledby="vs-footer-connect">
      <h3 id="vs-footer-connect" class="vs-footer__column-heading">Connect</h3>
      <ul class="vs-footer__list">
        <li><a class="vs-footer__link" href="/contact">Contact Us</a></li>
        <li><a class="vs-footer__link" href="/news">Event News</a></li>
        <li><a class="vs-footer__link" href="https://facebook.com/vividseats">Facebook</a></li>
        <li><a class="vs-footer__link" href="https://instagram.com/vividseats">Instagram</a></li>
        <li><a class="vs-footer__link" href="https://twitter.com/vividseats">Twitter</a></li>
      </ul>
    </nav>

    <nav aria-labelledby="vs-footer-company">
      <h3 id="vs-footer-company" class="vs-footer__column-heading">Our Company</h3>
      <ul class="vs-footer__list">
        <li><a class="vs-footer__link" href="/about">About Us</a></li>
        <li><a class="vs-footer__link" href="/buyer-guarantee">Buyer Guarantee</a></li>
        <li><a class="vs-footer__link" href="/careers">Careers</a></li>
        <li><a class="vs-footer__link" href="/press">Press</a></li>
        <li><a class="vs-footer__link" href="/investors">Investors</a></li>
      </ul>
    </nav>

    <nav aria-labelledby="vs-footer-services">
      <h3 id="vs-footer-services" class="vs-footer__column-heading">Our Services</h3>
      <ul class="vs-footer__list">
        <li><a class="vs-footer__link" href="/affiliate">Affiliate Program</a></li>
        <li><a class="vs-footer__link" href="/fan-forecast">Fan Forecast™</a></li>
        <li><a class="vs-footer__link" href="/partners">Partners</a></li>
        <li><a class="vs-footer__link" href="/sell">Sell Tickets</a></li>
      </ul>
    </nav>

    <nav aria-labelledby="vs-footer-shop">
      <h3 id="vs-footer-shop" class="vs-footer__column-heading">Shop</h3>
      <ul class="vs-footer__list">
        <li><a class="vs-footer__link" href="/gift-cards">Gift Cards</a></li>
        <li><a class="vs-footer__link" href="/refer">Refer a Friend</a></li>
        <li><a class="vs-footer__link" href="/rewards">Rewards</a></li>
        <li><a class="vs-footer__link" href="/app">Vivid Seats App</a></li>
      </ul>
    </nav>

    <div class="vs-footer__legal">
      <small>©2026 Vivid Seats LLC. All Rights Reserved.</small>
      <ul class="vs-footer__legal-links">
        <li><a class="vs-footer__link" href="/accessibility">Accessibility</a></li>
        <li><a class="vs-footer__link" href="/privacy">Privacy Policy and Rights</a></li>
        <li><a class="vs-footer__link" href="/sitemap">Site Map</a></li>
        <li><a class="vs-footer__link" href="/terms">Terms of Use</a></li>
      </ul>
    </div>
  </div>
</footer>
```

```css
.vs-footer {
  position: relative;
  background: var(--vs-color-surface-dark);
  color: var(--vs-color-on-surface-dark);
  padding-block: var(--vs-space-3xl) var(--vs-space-2xl);
  overflow: hidden;        /* contains accent bleed */
  --vs-logo-height: 32px;              /* wordmark lockup height — constant across all breakpoints */
}

.vs-footer__inner {
  position: relative;
  z-index: 1;                        /* sits above the accent — links stay readable */
  max-width: var(--vs-bp-xl);
  margin-inline: auto;
  padding-inline: var(--vs-space-2xl);
  display: grid;
  grid-template-columns: auto repeat(4, 1fr);
  gap: var(--vs-space-3xl) var(--vs-space-2xl);
  align-items: start;
}

.vs-footer__brandmark {
  height: var(--vs-logo-height);
  width: auto;
  display: block;
}

.vs-footer__column-heading {
  /* type — bold + caps variant of the detail role.
     SCSS equivalent: @include t-detail-bold; with caps-* override.
     --t-detail-w-bold (700) is the role-bound bold weight token.
     The caps-* tokens supply optical-corrected tracking + compressed line-height. */
  font-size: var(--t-detail-size);
  font-weight: var(--t-detail-w-bold);
  line-height: var(--t-detail-caps-lh);
  letter-spacing: var(--t-detail-caps-ls);
  text-transform: var(--t-detail-caps-tt);
  margin: 0 0 var(--vs-space-md);
  color: var(--vs-color-on-surface-dark);
}

.vs-footer__list {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: var(--vs-space-md);
}

.vs-footer__link {
  /* type — minor role at rest. SCSS: @include t-minor */
  font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w);
  line-height: var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls);
  color: var(--vs-color-on-surface-dark);
  text-decoration: none;
  transition: color var(--vs-duration-fast) var(--vs-ease-standard), text-decoration-color var(--vs-duration-fast) var(--vs-ease-standard);
}
/* Hover applies the link variant of minor — full underline geometry from the type system.
   SCSS equivalent: @include t-minor-link */
.vs-footer__link:hover {
  text-decoration: var(--t-minor-link-td);
  text-decoration-thickness: var(--t-minor-link-tdt);
  text-underline-offset: var(--t-minor-link-tdo);
  text-decoration-skip-ink: var(--t-minor-link-tdsi);
}
.vs-footer__link:focus-visible {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color-on-dark);
  outline-offset: 2px;
  border-radius: var(--vs-radius-2xs);
}

.vs-footer__legal {
  grid-column: 1 / -1;
  border-top: 1px solid var(--vs-color-surface-dark-dim);
  padding-top: var(--vs-space-xl);
  margin-top: var(--vs-space-2xl);
  display: flex;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: var(--vs-space-md);
  color: var(--vs-color-on-surface-dark-2);
  font-size: var(--t-minor-size);
}
.vs-footer__legal-links {
  display: flex;
  gap: var(--vs-space-lg);
  flex-wrap: wrap;
  list-style: none;
  margin: 0;
  padding: 0;
}

/* Accent — inline brandmark SVG, positioned by precise math (see §3.5).
   right: -160px (≈ -0.5004 × 320) → teal vertex (SVG 12.99,23.95) on the footer right edge.
   top:    -18px (≈ -0.0554 × 320) → magenta top edge flush with the footer top edge.
   Right half of the brandmark bleeds off-page; visible portion is the left half. */
.vs-footer__accent {
  position: absolute;
  top: -18px;
  right: -160px;
  width: 320px;
  height: 320px;
  pointer-events: none;
  display: block;
}

/* Tablet — 2 columns */
@media (max-width: 1023px) {
  .vs-footer__inner {
    grid-template-columns: 1fr 1fr;
    gap: var(--vs-space-2xl) var(--vs-space-xl);
    padding-inline: var(--vs-space-xl);
  }
  .vs-footer__brandmark-cell { grid-column: 1 / -1; }
  .vs-footer__accent { top: -12px; right: -110px; width: 220px; height: 220px; }
}

/* Mobile — single column */
@media (max-width: 479px) {
  .vs-footer {
    padding-block: var(--vs-space-2xl) var(--vs-space-xl);
  }
  .vs-footer__inner {
    grid-template-columns: 1fr;
    gap: var(--vs-space-2xl);
    padding-inline: var(--vs-space-lg);
  }
  .vs-footer__legal {
    flex-direction: column;
    align-items: flex-start;
  }
  .vs-footer__legal-links {
    flex-direction: column;
    gap: var(--vs-space-md);
  }
  .vs-footer__accent { top: -8px; right: -72px; width: 144px; height: 144px; }
}
```

## 10. Accessibility

- Wrap the footer in `<footer role="contentinfo">` (the role is implicit on `<footer>` directly inside `<body>`, but explicit is safe and self-documenting).
- Each link column is a separate `<nav>` with an `aria-labelledby` pointing to its heading — screen readers can land on each as its own landmark and skim the column.
- Headings are real `<h3>` elements (the page title is `<h1>`, section titles are `<h2>` — the footer column headings sit one level below).
- The brandmark `<img>` uses `alt="Vivid Seats"`. The accent triangle is `aria-hidden="true"` (decorative).
- Focus order on desktop: brandmark → Connect column → Our Company → Our Services → Shop → legal links. Match visual order so a keyboard user moves through the footer the way a sighted user would.
- Contrast: white-on-`#04092C` exceeds 4.5:1 by a wide margin. The 70%-white legal/copyright meets 4.5:1 at 14px (verified in `color-tokens.md` AA pairs).

## 11. Anti-drift contract

> **You may change:** the link data in the §7 slots (labels/hrefs from the canonical set, the dynamic copyright year) — nothing else.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions, the accent placement math (§3.5), the asset choices (§3.4 — wordmark-only lockup + inline brandmark accent), or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Superseded values (footnote — never build from this section)

| Superseded value | Replaced by | Date / reason |
|---|---|---|
| Markup pattern rendered the accent as an empty `<div class="vs-footer__accent" aria-hidden="true"></div>` | Inline brandmark `<svg class="vs-footer__accent">` in §9 | July 6 2026 Phase-2 cross-check — the shipped contact-sheet demo and this file's own §3.4 directive ("ALWAYS inline SVG") both render the accent as the inlined 4-path brandmark; an empty div renders nothing. |

## Changelog

| Version | Date | Changes |
|---|---|---|
| Light-only ruling | July 7 2026 | Dark-mode content removed — web is light-only (Vince, July 7 2026). The fixed dark-chrome color family (`--vs-color-*-dark`) is untouched — those are colors, not a theme. |
| Phase-2 restructure | July 6 2026 | Poured into the Phase-2 component template — hierarchy/layout only, zero value changes. §7 Dynamic data slots + §8 Copy & voice derived from existing content; logo asset paths repointed to the in-package `assets/logos/` equivalents (pre-approved mechanical); markup-pattern accent div superseded by the inline SVG (see Superseded values). |
| 1.1 | May 2026 | Transition literal `120ms ease` swapped for `--vs-duration-fast`/`--vs-ease-standard` tokens; added empty-column-set guidance. |
