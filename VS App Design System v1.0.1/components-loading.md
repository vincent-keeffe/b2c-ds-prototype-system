# Loading (App)

**Platform:** APP · **Category:** Feedback · indeterminate loading indicators (merged multi-part file)
**Status:** SOLIDIFIED — v1.0 (built June 17 2026; **revised June 17 2026** per Vince feedback: (1) spinner now genuinely animates as a spinning arc — corrected `pathLength` **attribute** technique, see Part A §2 "Arc technique"; (2) the in-button spinner is now a **Button loading state** on the real `.vs-btn` component, not a bespoke button — Bouncing-Triangles loader unchanged, Vince approved) · Lottie production assets + hybrid implementation July 1 2026 · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → **Feedback** tab → **Loading** section
**Covers:** Part A — Spinner (Small · Default + surface variants; in-button = Button loading state) | Part B — Bouncing-Triangles Loader (branded; Lottie production asset + CSS re-creation)
**Composes:** — (primitive; Part B ships the Lottie assets `assets/lottie/loading-maps-light.json` · `assets/lottie/loading-maps-dark.json`) · **Composed by:** Buttons (`components-buttons.md` → "Loading state" composes the Spinner) · Ticket Tab pull-to-refresh (`screen-ticket-tab.md` reuses `.vs-triloader--pill`)
**Shared logic:** — none; Spinner geometry/sizes follow web parity — `web/messaging.md` Part B "Spinner" (web package)

> Two indeterminate loaders for unknown-duration waits. The **Spinner** (Part A) is the default workhorse — a circular indeterminate ring used inline, in buttons, and for contained/full-screen loads. The **Bouncing-Triangles loader** (Part B) is the *branded* loader built from the four-color brandmark triangles — reserved for longer waits and high-visibility moments where personality is worth the screen weight.
>
> For content that can render progressively (lists, cards), prefer a **Skeleton Loader** — see *Related / deferred* at the bottom. Skeleton is not in this source set and is out of scope for v1.0.

---

# PART A — Spinner

A circular indeterminate indicator. One arc rotates at a constant speed over a static track ring.

## 1. Purpose & where used

Unknown-duration waits in tight UI spaces: inline beside short text (the `.vs-spinner-inline` "Loading…" lockup), inside buttons (as the **Button loading state** — see §6/§9), and contained-area / panel loading. It is the app's default loader; the branded Part B loader takes over for long waits (≥ 2s) and high-visibility moments. For picking between Feedback primitives, see the component-selection guide (`00-INDEX.md` §1.5).

## 2. Anatomy

```
        ┌─────┐
       ╱       ╲     ← Active arc (rotating ~25% of circumference)
      │         │      • stroke color = --vs-color-primary (Cobalt)
      │         │      • track  color = --vs-color-outline
       ╲       ╱
        └─────┘
        ↑
      Diameter (Small 16 · Default 24)
```

| Part | Class | Notes |
|---|---|---|
| Wrapper | `.vs-spinner` | Sets size, hosts the rotation animation, carries a11y attributes. |
| Track ring | `.vs-spinner__track` | Static full circle, `--vs-color-outline`. |
| Active arc | `.vs-spinner__arc` | Rotating ~90° arc, `--vs-color-primary`, round caps. See **Arc technique** below — `pathLength="100"` **attribute** + `stroke-dasharray: 25 100`. |
| Inline lockup | `.vs-spinner-inline` + `.vs-spinner-inline__label` | Optional composition: Small spinner + "Loading…" label (the source "Loading…" pill). |

### Arc technique (corrected)

The visible arc is **not** painted with CSS `pathLength` — `pathLength` is an **SVG attribute, not a CSS property**, so setting it in CSS is a silent no-op. Instead:

1. The `<circle class="vs-spinner__arc">` carries **`pathLength="100"` as an attribute** in the markup. This normalizes the circle's geometry to **100 units** regardless of its actual radius.
2. CSS then sets `stroke-dasharray: 25 100;` — a **25-unit (≈90°) visible dash**, 100-unit gap. Because the path is 100 units long, this reliably paints exactly a quarter-circle arc as the spinner "head."
3. The `.vs-spinner` wrapper rotates continuously via `@keyframes vs-spin` (`rotate(0deg)`→`rotate(360deg)`) at `var(--vs-duration-loop-spin)` `var(--vs-ease-linear)` `infinite`.

> Adjust the visible-arc length by changing the first dash number against the 100-unit base: `25 100` ≈ 90°, `50 100` = 180°, `75 100` = 270°. v1.0 uses `25 100` for a clean spinner head. The track ring keeps its full circle (no dash).

## 3. Dimensions & tokens

