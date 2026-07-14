# Icon Button (App)

**Platform:** APP · **Category:** Actions · icon-only primitive
**Status:** SOLIDIFIED — v1.1 (July 4 2026: icon slot scales with size; rules + use-cases pass, per Vince) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Runtime:** React Native (iOS + Android) · web preview in the contact sheet
**Demo:** `vs-app-contact-sheet.html` → **Buttons & FABs** panel → **Icon Button** section; composed live on **Screens → Shop** (Map button)
**Composes:** one registered icon (`shared/icons.md`, `currentColor`) · **Composed by:** Sheet (`components-sheet.md`) + Dialog (`components-dialog.md`) header close/back · Shop **Map** button (`screen-shop.md`) · App-Bar consolidation is a flagged follow-up (`components-app-bar.md`)

> A circular, icon-only button wrapping a single `currentColor` icon. It is the shared primitive that the Shop **Map button**, Dialog/Sheet header **close (✕)** and **back (chevron)**, and future App-Bar/card-control consolidations compose. Distinct from the labelled **Button** (`components-buttons.md`) — same treatment + state vocabulary, circular and label-free.

> ⚠️ **Correction (July 4 2026).** v1.0 shipped "icon fixed at 20px across all sizes," read off the June source contact sheet and flagged as open question #2. The live app disproved it: **the icon scales with the circle.** The rule is now `icon = circle − 16` (a constant 8px ring). If you learned the fixed-20 rule, unlearn it. *(Full superseded reading → tail section below.)*

---

## 1. Purpose & where used

The app's icon-only action primitive: one treatment × size × color matrix that serves primary standalone feature actions (Shop Map), overlay-header chrome (close ✕ / back ‹), toolbar utility clusters, on-image controls, and dense in-card actions. Component-selection guidance lives in `00-INDEX.md` §1.5; the use-case table in §6 below maps each situation to its exact composition.

## 2. Anatomy

```
        ╭───────────╮
        │     ←     │   circle = --vs-icon-btn-size   48 / 40 / 32
        │  (icon)   │   icon   = circle − 16          32 / 24 / 16   (8px ring, constant)
        ╰───────────╯   radius = --vs-radius-full
   ┌·························┐
   :   invisible hit area   :   ::before inset -6 → ≥44 touch target
   └·························┘
```

The slot sizes any registered icon (`.vs-icon-btn > svg` / `.vs-icon-btn__icon`) — viewBox tier doesn't matter; the artwork scales into the per-size slot.

## 3. Dimensions & tokens

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Circle diameter | `--vs-icon-btn-size` /* component-locked, scoped */ | 48 · 40 (default) · 32 px | set by size class (§4) |
| Icon slot | `--vs-icon-btn-icon` /* component-locked, scoped */ | 32 · 24 (default) · 16 px | **icon = circle − 16** (8px ring, constant) |
| Outline stroke | `--vs-icon-btn-border` /* component-locked, scoped */ | 1.5px | matches `.vs-btn--outline` |
| Pressed state-layer opacity | `--vs-icon-btn-press-opacity` /* component-locked, scoped */ | 0.16 | `currentColor` halo on `:active` |
| Radius | `--vs-radius-full` | 9999px | circular |
| Brand ink / Contained fill | `--vs-color-primary` | `#1C6CDC` (cobalt-450) · `#277CF4` (cobalt-400) | theme-resolved (Approach A) |
| Contained icon ink (brand) | `--vs-color-on-primary` | `#FFFFFF` · `#FFFFFF` | |
| Neutral ink | `--vs-color-on-surface-2` | `#474B5E` · white @ 70% | |
| Neutral contained fill / ink | `--vs-color-surface-container` / `--vs-color-on-surface` | `#EFEFF6` · `#242947` / `#04092C` · `#FFFFFF` | |
| Neutral outline ring | `--vs-color-outline` | `#D3D3DC` · white @ 30% | |
| On-image ink / contained ink | `--vs-white` / `--vs-dark-1` | `#FFFFFF` / `#101435` | **theme-independent** |
| Disabled ink / fill / ring | `--vs-color-disabled-content` / `--vs-color-disabled-container` / `--vs-color-disabled-border` | `#A0A2B3` · white @ 30% / `#EFEFF6` · white @ 10% / `#D3D3DC` · white @ 20% | |
| Press motion | `--vs-duration-fast` + `--vs-ease-standard` | 130ms · `cubic-bezier(0.3, 0, 0, 1)` | press/release; removed under reduced motion |

