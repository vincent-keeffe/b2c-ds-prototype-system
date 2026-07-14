# Dialog (App)

**Platform:** APP · **Category:** Overlays · blocking modal surface (consumer of the Backdrop primitive)
**Status:** SOLIDIFIED — v1.0 (June 17 2026, Overlays parallel batch, built after Backdrop) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Overlays tab → Dialog section
**Composes:** Backdrop primitive `.vs-backdrop` (`components-backdrop.md`) · real Buttons `.vs-btn--lg` Contained / Outline (`components-buttons.md`)
**Composed by:** any screen/flow that must block for a decision; Feedback Block routes fully-blocking states here (`components-feedback-block.md`)

> A Dialog is a centered, blocking box that sits on top of the shared **Backdrop**. Use it when the user must make a decision or acknowledge something before continuing — it intentionally interrupts and blocks the page beneath. The box never carries the scrim itself; it composes `vs-backdrop` for the dim + outside-tap dismiss, and owns `role="dialog"`, focus, and the action buttons. It is NOT the Bottom Sheet (filters / options / progressive content from the bottom edge, `components-sheet.md`) and not the transient Snackbar (`components-snackbar.md`) — pick via the component-selection guide, `00-INDEX.md` §1.5.

---

## 1. Purpose & where used

Forces a decision or acknowledgement before the user continues — confirmations, consequential choices, must-read notices, and image-led announcements. Rendered over the shared Backdrop at the top of the z-stack; everything beneath is dimmed and inert. When the content is browsable rather than blocking (filters, options, brief detail), route to the Bottom Sheet instead — the decision guide in `00-INDEX.md` §1.5 covers the overlay picks.

## 2. Anatomy

```
        ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   ← Backdrop (--vs-color-scrim)
        ░░  ┌──────────────────────────┐ ░
        ░░  │ [ media — variant 3 only ]│ ░   full-bleed, top corners = box radius
        ░░  │ Modal Header              │ ░   title → --t-heading (bold)
        ░░  │ Lorem ipsum dolor sit…    │ ░   body  → --t-minor, on-surface-2
        ░░  │ ┌──────────────────────┐  │ ░
        ░░  │ │      Label (Contained)│  │ ░   primary action — .vs-btn--lg, full width
        ░░  │ └──────────────────────┘  │ ░
        ░░  │ ┌──────────────────────┐  │ ░
        ░░  │ │      Label (Outline)  │  │ ░   optional secondary — stacked, gap 8 (variant 2)
        ░░  │ └──────────────────────┘  │ ░
        ░░  │ Lorem ipsum dolor sit amet│ ░   caption → --t-detail, on-surface-2
        ░░  └──────────────────────────┘ ░
        ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
```

| Part | Class | Required | Notes |
|---|---|---|---|
| Backdrop | `.vs-backdrop` `.vs-backdrop--visible` | Always | Reused primitive — scrim + outside-tap dismiss. Not reinvented. |
| Dialog surface | `.vs-dialog`, `.vs-dialog--open`, `.vs-dialog--closing` | Always | The box (`--open` = shown · `--closing` = exit animation). `role="dialog"`, `aria-modal="true"`, `aria-labelledby`. |
| Media (image top) | `.vs-dialog__media` | Variant 3 only | Full-bleed; top corners match the box radius; bottom square. |
| Header / title | `.vs-dialog__header` · `.vs-dialog__title` | Always | Title names the decision/content. |
| Body | `.vs-dialog__body` | Always | One paragraph (or short content). |
| Action group | `.vs-dialog__actions` | Always | Stacked, full-width `.vs-btn--lg`. 1 (Contained) or 2 (+ Outline). |
| Caption | `.vs-dialog__caption` | Optional (present in all 3 source variants) | Small legal/aux line. |

There is **no close ✕** in the app source — the app dialog is action-driven (the user picks a button or taps the scrim/Escape). This differs from web, which carries a dismiss ✕.

## 3. Dimensions & tokens

### Geometry (component-locked, from the source)

