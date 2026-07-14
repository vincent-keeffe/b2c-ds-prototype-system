# VS Web Design System — Master Index

**Read this first** (after `00-START-HERE.md`). It maps every web component so you can find the right element, know when to use it, and copy it out correctly. Platform: **WEB** — desktop/responsive site. The app equivalent is `app/00-INDEX.md` (app package).

---

## 0. How this system is laid out

- **Layers:** `tokens/` (universal design tokens) → `shared/` (cross-platform logic: deal-score, icons, logos, brand, performer-images) → `web/` (platform styling ONLY — specs point back to shared logic, never restate it).
- **Contact sheet:** `vs-web-contact-sheet.html` renders every component live and carries an inline `:root` mirror of the tokens it uses (kept in sync with `tokens/` manually).
- **To use a component:** copy the spec's §9 Reference markup + Reference CSS; fill only its §7 Dynamic data slots; obey its §11 Anti-drift contract. Tokens resolve semantic → base ramp; raw values live only in base definitions + commented component-locked geometry.
- **Theme:** **web is LIGHT-ONLY** (Vince, July 7 2026) — do not add dark-mode logic to web components; the dark-theme values in `tokens/` serve the APP. Web interactions include hover; press-scale ≤4%.

## 1. Foundations — token quick reference

Same universal tokens as the whole system — authoritative tables in `tokens/*`:

| Layer | Namespace | File |
|---|---|---|
| Type (√φ scale, 13 roles, GT Walsheim only) | `--t-{role}-*` | `tokens/vs-type-tokens.css` (source of truth) · `tokens/typography.md` |
| Color (ramps + semantic roles + tag families) | `--vs-color-*` / `--vs-{hue}-{step}` | `tokens/color-tokens.md` |
| Shape (ONE size scale, no component aliases) | `--vs-radius-{none·2xs·xs·sm·md·lg·xl·full}` | `tokens/shape-tokens.md` |
| Spacing (8px grid) | `--vs-space-*` (+ `--vs-bp-*` breakpoints) | `tokens/spacing-tokens.md` |
| Elevation + stacking | `--vs-elev-*` · `--vs-z-*` | `tokens/elevation-tokens.md` |
| Motion | `--vs-duration-*` · `--vs-ease-*` · `--vs-transition-*` | `tokens/motion-tokens.md` |
| Interaction state | `--vs-state-*` · `--vs-focus-ring-*` | `tokens/state-tokens.md` |
| Map colors — seating maps ONLY | `--vs-map-*` | `tokens/map-colors.md` |

**Shared logic (never restate):** Deal Score score→tier → `shared/deal-score.md` (web styling: `components-badges.md` Family 2). Performer imagery → `shared/performer-images.md`. Icon rules → `shared/icons.md`. **Marketing highlight frame** (parameterized gradient/solid stroke recipe — marketing-first: landing pages, email, campaign surfaces) → `shared/marketing-frame.md` (demo: Marketing & Trust tab; concentric-corner rule: `tokens/shape-tokens.md`). **Orphan/widow line endings** — role→`text-wrap` mapping + surface split → `tokens/typography.md` §2.13 (marketing hard rule: `shared/brand-guidelines.md` §7).

## 1.5 Choosing the right component (decision guide)

**Pick by the job, not the look.**

