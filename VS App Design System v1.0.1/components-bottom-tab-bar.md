# Bottom Tab Bar (App)

**Platform:** APP · **Category:** Navigation · primary app navigation (app-only — no web equivalent)
**Status:** SOLIDIFIED — v1.0 (pilot trio, May 2026 · filled-on-select glyph swap, July 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Navigation → Bottom Tab Bar *(interactive — click any tab to see the pill slide + glyph fill; also live at the foot of every Screens-tab screen)*
**Composes:** nav icon pairs from the registry (`icons.md` — `iconBag`/`iconBagFilled` · `iconTickets`/`iconTicketsFilled` · `iconGamepad`/`iconGamepadFilled` · `iconUser`/`iconUserFilled`)
**Composed by:** every screen with primary nav — `screen-shop.md` · `screen-ticket-tab.md` · `screen-profile.md`

> The app's persistent bottom navigation — 3–5 top-level destination tabs with a sliding Cobalt selection pill and a line→filled glyph swap on select. It is NOT the in-page section switcher (that's Tabs, `components-tabs.md`), and web has no analog (web's primary nav is the top app bar with horizontal nav links — `components-navigation.md` (web package)).

> All values use VS design tokens. Raw hex appears only in documentation tables.

---

## 1. Purpose & where used

The single top-level wayfinding surface of the app: a fixed bar at the bottom of every primary screen (Shop · My Tickets · Play · Profile) that shows where the user is and moves them between destinations. React Native (iOS + Android). If you're switching sections *within* a page, use Tabs instead — see the component-selection guide, `00-INDEX.md` §1.5.

## 2. Anatomy

```
┌──────────────────────────────────────────────────────┐   .vs-tabbar — min-height 85, surface bg, elev-1
│   ╭────╮                                             │
│   │ 🎒 │       🎟          🎮          👤            │   ← icon row — .vs-tabbar__icon (24×24)
│   ╰────╯                                             │     selected tab sits on a 48×24 pill:
│   Shop     My Tickets     Play       Profile         │     .vs-tabbar__pill (track) → __pill-inner (draws it)
│                                                      │   ← label row — .vs-tabbar__label (--t-detail)
│                   ─────────                          │   ← .vs-tabbar__home-indicator (134×5, bottom 8;
└──────────────────────────────────────────────────────┘     system-drawn on iOS, decorative in demos)
```

Vertical layout map (bar = 85 tall, matches source SVG):

- `y = 4–28` — pill + icon (24 tall, `--vs-space-xs` from bar top)
- `y = 30–50` — label line-box (CSS `gap: 2` + line-height-padded 12px glyph → visible glyph-to-glyph gap ~7px, matching the source exactly)
- `y = 72–77` — home indicator (5 tall, 8 from bar bottom) — the bottom ~35px of the bar is the home-indicator clearance zone, reserved by the bar's `min-height`

Each `.vs-tabbar__icon` stacks **two glyph layers**: `.icon-line` (line glyph, z-index 1, always in the DOM) and `.icon-fill` (filled counterpart, z-index 2, clipped away at rest). A notification badge (`.vs-tabbar__badge`) anchors to the **top-right of the icon**, not the pill. The sliding pill is a positioned sibling *behind* the tabs — not the icon's own background — so it can animate smoothly when the selection moves (§5).

## 3. Dimensions & tokens

### 3.1 Bar

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Min-height | `85px` /* component-locked */ | — | Matches source SVG; content occupies the top ~50px, bottom ~35px = home-indicator clearance zone |
| Background | `--vs-color-surface` | `#FFFFFF` · `#101435` | Theme-resolved (Approach A) |
| Elevation | `--vs-elev-1` | navy-tinted 2-layer shadow | **Nav chrome = elev-1** (fixed bar above scrolling content; shared with the App Bar, `components-app-bar.md`) |
| Stacking | `--vs-z-nav` | `6000` | Sticky-navigation layer |
| Safe area | `env(safe-area-inset-bottom, 0)` | — | Bottom padding on notch devices (~34px); resolves 0 in demos |
| Tab width | `100% / count` | — | Equal share (`flex: 1`) |

### 3.2 Tab (icon + label)

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Tab top inset (pill anchor) | `--vs-space-xs` | 4px | Top only — bottom zone is reserved by the bar's min-height |
| Icon → label CSS gap | `--vs-space-2xs` | 2px | Produces ~7px visible glyph-to-glyph because of line-height padding around the 12px label glyph (source-confirmed) |
| Icon glyph box | `24×24` /* component-locked */ | — | Registry nav-tier viewBox (`icons.md` §3) |
| Pill (selected bg) | `48×24` /* component-locked */ | — | Geometry matches source SVG; drawn by `.vs-tabbar__pill-inner` centered in a `100%/count`-wide track |
| Pill radius | `--vs-radius-full` | 9999px | |
| Pill fill | `--vs-color-primary-container` | `#D6E6FD` · `#003B90` | Subtle Cobalt tint, themed |
| Label type (rest) | `--t-detail-size` · `--t-detail-w` · `--t-detail-ls` · `--t-detail-lh` | 12px · 400 | |
| Label type (selected) | `--t-detail-w-bold` · `--t-detail-ls-bold` | 700 | Size unchanged |
| Ink (rest) | `--vs-color-on-surface-2` | `#474B5E` · white @ 70% | Icon + label |
| Ink (selected) | `--vs-color-primary` | `#1C6CDC` · `#277CF4` | Icon + label |
| Pill slide motion | `--vs-duration-base` · `--vs-ease-standard` | 220ms | `left` transition on the pill track |
| Glyph fill reveal + line fade | `--vs-duration-slow` · `--vs-ease-standard` | 340ms | `clip-path` bottom-up on `.icon-fill`; `opacity` on `.icon-line` |
| Pressed state layer | `--vs-color-overlay-dark-12` (light) / `--vs-color-overlay-white-12` (dark) | `#04092C33` · `#FFFFFF33` | Transient press only |

### 3.3 Notification badge

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Count pill size | `min-width: 16px; height: 16px` /* component-locked */ | — | Horizontal padding `--vs-space-xs` |
| Dot size | `8×8` /* component-locked */ | — | No count |
| Fill / text | `--vs-color-error` / `--vs-color-on-error` | `#DC1818` · `#F93C3A` / white | Functional semantics: notifications are urgent, not brand |
| Count type | `--t-nano-size` · `--t-nano-w-bold` · `--t-nano-ls-bold` | 10px · 700 | Max 2 digits → "99+" |
| Shape / ring | `--vs-radius-full` · `1.5px solid var(--vs-color-surface)` /* component-locked ring */ | — | Ring separates badge from glyph |
| Anchor offset | top `calc(-1 * var(--vs-space-xs))` · right `calc(-1 * var(--vs-space-sm))` | −4 · −8 | From the **icon's** top-right corner, not the pill's |

### 3.4 Home indicator (decorative demo stand-in)

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Size / position | `134×5` /* component-locked */ · `bottom: 8px`, centered | — | Matches source SVG; system-drawn on real iOS devices |
| Color | `--vs-dark-20` (light) · `--vs-white-20` (dark) | `#04092C33` · `#FFFFFF33` | Theme override via `[data-theme="dark"]` CSS rule |

### 3.5 `--preview` demo chrome (contact sheet ONLY)

| Property | Token | Resolves | Note |
|---|---|---|---|
| Max width | `360px` /* component-locked, demo chrome */ | — | Never on a screen |
| Radius | `--vs-radius-lg` | 16px | Frames the standalone bar as a rounded card |
| Bottom margin | `--vs-space-md` | 12px | |

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Real bar (default) | `vs-tabbar` | Full-width, edge-to-edge, **square** top corners; the phone frame's own rounding clips the bottom corners | Every screen — sits flush at the bottom of the viewport; no per-screen override |
| Contact-sheet preview | `vs-tabbar--preview` | Adds max-width 360 · `--vs-radius-lg` corners · `overflow: hidden` · bottom margin | **Demo chrome ONLY** — framing the standalone bar as a card in the contact sheet. NEVER on a screen |

**Tab count:** 4 default (Shop · My Tickets · Play · Profile). The spec supports **3–5**; if you need more, use a "More" overflow tab — **never go past 5**. Tab width is always `100% / count` (equal share).

**Badge types** (a tab can show one):

| Badge type | Visual |
|---|---|
| **Dot** | 8×8 circle, `--vs-color-error`, no count |
| **Count** | Pill, `--vs-color-error` fill, white digit text in `--t-nano-w-bold` (10px), max 2 digits → "99+" |

Badge persists across selected/unselected states.

## 5. States

| State | Icon | Pill bg | Label |
|---|---|---|---|
| **Unselected** | Line glyph, `--vs-color-on-surface-2` | none | `--t-detail`, `--vs-color-on-surface-2` |
| **Selected** | **Filled glyph** (`*Filled` counterpart), `--vs-color-primary` — reveals bottom-up over the fading line glyph | `--vs-color-primary-container` (subtle Cobalt tint, themed) | `--t-detail-w-bold`, `--vs-color-primary` |
| **Pressed (transient)** | Same as target state | `--vs-color-overlay-dark-12` (light) / `--vs-color-overlay-white-12` (dark) | unchanged |

**Filled-on-select glyph swap (Vince, July 2026).** On select the icon swaps line → **filled** glyph. Selection reads via **four concurrent signals** — the sliding pill background, Cobalt color, bold label, and the filled glyph. Mechanics:

- The line glyph (`.icon-line`, z-index 1) sits behind the filled glyph (`.icon-fill`, z-index 2).
- The filled glyph **reveals bottom-up** via `clip-path: inset(100% 0 0 0) → inset(0 0 0 0)` — the top clip-line drops as if liquid were filling the glyph.
- **The line glyph fades to `opacity: 0` on select** so it doesn't bleed through the filled glyph's cutouts (e.g. the gamepad's d-pad + buttons) — otherwise the selected icon reads as a solid cobalt blob.
- This is **THE sanctioned filled-icon (Solid) use-case** per `icons.md` §1.2 — the four registered `*Filled` pairs used here need no check-in; any *new* filled asset or filled icon in a *new* use-case requires a user check-in first.

**Pill slide.** When the user taps a different tab, the pill **slides** from the old tab to the new one (same FLIP/sliding-pill approach as web's Stepper and Pagination — `progress-indicators.md` (web package)). The pill is a positioned background *behind* the tabs, not the icon's own bg — that's what lets it animate. JS sets the pill track's `left` to the new tab's share of the bar (§9); **capture the origin position by value before scheduling the transition** — callbacks that read mutating outer-scope state produce off-by-one slides on later cycles.

State theme behavior resolves via `[data-theme]` (Approach A) — never side-by-side markup.

## 6. Rules — do / don't

- **Glyphs come from the registry only** — the four nav pairs in `icons.md` (line at rest, `*Filled` when selected). Never hand-type, truncate, or recolor icon artwork; inline complete paths (they are harness byte-matched against `assets/icons/`).
- **Selection = four signals, always together:** pill + Cobalt ink + bold label + filled glyph. Never ship a subset (e.g. color-only selection).
- **The line glyph must fade out on select** — leaving it visible behind the fill makes glyphs with cutouts read as solid blobs.
- **`--preview` is demo chrome, never screen chrome.** On a screen the bar is full-width, edge-to-edge, square top corners, flush to the viewport bottom.
- **Badge anchors to the icon**, not the pill — keeping `.vs-tabbar__icon` at 24×24 is what makes that anchoring work.
- **Bottom spacing belongs to the bar** — the `min-height: 85px` reserves the home-indicator zone; never add bottom padding to tabs.
- **Never exceed 5 tabs** (use a "More" overflow tab); never fewer than 3.
- **When NOT to use:** switching sections *within* a page → Tabs (`components-tabs.md`); screen-top actions/wayfinding → App Bar (`components-app-bar.md`). Pick via `00-INDEX.md` §1.5.
- Platform boundary: this spec is app-only; web's primary nav is the top app bar — `components-navigation.md` (web package).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Tab label | Destination name — canonical set: Shop · My Tickets · Play · Profile | App nav config; Title Case, 1–2 words | Single line; no truncation rule is defined — keep labels short (see findings) | Every tab has a label; icon-only tabs are not a variant |
| Tab icon pair | One registry line+filled pair per destination | `icons.md` nav pairs — fixed per destination, never data-driven | — | No fallback glyph; a destination without a registered pair is a spec gap to flag |
| Selected tab | Exactly one tab `aria-selected="true"` | App routing state | — | Defaults to the first tab |
| Badge — count | Integer ≥ 1 | Notification service | Max 2 digits → `99+` | Omit the badge element entirely at zero |
| Badge — dot | Boolean presence | Notification service | — | Omit when false |

Everything else — bar geometry, pill size, glyph boxes, home indicator — NEVER varies with data. No performer imagery in this component.

## 8. Copy & voice

- **Tab labels:** Title Case destination nouns, 1–2 words ("Shop", "My Tickets", "Play", "Profile"). This is wayfinding chrome — plain and In-the-Know; never celebratory exclamations or clever labels in the nav.
- **Badge:** numerals only, capped at `99+` — no words inside the badge.
- **Badge `aria-label`:** plain count phrase, e.g. `"2 unread tickets"` — states what the number means.
- Generated copy follows `brand-guidelines.md` Voice & Tone; the intended connotation here is **quiet utility** — the bar orients, it never sells.

## 9. Reference markup & CSS

Copy-paste ready. Icon paths are inlined **complete and unmodified** from the registry (`assets/icons/`) — the harness byte-matches them. For a screen, use exactly this; for a standalone demo card add `vs-tabbar--preview`.

```html
<nav class="vs-tabbar" role="tablist" aria-label="Primary">
  <!-- Sliding pill bg — positioned wrapper track; __pill-inner draws the 48×24 pill -->
  <span class="vs-tabbar__pill" aria-hidden="true"><span class="vs-tabbar__pill-inner"></span></span>

  <!-- Tab 1 (selected) — iconBag (line) + iconBagFilled (fill layer); both currentColor -->
  <button class="vs-tabbar__tab" role="tab" aria-selected="true" data-tabindex="0">
    <span class="vs-tabbar__icon">
      <svg class="icon-line" viewBox="0 0 24 24" aria-hidden="true"><path d="M10 7.5V9H14V7.5C14 6.39687 13.1031 5.5 12 5.5C10.8969 5.5 10 6.39687 10 7.5ZM8.5 10.5H6.5V17C6.5 17.8281 7.17188 18.5 8 18.5H16C16.8281 18.5 17.5 17.8281 17.5 17V10.5H15.5V12.25C15.5 12.6656 15.1656 13 14.75 13C14.3344 13 14 12.6656 14 12.25V10.5H10V12.25C10 12.6656 9.66563 13 9.25 13C8.83437 13 8.5 12.6656 8.5 12.25V10.5ZM8.5 9V7.5C8.5 5.56562 10.0656 4 12 4C13.9344 4 15.5 5.56562 15.5 7.5V9H17.5C18.3281 9 19 9.67188 19 10.5V17C19 18.6562 17.6562 20 16 20H8C6.34375 20 5 18.6562 5 17V10.5C5 9.67188 5.67188 9 6.5 9H8.5Z" fill="currentColor"/></svg>
      <svg class="icon-fill" viewBox="0 0 24 24" aria-hidden="true"><path d="M10 7.5C10 6.39687 10.8969 5.5 12 5.5C13.1031 5.5 14 6.39687 14 7.5V9H10V7.5ZM8.5 9H6.5C5.67188 9 5 9.67188 5 10.5V17C5 18.6562 6.34375 20 8 20H16C17.6562 20 19 18.6562 19 17V10.5C19 9.67188 18.3281 9 17.5 9H15.5V7.5C15.5 5.56562 13.9344 4 12 4C10.0656 4 8.5 5.56562 8.5 7.5V9ZM9.25 10.5C9.44891 10.5 9.63968 10.579 9.78033 10.7197C9.92098 10.8603 10 11.0511 10 11.25C10 11.4489 9.92098 11.6397 9.78033 11.7803C9.63968 11.921 9.44891 12 9.25 12C9.05109 12 8.86032 11.921 8.71967 11.7803C8.57902 11.6397 8.5 11.4489 8.5 11.25C8.5 11.0511 8.57902 10.8603 8.71967 10.7197C8.86032 10.579 9.05109 10.5 9.25 10.5ZM14 11.25C14 11.0511 14.079 10.8603 14.2197 10.7197C14.3603 10.579 14.5511 10.5 14.75 10.5C14.9489 10.5 15.1397 10.579 15.2803 10.7197C15.421 10.8603 15.5 11.0511 15.5 11.25C15.5 11.4489 15.421 11.6397 15.2803 11.7803C15.1397 11.921 14.9489 12 14.75 12C14.5511 12 14.3603 11.921 14.2197 11.7803C14.079 11.6397 14 11.4489 14 11.25Z" fill="currentColor"/></svg>
    </span>
    <span class="vs-tabbar__label">Shop</span>
  </button>

  <!-- Tab 2 — iconTickets + iconTicketsFilled, with notification badge -->
  <button class="vs-tabbar__tab" role="tab" aria-selected="false" data-tabindex="1">
    <span class="vs-tabbar__icon">
      <svg class="icon-line" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 6C3.89688 6 3 6.89688 3 8V9.87813C3 10.1969 3.2 10.4781 3.5 10.5844C4.08438 10.7906 4.5 11.3469 4.5 12C4.5 12.6531 4.08438 13.2094 3.5 13.4156C3.2 13.5219 3 13.8062 3 14.1219V16C3 17.1031 3.89688 18 5 18H19C20.1031 18 21 17.1031 21 16V14.1219C21 13.8031 20.8 13.5219 20.5 13.4156C19.9156 13.2094 19.5 12.6531 19.5 12C19.5 11.3469 19.9156 10.7906 20.5 10.5844C20.8 10.4781 21 10.1938 21 9.87813V8C21 6.89688 20.1031 6 19 6H5ZM4.5 8C4.5 7.725 4.725 7.5 5 7.5H19C19.275 7.5 19.5 7.725 19.5 8V9.40312C18.6031 9.92187 18 10.8906 18 12C18 13.1094 18.6031 14.0813 19.5 14.5969V16C19.5 16.275 19.275 16.5 19 16.5H5C4.725 16.5 4.5 16.275 4.5 16V14.5969C5.39687 14.0781 6 13.1094 6 12C6 10.8906 5.39687 9.91875 4.5 9.40312V8ZM15.5 13.5H8.5V10.5H15.5V13.5ZM7 10V14C7 14.5531 7.44688 15 8 15H16C16.5531 15 17 14.5531 17 14V10C17 9.44688 16.5531 9 16 9H8C7.44688 9 7 9.44688 7 10Z" fill="currentColor"/></svg>
      <svg class="icon-fill" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 6C3.89688 6 3 6.89688 3 8V10C3 10.275 3.23125 10.4906 3.49062 10.5813C4.07812 10.7844 4.5 11.3438 4.5 12C4.5 12.6562 4.07812 13.2156 3.49062 13.4187C3.23125 13.5094 3 13.725 3 14V16C3 17.1031 3.89688 18 5 18H19C20.1031 18 21 17.1031 21 16V14C21 13.725 20.7687 13.5094 20.5094 13.4187C19.9219 13.2156 19.5 12.6562 19.5 12C19.5 11.3438 19.9219 10.7844 20.5094 10.5813C20.7687 10.4906 21 10.275 21 10V8C21 6.89688 20.1031 6 19 6H5ZM7 9.5V14.5C7 14.775 7.225 15 7.5 15H16.5C16.775 15 17 14.775 17 14.5V9.5C17 9.225 16.775 9 16.5 9H7.5C7.225 9 7 9.225 7 9.5ZM6 9C6 8.44688 6.44688 8 7 8H17C17.5531 8 18 8.44688 18 9V15C18 15.5531 17.5531 16 17 16H7C6.44688 16 6 15.5531 6 15V9Z" fill="currentColor"/></svg>
      <span class="vs-tabbar__badge" aria-label="2 unread tickets">2</span>
    </span>
    <span class="vs-tabbar__label">My Tickets</span>
  </button>

  <!-- Tab 3 — iconGamepad + iconGamepadFilled -->
  <button class="vs-tabbar__tab" role="tab" aria-selected="false" data-tabindex="2">
    <span class="vs-tabbar__icon">
      <svg class="icon-line" viewBox="0 0 24 24" aria-hidden="true"><path d="M8.75 14.5H15.25C15.9375 14.5 16.5375 14.9688 16.7063 15.6375L16.8188 16.0844C17.0281 16.9156 17.775 17.5 18.6313 17.5C19.6625 17.5 20.5 16.6625 20.5 15.6313V15.5437C20.5 15.4344 20.4906 15.3219 20.4719 15.2125L19.45 9.25C19.2563 8.125 18.5812 7.3625 17.7437 7.15313C16.4187 6.82188 14.4906 6.5 12 6.5C9.50938 6.5 7.57812 6.82188 6.25938 7.15313C5.41875 7.3625 4.74375 8.125 4.55 9.25L3.52813 15.2125C3.50938 15.3219 3.5 15.4312 3.5 15.5437V15.6313C3.5 16.6625 4.3375 17.5 5.36875 17.5C6.225 17.5 6.975 16.9156 7.18125 16.0844L7.29375 15.6375C7.4625 14.9688 8.0625 14.5 8.75 14.5ZM15.3625 16.4469L15.25 16H8.75L8.6375 16.4469C8.2625 17.9469 6.91563 19 5.36875 19C3.50938 19 2 17.4906 2 15.6313V15.5437C2 15.3469 2.01562 15.1531 2.05 14.9594L3.07187 8.99375C3.34063 7.425 4.35 6.08125 5.89375 5.69687C7.32812 5.34062 9.38125 5 12 5C14.6187 5 16.6719 5.34062 18.1031 5.69687C19.6469 6.08125 20.6562 7.425 20.925 8.99375L21.9469 14.9594C21.9812 15.1531 21.9969 15.3469 21.9969 15.5437V15.6313C22 17.4906 20.4906 19 18.6313 19C17.0844 19 15.7375 17.9469 15.3625 16.4469ZM9.25 9.25V10.25H10.25C10.6656 10.25 11 10.5844 11 11C11 11.4156 10.6656 11.75 10.25 11.75H9.25V12.75C9.25 13.1656 8.91563 13.5 8.5 13.5C8.08437 13.5 7.75 13.1656 7.75 12.75V11.75H6.75C6.33437 11.75 6 11.4156 6 11C6 10.5844 6.33437 10.25 6.75 10.25H7.75V9.25C7.75 8.83437 8.08437 8.5 8.5 8.5C8.91563 8.5 9.25 8.83437 9.25 9.25ZM14.5 11.5C14.7652 11.5 15.0196 11.6054 15.2071 11.7929C15.3946 11.9804 15.5 12.2348 15.5 12.5C15.5 12.7652 15.3946 13.0196 15.2071 13.2071C15.0196 13.3946 14.7652 13.5 14.5 13.5C14.2348 13.5 13.9804 13.3946 13.7929 13.2071C13.6054 13.0196 13.5 12.7652 13.5 12.5C13.5 12.2348 13.6054 11.9804 13.7929 11.7929C13.9804 11.6054 14.2348 11.5 14.5 11.5ZM15.5 9.5C15.5 9.23478 15.6054 8.98043 15.7929 8.79289C15.9804 8.60536 16.2348 8.5 16.5 8.5C16.7652 8.5 17.0196 8.60536 17.2071 8.79289C17.3946 8.98043 17.5 9.23478 17.5 9.5C17.5 9.76522 17.3946 10.0196 17.2071 10.2071C17.0196 10.3946 16.7652 10.5 16.5 10.5C16.2348 10.5 15.9804 10.3946 15.7929 10.2071C15.6054 10.0196 15.5 9.76522 15.5 9.5Z" fill="currentColor"/></svg>
      <svg class="icon-fill" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 15.5437V15.6313C2 17.4906 3.50938 19 5.36875 19C6.91563 19 8.2625 17.9469 8.6375 16.4469L8.75 16H15.25L15.3625 16.4469C15.7375 17.9469 17.0844 19 18.6313 19C20.4906 19 22 17.4906 22 15.6313V15.5437C22 15.3469 21.9844 15.1531 21.95 14.9594L20.9281 8.99375C20.6594 7.425 19.65 6.08125 18.1063 5.69687C16.6719 5.34062 14.6188 5 12 5C9.38125 5 7.32812 5.34062 5.89687 5.69687C4.35 6.08125 3.34062 7.425 3.07187 8.99375L2.05 14.9594C2.01562 15.1531 2 15.3469 2 15.5437ZM15.5 11.25C15.8315 11.25 16.1495 11.3817 16.3839 11.6161C16.6183 11.8505 16.75 12.1685 16.75 12.5C16.75 12.8315 16.6183 13.1495 16.3839 13.3839C16.1495 13.6183 15.8315 13.75 15.5 13.75C15.1685 13.75 14.8505 13.6183 14.6161 13.3839C14.3817 13.1495 14.25 12.8315 14.25 12.5C14.25 12.1685 14.3817 11.8505 14.6161 11.6161C14.8505 11.3817 15.1685 11.25 15.5 11.25ZM16.25 9.5C16.25 9.16848 16.3817 8.85054 16.6161 8.61612C16.8505 8.3817 17.1685 8.25 17.5 8.25C17.8315 8.25 18.1495 8.3817 18.3839 8.61612C18.6183 8.85054 18.75 9.16848 18.75 9.5C18.75 9.83152 18.6183 10.1495 18.3839 10.3839C18.1495 10.6183 17.8315 10.75 17.5 10.75C17.1685 10.75 16.8505 10.6183 16.6161 10.3839C16.3817 10.1495 16.25 9.83152 16.25 9.5ZM8.75 9.25V10.25H9.75C10.1656 10.25 10.5 10.5844 10.5 11C10.5 11.4156 10.1656 11.75 9.75 11.75H8.75V12.75C8.75 13.1656 8.41563 13.5 8 13.5C7.58437 13.5 7.25 13.1656 7.25 12.75V11.75H6.25C5.83437 11.75 5.5 11.4156 5.5 11C5.5 10.5844 5.83437 10.25 6.25 10.25H7.25V9.25C7.25 8.83437 7.58437 8.5 8 8.5C8.41563 8.5 8.75 8.83437 8.75 9.25Z" fill="currentColor"/></svg>
    </span>
    <span class="vs-tabbar__label">Play</span>
  </button>

  <!-- Tab 4 — iconUser + iconUserFilled -->
  <button class="vs-tabbar__tab" role="tab" aria-selected="false" data-tabindex="3">
    <span class="vs-tabbar__icon">
      <svg class="icon-line" viewBox="0 0 24 24" aria-hidden="true"><path d="M14.5 8C14.5 7.33696 14.2366 6.70107 13.7678 6.23223C13.2989 5.76339 12.663 5.5 12 5.5C11.337 5.5 10.7011 5.76339 10.2322 6.23223C9.76339 6.70107 9.5 7.33696 9.5 8C9.5 8.66304 9.76339 9.29893 10.2322 9.76777C10.7011 10.2366 11.337 10.5 12 10.5C12.663 10.5 13.2989 10.2366 13.7678 9.76777C14.2366 9.29893 14.5 8.66304 14.5 8ZM8 8C8 6.93913 8.42143 5.92172 9.17157 5.17157C9.92172 4.42143 10.9391 4 12 4C13.0609 4 14.0783 4.42143 14.8284 5.17157C15.5786 5.92172 16 6.93913 16 8C16 9.06087 15.5786 10.0783 14.8284 10.8284C14.0783 11.5786 13.0609 12 12 12C10.9391 12 9.92172 11.5786 9.17157 10.8284C8.42143 10.0783 8 9.06087 8 8ZM6.54062 18.5H17.4594C17.1813 16.5219 15.4813 15 13.4281 15H10.5719C8.51875 15 6.81875 16.5219 6.54062 18.5ZM5 19.0719C5 15.9937 7.49375 13.5 10.5719 13.5H13.4281C16.5063 13.5 19 15.9937 19 19.0719C19 19.5844 18.5844 20 18.0719 20H5.92813C5.41563 20 5 19.5844 5 19.0719Z" fill="currentColor"/></svg>
      <svg class="icon-fill" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 12C13.0609 12 14.0783 11.5786 14.8284 10.8284C15.5786 10.0783 16 9.06087 16 8C16 6.93913 15.5786 5.92172 14.8284 5.17157C14.0783 4.42143 13.0609 4 12 4C10.9391 4 9.92172 4.42143 9.17157 5.17157C8.42143 5.92172 8 6.93913 8 8C8 9.06087 8.42143 10.0783 9.17157 10.8284C9.92172 11.5786 10.9391 12 12 12ZM10.5719 13.5C7.49375 13.5 5 15.9937 5 19.0719C5 19.5844 5.41563 20 5.92813 20H18.0719C18.5844 20 19 19.5844 19 19.0719C19 15.9937 16.5063 13.5 13.4281 13.5H10.5719Z" fill="currentColor"/></svg>
    </span>
    <span class="vs-tabbar__label">Profile</span>
  </button>

  <span class="vs-tabbar__home-indicator" aria-hidden="true"></span>
</nav>
```

```css
/* ── Bar ─────────────────────────────────────────────────────────────── */
.vs-tabbar {
  position: relative;
  display: flex;
  min-height: 85px;                                /* component-locked — matches source SVG; content y=4–50, bottom ~35px = home-indicator zone */
  background: var(--vs-color-surface);
  box-shadow: var(--vs-elev-1);                    /* nav chrome = elev-1 (shared with App Bar) */
  padding-bottom: env(safe-area-inset-bottom, 0);  /* device safe area — resolves 0 in demos */
  z-index: var(--vs-z-nav);
  /* Full-width + SQUARE by default (real bottom bar spans edge-to-edge, top corners square).
     On a screen it sits flush at the bottom; the phone frame's own corner radius clips the
     BOTTOM corners (device rounding), and the top corners stay square. No per-screen override.
     Preview chrome (max-width / radius / margin) lives on --preview — never on a screen. */
}
/* Contact-sheet demo chrome ONLY — frames the standalone bar as a rounded card. NEVER on a screen. */
.vs-tabbar--preview {
  max-width: 360px;
  border-radius: var(--vs-radius-lg);              /* 16 */
  overflow: hidden;
  margin-bottom: var(--vs-space-md);
}

/* ── Tab ─────────────────────────────────────────────────────────────── */
.vs-tabbar__tab {
  flex: 1;
  display: flex; flex-direction: column;
  align-items: center; justify-content: flex-start;
  gap: var(--vs-space-2xs);                        /* 2 — visible glyph-to-glyph ~7px once line-height is accounted for (source-confirmed) */
  padding: var(--vs-space-xs) 0 0 0;               /* 4 top only — bottom zone reserved by the bar's min-height */
  background: transparent; border: 0;
  color: var(--vs-color-on-surface-2);
  cursor: pointer;
  position: relative;
  font-family: var(--t-family);
  z-index: 1;
}
.vs-tabbar__tab[aria-selected="true"] { color: var(--vs-color-primary); }

/* ── Icon — two stacked glyph layers ─────────────────────────────────────
   Glyph box = 24×24 (component-locked, registry nav-tier viewBox). The 48×24
   pill is a sibling sitting behind; keeping the icon container at 24 anchors
   the badge to the icon's corner rather than the pill's far edge. */
.vs-tabbar__icon {
  position: relative;
  width: 24px; height: 24px;                       /* component-locked */
}
.vs-tabbar__icon svg {
  position: absolute; inset: 0;
  width: 24px; height: 24px;
  fill: currentColor;
}
.vs-tabbar__icon .icon-line { z-index: 1; transition: opacity var(--vs-duration-slow) var(--vs-ease-standard); }
/* Filled icon — clipped at rest, animates open from bottom-up on select.
   inset(100% 0 0 0) clips out everything from the top → nothing visible.
   Animating to inset(0 0 0 0) drops the top clip-line top→bottom, revealing
   the glyph as if liquid were filling it up. */
.vs-tabbar__icon .icon-fill {
  z-index: 2;
  color: var(--vs-color-primary);
  clip-path: inset(100% 0 0 0);
  transition: clip-path var(--vs-duration-slow) var(--vs-ease-standard);
}
.vs-tabbar__tab[aria-selected="true"] .icon-fill { clip-path: inset(0 0 0 0); }
/* Hide the outline once selected. The filled glyph IS the selected icon; if the
   line stays it bleeds through the fill's cutouts (e.g. the gamepad's d-pad +
   buttons), which then read as a solid blob. Fading it out keeps the reveal. */
.vs-tabbar__tab[aria-selected="true"] .icon-line { opacity: 0; }

/* ── Label ───────────────────────────────────────────────────────────── */
.vs-tabbar__label {
  font-size: var(--t-detail-size);
  font-weight: var(--t-detail-w);
  letter-spacing: var(--t-detail-ls);
  line-height: var(--t-detail-lh);
}
.vs-tabbar__tab[aria-selected="true"] .vs-tabbar__label {
  font-weight: var(--t-detail-w-bold);
  letter-spacing: var(--t-detail-ls-bold);
}

/* ── Sliding pill — single positioned wrapper; inner draws the 48×24 pill ── */
.vs-tabbar__pill {
  position: absolute;
  top: var(--vs-space-xs);                         /* 4 from bar top */
  left: 0;                                         /* JS slides this to the selected tab's share */
  width: calc(100% / 4);                           /* one tab's share — recompute for other tab counts */
  height: 24px;
  pointer-events: none;
  z-index: 0;
  transition: left var(--vs-duration-base) var(--vs-ease-standard);
}
.vs-tabbar__pill-inner {
  display: block;
  margin: 0 auto;
  width: 48px; height: 24px;                       /* component-locked geometry — matches source SVG */
  background: var(--vs-color-primary-container);
  border-radius: var(--vs-radius-full);
}

/* ── Notification badge ──────────────────────────────────────────────── */
.vs-tabbar__badge {
  position: absolute;
  top: calc(-1 * var(--vs-space-xs)); right: calc(-1 * var(--vs-space-sm));
  min-width: 16px; height: 16px;
  padding: 0 var(--vs-space-xs);
  display: inline-flex; align-items: center; justify-content: center;
  background: var(--vs-color-error);
  color: var(--vs-color-on-error);
  font-size: var(--t-nano-size);                   /* 10 */
  font-weight: var(--t-nano-w-bold);
  letter-spacing: var(--t-nano-ls-bold);
  border-radius: var(--vs-radius-full);
  border: 1.5px solid var(--vs-color-surface);
  z-index: 2;
}

/* ── Home indicator — 134×5 rounded pill; system-drawn on device ──────── */
.vs-tabbar__home-indicator {
  position: absolute;
  bottom: 8px; left: 50%; transform: translateX(-50%);
  width: 134px; height: 5px;                       /* component-locked — matches source SVG */
  background: var(--vs-dark-20);
  border-radius: 999px;
}
[data-theme="dark"] .vs-tabbar__home-indicator {
  background: var(--vs-white-20);
}
```

```js
// Pill slide — move the pill track to the selected tab's share of the bar.
// Capture mutating state by VALUE before any async work (transition callbacks
// that read outer-scope state produce off-by-one slides on later cycles).
document.querySelectorAll('.vs-tabbar').forEach(bar => {
  const tabs = bar.querySelectorAll('.vs-tabbar__tab');
  const pillTrack = bar.querySelector('.vs-tabbar__pill');
  const tabCount = tabs.length;
  function movePill(index) {
    if (!pillTrack) return;
    const tabIndex = index;                        // capture by value
    pillTrack.style.left = `calc((100% / ${tabCount}) * ${tabIndex})`;
  }
  const initial = Array.from(tabs).findIndex(t => t.getAttribute('aria-selected') === 'true');
  movePill(initial >= 0 ? initial : 0);
  tabs.forEach((tab, i) => {
    tab.addEventListener('click', () => {
      tabs.forEach(t => t.setAttribute('aria-selected', 'false'));
      tab.setAttribute('aria-selected', 'true');
      movePill(i);
    });
  });
});
```

## 10. Accessibility

- Each tab is `role="tab"` with `aria-selected` reflecting current state; the parent nav is `role="tablist"` with `aria-label="Primary"`.
- Tap targets exceed 44×44 — each tab spans its full equal-share width × the full bar height (`flex: 1` in the 85px-min bar).
- Badge count has an `aria-label` (e.g. "2 unread tickets") — the visible digit is decorative for screen readers.
- Selected pill and home indicator are `aria-hidden` (decoration only); both icon SVG layers are `aria-hidden` (the label names the tab).
- **Color independence:** selection is conveyed by pill background + bold label + the line→filled glyph swap **in addition to** Cobalt color — color is never the only signal.
- Dark-theme contrast is evaluated on `--vs-color-surface` `#101435`.
- Reduced motion: no `prefers-reduced-motion` override is currently defined for the pill slide / glyph reveal (recorded as an open gap — see findings).

## 11. Anti-drift contract

> **You may change:** badge presence/count per §7, which tab is selected, and tab count 3–5 per §4 (with registry icon pairs + Title Case labels).
> **You may NOT change:** class names, DOM structure (pill wrapper + `__pill-inner`; two-layer `.icon-line`/`.icon-fill` icon), token bindings, the 48×24 pill / 24×24 glyph / 85px bar geometry, the line→filled swap + fade mechanics, states, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Migration delta — current app → this spec

| What | Before (current app) | After (this spec) | Reason |
|---|---|---|---|
| Selected color | Indigo `#5D50CB` | Cobalt `#1C6CDC` (light) / `#277CF4` (dark) | Cobalt migration |
| Selected pill bg | Indigo-100 `#F2F0FF` | `--vs-color-primary-container` (cobalt-100 / cobalt-600 dark) | Token + theme resolution |
| Selected label weight | Custom | `--t-detail-w-bold` | Type token |
| Bar elevation | Custom | `--vs-elev-1` | Cross-platform consistency |
| Badge | Indigo | `--vs-color-error` for counts | Functional semantics: notifications are urgent, not brand |

## Superseded values (footnote — never build from this section)

| Superseded value | Where it lived | Current value | Date / reason |
|---|---|---|---|
| Single-element pill: 48×24 set directly on `.vs-tabbar__pill`, slid via a `--pill-x` custom property | old "Transition recipe" + Reference CSS | Wrapper track `.vs-tabbar__pill` (`width: calc(100%/count)`, `left` set by JS) + centered 48×24 `.vs-tabbar__pill-inner` | July 2026 — shipped demo structure; wrapper math keeps the pill centered per tab at any width |
| Pill `top: 8px` (transition-recipe snippet) | old "Transition recipe" | `top: var(--vs-space-xs)` (4) | Contradicted the spec's own Reference CSS + shipped demo |
| Line-only icon markup via `<use href="#icon…">`, single SVG per tab | old Reference markup | Two inlined registry layers per tab: `.icon-line` + `.icon-fill` | July 2026 — filled-on-select swap (Vince); registry paths inlined complete for harness byte-match |
| "Total bar height: 80px content + safe-area-inset-bottom" | old Anatomy | `min-height: 85px` (content ~50px + ~35px home-indicator zone) + safe-area padding | 85 matches the source SVG; 80 matched nothing |
| "reserves ~21px home-indicator zone" | old Reference CSS comment | ~35px zone (content ends y=50; indicator at y=72–77 in the 85px bar) | Stale arithmetic |
| "`--vs-elev-1` shadow above scrolling content beneath; **no shadow at rest**" | old Anatomy | `box-shadow: var(--vs-elev-1)` is constant — nav chrome = elev-1 | Contradicted the spec's own Reference CSS, the shipped demo, and `elevation-tokens.md` |
| "the icon stays a line glyph in both states" (color-independence note) | old Accessibility | Selected icon swaps to the filled glyph; independence now = pill + bold label + glyph swap | Superseded by the July 2026 filled-on-select correction |
| Tap target "full tab width × **64** content height" | old Accessibility | Tabs stretch to the full 85px-min bar (`flex: 1`) | Matches shipped demo layout |

---

*Promotion path: 01 Working → 02 Updated (after Vince review) → 03 Final*
