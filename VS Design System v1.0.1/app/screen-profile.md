# Screen — Profile (My Account) (App)

**Platform:** APP · **Status:** SOLIDIFIED — v1.0 (July 2026) · Phase-2 restructure July 6 2026 (layout only — zero design-value changes; a handful of stale pre-ship scaffold values reconciled to the shipped sheet, see Superseded values)
**Demo:** `vs-app-contact-sheet.html` → **Screens** → "Profile — Full Screen"
**Build order:** fourth and last app screen (Production Page ✓ → Checkout 2.0 ✓ → Ticket Tab ✓ → **Profile**). Measured 1:1 at 375×812 (scroll content 375×1361, light + dark).

> Screens are COMPOSITIONS — they assemble existing components and fill their dynamic slots. A screen spec introduces new primitives only when explicitly flagged as screen-local.
>
> The **Profile / My Account** destination in the signed-in state: a scrolling account home with a Rewards summary, a favorites grid, a Connect Spotify promo, and an account-settings list. Assembled almost entirely from reused components — status bar, App Bar (Location variant), List-Section headers, Progress Bar, Product Card, List Items, Button, Bottom Tab Bar — plus one new **Rewards Stat** tile (`components-rewards-stat.md`) and a small screen-local identity block. No new values; every color/space/type resolves to a token.

---

## 1. Composition manifest

| Region (top → bottom) | Component | Spec | Variant / modifiers | Slots filled |
|---|---|---|---|---|
| Status bar (44) | `.vs-statusbar` | `screen-production-page.md` (screen-chrome primitive) | as-is · decorative (`aria-hidden`) · surface bg · full-width | Static OS chrome: "9:41" + signal/wifi/battery glyphs |
| App Bar — **Location variant** | `.vs-app-bar` | `components-app-bar.md` §4.3 | Left = `.vs-app-bar__rewards.vs-app-bar__rewards--tier-fan` — the pill reflects the member's **current Rewards tier**; this member is **Super Fan**, so **GREEN** (base default is Rising Star magenta). Middle = `.vs-app-bar__chip-btn--middle.vs-app-bar__chip-btn--location` (pin + city — **indigo accent** per §4.3). Right = `.vs-app-bar__chip-btn` currency (on-surface). Full-width + flat (base default); surface bg. | "$90 Rewards" · "Chicago, IL" · "🇺🇸 USD" |
| Identity block | `.vs-profile__identity` | **screen-local** (§2) | name (`--t-title`, bold, centered) + email (`--t-minor`, on-surface-2, centered) | "Jasmine Soto" · "j.soto@gmail.com" |
| List-Section header | `.vs-list-section__header` | `components-list-items.md` | `__title` + `__seeall` (Cobalt link + arrow). **No bottom divider** — this is the List-Items section header, not `.vs-section-header`. | Title "Your Rewards" · link "See More →" |
| Rewards Stat tiles ×2 | `.vs-rewards-stat` | `components-rewards-stat.md` | 2-up in `.vs-rewards-stat-grid` (that spec's §9 layout helper — composes, doesn't restate) | Tile 1 overline "Current Level" / value "Super Fan" · Tile 2 overline "Credit Earned" / value "$100.23" / sub "Exp 12/4/23" |
| Rewards progress | `.vs-progress` | `components-progress-bar.md` | `--tier-fan` — **GREEN** (Super Fan) fill; **10 stamps** (3 earned) — the milestone count is **per-tier** (Super Fan = 10). Screen-local "10" goal numeral overlays the track end (§2). | `aria-valuenow="30"` · 3 of 10 stamps earned |
| Reward caption | `.vs-profile__reward-caption` | **screen-local** (§2) | `--t-minor`, on-surface-2 + 16px info glyph | "7 Stamps until your next Reward" + ⓘ |
| List-Section header | `.vs-list-section__header` | `components-list-items.md` | as above | Title "Your Favorites" · link "Add More →" |
| Favorites grid 2×2 | `.vs-pcard.vs-pcard--scrim.vs-pcard--ratio-16-9` | `components-product-card.md` (Scrim treatment) | Image + gradient scrim + white `__name` + magenta favorite heart (`__fav`). **No** `__meta`/`__venue`/`__tags`. Grid = screen-local `.vs-pcard-fav-grid` (§2). | 4 **varied, real** performers via `shared/performer-images.md` (§4) |
| Connect Spotify | `.vs-profile__spotify` | **screen-local** (§2) | Recessed `--vs-color-surface-container` promo; **monochrome** Spotify glyph (disc = `--vs-color-on-surface`, waves knock out to the card fill — **no brand green**, per Vince) | title "Connect Spotify" · body copy · Cobalt "Connect Spotify +" text action |
| Settings list | `.vs-li` rows + `.vs-divider` | `components-list-items.md` · `components-divider.md` | Six rows (table below). Full-bleed dividers between rows. Leading icons + trailing arrows/chevrons **Cobalt** (scoped override, §2). | row labels + behaviors below |
| Need Help button | `.vs-btn.vs-btn--lg.vs-btn--outline` | `components-buttons.md` | Full-width (screen-local `__help` placement, §2); single line (`white-space: nowrap`). **App buttons require a size modifier** (`--lg` = 48px) — the base `.vs-btn` has no height/type of its own. | "Contact Customer Support" |
| App Version | `.vs-profile__version` | **screen-local** (§2) | `--t-detail`, on-surface-3, centered | "App Version: 2022.33.00" |
| Bottom Tab Bar (85) | `.vs-tabbar` | `components-bottom-tab-bar.md` | as-is · **Profile selected** · surface bg · full-width, square top (the frame clips the bottom corners = phone rounding) | Shop · My Tickets · Play · **Profile** |

