# Progress Bar (App) — Account Tier

**Platform:** APP · **Category:** Rewards · account-tier / loyalty progress indicator
**Status:** SOLIDIFIED — v1.1 (June 17 2026 refocus · per-tier logic corrected July 1 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Feedback panel → Progress Bar section
**Composes:** — (primitive; the head row binds `--t-minor-*` type tokens only) · **Composed by:** Profile screen (`screen-profile.md` — Rewards summary; adds a screen-scoped goal numeral and hides the final stamp beneath it) · App Bar rewards pill (`components-app-bar.md` — consumes this file's tier→color mapping)

> The Progress Bar shows a member's **account tier** in the Rewards program: the more they buy, the higher their tier, the more perks they unlock. **Each tier has its OWN progress bar showing how close the member is to moving up to the next tier.** The bar is a pill-capped track with a **tier-colored fill** (the fill is the *current* tier's color) whose width = progress toward the next tier, plus evenly-spaced **stamp** milestones. **The number of stamps varies per tier** (they are the milestones to the next tier — e.g. Super Fan = 10), and each of the four tiers has its own color. It is NOT a general progress pattern: step-based flows (search → seats → checkout) use the **Stepper**, and system progress (uploads, page load) is deferred — see "Deferred / out of scope" below.

---

## 1. Purpose & where used

Communicates Rewards-tier progress: which tier the member is in, and how close they are to moving up. Appears in the Feedback panel of the contact sheet and on the Profile screen's Rewards summary (`screen-profile.md`); the App Bar rewards pill (`components-app-bar.md`) reuses the same tier→color mapping. This bar is **Rewards-screen-coupled** — tier names, the per-tier stamp milestone counts, and the four tier colors are part of the Rewards loyalty system, not a general progress pattern.

## 2. Anatomy

```
  Rising Star                         2 of 6   ← optional head: tier name + stamp count
┌──────────────────────────────────────┐
│██████•███████•░░░░•░░░░•░░░░•░░░░░░░░░│  ← track h24 · pill caps · tier fill animates width
└──────────────────────────────────────┘
   track --vs-dark-20 · fill = tier color
   earned dots = white (over fill) · locked dots = --vs-dark-50
```

*(Diagram counts are illustrative — the stamp count is a per-tier input; see §4.)*

| Part | Class | Notes |
|---|---|---|
| Track | `.vs-progress` | Pill, h24, `overflow:hidden`, `position:relative`. Carries `role="progressbar"` and the tier modifier. |
| Tier fill | `.vs-progress__fill` | Pill, `width:n%` inline = progress through current tier; animates `width` `--vs-duration-base` / `--vs-ease-standard`. |
| Stamp track | `.vs-progress__stamps` | Absolute overlay, `space-between`, 16px inline padding, `pointer-events:none`, `aria-hidden`. Holds the tier's stamp dots (count is a per-tier input — it varies). |
| Stamp dot | `.vs-progress__stamp` | 4×4 pill. Locked = `--vs-dark-50` / dark `--vs-white-50`. |
| Earned stamp | `.vs-progress__stamp--earned` | Sits over the fill → `--vs-white` (both themes). |
| Field wrapper | `.vs-progress-field` | Optional — adds tier name + stamp-count head above the bar. |
| Head | `.vs-progress-field__head` | `space-between` row. |
| Tier name | `.vs-progress-field__label` | `--t-minor` bold, `on-surface`. |
| Stamp count | `.vs-progress-field__value` | `--t-minor`, `on-surface-2` (e.g. "2 of 6"). |

## 3. Dimensions & tokens

**Measured geometry (from source SVG, 343-wide artboard).** The three geometry constants are declared as scoped `--vs-progress-*` vars on `.vs-progress` — never minted as global tokens.

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Track height | `--vs-progress-track-h: 24px` /* component-locked */ | — | track path y70→y94 |
| Track radius | `--vs-radius-full` | `9999px` (full pill at h24 = r12) | caps on track + fill + dots |
| Track bg | `--vs-dark-20` · dark `--vs-white-20` | `#04092C33` · `#FFFFFF33` | dark override via `[data-theme="dark"]` |
| Fill | same height + pill radius | — | width = progress through current tier |
| Fill color | tier modifier → `--vs-color-{secondary\|success\|primary\|trust}` | see §4 tier table | theme-resolved automatically |
| Stamp dot | `--vs-progress-stamp-d: 4px` /* component-locked */ | — | 4×4, pill radius (`<rect w4 h4 rx2>`) |
| Stamp locked | `--vs-dark-50` · dark `--vs-white-50` | `#04092C7F` · `#FFFFFF7F` | over empty track |
| Stamp earned | `--vs-white` | `#FFFFFF` (both themes) | over the colored fill |
| Stamp count | **per-tier — VARIES** (Super Fan = 10; one source row shows 6) | — | count is a per-tier input; dots lay out `space-between` |
| Stamp step | fluid — `space-between` across the track (any N) | — | even spacing (6-stamp example x = 20 / 81.4 / … / 327) |
| Stamp end-inset | `--vs-progress-stamp-inset: 16px` /* component-locked */ | — | first dot x20 vs track x4 |
| Tier-name row | below bar, ~22px band | — | source tier-name row |
| Head spacing | `--vs-space-sm` | `8px` | `margin-bottom` on the head row |
| Tier name type | `--t-minor-size/lh/ls-bold/w-bold` + `--vs-color-on-surface` | 14 bold · `#04092C` · white | emphasised |
| Stamp count type | `--t-minor-size/lh/ls/w` + `--vs-color-on-surface-2` | 14 · `#474B5E` · white@70% | secondary |
| Fill animation | `--vs-duration-base` · `--vs-ease-standard` | `220ms` · `cubic-bezier(0.3, 0, 0, 1)` | width transition; snaps under reduced motion |

Dark contrast is evaluated against `--vs-color-surface` (`#101435`), the raised surface the bar sits on. Track `white @ 0.2` and locked dots `white @ 0.5` clear the surface with adequate separation; tier fills keep their semantic tokens. No new tokens added.

## 4. Variants & modifiers

### The four tiers

| Tier | Fill color | Token | Source hex |
|---|---|---|---|
| **Rising Star** (entry) | Magenta | `--vs-color-secondary` | `#CE3197` |
| **Super Fan** | Green | `--vs-color-success` | `#4AC76D` |
| **Icon** | Cobalt | `--vs-color-primary` | `#277CF4` |
| **Surprise Tier** (top) | Indigo | `--vs-color-trust` | `#5D50CB` |

The four source fills map cleanly onto existing semantic roles — no invented colors. `--vs-color-trust` (Indigo) is the rewards/guarantee role per `color-tokens.md`, appropriate for the top "Surprise" tier. Colors confirmed by Vince.

### Modifiers (set the tier color on `.vs-progress`)

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Rising Star (default) | `.vs-progress--tier-rising` | fill → `--vs-color-secondary` | member's current tier = Rising Star (no modifier also resolves to this) |
| Super Fan | `.vs-progress--tier-fan` | fill → `--vs-color-success` | member's current tier = Super Fan |
| Icon | `.vs-progress--tier-icon` | fill → `--vs-color-primary` | member's current tier = Icon |
| Surprise Tier | `.vs-progress--tier-surprise` | fill → `--vs-color-trust` | member's current tier = Surprise Tier |
| Bare bar | `.vs-progress` alone | no head row | the consumer supplies its own labeling (e.g. the Profile Rewards summary) |
| With head | wrap in `.vs-progress-field` | adds tier name + stamp-count row above the bar | standalone placement — the bar must carry its own tier name |

**Selection is data-driven, never aesthetic:** the tier modifier is always the member's **current** tier — never hand-pick a tier color (the tier→color mapping in this file is canonical; the App Bar rewards pill applies the same mapping).

**Per-tier bars — corrected logic (Vince, July 1 2026):** each tier has its **own** progress bar showing how close the member is to **moving up to the next tier**. The **fill is the current tier's color** (Rising Star `#CE3197` magenta → Super Fan `#4AC76D` green → Icon `#277CF4` cobalt → Surprise `#5D50CB` indigo). The **number of stamps (milestones) is defined per tier and VARIES — it is NOT a fixed 6** (e.g. the Profile screen's Super Fan bar shows **10** stamps). The source stacks one illustrative row per tier; treat the stamp count as a **per-tier input**, not a constant. Progress = earned stamps ÷ that tier's total. (The earlier "six stamps, four static bars" framing was wrong — corrected here and down to the demo.)

