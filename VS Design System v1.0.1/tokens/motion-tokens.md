# Motion Tokens (SHARED)

**Platform:** SHARED · **Namespace:** `--vs-duration-*` · `--vs-ease-*` · `--vs-distance-*` · `--vs-scale-*` · `--vs-delay-*` · `--vs-transition-*` · `--vs-motion-opacity-*` (closed set — no other motion sub-namespaces exist)
**Status:** SOLIDIFIED — v2.0 (June 5 2026 — re-based onto the VS Motion sub-project's "Effortless Momentum" motion language) · Phase-2 restructure July 6 2026 (layout only — zero value changes)

> Motion tokens govern timing, easing, travel distance, scale, delay, and the composed transition shorthands for every animated state change. Components reference the **highest-level motion token or recipe that exists** (`--vs-transition-state`, never `130ms cubic-bezier(0.3, 0, 0, 1)`) so a future animation-system change is a one-place token redefinition, not a per-component rewrite. Raw millisecond or cubic-bezier values in component specs or demos are defects.

---

## Motion philosophy — Effortless Momentum

A productive, risk-aware motion system that helps fans move forward with clarity, confidence, and subtle reward. **"Quieter, not slower."** Intensity flexes with risk at the *recipe* layer; primitives stay orthogonal. Overshoot-free everywhere except the reward spring. Motion confirms what happened — it never decorates or delays.

Ownership boundary: **motion owns** timing, easing, distance, scale, delay. **VS DS owns** color, opacity (disabled / state-layer / scrim), and selected/track values — motion only animates *toward* them.

### Source of truth & platform contract

The primitive values below (durations, curves, distances, scales, delays) were calibrated in the VS Motion sub-project (repo-only) and are mirrored here as `--vs-*` CSS custom properties. **Within the packages, this file is the single source for motion tokens, and its values are a locked contract** — never alter a duration or curve here; value changes enter only through Vince.

App inherits the same vocabulary. Cross-platform contract = **duration + easing** (CSS `transition` on web mirrors RN `withTiming(duration,{easing})` (app package)). Springs are an expressive opt-in (reward family) with a timing fallback; structural/critical motion never springs.

---

## 1. Token table

Motion tokens are **theme-invariant**: one name, one value — identical in light and dark. No `[data-theme]` overrides exist on this axis, and none are permitted.

### Duration — perception-calibrated, dual-zone

`instant` = perceptible floor + reduced-motion fade target; `fast`/`base`/`slow` = the working band; `celebration` = reward ceiling.

| Token | Value | VS Motion name | Use |
|---|---|---|---|
| `--vs-duration-hardcut` | 0ms | reduced.hardCut | Pure state-sync; reduced hard-cut |
| `--vs-duration-instant` | 70ms | instant | Focus, toggle, near-instant; reduced fade target |
| `--vs-duration-fast` | 130ms | fast | Press, hover, toggle, chip select |
| `--vs-duration-base` | 220ms | base | Default enter/exit, dropdowns, tabs |
| `--vs-duration-slow` | 340ms | slow | Sheets, drawers, continuity, trust settle |
| `--vs-duration-celebration` | 520ms | celebration | **Reserved** — reward.intensity=celebrate |
| `--vs-duration-loop-spin` | 900ms | progress.indeterminate | Spinner revolution (loop) |
| `--vs-duration-loop-bounce` | 1100ms | progress.indeterminate | Triangle-loader hop cycle (loop; stagger ÷8) |
| `--vs-duration-loop-pulse` | 2400ms | (loop) | Live-data eye breathe — urgency banner (loop); pair `--vs-ease-standard` |

> **Loop durations** are for infinite/indeterminate cycles only. They sit outside the working band by design: a loop's period is a perception value, not a transition. Always paired with an ease + `infinite`, and always disabled under reduced motion.

### Easing — the "Confident" set

Overshoot-free except spring (reward only).

| Token | Curve | VS Motion name | Use |
|---|---|---|---|
| `--vs-ease-standard` | `cubic-bezier(0.3,0,0,1)` | standard | In-place state changes; pairs with fast/base |
| `--vs-ease-entrance` | `cubic-bezier(0,0,0,1)` | entrance | Arrivals — strong smooth decel; pairs with base/slow |
| `--vs-ease-calm` | `cubic-bezier(0.38,0,0.2,1)` | calm | High-trust enters/settles (checkout, ticket access); pairs with slow |
| `--vs-ease-exit` | `cubic-bezier(0.3,0,1,1)` | exit | All departures — stays crisp regardless of risk |
| `--vs-ease-emphasized` | `cubic-bezier(0.2,0,0,1)` | emphasized | Elevated + reward.warm reveals; pairs with slow |
| `--vs-ease-linear` | `linear` | (recipe-local) | Spinner / indeterminate loop only |
| `--vs-ease-spring` | `cubic-bezier(0.34,1.56,0.64,1)` | spring.reward (fallback) | Reward-family **timing fallback** only — never structural |

### Distance — entry offsets

8px grid; `xs` = 4 is the intentional motion exception. **Full slides (drawer/sheet) move by the surface's OWN dimension, not these.**

| Token | Value | Use |
|---|---|---|
| `--vs-distance-xs` | 4px | Hairline reveals, micro-feedback, exit lift |
| `--vs-distance-sm` | 8px | Toast entry, standard small enter |
| `--vs-distance-md` | 16px | Cards, dropdowns, contained sheets |
| `--vs-distance-lg` | 24px | Large contextual / far-anchor reveals |

### Scale & motion opacity — tactile + reward

| Token | Value | Use |
|---|---|---|
| `--vs-scale-press` | 0.97 | Tactile press; pairs with spring.standard |
| `--vs-scale-hover` | 1.02 | **WEB ONLY** — no hover on touch |
| `--vs-scale-favorite` | 1.06 | Favorite-pop peak (reward family) |
| `--vs-scale-reward` | 1.10 | Reward reveal peak (reward family) |
| `--vs-motion-opacity-dim` | 0.6 | Backgrounded content during a transition (hidden=0 / visible=1 are implicit) |

### Delay — stagger

Cap total ≤ ~200ms; stop past ~5 items.

| Token | Value | Use |
|---|---|---|
| `--vs-delay-none` | 0ms | Explicit no-delay |
| `--vs-delay-stagger` | 40ms | Per-item list/grid increment |
| `--vs-delay-stagger-loose` | 80ms | Hero / few-item sequences |

### Transition shorthands — recipe compositions (duration + easing)

Use as `transition: <property> var(--vs-transition-*)`. **Reach for these first** — they are the highest-level motion tokens.

| Token | Expands to | Recipe / use |
|---|---|---|
| `--vs-transition-state` | `var(--vs-duration-fast) var(--vs-ease-standard)` | feedback.select / hover bg |
| `--vs-transition-overlay` | `var(--vs-duration-fast) var(--vs-ease-standard)` | State-layer (`::before`/`::after`) opacity |
| `--vs-transition-enter` | `var(--vs-duration-base) var(--vs-ease-entrance)` | transition.enter |
| `--vs-transition-exit` | `var(--vs-duration-fast) var(--vs-ease-exit)` | transition.exit |
| `--vs-transition-focus` | `var(--vs-duration-fast) var(--vs-ease-standard)` | feedback.focus (reduced = instant ring) |
| `--vs-transition-image-hover` | `var(--vs-duration-fast) var(--vs-ease-standard)` | feedback.hover (scale 1.02) |

### Copy-paste reference — canonical CSS

```css
:root {

  /* ============================================================
     DURATION — perception-calibrated, dual-zone
     instant = perceptible floor + reduced-motion fade target;
     fast/base/slow = working band; celebration = reward ceiling.
     ============================================================ */
  --vs-duration-hardcut:     0ms;   /* true zero — pure state-sync / reduced hard-cut */
  --vs-duration-instant:    70ms;   /* focus, toggle, near-instant feedback; reduced-motion fade target */
  --vs-duration-fast:      130ms;   /* press, hover, toggle, chip select */
  --vs-duration-base:      220ms;   /* default enter/exit, dropdowns, tabs */
  --vs-duration-slow:      340ms;   /* sheets, drawers, continuity, high-trust settle */
  --vs-duration-celebration: 520ms; /* RESERVED — reward.intensity=celebrate only */

  /* ------------------------------------------------------------
     LOOP DURATIONS — infinite/indeterminate cycles only.
     Outside the working band by design: a loop's period is a
     perception value, not a transition. Always paired with an
     ease + `infinite`, and always disabled under reduced-motion.
     ------------------------------------------------------------ */
  --vs-duration-loop-spin:   900ms;  /* spinner revolution — indeterminate */
  --vs-duration-loop-bounce: 1100ms; /* bouncing-triangle hop cycle (stagger ÷8) */
  --vs-duration-loop-pulse:  2400ms; /* slow opacity breathe — live-data eye (urgency banner); pair --vs-ease-standard */

  /* ============================================================
     EASING — "Confident" set. Overshoot-free except spring (reward only).
     ============================================================ */
  --vs-ease-standard:   cubic-bezier(0.3, 0, 0, 1);     /* in-place state changes; pairs with fast/base */
  --vs-ease-entrance:   cubic-bezier(0, 0, 0, 1);       /* arrivals — strong smooth decel; pairs with base/slow */
  --vs-ease-calm:       cubic-bezier(0.38, 0, 0.2, 1);  /* high-trust enters/settles (checkout, ticket access); pairs with slow */
  --vs-ease-exit:       cubic-bezier(0.3, 0, 1, 1);     /* all departures — stays crisp regardless of risk */
  --vs-ease-emphasized: cubic-bezier(0.2, 0, 0, 1);     /* elevated + reward.warm reveals; pairs with slow */
  --vs-ease-linear:     linear;                         /* spinner / indeterminate loop only */
  --vs-ease-spring:     cubic-bezier(0.34, 1.56, 0.64, 1); /* reward-family TIMING FALLBACK only — never structural */

  /* ============================================================
     DISTANCE — entry offsets (8px grid; xs=4 is the intentional motion exception)
     Full slides (drawer/sheet) move by the surface's OWN dimension, not these.
     ============================================================ */
  --vs-distance-xs:  4px;   /* hairline reveals, micro-feedback, exit lift */
  --vs-distance-sm:  8px;   /* toast entry, standard small enter */
  --vs-distance-md: 16px;   /* cards, dropdowns, contained sheets */
  --vs-distance-lg: 24px;   /* large contextual / far-anchor reveals */

  /* ============================================================
     SCALE — tactile + reward
     ============================================================ */
  --vs-scale-press:    0.97;  /* tactile press; pairs with spring.standard */
  --vs-scale-hover:    1.02;  /* WEB ONLY — no hover on touch */
  --vs-scale-favorite: 1.06;  /* favorite-pop peak (reward family) */
  --vs-scale-reward:   1.10;  /* reward reveal peak (reward family) */

  /* Motion opacity target (hidden=0 / visible=1 are implicit) */
  --vs-motion-opacity-dim: 0.6;  /* backgrounded content during a transition */

  /* ============================================================
     DELAY — stagger (cap total <= ~200ms; stop past ~5 items)
     ============================================================ */
  --vs-delay-none:          0ms;
  --vs-delay-stagger:      40ms;   /* per-item list/grid increment */
  --vs-delay-stagger-loose: 80ms;  /* hero / few-item sequences */

  /* ============================================================
     TRANSITION SHORTHANDS — recipe compositions (duration + easing).
     Use as `transition: <property> var(--vs-transition-*)`.
     ============================================================ */
  --vs-transition-state:       var(--vs-duration-fast) var(--vs-ease-standard);  /* feedback.select / hover bg */
  --vs-transition-overlay:     var(--vs-duration-fast) var(--vs-ease-standard);  /* state-layer (::before/::after) opacity */
  --vs-transition-enter:       var(--vs-duration-base) var(--vs-ease-entrance);  /* transition.enter */
  --vs-transition-exit:        var(--vs-duration-fast) var(--vs-ease-exit);      /* transition.exit */
  --vs-transition-focus:       var(--vs-duration-fast) var(--vs-ease-standard);  /* feedback.focus (reduced = instant ring) */
  --vs-transition-image-hover: var(--vs-duration-fast) var(--vs-ease-standard);  /* feedback.hover (scale 1.02) */
}
```

---

## 2. Usage rules

### Recipe → component map (web package; app shares the vocabulary)

Each VS DS web component maps to a VS Motion recipe. Recipes resolve against the primitives above. App components bind the same duration + easing vocabulary (app package).

| Component | VS Motion recipe | Web timing |
|---|---|---|
| Button / chip press | `feedback.press` | scale `--vs-scale-press` in `fast`/`standard`; release spring (fallback timing) |
| Hover (web) | `feedback.hover` | scale `--vs-scale-hover` in `fast`/`standard` |
| Focus ring | `feedback.focus` | `--vs-transition-focus`; **reduced = instant ring** |
| Chip / option select | `feedback.select` | `--vs-transition-state` |
| Switch / checkbox | `feedback.toggle` | thumb+track in `instant`/`standard` (timing, no spring) |
| Generic enter / exit | `transition.enter` / `.exit` | `--vs-transition-enter` / `--vs-transition-exit` |
| Dialog | `transition.modalEnter/Exit` (+`.trust`) | translateY `--vs-distance-sm` + opacity in `base`/`entrance`; trust = pure fade, `slow`/`calm` |
| Bottom sheet | `transition.sheetEnter/Exit` (+`.trust`) | slide by own height, `slow`/`entrance`; bg dims to `--vs-motion-opacity-dim` |
| Drawer | `transition.drawerEnter/Exit` (+`.trust`) | slide by own width, `slow`/`entrance` |
| Dropdown / menu | `transition.menuEnter/Exit` | translateY `--vs-distance-xs` + opacity, `fast`/`entrance` |
| Tooltip | `transition.tooltipEnter/Exit` | translateY `--vs-distance-xs`, `fast`/`standard`; exit `instant` |
| Toast | `status.toast` | translateY `--vs-distance-md`, enter `base`/`entrance`, exit `fast`/`exit` |
| Spinner | `progress.indeterminate` | rotate, ~900ms/rev, `--vs-ease-linear` |
| Skeleton | `progress.skeleton` | **opacity pulse 1↔0.45, ~1200ms — NOT a gradient sweep** |
| Progress bar / stepper fill | `progress.determinate` / `progress.complete` | scaleX in `base`/`standard` |
| Tabs / segmented indicator | `continuity.indicatorSlide` | FLIP translateX+width, `fast`/`standard` |
| List / filter / carousel | `continuity.listUpdate` / `filterApply` / `sectionReveal` | FLIP + enter `base`/`entrance`, `--vs-delay-stagger` |
| Card → detail | `continuity.cardToDetail` | View Transitions / shared-layout, `slow`/`entrance`; RN fallback = crossfade |
| Inline error / success / recovery | `status.error` / `success` / `recovery` | quiet reveal, translateY `--vs-distance-xs` — **no shake/bounce** |

> `.trust` variants (checkout steps, payment sheet/modal, ticket-access drawer/sheet, ticket-action confirm) swap to `--vs-ease-calm` (and pure fade for dialogs). Audited structurally via the trust-surface allowlist, not by eye.

Recipe definitions (the semantic layer above these primitives) live in the VS Motion sub-project (repo-only); the recipe names in this table are the stable vocabulary components cite.

### Reduced motion

Per VS Motion's reduced contract (`motion.reduced`) — **a designed experience, not the absence of one.**

```css
@media (prefers-reduced-motion: reduce) {
  /* Fades replace slides; durations collapse to the instant floor; no scale/spring; reveal together (no stagger). */
  *, *::before, *::after {
    animation-duration: var(--vs-duration-instant) !important;  /* 70ms micro-crossfade, not a hard cut */
    animation-iteration-count: 1 !important;
    transition-duration: var(--vs-duration-instant) !important;
    scroll-behavior: auto !important;
  }
  /* Distance → 0 (slides become fades); scale → 1 (no press/pop); springs → timing. */
  /* Focus ring is the exception: instant + never hidden (hardCut). */
  /* Looping indicators (spinner/skeleton) → single static frame. */
}
```

| Primitive | Reduced behavior |
|---|---|
| duration | `--vs-duration-instant` (70ms micro-crossfade) |
| distance | 0 — replace slides with fades |
| scale | 1 — no press/pop |
| spring | collapse to timing (instant + standard) |
| delay | 0 — reveal together, never sequence |
| opacity | retained — fades are the primary reduced-motion tool |
| loop | single-frame — static / icon-swap |
| focus ring | instant, never hidden (`--vs-duration-hardcut`) |

### What VS does NOT animate

Page-to-page route transitions (instant nav), scroll parallax / scroll-jacking, background/ambient loops, decorative motion. Spring overshoot is reserved for the **reward family only** (favorite-pop, reward reveal) — never structural or trust-critical flows.

### Requesting a new token

**Agents never mint tokens** — if no duration, ease, distance, scale, delay, or shorthand fits, flag "I need X" to the parent/Vince rather than hardcoding a value or inventing a token. Motion values are calibrated upstream in the VS Motion sub-project (repo-only); a new primitive enters this file only through that path.

### Contact-sheet sync

New or changed tokens must be manually mirrored into both contact sheets' inline `:root` — `vs-web-contact-sheet.html` (web package) and `vs-app-contact-sheet.html` (app package). `sync-bundles` does NOT do this. (Motion tokens are theme-invariant, so no `[data-theme="dark"]` mirror entry is needed for this axis.)

### Migration — v1.1 → v2.0 (June 5 2026)

| Old (v1.1) | New (v2.0, VS Motion) | Note |
|---|---|---|
| `--vs-duration-short` 100ms | `--vs-duration-fast` 130ms | renamed + re-timed |
| `--vs-duration-medium` 200ms | `--vs-duration-base` 220ms | renamed + re-timed |
| `--vs-duration-long` 300ms | `--vs-duration-slow` 340ms | renamed + re-timed |
| `--vs-duration-xlong` 500ms | *(retired)* → `--vs-duration-slow` for working use; `--vs-duration-celebration` 520ms is reward-reserved | working band caps at slow |
| `--vs-duration-instant` 0ms | `--vs-duration-instant` 70ms; true-zero is now `--vs-duration-hardcut` | semantics split |
| `--vs-ease-standard` `(0.2,0,0,1)` | `--vs-ease-standard` `(0.3,0,0,1)`; old curve is now `--vs-ease-emphasized` | crisper default |
| `--vs-ease-decelerate` | `--vs-ease-entrance` | same curve, renamed |
| `--vs-ease-accelerate` | `--vs-ease-exit` | same curve, renamed |
| *(phantom)* `--vs-transition-state/-overlay/-enter/-exit/-focus/-image-hover` | now defined as recipe shorthands | previously referenced but undefined |
| *(phantom)* `--vs-ease-enter` | `--vs-ease-entrance` | |
| *(phantom)* `--vs-duration-micro/-xl/-exit` | `--vs-duration-instant` / `-slow` / `-fast` | |

> `--vs-bp-xl` (footer/nav max-width) is a **breakpoint**, not motion — it lives in the spacing layer (`spacing-tokens.md`), not here.

---

## 3. Anti-drift contract

> **Motion is consumed through the highest-level token that exists** — a transition shorthand (`--vs-transition-*`) when one matches, otherwise a duration + easing pair. Never restate a resolved ms value or cubic-bezier curve in a component spec except as a parenthetical comment; never hardcode timing in a demo. All motion usage stays grep-able at the token layer so a future animation-system change is a one-place token redefinition, never a per-component rewrite.
>
> - **Never alter a duration or curve value in this file.** Values are calibrated upstream in the VS Motion sub-project (repo-only) and enter only through Vince.
> - **Never invent stops.** `--vs-duration-xfast`, `--vs-ease-bounce`, and `--vs-distance-xl` do not exist — check §1, don't extrapolate. If nothing fits, flag "I need X" (agents never mint tokens).
> - **`--vs-duration-celebration` (520ms) is reward-reserved** — never a working transition. The working band caps at `--vs-duration-slow`.
> - **`--vs-ease-spring` is a reward-family timing fallback only** — never structural or trust-critical motion.
> - **Loop durations are loops only** — always paired with an ease + `infinite`, always disabled under reduced motion, never used as transition durations.
> - **No theme forks.** Motion tokens are theme-invariant; never add `[data-theme]` overrides to this axis.
> - **Email/marketing use:** these tokens may serve as a tailored base per the package router's email/marketing mode — tailor at the consuming template, never by forking the scale.
