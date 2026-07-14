# Search Bar (App)

**Platform:** APP · **Category:** Components / Navigation (App) · React Native (iOS + Android)
**Status:** SOLIDIFIED — v1.0 (June 2026; corrections June 24 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Navigation → Search Bar
**Composes:** registry icons only (`shared/icons.md` — `iconSearch` leading magnifier · `iconCloseCircle` clear ✕); no other components — tokens throughout, **no new tokens minted**
**Composed by:** Shop screen (`screen-shop.md` — search row, fluid width) · the App Bar's search affordance contexts

> The product's primary discovery control: a pill-shaped, 56px, single search entry field. It is NOT the Filter Row / Chips (`components-filter-row.md`, `components-tags-chips.md`) — those narrow an already-shown list; the Search Bar finds a specific thing by name. It is also NOT the web Search Bar (`web/components-navigation.md` `(web package)`) — the app field deliberately diverges (pill · 56 · 1px border · inverted fill logic; see §6).

---

## 1. Purpose & where used

The single search entry point for events, performers, teams, and venues. On mobile it appears as a prominent full-width field on the home/browse screen and inside the App Bar's search affordance. **One per screen.** Use it whenever the user's primary intent is to find a specific thing by name; use **Filter Row / Chips** when they're narrowing an already-shown list, not searching by name. (Component-selection guidance: `00-INDEX.md` §1.5.)

## 2. Anatomy

```
╭──────────────────────────────────────────────────╮
│  🔍   Find artist, team, or venue            ⊗   │   .vs-search        pill container — 56px tall, radius = h/2
╰──────────────────────────────────────────────────╯                      (--vs-radius-full), 1px border, 0 16px padding
   ↑         ↑                                 ↑
   │         │                                 └── .vs-search__clear     iconCloseCircle 20×20, Cobalt; shown only when
   │         │                                                            the field has a value
   │         └──────────────────────────────────── .vs-search__input     value/placeholder --t-body (16), Cobalt caret
   └────────────────────────────────────────────── .vs-search__icon      iconSearch 20×20; gap to field --vs-space-sm (8)
```

Width is fluid — the parent layout owns the field's width and outer spacing (e.g. the Shop search row sets `flex: 1 1 auto`).

## 3. Dimensions & tokens

### Geometry & type

| Property | Token | Resolves | Note |
|---|---|---|---|
| Height | `56px` /* component-locked */ | — | source rect 55 + 1px stroke |
| Radius | `--vs-radius-full` | pill (rx = height/2) | fully rounded |
| Horizontal padding | `--vs-space-lg` | 16 | |
| Icon → field gap | `--vs-space-sm` | 8 | |
| Leading icon | 20px | — | Body-tier `iconSearch` |
| Clear icon | 20px | — | Body-tier `iconCloseCircle` |
| Value / placeholder | `--t-body` (`--t-family` / `--t-body-size` / `--t-body-lh` / `--t-body-ls`) | 16 | |
| Border | 1px /* component-locked */ | — | **all states — never 2px** (see §5) |
| Motion | `--vs-duration-fast` + `--vs-ease-standard` | — | fill + border-color transition only |
| Hit target | full 56px height; clear ≥ 44px tap via padding | — | |

### Color (single definition — theme-resolves via `[data-theme]`)

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Fill — empty + idle | `--vs-color-surface` | `#FFFFFF` · `#101435` | flat, flush with the screen |
| Fill — filled / focused | `--vs-color-surface-container` (light); `--vs-color-surface-dim` (dark override) | `#EFEFF6` · `#04092C` | filled well — see callout below |
| Border — resting | `--vs-color-outline` | `#D3D3DC` · `rgba(255,255,255,0.30)` | |
| Border — focused | `--vs-color-outline-focus` | `#1C6CDC` · Cobalt 300 (`#75AAF6`) | |
| Leading icon — resting | `--vs-color-on-surface` | `#04092C` · `#FFFFFF` | |
| Leading icon — focused / caret | `--vs-color-primary` | `#1C6CDC` · Cobalt 400 (`#277CF4`) | |
| Value text | `--vs-color-on-surface` | `#04092C` · `#FFFFFF` | |
| Placeholder | `--vs-color-on-surface-3` | `#717488` · `rgba(255,255,255,0.50)` | |
| Clear ✕ | `--vs-color-primary` (Cobalt) | `#1C6CDC` · Cobalt 400 (`#277CF4`) | |

> **Filled-well tone (source-faithful both themes).** Light = `--vs-color-surface-container` (`#EFEFF6`); dark = `--vs-color-surface-dim` (`#04092C`, the source's *recessed* dark well) applied via a `[data-theme="dark"]` override — the same dark-fill-override mechanism the app text input uses. Empty + idle stays `--vs-color-surface` in both themes (`#FFFFFF` / `#101435`).

### Source geometry → token mapping

Measured from the source SVG frames (SVG for geometry; PNG for visualization):

| Source measurement | Value | Token / resolution |
|---|---|---|
| Container (`<rect w=297 h=55 rx=27.5>` + 1px stroke) | **56px tall**, radius = height/2 | height `56px` (component-locked); `--vs-radius-full` (fully rounded) |
| Border (all states, default stroke-width) | **1px** | resting `--vs-color-outline` (#D3D3DC); focused `--vs-color-outline-focus` (Cobalt) |
| Fill — empty + idle (state 4: `fill=white` / dark `#101435`) | surface | `--vs-color-surface` |
| Fill — has-value or focused (states 1–3: `#EFEFF6` / dark `#04092C`) | filled well | `--vs-color-surface-container` |
| Leading icon — resting (`#04092C`) | on-surface | `--vs-color-on-surface` |
| Leading icon — focused (`#5D50CB`, indigo-400) | → Cobalt | `--vs-color-primary` (Indigo→Cobalt rebrand) |
| Caret (`#5D50CB` 1×20 rect) | → Cobalt | `caret-color: --vs-color-primary` |
| Value text (`#04092C`) | on-surface | `--vs-color-on-surface` |
| Placeholder (`#717488`) | tertiary | `--vs-color-on-surface-3` |
| Clear ✕ (`#312784` light / `#9B83F7` dark — indigo accent) | → Cobalt | `--vs-color-primary` (indigo accent → rebrand; matches the focus accent) |
| Leading inset (container x40.5 → icon artwork x56) | ~16px | `--vs-space-lg` |

The source draws **four frames**: resting-empty, resting-filled, focused-empty, focused-filled. They reduce to the clean two-axis model in §5.

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Base (only production variant) | `vs-search` | — | every use — one per screen |
| Static demo: focused | `vs-search--focused` | forces the focus treatment (well + Cobalt border/icon) | contact sheet / static docs only — shows all four states at once without four live focuses |
| Static demo: filled | `vs-search--filled` | forces the filled well + reveals the clear button | contact sheet / static docs only |

In production, prefer the live `:focus-within` / `:has()` rules (or RN state) over the static modifiers. There are no size, shape, or color variants — the field is deliberately a single treatment.

## 5. States — two axes

**Fill axis** (driven by content + focus):

| Condition | Fill | Border |
|---|---|---|
| Empty + idle | `--vs-color-surface` (flat, flush with the screen) | 1px `--vs-color-outline` |
| Has a value (not focused) | `--vs-color-surface-container` (filled well) | 1px `--vs-color-outline` |
| Focused (empty or filled) | `--vs-color-surface-container` | 1px `--vs-color-outline-focus` (Cobalt) |

**Per-element by state:**

| Element | Resting | Focused |
|---|---|---|
| Leading icon (`iconSearch`) | `--vs-color-on-surface` | `--vs-color-primary` (Cobalt) |
| Caret | — | `--vs-color-primary` |
| Value text | `--vs-color-on-surface` | `--vs-color-on-surface` |
| Placeholder | `--vs-color-on-surface-3` | `--vs-color-on-surface-3` |
| Clear ✕ (`iconCloseCircle`) | shown when value present, `--vs-color-primary` (Cobalt) | same |

> **One 1px border in every state — no width bump.** The source signals focus by **color** (outline → Cobalt) plus the fill change, the Cobalt leading icon, and the Cobalt caret — four simultaneous cues — so the border width stays 1px and the field never shifts on focus. (Web Search uses a 2px focus border; app stays 1px per its source. The multi-cue focus remains a clear, accessible indicator.)

> **Disabled** (not in source): follows the input convention — `--vs-color-disabled-container` fill, `--vs-color-disabled-content` text/icon, `--vs-color-disabled-border`.

State theme behavior resolves via `[data-theme]` (Approach A) — never side-by-side markup. App has press/release, no hover — no hover state is defined.

## 6. Rules — do / don't

- **One per screen** — the single search entry point for events, performers, teams, and venues.
- **1px border in every state; focus is color + fill + icon + caret — never a width bump** (no layout shift on focus).
- **Fill logic is flat-when-empty → well-when-engaged.** Empty + idle = flat `surface`; a value OR focus fills the well. Do not invert this to web's lighten-on-focus model (see divergence table below).
- **Never teal in search** — the focus/engagement accent is Cobalt (`--vs-color-primary` / `--vs-color-outline-focus`), per the Indigo→Cobalt rebrand.
- Icons are the registry assets `iconSearch` + `iconCloseCircle` (`shared/icons.md`) — inline complete, unmodified; never hand-author, and never substitute `iconErrorCircle` for the clear (clear ≠ error).
- The clear button appears **only when a value is present**, renders Cobalt, and is the only clear affordance — the native `type="search"` cancel control is suppressed.
- The field owns its inner padding; the **parent layout owns width and outer spacing** (fluid full-width of its container).
- **When NOT to use:** narrowing an already-shown list → Filter Row / Chips (`components-filter-row.md`, `components-tags-chips.md`); free-form text entry → Inputs (`components-inputs.md`).
- Platform boundary: this spec is app-only; the web equivalent is the Search Bar in `web/components-navigation.md` `(web package)`.

### Deliberate divergences from web Search — FLAGGED, do not harmonize

Web is source of truth for **tokens**; both draw from the same semantic set. Treatment differs where each platform's source does — all flagged:

| Aspect | Web Search | App Search | Why |
|---|---|---|---|
| Shape | `--vs-radius-sm` (8px) | **`--vs-radius-full`** | App source draws a pill (rx = height/2) |
| Height | 40 (nav) / 48 (hero) | **56px** | App source; larger mobile touch target |
| Fill on focus | rest = container → focus **lightens** to surface | rest empty = surface → engaged **fills** to container | Opposite logic; each matches its own source — see Open Q 1 |
| Focus border | 2px Cobalt | **1px** Cobalt (+ multi-cue) | App source uses 1px in every state |
| Leading icon (rest) | `--vs-color-on-surface-3` (muted) | **`--vs-color-on-surface`** | App source draws the resting icon at full ink |
| Placeholder | `--vs-color-on-surface-4` | **`--vs-color-on-surface-3`** | App source placeholder is the darker tertiary |
| Clear icon | plain ✕, on-surface-3 | **`iconCloseCircle`** (ring + ✕), **Cobalt** | App source draws a ringed clear in the indigo accent → Cobalt (rebrand) |

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Placeholder | Prompt naming the searchable entity types | Product copy — shipped: "Find artist, team, or venue" | Single line; native input clipping | Always present; shown whenever the value is empty |
| Value | The user's typed query | User input | Native single-line horizontal scroll inside the input (`min-width: 0`) | Empty → placeholder shows, fill stays flat, clear button hidden |
| `aria-label` (input) | Search scope | Shipped: "Search events" | — | Required — never omit |
| Clear button | — (icon-only) | Visibility driven by value presence (`:has(:not(:placeholder-shown))` / `--filled` / RN state) | — | Hidden when empty |

Everything else NEVER varies: icons, height, radius, border weight, padding. No imagery — performer-image rules don't apply here (results lists are separate components).

## 8. Copy & voice

- **Placeholder:** sentence case; names the concrete things a fan can search (artist, team, venue) — In-the-Know and helpful, never commanding. Shipped copy: "Find artist, team, or venue". Follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know).
- **ARIA labels:** sentence case, action-first — "Search events" (input), "Clear search" (clear button).
- No other text slots — the value is user-generated.

## 9. Reference markup & CSS

Icons below are referenced by registry id (`shared/icons.md`); inline the complete asset or use a sprite — never a partial path.

```html
<!-- Production / interactive — empty + idle. Typing fills the well + reveals the clear;
     focusing turns the border, leading icon, and caret Cobalt. -->
<div class="vs-search">
  <span class="vs-search__icon" aria-hidden="true">
    <svg viewBox="0 0 20 20" fill="none"><use href="#iconSearch"/></svg>
  </span>
  <input class="vs-search__input" type="search" placeholder="Find artist, team, or venue" aria-label="Search events">
  <button class="vs-search__clear" type="button" aria-label="Clear search">
    <svg viewBox="0 0 20 20" fill="none"><use href="#iconCloseCircle"/></svg>
  </button>
</div>

<!-- Static demo states (docs/contact sheet only — production uses :focus-within / :has() / RN state) -->
<div class="vs-search vs-search--focused"> … </div>                    <!-- focused · empty -->
<div class="vs-search vs-search--filled"> … </div>                    <!-- resting · with a value (set value="…") -->
<div class="vs-search vs-search--focused vs-search--filled"> … </div> <!-- focused · with a value -->
```

Native `type="search"` is used for platform semantics; the browser's built-in clear control is suppressed (`::-webkit-search-cancel-button`) so the styled `iconCloseCircle` is the only clear affordance.

```css
.vs-search {
  display: flex;
  align-items: center;
  gap: var(--vs-space-sm);                 /* 8 — icon → field */
  height: 56px;                            /* component-locked — source 55 + 1px stroke */
  padding: 0 var(--vs-space-lg);           /* 16 horizontal */
  background: var(--vs-color-surface);     /* empty + idle = flat */
  border: 1px solid var(--vs-color-outline);
  border-radius: var(--vs-radius-full);    /* fully rounded pill */
  transition: background var(--vs-duration-fast) var(--vs-ease-standard),
              border-color var(--vs-duration-fast) var(--vs-ease-standard);
}
.vs-search__icon {
  flex: none;
  width: 20px; height: 20px;
  display: inline-flex;
  color: var(--vs-color-on-surface);       /* resting leading icon ink (source #04092C) */
}
.vs-search__icon svg { width: 100%; height: 100%; }
.vs-search__input {
  flex: 1 1 auto;
  min-width: 0;
  appearance: none; border: 0; background: transparent; outline: none;
  font-family: var(--t-family);
  font-size: var(--t-body-size);           /* 16 */
  line-height: var(--t-body-lh);
  letter-spacing: var(--t-body-ls);
  color: var(--vs-color-on-surface);       /* value ink */
  caret-color: var(--vs-color-primary);    /* Cobalt caret (source #5D50CB → rebrand) */
}
.vs-search__input::placeholder { color: var(--vs-color-on-surface-3); opacity: 1; }
/* suppress the native type=search clear so only the custom clear button shows */
.vs-search__input::-webkit-search-cancel-button { -webkit-appearance: none; appearance: none; }
.vs-search__clear {
  flex: none;
  display: none;                           /* shown only when the field has a value */
  width: 20px; height: 20px;
  padding: 0; border: 0; background: transparent;
  color: var(--vs-color-primary);          /* Cobalt — source #312784/#9B83F7 (indigo accent) → rebrand */
  cursor: pointer;
}
.vs-search__clear svg { width: 100%; height: 100%; }
/* Has a value → filled well + reveal clear (real input via :has, or static --filled) */
.vs-search--filled,
.vs-search:has(.vs-search__input:not(:placeholder-shown)) {
  background: var(--vs-color-surface-container);
}
.vs-search--filled .vs-search__clear,
.vs-search:has(.vs-search__input:not(:placeholder-shown)) .vs-search__clear {
  display: inline-flex;
}
/* Focused → filled well + Cobalt border + Cobalt leading icon (real :focus-within or static --focused) */
.vs-search--focused,
.vs-search:focus-within {
  background: var(--vs-color-surface-container);
  border-color: var(--vs-color-outline-focus);
}
.vs-search--focused .vs-search__icon,
.vs-search:focus-within .vs-search__icon {
  color: var(--vs-color-primary);
}
/* Dark: the filled/focused well is the source's RECESSED #04092C (surface-dim),
   not the raised surface-container — empty+idle stays #101435 (surface). */
[data-theme="dark"] .vs-search--filled,
[data-theme="dark"] .vs-search:has(.vs-search__input:not(:placeholder-shown)),
[data-theme="dark"] .vs-search--focused,
[data-theme="dark"] .vs-search:focus-within {
  background: var(--vs-color-surface-dim);   /* #04092C in dark — source-faithful */
}
.vs-search__clear:focus-visible {
  outline: 2px solid var(--vs-color-outline-focus);
  outline-offset: 2px;
  border-radius: var(--vs-radius-full);
}
```

> This CSS mirrors the shipped contact-sheet block verbatim (single instance + global `[data-theme]` toggle drives light/dark — semantic tokens resolve; never side-by-side markup).

## 10. Accessibility

- `<input type="search">` with an `aria-label` (or a visible label) describing the search scope.
- For a suggestion list, upgrade to `role="combobox"` + `aria-autocomplete="list"` + `aria-expanded`, with the list as `role="listbox"` and items `role="option"` (mirrors the web Search Bar's suggestion pattern).
- Clear button is a real `<button>` with `aria-label="Clear search"`; visible only when a value is present; keyboard focus gets a 2px Cobalt `:focus-visible` ring (`--vs-color-outline-focus`, offset 2).
- Focus is conveyed by four simultaneous cues (Cobalt border + filled well + Cobalt icon + Cobalt caret), well above a single-cue threshold.
- Clear-button tap target padded to ≥ 44px even though the glyph is 20px.
- Dark contrast is evaluated on `--vs-color-surface` (`#101435`).
- Motion is limited to background/border-color fades (`--vs-duration-fast`) — no movement, safe under reduced-motion.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (placeholder copy, aria-labels, the typed value), and demo-modifier selection from §4 in static docs.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions (56px / 1px border / pill), the fill-direction logic, icon assets, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Open questions for Vince

1. **Fill-on-focus direction (app vs web are opposite).** App is source-faithful: flat when empty+idle, fills to the well once it has a value or focus. Web does the reverse (filled at rest, lightens to white on focus). Keep the app's source behavior, or align to web's "lighten on focus"? *Recommendation: keep the app source behavior — it reads as a calm idle field that activates on use.*
2. **Dark filled-well tone — RESOLVED (June 24 2026).** Set to the source's recessed `#04092C` (`--vs-color-surface-dim`) in dark via a `[data-theme="dark"]` override; light stays `#EFEFF6` (`--vs-color-surface-container`). (Earlier draft used `#242947` — corrected to align with the source per Vince.)
3. **Clear ✕ color — RESOLVED (June 24 2026).** Set to **Cobalt** `--vs-color-primary` (source indigo accent `#312784`/`#9B83F7` → rebrand), matching the focus accent. (Earlier draft neutralized it to gray — corrected per Vince.)
4. **Two new icons.** `iconSearch` + `iconCloseCircle` were extracted from the source SVG, normalized to the 20×20 Body grid, and registered in `icons.md`. Confirm names + that `iconCloseCircle` should stay distinct from `iconErrorCircle` (error-red). *Recommendation: keep them distinct — clear ≠ error.*
5. **Focus border weight.** App stays 1px (source) with multi-cue focus; web uses 2px. Keep 1px, or bump to 2px to match web? *Recommendation: keep 1px — the combined cues are a strong, shift-free indicator.*

## Changelog

- **v1.0 (June 2026)** — Initial spec. Pill search field (`.vs-search` / `.vs-search__icon` / `.vs-search__input` / `.vs-search__clear`) built source-faithful from the source Search Bar SVG frames. Added + registered `iconSearch` and `iconCloseCircle` (Body tier). Wired into the contact sheet Navigation panel. Dark filled-well + clear-✕ color corrected per Vince June 24 2026.
- **Phase-2 restructure (July 6 2026)** — Poured into the component template (layout only — zero value changes); §9 now mirrors the shipped contact-sheet CSS verbatim.
