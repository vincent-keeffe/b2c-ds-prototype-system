# App Bar (App)

**Platform:** APP · **Category:** Components / Navigation (single-row header primitive) · React Native (iOS + Android)
**Status:** SOLIDIFIED — v1.0 (May 2026; corrections through July 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Navigation → App Bar (7 variants)
**Composes:** registry icons (`shared/icons.md` — `iconArrowLeft`, `iconShare`, `iconBellPlus`, `iconBell`, `iconLocationDot`) · Rewards tier→color mapping shared with the Progress Bar (`components-progress-bar.md`)
**Composed by:** every app screen — `screen-shop.md` · `screen-production-page.md` · `screen-checkout.md` · `screen-ticket-tab.md` · `screen-profile.md`

> A single-row, 48px-tall navigation bar with three content slots (Left · Middle · Right). It is NOT the web Top App Bar — web's is a two-row bar with banner (`web/components-navigation.md` → Top App Bar `(web package)`); the app's App Bar is a much simpler primitive, and this file documents the app primitive only. For persistent root navigation use the Bottom Tab Bar (`components-bottom-tab-bar.md`) — the App Bar handles *this screen's* title, back path, and contextual actions.

---

## 1. Purpose & where used

The app's top chrome on every screen: page title, back navigation, and contextual actions — plus, on Rewards-relevant and browse screens, the rewards-balance pill and the location/currency affordances. It sits directly below the native status bar, **stays fixed**, and content scrolls underneath it. Reserves safe-area-inset-top above (status bar).

## 2. Anatomy

```
┌──────────────────────────────────────────────────────┐
│  [Left]        [Middle / Title]            [Right]   │
└──────────────────────────────────────────────────────┘
   ↑12px         centered, hugs              12px ↑
   padding                                   padding
```

- **Height:** 48px (locked, all platforms)
- **Background:** `--vs-color-surface` (light) / theme-resolved dark
- **Bottom edge:** `--vs-elev-1` shadow when content scrolls beneath; no shadow when at top of scroll (flat against canvas).
- **Horizontal padding:** `--vs-space-md` (12px) each side.
- **Item gap (between consecutive items in any slot):** `--vs-space-sm` (8px).
- **Stays fixed**, content scrolls underneath. Reserves safe-area-inset-top above (status bar).

## 3. Dimensions & tokens

Reuse first — the values below live in the token files; never restate them locally:

| Need | Where it lives |
|---|---|
| Color (theme-resolved) | `tokens/color-tokens.md` — `--vs-color-surface`, `--vs-color-on-surface`, `--vs-color-primary` |
| Spacing | `tokens/spacing-tokens.md` — `--vs-space-md` (12 L/R padding), `--vs-space-sm` (8 item gap), `--vs-space-xs` (4 title pull-left) |
| Type | `tokens/typography.md` — title uses `--t-detail-size` + `--t-detail-w-bold` + `--t-detail-caps-ls` + `--t-detail-caps-tt: uppercase` (12px, 700, tracked, ALL CAPS) per the navbar treatment in source |
| Elevation | `tokens/elevation-tokens.md` — `--vs-elev-1` (fixed headers that content scrolls beneath) |
| Motion | `tokens/motion-tokens.md` — `--vs-duration-base` + `--vs-ease-standard` (scroll-shadow transition) |
| Icons | `shared/icons.md` — back arrow, chevron-down, close |

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Bar height | `48px` /* component-locked */ | — | locked, all platforms |
| Background | `--vs-color-surface` | `#FFFFFF` · `#101435` | theme-resolved (Approach A) |
| Ink (title + icons) | `--vs-color-on-surface` | `#04092C` · `#FFFFFF` | icons inherit `currentColor` |
| Horizontal padding | `--vs-space-md` | 12 · 12 | each side |
| Item gap | `--vs-space-sm` | 8 · 8 | between consecutive slot items |
| Title type | `--t-detail-size` + `--t-detail-w-bold` + `--t-detail-caps-{ls,lh,tt}` | 12px · 700 · tracked · UPPERCASE | single-line nav title |
| Title pull-left | `--vs-space-xs` | 4 · 4 | `__title--left` padding |
| Icon button tap target | `48×48px` /* component-locked */ | — | see Geometry note, §9 |
| Icon button glyph | `32×32px` /* component-locked */ | — | icons ship at 32×32 viewBox, render 1:1 |
| Icon button radius | `--vs-radius-full` | 9999 | circular press state |
| Icon button press layer | `--vs-color-overlay-dark-12` | `#04092C33` · `#FFFFFF33` | `:active` |
| Rewards pill height | `36px` /* component-locked */ | — | per source SVG |
| Rewards pill min-width | `40px` /* component-locked */ | — | source minimum for short content ("$90") |
| Rewards pill padding | `--vs-space-md` | 12 · 12 | hugs longer content |
| Rewards pill type | `--t-minor-size` + `--t-minor-w-bold` + `--t-minor-ls-bold` | 14px · 700 | white label |
| Rewards tier fills | `--vs-color-{secondary,success,primary,trust}` + `on-*` | see §4.3 | tier-mapped, same as Progress Bar |
| Chip button height | `40px` /* component-locked */ | — | location / currency text buttons |
| Chip button padding · gap | `--vs-space-sm` · `--vs-space-xs` | 8 · 4 | no border, no fill |
| Chip button glyph | `20px` /* component-locked */ | — | `iconLocationDot` 24×24 viewBox rendered at 20 |
| Location accent | `--vs-color-tag-indigo-label` | `#312784` · `#9B83F7` | app RNP indigo accent |
| Title-block line 1 | `--t-body-size` + `--t-body-w-bold` + `--t-body-ls-bold` | 16px · 700 | `--vs-color-on-surface` |
| Title-block line 2 | `--t-detail-size` + `--t-detail-w` + `--t-detail-ls` | 12px · 400 | `--vs-color-on-surface-2` |
| Elevation (scrolled) | `--vs-elev-1` | — | fixed header, content scrolls beneath |
| Scroll-shadow motion | `--vs-duration-base` · `--vs-ease-standard` | 220ms · standard | shadow transition |
| Stacking | `--vs-z-nav` | 6000 | sticky nav layer |
| `--preview` radius (demo only) | `--vs-radius-md` | 12 | contact-sheet chrome, never product |

Properties summary (source spec):

```
Direction:           Horizontal
Alignment:           Middle-left (when Title is left-aligned)
                     Center (when Title is centered)
                     (source "Middle-left" = the `__title--left` Left-slot composition — 2026-07-07 centering ruling, §4.1)
Vertical resizing:   Hug content (48 fixed)
Horizontal resizing: Fixed (full device width)
Item spacing:        8
Padding left:        12
Padding right:       12
```

## 4. Variants & modifiers

### 4.1 Slot system

Three slots, each with its own valid set of contents. Pick the composition from the screen's job: root tab screens drop the back button (Left = None); Rewards-relevant screens may show the rewards pill; the Production Page and Location bars are fixed compositions (§4.2–§4.3).

**Content Left**

| Option | What |
|---|---|
| **Button (default)** | Back arrow — icon-only, 32×32 glyph in a 48×48 tap target |
| **2 Buttons** | Back arrow + secondary (e.g. menu, close). 8px gap. |
| **Rewards** | Special pill chip (Rewards balance, e.g. "$90 Rewards" / "120 pts"). **Fill reflects the member's current Rewards tier** (same color mapping as the Progress Bar: Rising Star magenta · Super Fan green · Icon cobalt · Surprise indigo) via `--tier-*` modifiers; label white. Only on Rewards-relevant screens. |
| **None** | No left affordance — used on root tab screens where back navigation doesn't apply |

**Content Middle**

| Option | What |
|---|---|
| **Title (default)** | Page title — `--t-detail-w-bold` + `--t-detail-caps-*` (size + bold weight + the caps tracking/line-height/transform set), single line, truncates with ellipsis. **ALWAYS centered to the bar itself, regardless of what's in the Left or Right slots** (Vince ruling, 2026-07-07). Optical bar-centering must hold even with asymmetric sides — either absolutely center the title within the (relative) bar (`position: absolute; left: 50%; transform: translateX(-50%)`), or use the equal-width-balancer technique when the sides are symmetric (a 48×48 `__spacer` mirrors an icon button; a hidden twin pill mirrors the rewards pill — the shipped demos use this). Left-anchored labels (the Location dropdown lockup) are **Left-slot content**, not middle-slot content — the middle slot itself never left-aligns (`__title--left` is a Left-slot composition, §4.4). *Superseded (2026-07-07):* "Always centered when no Right slot; left-aligned next to back button when Right is None" — and its demo-arbitration parenthetical — replaced by the always-bar-centered rule above. |
| **Title with dropdown** | Label + chevron-down `▼` — taps open a sheet selector. Used for currency, city, etc. Bar-centered per the rule above; a left-anchored dropdown lockup is a **Left-slot** composition (`__title--left`), not this middle option. |
| **Button** | Replaces the title entirely with a CTA. Rare. |
| **None** | No middle content — used for production-page App Bar which uses a price chip + location + currency cluster instead. |

**Content Right**

| Option | What |
|---|---|
| **Button (default)** | Single icon (share, favorite, more). |
| **2 Buttons** | Two icons, e.g. favorite + share. 8px gap. |
| **None** | No right affordance |

### 4.2 Special composition — Production Page App Bar

The Production Page (event detail) is a **standard 3-slot composition** with a stacked title in the middle slot. Per the source spec:

```
┌──────────────────────────────────────────────────────┐
│  ← Los Angeles Dodgers                      🔔   ↗  │
│    Stadium, Los Angeles, CA                          │
└──────────────────────────────────────────────────────┘
   back ←─── 2-line title ───→             notify  share
```

| Slot | Content | Notes |
|---|---|---|
| Left | Back arrow icon-btn (`iconArrowLeft`, 48×48 hit) | Standard back affordance |
| Middle | `.vs-app-bar__title-block` — 2 stacked lines | Title-1: `--t-body-w-bold` (16 / 700) at `--vs-color-on-surface`. Title-2: `--t-detail` (12 / 400) at `--vs-color-on-surface-2` (lighter secondary). Both truncate with ellipsis. **Mixed case — not the all-caps treatment used by single-line nav titles.** |
| Right | 2 icon-btns: `iconBellPlus` (notify-me) + `iconShare` | Both inherit `currentColor` → `--vs-color-on-surface`. Theme-resolves automatically. |

**Layout:** Standard flex layout. Back arrow + title block on the left (title block takes `flex: 1` so it fills available width); the two right-side icon buttons sit at the end. No grid, no special positioning.

**Color rule:** All icons + text on this bar inherit `currentColor` from `--vs-color-on-surface`. **Do NOT bind icons to brand colors here** (no Trust, no Cobalt, no Magenta). The bar is information chrome, not interactive emphasis — body color carries it.

### 4.3 Special composition — Location App Bar (Browse / Listings)

Used on screens where users **set their city for a personalized, location-specific experience**. Per the source spec:

```
┌──────────────────────────────────────────────────────┐
│  ($90)  [📍 Chicago, IL  ]   [🇺🇸 USD]                │
└──────────────────────────────────────────────────────┘
   rewards   location button     currency button
   (pill)    (outlined chip)    (outlined chip)
```

| Slot | Content | Geometry / tokens |
|---|---|---|
| Left | `.vs-app-bar__rewards` pill | **36 tall**, hugs content (`min-width: 40px` for short content like "$90"; pads via `--vs-space-md` for longer like "120 pts"). **Fill = the member's current Rewards tier color** via a `--tier-{rising\|fan\|icon\|surprise}` modifier (Rising Star `--vs-color-secondary` magenta · Super Fan `--vs-color-success` green · Icon `--vs-color-primary` cobalt · Surprise `--vs-color-trust` indigo); white label in `--t-minor-w-bold`. Default (no modifier) = Rising Star magenta. Per source, the visible value displays the user's accumulated rewards / savings balance. **Profile screen = Super Fan → green.** (July 1 2026, Vince: the pill reflects the tier.) |
| Middle | `.vs-app-bar__chip-btn--middle.vs-app-bar__chip-btn--location` | **Text-only button — no stroke.** 40 tall, `--vs-space-sm` padding. Contains the **`iconLocationDot`** pin (complete asset, 24×24 viewBox rendered at 20) + city name. Pin and label both use `--vs-color-tag-indigo-label` (the app RNP **indigo accent** — `#312784` light / `#9B83F7` dark), matched to the live app (July 2026; previously Cobalt). `flex: 1` so it fills available middle space. |
| Right | `.vs-app-bar__chip-btn` (currency button) | Same text-only chip pattern, hugs content. Flag emoji + ISO currency code. **Label color is `--vs-color-on-surface`** (theme-resolved) — currency is informational chrome, not a primary-color affordance. |

**Color rule:** Only the **location** button (and the Shop notifications bell — see below) uses the indigo accent (`--vs-color-tag-indigo-label`). The currency button uses standard on-surface text color. The two are distinct affordances and must not share a single color treatment.

**Shop (homepage) right slot:** the currency chip is replaced by a **notifications bell** icon-button — `.vs-app-bar__icon-btn.vs-app-bar__icon-btn--indigo` with the complete **`iconBell`** asset (32×32). The `--indigo` modifier binds `color: var(--vs-color-tag-indigo-label)` so the bell matches the location chip. This is a scoped modifier — Production-page bells/share stay on-surface per the color rule above.

**No border / stroke on the buttons.** The source SVG includes an Indigo `stroke` attribute as a layout-spec aid (showing the tap area), but the rendered PNG visual ships without it — just text + icon. Don't add a border in any implementation.

**Rewards-pill tier color (July 1 2026).** The rewards pill fill reflects the member's current Rewards tier — the same color mapping as the Progress Bar. Apply the matching `--tier-*` modifier; label stays white:

```css
.vs-app-bar__rewards                { background: var(--vs-color-secondary); color: var(--vs-color-on-secondary); } /* default = Rising Star (magenta) */
.vs-app-bar__rewards--tier-rising   { background: var(--vs-color-secondary); color: var(--vs-color-on-secondary); } /* magenta */
.vs-app-bar__rewards--tier-fan      { background: var(--vs-color-success);   color: var(--vs-color-on-success);   } /* green  — Super Fan (Profile) */
.vs-app-bar__rewards--tier-icon     { background: var(--vs-color-primary);   color: var(--vs-color-on-primary);   } /* cobalt */
.vs-app-bar__rewards--tier-surprise { background: var(--vs-color-trust);     color: var(--vs-color-on-trust);     } /* indigo */
```

### 4.4 Shipped variants (contact-sheet demo) & modifier index

| # | Composition | Slots (L · M · R) |
|---|---|---|
| 1 | Back + centered title | Button · Title · None (spacer balances) |
| 2 | Back + title + action | Button · Title · Button (share) |
| 3 | Back + dropdown label | Button + dropdown label (`__title--left` — a Left-slot composition, §4.1) · None · None |
| 4 | Rewards + centered title | Rewards · Title · None (hidden twin pill balances) |
| 5 | Title only | None · Title · None |
| 6 | Location App Bar (§4.3) | Rewards · Location chip-btn · Currency chip-btn |
| 7 | Production Page (§4.2) | Button · Title-block (2-line) · 2 Buttons (bell-plus + share) |

| Modifier | Class | What it does |
|---|---|---|
| Elevated (scrolled) | `vs-app-bar--elevated` | `box-shadow: var(--vs-elev-1)` when content scrolls beneath |
| Demo chrome | `vs-app-bar--preview` | contact-sheet card framing ONLY — never on a screen (§6) |
| Left-slot dropdown label | `vs-app-bar__title--left` | Composes the dropdown-label lockup as **Left-slot content** (`text-align: left` + `--vs-space-xs` pull-left). NOT a middle-slot alignment — the middle slot is always bar-centered (§4.1, ruled 2026-07-07) |
| Indigo icon button | `vs-app-bar__icon-btn--indigo` | Shop notifications bell only — binds `--vs-color-tag-indigo-label` |
| Rewards tier | `vs-app-bar__rewards--tier-{rising\|fan\|icon\|surprise}` | tier-mapped pill fill (§4.3) |

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| At top of scroll | resting | no shadow (flush with content) |
| Scrolled | content scrolls beneath | `box-shadow: var(--vs-elev-1)`, animated via `transition: box-shadow var(--vs-duration-base) var(--vs-ease-standard)` (`--elevated`) |
| Icon button pressed | `:active` (app = press/release, no hover) | `background: var(--vs-color-overlay-dark-12)` circular state layer |
| Title overflow | long title | truncates with ellipsis. Don't shrink type — keep `--t-detail-w-bold` + `--t-detail-caps-*` and clip. |
| Safe area | notched devices | `padding-top: env(safe-area-inset-top)` in RN; the 48px is *below* the status bar. |

Theme resolves via `[data-theme]` (Approach A) — never side-by-side markup.

## 6. Rules — do / don't

### Full-width by default · `--preview` is demo-only

The base `.vs-app-bar` is **full-width and flat** (no `max-width`, no `border-radius`, no `box-shadow`). On a real screen the App Bar runs edge-to-edge and sits flush against the canvas, and the page header takes the page-canvas color — so screens compose it **as-is with no per-screen width/shape/shadow overrides** (a screen may still override only the `background` to match its canvas, as Checkout does — `screen-checkout.md` uses `--vs-color-surface-variant`). Elevation appears on scroll via `--elevated`.

The **`--preview` modifier is contact-sheet chrome ONLY** — it frames a standalone App Bar as a card in the Navigation panel so it reads as a discrete specimen. Never use it on a screen.

> **Page-header rule (Vince, flagged twice):** status bar + App Bar on any screen must be full-width. This is now the base behavior — there is no full-width workaround to remember.

### Composition rules

- Icon buttons are `.vs-app-bar__icon-btn` — never a hand-rolled button. Geometry (48 target / 32 glyph) matches the Icon Button `--lg` size (`components-icon-button.md`); consolidating the App Bar icon button onto that base is a **flagged follow-up** — until ruled, keep this class.
- Icons come from the registry (`shared/icons.md`) — complete assets, never hand-typed, truncated, or recolored. Color arrives via `currentColor` only.
- **Indigo accent is scoped:** only the location chip and the Shop notifications bell bind `--vs-color-tag-indigo-label`. Everything else on the bar stays `--vs-color-on-surface` (§4.2 color rule).
- No border/stroke on the chip buttons (§4.3).
- On screens, the native status bar (`.vs-statusbar`) pairs with the App Bar — both carry `--vs-color-surface` so the fixed header reads as one block (screen specs own that pairing; see `screen-shop.md` etc.). Screens also pack adjacent right-slot icon buttons with a `calc(-1 * var(--vs-space-sm))` overlap — a screen-level rule, not part of this base.
- **When NOT to use this:** persistent root navigation → Bottom Tab Bar (`components-bottom-tab-bar.md`); in-page section switching → Tabs (`components-tabs.md`).
- Platform boundary: this spec is app-only; the web equivalent is `web/components-navigation.md` → Top App Bar `(web package)`.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Title (single-line) | page name | screen | ellipsis; never shrink type (§5) | Middle = None option (§4.1) |
| Title with dropdown | selector label (currency, city, …) | current selection; tap opens a sheet selector | ellipsis | — |
| Rewards pill label | member's accumulated rewards / savings balance ("$90", "120 pts", "$90 Rewards") | Rewards account | pill hugs content (min-width 40, pads `--vs-space-md`) | omit pill (Left = Button/None) on non-Rewards screens |
| Rewards pill tier | `--tier-*` modifier | member's **current Rewards tier** (Progress Bar mapping, §4.3) | — | no modifier = Rising Star magenta |
| Location chip | city label ("Chicago, IL") | user's set location | `flex: 1; min-width: 0` in middle slot | — |
| Currency chip | flag emoji + ISO code ("🇺🇸 USD") | user's currency setting | hugs content | — |
| Title-block line 1 | production / performer name | event data | ellipsis | — |
| Title-block line 2 | venue, city, state | event data | ellipsis | — |

Icons and geometry NEVER vary with data. No performer imagery renders in this component (image-bearing siblings route through `shared/performer-images.md`).

## 8. Copy & voice

- **Single-line title:** author in natural case — the caps treatment is applied by token (`--t-detail-caps-tt: uppercase`), never typed in.
- **Title-block (Production Page):** **Mixed case — not the all-caps treatment used by single-line nav titles** (§4.2).
- **Rewards pill:** the balance value verbatim ("$90 Rewards" / "120 pts") — data, not marketing copy.
- **Currency:** ISO code (USD) — always uppercase by convention of the code itself.
- **Icon buttons render no visible text** — every one carries an `accessibilityLabel` ("Back", "Share", "Notify me", "Notifications", "Set location", "Set currency").
- Voice: the App Bar is informational chrome — no celebratory or promotional copy here (`shared/brand-guidelines.md`).

## 9. Reference markup & CSS

Icons below are referenced by registry id (`shared/icons.md`); inline the complete asset or use a sprite — never a partial path.

```html
<!-- Variant 1 — back + centered title (spacer balances the row) -->
<header class="vs-app-bar">
  <button class="vs-app-bar__icon-btn" aria-label="Back">
    <svg class="vs-icon" aria-hidden="true"><use href="#iconArrowLeft"/></svg>
  </button>
  <div class="vs-app-bar__title">Navbar Title Autofill + Maintain Padding</div>
  <span class="vs-app-bar__spacer" aria-hidden="true"></span>
</header>

<!-- Variant 2 — back + title + right action -->
<header class="vs-app-bar">
  <button class="vs-app-bar__icon-btn" aria-label="Back">
    <svg class="vs-icon" aria-hidden="true"><use href="#iconArrowLeft"/></svg>
  </button>
  <div class="vs-app-bar__title">Navbar Title Autofill</div>
  <button class="vs-app-bar__icon-btn" aria-label="Share">
    <svg class="vs-icon" aria-hidden="true"><use href="#iconShare"/></svg>
  </button>
</header>

<!-- Variant 3 — back + dropdown label: a LEFT-SLOT composition via __title--left
     (the middle slot itself never left-aligns — §4.1, ruled 2026-07-07).
     No chevron-down registry asset exists yet (Open flags) — the shipped demo
     inlines a bespoke 14px chevron; do not hand-author a new glyph here. -->
<header class="vs-app-bar">
  <button class="vs-app-bar__icon-btn" aria-label="Back">
    <svg class="vs-icon" aria-hidden="true"><use href="#iconArrowLeft"/></svg>
  </button>
  <div class="vs-app-bar__title vs-app-bar__title--left">
    Label <!-- + chevron-down glyph -->
  </div>
  <span class="vs-app-bar__spacer" aria-hidden="true"></span>
</header>

<!-- Variant 4 — Rewards + centered title (matching-width invisible pill balances the row) -->
<header class="vs-app-bar">
  <span class="vs-app-bar__rewards">120 pts</span>
  <div class="vs-app-bar__title">Rewards Activity</div>
  <span class="vs-app-bar__rewards" aria-hidden="true" style="visibility:hidden;">120 pts</span>
</header>

<!-- Variant 5 — title only -->
<header class="vs-app-bar">
  <div class="vs-app-bar__title">Navbar Title Autofill + Maintain Padding</div>
</header>

<!-- Variant 6 — Location App Bar (§4.3): tier pill + location chip + currency chip -->
<header class="vs-app-bar">
  <span class="vs-app-bar__rewards">$90</span>
  <button class="vs-app-bar__chip-btn vs-app-bar__chip-btn--middle vs-app-bar__chip-btn--location" aria-label="Set location">
    <svg aria-hidden="true"><use href="#iconLocationDot"/></svg>
    Chicago, IL
  </button>
  <button class="vs-app-bar__chip-btn" aria-label="Set currency">🇺🇸 USD</button>
</header>

<!-- Variant 7 — Production Page (§4.2): back + 2-line title + bell-plus + share -->
<header class="vs-app-bar">
  <button class="vs-app-bar__icon-btn" aria-label="Back">
    <svg class="vs-icon" aria-hidden="true"><use href="#iconArrowLeft"/></svg>
  </button>
  <div class="vs-app-bar__title-block">
    <div class="vs-app-bar__title-1">Los Angeles Dodgers</div>
    <div class="vs-app-bar__title-2">Stadium, Los Angeles, CA</div>
  </div>
  <button class="vs-app-bar__icon-btn" aria-label="Notify me">
    <svg class="vs-icon" aria-hidden="true"><use href="#iconBellPlus"/></svg>
  </button>
  <button class="vs-app-bar__icon-btn" aria-label="Share">
    <svg class="vs-icon" aria-hidden="true"><use href="#iconShare"/></svg>
  </button>
</header>
```

```css
.vs-app-bar {
  display: flex;
  align-items: center;
  gap: var(--vs-space-sm);                          /* 8 */
  height: 48px;                                      /* component-locked */
  padding: 0 var(--vs-space-md);                    /* 12 */
  background: var(--vs-color-surface);
  color: var(--vs-color-on-surface);
  position: sticky; top: 0; z-index: var(--vs-z-nav);
}
.vs-app-bar--elevated { box-shadow: var(--vs-elev-1); }

.vs-app-bar__title {
  flex: 1; min-width: 0;
  font-size: var(--t-detail-size);                  /* 12 */
  font-weight: var(--t-detail-w-bold);
  letter-spacing: var(--t-detail-caps-ls);
  line-height: var(--t-detail-caps-lh);
  text-transform: var(--t-detail-caps-tt);          /* uppercase */
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  text-align: center;
  color: var(--vs-color-on-surface);
}
.vs-app-bar__title--left { text-align: left; padding-left: var(--vs-space-xs); }   /* Left-slot dropdown-label composition — NOT a middle-slot alignment (§4.1) */

.vs-app-bar__icon-btn {
  width: 48px; height: 48px;                        /* component-locked tap target */
  display: inline-flex; align-items: center; justify-content: center;
  background: transparent; border: 0;
  border-radius: var(--vs-radius-full);
  color: var(--vs-color-on-surface);
  cursor: pointer;
}
.vs-app-bar__icon-btn:active { background: var(--vs-color-overlay-dark-12); }
.vs-app-bar__icon-btn svg { width: 32px; height: 32px; fill: currentColor; }   /* 32×32 glyph centered in the 48 tap target */
.vs-app-bar__icon-btn--indigo { color: var(--vs-color-tag-indigo-label); }     /* Shop notifications bell ONLY (§4.3) */

/* Middle-slot bar-centering (§4.1, ruled 2026-07-07): the title is ALWAYS centered to the
   bar itself. Symmetric sides → flex layout + an equal-width balancer (spacer / hidden twin
   pill) centers it, as below. Asymmetric sides → absolutely center the title within the
   relative bar instead: position: absolute; left: 50%; transform: translateX(-50%);
   (the bar is already the containing block via position: sticky). */
.vs-app-bar__spacer { width: 48px; height: 48px; }   /* matches the 48×48 icon-btn footprint — keeps title bar-centered (Vince ruling 2026-07-07) */

/* Rewards pill — 36 tall (per source SVG); width hugs content. Tier fills in §4.3. */
.vs-app-bar__rewards {
  height: 36px;
  min-width: 40px;                                  /* source minimum for short content like "$90" */
  padding: 0 var(--vs-space-md);                    /* 12 — hugs longer content */
  border-radius: var(--vs-radius-full);
  display: inline-flex; align-items: center; justify-content: center;
  flex: none;
  font-size: var(--t-minor-size);                   /* 14 */
  font-weight: var(--t-minor-w-bold);
  letter-spacing: var(--t-minor-ls-bold);
  line-height: 1;
  background: var(--vs-color-secondary);            /* default = Rising Star (magenta) */
  color: var(--vs-color-on-secondary);
}

/* Text-only chip — Location App Bar middle/right slots. NO border (§4.3). */
.vs-app-bar__chip-btn {
  display: inline-flex; align-items: center; justify-content: center;
  gap: var(--vs-space-xs);                          /* 4 */
  height: 40px;
  padding: 0 var(--vs-space-sm);                    /* 8 */
  background: transparent;
  border: 0;
  color: var(--vs-color-on-surface);                /* default: currency stays on-surface */
  font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w-bold);
  letter-spacing: var(--t-minor-ls-bold);
  cursor: pointer;
  font-family: var(--t-family);
}
.vs-app-bar__chip-btn svg { width: 20px; height: 20px; fill: currentColor; }
.vs-app-bar__chip-btn--middle { flex: 1; min-width: 0; }
.vs-app-bar__chip-btn--location { color: var(--vs-color-tag-indigo-label); }   /* indigo accent — location ONLY */

/* Production-Page title block — bold line + light subtitle (§4.2). */
.vs-app-bar__title-block {
  flex: 1; min-width: 0;
  display: flex; flex-direction: column;
  gap: 0;
  text-align: left;
  overflow: hidden;
}
.vs-app-bar__title-block .vs-app-bar__title-1 {
  font-size: var(--t-body-size);                    /* 16 */
  font-weight: var(--t-body-w-bold);
  letter-spacing: var(--t-body-ls-bold);
  line-height: 1.2;
  color: var(--vs-color-on-surface);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  text-transform: none;                             /* explicitly NOT caps — overrides .vs-app-bar__title caps if classes mix */
}
.vs-app-bar__title-block .vs-app-bar__title-2 {
  font-size: var(--t-detail-size);                  /* 12 */
  font-weight: var(--t-detail-w);                   /* 400 regular */
  letter-spacing: var(--t-detail-ls);
  line-height: 1.3;
  color: var(--vs-color-on-surface-2);              /* secondary text */
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
```

```css
/* Contact-sheet demo chrome only — NOT for product screens. */
.vs-app-bar--preview {
  max-width: 360px;
  border-radius: var(--vs-radius-md);                /* 12 */
  box-shadow: var(--vs-elev-1);
  margin-bottom: var(--vs-space-md);
}
```

> **Geometry — RESOLVED (Vince, June 25 2026):** the App Bar icon button is a **48×48 tap target** containing a **32×32 icon glyph** (the back/notify/share icons ship at a 32×32 viewBox, so they render 1:1). This is a bespoke App Bar size — larger glyph than the nav-tier 24 default — and is intentional. The contact-sheet demo matches (48 tap target, 32 glyph).

> **Shipped-demo deltas (verified July 6 2026, flagged not fixed):** the contact-sheet base rule omits `position: sticky` / `--vs-z-nav`, and `--elevated` is not demoed (static specimens); the demo's icon-btn uses `color: inherit; flex: none` (same resolved color). See Open flags. *(Superseded 2026-07-07: the `__spacer` 36×36 delta — Vince ruled 48×48, matching the icon-button footprint; the sheet is updated and now matches this spec.)*

## 10. Accessibility

- Each icon button has `accessibilityLabel` ("Back", "Share", etc.).
- Title is read by screen readers; mark as `accessibilityRole="header"`.
- Tap targets are 48×48 (well above the 44×44 minimum).
- Color independence — the back arrow is a glyph, not just a color.
- Dark contrast is evaluated on `--vs-color-surface` (`#101435`) — all inks here are `on-surface` / `on-surface-2` / tier `on-*` pairings from `tokens/color-tokens.md` (AA-checked there).

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (title text, rewards balance + its `--tier-*` modifier, city, currency, production title lines), and variant/composition selection from §4.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions (48 bar · 48×48 target · 32 glyph · 48×48 spacer · 36 pill · 40 chip), the middle-slot bar-centering rule (§4.1 — always centered to the bar itself), the scoped indigo color rule (location chip + Shop bell only), the no-border chip rule, the full-width page-header rule, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Migration delta — current app → this spec

| What | Before | After |
|---|---|---|
| Title type | Custom 12px bold caps | `--t-detail-w-bold` + `--t-detail-caps-*` tokens |
| Icon button hit area | Varied | Locked 48×48 |
| Elevation | Hardcoded shadow | `--vs-elev-1` token |
| Theme | Hardcoded surface colors | Token-resolved (`--vs-color-surface` + `[data-theme]`) |

## Open flags (Phase-2 audit, July 6 2026 — for Vince, not build input)

1. **Spacer size — RESOLVED (Vince, 2026-07-07):** `__spacer` = **48×48**, matching the icon-button footprint. The sheet's stale 36×36 (predating the June 25 2026 48/32 geometry resolution) is fixed; spec and demo now agree.
2. **Sticky/elevation not demoed:** `position: sticky` + `--vs-z-nav` + `--elevated` are spec'd (and described in the demo caption) but the sheet's specimens are static.
3. **Icon Button consolidation:** `.vs-app-bar__icon-btn` (48/32) equals Icon Button `--lg` — consolidation onto `components-icon-button.md` is a flagged follow-up.
4. **Chevron-down registry gap:** no `iconChevronDown` yet (`iconChevronRight` exists — registered July 7 2026); the demo's dropdown variant inlines a bespoke 14px chevron. Needs a registered `iconChevronDown` before the dropdown variant is buildable as-is.
5. **Slot-prose ambiguity — RESOLVED (Vince, 2026-07-07):** the middle slot is **always centered to the bar itself, regardless of what's in the Left or Right slots**; left-anchored labels (Location dropdown lockup) are Left-slot content via `__title--left`. §4.1 rewritten; the old self-conflicting sentence is superseded there (dated).
6. **Sheet-side only (not touched):** unused classes `.vs-app-bar__price`, `.vs-app-bar__loc`, `.vs-app-bar__currency` defined in the sheet CSS with no markup consumers; stale sheet comments ("swaps to Cobalt" on the indigo location rule; `--t-detail-w-bold-caps` non-token in the section caption).