| Property | Value | Source / token |
|---|---|---|
| Box width | **343px** | source rect `width="343"` — component-locked |
| Box radius | **`--vs-radius-sm` (8)** | source `rx="8"` — RESOLVED (see below) |
| Box padding | **`--vs-space-xl` (24)** all sides | per build contract |
| Elevation | **`--vs-elev-4`** | strongest |
| Inner block gap | `--vs-space-lg` (16) | between media/header/body/actions/caption |
| Button gap (stacked) | `--vs-space-sm` (8) | source |
| Button height | 48 (`.vs-btn--lg`) | reused real button |
| Media ratio | ~16:9 (source ~311×188) | placeholder; real images keep their own ratio |

#### RESOLVED — canonical dialog radius = **8**
Three values were in play: app source SVG `rx=8`, web Dialog `--vs-radius-lg`→16, and an elevation note suggesting 12. **Decision: use the source-faithful 8 (`--vs-radius-sm`).** The app source is the authority for the app component, and 8 keeps the dialog visually consistent with app inputs/chips. **Flag to Vince:** this diverges from web's 16 — confirm we want app dialogs at 8 (tighter) rather than aligning to the web 16. Single-token redefinition if he prefers parity.

### Token map

| Property | Token | Light | Dark (theme-resolved) |
|---|---|---|---|
| Surface | `--vs-color-surface-bright` | `#FFFFFF` | `--vs-dark-2` `#242947` (= source dark dialog fill) |
| Radius | `--vs-radius-sm` | 8 | 8 |
| Elevation | `--vs-elev-4` | navy shadow | white-glow elevation (re-resolved in `:root`) |
| Padding | `--vs-space-xl` | 24 | 24 |
| Title | `--vs-color-on-surface` + `--t-heading-*` (w-bold) | `#04092C`, 20/700 | white |
| Body | `--vs-color-on-surface-2` + `--t-minor-*` | `#474B5E`, 14/400 | 70% white |
| Caption | `--vs-color-on-surface-2` + `--t-detail-*` | `#474B5E`, 12/400 | 70% white |
| Scrim (via Backdrop) | `--vs-color-scrim` | `rgba(4,9,44,.60)` | `rgba(0,0,0,.70)` |
| Primary button | `.vs-btn--contained` → `--vs-color-primary` | Cobalt | Cobalt |
| Secondary button | `.vs-btn--outline` → `--vs-color-primary` ink/stroke | Cobalt | Cobalt |
| Z — dialog | `--vs-z-modal` | 7000 | 7000 |
| Z — backdrop | `--vs-z-backdrop` | 5000 | 5000 |

> **Dark theme needs no per-property overrides.** Every content/surface value is a semantic token that re-resolves under `[data-theme="dark"]`. Dark contrast is judged on `--vs-color-surface` (`#101435`), the raised page the scrim dims — the dialog itself sits on `--vs-dark-2`.

> **Elevation ↔ stacking.** The `--vs-elev-4` + `--vs-z-*` pairing (modal at `--vs-z-modal` 7000 over its backdrop at `--vs-z-backdrop` 5000) is canonical in `tokens/elevation-tokens.md` (Stacking section · backdrop-pairing rule) — this spec only consumes those tokens.

No scoped `--vs-dialog-*` vars are minted; the only component-locked exception is the 343px box width above.

### Rebrand flag — Indigo → Cobalt
The source buttons are Indigo `#5D50CB` (and the Outline label/stroke `#312784`). Per the April 2026 primary-color rebrand (Cobalt is the primary CTA; exception granted by Vince), the Dialog **renders Cobalt** by reusing the real `.vs-btn--contained` / `--outline`, which bind to `--vs-color-primary`. Consistent with every prior app build (Snackbar, Banner, Product Card). The source Indigo is intentionally not reproduced.

## 4. Variants & modifiers

The app source shows exactly **three content compositions**. They share one box; only the content stack changes — there are no variant modifier classes.

| # | Name | Composition | When to choose it |
|---|---|---|---|
| 1 | **Single action** | Header + body + one Contained `.vs-btn--lg` + caption. | Acknowledgement — the user confirms they've read/accepted one thing ("Got It", "OK"). |
| 2 | **Two actions** | Variant 1 + a second **Outline** `.vs-btn--lg` below the primary, stacked, gap `--vs-space-sm` (8). | A real decision — primary action + an explicit decline/cancel path. |
| 3 | **With image** | Full-bleed media at the top + Header + body + one Contained button + caption. | Announcements / feature or event moments where a visual carries the message. |

