# Spacing Tokens (SHARED)

**Platform:** SHARED · **Namespace:** `--vs-space-*` (+ `--vs-bp-*` layout ceiling — one token, consumed by the web package)
**Status:** SOLIDIFIED — v1.0 (May 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Source of truth:** Web — app inherits identical values.

> VS uses an 8px-anchored spacing scale with 2px and 4px sub-grid steps for inline text gaps. The scale is **universal — same tokens, same values on web and app**. All component padding, gaps, and inter-element spacing must reference these tokens rather than hardcoded px — components reference the highest-level token that exists; raw values are defects. The system-wide non-negotiable behind the scale: **all spacing and component dimensions snap to the 8px grid** (revised 2026-04-24) — the only sanctioned off-grid steps are the two sub-grid tokens (`2xs`, `xs`) and the documented 12px compact tier (`md`), each with a specific job (§2).

---

## 1. Token table

### Mental model

VS spacing is **named by t-shirt size** (xs / sm / md / lg / xl / 2xl …), not by px value. The names communicate hierarchy and proportion; the px values are implementation. The 8px grid is the spine — every step from `sm` upward is a multiple of 8. The two sub-grid steps (`2xs` = 2px, `xs` = 4px) exist for inline text adjustments (gaps between glyphs, baseline padding, the kind of detail where 8px would break the visual rhythm).

```
--vs-space-{size}
              │
              └─ 2xs · xs · sm · md · lg · xl · 2xl · 3xl · 4xl · 5xl
```

### Spacing scale

| Token | px | Role | Where it's used |
|---|---|---|---|
| `--vs-space-2xs` | 2 | Sub-grid · inline glyph gap | List-item `Category • # Events` separator; inline icon-text adjustments |
| `--vs-space-xs`  | 4 | Sub-grid · tight gap | Small button icon-label gap; tab-bar top inset; badge-to-icon offset |
| `--vs-space-sm`  | 8 | 8px grid · item gap | Row item spacing (app bar, tab bar); button icon-label gap (M/L); list-item vertical padding |
| `--vs-space-md`  | 12 | Component-edge padding | Chip horizontal padding; app bar L/R padding |
| `--vs-space-lg`  | 16 | Card / list-item padding | Card content padding; list-item L/R padding; Medium button L/R padding; card-to-card gap in lists |
| `--vs-space-xl`  | 24 | Section gap · Large button padding | Large button L/R padding; section vertical rhythm; card-to-card gap in grid views |
| `--vs-space-2xl` | 32 | Panel gutter | Main content area padding; major card padding; hero internal padding |
| `--vs-space-3xl` | 40 | Major section gap | Headline-to-body gap; hero internal vertical rhythm |
| `--vs-space-4xl` | 48 | Page padding | Page-level top/bottom; section breaks in marketing layouts |
| `--vs-space-5xl` | 56 | Generous rhythm | Marketing-page vertical breathing |

Spacing is **theme-independent** — one name, one value in both themes. No `[data-theme="dark"]` overrides exist for any spacing token, and none may be added.

### Layout ceiling

| Token | px | Role | Where it's used |
|---|---|---|---|
| `--vs-bp-xl` | 1440 | Page content max-width / xl breakpoint | Header, footer, listings, banners — page-level layout via `components-navigation.md` · `components-footer.md` · `messaging.md` (web package) |

> `--vs-bp-xl` is consumed by **web** layout only — app screens are edge-to-edge and have no max-width consumer. Confirmed intentional (Vince, July 7 2026): breakpoint tokens are web-only and mirror into the WEB contact sheet only — the mirror-into-both-sheets rule applies to tokens both platforms consume.

### CSS Custom Properties

```css
:root {

  /* ============================================================
     SPACING SCALE — universal across web + app
     8px grid is the spine. 2xs (2) and xs (4) exist for sub-grid
     inline text adjustments. md (12) is the only non-multiple of 8
     above the sub-grid — used for compact padding where 8 is too
     tight and 16 is too loose (chip horizontal padding, tab-bar
     content insets, card meta gaps).
     ============================================================ */

  --vs-space-2xs: 2px;    /* Sub-grid — inline text gap (Category • # Events separator) */
  --vs-space-xs:  4px;    /* Sub-grid — icon-to-label gap on Small buttons, tab-bar top inset */
  --vs-space-sm:  8px;    /* 8px grid — item spacing in rows, icon-to-label on Medium/Large buttons */
  --vs-space-md:  12px;   /* 12px — chip horizontal padding, app-bar L/R padding, compact card meta */
  --vs-space-lg:  16px;   /* 16px — card padding, button L/R padding (Medium), list-item L/R padding */
  --vs-space-xl:  24px;   /* 24px — section gap, button L/R padding (Large), card-internal vertical rhythm */
  --vs-space-2xl: 32px;   /* 32px — main content padding, panel gutter */
  --vs-space-3xl: 40px;   /* 40px — major section gap, hero internal padding */
  --vs-space-4xl: 48px;   /* 48px — page-level top/bottom padding, hero outer gutter */
  --vs-space-5xl: 56px;   /* 56px — generous vertical rhythm in marketing layouts */

  /* ============================================================
     LAYOUT — max content width / breakpoint ceiling
     ============================================================ */
  --vs-bp-xl: 1440px;     /* Page content max-width (header, footer, listings, banners) */

}
```

### Cross-platform audit — same scale, same values

App and web use **identical spacing tokens**. The values audited from source (May 2026):

| Audited component | App value | Token | Notes |
|---|---|---|---|
| App Bar (layout & spacing) | padding L/R 12, item spacing 8 | `--vs-space-md`, `--vs-space-sm` | Matches web |
| List Items (spacing) | padding L/R 16, padding top/bottom 8, item spacing 8 | `--vs-space-lg`, `--vs-space-sm` | Matches web |
| List Items (inline) | Category-Events gap 2 | `--vs-space-2xs` | Matches web |
| Bottom Tab Bar | top inset 4, label gap 22 (≈24), bottom 19 (≈24) | `--vs-space-xs`, `--vs-space-xl` × 2 | Matches web (with 22/19 snapping to xl=24 on the 8px grid) |
| Buttons (Large) | padding L/R 24 | `--vs-space-xl` | Matches web |
| Buttons (Medium) | padding L/R 16 | `--vs-space-lg` | Matches web |
| Buttons (Small) | padding L/R 12 | `--vs-space-md` | Matches web |

**Conclusion:** No spacing differences between platforms. The scale is genuinely universal.

## 2. Usage rules

### The 8px-grid non-negotiable

**All spacing and component dimensions snap to 8** (revised 2026-04-24). The sanctioned exceptions, in full:

- **Sub-grid steps `2xs` (2) and `xs` (4)** — inline text adjustments only (glyph gaps, baseline padding), where forcing 8 breaks visual rhythm.
- **`md` (12)** — the compact-padding tier where 8 is too tight and 16 is too loose (chip horizontal padding, app-bar content insets, card meta gaps).

Nothing else. There is no 6, no 20, no 36 — see Anti-patterns below and §3.

### Choosing a token — inside a component

- **Icon ↔ label** — usually `sm` (8) on Medium/Large, `xs` (4) on Small
- **Component padding (horizontal)** — `md` (12) for chips/app bar, `lg` (16) for inputs/cards/medium buttons, `xl` (24) for large buttons
- **Component padding (vertical)** — match the horizontal in most cases; small buttons may use `xs` (4) to keep height down
- **Inline text gaps** — `2xs` (2) or `xs` (4); never `sm` or larger for adjacent glyphs

### Choosing a token — between components

- **Adjacent items in a row** — `sm` (8) default, `xs` (4) when items are visually grouped
- **Adjacent cards in a list** — `lg` (16) default (compact lists), `xl` (24) for breathable lists
- **Section gap (related content)** — `xl` (24) to `2xl` (32)
- **Section gap (different content kinds)** — `3xl` (40) to `4xl` (48)
- **Hero / page-top margin** — `4xl` (48) to `5xl` (56)

### Anti-patterns

- **Don't use `md` (12) in places `lg` (16) makes more sense.** 12 is for the chip/app-bar/compact tier. Cards and list items live at 16.
- **Don't snap to the 8px grid inside text.** Letter-to-letter spacing, glyph-to-glyph gaps, and baseline padding belong on the sub-grid (`2xs` / `xs`). Forcing 8 here breaks visual rhythm.
- **Don't introduce new spacing values.** If you need 20 or 36, you almost always mean `lg` (16) or `xl` (24) or `2xl` (32). If a new value is genuinely needed, propose it as a token rather than hardcoding.
- **Don't use spacing tokens for non-spacing properties.** They're for `padding`, `margin`, `gap`, `top/right/bottom/left` (positional). Not for `font-size`, not for `width`/`height` (use shape or component tokens instead).

### Worked anatomies

#### App Bar (48 tall)
```
┌────────────────────────────────────────────────────────┐
│ ←─12─→ [back]  ←─8─→  Title…  ←─8─→  [icon]  ←─12─→  │   48 tall
└────────────────────────────────────────────────────────┘
       --vs-space-md          --vs-space-sm
```

#### List item (Search variant)
```
┌──────────────────────────────────────────────────┐
│  ↕16  [avatar]  ←─8─→  Name              ↕8     │
│                        Category•#Events  ↕8     │  ← --vs-space-sm vertical padding
└──────────────────────────────────────────────────┘
   ←─16─→                  ←─2─→
   --vs-space-lg          --vs-space-2xs (between Category and # Events)
```

#### Bottom Tab Bar (80 visible + safe area)
```
┌─────────────────────────────────────────┐
│       ↕4  [pill+icon]  (24 tall)        │   ← --vs-space-xs top
│       ↕22 (gap to label)                │   ← --vs-space-xl (rounds up from source 22)
│       Label (16 tall)                   │
│       ↕19 (bottom + home-indicator)     │   ← --vs-space-xl (source 19 + home-indicator; snaps to 24 on the 8px grid)
└─────────────────────────────────────────┘
```

### Requesting a new token

**Agents never mint tokens.** If no existing step fits (a genuine new value, not a 20/36 that really means an existing step), flag "I need X" to the parent/Vince with the use-case — the parent owns the `--vs-space-*` namespace.

### Contact-sheet sync

New spacing tokens must be manually mirrored into **both** contact sheets' inline `:root` (`vs-web-contact-sheet.html` (web package) · `vs-app-contact-sheet.html` (app package)) — `sync-bundles.sh` does NOT do this. Both sheets currently carry the full 10-step scale.

## 3. Anti-drift contract

> Consume tokens by name only. Never restate resolved px in a component spec except as a parenthetical comment. Never invent steps — the scale is exactly **2 / 4 / 8 / 12 / 16 / 24 / 32 / 40 / 48 / 56** (`--vs-space-6xl` does not exist because the scale ends at `5xl` = 56; 20 and 36 do not exist at all — check the table, don't extrapolate). Spacing tokens bind only to spacing properties (`padding` / `margin` / `gap` / positional offsets) — never to `font-size` or `width`/`height`. Off-grid values outside `2xs` / `xs` / `md` are defects, not exceptions.
