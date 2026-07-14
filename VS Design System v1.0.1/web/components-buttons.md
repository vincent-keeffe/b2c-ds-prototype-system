# Buttons (Web)

**Platform:** WEB · **Category:** Actions — labelled + icon-only action primitives
**Status:** SOLIDIFIED — v1.4 (July 9 2026 — Vince: **Secondary hover/pressed re-pointed to solid cobalt container fills** — the on-surface state-layer overlay is retired for Secondary; hover = `--vs-color-primary-container` fill + `--vs-color-on-primary-container` ink (8.18:1 AAA), pressed = NEW `--vs-color-primary-container-pressed` cobalt-200 (6.43:1 AA), on-dark hover = NEW `--vs-color-primary-tint` cobalt-400 @ 25%; direction July 8, model resolved July 9 — see Decisions log; Primary/Tertiary/Icon Button/FAB state models unchanged) · v1.3 (July 7 2026, round 2 — Vince: **Neutral FAB** modifier added — `.vs-fab--neutral`, `--vs-color-surface-container` fill + `--vs-color-on-surface` ink, same geometry/4px radius/states; for quiet utilities that shouldn't compete with the primary CTA) · v1.2 (July 7 2026 — Vince rulings: two invented variants removed entirely, definitions preserved in the Superseded footnote; Secondary = transparent bg + 1px Cobalt INSIDE stroke via inset box-shadow, border + compensated padding retired; labels = `t-minor` Regular 400 at 14px on **every** size incl. Small — sizes differentiate via height/padding only; min-widths dropped — context sets width, not the primitive; labels are always a single line — never two; `.vs-btn-pair` defined in Reference CSS; FAB radius = `--vs-radius-xs` 4px on every FAB variant, was 16/12 — Icon Button + FAB are 4px-cornered, never circular/pill) · v1.1 (May 2026: added anatomy diagram, full CSS for every variant, Tertiary states table, reference markup for each variant, Default vs Small size guidance) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-web-contact-sheet.html` → Actions → Button Variants · Size Variants · Icon Button · FAB
**Composes:** Spinner — `messaging.md` Part B (loading state) · registry icons — `icons.md` + `assets/icons/` (icon slots) · **Composed by:** Dialog/Sheet footers (`components-overlays.md`) · Navigation drawers + account menus (`components-navigation.md`) · List Items (`components-list-items.md`)
**Covers:** Contained (Primary) · Secondary (outline) · Tertiary (text) · Icon Button · FAB

> The action primitive: a labelled control (`.vs-btn`) plus its icon-only siblings (`.vs-icon-btn`, `.vs-fab`) that initiates an action. It is NOT a chip (filter/selection input — `chips-and-filter-row.md`), NOT a badge/tag (status metadata — `components-badges.md`), and NOT a text link (navigation inside running copy). If it triggers an action, it's a button.

> All values use VS design tokens. No hardcoded values in component code.

---

## 1. Purpose & where used

Buttons are the primary action mechanism in VS. They initiate actions, submit forms, confirm choices, and navigate users through purchase flows. In a ticket marketplace, button clarity and reliability directly affect conversion — every ambiguous or visually noisy button is a missed purchase.

### Button hierarchy

| Level | Component | When to use |
|---|---|---|
| 1 (highest) | Primary | The one most-important action per view |
| 2 | Secondary | Important but not primary; frequently paired with Primary |
| 3 | Tertiary | Supporting, lowest-weight actions ("Cancel", "Skip", "Learn more") |
| — | Icon Button | Compact, icon-only actions (close, share, favorite) |
| — | FAB | Floating persistent action (mobile only) |

**One primary button per view.** Never place two Primary buttons side by side. Pair Primary + Secondary, or Primary + Tertiary.

## 2. Anatomy

Every VS button (regardless of variant) shares this base anatomy. Variants differ in fill / border / label color, not in structure.

```
┌────────────────────────────────────┐
│  ┌──┐                ┌──────┐      │
│  │I │  Label text   │   ▶  │      │  ← .vs-btn (button or anchor)
│  └──┘                └──────┘      │
└────────────────────────────────────┘
   ↑           ↑           ↑
 Leading    Label       Trailing
 icon       (required)  icon
 (optional)             (optional)
   ↑                                  ↑
 8px gap (--vs-space-sm)       same gap (8px)
   ↑                                  ↑
 24px h-padding (lg) — varies by size
   ↑
  height: 48 (lg) / 40 (md) / 32 (sm)
  border-radius: 4px (--vs-radius-xs) on every variant — non-negotiable
```

| Part | Required? | Source |
|---|---|---|
| Label | Required | `t-minor` Regular (14px / 400) at **every** size (lg/md/sm); Title Case |
| Surface | Required | Variant-specific (filled / outlined / transparent / icon-only 4px-rounded square) |
| Leading icon | Optional | 20×20 SVG (24×24 in icon button); `currentColor`; `aria-hidden="true"` |
| Trailing icon | Optional | Same spec as leading; common for "See all ▶" patterns |
| State layer (`::before`) | Required (Primary · Tertiary) | Transparent overlay that holds hover/focus/pressed opacity. **Secondary opts out** (July 9 2026) — its hover/pressed are solid container fills (§5); its `::before` serves only the on-dark pressed overlay |
| Hit-area pseudo (`::before` on icon-button or md/sm) | Required at <48px container | Expands hit target to 48×48 without changing visible size |

> **Base owns shared behavior.** `.vs-btn` may render as `<button>` or `<a>` — the base class carries `text-decoration: none`, so a button-as-anchor never underlines. Never patch this per-use with a scoped reset; the base rule is the fix.

## 3. Dimensions & tokens

### Size ladder

| Size | Height | H padding | Label token | SCSS mixin | When to use |
|---|---|---|---|---|---|
| `lg` (default) | 48px | `--vs-space-xl` (24px) | `--t-minor-size` (14px) / 400 | `@include t-minor` | Desktop and tablet (≥ 768px). Default for all primary CTAs. |
| `md` | 40px | `--vs-space-lg` (16px) | `--t-minor-size` (14px) / 400 | `@include t-minor` | Mobile (< 768px) primary CTAs; dense desktop toolbars |
| `sm` | 32px | `--vs-space-md` (12px) | `--t-minor-size` (14px) / 400 | `@include t-minor` | Inline or compact contexts on any breakpoint (e.g., a small "Edit" beside a list row title). Label type is identical to lg/md — sizes differentiate via height/padding only. |

> **No min-width at any size** — width is content + padding; **context sets width, not the primitive** (Vince, July 7 2026). A button widens with its (single-line) label or stretches full-width where its context says so — the primitive never enforces a floor.

> **When to use Default vs Small.** As a rule, **Default (`lg`) on desktop**, **`md` on mobile** for any primary CTA. `sm` is reserved for inline / dense contexts (a button beside a title or inside a small card) and applies on any breakpoint. Don't use `sm` for a primary CTA — the touch target gets uncomfortable.

### Base geometry & type — every variant

- **Border radius:** `--vs-radius-xs` = `4px` — non-negotiable per brand constraints
- **Label type:** `t-minor` **Regular** at every size — `--t-minor-size` (14px) / `--t-minor-lh` / `--t-minor-w` (400) / `--t-minor-ls`. Use `@include t-minor` (SCSS). No `-med`/`-bold` weight or letter-spacing variants anywhere in buttons; sizes differentiate via height/padding only, never via label type. (Vince, July 7 2026.)
- **Line-height:** binds `--t-minor-lh` — the fixed button height + flex centering control vertical rhythm, so the token line-height rides along without affecting geometry.
- **Label case:** Title Case — always ("Buy Tickets", "Add to Cart", "See All Events")
- **Single line — always:** a button label never wraps to two lines (`white-space: nowrap` on base `.vs-btn`). If it doesn't fit, shorten the label.
- **Touch target:** 48×48px minimum — for `md` and `sm` sizes, use `::before` hit-area expansion
- **Icon in button:** 20×20px icon; `--vs-space-sm` (8px) gap between icon and label
- **Full-width:** Buttons may stretch to fill their container in mobile stacked layouts. Never full-width on desktop unless inside a modal or drawer.


### Token map — Primary

| Property | Token | Value |
|---|---|---|
| Background | `--vs-color-primary` | `#1C6CDC` |
| Label color | `--vs-color-on-primary` | `#FFFFFF` |
| Border | none | — |
| Border radius | `--vs-radius-xs` | `4px` |
| Label size | `--t-minor-size` | 14px |
| Label weight | `--t-minor-w` (400 Regular) | `@include t-minor` in SCSS |
| Hover bg overlay | `--vs-color-overlay-white-8` | 8% white on cobalt |
| Focus ring | `--vs-focus-ring-color-on-dark` | `#FFFFFF` |
| Pressed overlay | 12% white on cobalt | — |
| Disabled bg | `--vs-color-disabled-container` | `#EFEFF6` |
| Disabled label | `--vs-color-disabled-content` | `#A0A2B3` |

### Token map — Secondary

Secondary is border-free: the 1px Cobalt stroke draws via `box-shadow: inset 0 0 0 1px` so it aligns **inside** the button bounds — never center/outside, no size effect, no padding compensation (Vince, July 7 2026).

| Property | Token | Value |
|---|---|---|
| Background | transparent | — |
| Label color | `--vs-color-primary` | `#1C6CDC` |
| Stroke | `box-shadow: inset 0 0 0 1px var(--vs-color-primary)` | 1px Cobalt, INSIDE alignment |
| Border radius | `--vs-radius-xs` | `4px` |
| Label size | `--t-minor-size` | 14px |
| Label weight | `--t-minor-w` (400 Regular) | `@include t-minor` in SCSS |
| Hover bg | `--vs-color-primary-container` | `#D6E6FD` cobalt-100 — SOLID fill (July 9 2026) |
| Hover label | `--vs-color-on-primary-container` | `#003B90` cobalt-600 — 8.18:1 ✓ AAA on hover fill |
| Focus ring | `--vs-focus-ring-color` | `#1C6CDC` |
| Pressed bg | `--vs-color-primary-container-pressed` | `#AFCEFB` cobalt-200 — SOLID fill (July 9 2026) |
| Pressed label | `--vs-color-on-primary-container` | `#003B90` — 6.43:1 ✓ AA on pressed fill |
| Disabled bg | transparent | — |
| Disabled stroke | inset `0 0 0 1px --vs-color-disabled-border` | `#D3D3DC` |
| Disabled label | `--vs-color-disabled-content` | `#A0A2B3` |

> The stroke stays `box-shadow: inset 0 0 0 1px var(--vs-color-primary)` in every non-disabled state — 3.93:1 on the hover fill / 3.09:1 on the pressed fill, both ≥3:1 non-text ✓. Secondary does **not** use the on-surface state-layer overlay (retired July 9 2026 — see Superseded values).

**Secondary on dark surface** — when placed on `--vs-color-surface-dark` (dark navy; the `.vs-surface-dark` light-theme dark island, NOT app dark mode):

| Property | Token | Value |
|---|---|---|
| Background | transparent | — |
| Label color | `--vs-color-on-surface-dark` | `#FFFFFF` |
| Stroke | `box-shadow: inset 0 0 0 1px var(--vs-color-on-surface-dark)` | 1px white, INSIDE alignment |
| Hover bg | `--vs-color-primary-tint` | cobalt-400 @ 25% translucent cobalt tint — SOLID bg swap (July 9 2026); white label + stroke unchanged |
| Pressed | 12% white state layer (`--vs-state-pressed` on the on-dark `::before`) | unchanged — open question whether this becomes a deeper cobalt tint (see Decisions log) |
| Focus ring | `--vs-focus-ring-color-on-dark` | `#FFFFFF` |

### Token map — Tertiary

| Property | Token | Value |
|---|---|---|
| Background | transparent | — |
| Label color | `--vs-color-primary` | `#1C6CDC` |
| Border | none | — |
| Border radius | `--vs-radius-xs` | `4px` |
| Label size | `--t-minor-size` | 14px |
| Label weight | `--t-minor-w` (400 Regular) | `@include t-minor` in SCSS |
| Hover bg | `--vs-color-overlay-dark-8` | 8% dark, clipped to button bounds |
| Focus ring | `--vs-focus-ring-color` | `#1C6CDC` |
| Underline | none at rest; optional on hover for link-like use | — |
| Disabled label | `--vs-color-disabled-content` | `#A0A2B3` |

### Icon Button — sizing & treatments

| Size | Icon | Container | Touch target |
|---|---|---|---|
| Default | 24×24px | 40×40px visible | 48×48px via hit-area |
| Small | 20×20px | 32×32px visible | 48×48px via hit-area |
| Large | 24×24px | 48×48px visible (meets target) | 48×48px |

**Icon Button (Neutral)** — transparent background; used in toolbars, nav, cards.

| Property | Token |
|---|---|
| Icon color | `--vs-color-on-surface-2` |
| Hover bg | 8% dark overlay (radius `--vs-radius-xs`, 4px) |
| Focus ring | `--vs-focus-ring-color` |

**Icon Button (On Dark)** — for use on `--vs-color-surface-dark`.

| Property | Token |
|---|---|
| Icon color | `--vs-color-on-surface-dark` |
| Hover bg | 8% white overlay |
| Focus ring | `--vs-focus-ring-color-on-dark` |

**Icon Button (Filled)** — cobalt fill; used for prominent isolated actions.

| Property | Token |
|---|---|
| Background | `--vs-color-primary` |
| Icon color | `--vs-color-on-primary` |
| Hover overlay | 8% white |
| Focus ring | `--vs-focus-ring-color-on-dark` |

**Icon Button (Tonal)** — container-tinted; used for secondary icon actions.

| Property | Token |
|---|---|
| Background | `--vs-color-primary-container` |
| Icon color | `--vs-color-on-primary-container` |
| Hover overlay | 8% dark |

**Icon button radius:** `--vs-radius-xs` (4px) — icon buttons are 4px-rounded squares, matching the global button radius. The hover/press state layer shares the same radius via `border-radius: inherit`. (Changed from circular `--vs-radius-full` — Vince, June 5 2026; re-affirmed July 7 2026: Icon Button + FAB are 4px-cornered, never circular/pill.)

### FAB — sizing & tokens

| Variant | Size | Icon | Radius |
|---|---|---|---|
| Regular FAB | 56×56px | 24×24px | `--vs-radius-xs` (4px) |
| Extended FAB | 56px tall, auto width | 24×24px + label | `--vs-radius-xs` (4px) |
| Mini FAB | 40×40px | 20×20px | `--vs-radius-xs` (4px) |

**FAB radius = `--vs-radius-xs` (4px) on every FAB variant** — 4px corners like every other button, never circular/pill (Vince, July 7 2026; the old 16px/12px radii → Superseded values).

Token map (Primary FAB):

| Property | Token | Value |
|---|---|---|
| Background | `--vs-color-primary-container` | `#D6E6FD` |
| Icon color | `--vs-color-on-primary-container` | `#003B90` |
| Shadow (rest) | `--vs-shadow-control` | small-chrome shadow recipe — see `elevation-tokens.md` |
| Shadow (hover / menu-open) | `--vs-elev-3` | only when actively floating menu open or being engaged |
| Pressed shadow | `--vs-elev-0` + `1px outline` | flattens on press |
| Z-index | `--vs-z-fab` | `1000` |
| Hover overlay | 8% dark overlay | — |
| Focus ring | `--vs-focus-ring-color` | `#1C6CDC` |

**Cobalt FAB variant:** Background `--vs-color-primary` (#1C6CDC), icon `--vs-color-on-primary` (white). Use when stronger CTA emphasis is needed.

**Neutral FAB variant (`--neutral`) — added July 7 2026 (Vince, round 2):** Background `--vs-color-surface-container` (#EFEFF6), icon `--vs-color-on-surface` (#04092C). Everything else is identical to the base FAB — same geometry and sizes, `--vs-radius-xs` (4px) radius, `--vs-shadow-control` rest shadow, and the same hover/press/focus state recipe (the state layer runs on the on-surface ink). **Use when:** the floating action is a quiet utility that shouldn't compete with the page's primary CTA — e.g. "Back to Top", map recenter, a feedback/help affordance on a page whose Primary button is the purchase path.

## 4. Variants & modifiers

The variant set is exactly: **Contained (Primary) · Secondary (outline) · Tertiary (text) · Icon Button · FAB.**

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Contained (Primary) | `vs-btn--primary` | Cobalt fill, white label | The highest-priority action. CTAs like "Buy Tickets", "Checkout", "Get Tickets". One per view. |
| Secondary (outline) | `vs-btn--secondary` | Transparent bg, 1px Cobalt INSIDE stroke (inset box-shadow), cobalt label | Outline button used alongside Primary for secondary actions ("View Details", "Add to Wishlist", "Back") |
| Tertiary (text) | `vs-btn--tertiary` | Text-only — no fill, no stroke. Lowest visual weight. | "Cancel", "Skip", "Not now", "Learn more" in context |
| Icon Button | `vs-icon-btn` (+ `--sm` / `--lg` / `--filled` / `--tonal` / `--on-dark`) | Compact, touch-target-safe, icon only | Top app bar (search, account), cards (favorite, share), toolbars |
| FAB | `vs-fab` (+ `--primary` / `--neutral` / `--mini` / `--extended`) | Floating, fixed-position, elevated. `--neutral` = quiet surface-container fill + on-surface ink (Vince, July 7 2026) for utilities that shouldn't compete with the primary CTA | Mobile-only single highest-priority persistent action — event listing pages ("Get Tickets"), wishlist ("Add to List"); `--neutral` for quiet utilities ("Back to Top", map recenter) |
| Size — medium | `vs-btn--md` | height 40px, 16px H padding | Mobile primary CTAs; dense desktop toolbars |
| Size — small | `vs-btn--sm` | height 32px, 12px H padding — label unchanged (14px Regular) | Inline / compact contexts on any breakpoint |
| Loading | `vs-btn--loading` | Label swapped for spinner; `pointer-events: none`; width held at the point of use (context sets width) | While an async submit is in flight |

### Picking the right variant

| Question | Use |
|---|---|
| Is this the single most important action on the screen? | **Contained (Primary)** |
| Is this important but secondary to the Primary? | **Secondary** |
| Is this a low-priority option (Cancel, Skip, Learn more)? | **Tertiary** |
| Is this an icon-only action in a toolbar / nav / card chrome? | **Icon Button** |
| Is this a single, persistent, mobile primary action? | **FAB** (only on mobile, never on desktop) |

### Common mistakes

- **Two Primary buttons in the same view** — promotes the second to feel less important; ambiguous hierarchy. Pair Primary + Secondary or Primary + Tertiary.
- **Tertiary in isolation** — a Tertiary button alone reads as a link. Either upgrade to Secondary, or pair it next to another button so its role is unambiguous.
- **FAB on desktop** — the FAB is a mobile pattern. On desktop, use Primary in a card or toolbar.
- **Title Case ignored** — every button label is Title Case. "Get tickets" and "GET TICKETS" both fail; "Get Tickets" is the rule.

## 5. States

All state theming resolves via tokens — never side-by-side markup. Primary, Tertiary, Icon Button, and FAB ride the `::before`/`::after` state layer (`--vs-state-hover` / `--vs-state-pressed`); **Secondary swaps solid container fills instead** (July 9 2026 — its table below).

### Primary

| State | Background | Label | Border |
|---|---|---|---|
| Rest | `primary` (#1C6CDC) | white | none |
| Hover | `primary` + 8% white overlay | white | none |
| Focus-visible | `primary` | white | white focus ring outside |
| Pressed | `primary` + 12% white overlay | white | none |
| Loading | `primary` | spinner (sm, white) | none |
| Disabled | `disabled-container` | `disabled-content` | none |

**Loading state:** replace label with `sm` spinner (white). Lock `pointer-events: none`. The primitive sets no min-width (context sets width — Vince, July 7 2026), so the **context** holds the button's rendered width across the swap (full-width context, or an explicit width set at the point of use) to prevent layout shift.

```css
.vs-btn--primary.vs-btn--loading {
  pointer-events: none;
}
```

### Secondary

Solid container fills, not the state layer (Vince, July 8–9 2026): hover/pressed must read **cobalt**, and a translucent cobalt tint under the unchanged cobalt label fails AA (cobalt-450 @ 20% composites to 3.78:1) — so the fill goes solid and the label ink shifts with it. The stroke never moves.

| State | Background | Label | Stroke (inset box-shadow) |
|---|---|---|---|
| Rest | transparent | `primary` cobalt — **4.97:1 ✓ AA** on white | inset 1px cobalt |
| Hover | `primary-container` SOLID fill (`#D6E6FD`) | `on-primary-container` (`#003B90`) — **8.18:1 ✓ AAA** | inset 1px cobalt — **3.93:1** ≥3:1 non-text ✓ |
| Focus-visible | transparent | `primary` cobalt | inset 1px cobalt + focus ring |
| Pressed | `primary-container-pressed` SOLID fill (`#AFCEFB`) | `on-primary-container` — **6.43:1 ✓ AA** | inset 1px cobalt — **3.09:1** ≥3:1 ✓ |
| Disabled | transparent | `disabled-content` | inset 1px `disabled-border` |

**On dark chrome** (`.vs-surface-dark`, white-stroke variant): hover = solid `--vs-color-primary-tint` bg (cobalt-400 @ 25% translucent cobalt tint — the established dark-tint pattern, `color-tokens.md` §2.3); white label + white stroke unchanged. Pressed keeps the pre-existing 12% white state layer (`::before` re-enabled for this context only) — open question whether it becomes a deeper cobalt tint later.

### Tertiary

| State | Background | Label |
|---|---|---|
| Rest | transparent | `primary` |
| Hover | 8% dark overlay (clipped to bounds) | `primary` |
| Focus-visible | transparent | `primary` + focus ring |
| Pressed | 12% dark overlay | `primary` |
| Disabled | transparent | `disabled-content` |

**Use tertiary sparingly.** Because it has no container, it relies entirely on label clarity and surrounding whitespace for scannability. It should never be the only action visible.

### FAB

| State | Background | Icon | Shadow |
|---|---|---|---|
| Rest | `primary-container` | `on-primary-container` | `--vs-shadow-control` |
| Hover | `primary-container` + 8% dark overlay | same | `--vs-elev-3` |
| Focus-visible | `primary-container` | same | `--vs-shadow-control` + cobalt focus ring |
| Pressed | `primary-container` + 12% dark overlay | same | `--vs-elev-0` + `1px outline` |
| Disabled (rare) | `disabled-container` | `disabled-content` | none |

## 6. Rules — do / don't

- **One primary button per view.** Never place two Primary buttons side by side. Pair Primary + Secondary, or Primary + Tertiary.
- **Buttons are ALWAYS a single line of text — never two lines** (universal rule, July 7 2026). `white-space: nowrap` on base `.vs-btn` enforces it. If a label risks overflowing its context, **shorten the label — never wrap, never truncate.**
- **Irreversible actions** (delete account, cancel order) are confirmation-gated: precede them with a Dialog (`components-overlays.md`) whose body text explains the consequence — never fire directly from the first tap.
- **Base owns shared behavior:** `text-decoration: none` lives on base `.vs-btn` so a button rendered as `<a>` never underlines. Never add a scoped `.parent .vs-btn {}` reset — that's a tell the base is loose.
- **Loading buttons** use the Spinner from `messaging.md` (Part B) — never a bespoke loader.
- **Icons in buttons** come from the icon registry (`icons.md`, `assets/icons/`) — inlined complete and unmodified, `currentColor`, `aria-hidden="true"`. Never hand-drawn glyphs.
- **When NOT to use a button:** filtering or selecting from a set → Chip (`chips-and-filter-row.md`); passive status metadata → Badge/Tag (`components-badges.md`); navigation inside running copy → text link.

### Pairing rules

Pair combinations (in priority order, left → right or top → bottom):

| Primary | Paired with |
|---|---|
| Primary | + Secondary or + Tertiary (never two Primary) |
| Tertiary | Alone or beside non-button text links |

Alignment:

- **Modal / dialog footer:** Right-aligned on desktop. Stacked full-width on mobile (Primary on top).
- **Form submit:** Full-width on mobile. Right-aligned or inline on desktop.
- **Side-by-side (desktop):** Consistent height; same size tier.

Spacing between paired buttons:

- Horizontal pair: `--vs-space-sm` (8px) gap
- Vertical stack (mobile full-width): `--vs-space-sm` (8px) gap

### Platform boundary

This spec is web-only; the app equivalent is `components-buttons.md` `(app package)`.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Label | Action verb phrase, Title Case | Task/screen copy (see §8) | **Always a single line — never two** (`white-space: nowrap`): the button widens, text never wraps or truncates; if it doesn't fit, shorten the label (2–3 words, per §9 examples) | Required on `.vs-btn` and `.vs-fab--extended`; icon-only variants use `aria-label` instead |
| Leading icon | 20×20 registry SVG | `icons.md` / `assets/icons/`; `currentColor`; `aria-hidden="true"` | Fixed size — never scales with label | Optional — omit the slot entirely |
| Trailing icon | 20×20 registry SVG (e.g. "See all ▶") | Same contract as leading icon | Fixed size | Optional — omit the slot entirely |
| Icon (icon-only variants) | 24×24 (20×20 at `--sm`) registry SVG | `icons.md` / `assets/icons/`; `aria-hidden="true"`; `aria-label` on the button carries the name | Fixed size | Required — an icon button without an icon is invalid |
| Loading spinner | `vs-spinner vs-spinner--sm vs-spinner--on-primary` | `messaging.md` Part B | Replaces the label; the context holds the rendered width across the swap (the primitive sets no min-width) | Only present with `.vs-btn--loading` + `aria-busy="true"` |

Never varies: geometry (heights, padding, radius), colors, state behavior — these are fixed by variant + size, not by data.

## 8. Copy & voice

- **Title Case labels — NON-NEGOTIABLE.** Every button label is Title Case: "Buy Tickets", "Add to Cart", "See All Events". "Get tickets" and "GET TICKETS" both fail; "Get Tickets" is the rule.
- Labels are verb-led action phrases, kept short (the reference set: "Buy Tickets", "View Details", "Cancel", "Learn More", "Not Now", "Skip", "Continue", "Add to Wishlist").
- **A label is always a single line — never two.** When a label is too long for its context, rewrite it shorter — wrapping is never the answer (§6).
- Confirmation-gated actions state the consequence plainly ("Yes, Delete", "Cancel Order") — clear, never euphemistic.
- Generated copy follows `brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know): buttons carry the *action-forward, confident* register — plain verbs, no exclamation points, no hype in the label itself.
- Icon-only variants (Icon Button, regular/mini FAB) render no visible text; their copy slot is the `aria-label` (plain action phrase, e.g. "Add to favorites").

## 9. Reference markup & CSS

> **SCSS:** Use `@include t-minor` for the label type properties.
> Button labels use **minor at Regular weight** (14px / 400) at **every** size — not body — because button text is a UI control label, not running text. Size tiers (`lg`/`md`/`sm`) differentiate via height/padding only, never via label type.

### Markup — Primary

```html
<!-- Default lg primary button -->
<button class="vs-btn vs-btn--primary">Buy Tickets</button>

<!-- Md primary button (mobile primary CTA) -->
<button class="vs-btn vs-btn--primary vs-btn--md">Add to Cart</button>

<!-- With leading icon -->
<button class="vs-btn vs-btn--primary">
  <svg width="20" height="20" aria-hidden="true"><!-- ticket icon --></svg>
  Get Tickets
</button>

<!-- Loading state -->
<button class="vs-btn vs-btn--primary vs-btn--loading" aria-busy="true">
  <span class="vs-spinner vs-spinner--sm vs-spinner--on-primary" aria-hidden="true"></span>
  <span class="vs-sr-only">Submitting…</span>
</button>
```

### Markup — Secondary

```html
<button class="vs-btn vs-btn--secondary">View Details</button>

<!-- Paired with primary -->
<div class="vs-btn-pair">
  <button class="vs-btn vs-btn--secondary">Cancel</button>
  <button class="vs-btn vs-btn--primary">Confirm Purchase</button>
</div>

<!-- On dark surface -->
<div class="vs-surface-dark">
  <button class="vs-btn vs-btn--secondary">Browse All Events</button>
</div>
```

### Markup — Tertiary

```html
<button class="vs-btn vs-btn--tertiary">Cancel</button>
<button class="vs-btn vs-btn--tertiary">Learn More</button>

<!-- Paired with primary in a dialog -->
<div class="vs-btn-pair">
  <button class="vs-btn vs-btn--tertiary">Not Now</button>
  <button class="vs-btn vs-btn--primary">Save Changes</button>
</div>
```

### Markup — Icon Button

```html
<!-- Default neutral icon button -->
<button class="vs-icon-btn" aria-label="Search">
  <svg width="24" height="24" aria-hidden="true"><!-- search icon --></svg>
</button>

<!-- Toggle (favorite) -->
<button class="vs-icon-btn" aria-label="Add to favorites" aria-pressed="false">
  <svg width="24" height="24" aria-hidden="true"><!-- heart icon --></svg>
</button>

<!-- Filled -->
<button class="vs-icon-btn vs-icon-btn--filled" aria-label="Compose message">
  <svg width="24" height="24" aria-hidden="true"><!-- pencil icon --></svg>
</button>

<!-- Small (in a dense toolbar) -->
<button class="vs-icon-btn vs-icon-btn--sm" aria-label="Close">
  <svg width="20" height="20" aria-hidden="true"><!-- X icon --></svg>
</button>
```

### Markup — FAB

```html
<!-- Regular tonal FAB -->
<button class="vs-fab" aria-label="Get Tickets">
  <svg width="24" height="24" aria-hidden="true"><!-- ticket icon --></svg>
</button>

<!-- Cobalt-fill primary variant -->
<button class="vs-fab vs-fab--primary" aria-label="Compose">
  <svg width="24" height="24" aria-hidden="true"><!-- pencil icon --></svg>
</button>

<!-- Neutral variant — quiet utility that shouldn't compete with the primary CTA -->
<button class="vs-fab vs-fab--neutral" aria-label="Back to Top">
  <svg width="24" height="24" aria-hidden="true"><!-- arrow-up icon --></svg>
</button>

<!-- Extended FAB with visible label -->
<button class="vs-fab vs-fab--extended">
  <svg width="24" height="24" aria-hidden="true"><!-- heart icon --></svg>
  Add to Wishlist
</button>

<!-- Mini FAB -->
<button class="vs-fab vs-fab--mini" aria-label="Add">
  <svg width="20" height="20" aria-hidden="true"><!-- plus icon --></svg>
</button>
```

### CSS — base + sizes + labelled variants

```css
/* Paired buttons — 8px gap (§6 pairing rules) */
.vs-btn-pair { display: flex; gap: var(--vs-space-sm); }

/* Base button — variant-agnostic */
.vs-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--vs-space-sm);
  height: 48px;
  /* No min-width — context sets width, not the primitive (Vince, July 7 2026) */
  padding: 0 var(--vs-space-xl);
  border: none;
  border-radius: var(--vs-radius-xs);
  font-family: inherit;
  font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w);       /* 400 Regular — every size (Vince, July 7 2026) */
  letter-spacing: var(--t-minor-ls);
  line-height: var(--t-minor-lh);      /* height + flex centering control the geometry */
  cursor: pointer;
  position: relative;
  overflow: hidden;
  transition: var(--vs-transition-state);
  white-space: nowrap;                 /* single line — ALWAYS; never two lines. Overflow = shorten the label */
  text-decoration: none;               /* base owns this — button-as-<a> never underlines */
}

/* Size variants — height/padding only; label type never changes */
.vs-btn--md { height: 40px; padding: 0 var(--vs-space-lg); }
.vs-btn--sm { height: 32px; padding: 0 var(--vs-space-md); }

/* State layer (variant CSS sets background-color) */
.vs-btn::before {
  content: '';
  position: absolute;
  inset: 0;
  background-color: currentColor;
  opacity: 0;
  transition: var(--vs-transition-overlay);
  pointer-events: none;
  border-radius: inherit;
}

/* ─── PRIMARY ─── */
.vs-btn--primary {
  background-color: var(--vs-color-primary);
  color: var(--vs-color-on-primary);
}
.vs-btn--primary::before { background-color: var(--vs-color-on-primary); }
.vs-btn--primary:hover::before  { opacity: var(--vs-state-hover); }
.vs-btn--primary:active::before { opacity: var(--vs-state-pressed); }
.vs-btn--primary:focus-visible {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color-on-dark);
  outline-offset: var(--vs-focus-ring-offset);
}
.vs-btn--primary:disabled,
.vs-btn--primary[aria-disabled="true"] {
  background-color: var(--vs-color-disabled-container);
  color: var(--vs-color-disabled-content);
  cursor: not-allowed;
  pointer-events: none;
}
.vs-btn--primary:disabled::before { display: none; }

