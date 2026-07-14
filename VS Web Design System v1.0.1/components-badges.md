# Badges (Web) — five families

**Platform:** WEB · **Category:** Components (status & signal primitives — non-interactive)
**Status:** SOLIDIFIED — v1.2 (May 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-web-contact-sheet.html` → Chips & Badges tab → Badges panel (Base Component · Deal Score · Ticket Listing · Production Listing · Notification & Count)
**Composes:** — (primitive; type + color tokens only) · **Composed by:** Cards (`components-cards.md` — canonical Time-Limited animated badge + `contained-secondary` label chip) · List Items (`components-list-items.md` — Deal Score rating chip, `vsbadge--listing-*` reuse, Production badge row)
**Shared logic:** Deal Score score→tier classification — logic → `deal-score.md` (shared); styling → Family 2 (§4.2, §9.3) in this file. Never restate or invent the ranges.

> A badge is a small, **non-interactive** surface that pairs a *signal* (color + optional icon) with a *label*. It is NOT a control — if it needs to be tappable (rare — e.g., a removable filter), use a **Chip** (`chips-and-filter-row.md`), the interactive equivalent.

> All values reference `--vs-color-*` tokens defined in `color-tokens.md`. Hex comments next to each token are illustrative only — the source of truth is the token name. The single exception is the **Fantastic** Deal Score gradient (`#CE3197 → #00EAF2`), which is a deliberate brand-moment gradient and does not have a semantic-role equivalent.

---

## 1. Purpose & where used

VS ships **five distinct badge families**, each solving a different surface problem:

| Family | Purpose | Where it lives |
|---|---|---|
| **Base Component** | Primitive: 3 display variants × 7 color roles | Reusable across surfaces |
| **Deal Score** | Communicate ticket value relative to market | Ticket listing cards (score prefix + label) |
| **Ticket Listing** | Inline value/scarcity/attribute markers | Individual ticket rows in seat selection |
| **Production Listing** | Event-card markers for value/scarcity/popularity/time/attribute | Event cards in browse, search, carousels |
| **Notification & Count** | Overlay numeric/dot indicators | Icons, avatars |

These are intentionally separate — they share base type but have distinct shape, padding, and semantic systems. To pick a family from a use-case, walk the decision tree in §4.0.

## 2. Anatomy

A badge is a small, non-interactive surface that pairs a *signal* (color + optional icon) with a *label*. All five families share this base anatomy with family-specific overrides.

```
┌──────────────────────────────────────────┐
│  ┌─┐  ┌─────────────────────┐            │
│  │I│  │ Label                │            │  ← .vsbadge
│  └─┘  └─────────────────────┘            │
│   ↑              ↑                       │
│  Icon         Label                      │
│  (optional)   (required)                 │
└──────────────────────────────────────────┘
        ↑                  ↑
    Padding (2px 8px)   Pill radius (--vs-radius-full)

Family-specific overrides:
  ─ Deal Score:  rectangular score-rect prefix (rx=2px) sits left of label
  ─ Time-Limited: 10×10 dot wrap sits left of icon slot, with pulsing ring
  ─ Notification: badge wraps an icon/avatar and is positioned absolutely
```

| Part | Required? | Source |
|---|---|---|
| Surface | Required | One of: tint fill (Contained), 1px border (Outline), nothing (Text) |
| Icon | Optional | 11×8 SVG with `fill="currentColor"`; `aria-hidden="true"` |
| Label | Required | `t-detail` (12px / 500 Medium) — overridden to `t-nano` (10px / 700 Bold) on Notification & Count |
| Score-rect | Required (Deal Score only) | rx=2px filled rect with score number |
| Dot | Required (Time-Limited only) | 3px solid + 3px pulsing ring |

## 3. Dimensions & tokens

### 3.1 Base specs (shared by all families)

| Property | Value |
|---|---|
| Font family | `var(--t-family)` (GT Walsheim) |
| Font size | `var(--t-detail-size)` — **12px** |
| Font weight | `var(--t-detail-w-med)` — **500 Medium** (default; some listing badges override) |
| Letter-spacing | `var(--t-detail-ls)` |
| Line-height | `var(--t-detail-lh)` (1.667) — overridden to `1` on listing badges to fit 18px SVG height |
| Border radius | `var(--vs-radius-full)` (9999px / pill) — except Deal Score (2px rect) |
| Padding | `2px 8px` (Base Component); listing badges use `3px 8px` |
| Icon-to-text gap | `4px` |
| Cursor | `default` (badges are not interactive) |

Family-specific color triads live in §4 per family; the full token-bound CSS is in §9.

### 3.2 Sub-pixel exceptions (documented, component-locked)

Badges break the 8-grid in a few places by design. These exceptions are intentional and frozen — don't tokenize them; just don't add new ones without proposal.

| Property | Value | Why exception |
|---|---|---|
| Inline check icon (Family 1) | 11×8 SVG | Drawn at the size of the source SVG path; sits inside an `t-detail` (12px) line and aligns to text baseline. Snapping to 12×8 or 8×8 would change the optical letter-fit. |
| `.vsbadge--deal` gap | `6px` | Between score-rect and label. 8px reads too airy at the small badge size; 4px reads cramped. 6px is the optical sweet spot. |
| `.vsbadge--deal__score` padding | `3px 6px` | Vertical 3px aligns the score number to the cap-height of the label sitting beside it; horizontal 6px matches the gap. |
| `.vsbadge--listing` padding | `3px 8px` | Vertical 3px (vs the Base 2px) compensates for the 18px-tall ticket row the badge sits inside. |
| Time-Limited dot | `width: 3px; height: 3px` (radius 1.5) | Source-SVG geometry. Snapping to 4×4 would break the pulse-ring proportions (`scale(3.5)` at 70% would become 14px instead of 10.5px). |
| Time-Limited dot wrap | `gap: 5px` between dot wrap and label | 4px reads cramped at this micro-element scale, 8px breaks the inline label rhythm. |
| Notification badge | `min-width: 16px` (single digit), `min-width: 20px` (max count "99+") | Aligned to readable digit width at `t-nano` (10px / 700 Bold). |
| Notification badge offset | `top: -6px; right: -6px` | Half the badge's 16px width; sits at the corner of a 24×24 icon. |
| Notification badge | `padding: 1px 5px` | Tighter than 2px 8px because Nano (10px) at Bold can use less padding. |
| Notification badge border | `2px solid` (parent-surface color) | 2px (not 1px) creates the "punched out" effect against a parent of any color. |
| Pulse loop | `2s ease-out` | Documented in §9.5 as the ambient-loop exception. |

**Rule:** if you find yourself wanting to add a new sub-pixel value, ask first. If the value is a deliberate optical fit at a single size, document it here. If it could be a token the rest of the system would benefit from, propose the token in `shape-tokens.md` or `motion-tokens.md`.

## 4. Variants & modifiers — the five families

### 4.0 Picking the right family

*"I need a small status indicator. Which family?"* This decision tree resolves it:

1. **Is it on top of an icon/avatar to indicate a count or status?** → **Notification & Count** (10×10 dot, 16×16 count, 20×16 max count, 12×12 online status).
2. **Is it on a ticket row showing the relative value of that ticket?** → **Deal Score** (Fantastic / Excellent / Great / Very Good; below 7.0 = no badge).
3. **Is it inline next to a ticket row showing scarcity, attribute, or a sale?** → **Ticket Listing** (Value / Scarcity / Attributes / SALE!).
4. **Is it on an event card showing scarcity, popularity, or time-limited urgency?** → **Production Listing** (specific category-to-color mapping).
5. **Anything else (tags, generic statuses, in-line emphasis)?** → **Base Component** (Contained / Outline / Text × 7 roles).

**When two families could apply:**

| Scenario | Use this | Not this | Why |
|---|---|---|---|
| Sale on an event card | Production Listing — Scarcity (Magenta) | Ticket Listing — SALE! | Ticket Listing SALE! is reserved for ticket *rows* in seat selection; event cards use the magenta scarcity treatment |
| "Newly Released" on an event card | Production Listing — Time-Limited (with pulse) | Base Component — `contained-indigo` | Time-Limited's pulsing dot communicates *time-sensitivity*, not just trust |
| "Verified seller" tag on a ticket row | Base Component — `contained-status` (Teal) | Ticket Listing — Attribute | Verified is a system-level affirmation, not a venue/ticket property |
| Generic "New" tag on an account-page widget | Base Component — `contained-primary` | Production Listing — Time-Limited | Off-card surfaces don't carry the Production Listing visual treatment |

### 4.1 Family 1 — Base Component Badges

**Three display variants × seven color roles.** This is the primitive; the other badge families compose from it or override specific props.

| Variant | Background | Border | Text |
|---|---|---|---|
| **Contained** | tint fill | none | dark from triad |
| **Outline** | transparent | 1px from triad | dark from triad |
| **Text** | transparent | none | dark from triad |

**When to use Contained vs Outline vs Text:**

| Variant | Use when |
|---|---|
| **Contained** | The default. Badge sits on a neutral surface and needs to read as a labeled signal. Confirmed state on a card or row (most common). |
| **Outline** | Badge sits on a colored or busy background where a tint fill would muddy. Also: when 5+ badges sit in a row, alternating Contained and Outline reads as visual chaos — pick Outline for the whole row. |
| **Text** | Inline inside running prose where chrome would look heavy. Rare in the product UI; common in editorial. |

**Color triads (all variants).** Each role defines a **bg (light tint container)** · **border (mid)** · **text (on-container dark)** triad. Contained uses bg + text. Outline uses border + text. Text uses text only.

| Role | Tint bg (Contained) | Border (Outline) | Text (all variants) |
|---|---|---|---|
| Default (neutral) | `--vs-color-surface-dim` | `--vs-color-outline-variant` | `--vs-color-on-surface-2` |
| Primary (Cobalt) | `--vs-color-primary-container` | `--vs-color-info` | `--vs-color-on-primary-container` |
| Secondary (Magenta) | `--vs-color-secondary-container` | `--vs-color-secondary` | `--vs-color-secondary-dark` |
| Success | `--vs-color-success-container` | `--vs-color-success` | `--vs-color-on-success-container` |
| Error | `--vs-color-error-container` | `--vs-color-error` | `--vs-color-on-error-container` |
| Warning | `--vs-color-warning-container` | `--vs-color-warning` | `--vs-color-warning-dark` |
| Status / Info (Teal) | `--vs-color-accent-container` | `--vs-color-on-accent-container` | `--vs-color-on-accent-container` |
| Indigo / Trust | `--vs-color-trust-container` | `--vs-color-trust` | `--vs-color-on-trust-container` |

> **Why Primary's outline border uses `--vs-color-info` (not `--vs-color-primary`).** The mid-tone reference for the badge outline is the Cobalt 400 step (`#277CF4`), which the system semantically binds to `--vs-color-info`. Primary itself is Cobalt 450 (`#1C6CDC`) — used for solid CTAs. The outline reads as "informational tag" rather than "tap me," which is the intended badge behavior.

**Optional leading icon.** A small check (`width="11" height="8"`) or other 11×8 SVG sits before the label. Icon uses `fill="currentColor"` so it inherits the badge text color. `flex-shrink: 0` prevents icon collapse on tight rows.

### 4.2 Family 2 — Deal Score Badges

Communicates ticket value relative to market on **ticket listing cards**. The score prefix is a filled `rx=2px` rect (not a pill) and only the prefix has a fill — the label sits beside on transparent. This section documents the **web badge styling**; the score→tier logic is **shared**.

> **The score→tier ranges and the "≈ one 10.0 per production" rule are SHARED logic** — they live in **`deal-score.md`** (single source of truth, web + app). **Do not restate or invent them here.** Quick reference: `10.0 → Fantastic` (rare, ~1/production) · `9.0–9.9 → Excellent` · `8.0–8.9 → Great` · `7.0–7.9 → Very Good` · `<7.0 → no badge`. Everything below is the **web-specific styling** of those tiers.

**Tiers (4 visual styles):**

| Tier | Score | Score rect bg | Score text | Label text | Notes |
|---|---|---|---|---|---|
| Fantastic | 10.0 | gradient `#CE3197 → #00EAF2` (full badge) | `var(--vs-color-on-secondary)` | `var(--vs-color-on-secondary)` | Score + label sit inside one filled rect; gradient is a brand moment, not a token |
| Excellent | 9.0–9.9 | `var(--vs-color-on-success-container)` | `var(--vs-color-on-success)` | `var(--vs-color-on-success-container)` | Score on green; label transparent |
| Great | 8.0–8.9 | `var(--vs-color-on-success-container)` | `var(--vs-color-on-success)` | `var(--vs-color-on-success-container)` | Same as Excellent |
| Very Good | 7.0–7.9 | `var(--vs-color-success-container)` | `var(--vs-color-on-success-container)` | `var(--vs-color-on-success-container)` | Light tint score; same green text |

**Structure:**

```
[ score-rect 9.0 ]  Excellent
  ↑ filled, rx=2     ↑ transparent
```

Exception: **Fantastic** wraps both score and label in a single gradient rect (full bg).

### 4.3 Family 3 — Ticket Listing Badges

Inline badges on **individual ticket rows** in the seat-selection grid. Mostly text-only; "Great Deal" and "SALE!" use filled pills; Scarcity uses magenta text-only; Attributes use a neutral outline pill.

| Category | Variant treatment | Color |
|---|---|---|
| Value | Mixed (see below) | varies |
| Scarcity | text-only, no border | `var(--vs-color-secondary)` (magenta text) |
| Attributes | outline pill, neutral border | `var(--vs-color-on-surface-2)` text, `var(--vs-color-outline-variant)` border |

**Value sub-types:**

| Badge | Treatment | Background | Text | Notes |
|---|---|---|---|---|
| Great Deal | filled pill | `var(--vs-color-success-container)` | `var(--vs-color-on-success-container)` | Check icon inherits `var(--vs-color-on-success-container)` via `currentColor` |
| Lowest Price *in Section* | text-only, two weights | transparent | `var(--vs-color-on-success-container)` | "Lowest Price" Medium 500; "in Section" Regular 400 |
| Recent Price Drop | text-only with icon | transparent | `var(--vs-color-on-surface-2)` text · icon stroke `var(--vs-color-on-error-container)` | Price-drop icon on left |
| SALE! | filled pill | `var(--vs-color-error-container)` | `var(--vs-color-on-error-container)` | |

**Spacing.** Ticket-listing badge rows use `gap: 16px` (vs. default `8px`) — text-only scarcity badges need the extra horizontal air to separate visually.

### 4.4 Family 4 — Production Listing Badges

Badges on **event cards** in search results, browse pages, and homepage carousels. Composed from Base Component variants — no new CSS class needed; just use `vsbadge--contained-{role}`.

| Category | Base Component variant | Color triad | Examples |
|---|---|---|---|
| Value | `contained-status` (Teal) | `--vs-color-accent-container` / `--vs-color-on-accent-container` | 💰 Deals Available · 🎁 Giveaway · 🔥 Selling Fast |
| Scarcity | `contained-secondary` (Magenta) | `--vs-color-secondary-container` / `--vs-color-secondary-dark` | 🔥 99 Tickets Left |
| Popularity | `contained-primary` (Cobalt) | `--vs-color-primary-container` / `--vs-color-on-primary-container` | 👀 20 Fans Viewed |
| Time-Limited | `contained-indigo` + magenta dot | `--vs-color-trust-container` / `--vs-color-on-trust-container` | Newly Released · Presale Now |
| Attributes | `contained-default` (Neutral) | `--vs-color-surface-dim` / `--vs-color-on-surface-2` | Top Matchup · Division Rivalry |

**Time-Limited dot indicator.** Time-Limited badges include an animated dot indicator on the left — a `r=1.5px` solid magenta dot with a pulsing ring expanding from behind it on a 2s loop. Full CSS, markup, and the pulse-timing exception note are in §9.5. `prefers-reduced-motion`: pulse is suppressed (static dot only).

### 4.5 Family 5 — Notification & Count Badges

Overlay badges on icons and avatars. Always `aria-hidden="true"` — count is communicated via the parent's `aria-label` (e.g. `aria-label="Cart, 3 items"`).

| Variant | Size | Bg | Text | Border | Notes |
|---|---|---|---|---|---|
| Count | min 16×16px | `--vs-color-error` | `--vs-color-on-error` | 2px `--vs-color-surface` | E.g. "3" |
| Max Count | min 20×16px | same as Count | same as Count | same as Count | Displays "99+" |
| Dot | 10×10px | `--vs-color-error` | — | 2px `--vs-color-surface` | No text; just signal |
| Online Status | 12×12px | `--vs-color-success` (online) or `--vs-color-on-surface-4` (offline) | — | 2px `--vs-color-surface` | On avatar, bottom-right |

**Type.** Count badges use **`@include t-nano`** — `var(--t-nano-size)` (10px) at `var(--t-nano-w-bold)` (700 Bold). This is the only badge family that uses Nano, because density at small sizes requires maximum weight.

**Border-color rule.** The 2px border on Count/Max-Count/Dot badges should match the **parent surface bg**, not always `--vs-color-surface`:

- On a white toolbar: `--vs-color-surface` (white)
- On a dark hero / dark surface: the corresponding dark token (e.g. `--vs-color-surface-dark`)

This makes the badge appear "punched out" of the parent surface rather than hovering.

## 5. States

Badges are **non-interactive** by default — they don't respond to hover, focus, press, or selected states. The five families share this rule. Web is light-only (Vince, July 7 2026); dark theming is an APP concern.

| State | Behavior | Why |
|---|---|---|
| Default | The badge surface as specced above | The only state badges have |
| Hover / focus / press | None — `cursor: default`; not in tab order | Badges convey status, not actions |
| Loading | Don't render the badge until its data arrives — no skeleton | Badge size is small; a skeleton would create more layout noise than the badge itself |
| Disabled | Doesn't apply — badges aren't enabled/disabled | If the parent context is disabled, the parent dims the badge via `opacity: 0.5` on the wrapping element |
| Animated | Time-Limited dot pulse only (Family 4); Count badge has no enter animation by spec | Decorative motion is reserved for Time-Limited as a deliberate scarcity cue |

If a badge needs to be tappable (rare — e.g., a removable filter chip), use a **Chip**, not a Badge. Chips are the interactive equivalent (`chips-and-filter-row.md`).

## 6. Rules — do / don't

### Color usage

- **Never use color alone** to communicate badge meaning. Pair with an icon, label, or both. WCAG AA contrast is met by all triads when text is paired with the dark-triad value on the light-triad background.
- **Color role mapping** is consistent with the rest of the system: Cobalt = primary action / popularity, Magenta = brand expression / scarcity, Teal = info / value, Indigo = trust / time-limited.

### Type

- All badges except Notification & Count use `t-detail` (12px / 500 Medium). Notification & Count uses `t-nano` (10px / 700 Bold).
- Listing badges override default `line-height` to `1` because they sit inside an 18px-tall row; default 1.667 lh would overflow.

### Shape

- Pill (`var(--vs-radius-full)`) for everything except Deal Score (`2px` rect prefix).
- Deal Score Fantastic uses `2px` rect for the **full** badge (gradient covers score + label).

### Responsive

Badges are **size-stable across breakpoints** — they don't shrink on mobile or grow on desktop. Their text uses `t-detail` (12px) or `t-nano` (10px); padding stays at `2px 8px` (Base) or `3px 8px` (listing) on every breakpoint.

What does change with viewport:

- **Wrapping behavior** of badge rows (e.g., a row of Production Listing badges may wrap to a second line on narrow widths) — this is handled by the parent component (Card, List Item), not the badge itself.
- **Notification badge offset** stays at `top: -6px; right: -6px` regardless of viewport. On small touch targets, the parent icon's hit area may need to expand (handled in Buttons spec, not here).

If a designer ever wants a "smaller badge for mobile" — that's a Notification & Count badge, not a smaller Base Component badge. Don't ship a third size.

### Do

- Use Base Component badges as the default. Reach for specialized families (Deal Score, Listing) only on those specific surfaces.
- Match badge border color to the parent surface for Notification badges.
- Use the dark text triad on light backgrounds — never the mid (border) color for text.
- Pair every color-meaning badge with an icon or text qualifier.

### Don't

- Mix display variants (Contained + Outline) on the same row — pick one.
- Stack Notification badges on top of each other — use Max Count ("99+") instead.
- Use Deal Score format outside ticket-listing context — the score-rect-with-label structure is reserved.
- Hardcode badge type values — reference `--t-detail-*` (12px) or `--t-nano-*` (10px) tokens.
- Use Magenta for Popularity or Cobalt for Scarcity — these are reversed in Production Listing badges by design (Popularity = Cobalt, Scarcity = Magenta).
- Make a badge interactive — if it needs to be tappable, use a Chip instead.
- Let a badge label wrap to two lines. Cut the copy or pick a different primitive.

### When NOT to use this

- Tappable/removable → **Chip** (`chips-and-filter-row.md`).
- Message too long for a glance (past the §8 caps) → **Inline Alert** or **Toast** (`messaging.md`).

### Platform boundary

This spec is **web-only**. The app equivalent is Tags & Chips — `components-tags-chips.md` (other platform) — which has its own shapes, tokens, and dark treatments; never port `vsbadge` classes into app screens.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Label (all families) | Short status text | Family-capped copy per §8; counts ("99 Tickets Left", "20 Fans Viewed") come from real page data — never invented | Never wraps (`white-space: nowrap`); past the cap, rewrite or shorten — or switch to Inline Alert / Toast (`messaging.md`) | Data not yet arrived → don't render the badge at all (no skeleton — §5) |
| Leading icon (Families 1, 3) | Optional small SVG (11×8 check or similar) | `fill="currentColor"` inherits badge text color; `aria-hidden="true"`; `flex-shrink: 0` | — (fixed size) | Omit the icon slot entirely |
| Deal Score `.vsbadge__score` | One-decimal score (e.g. "9.0") | Score→tier classification resolves via `deal-score.md` (shared) — the tier modifier class and label follow from the score, never chosen freely | Fixed content width (widest = "10.0") | Score below 7.0 → render **no badge** |
| Deal Score `.vsbadge__label` | Tier name | Fixed set from tier: Fantastic · Excellent · Great · Very Good | Fixed strings — never free text | — |
| Count (Family 5) | Integer count | Parent's data; semantics carried by parent `aria-label` (badge is `aria-hidden`) | Above 99 → Max Count variant, displays "99+" (3 chars max) | Zero/none → render no badge |
| Dot / Online Status (Family 5) | No text — boolean signal | Unread/live = Dot; presence = Online Status (`--vs-color-success` online · `--vs-color-on-surface-4` offline) | — | No signal → render no badge; offline → offline color |
| Emoji lead (Family 4) | Optional emoji + word ("🔥 99 Tickets Left") | Lead with emoji **plus** the word — never replace the word with the emoji (§8) | Counts toward the §8 label cap (caps table examples include the emoji) | Omit the emoji |

**Never varies with data:** colors, padding, radius, type, dot geometry — all bound by the family/variant class (§4, §9). No performer-imagery slots in any badge family.

## 8. Copy & voice

Badge copy follows `brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know). Badges are the **In-the-Know** surface: short, factual, at-a-glance signals ("Selling Fast", "99 Tickets Left"). Scarcity and time-limited badges state real page data — urgent but never alarmist, never invented.

### Label length

Badge labels must read at a glance. **Cap by family:**

| Family | Max characters | Example at limit |
|---|---|---|
| Base Component | 24 chars | "Verified Premium Seller" |
| Deal Score | label fixed (4 tiers — Fantastic 10.0 / Excellent 9.0–9.9 / Great 8.0–8.9 / Very Good 7.0–7.9; <7.0 no badge) | — |
| Ticket Listing | 16 chars (the row is dense; fight for brevity) | "Lowest Price · S" |
| Production Listing — Scarcity | 18 chars | "99 Tickets Left" |
| Production Listing — Popularity | 16 chars | "20 Fans Viewed" |
| Production Listing — Time-Limited | 14 chars | "Newly Released" |
| Production Listing — Value | 18 chars | "💰 Deals Available" |
| Notification & Count | 3 chars max ("99+") | "99+" |

Past the cap, **rewrite or shorten** — never let a badge wrap to two lines. If the message genuinely can't fit, use an Inline Alert or Toast instead (see `messaging.md`).

### Punctuation & casing

- **Title Case** for multi-word labels ("Selling Fast", not "Selling fast" or "SELLING FAST").
- No trailing punctuation. ("SALE!" is the documented exception — the exclamation is part of the variant identity.)
- No emoji *replacements* of words. Lead with an emoji + word ("🔥 99 Tickets Left"); don't replace the word with the emoji ("🔥99").

## 9. Reference markup & CSS

### 9.1 Base (shared by all `.vsbadge` families)

```css
.vsbadge {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  font-family: var(--t-family);
  font-size: var(--t-detail-size);       /* 12px */
  font-weight: var(--t-detail-w-med);    /* 500 Medium */
  line-height: var(--t-detail-lh);
  letter-spacing: var(--t-detail-ls);
  border-radius: var(--vs-radius-full);
  padding: 2px 8px;
  white-space: nowrap;
  cursor: default;
}
```

### 9.2 Family 1 — Base Component

```css
/* Contained — tint bg, dark text, no border */
.vsbadge--contained-default   { background: var(--vs-color-surface-dim);          color: var(--vs-color-on-surface-2); }
.vsbadge--contained-primary   { background: var(--vs-color-primary-container);    color: var(--vs-color-on-primary-container); }
.vsbadge--contained-secondary { background: var(--vs-color-secondary-container);  color: var(--vs-color-secondary-dark); }
.vsbadge--contained-success   { background: var(--vs-color-success-container);    color: var(--vs-color-on-success-container); }
.vsbadge--contained-error     { background: var(--vs-color-error-container);      color: var(--vs-color-on-error-container); }
.vsbadge--contained-warning   { background: var(--vs-color-warning-container);    color: var(--vs-color-warning-dark); }
.vsbadge--contained-status    { background: var(--vs-color-accent-container);     color: var(--vs-color-on-accent-container); }
.vsbadge--contained-indigo    { background: var(--vs-color-trust-container);      color: var(--vs-color-on-trust-container); }

/* Outline — transparent bg, 1px border, dark text */
.vsbadge--outline-default     { background: transparent; color: var(--vs-color-on-surface-2);          border: 1px solid var(--vs-color-outline-variant); }
.vsbadge--outline-primary     { background: transparent; color: var(--vs-color-on-primary-container);  border: 1px solid var(--vs-color-info); }
.vsbadge--outline-secondary   { background: transparent; color: var(--vs-color-secondary-dark);        border: 1px solid var(--vs-color-secondary); }
.vsbadge--outline-success     { background: transparent; color: var(--vs-color-on-success-container);  border: 1px solid var(--vs-color-success); }
.vsbadge--outline-error       { background: transparent; color: var(--vs-color-on-error-container);    border: 1px solid var(--vs-color-error); }
.vsbadge--outline-warning     { background: transparent; color: var(--vs-color-warning-dark);          border: 1px solid var(--vs-color-warning); }
.vsbadge--outline-status      { background: transparent; color: var(--vs-color-on-accent-container);   border: 1px solid var(--vs-color-on-accent-container); }
.vsbadge--outline-indigo      { background: transparent; color: var(--vs-color-on-trust-container);    border: 1px solid var(--vs-color-trust); }

/* Text — no bg, no border */
.vsbadge--text-default        { background: transparent; color: var(--vs-color-on-surface-2); }
.vsbadge--text-primary        { background: transparent; color: var(--vs-color-on-primary-container); }
.vsbadge--text-secondary      { background: transparent; color: var(--vs-color-secondary-dark); }
.vsbadge--text-success        { background: transparent; color: var(--vs-color-on-success-container); }
.vsbadge--text-error          { background: transparent; color: var(--vs-color-on-error-container); }
.vsbadge--text-warning        { background: transparent; color: var(--vs-color-warning-dark); }
.vsbadge--text-status         { background: transparent; color: var(--vs-color-on-accent-container); }
.vsbadge--text-indigo         { background: transparent; color: var(--vs-color-on-trust-container); }
```

```html
<!-- Contained — with the optional 11×8 leading check icon (fill="currentColor" inherits badge text color) -->
<span class="vsbadge vsbadge--contained-success"><svg width="11" height="8" viewBox="2.4 4.1 11.2 8.3" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" style="flex-shrink:0;"><path d="M11.7699 4.86718C12.0512 4.59984 12.504 4.59984 12.7853 4.86718C13.0716 5.13919 13.0716 5.58401 12.7853 5.85603L6.71389 11.6252C6.41252 11.9116 5.92032 11.8883 5.64984 11.5742L3.16608 8.68955C2.90917 8.39117 2.95573 7.94873 3.2683 7.70572C3.57565 7.46677 4.02625 7.50959 4.27878 7.80287L6.25953 10.1033L11.7699 4.86718Z" fill="currentColor"/></svg>Success</span>

<!-- Outline — icon optional; label-only shown -->
<span class="vsbadge vsbadge--outline-primary">Primary</span>

<!-- Text — label-only -->
<span class="vsbadge vsbadge--text-secondary">Secondary</span>
```

### 9.3 Family 2 — Deal Score

```css
.vsbadge--deal {
  background: transparent;
  border: none;
  border-radius: 0;
  padding: 0;
  font-size: var(--t-detail-size);      /* 12px */
  font-weight: var(--t-detail-w-med);   /* 500 Medium */
  line-height: 1;
  gap: 6px;
  align-self: flex-start;               /* sit at content width inside flex columns — prevents Fantastic gradient from stretching across parent; tightens click area on transparent tiers */
  width: max-content;                   /* explicit fallback for non-flex parents */
}

/* Score prefix pill — the only filled element (except Fantastic) */
.vsbadge__score {
  display: inline-flex;
  align-items: center;
  font-size: var(--t-detail-size);
  font-weight: var(--t-detail-w-med);
  border-radius: var(--vs-radius-2xs);  /* 2px — rx=2 in source SVG; canonical 2xs token (April 2026) */
  padding: 3px 6px;
  line-height: 1;
}

/* Fantastic — gradient covers full badge (score + label both white).
   Brand-moment expression: magenta → cyan. */
.vsbadge--deal-fantastic {
  background: linear-gradient(to top right, var(--vs-magenta-400), #00EAF2);   /* magenta stop = palette token; #00EAF2 = deliberate brand-moment cyan, no semantic-role token (see intro note) */
  border-radius: var(--vs-radius-2xs);   /* 2px — same rect radius as the score prefix */
  padding: 3px 6px;
}
.vsbadge--deal-fantastic .vsbadge__score { background: none; color: var(--vs-color-on-secondary); padding: 0; border-radius: 0; }
.vsbadge--deal-fantastic .vsbadge__label { color: var(--vs-color-on-secondary); }

.vsbadge--deal-excellent .vsbadge__score,
.vsbadge--deal-great     .vsbadge__score { background: var(--vs-color-on-success-container); color: var(--vs-color-on-success); }
.vsbadge--deal-excellent .vsbadge__label,
.vsbadge--deal-great     .vsbadge__label { color: var(--vs-color-on-success-container); }

.vsbadge--deal-verygood  .vsbadge__score { background: var(--vs-color-success-container); color: var(--vs-color-on-success-container); }
.vsbadge--deal-verygood  .vsbadge__label { color: var(--vs-color-on-success-container); }
```

```html
<!-- One badge per tier — modifier + score + label always travel together (deal-score.md) -->
<span class="vsbadge vsbadge--deal vsbadge--deal-fantastic">
  <span class="vsbadge__score">10.0</span>
  <span class="vsbadge__label">Fantastic</span>
</span>

<span class="vsbadge vsbadge--deal vsbadge--deal-excellent">
  <span class="vsbadge__score">9.0</span>
  <span class="vsbadge__label">Excellent</span>
</span>

<span class="vsbadge vsbadge--deal vsbadge--deal-great">
  <span class="vsbadge__score">8.0</span>
  <span class="vsbadge__label">Great</span>
</span>

<span class="vsbadge vsbadge--deal vsbadge--deal-verygood">
  <span class="vsbadge__score">7.5</span>
  <span class="vsbadge__label">Very Good</span>
</span>
```

### 9.4 Family 3 — Ticket Listing

```css
.vsbadge--listing {
  background: transparent;
  border: none;
  /* border-radius: var(--vs-radius-full) inherited */
  padding: 3px 8px;
  line-height: 1;             /* SVG rect is 18px tall — default lh would overflow */
  font-size: var(--t-detail-size);
  /* font-weight inherits 500 Medium from .vsbadge */
  gap: 4px;
}

.vsbadge--listing-value     { background: transparent;                              color: var(--vs-color-on-surface-2);          padding-left: 0; padding-right: 0; }
.vsbadge--listing-deal      { background: var(--vs-color-success-container);        color: var(--vs-color-on-success-container); }
.vsbadge--listing-scarcity  { background: transparent;                              color: var(--vs-color-secondary);             padding-left: 0; padding-right: 0; }
.vsbadge--listing-attribute { background: transparent; border: 1px solid var(--vs-color-outline-variant); color: var(--vs-color-on-surface-2); }
.vsbadge--listing-sale      { background: var(--vs-color-error-container);          color: var(--vs-color-on-error-container); }

/* "Lowest Price in Section" — Medium prefix + Regular suffix */
.vsbadge--listing-price        { background: transparent; color: var(--vs-color-on-success-container); font-weight: var(--t-detail-w-med); padding-left: 0; padding-right: 0; }
.vsbadge--listing-price span   { color: var(--vs-color-on-success-container); font-weight: var(--t-detail-w); }
```

Icon SVGs below are inlined complete from the shipped demo. Single-color glyphs bind `currentColor` — the check inherits the badge text color; the price-drop icon's ink differs from the badge text (§4.3), so its svg wrapper carries `color: var(--vs-color-on-error-container)` and the stroke inherits. The section-front icon is deliberately two-tone as designed and keeps its resolved fills.

```html
<!-- Great Deal — check icon inherits the badge text green via currentColor -->
<span class="vsbadge vsbadge--listing vsbadge--listing-deal">
  <svg width="11" height="8" viewBox="2.4 4.1 11.2 8.3" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" style="flex-shrink:0;"><path d="M11.7699 4.86718C12.0512 4.59984 12.504 4.59984 12.7853 4.86718C13.0716 5.13919 13.0716 5.58401 12.7853 5.85603L6.71389 11.6252C6.41252 11.9116 5.92032 11.8883 5.64984 11.5742L3.16608 8.68955C2.90917 8.39117 2.95573 7.94873 3.2683 7.70572C3.57565 7.46677 4.02625 7.50959 4.27878 7.80287L6.25953 10.1033L11.7699 4.86718Z" fill="currentColor"/></svg>Great Deal
</span>

<!-- Lowest Price in Section — two weights -->
<span class="vsbadge vsbadge--listing vsbadge--listing-price">
  Lowest Price <span>in Section</span>
</span>

<!-- Recent Price Drop — svg wrapper carries on-error-container; stroke = currentColor -->
<span class="vsbadge vsbadge--listing vsbadge--listing-value">
  <svg width="12" height="12" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" style="flex-shrink:0;color:var(--vs-color-on-error-container);"><path d="M13 8.62332V11.069M13 11.069H10.931M13 11.069L10.6782 8.32446C10.4091 8.0065 10.0142 7.8886 9.64967 8.01739L7.02301 8.84675C6.66623 8.9597 6.28558 8.83913 6.02439 8.53044L3 4.59259" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg> Recent Price Drop
</span>

<!-- SALE! -->
<span class="vsbadge vsbadge--listing vsbadge--listing-sale">SALE!</span>

<!-- Scarcity -->
<span class="vsbadge vsbadge--listing vsbadge--listing-scarcity">Best Selling Section</span>

<!-- Attribute — plain -->
<span class="vsbadge vsbadge--listing vsbadge--listing-attribute">Restricted View</span>

<!-- Attribute — with section-front icon (top line matches attribute text; middle/bottom lighter as designed) -->
<span class="vsbadge vsbadge--listing vsbadge--listing-attribute">
  <svg width="12" height="12" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" style="flex-shrink:0;"><path d="M4.82536 5.66664C4.82536 5.42118 5.02435 5.2222 5.26981 5.2222H10.7301C10.9756 5.2222 11.1746 5.42118 11.1746 5.66664C11.1746 5.9121 10.9756 6.11109 10.7301 6.11109H5.26981C5.02435 6.11109 4.82536 5.9121 4.82536 5.66664Z" fill="#474B5E"/><path d="M4.19045 8.07933C4.19045 7.83387 4.38944 7.63489 4.6349 7.63489H11.3651C11.6105 7.63489 11.8095 7.83387 11.8095 8.07933C11.8095 8.32479 11.6105 8.52378 11.3651 8.52378H4.6349C4.38944 8.52378 4.19045 8.32479 4.19045 8.07933Z" fill="#A0A2B3"/><path d="M3.55554 10.492C3.55554 10.2466 3.75453 10.0476 3.99999 10.0476H12C12.2454 10.0476 12.4444 10.2466 12.4444 10.492C12.4444 10.7375 12.2454 10.9365 12 10.9365H3.99999C3.75453 10.9365 3.55554 10.7375 3.55554 10.492Z" fill="#A0A2B3"/></svg> Front of Section
</span>
```

### 9.5 Family 4 — Production Listing (Time-Limited dot)

Production Listing badges are plain Base Component `vsbadge--contained-{role}` markup (§4.4) — only Time-Limited adds elements:

```css
.vsbadge__dot-wrap {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 10px; height: 10px;   /* room for pulse expansion */
  flex-shrink: 0;
}
.vsbadge__dot {
  width: 3px; height: 3px;     /* r=1.5 → 3px diameter */
  border-radius: 50%;
  display: block;
  background: var(--vs-color-secondary);  /* magenta — pulse signal */
}
.vsbadge__dot--pulse {
  position: absolute;
  width: 3px; height: 3px;
  animation: vs-dot-pulse 2s ease-out infinite;
}
.vsbadge__dot--static {
  position: absolute;
}

@keyframes vs-dot-pulse {
  0%   { transform: scale(1);   opacity: 0.7; }
  70%  { transform: scale(3.5); opacity: 0; }
  100% { transform: scale(1);   opacity: 0; }
}

@media (prefers-reduced-motion: reduce) {
  .vsbadge__dot--pulse { animation: none; opacity: 0; }
}
```

> **Pulse timing (`2s ease-out`) is a documented exception** to the `--vs-duration-*` / `--vs-ease-*` token system. The 2-second loop reads as a slow, calm "live data" pulse rather than urgency; the system's longest one-shot token (`--vs-duration-slow` = 340ms) is intentionally far too short for a loop. Loop cadences are a separate dimension from one-shot transition tiers, and ambient/decorative loops are discouraged system-wide — so this stays an explicit, reduced-motion-gated exception. **Do not invent a `--vs-duration-ambient` token here** — a looping "live"/badge cadence belongs to the motion system's forthcoming brand-adjacent recipe family; raise it with Vince rather than adding a local motion primitive.

```html
<span class="vsbadge vsbadge--contained-indigo" style="display:inline-flex;align-items:center;gap:5px;">
  <span class="vsbadge__dot-wrap">
    <span class="vsbadge__dot vsbadge__dot--pulse"></span>
    <span class="vsbadge__dot vsbadge__dot--static"></span>
  </span>
  Newly Released
</span>
```

`prefers-reduced-motion`: pulse is suppressed (static dot only) — wired in CSS above.

### 9.6 Family 5 — Notification & Count

```css
.badge-wrap { position: relative; display: inline-flex; }

.vs-badge {
  position: absolute;
  top: -6px; right: -6px;
  background: var(--vs-color-error);
  color: var(--vs-color-on-error);
  font-size: var(--t-nano-size);          /* 10px */
  font-weight: var(--t-nano-w-bold);      /* 700 Bold */
  letter-spacing: var(--t-nano-ls-bold);
  border-radius: var(--vs-radius-full);
  padding: 1px 5px;
  min-width: 16px;
  text-align: center;
  border: 2px solid var(--vs-color-surface);
  line-height: 14px;
}

.vs-badge--dot {
  width: 10px; height: 10px;
  min-width: 0;
  padding: 0;
  border-radius: 50%;
  top: -2px; right: -2px;
}
```

```html
<!-- Count — parent carries the semantics; the badge itself is aria-hidden -->
<div class="badge-wrap" aria-label="Tickets, 3 notifications">
  <!-- parent icon / avatar goes here -->
  <span class="vs-badge" aria-hidden="true">3</span>
</div>

<!-- Max Count -->
<div class="badge-wrap" aria-label="Notifications, more than 99">
  <span class="vs-badge" aria-hidden="true">99+</span>
</div>

<!-- Dot -->
<div class="badge-wrap" aria-label="Messages, unread">
  <span class="vs-badge vs-badge--dot" aria-hidden="true"></span>
</div>
```

Online Status ships as the values in the §4.5 table (12×12, avatar bottom-right, 2px parent-surface border); it has no dedicated class yet — the demo composes it inline.

## 10. Accessibility

- Decorative badges (visual emphasis only) — `aria-hidden="true"`.
- Semantic badges (Count, status indicators, Deal Score) — communicate value via parent `aria-label`.
- Animated pulse (Time-Limited dot) — suppressed under `prefers-reduced-motion` (wired in §9.5 CSS).
- Icons inside badges — `aria-hidden="true"` (text label carries semantics).
- Badges are not interactive: `cursor: default`, never in the tab order (§5).
- Contrast: WCAG AA is met when text uses the dark-triad value on the light-triad background (§6).

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (labels, scores, counts, emoji leads) and family/variant selection per §4.
> **You may NOT change:** class names, DOM structure, token bindings, color triads, states, dimensions, sub-pixel exceptions (§3.2), or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Changelog

| Version | Date | Changes |
|---|---|---|
| Light-only ruling | July 7 2026 | Dark-mode content removed — web is light-only (Vince, July 7 2026). |
| Sheet-alignment pass | July 7 2026 | Sheet brought back into lockstep (Vince rulings): `--vs-color-warning-light` → `--vs-color-warning-container`; score-rect + Fantastic radius bound to `--vs-radius-2xs` (spec's Fantastic block tokenized to match); Fantastic gradient magenta stop bound to `--vs-magenta-400` in BOTH spec and sheet (deliberate ramp binding — gradient stays magenta even if secondary re-points; token mirrored into the sheet inline `:root`); `prefers-reduced-motion` pulse guard wired in the sheet; Time-Limited dot color moved from inline styles into the `.vsbadge__dot` class; stale sheet copy fixed ("Good" tier row, "Five tiers", scarcity/attributes inversion, lh comment, 9px-pill desc, Fantastic score-text comment); single-color listing icons migrated to `currentColor` (check inherits badge text; price-drop wrapper carries `--vs-color-on-error-container`) — section-front icon stays two-tone as designed; notification demo badges given spec-mandated `aria-hidden="true"` + parent `aria-label`. |
| Phase-2 restructure | July 6 2026 | Poured into the Phase-2 component template — hierarchy/layout only, zero value changes. §7 Dynamic data slots + §8 Copy & voice derived from existing content; contact-sheet filename updated to `vs-web-contact-sheet.html`; source-export filename + motion sub-project cross-refs stripped to the repo provenance ledger (repo-only); §9 markup samples completed with the demo's inline SVGs (previously `<svg ...>` placeholders). |
| 1.2 | May 2026 | Tokenized score-rect `border-radius: 2px` → `--vs-radius-2xs`; added "Sub-pixel exceptions" subsection documenting the deliberate off-grid micro-tunings (gap 5/6, padding 3px 6px / 1px 5px, dot 3×3, notification offset −6/−6); tokenized pulse-loop documentation; added Content rules with per-family label-length cap and Title-Case rule. |
| 1.1 | May 2026 | Tokenization pass: all color triads now reference `--vs-color-*`; added labeled anatomy; added responsive rules; fixed `--vs-color-warning-light` → `--vs-color-warning-container`. |