## 5. States

Non-interactive — no hover/press/focus treatments. Theme resolves via `[data-theme]` (Approach A) — never side-by-side markup.

| State | Treatment |
|---|---|
| In-tier progress | Fill width = progress through current tier; earned stamps (left of fill) read white, locked stamps muted. Pair with tier name + count — never color alone. |
| Tier complete | All of the tier's stamps earned, fill at 100% in the tier color. |
| Locked stamp | Muted dot (`--vs-dark-50` / `white-50`) over empty track. |
| Earned stamp | White dot over the colored fill. |
| Reduced motion | Fill snaps into place (no `width` transition). |

## 6. Rules — do / don't

- **Fill = the CURRENT tier's color, always** — apply the matching `--tier-*` modifier from §4; never hand-pick a color.
- **Stamp count is a per-tier input** — never assume a fixed count; dots lay out `space-between`, so any N works with no CSS change.
- **Never rely on tier color alone** — always pair the bar with the tier name (and ideally the stamp count).
- This bar is **Rewards-screen-coupled** — tier names, per-tier stamp milestone counts, and the four tier colors belong to the Rewards loyalty system.
- **When NOT to use:** step-based flows (search → seats → checkout) use the **Stepper**, not this bar. Do not repurpose this bar for system progress (uploads, page load) — that is deferred (see "Deferred / out of scope").
- Platform boundary: this spec is app-only; the web system-progress primitive is `messaging.md` Part B (other platform).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Tier modifier | `--tier-{rising\|fan\|icon\|surprise}` on `.vs-progress` | member's **current** Rewards tier (§4 mapping) | fixed set of 4 | no modifier = Rising Star default |
| Tier name | `.vs-progress-field__label` text | canonical tier name matching the modifier (Rising Star · Super Fan · Icon · Surprise Tier) | fixed vocabulary — never truncates | omit the head only in the bare-bar variant (§4) |
| Stamp count text | `.vs-progress-field__value` — "{earned} of {total}" | earned + per-tier total from Rewards data (e.g. "3 of 10") | short numeric string — no truncation | — |
| Fill width | inline `style="width:n%"` on `.vs-progress__fill` | earned ÷ tier total | 0–100% | CSS default `width:0%` (no stamps earned) |
| Stamp dots | N `.vs-progress__stamp` spans; first {earned} carry `--earned` | N = the tier's milestone count (per-tier input) | any N — `space-between` layout absorbs it | — |
| ARIA values | `aria-valuenow` + `aria-label` on `.vs-progress` | mirror fill % and tier + count (see §10) | — | — |