/* Loading — the context holds the rendered width across the label→spinner swap (no min-width on the primitive) */
.vs-btn--primary.vs-btn--loading {
  pointer-events: none;
}

/* ─── SECONDARY ─── */
.vs-btn--secondary {
  background-color: transparent;
  color: var(--vs-color-primary);
  /* 1px Cobalt stroke, INSIDE alignment — inset box-shadow, no border, no size effect,
     no padding compensation (Vince, July 7 2026 — never center/outside) */
  box-shadow: inset 0 0 0 1px var(--vs-color-primary);
}
/* Secondary does NOT use the state-layer overlay — hover/pressed are SOLID container
   fills (Vince, July 9 2026). The cobalt stroke stays put in every non-disabled state. */
.vs-btn--secondary::before { content: none; }
.vs-btn--secondary:hover {
  background-color: var(--vs-color-primary-container);         /* cobalt-100 solid fill */
  color: var(--vs-color-on-primary-container);                 /* cobalt-600 — 8.18:1 ✓ AAA */
}
.vs-btn--secondary:active {
  background-color: var(--vs-color-primary-container-pressed); /* cobalt-200 solid fill */
  color: var(--vs-color-on-primary-container);                 /* 6.43:1 ✓ AA */
}
.vs-btn--secondary:focus-visible {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color);
  outline-offset: var(--vs-focus-ring-offset);
}
.vs-btn--secondary:disabled,
.vs-btn--secondary[aria-disabled="true"] {
  background-color: transparent;
  box-shadow: inset 0 0 0 1px var(--vs-color-disabled-border);
  color: var(--vs-color-disabled-content);
  cursor: not-allowed;
  pointer-events: none;
}
.vs-btn--secondary:disabled::before { display: none; }