Buttons are always **full-width and stacked** (never side-by-side) — matches the source and the mobile interaction target. The primary is Contained; the secondary, when present, is Outline.

## 5. States

| State | Class / trigger | Behavior |
|---|---|---|
| Closed | (not rendered) | Dialog + Backdrop absent from the layout; focus stays on the page. |
| Open (enter) | `.vs-dialog--open` added on mount | Enter motion below; Backdrop fades in slightly first. Focus moves into the dialog. |
| Closing (exit) | `.vs-dialog--closing` | Exit motion below; removed from DOM after the transition; focus returns to the opener. |
| Scrim-dismiss opt-out | `data-dismiss-on-backdrop="false"` on the host | Consequence-confirmation dialogs ignore scrim taps and require an explicit button choice (Escape acts as cancel/secondary). |
| Reduced motion | `prefers-reduced-motion: reduce` | Transform dropped; short opacity tween only (see Motion). |

No hover states — app is press/release; the buttons carry their own pressed/disabled states from `components-buttons.md`. Theme resolves via `[data-theme]` (Approach A) — never side-by-side markup.

### Motion

Enter and exit mirror the web Dialog, expressed in app tokens.

- **Enter:** `opacity 0→1` + `translateY(16px)→0` + `scale(.98)→1` over `--vs-duration-slow` (340) on `--vs-ease-entrance`. The dialog arrives on top of the already-settled scrim (the Backdrop fades in slightly first on `--vs-duration-base`).
- **Exit:** `opacity 1→0` + `translateY→8px` + `scale→.99` over `--vs-duration-fast` (130) on `--vs-ease-exit`. Crisp departure; the page reappears quickly.
- **Reduced motion:** transform dropped; the dialog snaps in/out with a short opacity tween on `--vs-ease-standard`. The dialog must still appear — it is the focus target, not an effect.

No raw timing values — all via `--vs-duration-*` / `--vs-ease-*`.

## 6. Rules — do / don't

**Backdrop reuse (shared interface).** The Dialog **composes** the canonical Backdrop primitive — it does not define its own scrim.

- Markup: a `.vs-backdrop.vs-backdrop--visible` element rendered immediately before the `.vs-dialog`.
- Color, fade timing, dismiss behavior, and `aria-hidden` all come from `components-backdrop.md` unchanged.
- Stacking: backdrop at `--vs-z-backdrop` (5000); dialog raises itself to `--vs-z-modal` (7000) above it.
- Dismiss: tap scrim + `Escape` close the dialog (host owns focus return). A confirmation dialog with consequences may opt out of scrim-dismiss via `data-dismiss-on-backdrop="false"` and require an explicit button choice.

**Scrolling.**

- For long content, the **body** scrolls; header, action group, and caption stay pinned. Never scroll the whole box as one block.
- The 343 box has a max-height in production (`calc(100vh − 96px)` equivalent) so the scrim shows above and below.

**Composition.**