The source pair is the **Default** size (a 16-ish-px spinner glyph inside a "Loading…" pill). Web parity defines a four-step scale (sm/md/lg/xl); the app ships the **two sizes that match native usage** and references the web scale for full-screen cases.

| Size | Modifier | Diameter | Stroke | Use |
|---|---|---|---|---|
| **Small** | `.vs-spinner--sm` | 16px | 2px | Inline, inside buttons, beside short text. **Matches the source "Loading…" glyph.** |
| **Default** | *(base)* | 24px | 2.5px | Contained-area / panel loading. |

> Larger full-screen blocking spinners (web `lg` 40 / `xl` 56) are valid but rare in app; reuse the web sizes (`web/messaging.md` (web package)) if a full-screen blocking spinner is ever needed. In practice the **Bouncing-Triangles loader (Part B)** is the app's preferred full-screen / long-wait loader.
>
> **Inside a button** the spinner is **not** on this two-step scale — it is sized to the button height by `.vs-btn--loading` (`--lg` → 24, `--md` → 20, `--sm` → 16) so it reads as a balanced control rather than a tiny dot. See §9 *In-button spinner* + `components-buttons.md` → "Loading state".

### Color & token map

The source SVG draws the spinner arc in `#9B83F7` (indigo-325) on **both** light and dark. This loader **migrates that arc to `--vs-color-primary` (Cobalt)** to match the documented spinner system (web parity) and the Indigo→Cobalt app rebrand — the same migration already applied to the Switch (source `#5D50CB` → Cobalt). See **Open question Q1** at the bottom of this file.

| Property | Token | Light | Dark |
|---|---|---|---|
| Track ring | `--vs-color-outline` | `#D3D3DC`-family (gray-200) | white @ 30% |
| Active arc (default) | `--vs-color-primary` | `#1C6CDC` | `#277CF4` (brighter Cobalt re-resolves automatically) |
| Active arc (on dark image / over photo) | `--vs-color-on-surface-dark` / white | `#FFFFFF` | `#FFFFFF` |
| Active arc (inside primary button) | `--vs-color-on-primary` | `#FFFFFF` | `#FFFFFF` |
| Inline label color | `--vs-color-on-surface` | resolves per theme | (shipped demo binding) |
| Inline label type | `--t-minor` (size · lh · ls · w) | 14 / 400 | — |
| Inline lockup gap | `--vs-space-sm` | 8 | — |
| Rotation duration | `--vs-duration-loop-spin` (defined in `tokens/motion-tokens.md`) | 900ms | 900ms |
| Rotation easing | `--vs-ease-linear` | `linear` | `linear` |

**Why linear:** any non-linear easing makes the spinner appear to speed up and slow down, implying uneven progress. Indeterminate rotation must be constant.

**Theme-dynamic:** Track + arc both reference theme-resolved tokens, so the single instance stays legible on light (`#FFFFFF`) and dark (`#101435` surface) without duplicated markup. Verified: Cobalt arc on gray-200 track (light) and brighter Cobalt arc on white-30% track (dark) both clear contrast against their surface.

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Default | `vs-spinner` | 24px / 2.5px stroke | Contained-area / panel loading. |
| Small | `vs-spinner--sm` | 16px / 2px stroke | Inline, beside short text; the source "Loading…" glyph size. |
| On primary | `vs-spinner--on-primary` | arc → `--vs-color-on-primary` (white) | Inside a **Contained** button's loading state. Inside Outline/Text buttons the bare `.vs-spinner` keeps the Cobalt arc. |
| On image | `vs-spinner--on-image` | arc → `#FFFFFF`, track → `rgba(255,255,255,0.35)` /* component-locked — theme-independent */ | Over a photo / dark image where theme tokens would vanish. |
| Inline lockup | `vs-spinner-inline` (+ `__label`) | flex row: Small spinner + text label | "Loading…" beside short copy — the source pill composition. |

**In-button is NOT a variant of this component** — it is the Button's `.vs-btn--loading` state composing this Spinner (see §9). Do not reach for a spinner size modifier inside a button; the button sizes it.

## 5. States

A spinner is binary: **spinning** (visible, animating) or **absent** (removed once loading resolves). It has no hover/press/disabled states. When loading completes, remove the spinner and announce the result via the live region (see §10). Theme resolves via `[data-theme]` — never side-by-side markup.

## 6. Rules — do / don't