/* On dark surface — the .vs-surface-dark light-theme dark island, NOT app dark mode */
.vs-surface-dark .vs-btn--secondary {
  background-color: transparent;
  color: var(--vs-color-on-surface-dark);
  box-shadow: inset 0 0 0 1px var(--vs-color-on-surface-dark);
}
.vs-surface-dark .vs-btn--secondary:hover {
  background-color: var(--vs-color-primary-tint);   /* cobalt-400 @ 25% — interactive cobalt tint on dark chrome (Vince, July 9 2026) */
  color: var(--vs-color-on-surface-dark);           /* white label + white stroke unchanged */
}
/* On-dark PRESSED keeps the pre-existing 12% white state layer — the ::before is
   re-enabled for this context only (hover never uses it; hover is the solid tint above).
   Open question: deeper cobalt tint later — see Decisions log. */
.vs-surface-dark .vs-btn--secondary::before        { content: ''; background-color: var(--vs-color-on-surface-dark); }
.vs-surface-dark .vs-btn--secondary:hover::before  { opacity: 0; }
.vs-surface-dark .vs-btn--secondary:active::before { opacity: var(--vs-state-pressed); }
.vs-surface-dark .vs-btn--secondary:focus-visible {
  outline-color: var(--vs-focus-ring-color-on-dark);
}