- Actions are the real `.vs-btn .vs-btn--lg` (Contained / Outline) — never a hand-rolled button; always full-width and stacked, never side-by-side.
- The v1.0 app Dialog ships **no close ✕** (action / scrim / Escape driven — see Open questions #2). If a dismissible variant is ever approved, its header close/back composes `vs-icon-btn vs-icon-btn--text` — the pinned shared interface in `components-icon-button.md` (same contract as the Sheet header) — **never a bespoke local close button**.
- **When NOT to use:** filters / options / browsable detail → Bottom Sheet (`components-sheet.md`); transient confirmations → Snackbar (`components-snackbar.md`); non-blocking hints → Tooltip (`components-tooltip.md`).
- Platform boundary: this spec is app-only; the web equivalent is `components-overlays.md` (web package) → "Dialog / Modal" — see the Web parity table at the tail.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| `__title` | Names the decision/content | Screen/flow supplies | Not established — no truncation rule in source (flagged) | Required — never render a title-less dialog (`aria-labelledby` targets it) |
| `__body` | One paragraph (or short content) | Screen/flow supplies | Body scrolls; header/actions/caption stay pinned (§6) | Required |
| `__actions` labels | 1 button (variant 1/3) or 2 (variant 2) | Screen/flow supplies; Title Case | None — full-width buttons, short labels | Primary Contained always present; Outline secondary only in variant 2 |
| `__caption` | Small legal/aux line | Screen/flow supplies | Not established (flagged) | Optional — omit the `<p>` entirely when absent |
| `__media` (variant 3) | Image | Performer/production imagery resolves through `shared/performer-images.md` (catalog-first; never a hardcoded URL) | `object-fit: cover` inside the box; real images keep their own ratio | `--vs-color-surface-container` fill shows behind/instead of the media while loading or on image fail |

Everything else — box geometry, tokens, button treatments, stacking — NEVER varies with data.

## 8. Copy & voice

- **Buttons:** Title Case (system-wide button rule), short verb-led labels.
- **Title:** names the decision or content in a few words. No explicit case rule established in the source (demo placeholder is "Modal Header") — flagged; do not invent one.
- **Body:** one short paragraph; front-load the consequence so the user can decide fast.
- **Caption:** small legal/aux print at `--t-detail`.
- **Voice:** per `shared/brand-guidelines.md` (Celebratory · Relatable · In-the-Know). A dialog interrupts — copy must earn the interruption: clear and decisive, never alarmist, no filler.

## 9. Reference markup & CSS

Copy-paste per variant. In production the Backdrop is `position:fixed; inset:0` (z `--vs-z-backdrop`) and the dialog is fixed-centered at `--vs-z-modal`.

**Variant 1 — Single action**

```html
<!-- Backdrop sits below the dialog in the z-stack -->
<div class="vs-backdrop vs-backdrop--visible" aria-hidden="true"></div>

<div class="vs-dialog vs-dialog--open"
     role="dialog" aria-modal="true"
     aria-labelledby="dlg1-title" aria-describedby="dlg1-body">
  <header class="vs-dialog__header">
    <h3 class="vs-dialog__title" id="dlg1-title">Modal Header</h3>
  </header>
  <p class="vs-dialog__body" id="dlg1-body">
    Lorem ipsum dolor sit amet, consectetur adipiscing elit interdum hendrerit ex vitae sodales.
  </p>
  <div class="vs-dialog__actions">
    <button type="button" class="vs-btn vs-btn--lg vs-btn--contained">Label</button>
  </div>
  <p class="vs-dialog__caption">Lorem ipsum dolor sit amet.</p>
</div>
```

**Variant 2 — Two actions** (adds the stacked Outline secondary)

```html
<div class="vs-backdrop vs-backdrop--visible" aria-hidden="true"></div>

<div class="vs-dialog vs-dialog--open"
     role="dialog" aria-modal="true"
     aria-labelledby="dlg2-title" aria-describedby="dlg2-body">
  <header class="vs-dialog__header">
    <h3 class="vs-dialog__title" id="dlg2-title">Modal Header</h3>
  </header>
  <p class="vs-dialog__body" id="dlg2-body">
    Lorem ipsum dolor sit amet, consectetur adipiscing elit interdum hendrerit ex vitae sodales.
  </p>
  <div class="vs-dialog__actions">
    <button type="button" class="vs-btn vs-btn--lg vs-btn--contained">Label</button>
    <button type="button" class="vs-btn vs-btn--lg vs-btn--outline">Label</button>
  </div>
  <p class="vs-dialog__caption">Lorem ipsum dolor sit amet.</p>
</div>
```

**Variant 3 — With image** (full-bleed media at the top)

```html
<div class="vs-backdrop vs-backdrop--visible" aria-hidden="true"></div>

<div class="vs-dialog vs-dialog--open"
     role="dialog" aria-modal="true"
     aria-labelledby="dlg3-title" aria-describedby="dlg3-body">
  <div class="vs-dialog__media">
    <img src="…" alt="…">   <!-- decorative media: aria-hidden="true" + empty alt -->
  </div>
  <header class="vs-dialog__header">
    <h3 class="vs-dialog__title" id="dlg3-title">Modal Header</h3>
  </header>
  <p class="vs-dialog__body" id="dlg3-body">
    Lorem ipsum dolor sit amet, consectetur adipiscing elit interdum hendrerit ex vitae sodales.
  </p>
  <div class="vs-dialog__actions">
    <button type="button" class="vs-btn vs-btn--lg vs-btn--contained">Label</button>
  </div>
  <p class="vs-dialog__caption">Lorem ipsum dolor sit amet.</p>
</div>
```

**Full CSS** (token-bound; lives in the contact sheet's `<style>` block, Overlays · Dialog)

```css
/* ── Dialog surface ──────────────────────────────────────────
   width 343 + radius 8 + elev-4 + padding 24, centered over scrim. */
.vs-dialog {
  /* PRODUCTION: position:fixed; top:50%; left:50%;
     transform:translate(-50%,-50%); z-index:var(--vs-z-modal) (7000). */
  box-sizing: border-box;
  width: 343px;                                /* component-locked (source) */
  max-width: calc(100% - var(--vs-space-xl));  /* never overflow narrow viewports */
  padding: var(--vs-space-xl);                 /* 24 */
  background: var(--vs-color-surface-bright);  /* white light · #242947 (--vs-dark-2) dark — theme-resolved */
  border-radius: var(--vs-radius-sm);          /* 8 — source rx=8 (RESOLVED, §3) */
  box-shadow: var(--vs-elev-4);                /* strongest elevation */
  display: flex;
  flex-direction: column;
  gap: var(--vs-space-lg);                     /* 16 — between header/body/actions/caption blocks */

  /* Enter motion: fade + slight rise/scale, mirrors web Dialog. */
  opacity: 0;
  transform: translateY(16px) scale(0.98);
  transition:
    transform var(--vs-duration-slow) var(--vs-ease-entrance),
    opacity   var(--vs-duration-slow) var(--vs-ease-entrance);
}
.vs-dialog--open {
  opacity: 1;
  transform: translateY(0) scale(1);
}
.vs-dialog--closing {
  opacity: 0;
  transform: translateY(8px) scale(0.99);
  transition:
    transform var(--vs-duration-fast) var(--vs-ease-exit),
    opacity   var(--vs-duration-fast) var(--vs-ease-exit);
}

/* ── Image top (variant 3) ───────────────────────────────────
   Full-bleed to the box edges; top corners match the box radius,
   bottom corners square (header sits flush beneath). Pulls out of
   the 24px padding with negative margins. */
.vs-dialog__media {
  margin: calc(-1 * var(--vs-space-xl)) calc(-1 * var(--vs-space-xl)) 0; /* -24 top/sides */
  border-top-left-radius: var(--vs-radius-sm);   /* 8 — matches box */
  border-top-right-radius: var(--vs-radius-sm);
  overflow: hidden;
  background: var(--vs-color-surface-container); /* placeholder fill behind the media */
  aspect-ratio: 16 / 9;                          /* placeholder ratio (source ~311×188) */
}
.vs-dialog__media img,
.vs-dialog__media svg {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* ── Header (title) — type: @include t-heading (bold) ─────── */
.vs-dialog__header { margin: 0; }
.vs-dialog__title {
  margin: 0;
  font-family: var(--t-family);
  font-size: var(--t-heading-size);             /* 20 */
  font-weight: var(--t-heading-w-bold);         /* 700 — source header is bold */
  line-height: var(--t-heading-lh);
  letter-spacing: var(--t-heading-ls-bold);
  color: var(--vs-color-on-surface);            /* #04092C light · white dark */
}

/* ── Body paragraph — type: @include t-minor ────────────────── */
.vs-dialog__body {
  margin: 0;
  font-family: var(--t-family);
  font-size: var(--t-minor-size);               /* 14 */
  font-weight: var(--t-minor-w);                /* 400 */
  line-height: var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls);
  color: var(--vs-color-on-surface-2);          /* #474B5E light · 70% white dark */
}

/* ── Action group — stacked, full-width real .vs-btn--lg ───── */
.vs-dialog__actions {
  display: flex;
  flex-direction: column;
  gap: var(--vs-space-sm);                      /* 8 */
}
.vs-dialog__actions .vs-btn { width: 100%; }

/* ── Footer caption — type: @include t-detail ───────────────── */
.vs-dialog__caption {
  margin: 0;
  font-family: var(--t-family);
  font-size: var(--t-detail-size);              /* 12 */
  font-weight: var(--t-detail-w);               /* 400 */
  line-height: var(--t-detail-lh);
  letter-spacing: var(--t-detail-ls);
  color: var(--vs-color-on-surface-2);          /* secondary ink — theme-resolved */
}

/* ── Reduced motion — dialog still appears; only the tween drops */
@media (prefers-reduced-motion: reduce) {
  .vs-dialog,
  .vs-dialog--closing {
    transform: none;
    transition: opacity var(--vs-duration-fast) var(--vs-ease-standard);
  }
}

/* ── Dark theme — no per-property overrides needed: every value
   is a semantic token that re-resolves under [data-theme="dark"].
   The rule below only confirms the elev-4 shadow swap in :root. */
[data-theme="dark"] .vs-dialog {
  box-shadow: var(--vs-elev-4);                 /* re-resolves to the dark elevation in :root */
}
```

> **Demo discipline.** In production the Backdrop is `position:fixed; inset:0` (z `--vs-z-backdrop`) and the dialog is fixed-centered at `--vs-z-modal`. In the contact-sheet demo both are scoped to a static `.vs-dialog-stage` (`position:relative`) so the modal renders inline instead of covering the page. Single instance per variant; light/dark via the global `[data-theme]` toggle — no side-by-side, no `.ct-darkwrap`.

## 10. Accessibility

- `.vs-dialog` carries `role="dialog"`, `aria-modal="true"`, `aria-labelledby` → title id, `aria-describedby` → body id.
- On open: focus moves into the dialog (first action button, or the title if none). Focus is **trapped** — Tab / Shift+Tab cycle only within the dialog.
- On close: focus **returns** to the control that opened it.
- The Backdrop is `aria-hidden="true"`, never focusable. While the dialog is open, all siblings are `aria-hidden` + `inert`.
- `Escape` closes (or, for consequence-confirmation dialogs, acts as cancel/secondary).
- Buttons are real `<button>`s with visible labels; the media is decorative (`role="img"` + label or `aria-hidden` for pure decoration).
- Tap targets: full-width 48px `.vs-btn--lg` actions. Dark contrast is judged on `--vs-color-surface` (`#101435`) per system rule; the dialog surface itself is `--vs-dark-2`.
- Reduced motion: transform dropped, opacity-only tween — the dialog must still appear (§5 Motion).

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (title, body, action labels, caption, media), and variant selection (1/2/3) from §4.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions (343 box, radius 8, padding 24, gaps 16/8), button treatments/stacking, or copy-case rules — unless the task input directly specifies the change. Never add a bespoke close button (§6) or a local scrim (compose `.vs-backdrop`).
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Web parity notes

| Aspect | Web Dialog (`components-overlays.md`, web package) | App Dialog | Why |
|---|---|---|---|
| Width | 480 default (desktop) | 343 (component-locked) | Mobile-first source |
| Radius | 16 (`--vs-radius-lg`) | **8** (`--vs-radius-sm`) | Source-faithful; flagged for confirmation |
| Close ✕ | Required for dismissible | **None** | App source is action/scrim-driven |
| Button layout | Horizontal footer, right-aligned | **Stacked, full-width** | Mobile tap targets; source |
| Caption | — | Footer caption line | Present in all 3 app source variants |
| Scrim, motion, a11y | Same vocabulary | Same vocabulary (app tokens) | Shared system |

## Open questions for Vince

1. **Radius parity.** App dialog uses **8** (source); web uses **16**. Keep app at 8, or align both to 16? (One-token change either way.)
2. **No close ✕.** App source shows no dismiss ✕ — dialogs close via action buttons / scrim / Escape. Confirm we omit the ✕ for app, or add an optional dismissible variant with a corner ✕ (reusing `vs-icon-btn vs-icon-btn--text`, the pinned interface in `components-icon-button.md`) for non-consequential dialogs.
3. **Caption role.** Modeled the footer caption at `--t-detail` (12). If it ever carries inline links (terms-style), confirm the link treatment — same as the Sheet's terms caption.
4. **Media ratio.** Used a 16:9 placeholder for variant 3; the source crop is ~311×188 (~5:3). Confirm a canonical media ratio for image-top dialogs, or leave it content-driven.
5. **Backdrop blur for brand moments.** Inherits the Backdrop's open question — should reward/checkout dialogs get the optional blur scrim?
