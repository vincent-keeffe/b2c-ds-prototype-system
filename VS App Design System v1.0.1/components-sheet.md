# Bottom Sheet (App)

**Platform:** APP · **Category:** Overlays · modal-class surface (bottom-anchored)
**Status:** SOLIDIFIED — v1.1 (June 18 2026 — header system revised: ordered 1→6; H2/H4/H5 weight corrections; NEW H6 Marketplace header. Built June 17 2026 as the Overlays panel's third element, after Backdrop + Dialog) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Overlays tab → Bottom Sheet section
**Composes:** `vs-backdrop` scrim primitive (`components-backdrop.md`) · Icon Button ghost/text `vs-icon-btn vs-icon-btn--text` (`components-icon-button.md`) · Button `.vs-btn.vs-btn--lg.vs-btn--contained` (`components-buttons.md`) · canonical in-page Tabs `.vs-tabs` (`components-tabs.md` — header variant 4) · `iconSort` (`icons.md` · `assets/icons/iconSort.svg`) · MLB partner logo (`assets/logos/mlb-logo.svg`, as-is) · body slot hosts whole components (e.g. Radio group — `components-inputs.md`; Event List Items — `components-list-items.md`)
**Composed by:** Production page listings sheet (`screen-production-page.md`)

> A bottom sheet slides up from the bottom edge of the screen and is anchored flush to the bottom, full-width, with rounded **top** corners. It is the mobile counterpart to a Dialog (`components-dialog.md`) — but less disruptive: it reveals secondary content progressively (filters, seat/delivery options, brief detail views, terms-of-sale checkout) while a dimmed `vs-backdrop` marks the page beneath as inert.

> All values use VS design tokens. Raw hex appears only in documentation tables and in the partner-logo asset exception, commented as such.

---

## 1. Purpose & where used

Reveals secondary content progressively over the current screen: filters, seat/delivery options, brief detail views, terms-of-sale checkout, partner-marketplace listings. Two height postures — a **half-sheet** (default **384px**) and a **full-screen** sheet that fills the viewport to just below the top notch (**≈768px** on a 375×812 device) — and an **optional pinned footer** (primary action + terms caption). The **body is a composition slot**: it holds any components (pickers, lists, forms, cards — not just text), top-anchored, and scrolls internally on overflow while the handle, header, and footer stay pinned. Shipped consumer: the Production page listings sheet (`screen-production-page.md`).

## 2. Anatomy

```
░░░░░░░░░░░░░░░░░░░░░░░░░░░░   ← vs-backdrop (scrim; dims inert page)
        ──────                ← grab handle (32×5 pill, centered)
┌────────────────────────────┐  ╮ rounded TOP corners only (--vs-radius-lg 16,
│  Header Title          ✕   │  │ header row: title (--t-subhead Bold) + close X
│────────────────────────────│  │ (header has NO rule in source; divider only
│                            │  │  appears above the footer)
│  Scrollable body content   │  │ body — flex:1, scrolls internally
│                            │  │
│────────────────────────────│  ← footer divider (--vs-color-outline), footer ONLY
│  [ Contained action btn ]  │  │ pinned footer (optional)
│  By placing order, you …   │  │ terms caption (--t-minor) w/ inline links
└────────────────────────────┘  ╯ bottom-left + bottom-right squared (radius 0),
                                    flush + anchored to the viewport bottom
```

**Parts**

| Part | Class | Notes |
|---|---|---|
| Sheet container | `.vs-sheet` | Bottom-anchored, full-width, rounded top corners. `role="dialog"` `aria-modal="true"`. |
| Height — half-sheet | `.vs-sheet--partial` | **Default posture, fixed `height: 384px`** (48×8). Body scrolls when content overflows. |
| Height — full-screen | `.vs-sheet--full` | Fills the viewport to just below the top notch: `height: calc(100dvh - env(safe-area-inset-top, 44px))` → **768** (96×8) on the 375×812 reference device. A strip of scrim stays visible above it. |
| Open state | `.vs-sheet--open` | `transform: translateY(0)` — slides up. |
| Closing state | `.vs-sheet--closing` | `transform: translateY(100%)` on the exit curve before removal. |
| Grab handle | `.vs-sheet__handle` | 32×5 pill, `--vs-radius-full`, centered. `role="separator"` / non-focusable. |
| Header row | `.vs-sheet__header` | Header band — **6 variants** (see §4.2). Base = Title + trailing close X. No bottom rule. |
| Title | `.vs-sheet__title` | `--t-subhead` **Bold** (18/700 — source cap-height 12.6, stem ratio 0.23). `id` referenced by `aria-labelledby`. |
| Close button | `.vs-icon-btn .vs-icon-btn--text .vs-sheet__close` | **Reused** Icon Button (ghost/text treatment), X glyph, 40×40 tap target. `aria-label="Close"`. |
| Body | `.vs-sheet__body` | `flex: 1; overflow-y: auto` — internal scroll. **Dynamic content slot** — any content (copy, lists, forms, etc.) **top-anchors** to the body's top edge; first/last child margins are reset so the header→content gap stays a clean `--vs-space-md` (12) and is not widened by a leading element's UA margin. |
| Footer (optional) | `.vs-sheet__footer` | Pinned; top divider; holds action + terms. Present only when an action is required. |
| Action button | `.vs-btn .vs-btn--lg .vs-btn--contained` | **Reused** real button — full-width inside footer. |
| Terms caption | `.vs-sheet__terms` | `--t-minor` on `--vs-color-on-surface-2`; inline `.vs-sheet__link` links. |

## 3. Dimensions & tokens

### 3.1 Geometry (source-measured, 375-wide device frame)

| Property | Value | Token | Source (measured) |
|---|---|---|---|
| Width | 100% (demo ~375) | — | full-width, both edges flush |
| **Top-corner radius** | **16** | `--vs-radius-lg` | sheet cap path `M40 56C40 47.16 47.16 40 56 40…` → curve span 56−40 = **16** |
| Bottom corners | 0 | — | flush with viewport bottom |
| Header height | 64–65 | — | header band y 40→105 in source (≈64 content + handle zone) |
| Grab handle | 32 × 5 | `--vs-radius-full` | standalone handle source `<rect 32×5 rx=2.5>` |
| Handle vertical zone | ~8 top + 8 below | `--vs-space-sm` | handle centered above the title row |
| **Sheet height — half-sheet** | **384** (fixed) | — (component-locked, 48×8) | default posture; body flexes + scrolls within it |
| **Sheet height — full-screen** | **fill − notch (≈768)** | `calc(100dvh - env(safe-area-inset-top, 44px))` | 768 on the 375×812 reference device (96×8); a scrim strip stays visible above |
| Body height | flexes to fill | — | `flex: 1; overflow-y: auto` — sheet height − header − optional footer |
| Footer divider | 1px top rule | `--vs-color-outline` | `M…650H…721` panel preceded by 1px line `…650V651…` |
| Footer total height | ~161 | — | footer panel 375×161 (button 56 + terms + safe-area) |
| Action button height | 56 | (`.vs-btn--lg`) | button band `375×56` |
| Side padding | 16 | `--vs-space-lg` | header/body/footer inset |
| Surface (light) | white | `--vs-color-surface-bright` | source fill `white` |
| Surface (dark) | `#101435` | `--vs-color-surface` | source dark fill `#101435` (= `--vs-dark-1`) |
| Shadow | — | `--vs-elev-4` | modal-class lift (source has drop shadow on cap) |

> **App vs web radius divergence (flag).** App source top radius = **16** (`--vs-radius-lg`). Web `components-overlays.md` (other platform) specs **24** (`--vs-radius-xl`). I followed the app source (16). Open question for Vince: unify to 24, or keep app at 16?

### 3.2 Token map

Elevation ↔ stacking pairing (modal-class surface = `--vs-elev-4` + its own `--vs-z-*` slot) follows `elevation-tokens.md` — the sheet sits at `--vs-z-sheet` (6050), above sticky nav, over its backdrop.

| Property | Token | Light | Dark |
|---|---|---|---|
| Sheet surface | `--vs-color-surface-bright` / `--vs-color-surface` | `#FFFFFF` | `#101435` |
| Sheet shadow | `--vs-elev-4` | navy-tint lift | white-tint lift |
| Half-sheet height | `384px` (component-locked, 48×8) | 384 | 384 |
| Full-screen height | `calc(100dvh - env(safe-area-inset-top, 44px))` → ≈768 (96×8) | fill − notch | fill − notch |
| Top radius (top corners only; bottom squared 0) | `--vs-radius-lg` | 16 | 16 |
| Grab handle | `--vs-color-outline` | `#D3D3DC` | `#FFFFFF4C` (white@30) |
| Handle radius | `--vs-radius-full` | 9999 | 9999 |
| Footer divider | `--vs-color-outline` | `#D3D3DC` | white@30 |
| Title | `--t-subhead` **Bold** (18/700) on `--vs-color-on-surface` | `#04092C` | `#FFFFFF` |
| Header-group bg (contact-sheet demo only) | `--vs-color-surface-container` (light) / `--vs-color-background` (dark) | `#EFEFF6` | `#04092C` |
| Action "Next" (variant 2) | `--t-body-size` + **`--t-body-w-med`** (16/500) on `--vs-color-primary` | Cobalt-450 | Cobalt-400 |
| Tab label (variant 4) | canonical Tabs (`components-tabs.md`): `--t-minor-size` (14); inactive `--vs-color-on-surface-3` + `--t-w-regular`, active `--vs-color-primary` + `--t-w-bold` + 2px Cobalt indicator | — | — |
| Filter row icon + label (variant 5) | **`--t-body-w-med`** (16/500) on `--vs-color-primary` (Cobalt — source `#312784` → rebrand) | Cobalt-450 | Cobalt-400 |
| Marketplace label (variant 6) | `--t-minor-size` + `--t-minor-w-med` (14/500) on `--vs-color-on-surface` | `#04092C` | `#FFFFFF` |
| Marketplace MLB logo (variant 6) | **brand asset — own hexes, theme-independent** (`#FFFFFF` / `#BC0022` / `#0A1E40`) | as-is | as-is |
| Marketplace sort control (variant 6) | `iconSort` + label, `--t-minor-w-med` on `--vs-color-primary` (Cobalt — source `#312784` → rebrand) | Cobalt-450 | Cobalt-400 |
| Close icon | `--vs-color-on-surface` | `#04092C` | `#FFFFFF` |
| Body text | `--t-body` on `--vs-color-on-surface` | `#04092C` | `#FFFFFF` |
| Terms caption | `--t-minor` on `--vs-color-on-surface-2` | `#474B5E` | white@70 |
| Terms link | `--vs-color-on-surface-2`, underline | `#474B5E` | white@70 |
| Scrim | `--vs-color-scrim` (via `vs-backdrop`) | navy@60 | black@70 |
| Z-index | `--vs-z-sheet` (`elevation-tokens.md`) | 6050 | 6050 |
| Enter | `--vs-duration-slow` / `--vs-ease-entrance` | 340ms · `cubic-bezier(0,0,0,1)` | — |
| Exit | `--vs-duration-fast` / `--vs-ease-exit` | 130ms · `cubic-bezier(.3,0,1,1)` | — |
| Side padding | `--vs-space-lg` | 16 | 16 |
| Header/footer vertical pad | `--vs-space-lg` / `--vs-space-md` | 16 / 12 | — |

> **Handle color (flag).** The contract names `--vs-color-outline` and that is what ships here. The standalone source handle paints `#474B5E` (= `--vs-color-on-surface-2`, gray-500), while the in-frame modal sources paint it `#04092C @ 50%`. Three different source values; `--vs-color-outline` (#D3D3DC) is the lightest. If the lighter handle reads too faint in review, switch to `--vs-color-on-surface-2` to match the standalone-handle pixel. Open question for Vince.

## 4. Variants & modifiers

### 4.1 Posture × footer matrix

Two independent axes — **height posture** × **footer presence**:

| Variant | Class | Sheet height | Footer | When to choose it |
|---|---|---|---|---|
| Half-sheet, no footer | `.vs-sheet--partial` | **384px** (fixed) | — | Brief detail, simple pickers, menus |
| Half-sheet + footer | `.vs-sheet--partial` + `.vs-sheet__footer` | **384px** (fixed) | yes | Compact confirm w/ terms (checkout micro-step) |
| Full-screen, no footer | `.vs-sheet--full` | **fill − notch (≈768)** | — | Long filter/option lists, scrollable detail |
| Full-screen + footer | `.vs-sheet--full` + `.vs-sheet__footer` | **fill − notch (≈768)** | yes | Long flow ending in a primary commit + terms |

The **sheet** height is fixed by posture (384 / fill-minus-notch); the **body** flexes to fill whatever the header and optional footer leave, and scrolls internally on overflow. The footer is the same composition in both postures. The contact-sheet demo shows the **half-sheet (no footer, holding a Radio-group picker)** and the **full-screen sheet (with footer, holding a scrolling Event-List)** as the two representative ends of the matrix — demonstrating the body as a composition slot, not a text box.

### 4.2 Header system (6 variants — ordered 1→6)

The header band sits **directly under the grab handle** and adapts to the sheet's job. All six share `.vs-sheet__header` (flex/grid row, 16px side inset, `--t-subhead` **Bold** title where a title is present) and **compose existing primitives** — they never restyle them locally.

| # | Variant | Class | Layout | Composes | When to choose it |
|---|---|---|---|---|---|
| 1 | **Title + Close** | `.vs-sheet__header` (base) | Title **left** · close ✕ **right** (`space-between`) | `vs-icon-btn vs-icon-btn--text` (close X) | Default — a titled sheet dismissed in place |
| 2 | **Back + Title + Action ("Next")** | `.vs-sheet__header--centered` | Back chevron **left** · title **centered** · text action **right** | `vs-icon-btn vs-icon-btn--text` (back) · `.vs-sheet__action` header text-link (Body **Medium**, Cobalt) | Multi-step flow with a forward commit |
| 3 | **Back + Title** | `.vs-sheet__header--centered` (no `.vs-sheet__action`) | Back chevron **left** · title **centered** · empty trailing slot | `vs-icon-btn vs-icon-btn--text` (back) | Multi-step flow, no trailing action |
| 4 | **Tabs** | `.vs-sheet__header--tabs` | In-sheet tab strip, equal-width tabs, full-width hairline baseline + active underline | **Canonical in-page Tabs** (`.vs-tabs.vs-tabs--equal` + `.vs-tab-item`, see `components-tabs.md`); header is just the inset + baseline wrapper | Sort/section switching inside the sheet |
| 5 | **Filter row** | `.vs-sheet__header--filter` | Leading-icon + label items (calendar "Any Dates", pin "Any Location"), **full-width, anchored to the edges** (`space-between`) | **Dedicated layout** — `.vs-sheet__filter` items (NOT chips). Reuses the icon set + Cobalt ink only. | Filter entry points atop sheet content |
| 6 | **Marketplace** (NEW) | `.vs-sheet__header--marketplace` | **left:** MLB logo + "Authorized Marketplace" label · **right:** sort control (sort icon + "Lowest Price"), pushed to the edges (`space-between`) | full-color **MLB logo** (inline brand asset, theme-independent) · **`iconSort`** + Cobalt `.vs-sheet__sort` toggle button | Partner-marketplace listing sheets |

**Shared rules — weights, corners, elevation (source-matched)**

- **Corners — top rounded, bottom squared.** Every header piece sits at the **top** of the sheet, so it rounds **top-left + top-right** at `--vs-radius-lg` (16) and squares **bottom-left + bottom-right** (0): `border-radius: var(--vs-radius-lg) var(--vs-radius-lg) 0 0`. (The assembled sheet carries the same top-rounded/bottom-square geometry — bottom flush to the viewport.)
- **No per-piece elevation.** Header pieces carry **no `box-shadow`** of their own. Elevation belongs to the **assembled sheet as a whole** (`--vs-elev-4` on `.vs-sheet`), not to the header in isolation. (The contact-sheet header-system samples used to add an `--vs-elev-2` lift per piece — removed.)
- **Title** is `--t-subhead` at its **Bold** weight — `--t-subhead-size` (18), `--t-subhead-w-bold` (700), `--t-subhead-lh`, `--t-subhead-ls-bold` — on `--vs-color-on-surface` (#04092C) in variants 1–3 (the title-bearing variants). Source: title "H" glyph cap-height **12.6px** (→ 18px subhead, not 20px heading) with a left-stem **2.916px** (stem/cap ratio **0.23** = Bold, not Medium). Variants 2 & 3 **center** it via a 3-slot grid (`40px 1fr 40px`) so it stays optically centered with or without a trailing action; the side slots reserve the icon-button width.
- **Close / Back** are the canonical **Icon Button** in its ghost/text treatment — `vs-icon-btn vs-icon-btn--text` (per the pinned interface). The X is the registry `iconClose`, rendered in the composed icon-button slot; the back glyph is a left chevron. `.vs-sheet__close` / `.vs-sheet__lead` only carry a negative margin to optically pull the ghost button to the 16px inset edge — no icon-button styling lives in this spec. Source ink `#04092C` → `--vs-color-on-surface`.

#### Variant 2 — the "Next" action → Body Medium (weight correction)

The trailing action (variant 2, "Next") must read **16px Medium** — Body Medium = `--t-body-size` (16) + `--t-body-w-med` (500). The real **Text button** does **not** render Body-Medium: `.vs-btn--text` carries no size of its own, and the size modifiers (`.vs-btn--lg/--md/--sm`) all resolve to their **Bold** weight (`--t-body-w-bold` etc.) — so `.vs-btn--text` would render 16px **Bold** (`--lg`) or 14px **Bold** (`--md`), never 16/500. The action is therefore styled as a **dedicated header text-link** (`.vs-sheet__action`) at **`--t-body-size` + `--t-body-w-med`** (16/500), Cobalt ink, with the Text-button's pressed-container tint (`--vs-color-primary-container`) on `:active` so it still reads as a real control. Source "Next" measures ~Medium at 16px (`--t-body` cap-height 11.2), Indigo `#312784` → rendered **Cobalt** (`--vs-color-primary`) per the rebrand.

#### Variant 4 — Tabs → RETARGETED to the canonical in-page Tabs primitive (June 2026)

The app now has a canonical in-page **Tabs** component (`components-tabs.md`), so the prior interim local strip (`.vs-sheet__tab`) has been **retired** and this header retargets to the real primitive — resolving the earlier flag.

- The header (`.vs-sheet__header--tabs`) is now a **thin wrapper**: it provides the sheet's 16px horizontal inset (`--vs-space-lg`) + the full-width baseline hairline (`box-shadow: inset 0 -1px 0 0 --vs-color-outline`, source #D3D3DC). It suppresses the nested strip's own baseline so the hairline stays full-width.
- Inside sits **`.vs-tabs.vs-tabs--equal`** with `.vs-tab-item` buttons — equal-width (`flex: 1 1 0`) so the sort tabs divide the sheet width, plus the shared sliding `.vs-tabs__indicator`.
- **Treatment now follows the canonical primitive**, which changes two things from the interim strip: inactive ink moves to source-faithful **`--vs-color-on-surface-3`** (#717488, was on-surface-2 #474B5E), and active goes **regular → bold** `--t-w-bold` (was medium/medium). Active stays Cobalt ink + 2px Cobalt indicator. *Confirm this canonical treatment for the sort strip — see `components-tabs.md` Open Question 4.*

#### Variant 5 — Filter row (dedicated layout — NOT a chip row) → medium labels (weight correction)

The filter row is a **dedicated `.vs-sheet__header--filter` layout**, rebuilt to match the source spec. It is **not** the Action chip (`vs-chip--action`): the source shows **no chip border** and **no dropdown chevron** — just a leading icon + label per item, both in the brand ink. Building it as a chip row added a border + chevron the source never shows, so this variant owns its own minimal markup.

- **No border, no chevron.** Each item (`.vs-sheet__filter`) is a borderless, transparent-background button — leading icon + label only. The chip's outline stroke and `.vs-chip__chevron` caret are both removed.
- **Layout — 24px inset, FULL-WIDTH edge-anchored** (Vince, July 7 2026 — full-width is canon). The row has **24px left/right padding** (`--vs-space-xl`). The `.vs-sheet__filters` group **fills the inset row** (`width: 100%`) with `justify-content: space-between`: the left item sits flush-left and the right item flush-right against the padded edges, and the **center gutter** holds the dynamic/flexible space (minimum `--vs-space-md`).
- **Type & icon size/color.** Labels + icons are **16px** (kept from the prior pass) now at **medium weight** — `--t-body-size` (16) + **`--t-body-w-med` (500)** (this pass: 400 → 500). Leading icons are 20px, `currentColor`, reusing the icon set (calendar + location pin). **Color decision:** the source filter icons + labels paint Indigo `#312784` (`--vs-indigo-500`); rendered **Cobalt** (`--vs-color-primary`) per the established Indigo→Cobalt rebrand — consistent with "Next" and the active tab (also `#312784` → Cobalt). **Flagged for Vince** (see Open Questions) — if Vince prefers these to read as on-surface navy instead of the interactive Cobalt, switch to `--vs-color-on-surface`.

#### Variant 6 — Marketplace header (NEW)

A partner-marketplace header for listing sheets: it identifies the official marketplace on the **left** and offers the sort control on the **right**, both pushed to the header's `--vs-space-lg` (16) insets via `space-between`.

**Anatomy**

```
        ──────                                              ← grab handle
┌────────────────────────────────────────────────────────┐
│  [MLB] Authorized Marketplace        ↑↓ Lowest Price     │  ← space-between row
└────────────────────────────────────────────────────────┘
   └ left group ┘                       └ sort control (button) ┘
```

- **Left group** (`.vs-sheet__market`) — the **MLB logo** (36×19) + the label **"Authorized Marketplace."** The logo is embedded **inline as a full-color brand asset** (`assets/logos/mlb-logo.svg`, viewBox `0 0 36 19`, paints its own white / `#BC0022` / `#0A1E40` brand hexes). It is **theme-independent — NOT `currentColor`** and is **never recolored** (the only place raw hex is permitted, because it is a logo asset; commented as such in CSS/markup). The label matches the source weight/size — **`--t-minor` (14) at medium weight `--t-minor-w-med` (500)** on `--vs-color-on-surface` (source ink `#474B5E` / on-surface gray; rendered on-surface so it theme-resolves to navy/white).
- **Right group** (`.vs-sheet__sort`) — an interactive **sort toggle** (`<button>` semantics) = `iconSort` (20px) + the label **"Lowest Price."** `iconSort` is the up/down double-arrow glyph (`assets/icons/iconSort.svg`, viewBox `0 0 24 24`, single path) embedded inline with its source `fill="#312784"` changed to **`currentColor`** so it inherits the control color. Label + icon render in **Cobalt `--vs-color-primary`** at **`--t-minor` (14) + `--t-minor-w-med` (500)** — source ink is Indigo `#312784` (`--vs-indigo-500`); **rendered Cobalt per the established Indigo→Cobalt rebrand** (consistent with "Next", the active tab, and the filter row). **Flagged** for Vince (see Open Questions).
- **Asset registration.** `iconSort` is registered as a system icon in `icons.md` (one row) — **`viewBox 0 0 24 24`, rendered at 20px** (an exception to the Body 20×20 default, noted in `icons.md`). The MLB logo is a **partner brand asset**, not a system icon — it lives under `assets/logos/` and is exempt from the `currentColor` rule.

## 5. States, behavior & motion

### 5.1 States

| State | Trigger | Behavior |
|---|---|---|
| At rest (closed) | no `--open` modifier | `transform: translateY(100%)` — off-screen below the viewport |
| Open | `.vs-sheet--open` added | `translateY(0)` over `--vs-duration-slow` (340ms) on `--vs-ease-entrance`; scrim fades in on the same curve |
| Closing | `.vs-sheet--closing` swapped in | `translateY(100%)` over `--vs-duration-fast` (130ms) on `--vs-ease-exit`, then removal |
| Reduced motion | `prefers-reduced-motion: reduce` | Transform tween dropped — sheet snaps in/out; scrim cross-fades on `--vs-duration-fast`. Position is a state, not an effect — it must still resolve. |

Interactive-state styling inside the sheet belongs to the composed primitives (Icon Button, Button, Tabs, Radio…); the sheet adds only `.vs-sheet__action:active` (pressed-container tint) and `.vs-sheet__link:hover`. Theme resolves via `[data-theme]` (Approach A) — never side-by-side markup.

### 5.2 Behavior

| Trigger | Result |
|---|---|
| Tap scrim (`vs-backdrop`) | Dismiss the sheet (unless host opts out via `data-dismiss-on-backdrop="false"`). |
| `Escape` key | Dismiss — keyboard equivalent of the outside-tap. |
| Close button (✕) | Dismiss — the primary keyboard/AT dismiss affordance. |
| Drag handle down | Drag-to-dismiss: dragging past ~40% of sheet height (or a fast downward flick regardless of distance) closes; releasing above 40% snaps back open. |
| Body scroll | Internal scroll within `.vs-sheet__body`; scroll-to-close engages only once content is scrolled to its top (prevents accidental dismiss mid-scroll). |
| Page scroll | Locked while open (`overflow:hidden` on `<body>`); page beneath is `inert` + `aria-hidden`. |

> **Drag-to-dismiss** is documented behavior; the contact-sheet demo is a **static stage** and does not implement the gesture. Production: pointer/touch handlers on `.vs-sheet__handle` (and the sheet top region) translate the sheet with the drag and decide close-vs-snap on release by distance + velocity.

### 5.3 Motion

The sheet **slides** on the Y axis; the scrim (`vs-backdrop`) cross-fades underneath.

- **Enter:** `transform: translateY(100%) → 0` over `--vs-duration-slow` (340ms) on `--vs-ease-entrance`. Sheets are the canonical "slow / continuity" surface — the longer duration gives the upward travel weight. The scrim fades in on the same curve so the dim and the surface arrive together.
- **Exit:** `transform: translateY(0) → 100%` over `--vs-duration-fast` (130ms) on `--vs-ease-exit`. Dismissal stays crisp — the sheet drops away quickly, scrim clears behind it.
- **Reduced motion:** `@media (prefers-reduced-motion: reduce)` drops the transform tween; the sheet snaps in/out and the scrim cross-fades on `--vs-duration-fast`.

All timing is token-bound — a future motion-system change is a one-place token redefinition, never a per-sheet rewrite.

## 6. Rules — do / don't

- **Body content — composition slot, not a text box.** `.vs-sheet__body` is an open slot: hosts **drop in whole existing components** — pickers (Radio/Checkbox groups from `components-inputs.md`), List Items (`components-list-items.md`), Cards, chips, forms, etc. — and **compose**, never restyle them. Content **top-anchors** (first/last child margins reset) and the slot **scrolls internally** when it overflows the posture height. The contact-sheet demos prove this: the half-sheet holds a labelled **Radio group**, the full-screen sheet a scrolling **Event-List**. The body owns only its own padding (`0` top, `--vs-space-lg` sides/bottom) and base type; everything inside is a reused component.
- **Backdrop** — the scrim is the shared `vs-backdrop` primitive (`components-backdrop.md`); this spec does **not** restyle it. Same `--vs-color-scrim`, same fade tokens, `aria-hidden`, scrim-tap + Escape dismiss. The sheet is the host overlay that raises above it at `--vs-z-sheet`.
- **Action button** — the real `.vs-btn .vs-btn--lg .vs-btn--contained` (`components-buttons.md`), stretched full-width inside the footer. The source button fills Indigo `#5D50CB`; rendered **Cobalt** per the primary-color rebrand (consistent with Dialog).
- **Close / Back (header)** — composes the canonical **Icon Button** primitive (`components-icon-button.md`) in its ghost/text treatment: `vs-icon-btn vs-icon-btn--text` (the pinned interface). The X glyph matches the Dialog; the back glyph is a left chevron. This spec adds **no** icon-button styling — only a negative margin on `.vs-sheet__close` / `.vs-sheet__lead` to pull the ghost button to the inset edge. (Previously a local `.vs-sheet__close`; retargeted to the shared primitive.)
- **Header action (variant 2)** — a **dedicated header text-link** (`.vs-sheet__action`) at **Body Medium** (`--t-body-size` + `--t-body-w-med`, 16/500), Cobalt ink, Text-button pressed-tint on `:active`. **NOT** `.vs-btn .vs-btn--text`: the Button primitive renders its label **Bold** at every size (`.vs-btn--lg` → 16 Bold, `.vs-btn--md` → 14 Bold), so it cannot produce the source's 16px Medium "Next". (Corrected — was `.vs-btn--text`.)
- **Filter row (variant 5)** — a **dedicated layout** (`.vs-sheet__header--filter` + `.vs-sheet__filter` items), **not** a chip row. The source shows no chip border + no dropdown chevron, so `vs-chip--action` was the wrong primitive here (it always renders both). This variant reuses only the **icon set** (calendar + location pin, `currentColor`) and the **Cobalt brand ink** — it does not reuse the Chip component. Labels at medium weight (`--t-body-w-med`). (Previously built on `vs-chip--action`; rebuilt to match source.)
- **Tabs (variant 4)** — **retargeted (June 2026)** to the canonical in-page Tabs primitive (`.vs-tabs.vs-tabs--equal` + `.vs-tab-item`, see `components-tabs.md`). The header is now a thin inset + baseline wrapper. This resolved the earlier "no canonical Tabs yet" flag; treatment now follows the canonical primitive (gray on-surface-3 inactive, **bold** Cobalt active). The interim local `.vs-sheet__tab` strip is retired — never reintroduce it.
- **Marketplace (variant 6, NEW)** — composes the **`iconSort`** system icon (`assets/icons/iconSort.svg`, registered in `icons.md`; source `fill="#312784"` → `currentColor`) inside a Cobalt sort toggle (`.vs-sheet__sort`), plus the **MLB partner logo** (`assets/logos/mlb-logo.svg`) embedded inline as a **full-color brand asset** (theme-independent, never recolored — the only sanctioned raw-hex in the sheet, because it is a logo). The label/sort type is `--t-minor` Medium (14/500). The sort ink is **Cobalt** per the Indigo→Cobalt rebrand (flagged).
- **When NOT to use this:** an interruptive confirm/decision that must block the flow → **Dialog** (`components-dialog.md`); a brief passive notice → Snackbar (`components-snackbar.md`). The sheet is for progressive secondary content, not interruptions.
- **Platform boundary:** this spec is app-only; the web equivalent is `components-overlays.md` → "Bottom Sheet" (other platform). Same `vs-sheet` namespace, same parts; **app top radius diverges** (16 vs web 24 — see §3.1 flag).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| `.vs-sheet__title` | The sheet's subject (shipped demos: "Delivery method", "Browse events") | Host screen supplies; `id` wired to `aria-labelledby` | Not established — no truncation rule recorded for the title (see findings) | Required — it labels the dialog for AT |
| `.vs-sheet__body` | Whole composed components (pickers, lists, forms, cards) | Composition slot — each dropped-in component follows its own spec. Performer imagery inside body content always resolves through `performer-images.md` (catalog-first; varied sets on dense layouts) — never a hardcoded URL | Internal scroll (`overflow-y: auto`) within the posture height; handle/header/footer stay pinned | Not established (a sheet opens to present content) |
| Footer action label | Primary commit (shipped demo: "Continue") | Host flow; footer present **only when an action is required** | Single-line full-width button | Omit the entire `.vs-sheet__footer` when no action |
| `.vs-sheet__terms` + `.vs-sheet__link` | Legal caption with inline links | Shipped copy: "By placing order, you agree to our sales terms and Reward Program terms. All sales are final and are in USD." Link targets vary by flow | Wraps naturally, centered | Ships with the footer; omitted with it |
| Tab labels (variant 4) | Sort/section names (shipped: "Best Price" · "Best Deal" · "Best Seats") | Count + behavior owned by `components-tabs.md` | Per the Tabs spec | — |
| Filter labels (variant 5) | Filter entry points (shipped: "Any Dates", "Any Location") | Host filter state | `white-space: nowrap` per item | — |
| Marketplace group (variant 6) | Label "Authorized Marketplace" + MLB logo | Only the MLB partner asset is established (see Open Question 10); logo is used **as-is, never recolored** | Label `nowrap` + `text-overflow: ellipsis` (`min-width: 0` on the group so the sort never gets pushed off-edge) | — |
| Sort label (variant 6) | The current sort order (shipped: "Lowest Price") | Sort toggle opens/cycles a sort order (`icons.md` `iconSort` row); `aria-label` mirrors it ("Sort: Lowest Price") | `white-space: nowrap`, `flex: none` | — |

**Never varies:** the 32×5 grab handle, the top-16/bottom-0 corner geometry, the posture heights (384 / fill-minus-notch), the close X and back-chevron glyphs, and the MLB logo artwork.

## 8. Copy & voice

- **Titles** ship in sentence case in the demos ("Delivery method", "Browse events"); the header-system samples use the placeholder "Header Title". No caps-variant token is applied — plain `--t-subhead` Bold.
- **Footer action** is a real Button → **Title Case** label (system button rule; shipped: "Continue").
- **Header action (variant 2):** a single short forward verb — shipped "Next" (Title Case single word).
- **Header labels** ship in Title Case: tabs "Best Price" / "Best Deal" / "Best Seats", filters "Any Dates" / "Any Location", marketplace "Authorized Marketplace", sort "Lowest Price".
- **Terms caption** is fixed legal copy — factual and neutral, never celebratory: "By placing order, you agree to our sales terms and Reward Program terms. All sales are final and are in USD."
- Generated copy follows `brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know). Connotation for sheet copy: **quick and utilitarian** — the sheet is a progressive-disclosure surface; keep titles and actions short, functional, in-the-know, never salesy.

## 9. Reference markup & CSS

### 9.1 Reference markup — assembled sheet

```html
<!-- Scrim sits below the sheet in the z-stack -->
<div class="vs-backdrop vs-backdrop--visible" aria-hidden="true" data-host="sheet-1"></div>

<div class="vs-sheet vs-sheet--full vs-sheet--open"
     role="dialog" aria-modal="true" aria-labelledby="sheet-1-title">
  <div class="vs-sheet__handle" role="separator" aria-orientation="horizontal" aria-hidden="true"></div>

  <!-- Variant 1 — Title + Close (composes vs-icon-btn--text) -->
  <header class="vs-sheet__header">
    <h2 class="vs-sheet__title" id="sheet-1-title">Header Title</h2>
    <button class="vs-icon-btn vs-icon-btn--text vs-sheet__close" aria-label="Close">
      <svg viewBox="0 0 30 30" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><!-- iconClose — inlined complete --><path d="M6.35195 7.92148C5.91133 7.48086 5.91133 6.76836 6.35195 6.33242C6.79258 5.89648 7.50508 5.8918 7.94102 6.33242L15.0191 13.4105L22.0973 6.33242C22.5379 5.8918 23.2504 5.8918 23.6863 6.33242C24.1223 6.77305 24.127 7.48555 23.6863 7.92148L16.6082 14.9996L23.6863 22.0777C24.127 22.5184 24.127 23.2309 23.6863 23.6668C23.2457 24.1027 22.5332 24.1074 22.0973 23.6668L15.0191 16.5887L7.94102 23.6668C7.50039 24.1074 6.78789 24.1074 6.35195 23.6668C5.91602 23.2262 5.91133 22.5137 6.35195 22.0777L13.4301 14.9996L6.35195 7.92148Z" fill="currentColor"/></svg>
    </button>
  </header>

  <div class="vs-sheet__body">
    <!-- COMPOSITION SLOT — drop in whole components (Radio group, Event List, forms, cards…) -->
  </div>

  <!-- Optional pinned footer -->
  <footer class="vs-sheet__footer">
    <button class="vs-btn vs-btn--lg vs-btn--contained">Label</button>
    <p class="vs-sheet__terms">
      By placing order, you agree to our
      <a class="vs-sheet__link" href="#">sales terms</a> and
      <a class="vs-sheet__link" href="#">Reward Program terms</a>.
      All sales are final and are in USD.
    </p>
  </footer>
</div>
```

For the half-sheet posture, swap `vs-sheet--full` for `vs-sheet--partial` (and drop the footer if no action is required) — see the §4.1 matrix.

### 9.2 Header variants (swap the `<header>` block — ordered 1→6)

```html
<!-- Variant 1 — Title + Close (the base .vs-sheet__header shown above) -->

<!-- Variant 2 — Back + centered Title + text action ("Next" = Body Medium).
     The action is a dedicated header text-link (.vs-sheet__action) at 16/500 —
     NOT .vs-btn--text (a Button primitive: button box + size modifier). Cobalt ink + pressed-tint on :active. -->
<header class="vs-sheet__header vs-sheet__header--centered">
  <span class="vs-sheet__lead">
    <button class="vs-icon-btn vs-icon-btn--text" aria-label="Back">
      <svg viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><!-- iconArrowLeft — inlined complete --><path d="M5.17 16.87C4.935 16.64 4.8 16.33 4.8 16C4.8 15.67 4.935 15.36 5.17 15.13L13.97 6.73001C14.45 6.27001 15.21 6.29001 15.665 6.77001C16.12 7.25001 16.105 8.01001 15.625 8.46501L8.995 14.8H26C26.665 14.8 27.2 15.335 27.2 16C27.2 16.665 26.665 17.2 26 17.2H8.995L15.63 23.53C16.11 23.99 16.125 24.745 15.67 25.225C15.215 25.705 14.455 25.72 13.975 25.265L5.175 16.865L5.17 16.87Z" fill="currentColor"/></svg>
    </button>
  </span>
  <h2 class="vs-sheet__title" id="sheet-2-title">Header Title</h2>
  <button class="vs-sheet__action" type="button">Next</button>
</header>

<!-- Variant 3 — Back + centered Title (no trailing action; slot 3 stays empty) -->
<header class="vs-sheet__header vs-sheet__header--centered">
  <span class="vs-sheet__lead">
    <button class="vs-icon-btn vs-icon-btn--text" aria-label="Back">
      <svg viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><!-- iconArrowLeft — inlined complete --><path d="M5.17 16.87C4.935 16.64 4.8 16.33 4.8 16C4.8 15.67 4.935 15.36 5.17 15.13L13.97 6.73001C14.45 6.27001 15.21 6.29001 15.665 6.77001C16.12 7.25001 16.105 8.01001 15.625 8.46501L8.995 14.8H26C26.665 14.8 27.2 15.335 27.2 16C27.2 16.665 26.665 17.2 26 17.2H8.995L15.63 23.53C16.11 23.99 16.125 24.745 15.67 25.225C15.215 25.705 14.455 25.72 13.975 25.265L5.175 16.865L5.17 16.87Z" fill="currentColor"/></svg>
    </button>
  </span>
  <h2 class="vs-sheet__title" id="sheet-3-title">Header Title</h2>
</header>

<!-- Variant 4 — Tabs: canonical in-page Tabs primitive, equal-width (see components-tabs.md) -->
<header class="vs-sheet__header vs-sheet__header--tabs">
  <div class="vs-tabs vs-tabs--equal" role="tablist" aria-label="Listing sort">
    <button class="vs-tab-item" role="tab" aria-selected="true"><span class="vs-tab-item__label" data-label="Best Price">Best Price</span></button>
    <button class="vs-tab-item" role="tab" aria-selected="false"><span class="vs-tab-item__label" data-label="Best Deal">Best Deal</span></button>
    <button class="vs-tab-item" role="tab" aria-selected="false"><span class="vs-tab-item__label" data-label="Best Seats">Best Seats</span></button>
    <span class="vs-tabs__indicator" aria-hidden="true"></span>
  </div>
</header>

<!-- Variant 5 — Filter row (dedicated layout; NO chip, NO border, NO chevron; medium labels).
     24px L/R inset on the header; the filters group fills the row (width:100%) and the
     items anchor to the edges via space-between (full-width is canon — Vince, July 7 2026).
     Glyphs = registry icons (iconCalendar + iconLocationDot), inlined complete (registry-swap July 2026). -->
<header class="vs-sheet__header vs-sheet__header--filter">
  <div class="vs-sheet__filters">
    <button class="vs-sheet__filter" type="button">
      <svg class="vs-sheet__filter-icon" viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><!-- iconCalendar — inlined complete --><path fill-rule="evenodd" clip-rule="evenodd" d="M7.96831 6.57143C7.96831 6.88702 7.71247 7.14286 7.39688 7.14286C7.08129 7.14286 6.82545 6.88702 6.82545 6.57143V5.85713H5.49212C5.17653 5.85713 4.92069 6.11296 4.92069 6.42856V8.14286H15.2064V6.42856C15.2064 6.11296 14.9506 5.85713 14.635 5.85713H13.3016V6.57143C13.3016 6.88702 13.0458 7.14286 12.7302 7.14286C12.4146 7.14286 12.1588 6.88702 12.1588 6.57143V5.85713H7.96831V6.57143ZM12.1588 4.71429H7.96831V3.57143C7.96831 3.25584 7.71247 3 7.39688 3C7.08129 3 6.82545 3.25584 6.82545 3.57143V4.71429H5.49212C4.54534 4.71429 3.77783 5.4818 3.77783 6.42857V8.71429V15.2857C3.77783 16.2325 4.54534 17 5.49212 17H14.635C15.5817 17 16.3493 16.2325 16.3493 15.2857V8.71429V6.42857C16.3493 5.4818 15.5817 4.71429 14.635 4.71429H13.3016V3.57143C13.3016 3.25584 13.0458 3 12.7302 3C12.4146 3 12.1588 3.25584 12.1588 3.57143V4.71429ZM4.92069 9.28571V15.2857C4.92069 15.6013 5.17653 15.8571 5.49212 15.8571H14.635C14.9506 15.8571 15.2064 15.6013 15.2064 15.2857V9.28571H4.92069Z" fill="currentColor"/></svg>
      <span>Any Dates</span>
    </button>
    <button class="vs-sheet__filter" type="button">
      <svg class="vs-sheet__filter-icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><!-- iconLocationDot — inlined complete --><path d="M17.625 9.52588C17.625 6.42041 15.1055 3.90088 12 3.90088C8.89453 3.90088 6.375 6.42041 6.375 9.52588C6.375 10.0103 6.55078 10.7603 6.97266 11.7603C7.38281 12.729 7.96484 13.7993 8.63281 14.8813C9.74609 16.686 11.0352 18.4282 12 19.6704C12.9688 18.4282 14.2578 16.686 15.3672 14.8813C16.0352 13.7993 16.6172 12.729 17.0273 11.7603C17.4492 10.7603 17.625 10.0103 17.625 9.52588ZM19.5 9.52588C19.5 12.9399 14.9297 19.0181 12.9258 21.5259C12.4453 22.1235 11.5547 22.1235 11.0742 21.5259C9.07031 19.0181 4.5 12.9399 4.5 9.52588C4.5 5.38525 7.85938 2.02588 12 2.02588C16.1406 2.02588 19.5 5.38525 19.5 9.52588ZM13.25 9.52588C13.25 9.19436 13.1183 8.87642 12.8839 8.642C12.6495 8.40758 12.3315 8.27588 12 8.27588C11.6685 8.27588 11.3505 8.40758 11.1161 8.642C10.8817 8.87642 10.75 9.19436 10.75 9.52588C10.75 9.8574 10.8817 10.1753 11.1161 10.4098C11.3505 10.6442 11.6685 10.7759 12 10.7759C12.3315 10.7759 12.6495 10.6442 12.8839 10.4098C13.1183 10.1753 13.25 9.8574 13.25 9.52588ZM8.875 9.52588C8.875 8.69708 9.20424 7.90222 9.79029 7.31617C10.3763 6.73012 11.1712 6.40088 12 6.40088C12.8288 6.40088 13.6237 6.73012 14.2097 7.31617C14.7958 7.90222 15.125 8.69708 15.125 9.52588C15.125 10.3547 14.7958 11.1495 14.2097 11.7356C13.6237 12.3216 12.8288 12.6509 12 12.6509C11.1712 12.6509 10.3763 12.3216 9.79029 11.7356C9.20424 11.1495 8.875 10.3547 8.875 9.52588Z" fill="currentColor"/></svg>
      <span>Any Location</span>
    </button>
  </div>
</header>

<!-- Variant 6 — Marketplace (NEW). Left = full-color MLB logo + label;
     right = sort toggle (iconSort + "Lowest Price", Cobalt). space-between.
     The MLB logo is an inline brand asset (own hexes, theme-independent, NOT currentColor)
     embedded AS-IS from assets/logos/mlb-logo.svg.
     iconSort's source fill #312784 is changed to currentColor so it inherits Cobalt. -->
<header class="vs-sheet__header vs-sheet__header--marketplace">
  <div class="vs-sheet__market">
    <!-- MLB logo — FULL-COLOR brand asset embedded AS-IS. Brand hexes
         (#FFFFFF / #BC0022 / #0A1E40) are intentional logo colors,
         theme-independent, NEVER recolored / never currentColor. -->
    <svg class="vs-sheet__market-logo" width="36" height="19" viewBox="0 0 36 19" fill="none" aria-hidden="true">
      <g clip-path="url(#mlb_clip)">
        <path d="M32.2337 0L2.93181 0.000387941C2.14858 0.000387941 1.41084 0.300124 0.854614 0.844323C0.301144 1.39569 0 2.13611 0 2.93565V16.0123C0 16.8125 0.302084 17.5519 0.850571 18.0944C1.40772 18.6485 2.14756 18.9548 2.93186 18.9548L32.2337 18.9558C33.8472 18.9558 35.1597 17.6348 35.1597 16.0113V2.93455C35.1597 2.13954 34.8553 1.39894 34.3026 0.849183C33.7481 0.300838 33.0141 0 32.2337 0Z" fill="white"/>
        <path d="M34.13 2.93454C34.13 2.42784 33.9373 1.93824 33.5765 1.57936C33.2149 1.22173 32.7333 1.02972 32.2338 1.02972H24.0432L28.7415 8.88141L29.1757 8.93615L29.4376 9.29444V9.6296L29.7345 9.69096L30.0051 10.0644V10.387L30.3132 10.4412L30.622 10.779V11.5186C30.622 11.5186 31.2857 12.1269 31.8736 12.3579C32.2892 12.5182 32.3335 13.1767 32.5835 13.5343C32.8956 14.0496 33.3251 14.2555 33.2334 14.5451C33.0236 15.3171 32.2338 16.6163 31.4988 16.679H28.5898V17.926H32.2338C33.2835 17.926 34.13 17.0689 34.13 16.0113V2.93454Z" fill="#BC0022"/>
        <path d="M14.0948 16.6911H12.6848C12.6723 13.1737 13.8724 11.2266 15.2989 10.8407C15.4942 10.805 15.4005 9.84369 15.1531 9.55138C15.1531 9.55138 14.4616 9.56194 14.3164 9.54213C14.1357 9.49268 14.2611 9.29403 14.2611 9.29403L14.9281 7.86821L14.8371 7.47831H12.386L14.4115 6.06299C14.5058 2.32716 18.3359 2.03623 20.6451 3.5808C22.0162 4.48936 22.123 6.28865 22.0162 7.5337C21.9984 7.61419 21.6599 7.56073 21.6599 7.56073C21.6599 7.56073 21.427 8.92459 22.036 8.92459H24.7305C25.8297 8.88106 26.8881 9.62395 26.8881 9.62395L27.1474 8.68243L21.2462 1.03003H2.93186C2.42513 1.03003 1.94022 1.22263 1.5747 1.58031C1.21577 1.93789 1.02966 2.42878 1.02966 2.93554V16.0122C1.02966 16.5242 1.21577 17.0072 1.5747 17.3622C1.94022 17.7257 2.42513 17.925 2.93186 17.925H14.8199C14.5296 17.4242 14.1964 16.8567 14.0948 16.6911Z" fill="#0A1E40"/>
        <path d="M3.66638 13.9167C3.66638 13.2059 4.23645 12.6234 4.95698 12.6141C5.68335 12.6141 6.26994 13.2 6.26994 13.9167C6.26994 14.6368 5.68335 15.2186 4.95698 15.2186C4.23645 15.2239 3.66638 14.6368 3.66638 13.9167Z" fill="white"/>
        <path d="M35.7336 18.3456C35.7336 18.1987 35.6459 18.1774 35.5204 18.1774H35.252V18.7244H35.3682V18.5069H35.462L35.5884 18.7244H35.7176L35.5869 18.5069C35.6809 18.5004 35.7336 18.4469 35.7336 18.3456ZM35.5221 18.4083H35.3682V18.2748H35.4958C35.5507 18.2748 35.619 18.2748 35.619 18.3356C35.619 18.3941 35.5869 18.4083 35.5221 18.4083Z" fill="#BC0022"/>
        <path d="M35.473 17.9251C35.1811 17.9251 34.9497 18.1586 34.9497 18.4557C34.9497 18.745 35.1811 18.9816 35.473 18.9816C35.7665 18.9816 36 18.745 36 18.4557C36 18.1586 35.7665 17.9251 35.473 17.9251ZM35.473 18.8665C35.2494 18.8665 35.0665 18.6895 35.0665 18.4557C35.0665 18.2174 35.2494 18.0406 35.473 18.0406C35.699 18.0406 35.8858 18.2174 35.8858 18.4557C35.8858 18.6895 35.699 18.8665 35.473 18.8665Z" fill="#BC0022"/>
      </g>
      <defs>
        <clipPath id="mlb_clip"><rect width="36" height="18.9816" fill="white"/></clipPath>
      </defs>
    </svg>
    <span class="vs-sheet__market-label">Authorized Marketplace</span>
  </div>
  <button class="vs-sheet__sort" type="button" aria-label="Sort: Lowest Price">
    <!-- iconSort — source fill #312784 changed to currentColor so it inherits the Cobalt control ink -->
    <svg class="vs-sheet__sort-icon" width="20" height="20" viewBox="0 0 24 24" fill="none" aria-hidden="true">
      <path d="M17.6484 14.836C17.8688 14.6157 17.8688 14.2594 17.6484 14.0415C17.4281 13.8235 17.0719 13.8212 16.8539 14.0415L15.5649 15.3305L15.5625 7.31257C15.5625 7.00085 15.3117 6.75007 15 6.75007C14.6883 6.75007 14.4375 7.00085 14.4375 7.31257V15.3305L13.1484 14.0415C12.9281 13.8212 12.5719 13.8212 12.3539 14.0415C12.1359 14.2618 12.1336 14.618 12.3539 14.836L14.6039 17.086C14.8242 17.3063 15.1805 17.3063 15.3984 17.086L17.6484 14.836ZM9.39845 6.91414C9.17814 6.69382 8.82189 6.69382 8.60392 6.91414L6.35157 9.16414C6.13126 9.38445 6.13126 9.7407 6.35157 9.95867C6.57189 10.1766 6.92814 10.179 7.14611 9.95867L8.43517 8.6696L8.43751 16.6876C8.43751 16.9993 8.68829 17.2501 9.00001 17.2501C9.31173 17.2501 9.56251 16.9993 9.56251 16.6876V8.6696L10.8516 9.95867C11.0719 10.179 11.4281 10.179 11.6461 9.95867C11.8641 9.73835 11.8664 9.3821 11.6461 9.16414L9.39845 6.91414Z" fill="currentColor"/>
    </svg>
    <span>Lowest Price</span>
  </button>
</header>
```

### 9.3 CSS (production)

```css
/* Production: fixed, anchored to the viewport bottom, above its backdrop.
   In the contact-sheet demo this is scoped to a static .vs-sheet-stage
   (position: relative) so it renders inline instead of covering the page. */
.vs-sheet {
  position: fixed;
  left: 0; right: 0; bottom: 0;
  z-index: var(--vs-z-sheet);                 /* 6050 — above sticky nav, over its backdrop */
  display: flex;
  flex-direction: column;
  width: 100%;
  background-color: var(--vs-color-surface-bright);
  /* Top corners rounded (16); bottom corners squared (0) — flush to viewport bottom. */
  border-radius: var(--vs-radius-lg) var(--vs-radius-lg) 0 0;
  box-shadow: var(--vs-elev-4);                /* elevation on the assembled sheet, not its parts */
  transform: translateY(100%);                 /* off-screen at rest */
  overflow: hidden;
}
/* Posture heights (component-locked — no space token reaches this scale;
   both snap to the 8px grid: 384 = 48×8, 768 = 96×8). The sheet is
   overflow:hidden + flex column, so the body (flex:1; overflow-y:auto)
   scrolls when content exceeds the posture height. */
.vs-sheet--partial { height: 384px; }                 /* half-sheet — DEFAULT posture */
.vs-sheet--full    {
  /* Full-screen: fills the viewport down to just below the top notch /
     status bar. On the 375×812 reference device → 768 (812 − 44 safe-area).
     No cap — taller devices fill more. */
  height: calc(100dvh - env(safe-area-inset-top, 44px));
}

.vs-sheet--open {
  transform: translateY(0);
  transition: transform var(--vs-duration-slow) var(--vs-ease-entrance);
}
.vs-sheet--closing {
  transform: translateY(100%);
  transition: transform var(--vs-duration-fast) var(--vs-ease-exit);
}

/* Grab handle — 32×5 pill, centered, in its own top zone */
.vs-sheet__handle {
  flex: none;
  width: 32px; height: 5px;                    /* component-locked geometry (source 32×5) */
  margin: var(--vs-space-sm) auto;             /* 8px above + below, centered */
  border-radius: var(--vs-radius-full);
  background-color: var(--vs-color-outline);
}

/* ── Header system — 6 variants (ordered 1→6), all under the grab handle ──
   Composes vs-icon-btn (close/back). Action "Next" (variant 2) is a
   dedicated .vs-sheet__action text-link at Body Medium — NOT .vs-btn--text
   (a Button primitive: button box + size modifier). Filter row (variant 5) + Marketplace (variant 6) are
   dedicated layouts — NOT chip rows. No icon-button styling lives here.
   Header pieces round only their TOP corners and carry NO box-shadow
   (elevation belongs to the assembled .vs-sheet). */

/* Base (variant 1) — title left + trailing close X. No bottom rule. */
.vs-sheet__header {
  flex: none;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--vs-space-md);
  padding: var(--vs-space-sm) var(--vs-space-lg) var(--vs-space-md);
}
/* Title — source 18px (cap-height 12.6) Bold (stem ratio 0.23):
   subhead role at its BOLD weight variant. Same in every variant. */
.vs-sheet__title {
  font-family: var(--t-family);
  font-size: var(--t-subhead-size);          /* 18 */
  font-weight: var(--t-subhead-w-bold);      /* 700 — source title reads Bold */
  line-height: var(--t-subhead-lh);
  letter-spacing: var(--t-subhead-ls-bold);
  color: var(--vs-color-on-surface);
  margin: 0;
}

/* Variants 2/3 — back + centered title (+ optional action).
   3-slot grid keeps the title optically centered either way. */
.vs-sheet__header--centered {
  display: grid;
  grid-template-columns: 40px 1fr 40px;        /* icon-btn default size = 40 */
  align-items: center;
  gap: var(--vs-space-md);
}
.vs-sheet__header--centered .vs-sheet__title { grid-column: 2; text-align: center; }
.vs-sheet__header--centered .vs-sheet__lead   { grid-column: 1; justify-self: start; }
.vs-sheet__header--centered .vs-sheet__action { grid-column: 3; justify-self: end; white-space: nowrap; }

/* Variant 4 — header is a thin wrapper around the canonical in-page Tabs
   primitive (.vs-tabs.vs-tabs--equal + .vs-tab-item — see components-tabs.md).
   The wrapper supplies the 16px inset + the full-width baseline; the nested
   strip's own baseline is suppressed so the hairline stays full-width. */
.vs-sheet__header--tabs {
  padding: var(--vs-space-sm) var(--vs-space-lg) 0;
  box-shadow: inset 0 -1px 0 0 var(--vs-color-outline);   /* full-width baseline (#D3D3DC) */
}
.vs-sheet__header--tabs .vs-tabs { box-shadow: none; }

/* Variant 5 — Filter row: DEDICATED layout (not a chip row).
   No chip border, no chevron; 24px L/R inset; the two items anchor
   to the EDGES — full-width, space-between (full-width is canon —
   Vince, July 7 2026). Ink = Cobalt (source #312784 → rebrand). */
.vs-sheet__header--filter {
  display: flex;
  align-items: center;
  padding: var(--vs-space-md) var(--vs-space-xl);   /* 24px L/R inset (--vs-space-xl) */
  gap: 0;
}
/* The two items anchor to the edges: left label flush-left, right label
   flush-right; the CENTER GUTTER holds the dynamic/flexible space. */
.vs-sheet__filters {
  display: flex;
  align-items: center;
  justify-content: space-between;                   /* left item left · right item right · dynamic center gutter */
  width: 100%;                                      /* fill the 24px-inset row so items reach the padded edges */
  gap: var(--vs-space-md);                          /* minimum center gutter; space-between expands it */
}
.vs-sheet__filter {
  display: inline-flex;
  align-items: center;
  gap: var(--vs-space-sm);
  appearance: none; border: 0; background: transparent; padding: 0;
  font-family: var(--t-family);
  font-size: var(--t-body-size);               /* 16 */
  font-weight: var(--t-body-w-med);            /* 500 — medium label */
  line-height: var(--t-body-lh);
  letter-spacing: var(--t-body-ls);
  color: var(--vs-color-primary);              /* Cobalt (source #312784 → rebrand) */
  cursor: pointer;
  white-space: nowrap;
}
.vs-sheet__filter-icon { width: 20px; height: 20px; flex: none; color: currentColor; }

/* Variant 2 — Action "Next": dedicated header text-link at BODY MEDIUM (16/500).
   NOT .vs-btn--text (a Button primitive — button box + size modifier at every size). Cobalt ink + Text-button
   pressed-tint on :active so it still reads as a real control. */
.vs-sheet__action {
  grid-column: 3; justify-self: end;
  appearance: none; border: 0; background: transparent;
  padding: var(--vs-space-sm);                 /* 8 — matches the Text-button inset */
  border-radius: var(--vs-radius-xs);
  font-family: var(--t-family);
  font-size: var(--t-body-size);               /* 16 */
  font-weight: var(--t-body-w-med);            /* 500 — Body Medium (source "Next") */
  line-height: var(--t-body-lh);
  letter-spacing: var(--t-body-ls);
  color: var(--vs-color-primary);              /* Cobalt (source #312784 → rebrand) */
  cursor: pointer; white-space: nowrap;
  transition: background-color var(--vs-duration-fast) var(--vs-ease-standard);
}
.vs-sheet__action:active { background: var(--vs-color-primary-container); }

/* Variant 6 — Marketplace header: left logo + label / right sort toggle, edges via space-between. */
.vs-sheet__header--marketplace {
  display: flex; align-items: center; justify-content: space-between;
  gap: var(--vs-space-md);
  padding: var(--vs-space-md) var(--vs-space-lg);   /* 16 L/R inset */
}
.vs-sheet__market {
  display: inline-flex; align-items: center; gap: var(--vs-space-sm);
  min-width: 0;
}
/* MLB logo — full-color brand asset, theme-independent (NOT currentColor); never recolored. */
.vs-sheet__market-logo { width: 36px; height: 19px; flex: none; display: block; }
.vs-sheet__market-label {
  font-family: var(--t-family);
  font-size: var(--t-minor-size);              /* 14 */
  font-weight: var(--t-minor-w-med);           /* 500 */
  line-height: var(--t-minor-lh);
  color: var(--vs-color-on-surface);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
/* Sort control — interactive toggle: iconSort + label, Cobalt (source #312784 → rebrand). */
.vs-sheet__sort {
  display: inline-flex; align-items: center; gap: var(--vs-space-xs);
  appearance: none; border: 0; background: transparent; padding: 0;
  font-family: var(--t-family);
  font-size: var(--t-minor-size);              /* 14 */
  font-weight: var(--t-minor-w-med);           /* 500 */
  line-height: var(--t-minor-lh);
  color: var(--vs-color-primary);              /* Cobalt */
  cursor: pointer; white-space: nowrap; flex: none;
}
.vs-sheet__sort-icon { width: 20px; height: 20px; flex: none; color: currentColor; }
.vs-sheet__sort:active { color: var(--vs-color-primary); }
.vs-sheet__sort:focus-visible {
  outline: 2px solid var(--vs-color-primary); outline-offset: 2px;
  border-radius: var(--vs-radius-xs);
}

/* Close / Back — composes vs-icon-btn vs-icon-btn--text (the X/back
   glyph + state layer are owned by the Icon Button primitive).
   These rules only optically pull the ghost button to the inset edge. */
.vs-sheet__close { margin-inline-end: calc(var(--vs-space-sm) * -1); }
.vs-sheet__header--centered .vs-sheet__lead .vs-icon-btn {
  margin-inline-start: calc(var(--vs-space-sm) * -1);
}

/* Body — the only scrolling region. Dynamic content slot: whatever is
   placed inside TOP-anchors to the body's top edge. */
.vs-sheet__body {
  flex: 1 1 auto;
  overflow-y: auto;
  padding: 0 var(--vs-space-lg) var(--vs-space-lg);
  color: var(--vs-color-on-surface);
  font-family: var(--t-family);
  font-size: var(--t-body-size);
  font-weight: var(--t-body-w);
  line-height: var(--t-body-lh);
}
/* Reset the first/last child's outer margins so a leading <p>/<h*>/list/form
   doesn't inject its UA-default margin. The body is an overflow BFC, so that
   margin would NOT collapse — it would widen the header→content gap. With it
   reset, content sits flush at the top and the header's --vs-space-md (12)
   bottom padding is the single, intentional header→body gap. */
.vs-sheet__body > :first-child { margin-top: 0; }
.vs-sheet__body > :last-child  { margin-bottom: 0; }

/* Footer — pinned, divider on top, holds action + terms */
.vs-sheet__footer {
  flex: none;
  border-top: 1px solid var(--vs-color-outline);
  padding: var(--vs-space-lg);
  display: flex;
  flex-direction: column;
  gap: var(--vs-space-md);
}
.vs-sheet__footer .vs-btn { width: 100%; }     /* full-width primary action */

.vs-sheet__terms {
  margin: 0;
  text-align: center;
  font-family: var(--t-family);
  font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w);
  line-height: var(--t-minor-lh);
  color: var(--vs-color-on-surface-2);
}
.vs-sheet__link {
  color: inherit;
  text-decoration: underline;
}
.vs-sheet__link:hover { color: var(--vs-color-on-surface); }

@media (prefers-reduced-motion: reduce) {
  .vs-sheet--open, .vs-sheet--closing { transition: none; }
}
```

### 9.4 Dark theme

Surface and outlines are theme-resolved; only the surface token swaps (bright→`--vs-color-surface` so the sheet reads against `#101435`, matching the source dark frame). Dark contrast is judged on `--vs-color-surface` (#101435), the raised surface the sheet presents.

```css
[data-theme="dark"] .vs-sheet { background-color: var(--vs-color-surface); }  /* #101435 source dark fill */
```

(`--vs-color-outline`, `--vs-color-on-surface*`, `--vs-color-scrim` already carry dark values via the global `[data-theme="dark"]` block — no per-element override needed. The MLB logo does **not** swap — it is a full-color brand asset, theme-independent.)

## 10. Accessibility

- `role="dialog"` + `aria-modal="true"` on `.vs-sheet`; `aria-labelledby` → `.vs-sheet__title` `id`.
- Focus **moves into** the sheet on open and is **trapped** while open; on dismiss, focus **returns** to the trigger.
- Grab handle is decorative for AT: `role="separator"` `aria-orientation="horizontal"` and removed from the tab order — the close button is the keyboard/AT dismiss mechanism (drag is pointer-only).
- The close button has a visible 40×40 tap target and `aria-label="Close"`.
- Terms links are real `<a>` elements — keyboard-focusable, in reading order after the action button.
- While open, all siblings of the sheet are `aria-hidden="true"` + `inert`. Outside-tap dismissal always has the `Escape` keyboard equivalent.
- Dark contrast is evaluated on `--vs-color-surface` (`#101435`), the raised surface the sheet presents.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (title, body composition, footer action label, terms link targets, tab/filter/sort labels), and variant selection from §4 (posture × footer × header 1–6).
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions (384/768 postures, 32×5 handle, top-16/bottom-0 corners), the composed primitives (`vs-backdrop`, `vs-icon-btn--text`, `.vs-btn`, `.vs-tabs`), the MLB logo artwork, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Open questions for Vince

1. **Top radius — 16 vs 24.** App source = 16 (`--vs-radius-lg`); web parity = 24 (`--vs-radius-xl`). Shipped 16 (source-faithful). Unify the two platforms, and to which?
2. **Handle color.** Shipped `--vs-color-outline` (#D3D3DC) per contract. Source standalone handle = `#474B5E` (= `--vs-color-on-surface-2`); in-frame modals = navy @ 50%. Keep the light outline, or use the darker on-surface-2 to match the standalone-handle pixel?
3. **Canonical icon button — RESOLVED in this pass.** Header close (iconClose) and back (iconArrowLeft) now compose `vs-icon-btn vs-icon-btn--text`. Confirm this is the intended treatment (ghost/text) for sheet header controls.
4. **Posture heights — NEW (June 24).** Half-sheet is now a fixed **384px** default; full-screen **fills the viewport to just below the top notch** via `calc(100dvh - env(safe-area-inset-top, 44px))` (→ **768** on a 375×812 device). Both snap to the 8px grid. **Decisions for Vince:** (a) confirm 384 as the half-sheet default (vs. content-hug capped at 384); (b) confirm the full sheet should fill-minus-notch with no upper cap (vs. a hard 768 ceiling on taller devices); (c) the 44px `env()` fallback is the standard notch inset — OK as a device constant, or do you want a `--vs-*` token minted for it?
5. **Snap points.** Production drag supports snap postures. Should the app expose explicit snap stops (e.g. 384 ↔ fill-minus-notch) or stay single-posture per instance (the demo shows the two fixed postures)?
6. **Header Tabs → RESOLVED (retargeted June 2026).** Variant 4 now uses the canonical in-page Tabs primitive (`components-tabs.md`), not a bespoke strip. Adopting it shifts the sort tabs from the prior interim treatment (medium weight both states, inactive ink `#474B5E`) to the canonical **gray `#717488` inactive + bold Cobalt active**. **Confirm** the canonical treatment is right for the sort strip (mirrors `components-tabs.md` Open Question 4).
7. **Filter row — color decision + medium labels.** Variant 5 is a dedicated `.vs-sheet__header--filter` layout (no chip border, no chevron, 24px inset, full-width edge-anchored item group, **16px labels now at medium weight** `--t-body-w-med`) — `vs-chip--action` was the wrong primitive (always renders border + chevron). The source icon + label ink is Indigo `#312784`; rendered **Cobalt** (`--vs-color-primary`) per the Indigo→Cobalt rebrand, consistent with "Next" + the active tab. **Decision for Vince:** keep these as interactive **Cobalt**, or render them as on-surface **navy** (`--vs-color-on-surface`) if the filters should read as plain labels rather than links?
8. **Header title weight — corrected to source.** The title matches the source render: `--t-subhead` (18px, cap-height 12.6) at its **Bold** (700) weight. The same 18/Bold also measures on the Partial/Full modal title glyphs, so the **body sheet title is the same** (header scope only this pass — flagging that the full-sheet title token may also want subhead-Bold for parity).
9. **Action "Next" weight — corrected to Body Medium.** The trailing action now renders **16px Medium** (`--t-body-size` + `--t-body-w-med`) via a dedicated `.vs-sheet__action` text-link — NOT `.vs-btn--text`, which renders **Bold** at every size and could never produce the source's 16/500 "Next". Confirm Body Medium is correct (vs. the Button's default Bold).
10. **Marketplace header (NEW, variant 6).** Built from the partner-marketplace source frame (left = MLB, middle = none, right = button): left = full-color MLB logo + "Authorized Marketplace" (on-surface, `--t-minor` Medium); right = `iconSort` + "Lowest Price" sort toggle. **Sort-control ink:** source Indigo `#312784` → rendered **Cobalt** (`--vs-color-primary`) per the rebrand — **flagged** (keep Cobalt, or on-surface navy if the sort label should read as plain text?). **MLB logo:** embedded inline as a full-color brand asset (theme-independent, never recolored — the only raw hex permitted in the sheet). `iconSort` registered as a new system icon in `icons.md`. **Decision for Vince:** is the partner-logo convention (full-color, no `currentColor`, exempt from icon rules) the intended treatment for marketplace headers?

## Superseded values (footnote — never build from this section)

| Stale value | Where it lived | Superseded | Why |
|---|---|---|---|
| Filter row (variant 5) items **centered as a group** — `.vs-sheet__filters { justify-content: center; gap: var(--vs-space-xl); margin: 0 auto; flex-wrap: wrap }` (no `width`) | §4 variant-5 prose + header table · §9 reference markup comment + Reference CSS | July 7 2026 | **Vince — full-width is canon:** the shipped contact sheet anchors the two items to the padded edges — `justify-content: space-between; width: 100%; gap: var(--vs-space-md)` (minimum center gutter; `space-between` expands it) with `gap: 0` on `.vs-sheet__header--filter`. Adopted verbatim into §9. |