Never varies: track/dot/inset geometry (§3 component-locked values), the tier→color mapping, earned-stamp white.

## 8. Copy & voice

- **Tier name:** one of the four canonical tier names, Title Case as given — Rising Star · Super Fan · Icon · Surprise Tier. Never invent or abbreviate tier names.
- **Stamp count:** the pattern "{earned} of {total}" with lowercase "of" (e.g. "2 of 6", "3 of 10").
- No free-form copy slots — both text slots are data-driven. Any surrounding Rewards copy lives with the consuming screen and follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know).

## 9. Reference markup & CSS

```html
<!-- Variant: with head (field wrapper). Super Fan tier (Green), 3 of 10 stamps
     earned toward the next tier (Icon). Stamp count is per-tier — Super Fan = 10.
     Fill = current tier's color. Swap the --tier-* modifier + label per §4. -->
<div class="vs-progress-field">
  <div class="vs-progress-field__head">
    <span class="vs-progress-field__label">Super Fan</span>
    <span class="vs-progress-field__value">3 of 10</span>
  </div>
  <div class="vs-progress vs-progress--tier-fan" role="progressbar"
       aria-valuenow="30" aria-valuemin="0" aria-valuemax="100"
       aria-label="Super Fan tier: 3 of 10 stamps earned toward the next tier">
    <div class="vs-progress__fill" style="width:30%;"></div>
    <div class="vs-progress__stamps" aria-hidden="true">
      <span class="vs-progress__stamp vs-progress__stamp--earned"></span>
      <span class="vs-progress__stamp vs-progress__stamp--earned"></span>
      <span class="vs-progress__stamp vs-progress__stamp--earned"></span>
      <span class="vs-progress__stamp"></span>
      <span class="vs-progress__stamp"></span>
      <span class="vs-progress__stamp"></span>
      <span class="vs-progress__stamp"></span>
      <span class="vs-progress__stamp"></span>
      <span class="vs-progress__stamp"></span>
      <span class="vs-progress__stamp"></span>
    </div>
  </div>
</div>

<!-- Variant: bare bar (no head) — the consumer supplies its own labeling
     (e.g. the Profile screen's Rewards summary). Same tier + count contract. -->
<div class="vs-progress vs-progress--tier-fan" role="progressbar"
     aria-valuenow="30" aria-valuemin="0" aria-valuemax="100"
     aria-label="Super Fan tier: 3 of 10 stamps earned toward the next tier">
  <div class="vs-progress__fill" style="width:30%;"></div>
  <div class="vs-progress__stamps" aria-hidden="true">
    <span class="vs-progress__stamp vs-progress__stamp--earned"></span>
    <span class="vs-progress__stamp vs-progress__stamp--earned"></span>
    <span class="vs-progress__stamp vs-progress__stamp--earned"></span>
    <span class="vs-progress__stamp"></span>
    <span class="vs-progress__stamp"></span>
    <span class="vs-progress__stamp"></span>
    <span class="vs-progress__stamp"></span>
    <span class="vs-progress__stamp"></span>
    <span class="vs-progress__stamp"></span>
    <span class="vs-progress__stamp"></span>
  </div>
</div>
```

