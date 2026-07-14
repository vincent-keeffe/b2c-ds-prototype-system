# Navigation (Web) — Top App Bar · Tabs · Badge · Search Bar · Breadcrumb

**Platform:** WEB · **Category:** Components — navigation & wayfinding
**Status:** SOLIDIFIED — v1.3 (July 7 2026 — Part D rewritten to document the shipped 44px pill `.vs-search` family per Vince ruling “44px is correct”, dissolving the Search-Bar namespace collision with `components-search-list-item.md`; superseded 40px-era values in the footnote; v1.2 July 2026 — removed Bottom Navigation (Mobile), a drifted app asset that does not belong in the web system; v1.1 May 2026 — added full reference CSS + markup for Top App Bar shell and Search Bar; v1.0 April 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes except the logged supersedes; see "Superseded values" footnote)
**Demo:** `vs-web-contact-sheet.html` → Navigation tab → Top App Bar (Header) · Tabs · Breadcrumb. *(The Search Bar demo lives in the Inputs & Selection tab; the Notification & Count Badge demo lives in the Communication tab → Badges panel.)*
**Covers:** Part A — Top App Bar (two-row header system) · Part B — Tabs · Part C — Badge (pointer) · Part D — Search Bar · Part E — Breadcrumb
**Composes:** Buttons (`components-buttons.md` — `vs-btn--secondary` drawer footer button, ghost utility buttons) · Badges (`components-badges.md` — Family 5 count/dot overlays) · logo assets per `logos.md`
**Composed by:** every product page (the header is global chrome); Tabs and Breadcrumb by content pages; Search Bar by the header and the mobile home hero

> All values use VS design tokens. No hardcoded values in component code.

---

# PART A — TOP APP BAR (HEADER)

> The global two-row header: a dark-navy **Global Banner** (one site-wide brand-promise message) over a white **Header Bar** (logo, search, primary nav links, currency picker, account). It is NOT the app's native header — that is `components-app-bar.md` (app package) — and it is not for in-page section switching, which is Tabs (Part B below).

## 1. Purpose & where used

The top app bar is the primary navigation surface on both mobile and desktop. It persists across every product page and is the only place the global brand-promise message appears in chrome.

The header is a **two-row system** that sticks to the top of the viewport as one unit:

1. **Global Banner** — dark navy strip with one site-wide message (e.g. "100 million sold, 100% Buyer Guarantee. Learn More.").
2. **Header Bar** — white surface with brandmark+wordmark, search, primary nav links, currency picker, and account.

## 2. Anatomy

```
Row 1 — Global Banner (dark navy, 42px, full bleed)
┌──────────────────────────────────────────────────────────────────────────────┐
│              100 million sold, 100% Buyer Guarantee. Learn More.             │
└──────────────────────────────────────────────────────────────────────────────┘

Row 2 — Header Bar (white, 72px desktop, full bleed, bottom hairline)
┌──────────────────────────────────────────────────────────────────────────────┐
│ [logo]  [🔍 search…]  Explore  Trending  Sports  Concerts  Theater  🇨🇦 CAD ▾ 👤 │
└──────────────────────────────────────────────────────────────────────────────┘

Mobile (390px):
┌─────────────────────────────────┐
│  100M sold, 100% BG. Learn More.│  ← banner stays full-bleed
├─────────────────────────────────┤
│  ☰        vividseats         🔍 │  ← bar collapses; logo → wordmark
└─────────────────────────────────┘
```

| Sub-element | Class | Sized by |
|---|---|---|
| Sticky root (both rows) | `.vs-app-bar` | `position: sticky; top: 0;` · `--vs-z-nav` |
| Global Banner | `.vs-app-bar__banner` | 42px height (§3) |
| Header Bar | `.vs-app-bar__bar` | 72 / 64 / 56px per breakpoint (§3–§4) |
| Logo slot | `.vs-app-bar__logo` | 32px logo height (20px wordmark on mobile) |
| Primary nav links | `.vs-app-bar__nav` > `.vs-nav-item` | `@include t-body` + `--t-w-medium` |
| Utility cluster (search btn, currency, account) | `.vs-app-bar__utility` | icon-buttons 40×40 (24px glyph) |
| Mobile drawer | `.vs-drawer` | 272px panel (§3 drawer map) |

## 3. Dimensions & tokens

### 3.1 Sizing

| Property | Value |
|---|---|
| Banner height | 42px (all breakpoints) |
| Bar height (desktop) | 72px |
| Bar height (tablet) | 64px |
| Bar height (mobile) | 56px |
| Max content width | `--vs-bp-xl` → 1440px |
| Horizontal padding (desktop) | `--vs-space-2xl` (32px) |
| Horizontal padding (tablet) | `--vs-space-lg` (16px) |
| Horizontal padding (mobile) | `--vs-space-md` (12px) |
| Logo height (desktop/tablet/laptop) | 32px |
| Logo height (mobile, wordmark) | 20px |
| Search field height | 44px (44 px hit area) |
| Search field radius | `--vs-radius-full` (pill) |
| Icon-button size | 40 × 40 px (24 px glyph) |
| Z-index | `--vs-z-nav` (6000) |
| Stick behavior | `position: sticky; top: 0` (banner + bar move as one) |

### 3.2 Token map — Global Banner

| Property | Token |
|---|---|
| Background | `--vs-color-surface-dark` |
| Text color | `--vs-color-on-surface-dark` |
| Text role | `@include t-detail` (12 px / 400) |
| Emphasis ("100% Buyer Guarantee") | `--t-detail-w-bold` + `--t-detail-ls-bold` |
| Link ("Learn More.") | `--vs-color-on-surface-dark` + `--t-detail-link-{td,tdt,tdo,tdsi}` |

### 3.3 Token map — Header Bar

| Property | Token |
|---|---|
| Background | `--vs-color-surface` (white) |
| Bottom hairline | `1px solid --vs-color-outline-variant` |
| Text / icon color | `--vs-color-on-surface` (`#04092C`) |
| Hover surface (links, icon-buttons) | `--vs-color-surface-container-low` |
| Focus ring | `--vs-focus-ring-color` (Cobalt) |
| Nav link role | `@include t-body` + **`--t-w-medium`** (explicit weight override) |
| Nav link hover color | `--vs-color-primary` |
| Search field bg (rest) | `--vs-color-surface-container` |
| Search field bg (focus) | `--vs-color-surface` |
| Search field icon | `--vs-color-on-surface-3` |
| Search field placeholder | `--vs-color-on-surface-3` |
| Currency code label | `@include t-body` + `--t-w-medium` |
| Currency caret color | `--vs-color-on-surface-3` |
| Icon-button radius | `--vs-radius-xs` (4px) |

> **Active page indicator (bar)**: 2 px Cobalt underline (`--vs-color-primary`) under the active nav link, full-pill radius, `bottom: 0`. Same indicator pattern as the dark-surface variant — only the surrounding palette changed when we moved the header from dark navy to white in the April 2026 rebrand.

### 3.4 Token map — Dropdowns

Three dropdowns hang off the bar: **Account**, **Trending mega-menu**, **Currency picker**. They share base panel chrome and selection states.