**Never hardcode** hex, px radii, or opacities. All geometry/opacity that is component-specific is held in scoped `--vs-icon-btn-*` variables (component-lock, like `--vs-checkbox-*`), not new global tokens.

### Reuse first — where every binding lives

| Need | Where it lives |
|---|---|
| Brand / on-color / surface ink | `tokens/color-tokens.md` — `--vs-color-primary`, `--vs-color-on-primary`, `--vs-color-on-surface`, `--vs-color-on-surface-2`, `--vs-color-surface-container`, `--vs-color-outline`. Theme-flip automatically (Approach A). |
| On-image white | `--vs-white` + `--vs-dark-1` (always-dark navy ink on the white fill). Theme-independent. |
| Disabled set | `--vs-color-disabled-container` · `--vs-color-disabled-content` · `--vs-color-disabled-border` |
| Radius | `tokens/shape-tokens.md` — `--vs-radius-full` (circular) |
| Motion | `tokens/motion-tokens.md` — `--vs-duration-fast` + `--vs-ease-standard` (press/release) |
| Icon | `shared/icons.md` — `currentColor` SVG; any viewBox tier renders correctly in the slot |
| State-layer recipe | Mirrors `.vs-checkbox__state-layer` — a `currentColor` halo whose opacity flips on `:active`. App has **no hover** (press/release only). |

## 4. Variants & modifiers

### Treatments

Three treatments — the same hierarchy vocabulary as the labelled Button. Each has Default · Pressed · Disabled; themes resolve via tokens (same markup, different visual).

| Treatment | Fill | Border | Icon ink (brand) | Use |
|---|---|---|---|---|
| **Contained** | `--vs-color-primary` | none | `--vs-color-on-primary` | **Primary standalone action** — the control IS the feature (Shop Map). Use sparingly, like a Contained Button: it competes with the screen's CTA. |
| **Outline** | transparent | inset 1.5px `--vs-color-primary` | `--vs-color-primary` | Secondary standalone action that still needs a visible boundary (e.g. on busy content). |
| **Text** | transparent | none | `--vs-color-primary` | Tertiary / chrome action — header close (✕), back (chevron), inline utilities. The default for chrome. |

Class: `vs-icon-btn--contained` · `vs-icon-btn--outline` · `vs-icon-btn--text`. Default (no treatment modifier) is unstyled chrome — always pair with a treatment.

### Sizes — **the icon scales with the circle**

Snap to the 8px grid. **Icon slot = circle − 16** (a constant 8px ring all around) — verified against the live app (July 2026) and consistent with every measured icon-in-circle control in the system:

| Size | Circle `--vs-icon-btn-size` | Icon `--vs-icon-btn-icon` | Class | System anchors |
|---|---|---|---|---|
| **Large** | 48 | **32** | `--lg` | App Bar icon actions (48 target / 32 glyph — the June 24 App-Bar resolution) |
| **Medium** (default) | 40 | **24** | — | **Shop Map button** (measured 40/24 from the live app) |
| **Small** | 32 | **16** | `--sm` | Favorite toggle scale (32/16 — the canonical favorite size, live app) |

**Choosing a size:**

- **Large 48** — top-level chrome that anchors a bar (App Bar actions) or shares a row with 48+ tall controls when it must match their weight.
- **Medium 40** — the default. Standalone utility actions beside other controls (Map next to the 56 Search pill), header nav clusters, toolbars.
- **Small 32** — dense/compact contexts: inside cards, list-row trailing actions, anywhere a 40 circle would crowd the content. The invisible extender still guarantees a ≥44 touch target.

> **Never restyle the slot per use.** If an icon looks too small in a composed context, the *size class* is wrong — don't override `--vs-icon-btn-icon` locally. (The fixed-20 slot is exactly how the Map button briefly shipped as a 48 circle with an undersized glyph.)