- **Rotation is constant-speed linear** — never swap in a non-linear easing (it reads as uneven progress; see §3 "Why linear").
- **In-button loading = a Button state, not a Loading variant.** Compose the Spinner inside the real `.vs-btn` via `.vs-btn--loading` (`components-buttons.md` → "Loading state") — never hand-roll a loading button.
- Never center an in-button spinner with `transform` — the spin animation owns `transform` (box-model centering; details in §9).
- The SVG arc/track are decoration — `aria-hidden="true"`; the wrapper carries the a11y attributes (§10).
- **When NOT to use:** waits ≥ 2s / high-visibility brand moments → **Part B** below; progressively-renderable content (lists, cards) → Skeleton (see *Related / deferred*); determinate progress → Progress Bar (`components-progress-bar.md`).
- Platform boundary: this spec is app-only; the web equivalent is `web/messaging.md` Part B "Spinner" (web package).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| SR label | `aria-label` — "Loading" or contextual ("Loading tickets") | authored per context | — | never empty — a spinner without a label is invisible to screen readers |
| Inline label | `.vs-spinner-inline__label` text — "Loading…" | authored; optional composition | single short line | omit the whole `.vs-spinner-inline` lockup and use a bare spinner |

The arc, track, sizes, stroke widths, and dash geometry are **never** data-driven. No performer imagery renders in this component.

## 8. Copy & voice

Present-tense progressive, sentence case with ellipsis, as shipped in the demo: "Loading…". SR labels are plain and contextual ("Loading", "Loading tickets"). Loader copy is calm and functional — never celebratory or urgent; generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know) with the volume turned down (a loader never hypes).

## 9. Reference markup & CSS

> **Note the `pathLength="100"` attribute on every `.vs-spinner__arc` circle.** It is required for the dash to render as an arc (see §2 Arc technique). The track circle does **not** carry it.

```html
<!-- Default (24) spinner with screen-reader label -->
<span class="vs-spinner" role="status" aria-label="Loading">
  <svg viewBox="0 0 24 24" aria-hidden="true">
    <circle class="vs-spinner__track" cx="12" cy="12" r="10"></circle>
    <circle class="vs-spinner__arc"   cx="12" cy="12" r="10" pathLength="100"></circle>
  </svg>
</span>

<!-- Small spinner + "Loading…" label (source "Loading…" pill composition) -->
<span class="vs-spinner-inline" role="status">
  <span class="vs-spinner vs-spinner--sm" aria-hidden="true">
    <svg viewBox="0 0 24 24"><circle class="vs-spinner__track" cx="12" cy="12" r="10"></circle><circle class="vs-spinner__arc" cx="12" cy="12" r="10" pathLength="100"></circle></svg>
  </span>
  <span class="vs-spinner-inline__label">Loading…</span>
</span>

<!-- On-image spinner (over a photo / dark image) -->
<span class="vs-spinner vs-spinner--on-image" role="status" aria-label="Loading">
  <svg viewBox="0 0 24 24" aria-hidden="true"><circle class="vs-spinner__track" cx="12" cy="12" r="10"></circle><circle class="vs-spinner__arc" cx="12" cy="12" r="10" pathLength="100"></circle></svg>
</span>

<!-- In-button spinner = BUTTON LOADING STATE on the REAL Button component (.vs-btn).
     The Button hides its .vs-btn__label (visibility:hidden → width locked) and
     box-model-centers the spinner (inset:0; margin:auto — NOT transform). The
     in-button spinner is sized to the button height by .vs-btn--loading, not the
     standalone 16/24 scale. The loading state itself is documented in
     components-buttons.md → "Loading state". -->
<button class="vs-btn vs-btn--lg vs-btn--contained vs-btn--loading" aria-busy="true">
  <span class="vs-spinner vs-spinner--on-primary" aria-hidden="true">
    <svg viewBox="0 0 24 24"><circle class="vs-spinner__track" cx="12" cy="12" r="10"></circle><circle class="vs-spinner__arc" cx="12" cy="12" r="10" pathLength="100"></circle></svg>
  </span>
  <span class="vs-btn__label">Place Order</span>
</button>
```

**The in-button spinner is a Button loading state, not a Loading-component variant.** It composes this Spinner inside the **real `.vs-btn`** component (`components-buttons.md`): `.vs-btn--loading` hides the `.vs-btn__label` via `visibility:hidden` (footprint preserved — no resize / layout shift), centers the spinner over it, and locks `pointer-events` while `aria-busy="true"`. Inside a **Contained** button add `.vs-spinner--on-primary` so the arc uses `--vs-color-on-primary` (white); inside **Outline/Text** the bare `.vs-spinner` keeps the `--vs-color-primary` Cobalt arc.

Two details are owned by the Button spec and called out here because they affect the Spinner:

