# Screen — Ticket Tab (My Tickets) (App)

**Platform:** APP · **Status:** SOLIDIFIED — v1.0 (July 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → **Screens** → "Ticket Tab — Full Screen"
**Build order:** third app screen (Production Page ✓ → Checkout 2.0 ✓ → **Ticket Tab** → Profile). Measured 1:1 at 375×812.

> Screens are COMPOSITIONS — they assemble existing components and fill their dynamic slots. A screen spec introduces new primitives only when explicitly flagged as screen-local.
>
> The **My Tickets** destination: a list of the user's orders under Upcoming / Past / Gift Cards tabs. Assembled almost entirely from reused components — status bar, App Bar, Tabs, Bottom Tab Bar, branded loader — plus the one new **Order Card** (`components-order-card.md`). No new values; every color/space/type resolves to a token.

---

## 1. Composition manifest

| Region (top → bottom) | Component | Spec | Variant / modifiers | Slots filled |
|---|---|---|---|---|
| Status bar (44) | `.vs-statusbar` | `screen-production-page.md` (screen-chrome primitive) | as-is · decorative (`aria-hidden`) · surface bg · full-width | Static OS chrome: "9:41" + signal/wifi/battery glyphs |
| App Bar (48) | `.vs-app-bar` | `components-app-bar.md` | **Title-only** — Middle = Title, Left/Right = None; screen-scoped centered title (§2). Full-width + flat (base default). Surface bg. | Title = "My Tickets" → renders **MY TICKETS** via the title's caps treatment (`--t-detail` size + bold + caps set) |
| Tabs (48) | `.vs-tabs` / `.vs-tab-item` / `.vs-tabs__indicator` | `components-tabs.md` | Hug-width default. **Functional — switches panels** (each tab `aria-controls` a `role="tabpanel"`; the shared Tabs init toggles `hidden`). Cobalt active ink + 2px indicator; `--vs-color-outline` 1px baseline. On surface. | Labels: **Upcoming** (active) · Past · Gift Cards |
| List canvas (flex) | `.vs-ticket-tab__list` | screen-local (§2) | Scroll area · **`--vs-color-background`** canvas · 16px padding | Holds `__ptr` + the three tab panels |
| Pull-to-refresh (0 → ~52) | `.vs-triloader--pill` | `components-loading.md` **Part B** (branded loader; Lottie `loading-maps-{light,dark}` is the motion source of truth, CSS `.vs-triloader` on HTML surfaces) | Pill variant, apex-down triangles, inside the collapsible screen-local `.vs-ticket-tab__ptr` (§2). **Not an always-on loader.** | `aria-label="Refreshing your tickets"` |
| Order Cards (hug) | `.vs-order-card` | `components-order-card.md` | Upcoming = with status tag · Past = status tag omitted (its §4 map). Wrapped in screen-local `.vs-ticket-tab__cards`, 12px gaps. | Order data per its §7: count/order#/status/title/date/time/venue + **performer thumbnails** (event hero, square-cropped — `shared/performer-images.md`) |
| Bottom Tab Bar (85) | `.vs-tabbar` | `components-bottom-tab-bar.md` | as-is · **My Tickets selected** · surface bg | Shop · **My Tickets** · Play · Profile |

### Anatomy (top → bottom, 375×812)

```
┌───────────────────────────────────────────────┐  ← .vs-ticket-tab (375×812)
│ 9:41                        ▂▄▆ ▤ ▭            │  status bar (44) · surface
│                MY TICKETS                      │  App Bar (48) · centered title · surface
│ Upcoming   Past   Gift Cards                   │  Tabs (48) · Cobalt active · surface
│ ▔▔▔▔▔▔▔▔▔                                       │  1px outline baseline
│───────────────────────────────────────────────│  ← canvas = --vs-color-background (#EFEFF6 / #101435)
│                  ◤◤◤◤ (loader)                  │  branded triangles loader — loading / refresh
│  ┌───────────────────────────────────────────┐ │
│  │ [3 Tickets][Order #…]        [Delivered]  │ │  Order Card ×N (12px gaps)
│  │ [img] Usher · Fri Jul 18 • 8:00 PM …      │ │
│  └───────────────────────────────────────────┘ │
│  … more Order Cards (scroll) …                 │
│───────────────────────────────────────────────│
│  🛍     🎟        🎮       👤                    │  Bottom Tab Bar (85) · surface
│ Shop  My Tickets  Play   Profile               │  (My Tickets selected)
└───────────────────────────────────────────────┘
```

**No new tokens.** Canvas = `--vs-color-background` (`#EFEFF6` light / `#101435` dark) — the **neutral app canvas, separate from `surface-variant`**. The token's value history (July 1 2026 update; gray-ramp re-slot) lives in `tokens/color-tokens.md` — consult it there, never restate it.

## 2. Screen-local elements

Everything below is layout scaffolding only — no component styling is minted here.

| Element | Class | Role |
|---|---|---|
| Screen frame | `.vs-ticket-tab` | 375×812 flex column; chrome bg = `--vs-color-surface`; `--vs-radius-lg` + `overflow: hidden` |
| Scroll container | `.vs-ticket-tab__list` | `flex: 1 1 auto; min-height: 0; overflow-y: auto`; 16px gutters (`--vs-space-lg`); canvas = `--vs-color-background` |
| Pull-to-refresh zone | `.vs-ticket-tab__ptr` | **Collapsed by default (`height: 0`)**; expands on drag-from-top to reveal the branded loader (§3) |
| Card stack / tab panel | `.vs-ticket-tab__cards` | Column flex, `--vs-space-md` (12) gaps; each instance is a `role="tabpanel"`; inactive panels carry `hidden` |
| Gift Cards empty state | `.vs-ticket-tab__empty` | Minimal centered placeholder (`--t-body`, `--vs-color-on-surface-3`, min-height 200px). *Could be promoted to a Feedback Block (`components-feedback-block.md`) — flagged in Open questions.* |
| Centered title override | `.vs-ticket-tab .vs-app-bar__title { text-align: center; }` | The screen's **only** component override — scoped, layout-only (no left/right slots to balance) |

## 3. Layout & chrome rules

- **Chrome vs canvas.** Status bar + App Bar + Tabs sit on **`--vs-color-surface`** (white / `#101435` dark) — the default page header, not overridden. The list below the tabs is **`--vs-color-background`** (`#EFEFF6` light / `#101435` dark). In light the two read as distinct bands (white chrome, tinted list); in dark they share `#101435` and read continuous — source-faithful in both.
- **Full-width header.** The App Bar is composed **as-is** (full-width, flat, surface bg) — no per-screen width/shape/shadow override; that is the base default (page headers are always full-width — the base owns it, screens never re-patch it).
- **Scroll.** Fixed chrome (`flex: none` on status bar / App Bar / Tabs / Tab Bar); only `.vs-ticket-tab__list` scrolls (`min-height: 0` so the flex column can shrink it).
- **Pull-to-refresh (interactive, not always-on).** The branded loader lives in `.vs-ticket-tab__ptr`, collapsed to `height: 0` at rest. A pointer drag downward from the top of the scroll container (only when `scrollTop === 0`) expands the zone (tracking the pull); releasing past a ~44px threshold triggers the "refreshing" state (loader shown ~1.6s at ~52px open height) then collapses. In production this maps to the RN `RefreshControl` / a Lottie play-once (`components-loading.md` Part B); the contact-sheet JS simulates it with pointer events.
- **Indicators via shared init JS.** The Tabs' sliding indicator and the Bottom Tab Bar's selected pill are positioned by the contact sheet's existing init JS (they read `aria-selected`), so the screen sets `aria-selected="true"` on Upcoming + My Tickets and the indicators land correctly.
- **Z-order.** None needed — every region is in normal flow (the loader expands in-flow; nothing overlays).
- **Theming.** Renders once; light/dark resolve via `[data-theme]`. Light: white chrome, `#EFEFF6` list canvas, white cards. Dark: `#101435` chrome + list canvas (continuous), `#242947` cards lifting off it. Dark contrast is judged against the raised card surface (`#242947`), not the canvas.

## 4. Data contract

Consult, never invent:

- **Tabs → panels:** **Upcoming** = orders **with** a status tag (Delivered/Processing/Action Required). **Past** = the *same* Order Card **without** the status tag (completed events — only the two Inverse meta pills). **Gift Cards** = empty state (`.vs-ticket-tab__empty`; a plain placeholder for now — could be a Feedback Block). Exactly one tab active; each panel is `role="tabpanel"` toggled by the tab's `aria-controls`.
- **Order status** (per card) is page data → drives the status Tag family (Delivered/Processing → Success, Action Required → Warning; see `components-order-card.md` §4). Never hand-pick a color.
- **Ticket count / order number / event name / date / venue** are page data — formats and overflow rules per `components-order-card.md` §7–§8. The Ticket Tab has **no Deal Score**.
- **Thumbnails** are real performer/event images (event hero, square-cropped 78×78) resolved through `shared/performer-images.md` — catalog-first, never hand-picked URLs. Vary the set on a card-dense list.
- **Loader** appears during load / pull-to-refresh; it is not a persistent element of the resting screen.
- **Copy:** tab labels are the fixed vocabulary Upcoming · Past · Gift Cards; the App Bar title is the section name ("My Tickets", caps rendered by the type treatment); the shipped empty-state line is "You don't have any gift cards yet." — plain, In-the-Know, no urgency. All card copy is factual order data (Order Card §8).

## 5. Reference markup

Assembly-order skeleton — component blocks referenced, not restated (full internals live in each component's own spec):

```html
<div class="vs-ticket-tab">

  <div class="vs-statusbar" aria-hidden="true">…</div>                <!-- screen-production-page.md — as-is -->

  <header class="vs-app-bar">                                        <!-- components-app-bar.md — Title-only -->
    <div class="vs-app-bar__title">My Tickets</div>                   <!-- caps via the title type treatment -->
  </header>

  <div class="vs-tabs" role="tablist" aria-label="My Tickets sections">   <!-- components-tabs.md -->
    <button class="vs-tab-item" role="tab" aria-selected="true"  aria-controls="tt-upcoming" id="tt-tab-upcoming"><span class="vs-tab-item__label" data-label="Upcoming">Upcoming</span></button>
    <button class="vs-tab-item" role="tab" aria-selected="false" aria-controls="tt-past"     id="tt-tab-past"><span class="vs-tab-item__label" data-label="Past">Past</span></button>
    <button class="vs-tab-item" role="tab" aria-selected="false" aria-controls="tt-gift"     id="tt-tab-gift"><span class="vs-tab-item__label" data-label="Gift Cards">Gift Cards</span></button>
    <span class="vs-tabs__indicator" aria-hidden="true"></span>
  </div>

  <div class="vs-ticket-tab__list">
    <!-- Pull-to-refresh zone (collapsed) — drag down from the top to reveal the branded loader. NOT always-on. -->
    <div class="vs-ticket-tab__ptr" aria-hidden="true">
      <div class="vs-triloader vs-triloader--pill" role="status" aria-label="Refreshing your tickets">…</div>   <!-- components-loading.md Part B -->
    </div>

    <div class="vs-ticket-tab__cards" role="tabpanel" id="tt-upcoming" aria-labelledby="tt-tab-upcoming">
      <a class="vs-order-card" href="#order-717938747">…</a>          <!-- components-order-card.md — WITH status tag -->
      <!-- … more Order Cards … -->
    </div>

    <div class="vs-ticket-tab__cards" role="tabpanel" id="tt-past" aria-labelledby="tt-tab-past" hidden>
      <a class="vs-order-card" href="#order-717930012">…</a>          <!-- same card, status tag OMITTED (Past) -->
    </div>

    <div class="vs-ticket-tab__cards vs-ticket-tab__empty" role="tabpanel" id="tt-gift" aria-labelledby="tt-tab-gift" hidden>
      <p>You don't have any gift cards yet.</p>
    </div>
  </div>

  <nav class="vs-tabbar" role="tablist" aria-label="Primary">…</nav>  <!-- components-bottom-tab-bar.md — My Tickets selected -->

</div>
```

### Scaffold CSS (the screen's only owned CSS)

```css
.vs-ticket-tab {
  width: 375px; margin: 0 auto; height: 812px;
  display: flex; flex-direction: column;
  background: var(--vs-color-surface);            /* chrome */
  border-radius: var(--vs-radius-lg); overflow: hidden;
}
.vs-ticket-tab > .vs-statusbar,
.vs-ticket-tab > .vs-app-bar,
.vs-ticket-tab > .vs-tabs,
.vs-ticket-tab > .vs-tabbar { flex: none; }        /* fixed chrome */
.vs-ticket-tab .vs-app-bar__title { text-align: center; }   /* centered MY TICKETS */
.vs-ticket-tab__list {                             /* scroll container */
  flex: 1 1 auto; min-height: 0; overflow-y: auto;
  padding: var(--vs-space-lg);                     /* 16 gutters */
  background: var(--vs-color-background);          /* neutral canvas */
}
.vs-ticket-tab__ptr {                              /* pull-to-refresh zone — collapsed by default */
  flex: none; height: 0; overflow: hidden;
  display: flex; align-items: center; justify-content: center;
  transition: height var(--vs-duration-base) var(--vs-ease-standard);
}
.vs-ticket-tab__cards { display: flex; flex-direction: column; gap: var(--vs-space-md); }   /* 12 — card gap */
.vs-ticket-tab__cards[hidden] { display: none; }
/* Gift Cards empty state (minimal; could be a Feedback Block) */
.vs-ticket-tab__empty {
  align-items: center; justify-content: center; min-height: 200px;
  color: var(--vs-color-on-surface-3);
  font-size: var(--t-body-size); line-height: var(--t-body-lh); text-align: center;
}
.vs-ticket-tab__empty p { margin: 0; }
```

> The contact-sheet demo additionally puts `max-width: 100%` and a `1px solid var(--vs-color-outline)` border on `.vs-ticket-tab` — a demo phone-frame device, not part of the screen itself.

### Accessibility

- Status bar is decorative (`aria-hidden`). App Bar title is a header. Tabs are a `tablist` with `aria-selected`; the Bottom Tab Bar is the primary `tablist`.
- Each Order Card is a single `<a>` (RN `Pressable`) → order detail; whole-card hit area; `:focus-visible` Cobalt outline.
- The loader is `role="status"` with an `aria-label`; reduced-motion falls back to the spinner (per `components-loading.md`).

## 6. Anti-drift contract

> **You may change:** slot content (§1 rightmost column) with real data — order data from page data, thumbnails via `shared/performer-images.md`, panel contents per the §4 tab semantics.
> **You may NOT change:** the composition or region order, component variants, chrome/canvas token bindings, or any component's internals — component fixes happen in the component's own spec, never patched at the screen level (base owns shared behavior). The only sanctioned screen-level override is the scoped centered App Bar title (§2).
> **Email/marketing use:** this screen's pieces may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only; the assembled app screen itself is not an email/marketing artifact.

---

## Open questions for Vince

1. **Loader pill treatment** — `.vs-triloader--pill` fill (white light / `#242947` dark) is an open question on the loader itself (`components-loading.md` → Open questions). Production embeds the Lottie. Loader points **down** (brandmark) + is an **interactive pull-to-refresh** (not always-on) — confirm at visual pass.
2. **Order Card padding** 8 (source) vs 12 (Checkout parity) — see `components-order-card.md` Open questions (Q1).
3. **Order status vocabulary** — confirm the full set (Delivered/Processing/Action Required/Cancelled?) — shared with `components-order-card.md` Open questions (Q2).
4. **Performer thumbnails = CDN refs.** The demo references Cloudinary CDN URLs (Usher / Charli XCX / Lollapalooza, square-cropped `w_156,h_156` face-crop contract) per the `shared/performer-images.md` URL contract. Localizing copies into `shared/assets/images/` (and repointing the demo) vs keeping CDN refs for prototyping is still open.
5. **Gift Cards empty state** — promote `.vs-ticket-tab__empty` to a composed Feedback Block (`components-feedback-block.md`) if the pattern recurs on another screen?
