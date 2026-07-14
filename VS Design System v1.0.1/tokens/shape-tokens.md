# Shape Tokens (SHARED)

**Platform:** SHARED · **Namespaces:** `--vs-radius-*` (the radius size scale) · `--vs-border-width-*` (stroke widths for framed containers — one token, July 2026)
**Status:** SOLIDIFIED — v2.1 (July 2026: concentric-corner rule + `--vs-border-width-frame`) · v2.0 June 2026 · Phase-2 restructure July 6 2026 (layout only — zero value changes)

> One radius scale, named by size. Components reference the size step directly (`--vs-radius-md`), not a component-specific alias. A single scale keeps web and app in lockstep and makes any future change a one-line edit. Components reference the highest-level token that exists; raw pixel radii in component specs or demos are defects.

---

## 1. Token table

Shape tokens are **theme-invariant**: one name, one value — identical in light and dark. No `[data-theme]` overrides exist on this axis, and none are permitted.

| Token | Value (light = dark) | Role / use |
|---|---|---|
| `--vs-radius-none` | 0px | No rounding — full-bleed image crops, edge-flush panels |
| `--vs-radius-2xs` | 2px | Hairline rounding — inline image corners (logo, venue thumbnail), ticket-listing rails (locked April 2026) |
| `--vs-radius-xs` | 4px | Buttons (all variants), **web** icon buttons/FABs (app Icon Button is circular — `--vs-radius-full`), tooltips, text inputs (both platforms), app snackbar, **web rect chips (the favored chip shape — Vince, July 7 2026)**, table cells |
| `--vs-radius-sm` | 8px | Web toast, dropdown menus |
| `--vs-radius-md` | 12px | Secondary / compact cards, supporting panels |
| `--vs-radius-lg` | 16px | Primary content cards, dialogs/modals, bottom-sheet body |
| `--vs-radius-xl` | 24px | Hero surfaces, carousels, bottom-sheet top corners, marketing banners |
| `--vs-radius-full` | 9999px | Pills, badges, pill chips (secondary shape — rounded rectangles favored), fully-round avatars/handles |

### Mental model

VS shape tokens are a **t-shirt size scale**. There is exactly one token per radius value; pick the step that matches the surface size. The token name signals *how round*, and the guidance in this file signals *what uses it* — but the guidance is documentation, not extra tokens.

```
--vs-radius-{step}
              │
              └─ none · 2xs · xs · sm · md · lg · xl · full
                 0      2     4    8    12   16   24   9999
```

### Copy-paste reference — canonical CSS

```css
:root {

  /* ============================================================
     RADIUS SIZE SCALE — the complete, canonical set.
     One token per value. Reference these directly in components.
     ============================================================ */

  --vs-radius-none: 0px;      /* No rounding — full-bleed image crops, edge-flush panels */
  --vs-radius-2xs:  2px;      /* Hairline rounding — inline image corners (logo, venue thumbnail), ticket-listing rails (locked April 2026) */
  --vs-radius-xs:   4px;      /* Buttons, WEB icon buttons/FABs (app Icon Button = full/circular), tooltips, text inputs (both platforms), app snackbar, web rect chips (favored), table cells */
  --vs-radius-sm:   8px;      /* Web toast, dropdown menus */
  --vs-radius-md:   12px;     /* Secondary / compact cards, supporting panels */
  --vs-radius-lg:   16px;     /* Primary content cards, dialogs/modals, bottom-sheet body */
  --vs-radius-xl:   24px;     /* Hero surfaces, carousels, bottom-sheet top corners, marketing banners */
  --vs-radius-full: 9999px;   /* Pills, badges, pill chips (secondary shape), fully-round avatars/handles */

}
```

That is the entire radius system. There are no component-specific radius tokens and no directional radius tokens — when a surface needs only some corners rounded (e.g. a bottom sheet rounded on top, squared on the bottom), write the longhand directly from the scale:

```css
/* Bottom sheet — top corners only */
border-radius: var(--vs-radius-xl) var(--vs-radius-xl) 0 0;
```

### Border-width tokens — framed containers

One stroke-width token exists (minted July 2026 for the framed-container "highlight frame" recipe — `shared/marketing-frame.md`):