1. **Centering is box-model, not `transform`.** The spinner is centered with `position:absolute; inset:0; margin:auto;` — **never** `transform: translate(-50%,-50%)`. The Spinner's own `@keyframes vs-spin` drives the `transform` property, so a centering `transform` would be overwritten the instant the spin animates and the spinner would drift off-center. `inset:0; margin:auto` centers via the box model and leaves `transform` free to spin. (This was the off-center root cause Vince flagged.)
2. **In-button spinner is sized to the button**, not the standalone 16/24 scale — a Small-16 dot reads as too small inside a 48-tall button. `.vs-btn--loading` component-locks: `--lg` → **24**, `--md` → **20**, `--sm` → **16**. So inside a button you do **not** add `.vs-spinner--sm` (the button sizes it).

The `.vs-btn--loading` modifier — including the **token-bound CTA→loading cross-fade** (label out on `--vs-duration-fast`/`--vs-ease-exit`, spinner in on `--vs-duration-base`/`--vs-ease-entrance`) — is owned by and fully specified in the Button spec.

### Reference CSS — Spinner (token-bound)

Spinner sizes: default `.vs-spinner` = 24 / stroke 2.5; `.vs-spinner--sm` = 16 / 2. Surface variants: `--on-primary` (inside a Contained button), `--on-image` (over a photo/dark image — theme-independent white).

```css
/* ── Spinner (indeterminate arc) ── */
.vs-spinner {
  --spinner-size: 24px;
  --spinner-stroke: 2.5px;
  width: var(--spinner-size); height: var(--spinner-size);
  display: inline-block; vertical-align: middle; position: relative;
  animation: vs-spin var(--vs-duration-loop-spin) var(--vs-ease-linear) infinite;   /* constant-speed — never reads as progress */
}
.vs-spinner svg { width: 100%; height: 100%; display: block; }
.vs-spinner__track { stroke: var(--vs-color-outline); stroke-width: var(--spinner-stroke); fill: none; }
.vs-spinner__arc {
  stroke: var(--vs-color-primary);          /* Cobalt — resolves brighter on dark */
  stroke-width: var(--spinner-stroke); stroke-linecap: round; fill: none;
  stroke-dasharray: 25 100;                 /* <circle pathLength="100"> → ~90° visible arc — component-locked */
  stroke-dashoffset: 0;
}
.vs-spinner--sm { --spinner-size: 16px; --spinner-stroke: 2px; }
.vs-spinner--on-primary .vs-spinner__arc { stroke: var(--vs-color-on-primary); }   /* in a Contained button */
.vs-spinner--on-image   .vs-spinner__arc { stroke: #FFFFFF; }                       /* over photo/dark image — theme-independent (component-locked) */
.vs-spinner--on-image   .vs-spinner__track { stroke: rgba(255,255,255,0.35); }
@keyframes vs-spin { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }

/* Inline "Loading…" composition (source pill) */
.vs-spinner-inline { display: inline-flex; align-items: center; gap: var(--vs-space-sm); }
.vs-spinner-inline__label {
  font-size: var(--t-minor-size);
  line-height: var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls);
  font-weight: var(--t-minor-w);
  color: var(--vs-color-on-surface);
}

/* Reduced motion — rotation stops; slow opacity pulse still reads as "busy" */
@media (prefers-reduced-motion: reduce) {
  .vs-spinner {
    animation: vs-spinner-pulse var(--vs-duration-base) var(--vs-ease-standard) infinite alternate;
  }
  @keyframes vs-spinner-pulse {
    from { opacity: 1; }
    to   { opacity: 0.35; }
  }
}
```

> Dark values resolve via `[data-theme]`; the `--on-image` arc/track are the intentional theme-independent exceptions (commented above). The in-button sizing + cross-fade CSS lives in `components-buttons.md` → "Loading state".

## 10. Accessibility

- The loading wrapper carries `role="status"` + `aria-label="Loading"` (or a contextual label, e.g. "Loading tickets").
- The SVG arc is `aria-hidden="true"` — it's decoration. In the inline lockup the visible label doubles as the SR text.
- For button loading, add `aria-busy="true"` to the button.
- For section loading, add `aria-busy="true"` to the container; wrap in `aria-live="polite"`.
- On completion: remove the loader, set `aria-busy="false"`, announce the result via the live region.
- Contrast: Cobalt arc verified on gray-200 track (light) and brighter Cobalt on white-30% track against `--vs-color-surface` `#101435` (dark).
- **Reduced motion (`prefers-reduced-motion: reduce`):** rotation stops; the wrapper switches to a slow opacity **pulse** (`--vs-duration-base` alternate) so it still reads as "busy" without spinning. (Pure-static is also acceptable; pulse is gentler than a frozen ring.) The Button cross-fade collapses to an instant swap (Button-spec-owned).

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (SR label, inline label copy) and variant selection from §4.
> **You may NOT change:** class names, DOM structure (including the `pathLength="100"` attribute), token bindings, the `25 100` dash geometry, sizes/strokes, states, the linear easing, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