/* ─── TERTIARY ─── */
.vs-btn--tertiary {
  background-color: transparent;
  color: var(--vs-color-primary);
  border: none;
  /* No padding compensation — full token padding stays */
}
.vs-btn--tertiary::before { background-color: var(--vs-color-on-surface); }
.vs-btn--tertiary:hover::before  { opacity: var(--vs-state-hover); }
.vs-btn--tertiary:active::before { opacity: var(--vs-state-pressed); }
.vs-btn--tertiary:focus-visible {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color);
  outline-offset: var(--vs-focus-ring-offset);
}
.vs-btn--tertiary:disabled,
.vs-btn--tertiary[aria-disabled="true"] {
  color: var(--vs-color-disabled-content);
  cursor: not-allowed;
  pointer-events: none;
}
.vs-btn--tertiary:disabled::before { display: none; }

```

### CSS — Icon Button

```css
.vs-icon-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  border: none;
  border-radius: var(--vs-radius-xs);
  background: transparent;
  color: var(--vs-color-on-surface-2);
  cursor: pointer;
  position: relative;
  overflow: hidden;
  transition: var(--vs-transition-state);
  flex-shrink: 0;
}

/* Hit area expansion to 48×48 */
.vs-icon-btn::before {
  content: '';
  position: absolute;
  inset: -4px;
}