| Token | Value | Role / use |
|---|---|---|
| `--vs-border-width-frame` | 2px | Stroke width for any deliberate **framed container** — a decorative gradient/solid stroke drawn around a surface (marketing-frame recipe; the Seat Listing `--highlight` 2px frame is the same width). NOT for hairline component borders (inputs, cards, chips keep their spec'd 1px borders — those are component styling, not frames). |

```css
:root {
  --vs-border-width-frame: 2px;   /* framed-container stroke — see the concentric-corner rule below */
}
```

Theme-invariant, like every shape token. 2px sits on the spacing sub-grid (= `--vs-space-2xs`) — a deliberate value, not a scale; if a different frame weight is ever needed, propose a new size-named token, never a one-off value.

### Concentric-corner rule — stroked / framed containers (HARD RULE)

> **Decisions log — Vince, July 8 2026.** Whenever a container carries a visible stroke/frame, the **inner surface's corner radius = outer radius − stroke width**. E.g. `--vs-radius-sm` (8px) outer with a `--vs-border-width-frame` (2px) stroke → **6px** inner. **Never reuse the outer radius on the inner surface** — equal radii make the stroke visibly thicken at the corners (the "asymmetric corner" defect seen in a tested marketing email). The rule is geometric and **independent of which stroke-width or color/gradient token is applied** — it holds for any radius step, any stroke width, any paint.

```css
/* Concentric inner radius — always derived, never restated as a second raw value */
border-radius: calc(var(--vs-radius-sm) - var(--vs-border-width-frame));   /* 8 − 2 = 6px inner */
```

Two implementation notes:

- **CSS single-element frames get this for free.** `border: <w> solid transparent` + a `padding-box` surface layer follows the CSS background-clip geometry, which is inherently concentric — see the reference recipe in `shared/marketing-frame.md` §9.
- **Nested-element frames (e.g. email nested tables) must compute it explicitly.** The inner element's radius is written as `calc(outer − stroke)` (or the resolved value with a comment showing the math) — see the email adaptation in `shared/marketing-frame.md` §9.

---

## 2. Usage rules

### Component → step quick map

Documentation only — these all resolve to a scale token, not a separate alias.

| Component | Step | Value |
|---|---|---|
| Button (all variants) | `--vs-radius-xs` | 4px |
| Web Icon Button / FAB | `--vs-radius-xs` | 4px |
| Tooltip | `--vs-radius-xs` | 4px |
| App text input / select | `--vs-radius-xs` | 4px |
| Web text input / select | `--vs-radius-xs` | 4px — canonical Figma Text Field spec (Vince, July 7 2026); superseded the earlier 8px reading |
| App Snackbar | `--vs-radius-xs` | 4px — per its spec + sheet (`components-snackbar.md`, app package) |
| Chip — rounded rect | `--vs-radius-sm` | 8px |
| Toast (web) | `--vs-radius-sm` | 8px |
| Dropdown Menu | `--vs-radius-sm` | 8px |
| Supporting / compact card | `--vs-radius-md` | 12px |
| Primary content card | `--vs-radius-lg` | 16px |
| Dialog / Modal | `--vs-radius-lg` | 16px |
| Bottom Sheet (top corners) | `--vs-radius-xl` | 24px |
| Hero image / carousel | `--vs-radius-xl` | 24px |
| Chip — pill / filter | `--vs-radius-full` | 9999px |
| Toggle / Segmented ends | `--vs-radius-full` | 9999px |
| Badge / notification dot | `--vs-radius-full` | 9999px |
| App Icon Button | `--vs-radius-full` | circular (app spec) |

> **Input radius — UNIFIED (July 7 2026):** both platforms' text inputs are `--vs-radius-xs` (4px). App measured `rx=4` from source; web was corrected from an earlier 8px reading to 4px per the canonical Figma Text Field spec supplied by Vince. Both reference the scale directly — no input alias. (Chips remain `--vs-radius-sm` 8 on web; app chips per their spec.)

### Requesting a new step

**Agents never mint tokens** — if no step fits a surface, flag "I need X" to the parent/Vince rather than hardcoding a value or inventing a token. If a genuinely new size is needed, it enters the scale as a new size-named step (e.g. a `3xs`), never as a component-named alias or a one-off value.

### Contact-sheet sync

New or changed tokens must be manually mirrored into both contact sheets' inline `:root` — `vs-web-contact-sheet.html` (web package) and `vs-app-contact-sheet.html` (app package). `sync-bundles` does NOT do this. (Shape tokens are theme-invariant, so no `[data-theme="dark"]` mirror entry is needed for this axis.)

### Migration note (June 2026)

The previous component-named aliases (`--vs-radius-button`, `--vs-radius-input`, `--vs-radius-card-primary`, `--vs-radius-modal`, `--vs-radius-sheet`, `--vs-radius-pill`, `--vs-radius-sharp`, etc.) and the directional variants were **retired**. Everything migrated to the size scale: `sharp`/`button`/`icon-button`/`tooltip` → `xs`; `input`/`chip`/`toast`/`menu` → `sm`; `card-secondary` → `md`; `card`/`card-primary`/`modal` → `lg`; `sheet`/`hero` → `xl`; `pill`/`badge`/`toggle` → `full`. Both web and app now reference this scale directly.

### Design rationale

**Why 4px (`xs`) for buttons?**
VS buttons are action-focused — decisive and geometric, not soft. 4px removes the harsh corner without looking bubbly. The fill carries the energy; the shape stays grounded. (Locked by brand constraints — buttons are always 4px.)

**Why 9999px (`full`) for filter chips and toggles?**
Selection-state indicators, not calls to action. The pill shape signals "tag / label" rather than "click to do something," matching the established ticketing UI convention.

**Why 16px (`lg`) for cards?**
Content cards contain photography — 16px softens the hard photographic edge and reinforces the VS "rounded but not toy-like" aesthetic. A consistent 16px across card types creates visual coherence in grids and lists.

**Why 24px (`xl`) for hero / sheet?**
Large surfaces need proportionally larger rounding for the same visual softness. At hero or full-height-sheet scale, 16px barely registers; 24px holds the VS character.

**Why a single size scale (June 2026 change)?**
Component-named aliases (`--vs-radius-card-primary`, `--vs-radius-modal`, …) duplicated the same handful of values under many names, drifted from the inline contact-sheet mirror, and were largely unused on the app side. Collapsing to one named-by-size scale removes the drift, keeps web + app identical, and turns any future radius change into a one-line token edit.

---

## 3. Anti-drift contract

> **Radius is ONE size scale — `none / 2xs / xs / sm / md / lg / xl / full` — and nothing else.** Component-named radius aliases (`sharp`, `pill`, `button`, `input`, `card`, `modal`, `sheet`, `toggle`, and kin) were abolished June 24 2026 and must NEVER be reintroduced. The component → step map in §2 is documentation; the token is always the size step. One name per value.
>
> - **Consume tokens by name only.** Never hardcode pixel radii; never restate a resolved px value in a component spec except as a parenthetical comment.
> - **Never invent steps.** The scale ends where the token table says (`--vs-radius-3xl` does not exist — check §1, don't extrapolate). If no step fits, propose a new step (e.g. a `3xs`) rather than a one-off value — surface it to Vince first.
> - **No directional or component-specific tokens.** Partial-corner rounding is written longhand from the scale (§1), never minted as a token.
> - **Don't use `--vs-radius-xs` (4px) on content cards** — 4px at card scale reads as unintentionally low-fidelity. Cards are `md`/`lg`.
> - **Don't use `--vs-radius-full` on buttons** — VS buttons are not pill-shaped. Pills belong to chips/toggles/badges.
> - **No theme forks.** Shape tokens are theme-invariant; never add `[data-theme]` overrides to this axis.
> - **Framed containers obey the concentric-corner rule (§1).** Inner radius = outer radius − stroke width, always derived via `calc()` (or documented math in non-CSS media) — never the outer radius restated on the inner surface.
> - **`--vs-border-width-frame` is the only border-width token.** It is for deliberate decorative frames (marketing-frame recipe), not a general border scale — component hairlines stay per-component styling. A new frame weight enters as a new named token via Vince, never a raw value.
> - **Email/marketing use:** these tokens may serve as a tailored base per the package router's email/marketing mode — tailor at the consuming template, never by forking the scale.

---

## Decisions log

| Date | Decision |
|---|---|
| July 8 2026 (Vince) | **Concentric-corner rule codified** for any stroked/framed container: inner radius = outer radius − stroke width (8px outer − 2px stroke → 6px inner); never reuse the outer radius inside. Rule is independent of the stroke-width or paint token applied. Prompted by a tested marketing email that shipped per-cell corner radii on a gradient strip. |
| July 8 2026 (Vince, parent-authorized mint) | **`--vs-border-width-frame: 2px`** minted as the framed-container stroke width — the parameterized stroke slot for `shared/marketing-frame.md` (and the width already used by the Seat Listing `--highlight` frame). First and only `--vs-border-width-*` token. |

---

## Superseded values (footnote — never build from this section)

| Superseded item | Stale value | Current value | When / why dropped |
|---|---|---|---|
| Header namespace claim | "`--vs-radius-*` (the only shape sub-namespace — no other shape tokens exist)" | `--vs-radius-*` + `--vs-border-width-*` (one token: `--vs-border-width-frame`) | July 2026 — border-width token minted for the marketing-frame recipe (Vince, July 8 2026). |