### Anatomy (top → bottom, 375×1361 scroll inside an 812 frame)

```
┌───────────────────────────────────────────────┐  ← .vs-profile (375×812 frame, surface bg)
│ 9:41                        ▂▄▆ ▤ ▭            │  status bar (44) · surface
│ ($90 Rewards)  📍 Chicago, IL      🇺🇸 USD      │  App Bar — Location (rewards pill GREEN=Super Fan)
│───────────────────────────────────────────────│  ← .vs-profile__scroll (surface, 16px padding)
│                Jasmine Soto                     │  identity — name (title/bold, centered)
│              j.soto@gmail.com                   │  identity — email (minor, on-surface-2)
│  Your Rewards                     See More →   │  List-Section header (Cobalt link)
│  ┌────────────────┐ ┌────────────────┐         │
│  │ CURRENT LEVEL  │ │ CREDIT EARNED  │         │  Rewards Stat tiles ×2 (2-up grid)
│  │ Super Fan      │ │ $100.23 ·Exp…  │         │
│  └────────────────┘ └────────────────┘         │
│  ██•██•░•░•░•░•░•░•░•░                    10    │  Progress Bar (GREEN Super Fan) + "10" goal
│  7 Stamps until your next Reward  ⓘ            │  reward caption + info icon
│  Your Favorites                    Add More →  │  List-Section header (Cobalt link)
│  ┌───────────┐ ┌───────────┐                   │
│  │ [img]  ♥  │ │ [img]  ♥  │                   │  Favorites grid 2×2 — Product Card (scrim)
│  │ Name      │ │ Name      │                   │  white name over scrim, magenta heart
│  └───────────┘ └───────────┘  … (×4)           │
│  ┌───────────────────────────────────────────┐ │
│  │ ♫  Connect Spotify                        │ │  Connect Spotify (screen-local promo,
│  │    Body copy…      Connect Spotify +      │ │  recessed surface-container)
│  └───────────────────────────────────────────┘ │
│  👤 Edit Profile                            →  │
│  ────────────────────────────────────────────  │  List Items (Cobalt leading icon + arrow)
│  📱 App Settings                            ⌄  │  full-bleed dividers between rows
│  ────────────────────────────────────────────  │
│  🛡 100% Buyer Guarantee                     →  │
│  ────────────────────────────────────────────  │
│  ★ Rate Our App                             ⌄  │
│  ────────────────────────────────────────────  │
│     Request Account Deletion                →  │
│  ────────────────────────────────────────────  │
│     Logout                                      │
│  ┌───────────────────────────────────────────┐ │
│  │        Contact Customer Support           │ │  Outline Button (--lg, full-width, Cobalt)
│  └───────────────────────────────────────────┘ │
│              App Version: 2022.33.00            │  version (detail, on-surface-3, centered)
│───────────────────────────────────────────────│
│  🛍     🎟        🎮       👤                    │  Bottom Tab Bar (85) · surface
│ Shop  My Tickets  Play   Profile               │  (Profile selected)
└───────────────────────────────────────────────┘
```