/* State layer */
.vs-icon-btn::after {
  content: '';
  position: absolute;
  inset: 0;
  border-radius: inherit;
  background-color: currentColor;
  opacity: 0;
  transition: var(--vs-transition-overlay);
  pointer-events: none;
}
.vs-icon-btn:hover::after  { opacity: var(--vs-state-hover); }
.vs-icon-btn:active::after { opacity: var(--vs-state-pressed); }

.vs-icon-btn:focus-visible {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color);
  outline-offset: var(--vs-focus-ring-offset);
}

/* Size variants */
.vs-icon-btn--sm { width: 32px; height: 32px; }
.vs-icon-btn--lg { width: 48px; height: 48px; }
.vs-icon-btn--sm::before { inset: -8px; }   /* still 48×48 hit area */
.vs-icon-btn--lg::before { inset: 0; }      /* already at 48×48 */

/* Filled variant */
.vs-icon-btn--filled {
  background: var(--vs-color-primary);
  color: var(--vs-color-on-primary);
}
.vs-icon-btn--filled:focus-visible { outline-color: var(--vs-focus-ring-color-on-dark); }

/* Tonal variant */
.vs-icon-btn--tonal {
  background: var(--vs-color-primary-container);
  color: var(--vs-color-on-primary-container);
}

/* On-dark variant */
.vs-surface-dark .vs-icon-btn,
.vs-icon-btn--on-dark {
  color: var(--vs-color-on-surface-dark);
}
.vs-icon-btn--on-dark:focus-visible { outline-color: var(--vs-focus-ring-color-on-dark); }
```

### CSS — FAB

```css
.vs-fab {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--vs-space-sm);
  width: 56px;
  height: 56px;
  border: none;
  border-radius: var(--vs-radius-xs);   /* 4px — every FAB variant (Vince, July 7 2026) */
  background: var(--vs-color-primary-container);
  color: var(--vs-color-on-primary-container);
  box-shadow: var(--vs-shadow-control);
  cursor: pointer;
  position: fixed;
  bottom: calc(var(--vs-space-xl) + env(safe-area-inset-bottom));
  right: var(--vs-space-xl);
  z-index: var(--vs-z-fab);
  overflow: hidden;
  transition:
    box-shadow var(--vs-duration-base) var(--vs-ease-standard),
    background-color var(--vs-duration-fast) var(--vs-ease-standard);
}