- **Touch target ≥ 44.** A transparent `::before` extender insets `-6px` so the 32 Small reaches a 44 hit area; 40/48 already clear it. (Apple HIG 44 / Material 48.)
- **Outline stroke 1.5** at every size (matches `.vs-btn--outline`).

### Colors

| Color | Class | Ink | Contained fill | Outline ring | Theme behavior |
|---|---|---|---|---|---|
| **Brand** (default) | — | `--vs-color-primary` | `--vs-color-primary` (ink `--vs-color-on-primary`) | `--vs-color-primary` | Flips with `[data-theme]` |
| **Neutral** | `vs-icon-btn--neutral` | `--vs-color-on-surface-2` | `--vs-color-surface-container` (ink `--vs-color-on-surface`) | `--vs-color-outline` | Flips with `[data-theme]` |
| **On-image** | `vs-icon-btn--on-image` | `--vs-white` | `--vs-white` (ink `--vs-dark-1`) | `--vs-white` | **Theme-independent** — always white on photos / scrims / seating maps |

Color modifiers compose with treatment modifiers: `vs-icon-btn vs-icon-btn--neutral vs-icon-btn--outline`.

**Choosing a color:** Brand for interactive emphasis (the action is a feature); Neutral for quiet utilities that shouldn't compete (sort, overflow); On-image whenever the button sits on a photo, scrim, or the seating map — never theme-resolve on imagery.

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| **Default** | — | Treatment + color resolves as above (§4). |
| **Pressed** | `:active` (web preview) · `onPressIn`/`onPressOut` (RN) | The `currentColor` **state layer** (`::after`) fades to `--vs-icon-btn-press-opacity` (0.16) + a `scale(0.96)` press (≤4% ceiling, matching `.vs-btn`). No separate `:active` fill swap — the layer is the universal press feedback, so the primitive never depends on tokens absent from the app `:root` (e.g. `--vs-color-primary-dark`). |
| **Disabled** | `[disabled]` / `[aria-disabled="true"]` | `pointer-events:none`; ink → `--vs-color-disabled-content`; Contained fill → `--vs-color-disabled-container`; Outline ring → `--vs-color-disabled-border`. Conveyed by ink + fill, not opacity alone (WCAG). |

**No hover.** Mobile press/release only. On RN wire `onPressIn`/`onPressOut`; the web preview uses `:active` for parity. State theme behavior resolves via `[data-theme]` (Approach A) — never side-by-side markup.

## 6. Rules — do / don't

### Use-cases — when an Icon Button, and which one

| Situation | Compose | Why |
|---|---|---|
| Shop **Map** launcher beside Search | `vs-icon-btn --contained` (Medium 40/24) + a Cobalt caption below (screen-owned label) | Primary standalone feature action; the caption carries the name so the button stays icon-only |
| Sheet / Dialog header **close ✕ / back ‹** | `vs-icon-btn --text` (Medium) | Pinned minimal interface — chrome, not emphasis. Consumers must use these classes; never reinvent a local close |
| Toolbar / header utility cluster | `--text` or `--neutral --text` (Medium) | Quiet, repeated controls |
| Action over a photo / map / scrim | add `--on-image` | Theme-independent white |
| Dense card / list-row trailing control | `--sm` (32/16) | Fits content rhythm; extender keeps the 44 hit area |

### When NOT an Icon Button

- The action has a visible label inside the control → labelled **Button** (`components-buttons.md`).
- Favorite/heart toggles → the **favorite control** (`.vs-pcard__fav`, 32/16 + `--scrim`) — it carries toggle semantics (`aria-pressed`, magenta On) this primitive doesn't.
- App Bar actions → currently `.vs-app-bar__icon-btn` (48/32); consolidation onto `vs-icon-btn --lg --text` is a flagged follow-up. Note the Large 48/32 geometry already agrees.
- Selection from a set (icon-only toggles) → Chips (icon-only toggle chip is Neutral, per the Filter-Row rule).

### Pinned shared interface (consumers)