### Settings rows (in order)

| Row | Leading glyph | Trailing | Behavior |
|---|---|---|---|
| Edit Profile | person glyph (24 viewBox) | arrow (→) | navigate |
| App Settings | mobile-phone glyph (24 viewBox) | chevron-down (⌄) | expandable |
| 100% Buyer Guarantee | shield-check glyph (24 viewBox) | arrow (→) | navigate |
| Rate Our App | **star** glyph (32 viewBox, renders 24px, currentColor→Cobalt) | chevron-down (⌄) | expandable |
| Request Account Deletion | none | arrow (→) | navigate |
| Logout | none | none | action (no trailing) |

Leading icons are **Cobalt** (source drew indigo — interactive-control rebrand), matching the row arrows/chevrons; each glyph is inlined **complete and unmodified** in the demo. **The star replaced the source gear on Rate Our App (Vince, July 1 2026).** None of the four leading glyphs is currently a registry asset in `assets/icons/` — flagged for registration (the registry is the only icon path); do **not** substitute the registry `iconUser` (a different drawing) without a check-in.

**No new tokens.** The Rewards Stat tile fill maps to the existing `--vs-color-surface-container`; everything else resolves to existing semantic tokens. The only genuinely new element is the `.vs-rewards-stat` component (its own spec) and two trivial screen-local blocks (identity, Spotify promo).

## 2. Screen-local elements

Everything below is layout scaffolding or a one-off block — no component styling is minted here. CSS in §5.

| Element | Class | Role |
|---|---|---|
| Screen frame | `.vs-profile` | 375×812 flex column; bg = `--vs-color-surface` (chrome + page share it); `--vs-radius-lg` + `overflow: hidden` |
| Scroll container | `.vs-profile__scroll` | `flex: 1 1 auto; min-height: 0; overflow-y: auto`; 16px gutters (`--vs-space-lg`); surface bg |
| Identity block | `.vs-profile__identity` / `__name` / `__email` | Centered name + email — type/tokens only; no primitive fits (not a Card, not a List row) |
| Rewards wrapper | `.vs-profile__rewards` | Holds stat grid + progress + caption |
| Progress goal numeral | `.vs-profile__progress` / `__progress-goal` | Positioning wrapper (`position: relative`) + a "10" numeral **overlaying the track end**; the **final stamp under it is hidden** (`visibility: hidden`) so no dot shows behind the numeral while the `space-between` spacing is preserved |
| Reward caption | `.vs-profile__reward-caption` | "7 Stamps until your next Reward" + info glyph (16px) |
| Section-header spacing | `.vs-profile__scroll .vs-list-section__header` | `margin-bottom` only — spacing owned by the screen, not the component |
| Favorites grid helper | `.vs-pcard-fav-grid` | 2-column grid for the Product Card scrim tiles |
| Settings icon tint | `.vs-profile__settings .vs-li__icon` | **Scoped override** — leading icons Cobalt (`--vs-color-primary`); List Items base draws them on-surface |
| Connect Spotify promo | `.vs-profile__spotify` (+ `-head/-logo/-wave/-title/-body/-link`) | Recessed one-off promo block. *If this pattern recurs on a second screen it must be promoted to a component spec — see Open questions (Q1).* |
| Button placement | `.vs-profile__help` | Full-width + top margin + `white-space: nowrap` on the Outline button |
| Version line | `.vs-profile__version` | Centered `--t-detail`, on-surface-3 |

## 3. Layout & chrome rules

