# VS App Design System — Master Index
**Status:** SOLIDIFIED · **Updated:** July 6 2026 (Phase 2)
**Read this first** (after **`00-START-HERE.md`**, which sets the usage modes — Product UI strict / Email-marketing base+tailor — plus the non-negotiables and build workflow). This index maps every app component and token so you can find the right element for the right placement, know when to use it, and copy it out correctly. Platform: **APP** — the web equivalent is `web/00-INDEX.md` (web package).

---

## 0. How this system is laid out

- **Layers:** `tokens/` (universal) → shared logic (icons, logos, brand, **deal-score**, performer-images, `assets.md`) → app component specs + `vs-app-contact-sheet.html`. **Shared logic vs platform styling:** cross-platform truth (tokens + shared) is defined once; platform specs hold only styling and point back — never restate or fork the logic.
- **Bundles are generated, never edited by hand** — author in the source tree; the sync script (repo-only) rebuilds them.
- **Contact sheet:** `app/vs-app-contact-sheet.html` renders every component live. It carries an **inline `:root` mirror** of the tokens it uses; that mirror must stay in sync with `tokens/`. 9 tabs: ⬡ Foundations · ≡ Navigation · ☑ Inputs · ⬚ Buttons & FABs · ▭ Cards & Lists · ◗ Chips & Tags · 📣 Feedback · ⛶ Overlays · ▣ Screens.
- **Token resolution chain:** component CSS → **semantic** token (`--vs-color-*`, `--t-*`, `--vs-radius-*`, `--vs-space-*`, `--vs-elev-*`, `--vs-z-*`, `--vs-duration/ease-*`) → **base** ramp (`--vs-{hue}-{step}`, alpha steps, raw hex). Raw values live ONLY in base definitions (+ commented component-locked geometry).

**To use a component (copy-paste workflow):** copy the spec's **Markup** block + **Reference CSS** block; ensure the tokens it references exist (they're in `tokens/` and the contact-sheet inline `:root`). Never hardcode a value a token covers. Never re-spec something that exists — compose it (see §4).

**Theme:** one set of token names; light/dark resolve from `[data-theme]` on `<body>`. Demos render **once** and flip with the global toggle — never side-by-side light/dark markup.

---

## 1. Foundations — token quick reference