Sheet & Dialog headers compose **only** `vs-icon-btn vs-icon-btn--text` for back (chevron) and close (✕). The Shop **Map button** composes `vs-icon-btn vs-icon-btn--contained` (Medium 40/24) with `iconMap` + a Cobalt caption below (Vince, July 4 2026 — replaced a bespoke screen-local button). That minimal contract is stable regardless of how many treatments/sizes the primitive ships. Consumers must use these classes — do **not** reinvent a local close button (or map button).

### Platform boundary

This spec is app-only; the web icon-only button variant lives in the web `components-buttons.md` `(web package)`.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Icon glyph | exactly one registered icon | `shared/icons.md` — complete, unmodified inlined SVG, `currentColor`; any viewBox tier scales into the per-size slot | never cropped or restyled — artwork scales into the slot; never override `--vs-icon-btn-icon` locally (§4) | no glyph-less state — an Icon Button without an icon is invalid; if the action needs visible text, use the labelled Button (`components-buttons.md`) |
| `aria-label` | the action name | consumer-supplied, **required** (§10) | keep to a short action phrase | never empty |

Everything else is static. A visible caption (e.g. the Shop Map "Map" label) lives **outside** the button, owned by the composing screen — it is not a slot of this component.

## 8. Copy & voice

No visible text slots. The required `aria-label` is a short, plain action phrase in sentence case, as shipped in the demo ("Back", "Close", "Open map") — functional wayfinding copy, not promotional voice. When a composing screen pairs the button with a visible caption (Shop Map), that caption's copy is owned by the screen spec; generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know) there, not here.

## 9. Reference markup & CSS

```html
<!-- Brand · Contained · Medium (default 40/24) — the Shop Map button; caption is screen-owned -->
<button class="vs-icon-btn vs-icon-btn--contained" aria-label="Open map">
  <svg viewBox="0 0 32 32" aria-hidden="true"><!-- complete iconMap paths --></svg>
</button>

<!-- Pinned minimal interface — Sheet / Dialog header close (✕) and back (‹): Text · Medium -->
<button class="vs-icon-btn vs-icon-btn--text" aria-label="Close">
  <svg viewBox="0 0 20 20" aria-hidden="true"><!-- complete registered close-icon paths --></svg>
</button>
<button class="vs-icon-btn vs-icon-btn--text" aria-label="Back">
  <svg viewBox="0 0 20 20" aria-hidden="true"><!-- complete registered back-chevron paths --></svg>
</button>

<!-- Sizes — icon slot follows automatically (circle − 16) -->
<button class="vs-icon-btn vs-icon-btn--lg vs-icon-btn--text" aria-label="Back">
  <svg viewBox="0 0 20 20" aria-hidden="true"><!-- complete registered icon paths --></svg>
</button>  <!-- Large 48/32 -->
<button class="vs-icon-btn vs-icon-btn--sm vs-icon-btn--text" aria-label="Back">
  <svg viewBox="0 0 20 20" aria-hidden="true"><!-- complete registered icon paths --></svg>
</button>  <!-- Small 32/16 -->

<!-- Colors compose with treatments -->
<button class="vs-icon-btn vs-icon-btn--neutral vs-icon-btn--outline" aria-label="Sort">
  <svg viewBox="0 0 20 20" aria-hidden="true"><!-- complete registered icon paths --></svg>
</button>
<button class="vs-icon-btn vs-icon-btn--on-image vs-icon-btn--contained" aria-label="Close">
  <svg viewBox="0 0 20 20" aria-hidden="true"><!-- complete registered icon paths --></svg>
</button>

<!-- Disabled -->
<button class="vs-icon-btn vs-icon-btn--contained" disabled aria-label="Open map">
  <svg viewBox="0 0 32 32" aria-hidden="true"><!-- complete registered icon paths --></svg>
</button>
```

Component-locked geometry/opacity live in scoped `--vs-icon-btn-*` vars (not new global tokens). Sizes: default `.vs-icon-btn` = Medium 40/24; `--lg` = 48/32; `--sm` = 32/16.