.vs-fab::before {
  content: '';
  position: absolute;
  inset: 0;
  background-color: var(--vs-color-on-primary-container);
  opacity: 0;
  transition: var(--vs-transition-overlay);
  pointer-events: none;
  border-radius: inherit;
}

.vs-fab:hover {
  box-shadow: var(--vs-elev-3);
}
.vs-fab:hover::before  { opacity: var(--vs-state-hover); }
.vs-fab:active::before { opacity: var(--vs-state-pressed); }
.vs-fab:active {
  box-shadow: var(--vs-elev-0), 0 0 0 1px var(--vs-color-outline);
}

.vs-fab:focus-visible {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color);
  outline-offset: var(--vs-focus-ring-offset);
}

/* Variants */
.vs-fab--primary {
  background: var(--vs-color-primary);
  color: var(--vs-color-on-primary);
}
.vs-fab--primary::before { background-color: var(--vs-color-on-primary); }
.vs-fab--primary:focus-visible { outline-color: var(--vs-focus-ring-color-on-dark); }

/* Neutral — quiet utility fill (Vince, July 7 2026); geometry/radius/shadow/states unchanged */
.vs-fab--neutral {
  background: var(--vs-color-surface-container);
  color: var(--vs-color-on-surface);
}
.vs-fab--neutral::before { background-color: var(--vs-color-on-surface); }

.vs-fab--mini {
  width: 40px;
  height: 40px;
}