| Layer | Tokens | File |
|---|---|---|
| **Radius** | `--vs-radius-` `none`0 · `2xs`2 · `xs`4 · `sm`8 · `md`12 · `lg`16 · `xl`24 · `full`9999. One token per value, named by size (no component aliases). | `tokens/shape-tokens.md` |
| **Spacing** | `--vs-space-` `2xs`2 · `xs`4 · `sm`8 · `md`12 · `lg`16 · `xl`24 · `2xl`32 · `3xl`40 · `4xl`48 · `5xl`56. 8px grid (2xs/xs/md are sub-grid). | `tokens/spacing-tokens.md` |
| **Type** | `--t-{role}` roles: `nano`10 · `detail`12 · `minor`14 · `body`16 · `subhead`18 · `heading`20 · `title`26 · `prime`33 · `display`42 · `billboard`53 · `campaign`68 · `stage`86 · `arena`110. Per role: `-size/-w/-lh/-ls`; weight variants `-w-{med\|bold\|blk}`; caps variants `-caps-{ls\|lh\|tt}`. GT Walsheim only. | `tokens/vs-type-tokens.css`, `typography.md` |
| **Color — brand** | `--vs-color-primary` (Cobalt #1C6CDC) · `-on-primary` · `-primary-container` · `-primary-dark` (pressed) · `-secondary` (Magenta, brand) · `-accent`/`-trust` (Teal/Indigo). | `tokens/color-tokens.md` |
| **Color — surfaces** | `-background` (neutral page canvas — `#EFEFF6` / `#101435` dark; app screen list bg, distinct from `-surface-variant` Checkout canvas) · `-surface` · `-surface-bright` · `-surface-container` · `-surface-container-low` · `-surface-dim` · `-on-surface` / `-on-surface-2` / `-on-surface-3` · `-outline` / `-outline-focus` · `-inverse-surface` / `-inverse-on-surface` · `-scrim` · `-shadow` (navy ink). Base ramp (July 1 2026): `--vs-gray-600` = `#101435`, `--vs-gray-700` = `#04092C`. | `tokens/color-tokens.md` |
| **Color — feedback** | `-{success\|error\|info\|warning}` + `-{…}-container` + `-on-{…}-container`. | `tokens/color-tokens.md` |
| **Color — system** | `-disabled-content/-container/-border` · `-tag-{7 families}-{bg\|border\|text\|…}` · `-tooltip-surface`. | `tokens/color-tokens.md` |
| **Color — MAP ONLY** | `--vs-map-*` — seating-map zones + map-derived chrome (Seat Listing zone rail). **Never mix into UI tokens.** | `tokens/map-colors.md` |
| **Elevation** | `--vs-elev-0..4`. Shadow ink = navy `#04092C`; dark theme overrides to a white@10% glow via `[data-theme="dark"]`. | `tokens/elevation-tokens.md` |
| **Z-index** | `--vs-z-` `base`0 · `raised`1 · `sticky`100 · `fab`1000 · `toast`1100 · `tooltip`2000 · `dropdown`4000 · `backdrop`5000 · `banner`5050 · `nav`6000 · `sheet`6050 · `modal`7000 · `spinner`8000 · `alert`9000. | `tokens/elevation-tokens.md` |
| **Motion** | `--vs-duration-{instant\|fast\|base\|slow}` + `-loop-{spin\|bounce\|pulse}`; `--vs-ease-{standard\|entrance\|exit\|linear}`. | `tokens/motion-tokens.md` |
| **State** | `--vs-state-*` hover/press/focus layers. | `tokens/state-tokens.md` |

**Shared component logic** (cross-platform, lives in `shared/`, not a token): **Deal Score** score→tier classification — `10.0` Fantastic (≈ one per production) · `9.0–9.9` Excellent · `8.0–8.9` Great · `7.0–7.9` Very Good · `<7.0` none. **Single source of truth:** `shared/deal-score.md`. Platform styling: `components-tags-chips.md` (app) / `components-badges.md` (web). Never restate the ranges in a component spec. **Marketing highlight frame** (parameterized gradient/solid stroke recipe): `shared/marketing-frame.md` — **marketing-first**; app product use is exception-only (the Seat Listing `--highlight` frame is that component's own spec'd state, not this recipe). Concentric-corner rule for any stroked container: `tokens/shape-tokens.md`. **Orphan/widow line endings** — role→`text-wrap` mapping + surface split → `tokens/typography.md` §2.13 (marketing hard rule: `shared/brand-guidelines.md` §7).

---

## 1.5 Choosing the right component (decision guide)

**Pick by the job, not the look.** The catalog's per-row "Use when / NOT" is authoritative; this resolves the common confusions first. When two could fit, prefer the one whose *purpose* matches — and never build a new element if one of these covers it.

**Is it interactive? What does tapping it do?**

| If the job is… | Use | Not |
|---|---|---|
| Commit an action (submit, place order, navigate forward) | **Button** (`.vs-btn`) — one Contained primary per screen | a Chip or a Tag |
| Narrow / filter / select within a shown set (multi- or single-select) | **Chip** (`.vs-chip`; single-select group = `data-single-select`) | a Button (not an action) or a Tag (not interactive) |
| Show a static, non-interactive label (status, category, deal score) | **Tag** (`.vs-tag` / `.vs-tag-deal`) | a Chip (Tags don't select) |
| Enter free text / a value (CVV, promo, quantity typed) | **Input** (`.vs-input`) | a Chip (Chips pick from a set, don't accept entry) |
| Switch between parallel panels **within** a screen | **Tabs** (`.vs-tabs`) | Chips (filtering) or the Bottom Tab Bar (destinations) |
| Move between top-level app destinations | **Bottom Tab Bar** | in-page Tabs |
| An icon-only tap target (close, back, favorite, zoom) | **Icon Button** (`.vs-icon-btn` / `.vs-app-bar__icon-btn`) | a labelled Button |

**Which container?**

| If the content is… | Use | Not |
|---|---|---|
| A notice / message / status block (icon + title + body) | **Card** (`.vs-card`) | Product/Marketing card |
| An image-led, tappable product in a grid/carousel | **Product Card** (`.vs-pcard`) | Card or Marketing |
| An image-led promo / campaign cell | **Marketing Cards** (`.vs-mcard`) | Product Card |
| A vertical list of results / links (row per item) | **List Items** (`.vs-li`) | a card grid |
| A seat/section ticket listing on a Production page | **Seat Listing** (`.vs-seat-listing`) | generic List Items |
| A checkout order-facet summary row (tap to edit) | **Checkout Card** (`.vs-checkout-card`) | the notice Card |

**Which overlay / message?**

| If you need to… | Use | Not |
|---|---|---|
| Force a decision before continuing (blocking) | **Dialog** | Sheet / Snackbar |
| Offer filters / options / brief detail from the bottom | **Bottom Sheet** | Dialog |
| Give transient confirmation (undo, saved) | **Snackbar** | Banner (persistent) |
| Show a live social-proof / urgency count beside content | **Banner (Urgency)** | Snackbar |
| Give a non-blocking hint / label on hover/focus | **Tooltip** | Dialog |

If none of these fit, **stop and raise it with options + a recommendation** — don't invent a local alternative.

---

## 2. Component catalog

Columns: **Component** · **Purpose** · **Use when / not** · **Primary classes** · **Composes** · **Spec → demo tab**. Key tokens per component are in each spec's token map; foundations are in §1.

### Actions — `⬚ Buttons & FABs`

| Component | Purpose | Use when / NOT | Primary classes | Composes | Spec → tab |
|---|---|---|---|---|---|
| **Buttons** | Labelled action; Contained/Outline/Text × Lg/Md/Sm, loading, sticky (legal + **Checkout order-summary `.vs-checkout-bar`**), payment wrappers | One Contained primary per screen / NOT icon-only (Icon Button); payment buttons are brand-locked | `.vs-btn`, `--contained`/`--outline`/`--text`, `--lg`/`--md`/`--sm`, `--loading`, `__label`, `__icon`; `.vs-checkout-bar`, `__summary`/`__prices`/`__saved`/`__info` | Spinner (loading), icons, `iconInfoCircle` | `components-buttons.md` → Buttons & FABs |
| **Icon Button** | Circular icon-only primitive — icon **scales with the circle** (`icon = circle − 16`): Lg 48/32 · Md 40/24 · Sm 32/16 | Icon-only actions (close/back, map launcher, on-image) / NOT labelled actions (Button) or heart toggles (favorite control) | `.vs-icon-btn`, `--contained`/`--outline`/`--text`, `--lg`/`--sm`, `--neutral`/`--on-image`, `__icon` | consumed by Dialog/Sheet closes + the Shop Map button (`--contained` Md) | `components-icon-button.md` → Buttons & FABs / Overlays |

### Inputs & Selection — `☑ Inputs` · `◗ Chips & Tags`

| Component | Purpose | Use when / NOT | Primary classes | Composes | Spec → tab |
|---|---|---|---|---|---|
| **Inputs** | Text field/area, checkbox, radio, switch, slider/range, price-range lockup (PARTs A–E) | Any form entry / NOT in-place filtering (Chips) | `.vs-input`, `__field`, `__label`, `--filled`/`--outlined`/`--focused`/`--has-value`/`--error`/`--success`; `.vs-slider`/`--range`, `.vs-price-slider` | icons (leading/trailing, eye), status glyphs | `components-inputs.md` → Inputs |
| **Tags** | Static semantic labels — 7 families × Contained/Outline/Text; Deal Score badge | Status/category labels on cards & rows / NOT interactive selection (Chips) | `.vs-tag`, `--outline`/`--text`, `__icon`; `.vs-tag-deal`, `__badge` | `--vs-color-tag-*`, icons | `components-tags-chips.md` → Chips & Tags |
| **Chips** | Interactive filter/selection pills (4 types × states) | Narrowing a shown list, multi-select filters / NOT navigation (Tabs); not labels (Tags) | `.vs-chip`, `--action`/`--avatar`, `__leading`/`__chevron`/`__check` | icons | `components-tags-chips.md` → Chips & Tags |

### Containment & Cards — `▭ Cards & Lists` · `▣ Screens`

| Component | Purpose | Use when / NOT | Primary classes | Composes | Spec → tab |
|---|---|---|---|---|---|
| **Card** | Plain semantic card — 5 families × Block/Stacked/Compact | Notice/message/summary container / NOT image-led promo (Marketing); not a tappable product (Product Card) | `.vs-card`, `--compact`, `--warning`/`--success`/…, `__icon`/`__title`/`__body`/`__arrow` | Type tokens, icons | `components-card.md` → Cards & Lists |
| **Product Card** | Image-led tappable product (Transparent · Overlay · **Scrim**) × 3 ratios | Event/performer product in grids & carousels; **Scrim** = favorite tiles (name over image) / NOT a marketing promo | `.vs-pcard`, `--overlay`/`--scrim`, `__media`/`__caption`/`__fav`/`__tags`/`__name`/`__meta`/`__venue` | Tags, favorite (Icon Button pattern) | `components-product-card.md` → Cards & Lists |
| **Marketing Cards** | Image-led promo, 8 variants (5:4/4:5 × center/left × scrim on/off) | Campaign/promo cells / NOT product listings | `.vs-mcard`, `__body`/`__overline`/`__headline`/`__sub`/`__scrim`/`__btn`, `.vs-pcard__ph` (photo) | Buttons (Outline-on-image), `--vs-dark-50` scrim | `components-marketing-cards.md` → Cards & Lists |
| **List Items** | Row list — 8 variants (Small, Popular Performer, Production, Ticket Listing…) | Vertical lists of results/links / NOT card grids | `.vs-li`, `__photo`/`--avatar`, `__trail`/`__chevron`/`__fav`/`__spotify` | Tags, Divider, photos, Cobalt arrows | `components-list-items.md` → Cards & Lists |
| **Divider** | 1px rule — horizontal + vertical | Separating list rows/sections / NOT spacing (use `--vs-space-*`) | `.vs-divider`, `--vertical` | — | `components-divider.md` → Cards & Lists |
| **Seat Listing** | Production-page ticket-listing card (zone rail + media + price + trust) | Seat/section listings on a Production page / NOT generic lists | `.vs-seat-listing`, `__zone`/`__media`/`__viewed`, `--highlight`/`--focused`, `.vs-si-badge--instant`/`--seller` | Deal Score (`.vs-tag-deal`), `--vs-map-*` zone rail | `components-seat-listing.md` → Screens |
| **Checkout Card** | Checkout summary/nav row — overline + content + chevron (tap-to-edit) | Payment/Delivery/Insurance/Savings/event-header rows on Checkout / NOT a notice container (Card) | `.vs-checkout-card`, `--header`/`--payment`, `__overline`/`__leading`/`__content`/`__chevron`/`__alert`/`__cvv` | `iconCardVisa`, `iconEyeOff`, `iconWarningCircle`, Checkbox (alert state), chevron | `components-checkout-card.md` → Screens |
| **Order Card** | Order-summary card for the My Tickets list — tag header + thumbnail + event meta; whole-card tap to order detail | Orders on the Ticket Tab / NOT a notice (Card) or a tap-to-edit summary (Checkout Card) | `.vs-order-card`, `__header`/`__status`/`__body`/`__media`/`__content`/`__title`/`__when`/`__date`/`__time`/`__venue` | Tags (Inverse meta ×2 + Success/Warning status), thumbnail, `--vs-color-tag-indigo-label` date | `components-order-card.md` → Cards & Lists |
| **Rewards Stat** | Compact recessed tile — overline label + bold value (+ optional inline sub) | Rewards-summary tiles (Profile "Your Rewards": Current Level, Credit Earned) / NOT a notice (Card) or tap-to-edit (Checkout Card) | `.vs-rewards-stat`, `__overline`/`__value-row`/`__value`/`__sub` | type + color tokens; `--vs-color-surface-container` fill | `components-rewards-stat.md` → Cards & Lists |
| **Performer Card** | Trending-rail hero card: performer image + scrim favorite + name / indigo date / venue / indigo price tag | Shop Trending rail (snap-center, 288w) / NOT a grid product tile (Product Card) or a photo promo (Marketing Card) | `.vs-perf-card`, `__media`/`__caption`/`__name`/`__date`/`__more`/`__venue`/`__tags` | composes Product-Card favorite (`.vs-pcard__fav` + `--scrim`, 32px canonical), `.vs-tag--indigo` price, Rail `--snap --snap-center`, Cloudinary face-crop contract | `components-performer-card.md` → Cards & Lists |
| **Promo Card** | Image-free feature/campaign promo for the Shop "Up Next For You" rail — `--prompt` (personalization, indigo progress ring, Cobalt text-link) + `--guarantee` (LPG campaign, teal-gradient brand accent, trailing arrow) | Homepage feature/action callouts / NOT an event product (Product Card) or a photo promo (Marketing Card) | `.vs-promo-card`, `--prompt`/`--guarantee`, `__icon`/`__body`/`__title`/`__text`/`__cta`/`__arrow`/`__watermark` | `.vs-btn`-free CTAs, `iconBadgeDollar`, teal accent + indigo trust tokens | `components-promo-card.md` → Cards & Lists |
| **Recently Viewed** | Coordinated two-rail widget on a recessed panel — performer rail (‹ › + drag) + linked production-listing rail (drag); focusing a performer swaps its listings | Shop "Recently Viewed" section / NOT a single card (Order/Seat Listing) | `.vs-recently-viewed`, `.vs-recent-perf`(`--focused`, `__media`/`__content`/`__title`/`__when`/`__date`/`__time`/`__venue`), `.vs-recent-listing`(`__main`/`__type`/`__count`/`__viewed`/`__trailing`/`__fees`/`__price`/`__unit`) | **Rail**, List-Section `--lg` header + `__nav`, **Deal Score** (`.vs-tag-deal`) | `components-recent-card.md` → Cards & Lists |
| **Rail** | Content-agnostic press-and-drag horizontal scroll rail (orphan peek on single-row rails; mandatory-snap and full-width-page variants) | Any horizontal section of cards/rows/chips (Shop rails) / NOT a fixed 2-up grid (Product-Card grids) | `.vs-rail`, `--snap`/`--page`/`--locked`/`--snap-center`, `__stack` (column of stacked rows); custom props `--rail-item-w`/`--rail-item-h`/`--rail-gap` | holds Performer/Product/Marketing/Promo/Recent cards, List Items (+ Divider in stacks), Chips as-is | `components-rail.md` → Cards & Lists |

### Navigation — `≡ Navigation`

| Component | Purpose | Use when / NOT | Primary classes | Composes | Spec → tab |
|---|---|---|---|---|---|
| **App Bar** | Single-row 48px top chrome (left/middle/right slots) | Screen title/nav chrome / NOT bottom destination nav | `.vs-app-bar`, `__icon-btn`/`__title`/`__title-block`/`__rewards`/`__chip-btn`/`__spacer`, `--elevated` | Icon Button, icons | `components-app-bar.md` → Navigation |
| **Bottom Tab Bar** | App-level destination nav, 3–5 tabs + sliding pill | Top-level app destinations / NOT in-page section swap (Tabs) | `.vs-tabbar`, `__tab`/`__icon`/`__label`/`__pill`/`__badge` | nav-tier icons (line glyph), badge | `components-bottom-tab-bar.md` → Navigation |
| **Tabs (in-page)** | In-screen section switcher, sliding 2px indicator | Parallel panels within a screen / NOT destinations (Tab Bar) or filtering (Chips) | `.vs-tabs`/`--equal`/`--scrollable`, `.vs-tab-item`/`__label`, `.vs-tabs__indicator` | shares slide mechanism w/ Tab Bar; adopted by Bottom Sheet header | `components-tabs.md` → Navigation |
| **Search Bar** | Primary discovery field — pill, focus cues, clear ✕ | Search-by-name entry, one per screen / NOT narrowing a shown list | `.vs-search`, `__icon`/`__input`/`__clear`, `--filled`/`--focused` | `iconSearch`, `iconCloseCircle` | `components-search-bar.md` → Navigation |

### Feedback — `📣 Feedback`

| Component | Purpose | Use when / NOT | Primary classes | Composes | Spec → tab |
|---|---|---|---|---|---|
| **Banner (Urgency)** | Center numeric social-proof strip (price drop / purchases / viewers) | Listing/detail with a true count ≥2 / NOT checkout/account or count <2 | `.vs-banner-urgency`, `--price-drop`/`--recently-purchased`/`--live`, `__icon`/`__count`/`__msg` | icons | `components-banner.md` → Feedback |
| **Snackbar** | Transient bottom confirmation on inverse surface | Brief action feedback (undo/saved) / NOT persistent state or blocking | `.vs-snackbar`, `--success`/`--error`/`--info`/`--favorite`/`--stacked`/`--visible`, `__icon`/`__msg`/`__action`/`__dismiss` | Button (text), status glyphs | `components-snackbar.md` → Feedback |
| **Feedback Block** | Flat screen-level status / empty-state | Empty/error/success filling a view / NOT beside content (Banner) or transient (Snackbar) | `.vs-fblock`, `--error`/`--success`/`--info`/`--warning`/`--default`, `__group`/`__icon`/`__title`/`__body`/`__cta` | Buttons, status glyphs, Dialog (if blocking) | `components-feedback-block.md` → Feedback |
| **Progress Bar** | Rewards tier progress — **each tier has its own bar to the NEXT tier**; fill = current tier color; **per-tier stamp count** (varies, not fixed 6) | Account-tier progress / NOT step flows (Stepper) or generic system progress | `.vs-progress`, `--tier-*`, `__fill`/`__stamps`/`__stamp` | — | `components-progress-bar.md` → Feedback |
| **Loading** | Indeterminate loaders — Cobalt arc spinner + branded triangles | Unknown-duration waits / NOT progressive content (Skeleton) | `.vs-spinner`/`--sm`/`--on-primary`, `.vs-triloader`/`__tri--1..4` | Button (in-button), brandmark colors | `components-loading.md` → Feedback |

### Overlays — `⛶ Overlays`

| Component | Purpose | Use when / NOT | Primary classes | Composes | Spec → tab |
|---|---|---|---|---|---|
| **Dialog** | Centered blocking modal on a backdrop | Must decide/acknowledge before continuing / NOT transient | `.vs-dialog`, `--open`/`--closing`, `__media`/`__header`/`__title`/`__body`/`__actions` | **Backdrop**, Buttons | `components-dialog.md` → Overlays |
| **Bottom Sheet** | Bottom-anchored modal surface; progressive content | Filters/options/brief detail / NOT a hard decision (Dialog) | `.vs-sheet`, `--partial`/`--full`/`--open`, `__handle`/`__header`/`__body`/`__footer` | **Backdrop**, **Icon Button**, **Tabs** (`--equal`), Buttons | `components-sheet.md` → Overlays |
| **Backdrop / Scrim** | Dimming underlay; outside-tap dismiss | Under Dialog/Sheet/Drawer / NOT tooltips, menus, toasts | `.vs-backdrop`, `--visible`/`--closing` | primitive — consumed by Dialog/Sheet | `components-backdrop.md` → Overlays |
| **Tooltip** | Non-blocking brief label (message bubble or map price) | Hint/definition/seat price on hover/focus / NOT blocking content | `.vs-tooltip`, `--map`/`--arrow-*`/`--visible`, `__caret` | `--vs-color-tooltip-surface`; no backdrop | `components-tooltip.md` → Overlays |

### Screens — Production Page (composed sub-components) — `▣ Screens`

| Component | Purpose | Use when / NOT | Primary classes | Composes | Spec → tab |
|---|---|---|---|---|---|
| **Section Header** | Section title row + Clear action + bottom divider | Title a clearable group of listings / NOT a page title (App Bar) | `.vs-section-header`, `__title`, `__clear` | tokens only | `components-section-header.md` → Screens |
| **Section Filters** | Single-select zone chips with map-color dots | Switch the visible seating zone / NOT feature filtering (Filters Row) | `.vs-section-filters`, `.vs-chip` (reused), `.vs-dot` | Chip, `--vs-map-*` (dot) | `components-section-filters.md` → Screens |
| **Filters Row** | Scrollable filter chips + toggle + Clear All — toggle = Cobalt (confirmed Vince July 7 2026; deliberate divergence from web's Neutral) | Surface/edit the active filter set inline / NOT zone switching | `.vs-filter-row`, `__toggle`, `__clear`, `.vs-chip` (reused) | Chip, Divider, icons; toggle opens Filters Panel | `components-filter-row.md` → Screens |
| **Filters Panel** | Sheet-hosted full filter set (ticket count · price · additional) | The "all filters" editor opened from the Filters Row | `.vs-filters-panel`, `__group`/`__heading`/`__tickets`/`__row` | Chip, Price lockup, Checkbox, Sheet, trust glyphs | `components-filters-panel.md` → Screens |
| **Production Page (screen)** | Full assembled screen blueprint — scaffold + region stack | Building/extending the whole event ticket-shopping screen | `.vs-screen`, `.vs-statusbar`, `.vs-screen__map`/`__sheet-titlerow`/`__sort`/`__listings` | App Bar, Filters Row, Section Filters, Seat Map, Sheet, Banner, Seat Listing | `screen-production-page.md` → Screens |
| **Checkout 2.0 (screen)** | Full assembled order-review screen — scaffold + region stack | Building/extending the checkout flow | `.vs-checkout`, `.vs-statusbar`, `.vs-checkout__scroll`/`__hero`/`__zoom`/`__dots` | App Bar (centered "CHECKOUT" + close), Checkout Card ×5, Checkout Bar, status bar; canvas = `--vs-color-surface-variant` | `screen-checkout.md` → Screens |
| **Ticket Tab (screen)** | Full assembled My Tickets screen — scaffold + region stack | Building/extending the orders list | `.vs-ticket-tab`, `.vs-statusbar`, `.vs-ticket-tab__list`/`__loader` | App Bar (centered "MY TICKETS"), Tabs (Upcoming/Past/Gift Cards), Order Card list, branded loader, Bottom Tab Bar; canvas = `--vs-color-background` | `screen-ticket-tab.md` → Screens |
| **Profile (screen)** | Full assembled My Account screen — scaffold + region stack | Building/extending the profile/rewards/settings screen | `.vs-profile`, `.vs-statusbar`, `.vs-profile__scroll`/`__identity`/`__rewards`/`__settings`/`__spotify` | App Bar (Location, tier-colored rewards pill), Rewards Stat ×2, Progress Bar (tier), Product Card (scrim favorites), List Items, Outline Button, Bottom Tab Bar (Profile); canvas = `--vs-color-surface` | `screen-profile.md` → Screens |
| **Shop (screen · homepage)** | Full assembled homepage — long scroll of titled section rails/grids (FIRST screen on the Screens tab) | Building/extending the Shop tab (app homepage) | `.vs-screen--shop`, `.vs-shop__scroll`/`__search-row`/`__map`/`__grid`/`__section` | App Bar (Location: **magenta** rewards + indigo location + indigo **bell**, no currency), Search + Map (**Icon Button** `--contained`, Medium 40/24), **Performer Card** (Trending), **Rail** (`--snap`/`--page`/`__stack`), **Promo Card**, **Recently Viewed** (wired), Product Cards, List Items (+`__rank`), List-Section `--lg` header, Deal Score, Bottom Tab Bar (Shop); canvas = `--vs-color-surface` | `screen-shop.md` → Screens |

> The **assembled Production Page** is specced in `screen-production-page.md` and rendered in the contact sheet → Screens → "Production Page — Full Screen". Stack (top→bottom): native status bar → App Bar → Filters Row → Section Filters → Seat Map → listings Sheet (sort header + live banner + ≥20 Seat Listings). Seat map = the source stadium SVG embedded as an illustrative asset (`shared/assets/images/seatmap-stadium.svg`) on a theme-independent `#F6F5FA` canvas; systematized map colors stay `--vs-map-*`. New primitive: **`.vs-dot`** (data-driven color swatch, defaults to `currentColor`).
>
> The **assembled Checkout 2.0** is specced in `screen-checkout.md` and rendered in the contact sheet → Screens → "Checkout 2.0 — Full Screen". Stack (top→bottom): native status bar → App Bar (centered "CHECKOUT" + close) → hero event image (Zoom pill + carousel dots) → Checkout Cards (event header · Payment · Delivery · Insurance · Savings) scrolling on the **`--vs-color-surface-variant`** canvas → sticky **Checkout Bar** (order summary + Place Order). New component: **Checkout Card**; the Checkout Bar lives in `components-buttons.md` (Sticky Button order-summary variant). Token note: `--vs-color-surface-variant` dark was re-themed `#211A58`→`#04092C` (June 25 2026) as the page canvas — see `color-tokens.md`.
>
> The **assembled Ticket Tab** is specced in `screen-ticket-tab.md` and rendered in the contact sheet → Screens → "Ticket Tab — Full Screen". Stack (top→bottom): native status bar → App Bar (centered "MY TICKETS") → in-page Tabs (Upcoming · Past · Gift Cards) → a scrolling list on the **`--vs-color-background`** canvas holding the branded loader (loading/refresh state) + **Order Cards** → **Bottom Tab Bar** (Shop · My Tickets · Play · Profile). New component: **Order Card** (in Cards & Lists). Token note: `--vs-color-background` was set to `#EFEFF6` / `#101435` (July 1 2026) as the neutral app canvas — distinct from `surface-variant` (Checkout, `#04092C` dark); base ramp `--vs-gray-600`/`-700` re-slotted to `#101435`/`#04092C`. The branded loader ships as Lottie (`shared/assets/lottie/loading-maps-{light,dark}.json`) for the RN app + the CSS `.vs-triloader` for the sheet — see `components-loading.md`.
>
> The **assembled Shop homepage** is specced in `screen-shop.md` and rendered in the contact sheet → Screens → "Shop — Full Screen" (**first** screen on the tab). Stack (top→bottom): status bar → App Bar (Location: **magenta** rewards pill + **indigo** location chip + **indigo notification bell**, no currency chip) → Search row (`.vs-search` + **Map** = Icon Button `--contained` Medium 40/24, Cobalt label) → category-chip **rail** → titled sections on the **`--vs-color-surface`** canvas: Trending (**Performer Card** snap-center rail) · Up Next (**Promo Card** full-width `--page` rail) · **Recently Viewed** (coordinated two-rail widget, wired ‹ ›/drag ↔ listings) · Favorites + Events Under $100 (`--page` rails of `__stack` columns × 3 Image-Event rows) · Top 25 (`__stack` columns × 2 ranked rows) · Just Added/Popular/Sports (2-up Product-Card **grids**) · Trending Concerts (List-Item rail) → **Bottom Tab Bar** (Shop selected). New: **Performer Card**, **Rail** (+`--snap`/`--page`/`__stack`), **Promo Card**, **Recently Viewed**, List-Items `__rank`/`--lg` header, icons `iconBell`/`iconMap` (real source glyphs)/`iconBadgeDollar`. Deal scores appear only in Recently Viewed (canonical); See All is source-faithful. Continue Shopping was removed July 3 2026 (superseded by Recently Viewed).

---

## 3. Composition / reuse map

Find the right primitive for a placement by following what already composes it:

- **Backdrop** ← Dialog, Bottom Sheet (modal-class overlays dim through it).
- **Icon Button** ← App Bar, Dialog, Sheet, Card, on-image/map controls. Pins the `vs-icon-btn vs-icon-btn--text` contract.
- **Tabs** ← Bottom Sheet sort header (variant). Shares its sliding-indicator mechanism with **Bottom Tab Bar**.
- **Buttons** ← Dialog/Sheet footers, Feedback Block CTA, sticky actions. **Spinner** ← Button loading state.
- **Tags / Deal Score** ← Product Card, List Items, Seat Listing.
- **Status glyphs** (`iconCheckCircle`/`iconWarningCircle`/`iconErrorCircle`/`iconInfoCircle`) ← Snackbar, Feedback Block, Inputs validation, Banner.
- **Type + Color tokens** ← every component (never hardcode).
- **`--vs-map-*`** ← Seat Listing zone rail + seating map only.

If what you need isn't here, **stop and surface it with options + pros/cons** — don't invent a local alternative.

---

## 4. Conventions

- **Naming:** BEM `.vs-{component}__{part}--{modifier}`. Reused primitives use the agreed class (`.vs-btn`, `.vs-icon-btn`, `.vs-tag-deal`, `.vs-tabs`), never a reinvented one.
- **Tokenized to base:** no raw hex / no raw px in component CSS except commented component-locked geometry (e.g. a fixed control height). Everything resolves semantic → base.
- **Dynamic theme:** render once; light/dark via `[data-theme]`. Dark rules live in `[data-theme="dark"]` blocks — never duplicate markup for dark.
- **Contact-sheet inline mirror:** new tokens added to `tokens/*` must also be mirrored into the contact sheet's inline `:root` (+ its `[data-theme="dark"]`), or demos render with undefined vars. `sync-bundles.sh` does NOT do this. (repo-only)
- **Copy-paste:** each spec ships a Markup block + a token-bound Reference CSS block; together with the tokens they render standalone and match the contact-sheet demo.

---

## 5. Dynamic-content behavior (per type)

- **Text (titles/meta/labels):** truncate with ellipsis, don't shrink type; multi-line bodies clamp. Mixed-case vs all-caps is role-bound.
- **Counts / data:** Banner `[x]`, badges, progress % are page-data — never hardcode a fabricated value; Banner hides when count < 2.
- **Lists / rails:** scroll on overflow; Tabs reflow to `--scrollable`; sheet body scrolls while handle/header/footer pin.
- **Transient:** Snackbar auto-dismisses (timing matrix in its spec); Tooltip on hover/focus, no backdrop.
- **Empty / loading:** Feedback Block for empty/error states; Spinner/triangles for unknown-duration waits; Skeleton (web) for progressive content.
- **Theme flip:** every surface/ink swaps via the global toggle; semi-transparent inks (`--vs-white-75`/`--vs-dark-75`) invert by design.

---

*Keep this index current when a component or token lands.*
