# VS Iconography — shared logic (SHARED)

**Platform:** SHARED — single source of truth for web + app
**Status:** SOLIDIFIED — v1.4 (July 9 2026 — `iconShieldCheck` registered; Buyer Guarantee SHIELD pairing rule cross-referenced) · v1.3 July 7 2026 (registration batch: chevron-right / close / zoom-in / image-fallback / heart; sanctioned Solid list locked) · v1.2 July 6 2026 (icon style & sourcing policy locked; registry inventory measured) · Phase-2 restructure July 6 2026 (layout only apart from the two logged changes)
**Registry (the ONLY icon path):** `assets/icons/` — 48 single-color SVG files, `currentColor` fill, inlined complete and unmodified (harness byte-matched)
**Rendered by:** every component spec on both platforms — key icon-owning specs listed in §4 Platform pointers
**Covers:** Style & sourcing policy · icon grid · sizing · color · naming · registry inventory · registration procedure · accessibility

> This file owns the LOGIC (glyph roles, sourcing policy, grid/sizing rules, the registry contract). Platform specs own only placement styling and MUST point back here — duplicated icon logic in `web/` or `app/` is a defect.

> Icons are a system primitive — like color, type, and shape tokens. Components reference icons; icons themselves never reference components. If an icon lives only inside one component (decorative ornament), it does not belong in this library.

> **App default: line style.** All app nav and chrome icons render as line/outline drawings at rest; registered filled companions render only in their documented selected states (see §1.2 and `components-bottom-tab-bar.md` (app package)). (Web uses the same library but selection on web tends to be color-only.)

---

## 1. The logic (canonical)

### 1.1 Mental model

A VS icon is a **single-color SVG drawn on a 20×20 grid that inherits its color from its parent text via `currentColor`.** Icons carry semantic meaning (calendar = date, ticket = pricing, home/away = team allegiance) — they are not decorative ornaments and should never duplicate a label that is already shown.

| Axis | Options |
|---|---|
| Grid | **20×20** (default) — designed full-bleed inside the box, ~2px optical padding to the artwork |
| Fill | **`currentColor` only** — single path, single color. No gradients, no multi-tone. |
| Render size | **20px** (default) · **16px** (small chrome — badges, urgency banners) · **24px** (touch chrome — bottom nav, hero) |
| Stroke model | **Filled paths**, not strokes — keeps weight consistent at all render sizes |

> **Why `currentColor` only:** the icon's color is set by the surrounding text token (`--t-{role}` color cascade or explicit `color:`). This means icons automatically theme themselves correctly when dropped into chips, buttons, alerts, list items, etc. — no per-context overrides required.

> **Terminology:** "filled paths, not strokes" describes the SVG **drawing technique** (path outlines with fill, no `stroke`). It is unrelated to the **glyph style** distinction in §1.2 — an *unfilled (Regular)* glyph is an outline drawing that is still built from filled paths.

### 1.2 Icon style & sourcing — LOCKED (Vince, July 6 2026)

> **Registry SVGs are the ONLY icon path — in every mode.** Production specs, prototypes, contact sheets, and AI-tool output all render icons by inlining registry files from `assets/icons/` (complete, unmodified — the harness byte-matches inlined paths against the registry). **No kit scripts, no icon fonts, no external fetches — org-blocked.**

- **Glyph vocabulary follows Font Awesome Classic.** When choosing or naming a glyph role, reference the FA Classic vocabulary (e.g. FA *bell*, FA *circle-exclamation*, FA *cc-visa*) — but the rendered asset is always the registered VS file, never an FA runtime, kit, or font.
- **ALWAYS favor unfilled (Regular).** The default style for every glyph is the unfilled/outline (FA Regular) drawing.
- **Filled (Solid) only per the SANCTIONED SOLID LIST (locked — Vince, July 7 2026):**
  1. **Filled selected states** — the four Bottom Tab Bar nav pairs (`iconBagFilled` · `iconTicketsFilled` · `iconGamepadFilled` · `iconUserFilled`), line → filled on select.
  2. **Filled `iconEye` "live" states** — the filled eye reserved for high-emphasis live/viewing signals (the outlined `iconEyeView` is the default).
  3. **Favorite-On heart fill** — the favorite toggle's On state fills the heart (currently a CSS recolor of the single `iconHeart` path — see §2.3; a distinct `iconHeartFilled` asset would fall under this same sanction if one is ever minted).

  These are likely the complete set — **any other filled asset or filled use-case = check in with the user first.** Uses within the documented cases above need no check-in.
- **Check in with the user first** before (a) building a **NEW filled asset**, or (b) using a filled icon in a **NEW use-case** in prototypes.
- **New glyphs:** source the real SVG artwork (user-supplied, or from the licensed FA Classic set available on disk), then normalize + register per §2.4. Inline complete — **never hand-typed, truncated, or recolored.** Pick the glyph by rendering the source, not by name.

### 1.3 Icon tiers & sizing

VS icons live in two tiers, each with its own viewBox:

| Tier | viewBox | Use | Examples |
|---|---|---|---|
| **Body** | `0 0 20 20` | Inline-with-text icons. Chips, list-item meta, form affordances, button leading/trailing icons, badges. | `iconFilter`, `iconCalendar`, `iconTicket` (price tag), `iconDeals`, `iconHome` |
| **Nav** | `0 0 24 24` | Standalone navigation icons rendered larger than text. Bottom Tab Bar, App Bar icon buttons. Aligns with Material / iOS native nav conventions. | `iconBag`, `iconTickets` (concert ticket), `iconGamepad`, `iconUser` |

Within a single tier, render size scales by CSS — the viewBox is fixed and the artwork was drawn full-bleed. Don't ship per-size variants of the same icon within a tier.

> The tier grids are the **target standard for new artwork**. The current registry contains measured off-grid exceptions — see the inventory note in §2.3.

**Sizing scale (render dimensions):**

| Render size | Tier | Use |
|---|---|---|
| **16px** | Body | Badges, urgency banners, helper-text inline |
| **20px** | Body | Default — chips, list-items, buttons |
| **24px** | Nav | Bottom Tab Bar, App Bar icon buttons, primary toolbar |
| **32px** | Nav | Hero CTAs, large touch targets |

> **Touch target ≠ icon size.** A 24px nav icon used as the visual of a button still needs a 48×48 hit area (provided by the parent button's padding).

### 1.4 Color

Icons inherit their color from the parent's `color` value via `fill="currentColor"` on every path. There is **no** icon-specific color token.

| Context | Resolved color | Why |
|---|---|---|
| Inside `.vs-chip` (Neutral) | `#04092C` (chip default text) | Inherits chip text color |
| Inside `.vs-chip` (Teal, hover/pressed) | `#086E88` (teal-600) | Inherits Teal variant text |
| Inside `.vs-btn--primary` | `#FFFFFF` (on-primary) | Inherits button text |
| Inside `.vs-alert--success` | `--vs-color-on-success-container` | Inherits alert text |
| **Filter row leading icons** | **`#086E88` (teal-600) — explicit override** | See "Leading icons in Filter Row" exception below |

**Exception — Leading icons in Filter Row.** Inside `.vs-filter-row`, leading icons on action chips (calendar / ticket / deals / home) render at **teal-600 (`var(--vs-color-on-accent-container)`)** regardless of the chip's variant. This is a deliberate cross-variant convention: the teal ink signals "this control adjusts a filter dimension" and reads consistently across a row that may mix Neutral chips (no value applied) with Teal chips (value applied). The override is applied at the row level, not the icon — see `chips-and-filter-row.md` (web package) (Part B — Filter Row) for the implementation.

Non-filter-row contexts always inherit `currentColor` and never set a fixed icon color.

### 1.5 Status glyph set (canonical)

> **Status glyph set (reconciled June 2026).** VS standardizes status feedback on a single **circle family** so the four states read as one consistent set: **success = `iconCheckCircle`** (circle-check) · **warning = `iconWarningCircle`** (circle-exclamation) · **error = `iconErrorCircle`** (circle-X) · **info = `iconInfoCircle`** (circle-i). `iconErrorCircle` was previously drawn as a circle-exclamation; that art was renamed to `iconWarningCircle` (its true role) and `iconErrorCircle` is now a true circle-X. **`iconWarningTriangle` is retained as the high-emphasis variant** — use it for page-level banners / blocking warnings where the universally-recognized triangle adds urgency; use the circle for in-flow status (alert cards, inline validation, status cards).

> **Guarantee pairing rule (Vince, July 8 2026).** Buyer Guarantee and guarantee claims pair with the **SHIELD family** — the seal (`assets/logos/buyer-guarantee-seal.svg`, `logos.md`) where the placement supports its size and full-color treatment; **`iconShieldCheck`** at icon scale. **Checkmarks (`iconCheck`, `iconCheckCircle`, ✅) carry success/confirmation semantics and are never guarantee marks.** Canonical rule + the seal's permitted placements: `logos.md` (seal section).

> **Glyph-name reconciliation (June 2026).** **Info:** `iconInfoCircle` (in the Status glyph set above) is canonical; `iconCircleInfo.svg` is a legacy duplicate of the same glyph — do **not** reference it (slated for removal). **Clear/dismiss:** use `iconCloseCircle`; there is no separate `iconClear` asset — any `iconClear` reference should resolve to `iconCloseCircle`. **Generic glyphs:** mail/envelope + host/person + clock come from the **FA Classic vocabulary** (no custom VS art registered yet — registration required before use, per §1.2/§2.4). `iconLock` + `iconEyeOff` are custom VS icons (added June 2026, password / secured inputs).

### 1.6 Naming

| Pattern | Example |
|---|---|
| File name | `icon` + PascalCase role, `.svg` extension — e.g. `iconCheckCircle.svg` |
| Symbol/CSS class (when needed) | `.vs-icon-camel-case` |
| Comment header | One-line purpose · color binding · default render size |

Pick the **role** the icon plays, not the literal object — `iconDeals` (price/promo signifier) is better than `iconMoneyBills`. If two icons illustrate the same role, pick one and retire the other; do not ship both.

---

## 2. Data contract

### 2.1 Registry

- **Location:** `assets/icons/` — 48 SVG files (measured July 6 2026; +5 registered July 7 2026; +1 registered July 9 2026).
- **Consumption:** inline the complete file contents into markup (preferred — see §3.1), or reference the file directly for prototypes. The build harness byte-matches inlined icon paths against the registry files, so any hand-edit, truncation, or recolor of an inlined path fails verification.
- **No other source resolves an icon** — no kit scripts, no icon fonts, no CDN/external fetches (§1.2).

### 2.2 SVG file standard

Every icon file follows this template:

```svg
<!-- VS Design System — {Name} icon ({role / where it appears})
     Token-bound color: currentColor (inherits from parent text).
     Render at 20×20 (default), 16×16 (small chrome), or 24×24 (touch chrome). -->
<svg width="20" height="20" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path fill-rule="evenodd" clip-rule="evenodd" d="…" fill="currentColor"/>
</svg>
```

Rules:

- `viewBox="0 0 20 20"` is fixed (Body tier; Nav tier uses `0 0 24 24`) — the target grid for all new artwork.
- `width`/`height` in the SVG file default to 20 — consumers may override via CSS or attribute.
- All `fill` attributes resolve to `currentColor` — no hex, no `rgba()`, no named colors. (Sole exception: full-color **brand marks** such as `iconCardAmex.svg`, inlined as-is and never recolored — see §2.3.)
- `stroke` is avoided (use filled paths). If a stroke is essential for shape clarity, set `stroke="currentColor"` and `stroke-width` in user units (1.25 typical at 20×20).
- Single `<path>` where possible. Multiple paths allowed only when shape requires it (e.g. compound icons with cut-outs via `fill-rule="evenodd"`).
- No inline `style`, no `<defs>`, no filters, no clip-paths unless necessary.
- No XML namespaces beyond `xmlns="http://www.w3.org/2000/svg"`.

### 2.3 Registry inventory — measured July 6 2026, registration batches July 7 + July 9 2026 (48 files)

**Body & chrome glyphs (40 files):**

| File | viewBox (measured) | Role | Used in | First component |
|---|---|---|---|---|
| `iconFilter.svg` | `0 0 20 20` | Three-line filter glyph — opens / surfaces filter controls | Search results header | Filter Row |
| `iconSliders.svg` | `0 0 24 24` | Three horizontal sliders w/ knobs — adjust/open filters | Production Page Filters Row leading toggle (canonical filter-menu icon) | Filters Row |
| `iconCalendar.svg` | `0 0 20 20` | Date-related filter or input | Date filter chips, date pickers, list-item meta | Filter Row |
| `iconTicket.svg` | `0 0 20 20` | Price-tag-style ticket — pricing / ticket-quantity filter | Price filter chips, ticket-listing rows | Filter Row |
| `iconDeals.svg` | `0 0 20 20` | Money / deal / promo filter | Deal filter chips, urgency banners, promo cells | Filter Row |
| `iconHome.svg` | `0 0 20 20` | Home/away allegiance filter (sports), home-park context | Sports filter rows, venue meta | Filter Row |
| `iconCheck.svg` | `0 0 16 16` | Bare checkmark — feedback / selection glyph. **Never a guarantee mark** — guarantee claims pair with the SHIELD family (§1.5 pairing rule; `iconShieldCheck` / the seal in `logos.md`) | Alerts, inline validation | Messaging |
| `iconShieldCheck.svg` | `0 0 20 20` | Shield with interior check — **Buyer Guarantee / guarantee-claim glyph at icon scale** (guarantee/trust rows at icon scale). Canonical per Vince, July 8 2026; the SHIELD-family pairing rule lives in `logos.md` (seal section). Source path preserved byte-identical (30-grid artwork, uniform `scale(0.66667)` transform onto the Body grid — normalization approved Vince, July 9 2026) | Guarantee/trust rows, trust bands, checkout reassurance rows at icon scale | Logos / trust surfaces |
| `iconCheckCircle.svg` | `0 0 22 22` | **success** — Status glyph set (§1.5) | Alerts, inline validation, messaging, status cards | Messaging |
| `iconWarningCircle.svg` | `0 0 22 22` | **warning** — Status glyph set (§1.5) | Alerts, inline validation, messaging, status cards | Messaging |
| `iconErrorCircle.svg` | `0 0 22 22` | **error** (circle-X) — Status glyph set (§1.5) | Alerts, inline validation, messaging, status cards | Messaging |
| `iconInfoCircle.svg` | `0 0 22 22` | **info** — Status glyph set (§1.5) | Alerts, inline validation, messaging, status cards | Messaging |
| `iconWarningTriangle.svg` | `0 0 22 22` | High-emphasis warning variant — Status glyph set (§1.5) | Page-level banners, blocking warnings | Messaging |
| `iconCircleInfo.svg` | `0 0 16 16` | **LEGACY duplicate** of `iconInfoCircle` — do NOT reference; slated for removal (§1.5) | — | — |
| `iconEye.svg` · `iconEyeOff.svg` | `0 0 24 24` | Password reveal toggle — `iconEye` = show, `iconEyeOff` = hide (eye with slash) | Password input (trailing toggle) | Inputs |
| `iconEyeView.svg` | `0 0 24 24` | Eye (**OUTLINED**) — viewing / "Recently Viewed". VS defaults to outlined variants; the filled `iconEye` is reserved for high-emphasis "live" states. | Filters Row + Filters Panel "Recently Viewed"; "fans shopping" banner | Production Page |
| `iconLock.svg` | `0 0 24 24` | Padlock — password / secured-field leading affordance | Password & secured inputs (leading slot) | Inputs |
| `iconFlame.svg` | `0 0 17 17` | Urgency / hot deal | Urgency banner, marketing accents | Urgency |
| `iconInstantTicket.svg` | `0 0 16 16` | Reward/trust | Rewards tier indicators, ticket-listing meta | Rewards / List Items |
| `iconSuperSeller.svg` | `0 0 16 16` | Reward/trust | Rewards tier indicators, ticket-listing meta | Rewards / List Items |
| `iconTrendingDown.svg` | `0 0 24 24` | Price drop indicator | Ticket listings, deal cards | Cards |
| `iconWheelchair.svg` | `0 0 16 16` | Wheelchair / ADA Accessible (ISA pictogram) | Filters Row ADA chip, accessibility affordances | Filters Row |
| `iconSort.svg` | `0 0 24 24` | Sort toggle — up/down double-arrow; opens / cycles a sort order. Drawn on the nav grid, rendered at **20px** control size — not the Body 20×20 default. | Bottom Sheet marketplace header (sort control), listing sort affordances | Bottom Sheet |
| `iconCardVisa.svg` | `0 0 24 24` | Visa card-brand glyph — monochrome `currentColor` (matches FA *cc-visa*, brands family); NOT Visa's full-color logo. First of a card-brand family. | Checkout Card → Payment card-on-file (leading mark); Selector composed content (leading glyph) | Checkout 2.0 |
| `iconCardAmex.svg` | `0 0 32 32` (native — as-is) | American Express card-brand glyph — **full-color brand mark** (Amex blue `#0078A9` + white), inlined **as-is** from the FA *cc-amex* (brands family) source artwork; render ~24px card width. **Not** `currentColor` — a full-color brand logo does **not** follow the ink or theme-flip (never recolored). Second of the card-brand family. | Selector composed content (leading glyph — payment-method option) | Selectors (composed content) |
| `iconSearch.svg` | `0 0 20 20` | Magnifier — discovery / search entry | Search Bar (leading icon) | Search Bar |
| `iconCloseCircle.svg` | `0 0 20 20` | ✕-in-ring — clear/dismiss affordance; renders in the control's accent (Cobalt in Search Bar), distinct from the error glyph | Search Bar (clear button); dismissible inputs | Search Bar |
| `iconArrowLeft.svg` | `0 0 32 32` | App Bar chrome — back navigation | App Bar icon buttons | App Bar |
| `iconBellPlus.svg` | `0 0 32 32` | App Bar chrome — notifications (add/subscribe) | App Bar icon buttons | App Bar |
| `iconShare.svg` | `0 0 32 32` | App Bar chrome — share | App Bar icon buttons; share affordances | App Bar |
| `iconBell.svg` | `0 0 32 32` | **Plain notifications bell** — real FA *bell* source artwork supplied by Vince (July 2026) | App Bar right slot on root tab screens (Shop homepage) | Shop Screen |
| `iconLocationDot.svg` | `0 0 24 24` | Location / venue pin | App Bar location-currency chip, venue meta | App Bar |
| `iconMap.svg` | `0 0 32 32` | **Map + location pin** — real FA *map-location-dot* source artwork supplied by Vince (July 2026) — launches the venue **Map** view | Shop Search row Map button (round) | Shop Screen |
| `iconBadgeDollar.svg` | `0 0 32 32` | `$`-in-seal — **Lowest Price Guarantee** campaign mark | Up Next promo card (guarantee variant) | Shop Screen |
| `iconChevronRight.svg` | `0 0 14 14` (native — as-supplied) | Right-pointing chevron — drilldown / card-nav affordance (FA *chevron-right*) | Web nav mega-menu / drawer drilldown rows; Checkout Card nav chevron | Navigation (web) |
| `iconClose.svg` | `0 0 30 30` (native — as-supplied) | **Plain ✕** — close/dismiss chrome (FA *xmark*; distinct from the ringed `iconCloseCircle` clear affordance) | App Bar close (Checkout), dialog/sheet close | Checkout 2.0 |
| `iconZoomIn.svg` | `0 0 30 30` (native — as-supplied) | Magnifier-with-plus — zoom-in on imagery (FA *magnifying-glass-plus*; distinct from `iconSearch`) | Checkout hero Zoom pill | Checkout 2.0 |
| `iconImageFallback.svg` | `0 0 30 30` (native — as-supplied) | Image-with-slash — image-load-failure placeholder (FA *image-slash*; per Vince, July 7 2026) | Card / list-item image-fail empty states | Cards |
| `iconHeart.svg` | `0 0 20 20` | **Favorite heart** — promoted July 2026 from the Product Card component-local canonical path (`components-product-card.md` §9, app package). **One path for both states:** Off = stroked/unfilled, On = the **same path** filled via CSS recolor — no distinct filled artwork exists, so no `iconHeartFilled` is registered (the favorite-On fill is a sanctioned Solid use, §1.2). | Product / Performer Card + list-item favorite buttons (16px glyph in the 32px favorite circle) | Product Card |

**Nav pairs (8 files) — line glyph + filled companion:**

| Pair | viewBox (measured) | Role | Used in |
|---|---|---|---|
| `iconBag.svg` · `iconBagFilled.svg` | `0 0 24 24` | Shop entry | Bottom Tab Bar "Shop" |
| `iconTickets.svg` · `iconTicketsFilled.svg` | `0 0 24 24` | "My Tickets" inventory (distinct from `iconTicket.svg` price-tag) | Bottom Tab Bar "My Tickets" |
| `iconGamepad.svg` · `iconGamepadFilled.svg` | `0 0 24 24` | Play / rewards arcade | Bottom Tab Bar "Play" |
| `iconUser.svg` · `iconUserFilled.svg` | `0 0 24 24` | Profile / account | Bottom Tab Bar "Profile" |

Each pair: line glyph at rest + **filled companion in the selected state** — the Bottom Tab Bar swaps line → filled on select (Vince, July 2026; see `components-bottom-tab-bar.md` (app package) for the reveal/fade mechanics). These are the registered filled icons of §1.2; using them in this documented use-case needs no check-in.

> **viewBox reality (measured July 6 2026, +5 July 7 2026 — flagged for normalization).** The tier grids (§1.3) are the target; the shipping registry measures as follows. **On the Body 20×20 grid (9):** `iconFilter`, `iconCalendar`, `iconTicket`, `iconDeals`, `iconHome`, `iconSearch`, `iconCloseCircle`, `iconHeart`, `iconShieldCheck` (July 9 2026 — source path byte-identical, rescaled onto the grid via a uniform `scale(0.66667)` transform). **On the Nav 24×24 grid (17):** the four nav pairs, `iconSliders`, `iconEye`, `iconEyeOff`, `iconEyeView`, `iconLock`, `iconTrendingDown`, `iconSort`, `iconLocationDot`, `iconCardVisa`. **Off-grid (22):** the status circle family (`iconCheckCircle`, `iconWarningCircle`, `iconErrorCircle`, `iconInfoCircle`, `iconWarningTriangle`) at `0 0 22 22`; small badge glyphs (`iconCheck`, `iconCircleInfo`, `iconInstantTicket`, `iconSuperSeller`, `iconWheelchair`) at `0 0 16 16`; `iconFlame` at `0 0 17 17`; App-Bar-family glyphs (`iconArrowLeft`, `iconBellPlus`, `iconBell`, `iconShare`, `iconMap`) and `iconBadgeDollar` at `0 0 32 32` (they render at their App Bar icon-button control size); `iconCardAmex` at `0 0 32 32`; the July 7 2026 registration batch at its **native as-supplied viewBoxes** (paths kept byte-identical to the source artwork, only fills normalized to `currentColor`) — `iconChevronRight` at `0 0 14 14`, `iconClose` / `iconZoomIn` / `iconImageFallback` at `0 0 30 30`. `iconCardAmex` keeps its **native `viewBox 0 0 32 32`** deliberately — it is a full-color brand logo inlined **as-is** (no rescale, so the paths byte-match the source); it renders at ~24px card width via CSS. `iconCardVisa` was normalized to `0 0 24 24` in the Checkout pass. Normalize the non-brand exceptions to the tier grids in a future icon pass (brand marks stay as-is).

> **Checkout 2.0 glyphs (June 25 2026).** The Checkout screen uses one new custom glyph (`iconCardVisa`, above) and otherwise composes existing glyphs from the FA Classic vocabulary — no other custom icons minted: **Payment card mark** → `iconCardVisa` (= FA *cc-visa*); **App Bar close (plain ✕)** → FA *xmark* (the source export's trailing-icon artwork is a magnifier-with-slash, **not** the close — so the close is sourced as the standard FA *xmark*, distinct from the ringed `iconCloseCircle`); **hero Zoom** → FA *magnifying-glass-plus*; **card nav chevron** → FA *chevron-right*. **Reused as-is:** `iconWarningCircle` (= FA *circle-exclamation*, the Delivery billing-alert row, rendered in `--vs-color-warning-line`), `iconInfoCircle` (sticky-bar Total info), and `iconEyeOff` (CVV hide/show toggle). The three FA-vocabulary glyphs (*xmark*, *magnifying-glass-plus*, *chevron-right*) were **registered July 7 2026** from Vince-supplied source artwork as `iconClose` / `iconZoomIn` / `iconChevronRight` (that flag is resolved). The shipped Checkout contact-sheet demo (close ✕, hero zoom, Icon-Button `#ib-close` sprite) was repointed to the registry `iconClose` / `iconZoomIn` paths on July 7 2026 — that demo flag is resolved too.

> **Shop screen glyphs (July 2026).** The Shop homepage adds three glyphs; all inline the complete source path (fill/stroke → `currentColor`, never truncated):
> - **`iconBell`** (`viewBox 0 0 32 32`, App Bar family) — the **plain notifications bell**, inlined complete from the FA *bell* source artwork Vince supplied (July 2026; fill normalized to `currentColor`). Replaces the interim bell that was hand-derived from `iconBellPlus` (assets-as-is: derived glyphs are not allowed). Color comes from the parent (`currentColor`); on the Shop App Bar the parent is `.vs-app-bar__icon-btn--indigo` → `--vs-color-tag-indigo-label`.
> - **`iconMap`** (`viewBox 0 0 32 32`) — **map + location pin**, inlined complete from the FA *map-location-dot* source artwork Vince supplied (July 2026; fill normalized to `currentColor`). Replaces the interim hand-authored folded-map glyph (that flag is resolved). Renders in the 24px icon slot of the Icon Button primitive (Contained · Brand · Medium 40 = the Shop Map button; icon slots scale with the circle, `icon = circle − 16`).
> - **`iconBadgeDollar`** (`viewBox 0 0 32 32`) — `$`-in-seal, the Lowest Price Guarantee campaign mark. Inlined **exactly** from the uploaded FA *badge-dollar* artwork (source fill `#78E4E8`), normalized to `currentColor` so the promo card tints it with `--vs-color-accent-dim`. Full path preserved in `components-promo-card.md` (app package) markup.

The custom library is intentionally curated. Add an icon when (a) a new component needs it, (b) no existing icon plays the same role, AND (c) no registered glyph covers the FA Classic vocabulary role — then register per §2.4.

### 2.4 Registering a new glyph (procedure)

1. **Reuse before invent** — confirm no registered glyph already plays the role (§2.3; one glyph per role, §1.6).
2. **Name the role** (`icon` + PascalCase, role not literal object) and identify its FA Classic vocabulary reference (§1.2).
3. **Obtain the complete source artwork** — user-supplied file or the licensed FA Classic SVG on disk. Never draw, hand-type, truncate, or approximate paths; pick the glyph by rendering the source, not by name. No external fetches (org-blocked).
4. **Normalize:** all fills/strokes → `currentColor` (full-color brand marks stay as-is — never recolored); draw/scale new artwork on the Body `0 0 20 20` or Nav `0 0 24 24` grid (brand marks keep their native viewBox); add the header comment (role · color binding · default render size) per §2.2.
5. **Register:** drop the file in `assets/icons/` and add its inventory row (with measured viewBox) in §2.3.
6. **Filled (Solid) asset, or a filled glyph in a new use-case → check in with the user first** (§1.2).

---

## 3. Usage rules

### 3.1 Markup patterns

**Inline `<svg>` (preferred):**

```html
<svg class="vs-chip__icon-leading" width="20" height="20" viewBox="0 0 20 20" aria-hidden="true">
  <path d="…" fill="currentColor"/>
</svg>
```

Inline gives you `currentColor` inheritance for free and avoids an extra HTTP request per icon. Use when the icon is decorative (label communicates the meaning). The inlined path must be the **complete, unmodified** registry file contents (§2.1).

**`<img>` reference:**

```html
<img src="assets/icons/iconCalendar.svg" width="20" height="20" alt="" aria-hidden="true">
```

Useful for prototyping or when many copies of the same icon would bloat HTML. **Note:** `currentColor` in an `<img>`-referenced SVG resolves to the SVG's own `color` (typically inherited as `canvastext` / browser default), not the parent page's color. This means `<img>`-referenced icons **do not theme** the same way as inline SVGs.

**CSS background:** avoid for documented system icons — backgrounds break `currentColor` and lose accessibility hooks. Reserve for purely decorative ornaments.

**For AI tools generating VS-styled UI:**

1. **Check the registry inventory first** (§2.3). If a registered glyph plays the role, inline its complete file contents (preferred) or use the `<img>` pattern for throwaway prototypes.
2. **No registered glyph →** follow §2.4 (source the FA Classic artwork, normalize + register). Never load an icon kit, icon font, or CDN stylesheet — org-blocked (§1.2).
3. **Always size from the tier table** (§1.3) — 20px for inline body, 24px for nav.
4. **Always color via `currentColor`** so the parent's text color theme-resolves the icon. Don't hardcode a hex. (Full-color brand marks excepted — never recolored.)
5. **Always include `aria-hidden="true"`** when the icon is decorative (paired with a visible label). Use `aria-label` on the parent button when the icon is the only affordance.
6. **Filled glyph in a new use-case → check in with the user first** (§1.2).

### 3.2 Accessibility

Icons are either **decorative** (label communicates meaning) or **informative** (icon is the only way to know what the control does). Pick one model per usage and tag accordingly.

| Mode | Markup | When |
|---|---|---|
| Decorative | `aria-hidden="true"` on the `<svg>`, no `alt` on `<img>` | Icon paired with a visible text label (chip with leading icon + label, button with icon + label) |
| Informative | `<svg role="img" aria-label="Filter">` or `<img alt="Filter">` | Icon-only control (icon-only chip, icon button) |

Never use both `aria-hidden` and `aria-label` on the same node — they conflict.

For icon-only controls, the **parent** `<button>` carries the accessible name via `aria-label`, and the inner `<svg>` stays `aria-hidden`. This is the cleaner pattern:

```html
<button class="vs-chip vs-chip--icon-only" aria-label="Show filters">
  <svg aria-hidden="true" width="20" height="20" viewBox="0 0 20 20">
    <path d="…" fill="currentColor"/>
  </svg>
</button>
```

### 3.3 Do / Don't

**Do:**
- Use `currentColor` — let the parent's text color theme the icon.
- Keep the tier viewBox (20×20 body / 24×24 nav); resize via `width`/`height`.
- Pair icons with a visible label whenever possible.
- Give icon-only controls an `aria-label` on the parent button.
- Add a header comment to every new icon file describing role + render size.
- Favor the unfilled (Regular) glyph — always (§1.2).

**Don't:**
- Hardcode hex colors inside icon SVGs — breaks theming. (Brand marks excepted, as-is only.)
- Ship multiple size variants of the same icon (16/20/24) — the same SVG scales.
- Use icons as pure decoration — every icon should convey something the label doesn't.
- Mix filled and stroked/outline glyphs in the same row or panel — they read at different visual weights.
- Use icon fonts or kit scripts — they break `currentColor` per-path control, fail at high zoom, and are org-blocked (§1.2).
- Override icon color inline to a hex when the parent's text color already resolves to the right value — let the cascade do the work.
- Hand-type, truncate, recolor, or "clean up" registry artwork — the harness byte-matches inlined paths.

---

## 4. Platform pointers

| Platform | Styling spec | What it owns |
|---|---|---|
| App | `components-bottom-tab-bar.md` (app package) | Line→filled selected-state swap for the four nav pairs (reveal/fade mechanics) |
| App | `components-app-bar.md` (app package) | App Bar chrome glyph placement (`iconArrowLeft`, `iconBell`, `iconBellPlus`, `iconShare`, `iconLocationDot`) |
| App | `components-icon-button.md` (app package) | Icon slot sizing — icon scales with the circle (`icon = circle − 16`) |
| App | `components-promo-card.md` (app package) | `iconBadgeDollar` guarantee-seal placement + full inlined path |
| App | `components-product-card.md` (app package) | Favorite-button placement + the `iconHeart` Off/On CSS recolor (stroked at rest, same path filled on favorite-On) |
| Web | `chips-and-filter-row.md` (web package) | Filter Row leading-icon teal-600 row override (Part B) |
| Web | `messaging.md` (web package) | Status glyph placement in alerts / banners / inline validation |

Platform specs restyle placement; they never re-specify glyph roles, sourcing, or the registry contract — that logic lives here.

---

## 5. Anti-drift contract

> **You may change:** nothing here without Vince's explicit direction — this is the canonical source for icon logic.
> **You may NOT change:** glyph roles, the registry-only sourcing policy (§1.2), tier grids, `currentColor` binding, naming, or the filled-icon check-in rule — unless the task input directly specifies it.
> Platform specs restyle; they never re-specify. If a needed glyph or rule is missing, flag it — don't fork locally (new glyphs go through §2.4; new filled assets/use-cases go through a user check-in).
> **Email/marketing use:** icons in email/marketing render from the same registry artwork (inlined or rasterized from the registry file) — may serve as a tailored base per the package router's email/marketing mode.

---

## Open questions (for Vince)

1. **Unregistered vocabulary glyphs — mail + host + clock.** Mail/envelope, host/person, and clock (recent-search history rows — web Search List Item, `components-search-list-item.md`) are referenced from the FA Classic vocabulary but have no registered VS art (no source artwork supplied yet) — under the registry-only policy they need a registration pass (source + normalize per §2.4) before use. (web package)

> **Resolved July 7 2026:** (a) the sanctioned Solid list is now locked in §1.2 (Bottom Tab Bar filled selected states · filled `iconEye` live states · favorite-On heart fill — anything else = check in with the user); (b) FA *xmark* / *magnifying-glass-plus* / *chevron-right* registered as `iconClose` / `iconZoomIn` / `iconChevronRight`, plus `iconImageFallback` (image-fail placeholder) and `iconHeart` (promoted from the Product Card component-local path) — see §2.3.

---

## Superseded values (footnote — never build from this section)

- **Font Awesome runtime integration (superseded July 6 2026 — Icon style & sourcing policy, §1.2).** v1.1 documented a hybrid model: FA **Pro Kit** for web (a Kit `<script>` snippet in the document head; Kit ID in the engineering shared-secrets store) and the `@fortawesome/react-native-fontawesome` + `pro-light-svg-icons` / `pro-regular-svg-icons` npm packages for React Native (npm Pro auth token), with markup like `<i class="fa-light fa-magnifying-glass">`. Dropped because registry SVGs are the only icon path in every mode — kit scripts, icon fonts, and external fetches are org-blocked. Font Awesome survives as glyph **vocabulary** only (FA Classic).
- **FA weight mapping — "Light (300) preferred default; Regular acceptable fallback; Thin/Duotone avoided" (superseded July 6 2026).** Replaced by §1.2: vocabulary is FA **Classic**, always favor **unfilled (Regular)**; Solid only per the sanctioned use-case list. (Thin/Duotone remain out.)
- **"Selection states use color + bold label + pill, not a fill-style swap" and "Use the line style in both selected and unselected states; the filled companion is reserved for special cases (marketing screens, splash, hero contexts)" (superseded July 2026, Vince).** The Bottom Tab Bar now swaps line → filled on select — the filled companions' documented use-case. See `components-bottom-tab-bar.md` (app package).
- **"The static contact-sheet demo inlines these paths (no FA kit loaded there); specs reference the FA names for production" (Checkout 2.0 note tail, superseded July 6 2026).** FA names are vocabulary references only; production renders registry assets like every other mode.

---

## Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-05 | v1.1 — Nav tier 24×24 added; line/outline default for app chrome | Align with Material / iOS native nav conventions |
| 2026-06 | Status glyphs standardized on the circle family; `iconErrorCircle` redrawn as circle-X, old art renamed `iconWarningCircle`; `iconWarningTriangle` kept as high-emphasis variant | Four states read as one consistent set |
| 2026-06 | `iconInfoCircle` canonical; `iconCircleInfo` legacy dupe slated for removal; `iconClear` references resolve to `iconCloseCircle` | One glyph per role |
| 2026-06-25 | Checkout 2.0: `iconCardVisa` minted (normalized `0 0 24 24`); App Bar close = FA *xmark*, not the source trailing artwork (a magnifier-with-slash) | Source glyph misidentified; standard close vocabulary |
| 2026-07 | Shop: `iconBell` + `iconMap` re-registered from real source artwork (replacing a hand-derived bell and a hand-authored map); `iconBadgeDollar` inlined exactly, tinted via `--vs-color-accent-dim` | Assets-as-is — derived/hand-authored glyphs are not allowed |
| 2026-07 | Bottom Tab Bar swaps line → filled glyph on select (Vince) | Selection reads via four concurrent signals — pill, color, bold label, fill swap |
| 2026-07-06 | **Icon style & sourcing LOCKED (§1.2):** registry SVGs only, in every mode; FA Classic vocabulary; always favor unfilled (Regular); Solid per sanctioned list; user check-in for new filled assets/use-cases | Kit scripts / icon fonts / external fetches are org-blocked; one auditable, byte-matchable icon path |
| 2026-07-06 | Registry inventory measured per-file (42 files, viewBoxes recorded); teal ramp label corrected `Teal-700` → `teal-600` (`#086E88` = `--vs-teal-600`; no `--vs-teal-700` exists in the ramp) | Measure, don't assume; hex + token binding unchanged |
| 2026-07-07 | **Registration batch (+5 → 47 files):** `iconChevronRight` / `iconClose` / `iconZoomIn` / `iconImageFallback` normalized from Vince-supplied FA Classic artwork (fills → `currentColor`, paths byte-identical, native viewBoxes kept); `iconHeart` promoted from the Product Card component-local canonical path (no `iconHeartFilled` — On = same path CSS-recolored). **Sanctioned Solid list locked (§1.2).** | Registry-only policy — resolves the Checkout-glyph registration flag + the dead `iconChevronRight` ref in web navigation; one auditable icon path |
| 2026-07-08 | **Buyer Guarantee pairs with the SHIELD family (Vince):** shield-check (shield with interior check) is the canonical icon-scale Buyer Guarantee glyph; checkmarks (`iconCheck`, `iconCheckCircle`, ✅) carry success semantics and are never guarantee marks (§1.5; canonical rule in `logos.md` seal section) | No spec stated the pairing, so builders reached for checkmarks beside guarantee copy during testing |
| 2026-07-09 | **`iconShieldCheck` registered (+1 → 48 files, Body grid):** Vince-supplied 30×30 shield-check artwork normalized to registry format — `viewBox 0 0 20 20`, fill → `currentColor`, path data byte-identical to the source, uniformly rescaled via `scale(0.66667)` transform. Normalization approved as registration prep, not an assets-as-is violation (Vince) | Guarantee/trust rows need an icon-scale shield; the seal is a full-color 80px composite, too heavy at icon scale |