```css
.vs-icon-btn {
  /* component-locked geometry + pressed opacity (scoped, NOT new global tokens) */
  --vs-icon-btn-size: 40px;            /* default = Medium */
  --vs-icon-btn-icon: 24px;            /* icon slot SCALES with size: circle − 16 (8px ring) */
  --vs-icon-btn-border: 1.5px;         /* outline stroke — matches .vs-btn--outline */
  --vs-icon-btn-press-opacity: 0.16;   /* state-layer pressed opacity (App has no hover) */

  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex: 0 0 auto;
  width: var(--vs-icon-btn-size);
  height: var(--vs-icon-btn-size);
  padding: 0;
  border: 0;
  border-radius: var(--vs-radius-full);
  background: transparent;
  color: var(--vs-color-primary);      /* brand default — icon inherits via currentColor */
  cursor: pointer;
  transition:
    transform        var(--vs-duration-fast) var(--vs-ease-standard),
    background-color var(--vs-duration-fast) var(--vs-ease-standard);
}
/* Touch-target extender — invisible, reaches ≥44 even on the 32 Small: (44-32)/2 = 6 */
.vs-icon-btn::before { content: ""; position: absolute; inset: -6px; }
/* State layer — currentColor halo, opacity flips on press (mobile press/release, no hover) */
.vs-icon-btn::after {
  content: ""; position: absolute; inset: 0; border-radius: inherit;
  background: currentColor; opacity: 0; pointer-events: none;
  transition: opacity var(--vs-duration-fast) var(--vs-ease-standard);
}
.vs-icon-btn:active::after { opacity: var(--vs-icon-btn-press-opacity); }
.vs-icon-btn:active        { transform: scale(0.96); }   /* ≤4% press-scale ceiling */

/* Icon slot — scales with the circle (never a fixed px across sizes) */
.vs-icon-btn__icon,
.vs-icon-btn > svg { width: var(--vs-icon-btn-icon); height: var(--vs-icon-btn-icon); display: block; flex: 0 0 auto; pointer-events: none; }

/* Sizes — circle − 16 = icon (8px ring, constant) */
.vs-icon-btn--lg { --vs-icon-btn-size: 48px; --vs-icon-btn-icon: 32px; }   /* Large — App-Bar convention */
.vs-icon-btn--sm { --vs-icon-btn-size: 32px; --vs-icon-btn-icon: 16px; }   /* Small — favorite-toggle scale */

/* Treatments */
.vs-icon-btn--contained { background: var(--vs-color-primary); color: var(--vs-color-on-primary); }
.vs-icon-btn--outline   { background: transparent; color: var(--vs-color-primary); box-shadow: inset 0 0 0 var(--vs-icon-btn-border) var(--vs-color-primary); }
.vs-icon-btn--text      { background: transparent; color: var(--vs-color-primary); }

/* Color: Neutral (grey) */
.vs-icon-btn--neutral { color: var(--vs-color-on-surface-2); }
.vs-icon-btn--neutral.vs-icon-btn--contained { background: var(--vs-color-surface-container); color: var(--vs-color-on-surface); }
.vs-icon-btn--neutral.vs-icon-btn--outline   { box-shadow: inset 0 0 0 var(--vs-icon-btn-border) var(--vs-color-outline); }

/* Color: On-image (white, theme-independent — photos / maps / scrims) */
.vs-icon-btn--on-image { color: var(--vs-white); }
.vs-icon-btn--on-image.vs-icon-btn--contained { background: var(--vs-white); color: var(--vs-dark-1); }
.vs-icon-btn--on-image.vs-icon-btn--outline   { box-shadow: inset 0 0 0 var(--vs-icon-btn-border) var(--vs-white); }

/* Disabled (all treatments / colors) — conveyed by ink + fill, not opacity */
.vs-icon-btn[disabled], .vs-icon-btn[aria-disabled="true"] { pointer-events: none; background: transparent; color: var(--vs-color-disabled-content); box-shadow: none; }
.vs-icon-btn--contained[disabled], .vs-icon-btn--contained[aria-disabled="true"] { background: var(--vs-color-disabled-container); color: var(--vs-color-disabled-content); }
.vs-icon-btn--outline[disabled], .vs-icon-btn--outline[aria-disabled="true"] { box-shadow: inset 0 0 0 var(--vs-icon-btn-border) var(--vs-color-disabled-border); }

@media (prefers-reduced-motion: reduce) { .vs-icon-btn { transition: none; } .vs-icon-btn:active { transform: none; } }
/* Dark theme: brand + neutral re-resolve via Approach A; on-image stays white by design. */
```

