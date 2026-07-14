# Feedback Block (App)

**Platform:** APP · **Category:** Messaging family · screen-level status / empty state
**Status:** SOLIDIFIED — v1.2 (June 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Feedback → Feedback Block
**Composes:** Buttons (`components-buttons.md` — Large Contained / Outline CTA) · status glyph set (`shared/icons.md` §1.5)
**Composed by:** any screen's empty / error / success / info / warning view; may be placed inside a Dialog (`components-dialog.md`)
**Web parity:** content parity with `web/messaging.md` (web package) — "Inline Alert" (icon→variant binding) and "Empty / no-data states".

> A Feedback Block is the screen-level status / empty-state message — a failed load, a completed action, an empty result set, a blocking caution. **It renders flat directly on the surface:** a centered status (or empty-state) glyph over a Title headline, secondary body copy, and an optional full-width CTA. It is a flat, transparent block — no fill, border, elevation, or radius of its own — that inherits the surface beneath it. It is NOT a modal: the modal-with-overlay presentation is the separate **Dialog** (`components-dialog.md`). All values are VS tokens. Single instance per surface — dark mode is theme-resolved via `[data-theme="dark"]`, never a side-by-side duplicate.

---

## 1. Purpose & where used

The Feedback Block fills a view (or a view region) when there is nothing else to show, or when a screen-level outcome must be acknowledged in place. Component-selection routing lives in `00-INDEX.md` §1.5; the five jobs:

- **Empty / no-data** — a list, search, or saved view has no results yet (Default variant, chair glyph).
- **Error** — a screen-level load or action failed and the user must retry or go back.
- **Success** — a multi-step flow completed (order placed, account created) and the screen confirms it.
- **Info** — a screen-level neutral state that needs explanation plus one next step.
- **Warning** — a screen-level caution that blocks or qualifies the user's progress.

Use an **Inline Alert** (`web/messaging.md` Part A (web package)) instead when the message belongs *beside* existing content rather than filling the view. Use a **Toast / Snackbar** (`components-snackbar.md`) for transient confirmations that need no acknowledgement. When the state must *interrupt and block* the screen, place the Feedback Block inside a **Dialog** (`components-dialog.md`) — the Block stays flat; the Dialog supplies the shell.

## 2. Anatomy

```
        ┌───────────────────────┐   .vs-fblock             width 343 /* component-locked */ · gap 16 (--vs-space-lg)
        │        [glyph]        │   ← .vs-fblock__icon     32×32, variant ink (currentColor)
        │           ↕ 8         │      .vs-fblock__group   inner group · gap 8 (--vs-space-sm)
        │   Feedback Headline   │   ← .vs-fblock__title    --t-title, --vs-color-on-surface, centered
        │           ↕ 8         │
        │      Body copy …      │   ← .vs-fblock__body     --t-minor, --vs-color-on-surface-2, centered
        └───────────────────────┘
                    ↕ 16  (--vs-space-lg)
        ┌───────────────────────┐   .vs-fblock__cta        full block width · gap 8 stacked
        │         Label         │   ← .vs-btn.vs-btn--lg.vs-btn--contained (+ optional --outline second action)
        └───────────────────────┘
```

| # | Part | Class | Required | Source mapping |
|---|---|---|---|---|
| 1 | Status glyph | `.vs-fblock__icon` | Optional (`Show Icon`, default true) | `circle-xmark` / `circle-check` / `circle-info` / `circle-exclamation` / `chair-office`; size ≈ 32 |
| 2 | Headline | `.vs-fblock__title` | Required | Center, **Title/MD** (→ `--t-title`), primary ink |
| 3 | Body | `.vs-fblock__body` | Required | Center, **Small/Regular** (→ `--t-minor`), secondary ink |
| 4 | CTA | `.vs-fblock__cta` | Optional (`Show Buttons`, default true) | Reuses **Buttons** — Contained, Size Large; optional secondary Outline |

> **Old-token translation** (per project rule): source tags read `Title/MD` and `Small/Regular`. These translate to the √φ roles `--t-title` (26) and `--t-minor` (14). Source body color `Neutral/200 : Text Secondary (#D3D3DC)` is a dark-theme secondary swatch; the role binding is `--vs-color-on-surface-2`, which resolves correctly per theme.

## 3. Dimensions & tokens

### Layout

| Frame | Direction | Alignment | Resizing | Item spacing |
|---|---|---|---|---|
| **`.vs-fblock`** (content, outer) | Vertical | Middle center | Fixed 343 /* component-locked */, `max-width: 100%` | **16** → `--vs-space-lg` |
| **`.vs-fblock__group`** (glyph + headline + body) | Vertical | center | Hug | **8** → `--vs-space-sm` |
| **`.vs-fblock__cta`** (stacked actions) | Vertical | stretch | Fill | **8** → `--vs-space-sm` |

- **Content width:** 343 (source) /* component-locked */, `max-width: 100%` so it shrinks on narrow viewports.
- **Glyph size:** 32×32 /* component-locked — source glyph frame */. **Alignment:** centered; text `text-align: center`. **CTA width:** full block width.
- **Surface:** flat / transparent — no fill, border, elevation, or radius on `.vs-fblock`; it inherits the surface it sits on.

### Type & ink

| Element | Role | Tokens | Color (resolves light · dark) |
|---|---|---|---|
| Headline | `title` (Title/MD) | `--t-title-size` (26) · `--t-title-w` (700 Bold) · `--t-title-lh` · `--t-title-ls` | `--vs-color-on-surface` (`#04092C` · white) |
| Body | `minor` (Small/Regular) | `--t-minor-size` (14) · `--t-minor-w` (400 Regular) · `--t-minor-lh` · `--t-minor-ls` | `--vs-color-on-surface-2` (`#474B5E` · white @ 70%) |
| CTA label | `body` medium — inherited from the Large button base (`components-buttons.md`; all app button labels Medium since July 8 2026, Vince) | `--t-body-size` (16) · `--t-body-w-med` (500) | `--vs-color-on-primary` (Contained) / `--vs-color-primary` (Outline) |

No `font:` shorthand — sub-properties only. Glyph ink tokens are per-variant (§4). No radius, elevation, or motion tokens of its own.

## 4. Variants & modifiers

Five content variants. The first four are the all-circle **status families** (parity with the web Inline Alert icon→variant binding); the fifth is the empty / no-data **Default** state.

| Variant | Class | Glyph (registry) | Glyph ink token | Resolves (light · dark) | When to choose it |
|---|---|---|---|---|---|
| **Error** | `vs-fblock--error` | `circle-xmark` (X) → `iconErrorCircle` | `--vs-color-error` | `#DC1818` · `#F93C3A` | load/action failed; user must retry or go back |
| **Success** | `vs-fblock--success` | `circle-check` (✓) → `iconCheckCircle` | `--vs-color-success` | `#19AA61` · `#19AA61`* | flow completed; screen confirms it |
| **Info** | `vs-fblock--info` | `circle-info` (i) → `iconInfoCircle` | `--vs-color-info` | `#277CF4` · `#277CF4` | neutral explanation + one next step |
| **Warning** | `vs-fblock--warning` | `circle-exclamation` (!) → `iconWarningCircle` | `--vs-color-on-warning-container` (light) / `--vs-color-warning` (dark) | `#D54700` · `#FCD72D` | caution that blocks or qualifies progress |
| **Default** (empty / no-data) | `vs-fblock--default` | `chair-office` (no registry asset — see findings flag) | `--vs-color-trust` (Indigo) | `#5D50CB` · `#8477D9` | nothing to show yet; invite the first action |

\* The source dark success glyph is `#4AC76D` (green-400); the spec binds to `--vs-color-success` for role consistency. ~One-step difference is intentional system alignment — flag if exact-fill parity is preferred (Open questions).

> **Status-glyph set is fixed** (parity with web): error = circle-xmark, success = circle-check, info = circle-info, warning = circle-exclamation — the shared all-circle status set (`shared/icons.md` §1.5). Do not swap or recolor per surface. Default uses `chair-office` only — the empty-state illustration glyph, rendered in the trust/Indigo role.

> **Warning is the one theme-specific override.** The light glyph is the warning on-container tone (`--vs-color-on-warning-container` → orange-600 #D54700) while the source dark glyph is the warning *fill* (#FCD72D). The CSS adds a single `[data-theme="dark"] .vs-fblock--warning .vs-fblock__icon { color: var(--vs-color-warning); }` rule to stay source-faithful in both themes.

### Properties

| Property | Type | Default | Effect |
|---|---|---|---|
| `variant` | enum | `default` | `error · success · info · warning · default` — sets the glyph + glyph color |
| `Show Icon` | boolean | `true` | Omit `.vs-fblock__icon` to hide the glyph (group gap collapses) |
| `Show Buttons` | boolean | `true` | Omit `.vs-fblock__cta` to drop the CTA |
| `secondaryAction` | boolean | `false` | Add a second Outline button below the primary (e.g. "Try Again" + "Go Back") |

The CTA reuses the **Large** button verbatim (`components-buttons.md`): height 48, L/R padding 24 (`--vs-space-xl`), label type inherited from the base (`--t-body-w-med` — Medium since July 8 2026), `--vs-radius-xs` (4). **Primary** = `.vs-btn--contained` (`--vs-color-primary` Cobalt fill). **Secondary** (optional) = `.vs-btn--outline`. Title Case labels. Buttons stack full-width.

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| Static block | — | The Block itself has no hover/press/focus states — it is flat, non-interactive content. |
| CTA states | press / focus / disabled | Owned entirely by the base Button (`components-buttons.md`) — never restated here. |
| Theme | `[data-theme="dark"]` | All inks re-resolve via semantic tokens (Approach A). The **only** component-level override is the warning glyph → `--vs-color-warning` (§4). Never side-by-side markup. |
| Async appearance | block replaces loading/content | Announce via live region (§10). |

## 6. Rules — do / don't

- **Not a modal.** The modal-with-overlay presentation (a centered box over a dimming scrim) is the separate **Dialog** component (`components-dialog.md`, with `components-backdrop.md`). A Feedback Block **MAY** be placed *inside* a Dialog, but the Block itself is always flat and owns no shell — it never carries its own dialog box or scrim. Dialog geometry (box width/radius/elevation, scrim) lives in `components-dialog.md`, not here.
- **CTA = the base Button.** Large Contained (primary) / Outline (secondary) from `components-buttons.md` — do not re-spec button styling here.
- **Status glyphs are the shared all-circle set** (`shared/icons.md` §1.5) — reuse the registered artwork, never redraw, swap, or recolor per surface.
- **Flat means flat** — never add fill, border, elevation, or radius to `.vs-fblock`; the surface beneath provides the ground.
- **When NOT to use this:** message sits *beside* content → Inline Alert (`web/messaging.md` Part A (web package)); transient, self-dismissing confirmation → Snackbar (`components-snackbar.md`); persistent page-level notice pinned to an edge → Banner (`components-banner.md`).
- Platform boundary: this spec is app-only; the web equivalents (Inline Alert, empty/no-data states) are `web/messaging.md` (web package) — same icon→variant binding; the Feedback Block is the screen-level flat form, not a recolor of the alert container.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Glyph | one of the 5 fixed variant glyphs | set by `variant` — never data-driven | — (fixed 32×32) | `Show Icon: false` omits the node; the group gap collapses naturally |
| Headline | short status/empty-state phrase | screen context (what happened / what's missing) | wraps centered; no line-clamp defined in source (see findings flag) | required — never render the Block without it |
| Body | one– to two-sentence explanation + next step | screen context | wraps centered; no line-clamp defined in source | required |
| CTA label(s) | 1 primary action, optional 1 secondary | the screen's recovery/next action | single line; keep labels short (verb-first) | `Show Buttons: false` omits `.vs-fblock__cta`; for one action, drop the Outline button |

What NEVER varies: the glyph artwork per variant, the 343 width, the 32×32 glyph frame, gaps, type roles, ink bindings, CTA button classes. No performer imagery in this component (were any added, it would route through `shared/performer-images.md` — never a hardcoded URL).

## 8. Copy & voice

- **Headline** (`.vs-fblock__title`): sentence case, no terminal period — e.g. "No saved events yet", "Something went wrong", "You're all set" (shipped demo copy).
- **Body** (`.vs-fblock__body`): sentence case, full sentences with periods. Explain what happened and give the clear next step.
- **CTA labels:** Title Case (base Button rule) — "Browse Events", "Try Again", "View Tickets".
- **Voice** (`shared/brand-guidelines.md`, Voice & Tone — Celebratory · Relatable · In-the-Know): error / empty states are **helpful, concise, lightly human** (Trusted Partner) — explain what happened, preserve confidence, give a clear next step; no promotional language in stressful failure states, no humor in high-stress moments, never a dead end. Empty states are **forward-looking** — invite the first action ("Tap the heart on any event to save it here for quick access later."). Success is **celebratory, reassuring, next-step oriented**. Warning states carry urgency without alarm — state the constraint and the action that resolves it.

## 9. Reference markup & CSS

Glyph SVGs are authored with `fill="currentColor"` so the variant color cascades; inline the complete registered artwork from `assets/icons/` (never hand-typed or truncated).

```html
<!-- Default — empty / no-data -->
<div class="vs-fblock vs-fblock--default">
  <div class="vs-fblock__group">
    <span class="vs-fblock__icon" aria-hidden="true"><!-- chair-office svg, fill="currentColor" --></span>
    <h3 class="vs-fblock__title">No saved events yet</h3>
    <p class="vs-fblock__body">Tap the heart on any event to save it here for quick access later.</p>
  </div>
  <div class="vs-fblock__cta">
    <button class="vs-btn vs-btn--lg vs-btn--contained">Browse Events</button>
  </div>
</div>
```

```html
<!-- Error — two-action layout: primary Contained + secondary Outline (see Open Q on CTA count) -->
<div class="vs-fblock vs-fblock--error">
  <div class="vs-fblock__group">
    <span class="vs-fblock__icon" aria-hidden="true"><!-- circle-xmark svg, fill="currentColor" --></span>
    <h3 class="vs-fblock__title">Something went wrong</h3>
    <p class="vs-fblock__body">We couldn't load your tickets. Check your connection and try again.</p>
  </div>
  <div class="vs-fblock__cta">
    <button class="vs-btn vs-btn--lg vs-btn--contained">Try Again</button>
    <button class="vs-btn vs-btn--lg vs-btn--outline">Go Back</button>
  </div>
</div>
```

```html
<!-- Success -->
<div class="vs-fblock vs-fblock--success">
  <div class="vs-fblock__group">
    <span class="vs-fblock__icon" aria-hidden="true"><!-- circle-check svg, fill="currentColor" --></span>
    <h3 class="vs-fblock__title">You're all set</h3>
    <p class="vs-fblock__body">Your order is confirmed. Tickets will appear in your account shortly.</p>
  </div>
  <div class="vs-fblock__cta">
    <button class="vs-btn vs-btn--lg vs-btn--contained">View Tickets</button>
  </div>
</div>
```

```html
<!-- Info -->
<div class="vs-fblock vs-fblock--info">
  <div class="vs-fblock__group">
    <span class="vs-fblock__icon" aria-hidden="true"><!-- circle-info svg, fill="currentColor" --></span>
    <h3 class="vs-fblock__title">Heads up</h3>
    <p class="vs-fblock__body">Prices on this marketplace are set by sellers and may be above or below face value.</p>
  </div>
  <div class="vs-fblock__cta">
    <button class="vs-btn vs-btn--lg vs-btn--contained">Got It</button>
  </div>
</div>
```

```html
<!-- Warning -->
<div class="vs-fblock vs-fblock--warning">
  <div class="vs-fblock__group">
    <span class="vs-fblock__icon" aria-hidden="true"><!-- circle-exclamation svg, fill="currentColor" --></span>
    <h3 class="vs-fblock__title">Almost out of time</h3>
    <p class="vs-fblock__body">Your seats are held for 5 more minutes. Complete checkout to keep them.</p>
  </div>
  <div class="vs-fblock__cta">
    <button class="vs-btn vs-btn--lg vs-btn--contained">Complete Checkout</button>
  </div>
</div>
```

- To hide the glyph, omit `.vs-fblock__icon`. To hide the CTA, omit `.vs-fblock__cta`. For one action, drop the Outline button.
- When the state must block the screen, wrap this same markup inside a **Dialog** (`components-dialog.md`) — the Block markup is unchanged; the Dialog supplies the shell + a11y semantics.

```css
/* Flat content block — no shell. */
.vs-fblock {
  display: flex; flex-direction: column;
  align-items: center; text-align: center;
  gap: var(--vs-space-lg);                /* 16 — outer item spacing */
  width: 343px; max-width: 100%;          /* component-locked source width, shrinks on narrow */
  margin: 0 auto; box-sizing: border-box;
}
.vs-fblock__group { display: flex; flex-direction: column; align-items: center;
  gap: var(--vs-space-sm); width: 100%; }  /* 8 — inner item spacing */
.vs-fblock__icon { width: 32px; height: 32px; flex: none; display: block; }  /* component-locked glyph frame */
.vs-fblock__icon svg { width: 100%; height: 100%; display: block; }

.vs-fblock--error   .vs-fblock__icon { color: var(--vs-color-error); }
.vs-fblock--success .vs-fblock__icon { color: var(--vs-color-success); }
.vs-fblock--info    .vs-fblock__icon { color: var(--vs-color-info); }
.vs-fblock--warning .vs-fblock__icon { color: var(--vs-color-on-warning-container); }
.vs-fblock--default .vs-fblock__icon { color: var(--vs-color-trust); }

.vs-fblock__title {
  margin: 0;
  font-family: var(--t-family);
  font-size: var(--t-title-size);          /* 26 */
  font-weight: var(--t-title-w);           /* 700 Bold */
  line-height: var(--t-title-lh);
  letter-spacing: var(--t-title-ls);
  color: var(--vs-color-on-surface);       /* primary ink — theme-resolved */
}
.vs-fblock__body {
  margin: 0;
  font-family: var(--t-family);
  font-size: var(--t-minor-size);          /* 14 */
  font-weight: var(--t-minor-w);           /* 400 Regular */
  line-height: var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls);
  color: var(--vs-color-on-surface-2);     /* secondary text — theme-resolved */
}

.vs-fblock__cta { width: 100%; display: flex; flex-direction: column;
  gap: var(--vs-space-sm); }               /* 8 — stacked actions */
.vs-fblock__cta .vs-btn { width: 100%; }

/* Icon-less variant (Show Icon = false) just omits .vs-fblock__icon —
   no extra rule needed; the group gap collapses naturally. */

/* Warning dark glyph = source yellow fill */
[data-theme="dark"] .vs-fblock--warning .vs-fblock__icon { color: var(--vs-color-warning); }
```

## 10. Accessibility

- **Live region:** wrap in `role="status"` (Info/Success) or `role="alert"` (Error/Warning) when the block appears from an async action; static empty states need no live role.
- **Glyph is decorative** (`aria-hidden="true"`) — meaning is carried by headline + body text, never color alone.
- **CTA:** real `<button>`s; the Large (48-tall) button satisfies the 44×44 tap minimum. Title Case labels.
- **Contrast:** headline `--vs-color-on-surface` and body `--vs-color-on-surface-2` clear AA in both themes; dark contrast is judged on **`--vs-color-surface`** (#101435), the raised surface the flat block sits on — not the page canvas.
- **Inside a Dialog:** dialog semantics (`role="dialog"`, `aria-modal`, `aria-labelledby`, focus trap, scrim/Escape dismiss) belong to the **Dialog** component (`components-dialog.md`), not the Block.
- **Reduced motion:** the Block itself has no motion; any entrance animation belongs to the consuming screen/Dialog.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (headline, body, CTA labels/count per the Properties table), and variant selection from §4.
> **You may NOT change:** class names, DOM structure, token bindings, glyph artwork/assignments, states, dimensions (343 width, 32 glyph, gaps), or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Open questions for Vince

1. **CTA base color.** Source tags the button `Base Color: Indigo` (#5D50CB); the spec uses **Cobalt** `--vs-color-primary` per the April 2026 Indigo→Cobalt rebrand. Confirm, or keep Indigo specifically for feedback CTAs?
2. **CTA count / secondary action.** Source shows one Contained button; the demo shows an optional second **Outline** action (e.g. "Try Again" + "Go Back") for Error. Is two actions in-scope, and is Outline the right secondary (vs Text)?
3. **Success dark glyph fill.** Source dark glyph is `#4AC76D` (green-400); spec binds to `--vs-color-success` for role consistency. Prefer exact source fill instead?

## Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-06 (v1.2) | Reverted to **flat on-page** presentation per Vince: "Feedback blocks can be flat on a page. I was thinking of what's labeled as Dialogs in our app design system." | The modal-with-overlay treatment is the separate **Dialog** component, not the Feedback Block. |
| 2026-06 | Warning glyph gets the one `[data-theme="dark"]` override (→ `--vs-color-warning`) | Source dark glyph is the yellow *fill* #FCD72D, not the on-container text tone. |
| 2026-06 | Success glyph binds `--vs-color-success`, not the source dark fill #4AC76D | Role consistency over exact-fill parity (Open Q 3). |

## Superseded values (footnote — never build from this section)

- **Success glyph light `#008442`** (v1.2 table, June 2026) — superseded July 6 2026: the shipped contact sheet resolves `--vs-color-success` → green-500 `#19AA61` in **both** themes (dark = green-500 for parity with light, decision D5). Token binding unchanged; only the resolves-to annotation was stale.
- **Default glyph dark `#5D50CB`** (v1.2 table, June 2026) — superseded July 6 2026: the shipped contact sheet re-resolves `--vs-color-trust` under `[data-theme="dark"]` → indigo-350 `#8477D9` (decision D4, supporting tint). Token binding unchanged; only the resolves-to annotation was stale.
- **Dialog geometry stash** (v1.2 "Dialog pointer for the future Overlays pass": box width 343 / radius 8 `--vs-radius-sm` / `--vs-elev-4` / `--vs-color-surface-bright` / padding `--vs-space-xl`; scrim `--vs-color-scrim`; open Q on canonical radius) — superseded June 2026: the Dialog shipped as `components-dialog.md` and owns all of this; the radius question was RESOLVED there (canonical app dialog radius = 8, `--vs-radius-sm`). None of it lives in the Feedback Block.