# PART B — Bouncing-Triangles Loader (branded)

The hero / long-wait loader. Four equilateral triangles — one in each brand color — bounce in a staggered wave inside a pill, optionally with a "Hang tight…" support line beneath.

## 1. Purpose & where used

Branded loading for **longer waits (≥ 2s)** and high-visibility moments: app-wide transitions (logging in, checking availability, finalizing purchase), empty states, and screens with more visual freedom where brand tone is worth the screen weight. Shipped usage: Ticket Tab pull-to-refresh (`screen-ticket-tab.md` — collapsible `.vs-triloader--pill`, not always-on). The Spinner (Part A above) remains the default for tight UI spaces.

## 2. Anatomy

```
   ┌────────────────────────────────┐
   │      ▽   ▽   ▽   ▽             │  ← .vs-triloader__row — 4 × .vs-triloader__tri, apex DOWN
   └────────────────────────────────┘  ← optional .vs-triloader--pill (stadium container)
             Hang tight…               ← .vs-triloader__label (optional support line)
             (hidden) ○ Loading…       ← .vs-triloader__fallback (reduced-motion spinner)
```

| Part | Class | Notes |
|---|---|---|
| Wrapper | `.vs-triloader` | column flex, carries a11y attributes. |
| Pill container (optional) | `.vs-triloader--pill` | stadium chip, `--vs-color-surface-bright` + `--vs-radius-full` + `--vs-elev-1`. |
| Triangle row | `.vs-triloader__row` | 4 triangles, baseline-aligned, decorative (`aria-hidden`). |
| Triangle | `.vs-triloader__tri` + `--1…--4` | border-built equilateral, **apex down**, fixed brand color each. |
| Support line (optional) | `.vs-triloader__label` | `--t-minor`, `--vs-color-on-surface-2`. |
| Reduced-motion fallback | `.vs-triloader__fallback` | hidden by default; shows a Small spinner under `prefers-reduced-motion` (§10). |

### Geometry (measured from source)

- **Pill container:** rounded "stadium" shape, `--vs-radius-full`, **~36px tall** (source; pad `--vs-space-sm`/`--vs-space-md` = 8/12). Fill = `--vs-color-surface-bright` (white light / `#242947` dark). The loader reads as a chip floating on whatever surface it sits on; a contained/pill variant is `.vs-triloader--pill` (the default demo composites triangles directly on the surface).
- **Triangles:** 4 equilateral triangles, **point DOWN (apex down — the VS brandmark orientation)**, ~14px wide each, ~6px gap, baseline-aligned in a row. Built with `border-top` (not `border-bottom`) so the apex points down. (Corrected July 1 2026 — was pointing up.)
- **Colors (sampled from the source raster, left → right):**

| # | Source hex (authored Lottie) | Role | Token |
|---|---|---|---|
| 1 | `#CE3197` | Magenta — brand/secondary | `--vs-color-secondary` (`magenta-400`) |
| 2 | `#277CF4` | Cobalt — primary (the brighter brandmark cobalt) | `--vs-cobalt-400` |
| 3 | `#13BDC3` | Teal — accent | `--vs-color-accent` (`teal-400`) |
| 4 | `#5D50CB` | Indigo — trust | `--vs-color-trust` (`indigo-400`) |

> These four are the **authored loader palette** — verified against the shipped Lottie asset (`#CE3197 / #277CF4 / #13BDC3 / #5D50CB`). ⚠ Note (Vince, July 7 2026): this is **NOT the brandmark palette** — the canonical brandmark is `#CE3197 · #0951B6 · #0983B6 · #13BDC3`, no Indigo (see `logos.md`). The loader palette is CONFIRMED correct as authored (Vince, July 7 2026) — keep as-is; do not re-author toward the brandmark palette. Fixed brand expression — does NOT re-resolve per theme; only the optional support text re-themes.

## 3. Dimensions & tokens

### Intended animation (source behavior notes)

The source behavior notes specify: *"Should loop seamlessly with smooth easing"* and *"Must support accessibility mode and fallback to spinner if animations are turned off."*

- Each triangle performs a **vertical hop** — rise then settle — on a continuous loop.
- The four hops are **staggered** (left-to-right wave) so the row reads as a travelling bounce, not a synchronized jump.
- **Smooth easing**, seamless loop (no visible restart seam).