| Property | Token |
|---|---|
| Panel surface | `--vs-color-surface` |
| Panel radius | `--vs-radius-md` (12 px) |
| Panel elevation | `--vs-elev-3` (dropdown/menu layer) |
| Panel padding | `--vs-space-md` |
| Panel z-index | 5000 (sits below sticky bar's 6000) |
| Title (picker headers) | `@include t-subhead` |
| Row text | `@include t-body` + `--t-w-medium` |
| Row hover bg | `--vs-color-surface-container-low` |
| **Selected row bg** | `--vs-color-info-container` *(Cobalt-50 family — see selection rule below)* |
| **Selected row content** | `--vs-color-info` |
| Mega-menu cats column bg | `--vs-color-surface-container` (visual separator from items column) |
| Drilldown chevron | `assets/icons/iconChevronRight.svg`, color `--vs-color-on-surface-3` |
| Footnote text | `@include t-detail` + `--vs-color-on-surface-2` |

> **Selection rule (April 2026 rebrand)** — Selected rows in pickers and the active mega-menu category use the **Cobalt selection family** (`--vs-color-info-container` background + `--vs-color-primary` / `--vs-color-info` content). Earlier comps tinted the selected row in `--vs-color-secondary-container` (magenta-50). Per the Cobalt-as-primary rebrand, selection states track the primary, not the brand-secondary. The brand-secondary (magenta) is reserved for brand expression — never for control state.

### 3.5 Token map — Mobile drawer

The drawer is the collapse target for the bar's nav links, currency, and account on Tablet & Mobile (and a behind-`☰` mode at Laptop).

| Property | Token |
|---|---|
| Panel width | 272 px |
| Panel surface | `--vs-color-surface` |
| Panel elevation | `--vs-elev-3` |
| Panel slide direction | from left, `var(--vs-duration-base) var(--vs-ease-entrance)` |
| Backdrop | `--vs-color-scrim` (`rgba(4,9,44,0.60)`) |
| Drawer header bg | `--vs-color-surface-dark` |
| Drawer header height | 56 px |
| Drawer header content | white wordmark left, X close right (or **back-arrow + parent label** on subnav) |
| Subnav title | `@include t-body` + `--t-w-medium` |
| Section H2 (e.g. "Concerts", "Music Festivals") | `@include t-title` |
| Row height | 48 px |
| Row text | `@include t-body` |
| Account-section row text | `@include t-body` + `--t-w-medium` (semantically heavier than browse rows) |
| Drilldown chevron | right-aligned, `--vs-color-on-surface-3` |
| Section divider | `1px --vs-color-outline-variant` |
| Footer button | `vs-btn--secondary`, full-width |

## 4. Variants & modifiers

### 4.1 Responsive ladder — 5 breakpoints

The header has no visual variants; its "variants" are the five responsive bands. Pick nothing — the ladder is mandatory behavior.

| Breakpoint | Width | Bar height | Layout |
|---|---|---|---|
| **Desktop Large** | ≥ 1440 | 72px | Logo · Search (1fr) · Nav links · Currency · Account |
| **Desktop Small** | 1180–1440 | 72px | Logo · Search (1fr) · Nav links · Currency · Account *(same parts; track narrows)* |
| **Laptop** | 1024–1180 | 72px | Logo · Search (1fr) · Hamburger *(nav links + currency + account collapse behind ☰)* |
| **Tablet** | 490–1024 | 64px | Hamburger · Centered logo · Search-icon button *(everything else behind ☰)* |
| **Mobile** | 320–490 | 56px | Hamburger · Centered **wordmark** · Search-icon button |

**Why the wordmark swap at < 490px** — the full-color brandmark needs ≥ 28px height to read clearly per Brand Guidelines clear-space; under that budget the wordmark-only lockup at 20px is more legible than a shrunken full logo.

### 4.2 Drawer hierarchy

```
Top (logged-out)        Top (logged-in)         Subnav (1 deep)         Subnav (2 deep)
┌───────────────┐       ┌───────────────┐       ┌───────────────┐       ┌───────────────┐
│ wordmark   X  │       │ wordmark   X  │       │ ◀ Main Menu X │       │ ◀ Concerts  X │
├───────────────┤       ├───────────────┤       ├───────────────┤       ├───────────────┤
│ Trending    › │       │ Account       │       │ Choose your   │       │ Music Festivals│
│ Sports      › │       │ Orders        │       │ display curr. │       │               │
│ Concerts    › │       │ Sales         │       │               │       │ All Things Go│
│ Theater     › │       │ Profile       │       │ 🇺🇸 USD — $   │       │ Austin City  │
│ 🇺🇸 USD     › │       │ ─────────     │       │ 🇨🇦 CAD — $ ✓ │ ← cobalt-tinted selected row
├───────────────┤       │ Trending    › │       │ ...           │       │ ...          │
│ [ Sign In ]   │       │ ...           │       └───────────────┘       └───────────────┘
└───────────────┘       └───────────────┘
```

Subnav rule: only the back-arrow takes the user "up one level" — never an in-row link. The visible parent label in the subnav header always names the level you'd land on if you tap back.

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| Rest | — | White bar, plain nav links (`--t-w-medium`), banner visible |
| Link hover | pointer over nav link | Label color → `--vs-color-primary`; links/icon-buttons gain `--vs-color-surface-container-low` hover surface |
| Active page | current route | `aria-current="page"` + 2px Cobalt underline, one weight step heavier (see SCSS note below) |
| Focus-visible | keyboard | `--vs-focus-ring-color` (Cobalt) ring |
| Scrolled (desktop) | scroll down > 64px | Bar compresses to 56px and gains `--vs-elev-3` to sit above scrolling content; banner does not compress (it disappears flush with viewport top, leaving only the bar). On scroll up past the threshold: bar returns to full 72px, banner returns |
| Scrolled (mobile) | any scroll | No compression — bar stays 56px; shadow appears as soon as the page scrolls |
| Drawer open | hamburger | `--vs-color-scrim` backdrop; 272px panel slides from left, `var(--vs-duration-base) var(--vs-ease-entrance)`; focus trapped (§10) |

- Banner + bar are sticky and move together (single sticky parent).
- Web is light-only (Vince, July 7 2026); dark theming is an APP concern.

> **SCSS:** Nav items use `@include t-body` as the base on the white bar. The active state overrides to `font-weight: var(--t-w-medium)` plus a 2 px Cobalt underline. Do not use `--t-body-w` for the active state, as that token resolves to 400 Regular (the body default). Always use the explicit weight token `--t-w-medium` (500) for weight-only overrides.

## 6. Rules — do / don't

- The header is **one sticky unit** — banner and bar always travel together; never ship the bar without the banner row in the DOM (the banner may scroll out, never `display: none`).
- **The Global Banner is text-only.** It carries one site-wide message set in type — never the Buyer Guarantee seal, brandmark, or any other logo asset (`logos.md`: the banner placement is text; the header's only brand asset is the logo slot in the white bar).
- One site-wide message at a time in the banner — it is not a promo rotation slot.
- Selection states (picker rows, active mega-menu category) use the **Cobalt selection family** — never the legacy magenta tints (§3.4 selection rule).
- Below 490px the logo slot renders the **wordmark only** at 20px (§4.1) — never a shrunken full-color brandmark.
- Drawer subnav: back-arrow is the only "up one level" control (§4.2).
- Search inside the bar is the Search Bar component (Part D below) — never a hand-rolled input.
- **When NOT to use:** switching parallel content within a page → Tabs (Part B below); linear flows → Stepper (`progress-indicators.md`, Part A there).
- Platform boundary: this spec is web-only; the app equivalent is `components-app-bar.md` (app package).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Banner message | One site-wide brand-promise message + trailing link | Site config; emphasis span + "Learn More." link per §3.2 | Not established — FINDING (no truncation rule in source; mobile shows the same message) | Banner row always renders |
| Nav links | Fixed set of primary categories (Explore · Trending · Sports · Concerts · Theater & Comedy) | Site IA; not per-page | Collapse behind ☰ per §4.1 ladder — never wrap | — |
| Currency | Current ISO code + flag (e.g. "CAD") | User's currency selection; listbox in §3.4 picker | — | Default currency (USD) |
| Account | Logged-in vs logged-out changes the drawer top block (§4.2) and account menu rows | Session state | — | Logged-out: "Sign In" footer button (`vs-btn--secondary`) |
| Search placeholder / query | See Part D §7 | — | — | — |
| Notification count on icons | Badge overlay | `components-badges.md` Family 5 (Part C below) | "99+" max | No badge when zero |

The logo asset, row structure, and class names NEVER vary with data.

## 8. Copy & voice

- **Nav links:** Title Case, one-to-two words ("Explore", "Theater & Comedy").
- **Banner:** sentence-style brand-promise copy; the trust phrase ("100% Buyer Guarantee") carries the bold emphasis tokens; the link is exactly "Learn More." with terminal period. Voice: In-the-Know + trustworthy — a factual promise, never hype.
- **Currency:** ISO 4217 codes in caps ("USD", "CAD"); picker title is the full sentence "Choose your display currency".
- **Drawer:** section headers are category names in Title Case; account rows are single nouns ("Orders", "Sales", "Profile").
- Generated copy follows `brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know).

## 9. Reference markup & CSS

> The contact-sheet demo renders this component under demo-scoped `.vsn-*` classes (live resizer scaffolding); the canonical build classes are `.vs-app-bar` / `.vs-nav-item` below. Values are verified against the shipped demo; three stale shell values from v1.1 were superseded July 6 2026 — see the Superseded footnote.

### Reference CSS — Top App Bar shell

```css
.vs-app-bar {
  position: sticky;
  top: 0;
  z-index: var(--vs-z-nav);
  display: block;
  background: var(--vs-color-surface);
  box-shadow: var(--vs-elev-0);
  transition: box-shadow var(--vs-duration-fast) var(--vs-ease-standard);
}
.vs-app-bar--scrolled { box-shadow: var(--vs-elev-3); }

/* Top banner row (Buyer Guarantee / promotional) — all breakpoints */
.vs-app-bar__banner {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 42px;
  padding: 0 var(--vs-space-lg);
  background: var(--vs-color-surface-dark);
  color: var(--vs-color-on-surface-dark);
  font-size: var(--t-detail-size);
  font-weight: var(--t-detail-w);
}

/* White bar — logo + nav + utility */
.vs-app-bar__bar {
  display: grid;
  grid-template-columns: auto 1fr auto;
  align-items: center;
  gap: var(--vs-space-xl);
  height: 72px;                              /* desktop; 64 tablet / 56 mobile below */
  padding: 0 var(--vs-space-2xl);
  background: var(--vs-color-surface);
  border-bottom: 1px solid var(--vs-color-outline-variant);
}

.vs-app-bar__logo {
  display: inline-flex;
  align-items: center;
}

.vs-app-bar__nav {
  display: flex;
  align-items: center;
  gap: var(--vs-space-xl);
}

.vs-app-bar__utility {
  display: flex;
  align-items: center;
  gap: var(--vs-space-md);
}

/* §4.1 ladder — collapse points (banner stays visible at every band) */
/* Laptop (≤ 1180px) — nav links + currency + account collapse behind ☰ */
@media (max-width: 1180px) {
  .vs-app-bar__nav { display: none; }
}
/* Tablet (≤ 1024px) — bar 64px; search collapses to icon button; logo centers */
@media (max-width: 1024px) {
  .vs-app-bar__bar {
    height: 64px;
    padding: 0 var(--vs-space-lg);
  }
}
/* Mobile (≤ 489px) — bar 56px; logo slot renders the 20px wordmark */
@media (max-width: 489px) {
  .vs-app-bar__bar {
    height: 56px;
    padding: 0 var(--vs-space-md);
  }
}
```

### Reference CSS — nav items

```css
/* Base nav item — SCSS: @include t-body */
.vs-nav-item {
  font-size: var(--t-body-size);
  font-weight: var(--t-w-medium);        /* bar nav links read at 500 by default */
  letter-spacing: var(--t-body-ls-med);
  line-height: var(--t-body-lh);
  color: var(--vs-color-on-surface);
  text-decoration: none;
}
.vs-nav-item:hover { color: var(--vs-color-primary); }

.vs-nav-item--active {
  color: var(--vs-color-on-surface);
  font-weight: var(--t-w-bold);          /* one step heavier than base on white surface */
  position: relative;
}
.vs-nav-item--active::after {
  content: '';
  position: absolute;
  bottom: 0; left: 0; right: 0;
  height: 2px;
  background-color: var(--vs-color-primary);
  border-radius: var(--vs-radius-full);
}
```

### Reference markup — Top App Bar

```html
<header class="vs-app-bar" role="banner">
  <a class="vs-skip-link" href="#main">Skip to main content</a>

  <!-- Global banner (all breakpoints) -->
  <div class="vs-app-bar__banner">
    Buyer Guarantee — every order backed by 100% guarantee. <a href="/guarantee">Learn More.</a>
  </div>

  <!-- Main bar -->
  <div class="vs-app-bar__bar">
    <a class="vs-app-bar__logo" href="/" aria-label="Vivid Seats home">
      <svg width="120" height="32" aria-hidden="true"><!-- VS logo --></svg>
    </a>

    <nav class="vs-app-bar__nav" aria-label="Primary navigation">
      <a class="vs-nav-item vs-nav-item--active" href="/explore" aria-current="page">Explore</a>
      <a class="vs-nav-item" href="/trending">Trending</a>
      <a class="vs-nav-item" href="/sports">Sports</a>
      <a class="vs-nav-item" href="/concerts">Concerts</a>
      <a class="vs-nav-item" href="/theater">Theater &amp; Comedy</a>
    </nav>

    <div class="vs-app-bar__utility">
      <button class="vs-icon-btn" aria-label="Search">
        <svg width="24" height="24" aria-hidden="true"><!-- iconSearch --></svg>
      </button>
      <button class="vs-btn vs-btn--tertiary vs-btn--sm" aria-haspopup="listbox" aria-expanded="false" aria-label="Currency: USD">USD ▾</button>
      <button class="vs-btn vs-btn--tertiary vs-btn--sm" aria-haspopup="menu" aria-expanded="false" aria-label="Account">Account ▾</button>
    </div>
  </div>
</header>

<!-- Mobile drawer (collapsed) -->
<div class="vs-drawer" role="dialog" aria-modal="true" aria-label="Main menu" hidden>
  <!-- Same nav items as desktop, stacked -->
</div>
```

## 10. Accessibility

- `<header>` landmark with `role="banner"`.
- Banner link: meaningful `aria-label="Open Buyer Guarantee details"` if the link target isn't self-explanatory from the visible "Learn More." text alone.
- Bar nav wrapped in `<nav aria-label="Primary navigation">`.
- Current page link: `aria-current="page"`.
- Currency button: `aria-haspopup="listbox"`, `aria-expanded`, `aria-label` includes the current code (e.g. `"Currency: CAD"`). Selected option: `aria-selected="true"`.
- Trending mega-menu: top-level button `aria-haspopup="true"`, `aria-expanded`. Each cell `role="menuitem"`. Use `aria-controls` / `aria-current` to wire the selected category to its visible item column.
- Account button: `aria-haspopup="menu"`, `aria-expanded`, `aria-label="Account"`.
- Hamburger: `aria-expanded`, `aria-controls` pointing to the drawer.
- Drawer: `role="dialog"` + `aria-modal="true"`, `aria-label="Main menu"`. Focus moves into the drawer on open and returns to the hamburger on close. Tab is trapped while open.
- Subnav back-arrow: `aria-label="Back to {parent}"`.
- Skip link: "Skip to main content" must remain the very first focusable element in the page (visually hidden until focused).

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (banner message, currency code, account state, active link).
> **You may NOT change:** class names, DOM structure, token bindings, the two-row system, the 5-breakpoint ladder, heights, the Cobalt selection family, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART B — TABS

> A strip of 2–5 `role="tab"` buttons that swaps the visible content panel below. It is NOT a filter (that's Filter Chips — `chips-and-filter-row.md`) and NOT a view-mode switch inline with content (that's the Segmented Toggle — `inputs.md` Part D).

## 1. Purpose & where used

Tabs organize content into parallel sections at the same level of hierarchy. Use when the user needs to switch between related views without leaving the current page context.

Use tabs for:
- Filtering the same content set (e.g., "All / Upcoming / Past" in order history).
- Toggling between related but distinct views of one resource (e.g., "Tickets / Parking" on a listing page).
- Section navigation **within** a page where the URL stays put (in-page tabs).

Do not use tabs for:
- Sequential steps — use the **Stepper** (`progress-indicators.md`, Part A there).
- Unrelated destinations — use the **Top App Bar** (Part A above).
- More than 5 tabs — exceeds scannable count. Either consolidate or move to a dropdown / faceted filter.

### Tabs vs Chips vs Segmented Toggle (cross-component decision)

Three primitives in the system can show "pick one of N" — but they are not interchangeable. The right answer depends on **what changes** when the user picks an option, **how many options** there are, and **whether the choice is sticky**.

| Question | Tabs | Chips (Filter, Teal) | Segmented Toggle |
|---|---|---|---|
| What does the choice do? | Switches the *content panel* below | Adds/removes a filter (multi-select) | Picks one of 2–5 mutually exclusive view modes |
| How many options? | 2–5, all visible | Many (5–20+); strip can scroll | 2–5, all visible, equal weight |
| Is "none selected" valid? | No — exactly one tab is always active | Yes — zero filters applied is the default | No — exactly one is always active |
| Are options mutually exclusive? | Yes (radio semantics) | No (chips are independent toggles) | Yes (radio semantics) |
| Does the choice change the surface beneath? | Yes — swap the visible panel | Yes — refilter the list below | No — view stays, just the data shape changes (e.g., List ↔ Map) |
| Visual weight | Persistent, page-anchored | Light, transient (a strip of options) | Compact, button-like, sits inline with content |

**Quick decision rule:**
- **"I want to swap which panel of content is visible."** → Tabs (page-anchored) or Segmented Toggle (inline). Tabs win when the panels are conceptually distinct sections; Segmented wins when the user is toggling a *view treatment* of the same data.
- **"I want the user to filter a list."** → Filter Chips. They support multi-select, default to no-state, and live in the Filter Row pattern.
- **"I want the user to pick one of two-to-three view modes (List/Map, Tickets/Parking)."** → Segmented Toggle (smaller, lives inline) or Tabs (when the toggle is the page's primary navigation).

**Common mistakes:**
- Using Chips for "Pick one of three" — Filter Chips are multi-select; users will assume they can pick multiple, then be confused when only one stays selected.
- Using Tabs for filtering — Tabs imply panel swap; if the surface beneath is the same list with different filters applied, that's a Filter Row job.
- Using Segmented Toggle for 6+ options — exceeds visual scannability; switch to Tabs (with overflow menu) or a dropdown.

## 2. Anatomy

```
[  Tickets  ] [  Parking  ] [  Tab  ] [  Tab  ]
─────────────
     ↑ Cobalt underline = active
```

A tab strip is built from:

| Part | Description |
|---|---|
| **Tab item** | A `<button role="tab">` rendering a label, optional leading icon, and optional trailing badge. |
| **Active indicator** | 2px Cobalt underline anchored to the bottom of the strip. Slides between tabs when activation changes. When JS mounts a real sliding indicator element, it adds `.vs-tabs--has-indicator` to the `.vs-tabs` root — this suppresses the per-item CSS `::after` underline fallback so the two don't double up. Present only when the interactive indicator is active. |
| **Bar baseline** | 1px `--vs-color-outline-variant` line spanning the full strip width — the indicator sits on top of this line so the active tab visually "lifts" the baseline. |
| **Scroll affordance** (scrollable mode only) | Chevron buttons left/right of the strip — page the strip by ~80% of its visible width. |

## 3. Dimensions & tokens

### 3.1 Sizing

| Property | Large | Small |
|---|---|---|
| Tab height | 48px | 36px |
| Horizontal padding | `--vs-space-lg` (16px) | `--vs-space-md` (12px) |
| Inter-tab gap | 0 — tabs sit flush; the underline is the only visual separator | 0 |
| Label role | `@include t-body` | `@include t-minor` |
| Underline thickness | 2px | 2px |
| Underline radius | `--vs-radius-full` | `--vs-radius-full` |
| Indicator transition | `left, width var(--vs-duration-base) var(--vs-ease-standard)` | same |
| Hit target | full tab height × at-least-44px width | full tab height × at-least-44px width |

### 3.2 Token map (on light surface — default)

| Property | Token | Value |
|---|---|---|
| Tab bar bg | `--vs-color-surface` | `#FFFFFF` |
| Bar baseline | `1px solid --vs-color-outline-variant` | `#EFEFF6` |
| Inactive label color | `--vs-color-on-surface` | `#04092C` |
| Inactive label weight | `--t-w-regular` (400) | — |
| Hover preview underline | `2px --vs-color-outline` | `#D3D3DC` |
| Hover bg (optional, for dense strips) | `--vs-color-surface-container-low` | — |
| Active label color | `--vs-color-on-surface` | `#04092C` |
| Active label weight | `--t-w-bold` (500–700 step depending on role token availability — explicit `--t-w-bold` override) | — |
| Active indicator | `--vs-color-primary` | `#1C6CDC` |
| Disabled label | `--vs-color-on-surface-4` | `#A0A2B3` |
| Focus ring | `--vs-focus-ring-color` (Cobalt) | `#1C6CDC` |
| Scroll chevron — color | `--vs-color-on-surface` | `#04092C` |
| Scroll chevron — disabled color | `--vs-color-on-surface-4` | `#A0A2B3` |

### 3.3 Token map (on dark surface — e.g. event hero)

| Property | Token | Value |
|---|---|---|
| Tab bar bg | `--vs-color-surface-dark` | `#04092C` |
| Bar baseline | `1px solid --vs-color-surface-dark-dim` | `#211A58` |
| Inactive label color | `--vs-color-on-surface-dark-2` | `rgba(255,255,255,0.70)` |
| Active label color | `--vs-color-on-surface-dark` | `#FFFFFF` |
| Active indicator | `--vs-color-primary` | `#1C6CDC` |
| Hover preview underline | `2px --vs-color-on-surface-dark-3` | — |

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Large (default) | `vs-tabs` | 48px height, `@include t-body` (16px) label | Page-level tabs on **desktop and tablet** (≥ 768px) — event detail, account section, listing toggle. Also the right size when tabs are the page's primary in-page nav, regardless of viewport. |
| Small | `vs-tabs--small` | 36px height, `@include t-minor` (14px) label | Page-level tabs on **mobile** (< 768px) — same role, denser fit. Also the right size when tabs are nested inside a card, modal, or sidebar at any viewport — anywhere the tab strip is one of several controls in tight vertical rhythm. |
| Scrollable | `vs-tabs--scrollable` | strip overflows + scrolls; chevron pagers | Labels too long for the container, or viewport narrower than the strip's intrinsic width |
| Equal-width | `vs-tabs--equal` | each item `flex: 1` | Only when the consuming layout demands equal-width tabs |
| Sliding indicator | `vs-tabs--has-indicator` (JS-applied) | suppresses per-item `::after`; `.vs-tabs__indicator` element slides | Applied automatically when the interactive indicator mounts |

> **Size rule recap.** When the same tab strip is rendering at a page level, follow the system-wide convention: **Large on desktop, Small on mobile.** When the tab strip is nested inside a smaller container (card, modal, sidebar), use **Small** regardless of viewport — the container's density wins.

### 4.1 Scroll modes — non-scrolling vs scrollable

**Non-scrolling (default)** — the strip distributes its tabs across the container width and never overflows. Use when:
- Tab labels are short.
- Total tab count × max label width fits the container at the **smallest** breakpoint the strip needs to support.

Layout: `display: flex; gap: 0;` with each tab `flex: 0 0 auto;` (intrinsic width). At Large, the strip aligns left; if the consuming layout demands equal-width tabs, set `.vs-tabs--equal` and each item gets `flex: 1`.

**Scrollable** — the strip extends beyond the container and scrolls horizontally, with chevron pagers on each end. Use when:
- Labels are long enough that the non-scrolling form would truncate.
- The strip needs to fit a viewport narrower than the strip's intrinsic width.

Layout: `overflow-x: auto; scroll-snap-type: x mandatory;` with each tab `scroll-snap-align: start;`. Chevron buttons sit outside the scroll container (not inside it) so they remain visible while the strip scrolls.

### 4.2 Tab-count rules

A tab strip should hold **2 to 5 tabs**. Below 2 there is nothing to switch between; above 5 the labels become too dense to scan.

| Count | Non-scrolling default | Scrollable variant |
|---|---|---|
| 2 | Always fits. | Available — pair with chevrons if the consuming surface is < 320px. |
| 3 | Fits in most containers ≥ 480px. | Available for narrow containers. |
| 4 | Fits ≥ 600px; consider Small size below 600px. | Recommended below 600px. |
| 5 | Fits ≥ 720px; consider Small size below 720px. | Recommended below 720px. |
| 6+ | Not allowed. | Not allowed — split the tabs into two strips, use a dropdown facet, or rethink the IA. |

## 5. States

| State | Label color | Label weight | Underline |
|---|---|---|---|
| **Enabled** (inactive) | `--vs-color-on-surface` | `--t-w-regular` (400) | none |
| **Hover** (inactive) | `--vs-color-on-surface` | `--t-w-regular` | 2px `--vs-color-outline` (preview underline — half-strength) |
| **Active** (selected) | `--vs-color-on-surface` | `--t-w-bold` (700) | 2px `--vs-color-primary` (Cobalt) |
| **Disabled** | `--vs-color-on-surface-4` | `--t-w-regular` | none |
| **Focus-visible** | inherits state color | inherits | (state underline) + 2px Cobalt outline ring offset 4px around the label |

> **Active uses Bold (700), not Medium.** The tab spec uses one weight step heavier than other selection treatments because the underline is short relative to the surrounding chrome — without the bolder weight, "active" is hard to read at a glance, especially at Small size. This is consistent with `.vs-nav-item--active` in the bar header treatment (Part A above).

Web is light-only (Vince, July 7 2026); dark theming is an APP concern. (The dark-surface token map in §3.3 is an on-dark-surface color variant — e.g. tabs on an event hero — not a theme.)

## 6. Rules — do / don't

- Exactly one tab is always active — "none selected" is invalid (radio semantics).
- 2–5 tabs only (§4.2); 6+ is not allowed in either mode.
- Chevron pagers sit **outside** the scroll container so they stay visible while the strip scrolls.
- The sliding indicator and the per-item `::after` underline never render together (`.vs-tabs--has-indicator` suppresses the fallback).
- **When NOT to use:** filtering a list → Filter Chips (`chips-and-filter-row.md`); view-mode toggle of the same data → Segmented Toggle (`inputs.md` Part D); sequential steps → Stepper (`progress-indicators.md`).
- Platform boundary: this spec is web-only; the app equivalent is `components-tabs.md` (app package).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Tab labels | 2–5 short section names | Page IA | Long labels → scrollable mode (§4.1); labels never wrap or truncate mid-strip | < 2 tabs → don't render a strip |
| Trailing badge (optional) | count on a tab | `components-badges.md` Family 5 | "99+" max | omit badge |
| Leading icon (optional) | registry icon | `icons.md` registry only | — | omit icon |
| Panels | one `role="tabpanel"` per tab | consuming page | — | inactive panels carry `hidden` |

## 8. Copy & voice

Tab labels are Title Case, one-to-two words ("Tickets", "Parking", "Theater"). Labels name the *content* of the panel, not the action ("Parking", never "See Parking"). No terminal punctuation. Voice: neutral wayfinding — no urgency or celebration in tab labels.

## 9. Reference markup & CSS

```html
<div class="vs-tabs" role="tablist" aria-label="Listing facets">
  <button role="tab" id="tab-tickets" aria-controls="panel-tickets" aria-selected="true" class="vs-tab-item">Tickets</button>
  <button role="tab" id="tab-parking" aria-controls="panel-parking" aria-selected="false" class="vs-tab-item">Parking</button>
</div>
<div role="tabpanel" id="panel-tickets" aria-labelledby="tab-tickets"> … </div>
<div role="tabpanel" id="panel-parking" aria-labelledby="tab-parking" hidden> … </div>
```

```css
.vs-tabs {
  position: relative;
  display: flex;
  gap: 0;
  border-bottom: 1px solid var(--vs-color-outline-variant);
}
.vs-tabs--scrollable {
  overflow-x: auto;
  scroll-snap-type: x mandatory;
  scrollbar-width: none;
}
.vs-tabs--scrollable::-webkit-scrollbar { display: none; }

.vs-tab-item {
  position: relative;
  height: 48px;                      /* large */
  padding: 0 var(--vs-space-lg);
  background: transparent;
  border: none;
  font-family: inherit;
  font-size: var(--t-body-size);
  font-weight: var(--t-w-regular);
  letter-spacing: var(--t-body-ls);
  line-height: var(--t-body-lh);
  color: var(--vs-color-on-surface);
  cursor: pointer;
  scroll-snap-align: start;
  transition: color var(--vs-duration-fast) var(--vs-ease-standard);
}
.vs-tabs--small .vs-tab-item {
  height: 36px;
  padding: 0 var(--vs-space-md);
  font-size: var(--t-minor-size);
}

.vs-tab-item:hover:not([aria-selected="true"]):not(:disabled)::after {
  content: '';
  position: absolute;
  bottom: -1px; left: var(--vs-space-lg); right: var(--vs-space-lg);
  height: 2px;
  background: var(--vs-color-outline);
  border-radius: var(--vs-radius-full);
}
.vs-tab-item[aria-selected="true"] {
  font-weight: var(--t-w-bold);
}
.vs-tab-item[aria-selected="true"]::after {
  content: '';
  position: absolute;
  bottom: -1px; left: var(--vs-space-lg); right: var(--vs-space-lg);
  height: 2px;
  background: var(--vs-color-primary);
  border-radius: var(--vs-radius-full);
  transition: left var(--vs-duration-base) var(--vs-ease-standard),
              right var(--vs-duration-base) var(--vs-ease-standard);
}
.vs-tab-item:disabled {
  color: var(--vs-color-on-surface-4);
  cursor: not-allowed;
}
.vs-tab-item:focus-visible {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color);
  outline-offset: -4px;              /* sit just inside the tab edge */
  border-radius: var(--vs-radius-2xs);
}
```

### Scrollable chrome + sliding indicator (as shipped in the contact-sheet demo)

```css
/* Scroll chevrons for vs-tabs--scrollable. Sit outside the scroll container. */
.vs-tabs-scroller {
  display: flex;
  align-items: stretch;
  gap: var(--vs-space-2xs);
}
.vs-tabs-scroller .vs-tabs { flex: 1 1 auto; min-width: 0; }
.vs-tabs-chevron {
  flex: 0 0 auto;
  width: 32px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: var(--vs-color-surface);
  border: none;
  border-bottom: 1px solid var(--vs-color-outline-variant);
  color: var(--vs-color-on-surface);
  cursor: pointer;
  font-size: var(--t-body-size);
  line-height: 1;
}
.vs-tabs-chevron:disabled { color: var(--vs-color-on-surface-4); cursor: not-allowed; }

/* Interactive tabs — shared sliding indicator overrides per-item ::after.
   The indicator's left/width is set via JS based on the active tab's bounds. */
.vs-tabs--has-indicator .vs-tab-item[aria-selected="true"]::after { display: none; }
.vs-tabs__indicator {
  position: absolute;
  bottom: -1px;
  height: 2px;
  background: var(--vs-color-primary);
  border-radius: var(--vs-radius-full);
  pointer-events: none;
  will-change: left, width;
  transition: left var(--vs-duration-base) var(--vs-ease-standard),
              width var(--vs-duration-base) var(--vs-ease-standard);
}
```

## 10. Accessibility

- `role="tablist"` on the strip; `role="tab"` on each item; `role="tabpanel"` on each content panel.
- Bidirectional linkage: tab `aria-controls="<panelId>"`; panel `aria-labelledby="<tabId>"`.
- Selected tab: `aria-selected="true"`. Unselected: `aria-selected="false"` (explicitly — do not omit).
- Inactive panels are `hidden` (the attribute, which removes them from the a11y tree) — not just visually hidden.
- Keyboard: **Tab** enters the strip and lands on the selected tab. **Arrow Left / Right** moves between tabs and activates as you go (so panel changes follow focus). **Home / End** jump to the first / last tab. **Tab** again moves focus into the active panel.
- Scrollable mode: chevrons must be real `<button>` elements with `aria-label="Scroll tabs left"` / `…right`, and they `disabled` when the strip is at the corresponding scroll edge.
- Focus ring lands on the label area, offset inward 4px so it does not get clipped by the strip's bottom border.

## 11. Anti-drift contract

> **You may change:** tab labels and count (2–5) per §7, and variant selection (size / scroll mode / equal-width) per §4.
> **You may NOT change:** class names, DOM structure, token bindings, states, heights, indicator behavior, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART C — BADGE (pointer)

> **Canonical spec → `components-badges.md`, Family 5 — Notification & Count.** That file owns the count / max-count / dot / online-status overlay badges end-to-end (values, `.vs-badge` reference CSS + markup, border-matches-parent-surface rule, aria model). This file does not restate it — an earlier duplicated copy here drifted from the canonical values and was retired July 6 2026 (see the Superseded footnote).

Navigation-context usage rules (the only content this part owns):

- Badges overlay **navigation chrome** — icon buttons in the bar/drawer (e.g. unread count on an account or tickets icon). Parent element needs `position: relative`.
- The badge itself is `aria-hidden="true"`; the count is communicated via the parent's `aria-label` (e.g. `aria-label="My Tickets, 3 unread"`).
- Never rely on badge color alone to communicate meaning.
- A count on a **tab** is the same Family 5 badge in the Tab item's trailing-badge slot (Part B §2).

## 11. Anti-drift contract

> **You may change:** nothing here — compose `components-badges.md` Family 5.
> **You may NOT change:** the pointer — never re-spec badge values in this file.

---

# PART D — SEARCH BAR

> The type-ahead discovery input (`.vs-search`): a **44px pill** field with a leading search glyph, trailing clear button, optional Cancel button (mobile pattern), and a dropdown panel (`.vs-search__panel`) whose result rows are Search List Items (`.vs-sli` — `components-search-list-item.md`). It is NOT a generic text field — that's `inputs.md` Part A — and it is not the app search (`components-search-bar.md`, app package).

> **Resolution (Vince ruling, July 7 2026):** there is **one** `.vs-search` family — the shipped contact-sheet 44px pill documented below. The July 6 Phase-2 finding of a wholesale divergence (this part previously described a 40px / `--vs-radius-sm` / expand-on-focus implementation that collided with the pill family the Search List Item composes with) is closed: "44px is correct." The retired implementation lives only in the Superseded footnote — never build from it.

## 1. Purpose & where used

The search bar is the primary discovery tool in VS — it is the most important UI element in the product. It appears in the top navigation on desktop (Part A composes it — see the Part A §3 sizing rows: search field 44px, `--vs-radius-full`), as a full-width, prominent element on the mobile home screen, and as the input atop geolocation pickers (City/ZIP) and recent-search recall panels.

Demo: `vs-web-contact-sheet.html` → Inputs & Selection tab → Search Bar (input states · geolocation dropdown panels · Search List Item matrix).

## 2. Anatomy

```
[ (🔍)  Search by City or ZIP              ]        ← rest: 44px pill, container-low fill
[ (🔍)  Taylor Swift                  (✕)  ] Cancel  ← focused + has-value, mobile Cancel beside
┌ .vs-search__panel ────────────────────────┐
│ [ (🔍)  Ch                              ] │        ← field, uncapped inside the panel
│  (➤)  Current Location        .vs-sli     │
│        Chicago, IL             .vs-sli    │
└───────────────────────────────────────────┘
```

| Sub-element | Class | Notes |
|---|---|---|
| Container | `.vs-search` | Position anchor only — `position: relative`, `max-width: 360px` default. The pill chrome does NOT live here. |
| Leading glyph | `.vs-search__icon` | 20×20 registry search glyph (`icons.md`), absolutely positioned at the leading edge, decorative. |
| Input | `.vs-search__input` | Carries the entire pill chrome: 44px height, `--vs-radius-full`, fills, focus shadow, type tokens. |
| Clear button | `.vs-search__clear` | 20×20, absolutely positioned at the trailing edge; rendered only when the input has value. |
| Cancel button | `.vs-search__cancel` | 32px outlined Cobalt pill; a **sibling** of `.vs-search` in a flex row (mobile pattern), never a child. |
| Dropdown panel | `.vs-search__panel` | White surface, `--vs-radius-lg`, soft shadow, `--vs-space-md` padding; wraps the field + result rows. |
| Result rows | `.vs-sli` | Own component — `components-search-list-item.md`. Compose, never restate. |

## 3. Dimensions & tokens

### 3.1 Sizing

| Property | Value |
|---|---|
| Field height | `44px` /* component-locked — matches Part A §3 sizing row */ |
| Field radius | `--vs-radius-full` (pill) |
| Field width | Set by the surrounding layout — `max-width: 360px` default /* component-locked */; uncapped inside `.vs-search__panel` |
| Input padding | `0 var(--vs-space-lg) 0 44px` — the `44px` leading pad clears the absolute icon /* component-locked */ |
| Icon inset | `left: 14px`, vertically centered /* component-locked — optical inset inside the pill */ |
| Clear inset / size | `right: 12px`, `20×20px` /* component-locked */ |
| Clear clearance | With a value present the input takes `padding-right: 40px` so text clears the ✕ /* component-locked; the shipped demo applies it inline */ |
| Cancel button | `32px` tall, `padding: 0 12px`, `1.5px` outline /* component-locked */, `--vs-radius-full` |
| Panel | `--vs-radius-lg` (16px) · `--vs-space-md` padding · in-panel field gets `margin-bottom: var(--vs-space-sm)` |

### 3.2 Token map

| Property | Token | Resolves |
|---|---|---|
| Input bg (rest) | `--vs-color-surface-container-low` | `#F8F8FB` |
| Input bg (hover) | `--vs-color-surface-container` | `#EFEFF6` |
| Input bg (focused) | `--vs-color-surface` | `#FFFFFF` |
| Focus shadow | `0 1px 2px rgba(4,9,44,0.08), 0 4px 16px rgba(4,9,44,0.10)` /* component-locked — bespoke soft shadow, deliberately softer than the `--vs-elev-*` scale; logged binding candidate */ | — |
| Border | none — the pill is borderless in every state | — |
| Placeholder text | `--vs-color-on-surface-3` | `#717488` |
| Input text | `--vs-color-on-surface` · `--t-body-size/-w/-ls` | `#04092C` · 16/400 |
| Search icon (rest) | `--vs-color-on-surface-3` | `#717488` |
| Search icon (focused / has-value) | `--vs-color-primary` | `#1C6CDC` |
| Clear (✕) icon | `--vs-color-on-surface-3` → hover `--vs-color-on-surface` + bg `--vs-color-surface-container` | — |
| Cancel button | border + text `--vs-color-primary`; hover bg `--vs-color-info-container`; label `--t-detail-size/-w-med/-ls-med` | `#1C6CDC` · `#D6E6FD` · 12/500 |
| Panel surface | `--vs-color-surface` | `#FFFFFF` |
| Panel shadow | `0 1px 2px rgba(4,9,44,0.08), 0 8px 32px rgba(4,9,44,0.14)` /* component-locked — bespoke soft shadow; logged binding candidate */ | — |
| Transitions | `150ms` on icon color / input bg / shadow /* component-locked — predates the motion vocabulary; logged `--vs-duration-fast` candidate */ | — |

### 3.3 Dropdown panel & rows

The panel (`.vs-search__panel`) owns elevation and padding; it wraps the field (uncapped, `--vs-space-sm` gap below) and a stack of Search List Items. Row anatomy, tokens, and states (rest / selected / pressed / ghost, the Cobalt info-container selection family) are owned end-to-end by `components-search-list-item.md` — this part never restates them.

## 4. Variants & modifiers

| Variant | Class / structure | What changes | When to choose it |
|---|---|---|---|
| Default | `.vs-search` | 360px cap, standalone field | Nav slot (Part A), inline field |
| With Cancel (mobile) | flex row (`gap: --vs-space-sm`): `.vs-search` at `flex: 1` + `.vs-search__cancel` | Cancel appears beside the field | Mobile focused-search pattern |
| In-panel | `.vs-search__panel > .vs-search` | `max-width: none`, `margin-bottom: --vs-space-sm`; `.vs-sli` rows below | Geolocation / type-ahead dropdowns |
| Demo-state: focused | `vs-search--focused` | forces the focused visual statically | docs/screenshots only |
| Demo-state: has value | `vs-search--has-value` | forces the filled visual statically | docs/screenshots only |

One geometry everywhere: the field is 44px in every context — width comes from the surrounding layout, never from size modifiers.

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| Rest | — | `--vs-color-surface-container-low` fill, borderless pill, neutral icon, placeholder visible |
| Hover | `:hover` on the input | fill → `--vs-color-surface-container` |
| Focused | `:focus` (demo: `--focused`) | fill → `--vs-color-surface`; soft focus shadow; icon → `--vs-color-primary` |
| Has value | input non-empty (demo: `--has-value`) | icon stays Cobalt; `__clear` renders at the trailing edge; input takes the 40px trailing clearance |
| Open (suggesting) | typing / focusing a picker field | `.vs-search__panel` renders below with `.vs-sli` rows; `aria-expanded="true"` |
| Committed | value present, focus moved on (e.g. results page) | keeps the white fill + shadow + `__clear`; no Cancel |

Keyboard behavior:

| Key | Action |
|---|---|
| Type | Opens / filters the panel rows |
| Arrow Down / Up | Moves the `--selected` highlight through the rows (`components-search-list-item.md` §10) |
| Enter | Submits the query or commits the highlighted row |
| Escape | Clears the input or closes the panel |

## 6. Rules — do / don't

- The search field is always this component — never a hand-rolled `<input>` (and never `inputs.md`'s generic text field restyled).
- Search accents are **Cobalt only** — teal is never used in search (April 2026 color-role rule; teal stays on toggles).
- The pill chrome lives on `.vs-search__input` — never move fills, radius, or the focus shadow onto the container.
- Panel result rows are **`.vs-sli` only** (`components-search-list-item.md`) — never bespoke row markup, and never the retired `__suggestions` list (see Superseded footnote).
- The panel owns elevation and padding; rows never carry their own shadow; the field inside a panel is uncapped.
- Cancel is the family's own `__cancel` member — don't substitute a `.vs-btn`; it is a sibling of `.vs-search`, never nested inside it.
- **When NOT to use:** free-form form input → `inputs.md` Part A; filtering an already-loaded list → Filter Row (`chips-and-filter-row.md` Part B).
- Platform boundary: this spec is web-only; the app equivalent is `components-search-bar.md` (app package) — also a pill, but its own geometry and tokens.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Placeholder | Context-appropriate invitation (e.g. "Search by City or ZIP", "Search events, teams, artists…") | Surface config | single line | never empty |
| Query | User-typed text | user input | input scrolls natively | placeholder shows |
| Panel rows | `.vs-sli` rows — "Current Location", city/ZIP matches, performer/venue/recent-search results (slot contracts per `components-search-list-item.md` §7) | Search / geolocation service | panel grows with content; row text truncates per the SLI spec | typed query with no matches → fall back to the Current Location row (shipped demo); nothing to show → panel closed (`aria-expanded="false"`) |

Row imagery (performer avatars, venue logos) resolves through the SLI spec → `performer-images.md` — catalog-first, never a hardcoded URL.

## 8. Copy & voice

- **Placeholder:** sentence case, invitational, ellipsis allowed ("Search events, teams, artists…"). Relatable voice — plain words, no jargon.
- **Cancel label:** "Cancel" — Title Case, verbatim.
- **Clear button:** icon-only; accessible name "Clear search".
- **Row copy:** data echoes per `components-search-list-item.md` §8 — results render verbatim, no invented or promotional copy inside the dropdown.

## 9. Reference markup & CSS

```html
<!-- Rest -->
<div class="vs-search">
  <svg class="vs-search__icon" width="20" height="20" viewBox="0 0 20 20" fill="none" aria-hidden="true"><!-- iconSearch (icons.md registry) --></svg>
  <input class="vs-search__input" type="search" placeholder="Search by City or ZIP" aria-label="Search">
</div>

<!-- Focused + has value: white fill, soft shadow, Cobalt icon, clear button -->
<div class="vs-search vs-search--focused vs-search--has-value">
  <svg class="vs-search__icon" width="20" height="20" viewBox="0 0 20 20" fill="none" aria-hidden="true"><!-- iconSearch --></svg>
  <input class="vs-search__input" type="search" value="Taylor Swift" aria-label="Search" style="padding-right: 40px;"><!-- trailing clearance for the ✕ — component-locked -->
  <button class="vs-search__clear" type="button" aria-label="Clear search">
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- clear ✕ glyph --></svg>
  </button>
</div>

<!-- Mobile pattern — field + Cancel in a flex row (Cancel is a SIBLING, never a child) -->
<div style="display: flex; align-items: center; gap: var(--vs-space-sm);">
  <div class="vs-search" style="flex: 1;">
    <svg class="vs-search__icon" width="20" height="20" viewBox="0 0 20 20" fill="none" aria-hidden="true"><!-- iconSearch --></svg>
    <input class="vs-search__input" type="search" placeholder="Search by City or ZIP" aria-label="Search">
  </div>
  <button class="vs-search__cancel" type="button">Cancel</button>
</div>

<!-- Open dropdown — panel wraps the field + Search List Item rows -->
<div class="vs-search__panel">
  <div class="vs-search vs-search--focused vs-search--has-value">
    <svg class="vs-search__icon" width="20" height="20" viewBox="0 0 20 20" fill="none" aria-hidden="true"><!-- iconSearch --></svg>
    <input class="vs-search__input" type="search" value="Ch" aria-label="Search location">
  </div>
  <!-- rows: components-search-list-item.md — never bespoke row markup -->
  <div class="vs-sli">
    <span class="vs-sli__icon"><svg viewBox="0 0 24 24" aria-hidden="true"><!-- iconLocationDot --></svg></span>
    <div class="vs-sli__body"><div class="vs-sli__title">Current Location</div></div>
  </div>
  <div class="vs-sli"><div class="vs-sli__body" style="padding-left:36px;"><div class="vs-sli__title">Chicago, IL</div></div></div>
</div>
```

The `--focused` / `--has-value` classes are static demo-state modifiers (docs/screenshots); live builds derive the same visuals from `:focus` and input value, and render `__clear` only when a value is present.

```css
/* Container — position anchor only; the pill chrome lives on the input */
.vs-search {
  position: relative;
  max-width: 360px;                 /* component-locked — default field cap; panels un-cap it */
}

.vs-search__icon {
  position: absolute;
  left: 14px;                       /* component-locked — optical inset inside the pill */
  top: 50%;
  transform: translateY(-50%);
  color: var(--vs-color-on-surface-3);
  pointer-events: none;
  transition: color 150ms;          /* component-locked — predates the motion vocabulary (logged) */
}

.vs-search__input {
  width: 100%;
  height: 44px;                     /* component-locked — pill height (Part A §3 sizing row) */
  padding: 0 var(--vs-space-lg) 0 44px;   /* leading 44px clears the absolute icon — component-locked */
  background: var(--vs-color-surface-container-low);
  border: none;
  border-radius: var(--vs-radius-full);
  font-size: var(--t-body-size);
  font-weight: var(--t-body-w);
  letter-spacing: var(--t-body-ls);
  color: var(--vs-color-on-surface);
  font-family: inherit;
  transition: background 150ms, box-shadow 150ms;   /* component-locked — predates the motion vocabulary (logged) */
}
.vs-search__input::placeholder { color: var(--vs-color-on-surface-3); }
.vs-search__input:hover { background: var(--vs-color-surface-container); }

.vs-search__input:focus,
.vs-search--focused .vs-search__input {
  outline: none;
  background: var(--vs-color-surface);
  box-shadow: 0 1px 2px rgba(4,9,44,0.08), 0 4px 16px rgba(4,9,44,0.10);   /* component-locked — bespoke soft focus shadow (logged --vs-elev-* candidate) */
}
.vs-search--focused .vs-search__icon,
.vs-search--has-value .vs-search__icon {
  color: var(--vs-color-primary);
}

/* Trailing clear (✕) — rendered only when the input has value */
.vs-search__clear {
  position: absolute;
  right: 12px;                      /* component-locked — trailing inset inside the pill */
  top: 50%;
  transform: translateY(-50%);
  width: 20px;                      /* component-locked */
  height: 20px;                     /* component-locked */
  border: none;
  background: transparent;
  padding: 0;
  color: var(--vs-color-on-surface-3);
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
}
.vs-search__clear:hover { color: var(--vs-color-on-surface); background: var(--vs-color-surface-container); }

/* Cancel button (mobile pattern) — sits to the right of the field, outside .vs-search */
.vs-search__cancel {
  border: 1.5px solid var(--vs-color-primary);   /* component-locked — outline weight */
  background: transparent;
  color: var(--vs-color-primary);
  height: 32px;                     /* component-locked */
  padding: 0 12px;                  /* component-locked */
  border-radius: var(--vs-radius-full);
  font-family: inherit;
  font-size: var(--t-detail-size);
  font-weight: var(--t-detail-w-med);
  letter-spacing: var(--t-detail-ls-med);
  cursor: pointer;
  flex-shrink: 0;
}
.vs-search__cancel:hover { background: var(--vs-color-info-container); }

/* Dropdown panel — owns elevation + padding; rows are .vs-sli (components-search-list-item.md) */
.vs-search__panel {
  background: var(--vs-color-surface);
  border-radius: var(--vs-radius-lg);   /* 16px */
  box-shadow: 0 1px 2px rgba(4,9,44,0.08), 0 8px 32px rgba(4,9,44,0.14);   /* component-locked — bespoke soft panel shadow (logged --vs-elev-* candidate) */
  padding: var(--vs-space-md);
  width: 100%;
}
.vs-search__panel .vs-search { max-width: none; margin-bottom: var(--vs-space-sm); }
```

## 10. Accessibility

- `<input type="search">` with an `aria-label` (or visible label). When a panel attaches, use the combobox pattern: `role="combobox"`, `aria-expanded`, `aria-controls` pointing at the panel's list.
- Panel list: `role="listbox"`; each `.vs-sli` row is a `role="option"` with `aria-selected` (see `components-search-list-item.md` §10).
- `__clear` and `__cancel` are real `<button>`s; the clear button carries `aria-label="Clear search"`.
- The search icon is decorative — `aria-hidden="true"`.
- The shipped CSS suppresses the default outline (`outline: none`); the fill-change + shadow + Cobalt icon is the focus indicator — never remove those without restoring a visible `:focus-visible` treatment.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (placeholder, query, panel rows) and composition per §4.
> **You may NOT change:** class names, DOM structure, token bindings, states, geometry, or copy-case rules — unless the task input directly specifies the change. Never rebuild the superseded 40px / `--vs-radius-sm` / expand-on-focus implementation (Superseded footnote) — the 44px shipped pill is canon (Vince, 2026-07-07).
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART E — BREADCRUMB

> A wayfinding trail of ancestor links ending in the non-interactive current page. It complements (never replaces) primary navigation. It is NOT a Stepper — linear flows use `progress-indicators.md` Part A.

## 1. Purpose & where used

A breadcrumb shows the user's location in the site hierarchy and provides a fast path back to ancestor pages.

**When to use:**
- Category-driven content with clear parent/child structure (Sports → MLB Baseball → New York Yankees)
- Search-result detail pages where the user arrived deep without clicking through ancestors
- Long-tail content where the page title alone doesn't reveal context

**When NOT to use:**
- Single-level pages (Home, Account, Cart) — there's no hierarchy to express
- Linear flows (checkout, sign-up) — use a Stepper instead
- Pages with only one parent that's already named in the page title

## 2. Anatomy

```
Sports / MLB Baseball / New York Yankees
  ↑         ↑                  ↑
 link      link            current (not a link)
```

| Part | Required |
|---|---|
| Segments | At least 2 (otherwise nothing to navigate "up" to) |
| Separator | Required — slash `/` between segments |
| Current page segment | Required — last segment, never a link |
| Ancestor segments | Required when not collapsed — each is a link to that level |
| Truncation ellipsis | Required when collapsed (see Truncation / Mobile rules, §4) |

Classes: `.vs-breadcrumb` (nav) > `.vs-breadcrumb__list` (ol) > `.vs-breadcrumb__item` (li) holding `.vs-breadcrumb__link` / `.vs-breadcrumb__sep` / `.vs-breadcrumb__current` / `.vs-breadcrumb__collapse`.

## 3. Dimensions & tokens

> **Type rule:** breadcrumb uses the `--t-minor` role (14px / Regular 400) with the link variant tokens applied to ancestor segments only. Mobile may step down to `--t-detail` (12px) when horizontal space is tight; do not change role within the same breadcrumb instance.

### 3.1 Type & state mapping

| Element | Type token | Color token | State |
|---|---|---|---|
| Ancestor segment (default — at rest) | `--t-minor-size` / `--t-minor-w` | `--vs-color-on-surface-2` (`#474B5E`) | **No underline** — renders as plain text |
| Ancestor segment (hover) | same | `--vs-color-primary` (`#1C6CDC`) | **Underline appears** via `--t-minor-link-td/-tdt/-tdo/-tdsi` |
| Ancestor segment (focus-visible) | same | `--vs-color-primary` (mirrors hover — see §5) | underline + `outline: 2px solid var(--vs-focus-ring-color)` offset 2px (no underline at rest) |
| Current segment | `--t-minor-size` / `--t-w-medium` (500) | `--vs-color-on-surface` (`#04092C`) | No underline — `aria-current="page"` |
| Separator `/` | `--t-minor-size` / `--t-minor-w` | `--vs-color-on-surface-3` (`#717488`) | `aria-hidden="true"` |
| Collapsed `…` button (at rest) | `--t-minor-size` / `--t-w-medium` | `--vs-color-on-surface-2` | No underline at rest — underline + Cobalt color appear on hover (matches ancestor link behavior) |

The medium weight on the current segment is what differentiates it from the muted ancestor labels — the role stays the same so vertical rhythm is preserved.

### 3.2 Sizing & layout

| Property | Value |
|---|---|
| Container height | `var(--t-minor-lh)` line-height — sits inline with surrounding type |
| Spacing between segment and separator | **en-space** character (U+2002, `&ensp;`) on each side of the `/` separator. Not a CSS gap. *(Updated May 2026 — was em-space U+2003.)* |
| Margin below breadcrumb | `--vs-space-md` (12px) when followed by page title; `--vs-space-lg` (16px) when followed by hero/banner |
| Max width | Inherit from page content max-width; never wider than `--vs-bp-xl` (1440px) |

> **Why en-space, not a CSS gap.** The en-space character is half an em wide at the current font size, so it scales with the type role (and with the mobile step-down to `--t-detail`) automatically. A pixel gap (`--vs-space-2xs`) doesn't track the type scale. Using a Unicode space char also keeps the markup readable when copied as plain text and lets the slash sit naturally on the text baseline without any flex-gap math. Author the markup with literal en-space chars (or `&ensp;` HTML entity) **outside** the link/current spans, so they don't become part of the underlined hover region.
>
> **Why en-space, not em-space (May 2026 change):** The earlier em-space (U+2003 / `&ensp;` is U+2002) made each segment-to-separator gap one full em wide. Across a 3-segment breadcrumb that's 4 em-widths of horizontal whitespace just for spacing, which read as too airy at the page-chrome level. The en-space halves that — slashes sit closer to the segments they bracket, the breadcrumb feels denser and more legible as one wayfinding line.

## 4. Variants & modifiers

### 4.1 Depth variants

| Levels | Pattern | Notes |
|---|---|---|
| **1 level** | `Current` | Renders only when paired with sibling context (e.g. tab subheader). Otherwise omit the breadcrumb entirely. |
| **2 levels** | `Parent / Current` | Most common minimal trail. |
| **3 levels** | `Grandparent / Parent / Current` | Deepest non-collapsed trail before truncation considered. |
| **4+ levels** | `First / … / Parent / Current` | Collapse middle segments behind a `…` token (button or link) that expands the full trail on click. |

### 4.2 Truncation rules

1. **Always render the first segment** (typically the top-level category — gives the user an unambiguous "home" within this hierarchy).
2. **Always render the current segment** (the user's location).
3. Collapse middle segments behind a `…` token when:
   - Total trail length exceeds the container at the current breakpoint, OR
   - There are more than 4 levels regardless of width.
4. The `…` is a real interactive element (link or button) — clicking expands the full trail in place; it must have `aria-label="Show full path"`.

### 4.3 Mobile rule

On viewports `< --vs-bp-sm` (480px):
- Reduce type to `--t-detail` (12px) if needed to keep the trail on a single line.
- If still overflowing after step-down, collapse to `← Parent` pattern: a single back-arrow link to the immediate parent, with the current segment as plain text. This is a degraded form of the breadcrumb, not a separate component.

## 5. States

> **Hover-reveal link rule.** Breadcrumb ancestors are interactive but render as plain text at rest — no underline, no color shift, no weight change. Underlining and the Cobalt color appear together on hover (and on focus-visible). The underline geometry still comes from the `--t-minor-link-*` variant tokens; we just gate it behind `:hover` / `:focus-visible` instead of applying it at rest.
>
> **Why** — at the page-chrome level, breadcrumbs are wayfinding metadata, not a CTA. Underlining every ancestor at rest creates visual noise above the content; the user knows the segments are clickable from cursor change + hover affordance. This is intentionally different from the persistent-underline links used inside body copy.

| State | Trigger | Behavior |
|---|---|---|
| Rest | — | Ancestors plain text, `--vs-color-on-surface-2`, no underline |
| Hover | pointer over ancestor / `…` | Color → `--vs-color-primary` AND underline appears (`--t-minor-link-*`) together |
| Focus-visible | keyboard | Mirrors hover (underline + Cobalt) and adds the focus ring, offset 2px |
| Current | last segment | `--vs-color-on-surface` at `--t-w-medium`; not a link; no hover |

## 6. Rules — do / don't

- Ancestors are **hover-reveal** links (§5) — never persistently underlined. Body-copy links keep persistent underlines; this chrome-level exception applies to wayfinding only.
- En-space chars live **outside** the link spans so the underline never includes them (§3.2).
- First and current segments always render; only middle segments collapse (§4.2).
- The `…` collapse token is a real `<button>`/`<a>` — never a styled `<span>`.
- The breadcrumb complements primary navigation — never replaces it.
- **When NOT to use:** linear flows → Stepper (`progress-indicators.md` Part A); single-level pages → omit.
- Platform boundary: web-only; the app has no breadcrumb equivalent (app wayfinding = App Bar + Bottom Tab Bar, app package).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Ancestor segments | Category-level names, each linking to its level | Site IA hierarchy | Collapse middle segments per §4.2; mobile step-down/degrade per §4.3 | < 2 levels → omit the breadcrumb |
| Current segment | Current page title | Page | Same trail-length rules | required |

Separators and structure never vary with data.

## 8. Copy & voice

Segments echo the real IA names verbatim in Title Case ("MLB Baseball", "New York Yankees") — never rewritten, shortened, or sloganized. Separator is a literal `/`. Neutral wayfinding voice — no punctuation, no decoration.

## 9. Reference markup & CSS

```html
<!-- En-space chars (U+2002) wrap each separator on both sides.
     They sit OUTSIDE the link spans so the underline never includes them.
     (Updated May 2026 — was em-space U+2003.) -->
<nav class="vs-breadcrumb" aria-label="Breadcrumb">
  <ol class="vs-breadcrumb__list">
    <li class="vs-breadcrumb__item">
      <a class="vs-breadcrumb__link" href="/sports">Sports</a>&ensp;<span class="vs-breadcrumb__sep" aria-hidden="true">/</span>&ensp;</li>
    <li class="vs-breadcrumb__item">
      <a class="vs-breadcrumb__link" href="/sports/mlb-baseball">MLB Baseball</a>&ensp;<span class="vs-breadcrumb__sep" aria-hidden="true">/</span>&ensp;</li>
    <li class="vs-breadcrumb__item">
      <span class="vs-breadcrumb__current" aria-current="page">New York Yankees</span>
    </li>
  </ol>
</nav>
```

```css
.vs-breadcrumb {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  /* No CSS gap — segment spacing is owned by the en-space chars (U+2002) in the markup. */
  gap: 0;
  /* type — SCSS: @include t-minor */
  font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w);
  line-height: var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls);
}

.vs-breadcrumb__list {
  display: contents;
  list-style: none;
  margin: 0;
  padding: 0;
}

.vs-breadcrumb__item {
  display: inline-flex;
  align-items: center;
}

/* Ancestor (clickable) — plain text at rest; link variant appears on hover.
   SCSS: do NOT use @include t-minor-link directly — that mixin applies the
   underline at rest. Use @include t-minor and apply the link variant tokens
   only inside :hover / :focus-visible. */
.vs-breadcrumb__link {
  color: var(--vs-color-on-surface-2);
  text-decoration: none;            /* default: no underline at rest */
}
.vs-breadcrumb__link:hover {
  color: var(--vs-color-primary);
  text-decoration: var(--t-minor-link-td);
  text-decoration-thickness: var(--t-minor-link-tdt);
  text-underline-offset: var(--t-minor-link-tdo);
  text-decoration-skip-ink: var(--t-minor-link-tdsi);
}
.vs-breadcrumb__link:focus-visible {
  /* Focus mirrors hover (underline + Cobalt) and adds the focus ring. */
  color: var(--vs-color-primary);
  text-decoration: var(--t-minor-link-td);
  text-decoration-thickness: var(--t-minor-link-tdt);
  text-underline-offset: var(--t-minor-link-tdo);
  text-decoration-skip-ink: var(--t-minor-link-tdsi);
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color);
  outline-offset: 2px;
  border-radius: var(--vs-radius-2xs);
}

/* Current (not a link) */
.vs-breadcrumb__current {
  color: var(--vs-color-on-surface);
  font-weight: var(--t-w-medium);  /* 500 — explicit weight override per typography rule */
}

/* Separator — en-space chars (U+2002) sit OUTSIDE this span in the markup, so the slash
   itself stays minimal and never picks up the underline on link hover. */
.vs-breadcrumb__sep {
  color: var(--vs-color-on-surface-3);
  user-select: none;
}

/* Collapsed token — same hover-reveal rule as ancestor links */
.vs-breadcrumb__collapse {
  color: var(--vs-color-on-surface-2);
  font-weight: var(--t-w-medium);
  text-decoration: none;
}
.vs-breadcrumb__collapse:hover {
  color: var(--vs-color-primary);
  text-decoration: var(--t-minor-link-td);
  text-decoration-thickness: var(--t-minor-link-tdt);
  text-underline-offset: var(--t-minor-link-tdo);
}

/* Mobile step-down */
@media (max-width: 479px) {
  .vs-breadcrumb {
    font-size: var(--t-detail-size);
    line-height: var(--t-detail-lh);
    letter-spacing: var(--t-detail-ls);
  }
}
```

## 10. Accessibility

- Wrap in `<nav aria-label="Breadcrumb">` so screen readers can identify and skip the landmark.
- Use an ordered list `<ol>` — sequence matters.
- Mark the current segment with `aria-current="page"` and render it as plain text (not `<a>`).
- Separators are `aria-hidden="true"` — they are decorative; the list structure carries meaning.
- The collapsed `…` token must be a real `<button>` or `<a>` with an accessible name; do not use a styled `<span>`.
- All interactive segments must meet a 44×44px touch target on mobile (use padding around the link, not min-height that disrupts the line).

## 11. Anti-drift contract

> **You may change:** segment names and depth per §7, and the collapse/mobile treatments per §4.
> **You may NOT change:** class names, DOM structure, token bindings, the hover-reveal rule, en-space spacing, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Superseded values (footnote — never build from this section)

| Date dropped | Where it was | Stale value | Superseded by | Why |
|---|---|---|---|---|
| 2026-07-07 | Part A §5 + Part B §5 | Dark-theme resolution notes (Approach A) | Light-only statements | Dark-mode content removed — web is light-only (Vince, July 7 2026). The §3.3 on-dark-surface token map stays — it is a color variant, not a theme. |
| 2026-07-06 | Part A §9 shell CSS (v1.1, May 2026) | `.vs-app-bar__banner { height: 32px; font-weight: var(--t-detail-w-med); }` | `height: 42px; font-weight: var(--t-detail-w)` | Contradicted this file's own §3.1/§3.2 (banner 42px, `t-detail` 12/400 + bold emphasis) and the shipped contact-sheet demo (`.vsn-banner` 42px, `--t-detail-w`). Sheet + tables agree; the shell block had drifted. |
| 2026-07-06 | Part A §9 shell CSS (v1.1, May 2026) | `.vs-app-bar__bar { height: 64px; }` | `height: 72px` (desktop) | Contradicted §3.1/§4.1 (72 desktop / 64 tablet / 56 mobile) and the shipped demo (72px). |
| 2026-07-06 | Part A §9 shell CSS (v1.1, May 2026) | Single `@media (max-width: 768px)` collapse point that also set `.vs-app-bar__banner { display: none; }`; markup comment "Trust banner (desktop only)" | Ladder-faithful queries at 1180 / 1024 / 489 px; banner renders at every breakpoint | Contradicted the 5-breakpoint ladder (§4.1) and the anatomy ("banner stays full-bleed" on mobile); the shipped demo renders the banner at all five bands and collapses at 1180/1024/489. |
| 2026-07-06 | Old "Badge" section (v1.0) | Dot badge listed as **8×8px**; count font listed as "`--t-nano-w` (700)"; dot border listed as fixed `2px --vs-color-surface-dark` | `components-badges.md` Family 5: dot **10×10px**, count font `--t-nano-w-bold` (700 — `--t-nano-w` resolves 400), border matches the **parent surface** | The section was a pre-consolidation duplicate of the canonical Notification & Count family and had drifted from both the canonical spec and the shipped demo. Whole section replaced by the Part C pointer. |
| 2026-07-06 | Old Breadcrumb "Type & state mapping" (v1.0) | Ancestor focus-visible color listed as `--vs-color-on-surface` | `--vs-color-primary` (focus mirrors hover) | Contradicted this file's own §9 CSS (`:focus-visible { color: var(--vs-color-primary) }`) and the shipped demo (`.vs-bc-link:focus-visible` → primary + underline). |
| 2026-07-07 | Part D §3/§9 (v1.1, May 2026) | Field **40px** tall (nav) / 48px (mobile hero + inline); `--vs-radius-sm` (8px); chrome (fill/border/radius) on the `.vs-search` container | **44px** pill chrome on `.vs-search__input`, `--vs-radius-full`, one geometry in every context | Vince ruling 2026-07-07 — “44px is correct”; the shipped contact-sheet pill family is canon. Closes the July 6 wholesale-divergence flag. |
| 2026-07-07 | Part D §5/§9 focus treatment (v1.1) | 2px `--vs-color-outline-focus` container border + desktop width expand 280→420px on `:focus-within` | Focus = fill `--vs-color-surface` + soft shadow, Cobalt icon; no border, no width change | Vince — 44px shipped pill is canon. |
| 2026-07-07 | Part D §3.2 (v1.1) | Rest bg `--vs-color-surface-container`; placeholder ink `--vs-color-on-surface-4` | Rest bg `--vs-color-surface-container-low` (hover steps to `--vs-color-surface-container`); placeholder `--vs-color-on-surface-3` | Vince — 44px shipped pill is canon. |
| 2026-07-07 | Part D §4 (v1.1) | `vs-search--mobile` / `vs-search--inline` size variants (48px, full-width, no expand) | Retired — single 44px geometry; width from the surrounding layout (`max-width: 360px` default, uncapped in-panel) | Vince — 44px shipped pill is canon. |
| 2026-07-07 | Part D §3.3/§9 dropdown (v1.1) | `.vs-search__suggestions` > `.vs-search__suggestion` list — bg `--vs-color-surface-bright`, `--vs-elev-3`, `--vs-radius-sm`, 44px rows, hover `--vs-color-overlay-dark-8`, `<mark>` Cobalt/medium match highlight | `.vs-search__panel` + `.vs-sli` rows (`components-search-list-item.md`); selection = Cobalt info-container family | Never shipped; duplicated the Search List Item's job and drove the `.vs-search` namespace collision (July 6 finding). Dissolved by the same ruling. |
| 2026-07-07 | Part D §9 clear button (v1.1) | 32×32 flex-member `__clear` toggled via `:has(input:not(:placeholder-shown))` | 20×20 absolutely-positioned `__clear` at the trailing edge, rendered only when a value is present | Vince — 44px shipped pill is canon. |