> Dark values resolve automatically through `[data-theme]` (Approach A) — no theme-specific color here.

## 10. Accessibility

- **Tap target ≥ 44** via the transparent `::before` extender (Small 32 → 44).
- **`aria-label` required** — icon-only buttons have no visible text. Decorative inner SVG is `aria-hidden="true"`. A visible caption (Map) lives *outside* the button, owned by the composing screen.
- **Disabled** conveyed by ink + fill, not opacity alone.
- **Reduce Motion:** press transition + scale removed under `prefers-reduced-motion: reduce`.
- Dark contrast is evaluated on the raised surface `--vs-color-surface` `#101435`.

## 11. Anti-drift contract

> **You may change:** the icon glyph and `aria-label` (§7 slots), and treatment / size / color selection from §4.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions (including the `icon = circle − 16` rule and the scoped `--vs-icon-btn-*` values), or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Migration delta — current app → this spec

| What | Before (source) | After | Reason |
|---|---|---|---|
| Arrow / icon ink (brand) | Indigo `#5D50CB` (`#9B83F7` outline) | Cobalt `--vs-color-primary` | Cobalt rebrand (April 2026) — **flagged** |
| **Icon slot** | fixed 20px at every size (v1.0, from the June source sheet) | **scales: circle − 16** (48/32 · 40/24 · 32/16) | Live-app measurement (July 2026) + Vince, July 4 2026. The fixed-20 rule made Large/Medium glyphs read undersized. |
| App Bar `__icon-btn`, Dialog/Sheet local closes | bespoke per-component | adopt `vs-icon-btn` | one primitive (consolidation — App Bar = follow-up; its 48/32 already matches `--lg`) |

> **Rebrand flag:** source arrow ink is Indigo `#5D50CB` / `#9B83F7`; rendered **Cobalt** (`--vs-color-primary`) per the documented April 2026 primary rebrand. Surface to Vince if Icon Buttons should retain Indigo anywhere.

## Open questions

1. **Neutral color family** — the source ships a full Neutral (grey) base alongside Brand; the contract pinned only Brand + On-image. Shipped Neutral as `vs-icon-btn--neutral` for source fidelity. Keep, or scope to Brand + On-image only?
2. ~~Icon size constant at 20~~ — **RESOLVED (wrong-way) July 4 2026**: the live app scales the icon with the circle. Rule is now `icon = circle − 16`; the June source-sheet reading is superseded.
3. **App Bar / card favorite consolidation** — flagged as a follow-up migration to `vs-icon-btn`; not done in this build. (`--lg` 48/32 now matches the App-Bar geometry exactly, so the migration is mechanical.)
4. **Pressed opacity** locked at 0.16 (between the checkbox's 20% active and the lighter neutral). Confirm or align to a future global `--vs-state-pressed` token if one is minted.

## Superseded values (footnote — never build from this section)

- **Icon slot fixed at 20px across all sizes** — the v1.0 reading (June 18 2026), taken from the June source contact sheet and flagged as open question #2. **Superseded July 4 2026:** live-app measurement showed the icon **scales with the circle** — `icon = circle − 16` (Lg 48/32 · Md 40/24 · Sm 32/16). The fixed-20 rule shipped the Shop Map glyph undersized (a 48 circle with an undersized glyph). Never build from fixed-20.

## Changelog

- **v1.1 — July 4 2026.** Icon slot now scales with the circle (`icon = circle − 16`: 48/32 · 40/24 · 32/16) — corrected against the live app after the fixed-20 rule shipped the Shop Map glyph undersized; Map re-sized Large→Medium (40/24). Added size/treatment/color **selection guidance + use-case tables** (rules-parity with `components-buttons.md`, per Vince). Map button documented as a pinned consumer (Contained · Medium).
- **v1.0 — June 18 2026.** Built from the source icon-button contact sheet (contract-first parallel batch).