- **Chrome vs page — one surface.** Unlike Ticket Tab (`--vs-color-background`) and Checkout (`--vs-color-surface-variant`), Profile has **no special canvas token**: status bar, App Bar, scroll page, and Bottom Tab Bar all sit on **`--vs-color-surface`** (white / `#101435` dark). The stat tiles and the Spotify block are **recessed** onto that surface via `--vs-color-surface-container` (`#EFEFF6` / `#242947` dark) — they lift by *fill*, not elevation. The only screen-local "canvas" treatment is that recessed fill — a fill, not a token override.
- **Full-width header.** The App Bar is composed **as-is** (Location variant, full-width, flat, surface bg) — no per-screen width/shape/shadow override; that is the base default (page headers are always full-width — the base owns it, screens never re-patch it).
- **Scroll.** Fixed chrome (`flex: none` on status bar / App Bar / Tab Bar); only `.vs-profile__scroll` scrolls (`min-height: 0` so the flex column can shrink it).
- **Indicators via shared init JS.** The Bottom Tab Bar's selected pill and the App Bar's rewards-pill tier color are set on the markup (`aria-selected` on Profile; `--tier-fan` on the pill) so the existing contact-sheet init lands the indicator and the pill reads green.
- **Z-order.** No `--vs-z-*` needed — everything is in normal flow; the only overlay is the local goal numeral absolutely positioned inside its `position: relative` progress wrapper.
- **Theming.** Renders once; light/dark resolve via `[data-theme]`. Light: white chrome + page, `#EFEFF6` recessed stat tiles / Spotify block. Dark: `#101435` chrome + page (continuous), `#242947` recessed stat tiles / Spotify block lifting off it. The favorite scrim (`--vs-dark-75` gradient) and the magenta favorite hearts are **theme-independent** (white name + magenta heart in both). Dark contrast is judged against the recessed surface (`#242947`) for the tiles and against `#101435` for on-page text.

## 4. Data contract

Consult, never invent:

- **Rewards tier / stamps / credit / level are page data.** This member is **Super Fan**, so both the App Bar rewards pill (`--tier-fan`) and the Progress Bar fill (`--tier-fan`) use the **current tier's color — GREEN** (`--vs-color-success`). The tier→color mapping is canonical in `components-progress-bar.md` (Rising Star magenta · Super Fan green · Icon cobalt · Surprise indigo). Never hand-pick a tier color.
- **Stamp count is per-tier** (Super Fan = **10**; 3 earned → 7 until the next Reward). The Progress Bar takes the stamp count as an input; do not assume a fixed 6. See `components-progress-bar.md` (corrected July 1 2026 — each tier has its own bar to the next tier with a per-tier stamp count).
- **Credit ($100.23), expiry (12/4/23), account level (Super Fan), name, email, city, currency, app version** are all page data bound at runtime.
- **No Deal Score on Profile** — none is placed.
- **Favorites are real performer images** resolved through `shared/performer-images.md` — catalog-first, never hand-picked URLs. On this card-dense grid pull a **varied** set: `_scripts/performer_img.py pick 4 --category concerts --placement card-large` (the shipped demo set: Andrea Bocelli · Lollapalooza · Charli XCX · 5 Seconds of Summer, 16:9, served from `media.vsstatic.com`). Favorites are per-user data regardless.
- **Copy.** Fixed vocabulary: section titles "Your Rewards" / "Your Favorites"; section links "See More" / "Add More" (Cobalt, decorative arrow); settings labels Edit Profile · App Settings · 100% Buyer Guarantee · Rate Our App · Request Account Deletion · Logout; button label "Contact Customer Support" (Title Case per button rules); version line "App Version: {version}". Caption format: "{n} Stamps until your next Reward". Spotify promo (shipped copy): title "Connect Spotify" · body "Help us personalize your feed and get notified about artists you already follow on Spotify." · action "Connect Spotify +". Everything else is factual account data — plain, In-the-Know, no urgency.

## 5. Reference markup