| If the job is… | Use | Not |
|---|---|---|
| Commit an action (submit, navigate forward) | **Button** (`.vs-btn`) — one primary per view; Title Case | a Chip or Badge |
| Narrow/filter/select within a shown set | **Chip** (`.vs-chip`, `chips-and-filter-row.md`) | a Button or Badge |
| Static, non-interactive label (status, category, deal score) | **Badge** (`.vsbadge`, 5 families) | a Chip (Badges don't select) |
| Enter free text / a value | **Input** (`inputs.md` Parts A–B) | a Chip |
| Binary/choice controls (check, radio, switch, slider, toggles) | **Inputs** Parts C–E | bespoke controls |
| A row of active filters + actions | **Filter Row** (`chips-and-filter-row.md` Part B) | loose chips |
| An image-led tappable product (grid/carousel) | **Card** (`components-cards.md` — Performer · Production, Sm/Lg) | a List Item |
| A row in a vertical result list | **List Item** (`components-list-items.md`, 4 variants) | a card grid |
| Horizontal set of cards | **Carousel** (`components-carousel.md`, 4 variants) | a hand-rolled scroller |
| Site chrome: header/nav/search/breadcrumb | **Navigation** (`components-navigation.md`) | bespoke bars |
| Site footer | **Footer** (`components-footer.md`, 3 layouts) | — |
| Blocking decision | **Dialog** (`components-overlays.md`) | Toast/Banner |
| Bottom options surface / menu / hint | **Sheet · Dropdown Menu · Tooltip** (`components-overlays.md`) | Dialog |
| Inline notice · page banner · field error · toast · skeleton · spinner · urgency | **Messaging** (`messaging.md` Parts A–C) | bespoke alerts |
| Multi-step flow position · page numbers | **Stepper · Pagination** (`progress-indicators.md`) | Tabs |
| Search suggestion/result row | **Search List Item** (`components-search-list-item.md`) | generic List Item |
| Decorative gradient/solid stroke around a marketing module (landing page, email, campaign) | **Marketing Frame** (`shared/marketing-frame.md` — parameterized recipe) | a bespoke gradient border, or any gradient fill/overlay |

If none fit, **stop and raise it with options + a recommendation** — never invent a local alternative.

## 2. Component catalog (13 spec files)

| Spec | Covers | Primary classes |
|---|---|---|
| `components-badges.md` | 5 badge families incl. **Deal Score** (logic → `shared/deal-score.md`) | `.vsbadge`, `--contained-*`/`--outline-*` |
| `components-buttons.md` | Primary (Contained) · Secondary (outline, 1px inside stroke) · Tertiary (text) · Icon · FAB — labels 14px minor Regular, Title Case | `.vs-btn`, `--primary`/`--secondary`/`--tertiary`, `.vs-fab` |
| `components-cards.md` | Performer + Production cards, Small + Large; image-fail empty state (`iconImageFallback`) | `.vs-card` (spec + sheet aligned July 7 2026) |
| `components-carousel.md` | Production · Performer · Compact · Hero (+ Hero CTA); endless loop | `.vs-carousel`, `__viewport`/`__track` |
| `components-footer.md` | Desktop wide · tablet 2-col · mobile stack; wordmark + brandmark accent | `.vs-footer` |
| `components-list-items.md` | Small · Popular Performer · Production · Ticket Listing (deal score + zone rail) | `.vsli*`, `--vsli-tl-zone` (custom property, not a class) |
| `components-navigation.md` | Top App Bar (two-row) · Tabs · Search Bar · Breadcrumb (+ Badge pointer) | `.vs-app-bar`, `.vs-tabs`, `.vs-search*`, `.vs-breadcrumb` |
| `components-overlays.md` | Dialog · Sheet · Backdrop · Tooltip · Dropdown Menu | `.vs-dialog`, `.vs-sheet`, `.vs-backdrop`, `.vs-tooltip`, `.vs-menu` |
| `components-search-list-item.md` | Search suggestion/result rows | `.vs-sli` |
| `chips-and-filter-row.md` | Part A Chips (pill/rect × 3 variants × 6 states) · Part B Filter Row | `.vs-chip`, `.vs-filter-row` |
| `inputs.md` | Parts A–E: Text Field · Text Area · Checkbox · Radio · Switch · Slider · Toggle Button · Segmented Toggle | `.vs-field`, `.vs-checkbox`… |
| `messaging.md` | Parts A–C: Inline Alert · Page Banner · Field Error · Spinner · Toast · Skeleton · Progress · Urgency | `.vs-alert`, `.vs-toast`, `.vs-skeleton`… |
| `progress-indicators.md` | Stepper · Pagination (shared FLIP sliding-pill recipe; window-of-7 truncation) | `.vs-stepper`, `.vs-pagination` |

## 3. Composition / reuse map

- **Badges** ← Cards, List Items (Ticket Listing deal score), search rows. **Chips** ← Filter Row. **Buttons** ← Dialog/Sheet footers, cards, hero CTA. **Spinner** ← Button loading.
- **Search Bar** (navigation) ← Search List Item rows compose beneath it.
- **`--vs-map-*`** ← Ticket Listing zone rail only. **Status glyphs** (`shared/icons.md` all-circle family) ← messaging, inputs validation.
- Breadcrumb ancestors use hover-reveal underline; body-copy links keep persistent underlines.

## 4. Conventions

BEM `.vs-{component}__{part}--{modifier}` · tokenized to base (no raw values outside commented component-locks) · web is light-only (no dark logic) · spec + contact-sheet demo in lockstep · new tokens mirrored into the sheet's inline `:root` · every spec carries §7 Dynamic data slots, §8 Copy & voice, §11 Anti-drift contract — obey them.