Full token-bound CSS (matches the shipped contact-sheet block — `[data-theme="dark"]` + reduced-motion included):

```css
/* ----------------------------------------------------------------
   1. ACCOUNT-TIER PROGRESS BAR  (track + tier fill)
   ---------------------------------------------------------------- */

.vs-progress {
  /* component-locked geometry from source SVG (343-wide artboard) */
  --vs-progress-track-h: 24px;       /* component-locked: track path y70→y94 */
  --vs-progress-stamp-d: 4px;        /* component-locked: <rect w4 h4 rx2> */
  --vs-progress-stamp-inset: 16px;   /* component-locked: first dot x20 vs track x4 */

  position: relative;
  width: 100%;
  height: var(--vs-progress-track-h);
  background: var(--vs-dark-20);     /* #04092C @ 0.2 — light track */
  border-radius: var(--vs-radius-full);
  overflow: hidden;
}

/* Tier fill — width = progress through current tier (set inline
   via style="width:n%"). Default = Rising Star (Magenta). */
.vs-progress__fill {
  height: 100%;
  width: 0%;
  background: var(--vs-color-secondary);   /* default = Rising Star */
  border-radius: var(--vs-radius-full);
  transition: width var(--vs-duration-base) var(--vs-ease-standard);
}

/* Per-tier fill color — 4 confirmed tiers → existing semantic roles */
.vs-progress--tier-rising   .vs-progress__fill { background: var(--vs-color-secondary); } /* Magenta */
.vs-progress--tier-fan      .vs-progress__fill { background: var(--vs-color-success);   } /* Green   */
.vs-progress--tier-icon     .vs-progress__fill { background: var(--vs-color-primary);   } /* Cobalt  */
.vs-progress--tier-surprise .vs-progress__fill { background: var(--vs-color-trust);     } /* Indigo  */

/* ----------------------------------------------------------------
   2. STAMP MILESTONE MARKERS  (per-tier dot count, decorative)
   ----------------------------------------------------------------
   Evenly distributed flex children so spacing scales with width
   while preserving the source 16px end inset. Stamps under the
   fill render white (earned); over the empty track, muted (locked).
   ---------------------------------------------------------------- */

.vs-progress__stamps {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-inline: var(--vs-progress-stamp-inset);
  pointer-events: none;
}

.vs-progress__stamp {
  width: var(--vs-progress-stamp-d);
  height: var(--vs-progress-stamp-d);
  border-radius: var(--vs-radius-full);
  flex: 0 0 auto;
  background: var(--vs-dark-50);     /* #04092C @ 0.5 — locked */
}

/* Earned stamp (over the colored fill) — reads white */
.vs-progress__stamp--earned { background: var(--vs-white); }

/* ----------------------------------------------------------------
   3. TIER NAME + STAMP COUNT  (optional head / name row)
   ---------------------------------------------------------------- */

.vs-progress-field { display: block; }

.vs-progress-field__head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  margin-bottom: var(--vs-space-sm);
}

/* Tier name — e.g. "Rising Star" (emphasised) */
.vs-progress-field__label {
  font-size:      var(--t-minor-size);
  line-height:    var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls-bold);
  font-weight:    var(--t-minor-w-bold);
  color: var(--vs-color-on-surface);
}

/* Stamp count — e.g. "2 of 6" (secondary) */
.vs-progress-field__value {
  font-size:      var(--t-minor-size);
  line-height:    var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls);
  font-weight:    var(--t-minor-w);
  color: var(--vs-color-on-surface-2);
}

/* ----------------------------------------------------------------
   4. DARK THEME — dark styling lives here, never in markup
   ----------------------------------------------------------------
   Source dark track = white @ 0.2; locked stamps = white @ 0.5;
   surface the bar sits on = #101435 (--vs-color-surface).
   Tier fills keep their semantic tokens (theme-resolved auto).
   ---------------------------------------------------------------- */

[data-theme="dark"] .vs-progress        { background: var(--vs-white-20); }  /* #FFFFFF @ 0.2 */
[data-theme="dark"] .vs-progress__stamp { background: var(--vs-white-50); }  /* #FFFFFF @ 0.5 */
/* earned stamps stay --vs-white in both themes (over colored fill) */

/* ----------------------------------------------------------------
   5. REDUCED MOTION — fill snaps instead of sliding
   ---------------------------------------------------------------- */
@media (prefers-reduced-motion: reduce) {
  .vs-progress__fill { transition: none; }
}
```