.vs-fab--extended {
  width: auto;
  padding: 0 var(--vs-space-lg);
  font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w);       /* 400 Regular — same label binding as every web button */
  letter-spacing: var(--t-minor-ls);
  line-height: var(--t-minor-lh);
}
```

## 10. Accessibility

- All buttons must have an accessible name — either visible label, `aria-label`, or `aria-labelledby`.
- `<button>` element is strongly preferred over `<a>` for actions. Use `<a>` only for genuine navigation.
- `role="button"` + `tabindex="0"` is acceptable for custom elements, but requires full keyboard support (Enter + Space to activate).
- Loading state: `aria-busy="true"` on the button while processing.
- Disabled: use `disabled` attribute for native buttons (removes from tab order). Use `aria-disabled="true"` if the button must remain focusable to explain why it's inactive.
- Focus ring: always visible on `focus-visible` — never suppress with `outline: none` without a custom replacement.
- **Touch target:** 48×48px minimum everywhere — `md`/`sm` buttons and sub-48px icon buttons expand via the hit-area pseudo.
- **Icon Button:** always provide an `aria-label` (`<button aria-label="Add to favorites">`); the icon inside is `aria-hidden="true"`; toggle actions (favorite on/off) use `aria-pressed="true"/"false"`.
- **FAB:** `aria-label` required for regular FAB (icon-only). Extended FAB: label is visible text; `aria-label` only needed if icon adds meaningful context not in label.
- **Motion:** all state transitions bind `--vs-transition-*` / `--vs-duration-*` / `--vs-ease-*` tokens — reduced-motion handling is owned at the token layer, never per-button.

## 11. Anti-drift contract

> **The variant set is closed:** Contained (Primary) · Secondary (outline) · Tertiary (text) · Icon Button · FAB. Never add a variant, and never rebuild the two variants retired 2026-07-07 (see the Superseded footnote — never build from that section).
>
> **You may change:** content in the §7 slots (label text, icon choice from the registry, loading on/off), and variant + size selection from §4.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions, or copy-case rules — unless the task input directly specifies the change. In particular, these are **non-negotiable on every variant**:
> - `border-radius: var(--vs-radius-xs)` (4px) on **every** variant — Icon Button and all FAB variants included (Vince, July 7 2026) — never rounder, never sharper
> - padding in 8px increments only
> - solid fills only — no gradients
> - **Title Case labels — always**
> - **a single line of text — ALWAYS, never two lines**: `white-space: nowrap` stays on base `.vs-btn`; overflow is solved by shortening the label, never by wrapping or truncating
> - **no min-width at any size** — context sets width, not the primitive; never reintroduce a width floor
> - label type = `t-minor` **Regular** (14 / 400) on every size — no weight/size variants, ever
> - Secondary's stroke is `box-shadow: inset 0 0 0 1px` — INSIDE alignment; never a `border`, never center/outside
> - Secondary's hover/pressed are **SOLID container fills** (`primary-container` / `primary-container-pressed` + `on-primary-container` ink; on-dark hover = `primary-tint`) — never the on-surface state-layer overlay (retired July 9 2026), never a translucent cobalt wash on light surfaces (fails AA under the unchanged label). Primary/Tertiary/Icon Button/FAB keep the state-layer model — never port the solid-fill model onto them without Vince's ruling
> - `text-decoration: none` stays on base `.vs-btn` — button-as-`<a>` never underlines; never re-fix this per-use
>
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Decisions log

| Date | Decision | Rationale |
|---|---|---|
| 2026-07-08 | **Direction (Vince):** Secondary hover must read COBALT, not gray-navy. Observed on the list-item Find Tickets actions during testing — the on-surface state layer over the transparent fill renders a colorless navy tint. | The hover story should reinforce the interactive (cobalt) identity; the 8% dark-navy overlay carried no cobalt at all. Scoped narrowly: web buttons are otherwise correct as-is. |
| 2026-07-09 | **Model resolved (Vince):** hover = solid `--vs-color-primary-container` fill + label ink `--vs-color-on-primary-container` (8.18:1 AAA); pressed = solid NEW `--vs-color-primary-container-pressed` (cobalt-200; ink 6.43:1 AA); stroke stays `--vs-color-primary` in every state (3.93:1 hover / 3.09:1 pressed — ≥3:1 non-text ✓). A translucent cobalt-450 @ 20% hover was considered and rejected: it composites to ~`#D2E2F8`, leaving the unchanged cobalt label at 3.78:1 — fails AA. | Solid container fills keep every state AA+ without dropping the tint to a zero-margin ~7% opacity. All sizes; Primary/Tertiary/Icon Button/FAB unchanged. |
| 2026-07-09 | **On-dark chrome (Vince):** `.vs-surface-dark` Secondary hover = solid `--vs-color-primary-tint` (cobalt-400 @ 25%); white stroke + label unchanged. On-dark pressed keeps the pre-existing 12% white state layer — **OPEN QUESTION** whether it should become a deeper cobalt tint later. | Matches the established brand-hue @ 25% dark-tint pattern (`color-tokens.md` §2.3). |

---

## Superseded values (footnote — never build from this section)

| Date dropped | Where it was | Superseded value | Superseded by | Why |
|---|---|---|---|---|
| 2026-07-09 | Secondary — §2 anatomy, §3 token map, §5 states, §9 CSS | Hover = `::before` on-surface state layer at `--vs-state-hover` — the "8% dark overlay" (`--vs-color-overlay-dark-8`) row — label stayed `primary` cobalt · Pressed = same layer at `--vs-state-pressed` ("12% dark overlay") | Hover = solid `--vs-color-primary-container` fill + `--vs-color-on-primary-container` ink · Pressed = solid `--vs-color-primary-container-pressed` (cobalt-200) + same ink · stroke unchanged | Vince, July 8–9 2026 — hover must read cobalt; the overlay rendered a gray-navy tint with no cobalt in it |
| 2026-07-09 | Secondary on dark — §3 table | Hover overlay `--vs-color-overlay-white-8` (8% white state layer) | Solid `--vs-color-primary-tint` bg (cobalt-400 @ 25% translucent cobalt); white stroke + label unchanged; pressed keeps the 12% white layer | Vince, July 9 2026 — established dark-tint pattern; pressed-deepening left as an open question |
| 2026-07-07 | §1 hierarchy · §3 token maps · §4 variants + picking table · §5 states · §6 pairing/confirmation · §8 copy · §9 markup + CSS | **Destructive**, **Destructive Outlined**, and **Ghost (Neutral)** variants — full definitions preserved below | Closed variant set: Contained (Primary) · Secondary (outline) · Tertiary (text) · Icon Button · FAB | Vince, July 7 2026 — never part of the system ("you actually invented" them); removed |
| 2026-07-07 | Secondary — §3 token map, §5 states, §9 CSS | `--vs-color-surface` (white) bg · `border: 2px solid var(--vs-color-primary)` · compensated padding `0 calc(var(--vs-space-xl) - 2px)` · disabled = white bg + 2px `--vs-color-disabled-border` · on-dark = 2px `--vs-color-on-surface-dark` border | Transparent bg · `box-shadow: inset 0 0 0 1px var(--vs-color-primary)` — 1px Cobalt, INSIDE alignment, no size effect, no compensation · disabled = transparent + inset 1px `--vs-color-disabled-border` + disabled ink · on-dark = inset 1px `--vs-color-on-surface-dark` | Vince, July 7 2026 — inside stroke; never center/outside |
| 2026-07-07 | Label type — §2/§3 tables, §9 base CSS + FAB extended | 500 Medium (`--t-minor-w-med`, `--t-minor-ls-med`; `@include t-minor-medium`); `sm` at 12px (`--t-detail-size` / `--t-detail-w-med` / `@include t-detail($weight: 'medium')`); `line-height: 1` | `t-minor` Regular at every size: `--t-minor-size` (14) / `--t-minor-lh` / `--t-minor-w` (400) / `--t-minor-ls`; Small is 14px too — sizes differentiate via height/padding only | Vince, July 7 2026 — weight Regular across all web buttons |
| 2026-07-07 | v1.1 status note — "fixed label weight reference (`--t-minor-w-med` not `--t-minor-w`)" | v1.1 bound labels to Medium as a 'fix' | Reversed: `--t-minor-w` (400 Regular) is correct | Superseded by the July 7 Regular ruling |
| 2026-07-07 | §3 size ladder + scoped-var note · §4 size/loading rows · §5 loading CSS · §7 spinner slot · §9 base/size/loading CSS | Min-widths `120px` (lg) / `96px` (md) / `72px` (sm); scoped var `--vs-btn-min-width` (resting `120px`) on `.vs-btn`; loading state preserved width via a `min-width` bound to the scoped `--vs-btn-min-width` (fallback 120px) | No min-width at any size — width is content + padding; loading: the **context** holds the rendered width across the label→spinner swap | Vince, July 7 2026 — "context sets width, not the primitive." The min-widths were never in the contact sheet |
| 2026-07-07 | §3 FAB table · §9 FAB CSS (`.vs-fab`, `.vs-fab--mini`) | FAB radii: Regular/Extended `--vs-radius-lg` (16px) · Mini `--vs-radius-md` (12px) | `--vs-radius-xs` (4px) on every FAB variant | Vince, July 7 2026 (visual pass) — Icon Button + FAB are 4px-cornered like every button, never circular/pill |