| Property | Value | Token |
|---|---|---|
| Hop distance | `-6px` peak rise | *(component-locked geometry)* |
| Per-triangle cycle | one full hop + settle | `--vs-duration-loop-bounce` (defined in `tokens/motion-tokens.md`) — 1100ms |
| Stagger between triangles | cycle ÷ 4 | derived: `calc(var(--vs-duration-loop-bounce) / 8)` per step |
| Easing | smooth ease-in-out hop | `--vs-ease-standard` for the keyframe interpolation |
| Support-line color | — | `--vs-color-on-surface-2` |
| Support-line type | 14 / 400 | `--t-minor` (size · lh · ls · w) |
| Wrapper gap | 8 | `--vs-space-sm` |
| Pill padding | 8 / 12 | `--vs-space-sm` / `--vs-space-md` |
| Pill radius / elevation | stadium / raised chip | `--vs-radius-full` · `--vs-elev-1` |

Keyframe `%` steps and the `translateY` transform are component-locked geometry (commented as such in the CSS); the loop duration and stagger are token-bound.

### Production asset — Lottie (source of truth for the motion)

Vince authored the loader in Lottie; both theme files ship in the DS:

- `assets/lottie/loading-maps-light.json` — the supplied file (`loading-maps`, Lottie 5.12.2, **800×350**, **30fps**, ip 18 → op 230 ≈ **7s loop**). 5 shape layers: 4 bouncing triangles + a stadium pill (rounded-rect 607×200, r325).
- `assets/lottie/loading-maps-dark.json` — generated by a **single-fill swap**: the pill `#FFFFFF` → `#242947` (surface-bright dark). Triangles are brand colors and are **identical in both files** (they don't re-theme).

**Color → token map (the JSON hexes are the token values, kept in sync):**

| Element | Light | Dark | Token it mirrors |
|---|---|---|---|
| Pill | `#FFFFFF` | `#242947` | `--vs-color-surface-bright` |
| Triangle 1 | `#CE3197` | `#CE3197` | `--vs-color-secondary` (magenta) |
| Triangle 2 | `#277CF4` | `#277CF4` | `--vs-cobalt-400` |
| Triangle 3 | `#13BDC3` | `#13BDC3` | `--vs-color-accent` (teal) |
| Triangle 4 | `#5D50CB` | `#5D50CB` | `--vs-color-trust` (indigo) |

> **Light pill = white** (Vince, July 1 2026 — follows the authored light Lottie; the static screen mocks bake a dark pill in both themes, but the Lottie is authoritative for light). Dark pill = surface-bright navy.

## 4. Variants & modifiers

| Variant | Class / asset | What changes | When to choose it |
|---|---|---|---|
| Bare (default demo) | `vs-triloader` | triangles composite directly on the surface | loader sits on an existing surface with room to breathe |
| Pill | `vs-triloader--pill` | stadium chip: surface-bright fill, `--vs-radius-full`, `--vs-elev-1` | loader floats over content (e.g. pull-to-refresh) — matches the source loader. See **Open question Q2**. |
| Production (RN) | `assets/lottie/loading-maps-light.json` / `loading-maps-dark.json` | authored Lottie motion | the shipping app — see hybrid rule below |

**Implementation — hybrid (Vince, July 1 2026):**

- **Production RN app:** embed the Lottie (`lottie-react-native`) for native performance and the exact authored motion. Pick `loading-maps-light.json` / `loading-maps-dark.json` by the active theme.
- **Contact sheet + any web/HTML surface:** use the CSS `.vs-triloader` below — it re-themes via `[data-theme]` and carries no runtime dependency, so it stays consistent with the rest of the sheet. The CSS is a faithful re-creation; the Lottie is the motion source of truth.
- Keep the JSON pill/triangle hexes in step with the tokens above if the palette ever changes.

## 5. States

Binary like the Spinner: **animating** (visible, looping) or **absent** (removed when loading resolves). No hover/press/disabled states. Under `prefers-reduced-motion` the bounce is removed and the loader falls back to the static spinner (§10). Only the support text re-themes via `[data-theme]`; the triangles never do.

## 6. Rules — do / don't

- **Use when:** anticipated wait ≥ 2s · in-app-wide transitions (logging in, checking availability, finalizing purchase) · high-visibility moments reinforcing brand tone · empty states / screens with more visual freedom.
- **Do not use when:** tight UI spaces (cards, forms, modals) — use the Spinner (Part A above) · technical/backend spinners where branding may confuse purpose.
- **Brandmark palette is fixed brand expression** — never re-theme the triangles, never reorder or recolor them.
- **Assets as-is:** the Lottie JSONs ship as authored; the dark file differs from light by the single pill-fill swap only. Never hand-edit the motion; palette changes go through the token map in §3.
- Support text is **optional** — don't over-explain or stack too much UI.
- Platform boundary: this spec is app-only; web has no branded loader equivalent (web loading = `web/messaging.md` Part B (web package)).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Support line | `.vs-triloader__label` — "Hang tight…" / "We're checking availability…" | authored per context; localization-ready | one brief line | optional — omit the element entirely |
| SR label | `aria-label` on the wrapper — "Loading" or contextual ("Checking availability", "Refreshing your tickets") | authored per context | — | never empty |

The triangles, their colors/order, the pill, and all geometry are **never** data-driven. No performer imagery renders in this component.

## 8. Copy & voice

**Text copy guidelines (source behavior notes):** Default support line "Hang tight…" or "We're checking availability…" · friendly, brief, optimistic tone · localization-ready · support text is **optional** — don't over-explain or stack too much UI. Sentence case with ellipsis, as shipped. Generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know) — warm and reassuring, never apologetic or alarmist.

## 9. Reference markup & CSS

```html
<!-- Brand loader with optional support line + reduced-motion fallback -->
<div class="vs-triloader" role="status" aria-label="Loading">
  <span class="vs-triloader__row" aria-hidden="true">
    <span class="vs-triloader__tri vs-triloader__tri--1"></span>
    <span class="vs-triloader__tri vs-triloader__tri--2"></span>
    <span class="vs-triloader__tri vs-triloader__tri--3"></span>
    <span class="vs-triloader__tri vs-triloader__tri--4"></span>
  </span>
  <span class="vs-triloader__label">Hang tight…</span>
  <!-- shown only under prefers-reduced-motion (hidden by default) -->
  <span class="vs-triloader__fallback" aria-hidden="true">
    <span class="vs-spinner vs-spinner--sm"><svg viewBox="0 0 24 24"><circle class="vs-spinner__track" cx="12" cy="12" r="10"></circle><circle class="vs-spinner__arc" cx="12" cy="12" r="10" pathLength="100"></circle></svg></span>
  </span>
</div>

<!-- Contained pill variant -->
<div class="vs-triloader vs-triloader--pill" role="status" aria-label="Checking availability">
  <span class="vs-triloader__row" aria-hidden="true">
    <span class="vs-triloader__tri vs-triloader__tri--1"></span>
    <span class="vs-triloader__tri vs-triloader__tri--2"></span>
    <span class="vs-triloader__tri vs-triloader__tri--3"></span>
    <span class="vs-triloader__tri vs-triloader__tri--4"></span>
  </span>
  <span class="vs-triloader__label">We're checking availability…</span>
  <span class="vs-triloader__fallback" aria-hidden="true">
    <span class="vs-spinner vs-spinner--sm"><svg viewBox="0 0 24 24"><circle class="vs-spinner__track" cx="12" cy="12" r="10"></circle><circle class="vs-spinner__arc" cx="12" cy="12" r="10" pathLength="100"></circle></svg></span>
  </span>
</div>
```

The triangles are decorative (`aria-hidden`); the wrapper carries `role="status"` + `aria-label`. The visible support line doubles as the SR text when present.

### Reference CSS — Triloader (token-bound)

Triloader brand colors are the fixed brandmark palette (do **not** re-theme).

```css
/* ── Triloader (brand triangles) ── */
.vs-triloader { display: inline-flex; flex-direction: column; align-items: center; gap: var(--vs-space-sm); }
.vs-triloader--pill { padding: var(--vs-space-sm) var(--vs-space-md); background: var(--vs-color-surface-bright); border-radius: var(--vs-radius-full); box-shadow: var(--vs-elev-1); }   /* 8/12 → ~36px tall (source) */
.vs-triloader__row { display: inline-flex; align-items: flex-end; gap: 6px; height: 20px; }   /* component-locked geometry (20 = hop headroom) */
/* Equilateral DOWN-triangle (apex down = VS brandmark) — border-top, not border-bottom */
.vs-triloader__tri {
  width: 0; height: 0; border-left: 7px solid transparent; border-right: 7px solid transparent;
  border-top-width: 12px; border-top-style: solid;
  animation: vs-tri-bounce var(--vs-duration-loop-bounce) var(--vs-ease-standard) infinite;
}
/* Fixed brandmark palette — do NOT re-theme */
.vs-triloader__tri--1 { border-top-color: var(--vs-color-secondary); }  /* magenta */
.vs-triloader__tri--2 { border-top-color: var(--vs-cobalt-400); }       /* cobalt  */
.vs-triloader__tri--3 { border-top-color: var(--vs-color-accent); }     /* teal    */
.vs-triloader__tri--4 { border-top-color: var(--vs-color-trust); }      /* indigo  */
/* Staggered wave — delay = cycle/8 per step (component-locked offsets) */
.vs-triloader__tri--1 { animation-delay: calc(var(--vs-duration-loop-bounce) * 0); }
.vs-triloader__tri--2 { animation-delay: calc(var(--vs-duration-loop-bounce) * 0.125); }
.vs-triloader__tri--3 { animation-delay: calc(var(--vs-duration-loop-bounce) * 0.25); }
.vs-triloader__tri--4 { animation-delay: calc(var(--vs-duration-loop-bounce) * 0.375); }

.vs-triloader__label {
  font-size: var(--t-minor-size);
  line-height: var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls);
  font-weight: var(--t-minor-w);
  color: var(--vs-color-on-surface-2);
}

/* Seamless loop: rise then settle, rest of cycle flat (component-locked %) */
@keyframes vs-tri-bounce {
  0%   { transform: translateY(0); }
  20%  { transform: translateY(-6px); }
  40%  { transform: translateY(0); }
  100% { transform: translateY(0); }
}

/* Reduced-motion spinner shown only in the triangle fallback (hidden by default) */
.vs-triloader__fallback { display: none; }

/* Reduced motion — triangles stop hopping; loader falls back to the spinner per source behavior notes */
@media (prefers-reduced-motion: reduce) {
  .vs-triloader__tri { animation: none; transform: none; }
  .vs-triloader__row { opacity: 0.4; }        /* dim the frozen mark */
  .vs-triloader__fallback {
    display: inline-flex;
    align-items: center;
    gap: var(--vs-space-sm);
  }
}
```

> Dark values resolve via `[data-theme]` (pill → surface-bright navy `#242947`); the triangle palette is the intentional theme-independent exception. `vs-tri-bounce` is the shared bounce keyframe.

## 10. Accessibility

- The loading wrapper carries `role="status"` + `aria-label="Loading"` (or a contextual label, e.g. "Checking availability").
- Triangles are `aria-hidden="true"` — they're decoration. The visible support line doubles as the SR text when present.
- For section loading, add `aria-busy="true"` to the container; wrap in `aria-live="polite"`. On completion: remove the loader, set `aria-busy="false"`, announce the result via the live region.
- Support-text contrast: `--vs-color-on-surface-2` evaluated against `--vs-color-surface` `#101435` (dark).
- **Reduced motion (`prefers-reduced-motion: reduce`):** per the source behavior notes ("fallback to spinner if animations are turned off") and the app motion contract (looping indicators → single static frame) — the bounce is removed and the loader **falls back to the static spinner**. The triangle row freezes flat (no hop, dimmed) and a Small spinner is shown alongside the support text via `.vs-triloader__fallback`, satisfying the explicit "fallback to spinner" instruction.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (support line, SR label) and variant selection from §4 (bare vs `--pill`; Lottie vs CSS per the hybrid rule).
> **You may NOT change:** class names, DOM structure, token bindings, triangle colors/order/orientation, geometry, keyframe steps, stagger offsets, the Lottie assets, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Related / deferred

- **Skeleton Loader** — for progressively-loadable content (lists, cards), web defines a Skeleton (`web/messaging.md` → "Skeleton Loader" (web package), shimmer = pulse not gradient in app per motion rules). **Not present in this source set; out of scope for Loading v1.0.** Flag to Vince if/when an app skeleton is needed.
- **Linear progress bar** — determinate progress is a separate component (`components-progress-bar.md`, Feedback tab).
- Loop timing tokens (`--vs-duration-loop-spin` 900ms · `--vs-duration-loop-bounce` 1100ms) are defined in `tokens/motion-tokens.md`.

---

## Open questions for Vince

1. **Spinner arc color.** Source draws the spinner in `#9B83F7` (indigo-325) on both themes; this spec migrates it to Cobalt (`--vs-color-primary`) to match the documented spinner system + the Indigo→Cobalt rebrand (same call made for Switch). Confirm Cobalt, or keep the source indigo as an intentional loader-only accent?
2. **Bouncing-triangles pill.** Source shows the triangles inside a surface-colored pill. Default demo composites them directly on the surface (no pill) with `.vs-triloader--pill` as an opt-in. Confirm whether the pill should be the default container.
3. **Triangle #2 cobalt step.** Source triangle #2 is `#277CF4` (cobalt-400, the brandmark cobalt) — brighter than the `#1C6CDC` primary. Kept as `--vs-cobalt-400` to match the brandmark exactly. Confirm this is the intended brand cobalt for the mark (vs. primary).