## 10. Accessibility

- `role="progressbar"` on `.vs-progress`; `aria-valuemin="0"`, `aria-valuemax="100"`, `aria-valuenow` = progress through the current tier.
- `aria-label` carries the tier + count: `"Icon tier: 4 of 6 stamps earned"`.
- Stamps are decorative — `.vs-progress__stamps` is `aria-hidden="true"`; the progress value + label carry the meaning.
- Never rely on tier color alone — always pair with the tier name (and ideally the stamp count).
- Dark contrast is evaluated against `--vs-color-surface` (`#101435`), the raised surface the bar sits on.
- Reduced motion: fill snaps (no `width` transition).

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (tier modifier + name, earned/total counts, fill width, stamp-dot count), and variant selection from §4.
> **You may NOT change:** class names, DOM structure, token bindings, the tier→color mapping, states, dimensions, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Deferred / out of scope

The following were previously specced here but are **removed** — Vince's call (June 17 2026): "It seems like you invented the loading and state driven progress bars. I'm not sure if we need these right now." They are parked, not deleted as an idea — revisit if/when a system-progress need is confirmed:

- **Generic determinate loading bar** (Cobalt fill for uploads / checkout / page load).
- **Indeterminate variant** (sliding block for unmeasurable loading).
- **State-driven fills** (success / error).
- **Slim (4px) / prominent (8px) height system** — only the 24px account-tier track remains.

## Open questions for Vince

1. **Dedicated tier color tokens?** The four tier fills reuse `secondary` / `success` / `primary` / `trust`. If Rewards tiers are first-class, consider `--vs-color-tier-{rising|fan|icon|surprise}` tokens (mirrors `--vs-color-tag-*`) so tier intent is legible and decoupled from those roles drifting. Not added now.
2. **"Next" / active stamp state.** Source shows only earned (white over fill) vs locked (muted). Is there a third "about to be earned" treatment (ring / pulse on the next stamp)? Currently not specced.
3. **Tier ladder display.** The bar shows the *current* tier only. Is there also a place that shows the full Rising Star → Surprise progression (e.g., a separate ladder component on the Rewards screen), or is the tier name sufficient context here?
4. **Stamp count per tier — RESOLVED (Vince, July 1 2026):** it **varies per tier** (the stamps are the milestones to the *next* tier — e.g. Super Fan = 10). Not fixed at 6. The bar takes the stamp count as a per-tier input; dots lay out `space-between`, so any N works with no CSS change.

## Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-06-17 | Refocused: the App Progress Bar **is** the account-tier rewards indicator; generic loading / indeterminate / state-driven bars removed | Vince — see "Deferred / out of scope" |
| 2026-06-17 | Four tier fills map onto existing semantic roles (`secondary`/`success`/`primary`/`trust`) — no invented colors | Colors confirmed by Vince; geometry measured from source SVGs; static-validated, pending Vince eyeball |
| 2026-07-01 | Per-tier bars corrected: each tier has its **own** bar toward the **next** tier; fill = **current** tier's color; stamp count **varies per tier** (Super Fan = 10) | Vince "fix down to base" — the earlier "six stamps, four static bars" framing was wrong; corrected here and down to the demo |
| 2026-07-01 | Profile screen consumes the bar bare with a screen-scoped goal numeral; the final stamp beneath it is hidden (`visibility:hidden`), `space-between` spacing preserved | Screen-scoped pattern — documented in `screen-profile.md`, not a base change |

## Superseded values (footnote — never build from this section)

Dropped July 6 2026 (Phase-2 restructure) — all superseded by the July 1 2026 per-tier correction (stamp count is a per-tier input; shipped demos show 8 / 10 / 6 / 6):

| Stale value | Where it sat |
|---|---|
| Stamp track "Holds 6 dots." | §2 Parts table |
| Tier complete = "All **6** stamps earned" | §5 States table |
| "the 6-stamp milestone count" as a fixed Rewards constant | Reuse / boundaries prose |
| Open Q3 parenthetical "(6 stamps)" | Open questions |
| CSS section-2 comment "(6 dots per tier, decorative)" | Reference CSS (comment only; shipped sheet still carries it — flagged) |