### Removed variants — full preserved definitions

*Removed 2026-07-07. Reason: Vince — never part of the system; removed. Preserved verbatim for the record; never rebuild.*

**Token map — Destructive**

| Property | Token | Value |
|---|---|---|
| Background | `--vs-color-error` | `#DC1818` |
| Label color | `--vs-color-on-error` | `#FFFFFF` |
| Border | none | — |
| Border radius | `--vs-radius-xs` | `4px` |
| Label size | `--t-minor-size` | 14px |
| Label weight | `--t-minor-w-med` (500 Medium) | `@include t-minor-medium` in SCSS |
| Hover overlay | 8% white on error | — |
| Focus ring | `--vs-focus-ring-color-on-dark` | `#FFFFFF` |
| Pressed overlay | 12% white on error | — |
| Disabled bg | `--vs-color-disabled-container` | `#EFEFF6` |
| Disabled label | `--vs-color-disabled-content` | `#A0A2B3` |

**Token map — Ghost (Neutral)**

| Property | Token | Value |
|---|---|---|
| Background | transparent | — |
| Label color | `--vs-color-on-surface` | `#04092C` |
| Border | `1px --vs-color-outline` | `#D3D3DC` |
| Border radius | `--vs-radius-xs` | `4px` |
| Label size | `--t-minor-size` | 14px |
| Label weight | `--t-minor-w-med` (500 Medium) | `@include t-minor-medium` in SCSS |
| Hover bg | `--vs-color-overlay-dark-8` | 8% dark overlay |
| Focus ring | `--vs-focus-ring-color` | `#1C6CDC` |
| Disabled border | `--vs-color-disabled-border` | `#D3D3DC` |
| Disabled label | `--vs-color-disabled-content` | `#A0A2B3` |

**Variant rows (former §4):**

- Destructive — `vs-btn--destructive` — red (`error`) fill, white label. "Irreversible actions: 'Delete Account', 'Cancel Order', 'Remove Card'. Reserve strictly for actions that cannot be undone."
- Destructive Outlined — `vs-btn--destructive-outlined` — same pattern as the old Secondary, but with `--vs-color-error` border and label. "When the context is already alarming enough and filled red would be too aggressive."
- Ghost (Neutral) — `vs-btn--ghost` — outlined with neutral border, no color emphasis. "Low-priority secondary actions alongside a Primary, or in dark contexts where cobalt outline would compete with content."
- Former pairing rule: "Destructive + Ghost 'Cancel' (never + Secondary — too much weight)"; former hierarchy row: "Tertiary / Ghost — supporting actions, destructive confirmations with less weight."

**States (former §5):**

Destructive — Rest `--vs-color-error` bg / white label · Hover +8% white overlay · Focus white ring outside · Pressed +12% white overlay · Disabled `disabled-container` / `disabled-content`.

Ghost — Rest transparent / `on-surface` label / 1px `outline` border · Hover 8% dark overlay · Focus + focus ring · Pressed 12% dark overlay · Disabled transparent / `disabled-content` / 1px `disabled-border`.

**Reference markup (former §9):**

```html
<!-- Filled destructive -->
<button class="vs-btn vs-btn--destructive">Delete Account</button>

<!-- Outlined destructive (less aggressive) -->
<button class="vs-btn vs-btn--destructive-outlined">Cancel Order</button>

<!-- In a confirmation dialog footer -->
<div class="vs-btn-pair">
  <button class="vs-btn vs-btn--tertiary">Cancel</button>
  <button class="vs-btn vs-btn--destructive">Yes, Delete</button>
</div>

<button class="vs-btn vs-btn--ghost">More Options</button>

<!-- Paired with primary, when ghost is preferred over secondary outline -->
<div class="vs-btn-pair">
  <button class="vs-btn vs-btn--ghost">Skip</button>
  <button class="vs-btn vs-btn--primary">Continue</button>
</div>
```

**Reference CSS (former §9):**

```css
/* ─── DESTRUCTIVE ─── */
.vs-btn--destructive {
  background-color: var(--vs-color-error);
  color: var(--vs-color-on-error);
}
.vs-btn--destructive::before { background-color: var(--vs-color-on-error); }
.vs-btn--destructive:hover::before  { opacity: var(--vs-state-hover); }
.vs-btn--destructive:active::before { opacity: var(--vs-state-pressed); }
.vs-btn--destructive:focus-visible {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color-on-dark);
  outline-offset: var(--vs-focus-ring-offset);
}
.vs-btn--destructive:disabled,
.vs-btn--destructive[aria-disabled="true"] {
  background-color: var(--vs-color-disabled-container);
  color: var(--vs-color-disabled-content);
  cursor: not-allowed;
  pointer-events: none;
}
.vs-btn--destructive:disabled::before { display: none; }

/* Outlined destructive */
.vs-btn--destructive-outlined {
  background-color: var(--vs-color-surface);
  color: var(--vs-color-error);
  border: 2px solid var(--vs-color-error);
  padding: 0 calc(var(--vs-space-xl) - 2px);
}
.vs-btn--destructive-outlined::before { background-color: var(--vs-color-on-surface); }
.vs-btn--destructive-outlined:hover::before  { opacity: var(--vs-state-hover); }
.vs-btn--destructive-outlined:active::before { opacity: var(--vs-state-pressed); }
.vs-btn--destructive-outlined:focus-visible {
  outline-color: var(--vs-color-error);
}

/* ─── GHOST ─── */
.vs-btn--ghost {
  background-color: transparent;
  color: var(--vs-color-on-surface);
  border: 1px solid var(--vs-color-outline);
  /* Compensate for 1px border */
  padding: 0 calc(var(--vs-space-xl) - 1px);
}
.vs-btn--ghost::before { background-color: var(--vs-color-on-surface); }
.vs-btn--ghost:hover::before  { opacity: var(--vs-state-hover); }
.vs-btn--ghost:active::before { opacity: var(--vs-state-pressed); }
.vs-btn--ghost:focus-visible {
  outline: var(--vs-focus-ring-width) var(--vs-focus-ring-style) var(--vs-focus-ring-color);
  outline-offset: var(--vs-focus-ring-offset);
}
.vs-btn--ghost:disabled,
.vs-btn--ghost[aria-disabled="true"] {
  border-color: var(--vs-color-disabled-border);
  color: var(--vs-color-disabled-content);
  cursor: not-allowed;
  pointer-events: none;
}
.vs-btn--ghost:disabled::before { display: none; }
```