Assembly-order skeleton — component blocks referenced, not restated (full internals live in each component's own spec):

```html
<div class="vs-profile">

  <div class="vs-statusbar" aria-hidden="true">…</div>                <!-- screen-production-page.md — as-is -->

  <header class="vs-app-bar">                                        <!-- components-app-bar.md §4.3 — Location App Bar -->
    <span class="vs-app-bar__rewards vs-app-bar__rewards--tier-fan">$90 Rewards</span>  <!-- tier-colored: Super Fan = green -->
    <button class="vs-app-bar__chip-btn vs-app-bar__chip-btn--middle vs-app-bar__chip-btn--location" type="button">
      <!-- iconLocationDot — complete registry asset, 24×24 viewBox rendered at 20 -->
      Chicago, IL
    </button>
    <button class="vs-app-bar__chip-btn" type="button"><span class="vs-app-bar__currency">🇺🇸 USD</span></button>
  </header>

  <div class="vs-profile__scroll">

    <div class="vs-profile__identity">
      <p class="vs-profile__name">Jasmine Soto</p>
      <p class="vs-profile__email">j.soto@gmail.com</p>
    </div>

    <div class="vs-list-section__header">                            <!-- components-list-items.md — List-Section header -->
      <h3 class="vs-list-section__title">Your Rewards</h3>
      <a class="vs-list-section__seeall" href="#">See More <!-- arrow svg, aria-hidden --></a>
    </div>
    <div class="vs-profile__rewards">
      <div class="vs-rewards-stat-grid">                             <!-- components-rewards-stat.md §9 (grid helper lives there) -->
        <div class="vs-rewards-stat">…Current Level / Super Fan…</div>
        <div class="vs-rewards-stat">…Credit Earned / $100.23 / Exp 12/4/23…</div>
      </div>
      <div class="vs-profile__progress">
        <div class="vs-progress vs-progress--tier-fan" role="progressbar"
             aria-valuenow="30" aria-valuemin="0" aria-valuemax="100"
             aria-label="Super Fan tier: 3 of 10 stamps earned toward the next tier">…</div>  <!-- components-progress-bar.md — 10 stamps, 3 earned -->
        <span class="vs-profile__progress-goal" aria-hidden="true">10</span>
      </div>
      <p class="vs-profile__reward-caption">7 Stamps until your next Reward
        <!-- info glyph svg, 16px, aria-hidden -->
      </p>
    </div>

    <div class="vs-list-section__header">
      <h3 class="vs-list-section__title">Your Favorites</h3>
      <a class="vs-list-section__seeall" href="#">Add More <!-- arrow svg, aria-hidden --></a>
    </div>
    <div class="vs-pcard-fav-grid">
      <article class="vs-pcard vs-pcard--scrim vs-pcard--ratio-16-9">…</article>  <!-- components-product-card.md — Scrim; ×4, varied real performers -->
      <!-- ×3 more -->
    </div>

    <!-- Connect Spotify — screen-local promo on a recessed surface -->
    <div class="vs-profile__spotify">
      <div class="vs-profile__spotify-head">
        <svg class="vs-profile__spotify-logo" viewBox="0 0 24 24" aria-hidden="true">
          <!-- disc = currentColor (on-surface) · waves = .vs-profile__spotify-wave (knock out to card fill) -->
        </svg>
        <span class="vs-profile__spotify-title">Connect Spotify</span>
      </div>
      <p class="vs-profile__spotify-body">Help us personalize your feed and get notified about artists you already follow on Spotify.</p>
      <a class="vs-profile__spotify-link" href="#">Connect Spotify <!-- plus glyph svg, aria-hidden --></a>
    </div>

    <div class="vs-profile__settings">                               <!-- components-list-items.md rows + components-divider.md -->
      <a class="vs-li" href="#"><span class="vs-li__icon"><!-- person glyph, complete --></span><span class="vs-li__content"><span class="vs-li__title">Edit Profile</span></span><span class="vs-li__trail"><span class="vs-li__arrow">…</span></span></a>
      <hr class="vs-divider">
      <div class="vs-li" role="button" tabindex="0" aria-expanded="false"><span class="vs-li__icon"><!-- mobile glyph, complete --></span><span class="vs-li__content"><span class="vs-li__title">App Settings</span></span><span class="vs-li__trail"><span class="vs-li__chevron">…</span></span></div>
      <hr class="vs-divider">
      <a class="vs-li" href="#"><span class="vs-li__icon"><!-- shield-check glyph, complete --></span><span class="vs-li__content"><span class="vs-li__title">100% Buyer Guarantee</span></span><span class="vs-li__trail"><span class="vs-li__arrow">…</span></span></a>
      <hr class="vs-divider">
      <div class="vs-li" role="button" tabindex="0" aria-expanded="false"><span class="vs-li__icon"><!-- star glyph, 32 viewBox, complete --></span><span class="vs-li__content"><span class="vs-li__title">Rate Our App</span></span><span class="vs-li__trail"><span class="vs-li__chevron">…</span></span></div>
      <hr class="vs-divider">
      <a class="vs-li" href="#"><span class="vs-li__content"><span class="vs-li__title">Request Account Deletion</span></span><span class="vs-li__trail"><span class="vs-li__arrow">…</span></span></a>
      <hr class="vs-divider">
      <a class="vs-li" href="#"><span class="vs-li__content"><span class="vs-li__title">Logout</span></span></a>
      <hr class="vs-divider">
    </div>

    <a class="vs-btn vs-btn--lg vs-btn--outline vs-profile__help" href="#">Contact Customer Support</a>  <!-- components-buttons.md — Outline, size --lg -->
    <span class="vs-profile__version">App Version: 2022.33.00</span>

  </div>

  <nav class="vs-tabbar" role="tablist" aria-label="Primary">…</nav>  <!-- components-bottom-tab-bar.md — Profile selected -->

</div>
```

### Scaffold CSS (the screen's only owned CSS — as shipped)

```css
.vs-profile {
  width: 375px; margin: 0 auto; height: 812px;
  display: flex; flex-direction: column;
  background: var(--vs-color-surface);              /* chrome + page share the surface */
  border-radius: var(--vs-radius-lg); overflow: hidden;
}
.vs-profile > .vs-statusbar, .vs-profile > .vs-app-bar, .vs-profile > .vs-tabbar { flex: none; }  /* fixed chrome */

.vs-profile__scroll {                               /* scroll container */
  flex: 1 1 auto; min-height: 0; overflow-y: auto;
  padding: var(--vs-space-lg);                      /* 16 gutters */
  background: var(--vs-color-surface);
}

/* Identity — screen-local, type + tokens only */
.vs-profile__identity { text-align: center; margin-bottom: var(--vs-space-lg); }
.vs-profile__name {
  margin: 0;
  font-size: var(--t-title-size); font-weight: var(--t-title-w);    /* 26 / 700 */
  line-height: var(--t-title-lh); color: var(--vs-color-on-surface);
}
.vs-profile__email {
  margin: var(--vs-space-2xs) 0 0;
  font-size: var(--t-minor-size); font-weight: var(--t-minor-w);
  line-height: var(--t-minor-lh); color: var(--vs-color-on-surface-2);
}

/* Rewards summary — stat tiles + progress + caption */
.vs-profile__rewards { margin-bottom: var(--vs-space-xl); }
.vs-profile__progress { margin-top: var(--vs-space-md); position: relative; }
/* "10" goal numeral — overlays the track end; the stamp beneath is hidden so no dot shows behind it */
.vs-profile__progress-goal {
  position: absolute; right: 0; top: 50%; transform: translateY(-50%);
  font-size: var(--t-detail-size); font-weight: var(--t-detail-w-bold);
  color: var(--vs-white); padding-right: var(--vs-space-sm);
}
.vs-profile__progress .vs-progress__stamps .vs-progress__stamp:last-child { visibility: hidden; }  /* space-between spacing preserved */
.vs-profile__reward-caption {
  display: flex; align-items: center; gap: var(--vs-space-xs);
  margin-top: var(--vs-space-sm);
  font-size: var(--t-minor-size); color: var(--vs-color-on-surface-2);
}
.vs-profile__reward-caption svg { width: 16px; height: 16px; fill: currentColor; color: var(--vs-color-on-surface-3); }

/* Section head reused from List Items (.vs-list-section__header) — spacing owned by the screen */
.vs-profile__scroll .vs-list-section__header { margin-bottom: var(--vs-space-md); }

/* Favorites 2×2 grid — screen-local layout helper (tiles are Product Cards).
   The rewards-stat 2-up grid (.vs-rewards-stat-grid) lives in components-rewards-stat.md §9 — same recipe. */
.vs-pcard-fav-grid { display: grid; grid-template-columns: 1fr 1fr; gap: var(--vs-space-sm); max-width: 375px; }

/* Settings list — leading icons are Cobalt (source drew indigo → interactive-control rebrand), like the row arrows */
.vs-profile__settings .vs-li__icon { color: var(--vs-color-primary); }
.vs-profile__settings .vs-li__icon svg { width: 24px; height: 24px; fill: currentColor; display: block; }

/* Connect Spotify — screen-local promo on a recessed surface */
.vs-profile__spotify {
  margin: var(--vs-space-lg) 0;
  display: flex; flex-direction: column;
  padding: var(--vs-space-lg);                      /* 16 */
  border-radius: var(--vs-radius-md);               /* 12 */
  background: var(--vs-color-surface-container);    /* #EFEFF6 / #242947 */
}
.vs-profile__spotify-head { display: flex; align-items: center; gap: var(--vs-space-sm); }
.vs-profile__spotify-logo { width: 24px; height: 24px; flex: none; color: var(--vs-color-on-surface); }  /* disc = on-surface (currentColor) */
.vs-profile__spotify-wave { fill: var(--vs-color-surface-container); }  /* waves = card bg (knockout) — monochrome mark, no green */
.vs-profile__spotify-title { font-size: var(--t-subhead-size); font-weight: var(--t-subhead-w-bold); color: var(--vs-color-on-surface); }
.vs-profile__spotify-body { margin: var(--vs-space-sm) 0 var(--vs-space-md); font-size: var(--t-minor-size); line-height: var(--t-minor-lh); color: var(--vs-color-on-surface-2); }
.vs-profile__spotify-link { align-self: flex-end; display: inline-flex; align-items: center; gap: var(--vs-space-xs); font-size: var(--t-body-size); font-weight: var(--t-body-w-bold); color: var(--vs-color-primary); text-decoration: none; }
.vs-profile__spotify-link svg { width: 20px; height: 20px; fill: none; }

/* Need-help outline button + version line */
.vs-profile__help { width: 100%; margin-top: var(--vs-space-lg); white-space: nowrap; }
.vs-profile__version {
  display: block; text-align: center; margin-top: var(--vs-space-md);
  font-size: var(--t-detail-size); color: var(--vs-color-on-surface-3);
}
```

> The contact-sheet demo additionally puts `max-width: 100%` and a `1px solid var(--vs-color-outline)` border on `.vs-profile` — a demo phone-frame device, not part of the screen itself.

### Accessibility

- Status bar is decorative (`aria-hidden`). The identity name is a header; the two section titles (`.vs-list-section__title`) are headers.
- Section "See More" / "Add More" are links (`<a>` + arrow glyph, Cobalt); the arrow is decorative (`aria-hidden`).
- The Progress Bar carries `role="progressbar"` with `aria-valuenow`/`min`/`max` and an `aria-label` naming the tier + count (shipped: "Super Fan tier: 3 of 10 stamps earned toward the next tier"); stamps and the goal numeral are `aria-hidden`. Never rely on tier color alone — the caption + goal numeral carry the meaning.
- Favorites are Product Cards: each is a link to the performer; the favorite `__fav` is a `button` with `aria-pressed` + an `aria-label`; whole-card `:focus-visible` Cobalt outline.
- Settings rows are List Items — arrow rows are `<a>` (navigate); expandable rows (App Settings, Rate Our App) are `role="button"` with `aria-expanded` (chevron-down). Full-bleed dividers are decorative.
- The Bottom Tab Bar is the primary `tablist` with `aria-selected` (Profile selected).
- Info (ⓘ) icon has an `aria-label` (or is `aria-hidden` when the caption text carries the meaning); the Need Help button is a real button/link with a descriptive label.

## 6. Anti-drift contract

> **You may change:** slot content (§1 rightmost column) with real data — account/rewards data from page data, favorite imagery via `shared/performer-images.md`, per-tier pill/progress modifiers per the §4 tier mapping.
> **You may NOT change:** the composition or region order, component variants, chrome/canvas token bindings, or any component's internals — component fixes happen in the component's own spec, never patched at the screen level (base owns shared behavior). The only sanctioned screen-level overrides are the scoped ones in §2 (settings-icon Cobalt tint, section-header margin, goal-numeral overlay + last-stamp hide).
> **Email/marketing use:** this screen's pieces may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only; the assembled app screen itself is not an email/marketing artifact.

---

## Open questions for Vince

1. **Connect Spotify — screen-local vs Card promo variant.** Built here as a screen-local recessed block (`.vs-profile__spotify`, `--vs-color-surface-container`). It could be formalized as a **Card promo variant** if a reusable "notice/promo" pattern is wanted elsewhere; kept screen-local for now to avoid inventing a component from one instance. (It does not currently recur on any other screen.)
2. **Favorite thumbnails = real catalog performers.** The favorites use the formalized **performer-image system** (`shared/performer-images.md` + `performer-catalog.json` + `_scripts/performer_img.py pick 4 --category concerts --placement card-large`) — a **varied, real** set (Andrea Bocelli · Lollapalooza · Charli XCX · 5 Seconds of Summer) at 16:9, served from `media.vsstatic.com`. The mock's exact names (The Weeknd/Bad Bunny/etc.) aren't yet in the catalog — scrape-and-append them if those specific performers are wanted (favorites are per-user data regardless).
3. **Settings-row set + expandable vs navigate.** Confirm the six-row set and the interaction split: **App Settings** and **Rate Our App** show a **chevron-down (⌄ = expandable)**; the rest show an **arrow (→ = navigate)**; **Logout** has **no trailing** (terminal action). Adjust the set/behaviors if the current product differs.
4. **Settings glyph registration.** The four leading glyphs (person, mobile, shield-check, star) and the caption info glyph ship as complete inlined artwork but are not yet registry assets in `assets/icons/` — register them (or swap to registered equivalents) so the registry stays the only icon path. **Partial update (July 9 2026):** a canonical icon-scale Buyer Guarantee glyph now exists — `iconShieldCheck` (registered per `icons.md` §2.3; SHIELD pairing rule in `logos.md` §1.4). It is **different artwork** from this screen's inlined shield-check (measured from the live-app screen), so the "100% Buyer Guarantee" row was **not** silently swapped — confirm whether to repoint that row to the registered `iconShieldCheck` or register this screen's drawing separately.

---

## Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-07-01 | Rate Our App leading glyph = **star** (32 viewBox, renders 24, currentColor→Cobalt), replacing the source gear | Vince directive. |
| 2026-07-01 | Spotify glyph is **monochrome** — disc on-surface, waves knock out to the card fill; **no brand green** | Vince directive; theme-neutral mark on the recessed promo. |
| 2026-07-01 | Canvas = `--vs-color-surface` — no special canvas token; tiles/promo recess via `--vs-color-surface-container` **fill** | Chrome + page read as one surface (unlike Ticket Tab / Checkout); lift by fill, not elevation. |
| 2026-07-01 | Rewards pill + Progress Bar are **tier-colored per the member's current tier** (here `--tier-fan` green) with a **per-tier stamp count** (Super Fan = 10) | Vince "fix down to base" — the mapping + logic live in `components-progress-bar.md` / `components-app-bar.md`, the screen only sets modifiers. |
| 2026-07-06 | Phase-2 restructure — poured into the screen template | Hierarchy/layout only; provenance stripped to the repo ledger; stale pre-ship scaffold values reconciled to the shipped sheet (see Superseded values). |

## Superseded values (footnote — never build from this section)

Pre-ship draft values from v1.0 (July 1 2026) that do not match the shipped contact sheet and/or the latest correction contracts. Dropped July 6 2026 (Phase-2 audit):

| Stale value | Shipped/current value | Why superseded |
|---|---|---|
| Location chip = Cobalt (`--vs-color-primary`) | **Indigo accent** (`--vs-color-tag-indigo-label`) per `components-app-bar.md` §4.3 | App Bar July 2026 live-app correction pass (was Cobalt); the sheet ships indigo. |
| Goal numeral as flex sibling: `.vs-profile__progress { display:flex; align-items:center; gap: var(--vs-space-sm); }` · `.vs-profile__progress-goal { font-size: var(--t-minor-size); font-weight: var(--t-minor-w-bold); color: var(--vs-color-on-surface); flex: none; }` | Absolute overlay at the track end — `--t-detail-size`/`--t-detail-w-bold`, `--vs-white`, `padding-right: var(--vs-space-sm)`; wrapper `position: relative; margin-top: var(--vs-space-md)` | Contradicted the spec's own "no dot shows behind the numeral" rule; sheet ships the overlay. |
| Spotify block as a row: `display:flex; align-items:flex-start; gap: var(--vs-space-md);` | Column layout + `__spotify-head` row + `margin: var(--vs-space-lg) 0` | Contradicted the block's own anatomy (glyph+title row, body below, action bottom-right); sheet ships the column. |
| `.vs-profile__scroll` as flex column with `gap: var(--vs-space-lg)`; `.vs-profile__rewards` flex column `gap: var(--vs-space-md)`; `__email` `margin: 0` | Per-block margins (identity mb-lg · email mt-2xs · rewards mb-xl · progress mt-md · caption mt-sm · headers mb-md · spotify my-lg · help mt-lg · version mt-md) | Draft spacing scheme; the sheet refined it to per-block margins. |
| 2-up grids `gap: var(--vs-space-md)` | `gap: var(--vs-space-sm)` + `max-width: 375px` (both grids; rewards grid owned by `components-rewards-stat.md` §9) | Sheet + the owning component spec both ship `sm`. |
| Settings leading icons cited as registry names `iconUser` / `iconMobile` / `iconGuarantee` | Inlined complete source artwork (person / mobile / shield-check glyphs) — **not** those registry assets | Registry `iconUser.svg` is a different drawing; `iconMobile`/`iconGuarantee` were never registered. Registration flagged (Open questions Q4). |

---

*Promotion path: 01 Working → 02 Updated (after Vince review) → 03 Final*
