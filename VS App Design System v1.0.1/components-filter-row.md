# Filters Row (App)

**Platform:** APP · **Category:** Filtering · screen-level composition (Production Page)
**Status:** SOLIDIFIED — v1.0 (June 2026, Production Page) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Screens → "Production Page · Filters Row" (standalone block; also live inside the assembled Production Page screen)
**Composes:** Chip `.vs-chip` (`components-tags-chips.md`, Part B — states/shape/selected treatment owned there, never restated here) · Divider `.vs-divider--vertical` (`components-divider.md`) · registry icons `iconSliders` / `iconCalendar` / `iconEyeView` / `iconWheelchair` (`shared/assets/icons/`, registered in `icons.md`) · the toggle opens the **Filters Panel** (`components-filters-panel.md`) hosted in a Sheet (`components-sheet.md`)
**Composed by:** Production Page screen (`screen-production-page.md`)

> A horizontally-scrolling bar of applied/available filters: a leading toggle opens the full Filters Panel, chips show the current filter values, and a trailing link clears them all. It is NOT a seating-zone switcher (that's Section Filters, `components-section-filters.md`) and NOT navigation (Tabs, `components-tabs.md`) — pick via the component-selection guide, `00-INDEX.md` §1.5.

> All values use VS design tokens. Raw hex appears only in documentation tables.

---

## 1. Purpose & where used

Use at the top of a results/listing screen (Production Page) to surface and edit the active filter set inline. The leading toggle opens the **Filters Panel** (sheet) for the full control set; the chips are quick-access shortcuts to individual filters. On the shipped Production Page it sits directly below the App Bar, above the Section Filters (seating zones) and the seat map. **Not** for switching seating zones (that's Section Filters) and **not** for navigation (Tabs).

## 2. Anatomy

```
[≣] │ [📅 Fri Aug 5 · 1:20 PM] [$423 – $1,245] [Qty] [👁 Recently Viewed] [♿ ADA] [Perks ⌄]   Clear All Filters →scroll
 ↑toggle ↑divider  ↑chips (applied chip = tonal Cobalt fill)                             ↑clear link
```

| Part | Class | Notes |
|---|---|---|
| Row | `.vs-filter-row` | flex, 8px gap, 8/16 padding, horizontal scroll (hidden scrollbar) |
| Toggle | `.vs-filter-row__toggle` | 44×34 pill, outline + surface, **Cobalt** `iconSliders` (rendered 20px) — CONFIRMED Cobalt on app (Vince, July 7 2026); the web filter-row's Neutral icon-toggle rule is a deliberate platform divergence. Opens the Filters Panel. |
| Divider | `.vs-divider--vertical` (reused) | 1px vertical rule, **34px tall** (matches chip + toggle height), separates the fixed toggle from the scrolling chips. Chips clip flush against this bar (the `__scroll` wrapper's clip-edge is pulled flush to it via `margin-left: calc(-1 * var(--vs-space-sm))` + `padding-left: var(--vs-space-sm)`). |
| Scroll region | `.vs-filter-row__scroll` | flex wrapper holding the chips + clear link; the only part that scrolls. Toggle + divider stay fixed. |
| Chips | `.vs-chip` (reused) | Base pill chip with **Cobalt** label/icon (source Indigo, rebranded). Leading icons: `iconCalendar`, `iconEyeView`, `iconWheelchair`; `Perks` carries a trailing `.vs-chip__chevron`. |
| Applied chip | `.vs-chip[aria-pressed="true"]` | A filter with a value gets the base selected treatment — solid tonal **Cobalt fill** (`--vs-color-primary-container`) + dark Cobalt type (`--vs-color-on-primary-container`), Medium weight, no border. |
| Clear | `.vs-filter-row__clear` | `--t-minor-w-bold`, Cobalt; plain at rest, underline on hover/focus. |

## 3. Dimensions & tokens

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Row gap | `--vs-space-sm` | 8px | between toggle · divider · scroll region; also chip gap inside `__scroll` |
| Row padding | `--vs-space-sm` / `--vs-space-lg` | 8px T/B · 16px L/R | the screen assembly drops the right padding so chips bleed off-edge (`screen-production-page.md`) |
| Toggle size | `44px × 34px` /* component-locked */ | — | matches the chip's component-locked 34px height (Part B, `components-tags-chips.md`) |
| Toggle fill | `--vs-color-surface` | `#FFFFFF` · `#101435` | |
| Toggle border | 1px solid `--vs-color-outline` | `#D3D3DC` · white @ 30% (`#FFFFFF4C`) | |
| Toggle radius | `--vs-radius-full` | 9999px | pill |
| Toggle glyph | `20px` /* component-locked */ | — | `iconSliders` (native viewBox `0 0 24 24`), inlined as-is, `currentColor` |
| Label / icon / toggle / clear ink | `--vs-color-primary` | `#1C6CDC` (cobalt-450) · `#277CF4` (cobalt-400) | scoped to the row: `.vs-filter-row .vs-chip { color: var(--vs-color-primary) }` |
| Applied-chip fill / type | `--vs-color-primary-container` + `--vs-color-on-primary-container` | `#D6E6FD` / `#003B90` light · dark applied chips override to `--vs-cobalt-200` / `--vs-cobalt-600` | base selected treatment — owned by Part B of `components-tags-chips.md`, never restated here |
| Clear type | `--t-family` · `--t-minor-size` · `--t-minor-w-bold` · `--t-minor-lh` | GT Walsheim · 14px · 700 · 1.5714 | |
| Clear margin / padding | `--vs-space-xs` | 4px | left margin + horizontal padding |
| Divider color | `--vs-color-outline` (via `.vs-divider--vertical`) | `#D3D3DC` · white @ 30% | height locked to `34px` /* component-locked */ in this row |
| Scroll flush-clip | `margin-left: calc(-1 * var(--vs-space-sm))` + `padding-left: var(--vs-space-sm)` | — | cancels the row gap so the scroll clip-edge sits flush against the divider; the 8px rest gap scrolls away with the chips |

> **Rebrand mapping (source-faithful).** Source labels, icons, the toggle glyph, and Clear-All are Indigo `#312784` → all render `--vs-color-primary` per the rebrand. Chip outline + the divider are `#D3D3DC` = `--vs-color-outline` (flips in dark). One source chip carries an Indigo border = the applied-filter state → Cobalt.

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Default (only) | `vs-filter-row` | — | the single Filters Row composition; appearance varies only through composed chip states (§5) and dynamic content (§7) |

No size or treatment modifiers. Choosing between siblings: **filter editing** → this row · **seating-zone switching** → Section Filters (`components-section-filters.md`) · **view navigation** → Tabs (`components-tabs.md`) · **the full control set** → Filters Panel (`components-filters-panel.md`), opened by this row's toggle.

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| Chip default | — | Base `.vs-chip`: outline + surface, Cobalt label (row-scoped ink). |
| Chip applied | `aria-pressed="true"` | Base selected treatment (Part B, `components-tags-chips.md`): solid tonal Cobalt fill, no border, Medium weight — inherited, never restated here. |
| Toggle / chip hover-focus | press / `:focus-visible` | Base state layer + global focus ring. |
| Clear hover / focus | `:hover` / `:focus-visible` | Underline (plain at rest). |
| Dark | `[data-theme="dark"]` | Surface, outline, primary all theme-resolve; no markup change. |

## 6. Rules — do / don't

- **Compose, never restate.** Filter chips are the base `.vs-chip` (Part B, `components-tags-chips.md`) — the row only scopes their ink to Cobalt and pins `flex: none`. Never hand-roll a chip or re-spec its states here.
- The divider is the reused `.vs-divider--vertical` (`components-divider.md`) with a row-scoped 34px height — never a border on the toggle or scroll wrapper.
- The toggle is the **only** entry point to the Filters Panel (`components-filters-panel.md`, hosted in `components-sheet.md`); chips edit individual filters inline.
- Toggle + divider stay **fixed**; only the contents of `__scroll` scroll. The whole row pins nothing else.
- Icons come from the registry (`shared/assets/icons/`), inlined complete and unmodified at their native viewBox, sized via CSS — never hand-typed, truncated, or recolored.
- "Clear All Filters" renders only when ≥1 filter is applied.
- **When NOT to use:** seating-zone switching → Section Filters; navigation → Tabs; a full form of filter controls → Filters Panel.
- Platform boundary: this spec is app-only; the web equivalent is `chips-and-filter-row.md` `(web package)`.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Filter chips | one `.vs-chip` per active/available filter | page filter state; an applied filter shows its **value** in the label ("Fri Aug 5 · 1:20 PM", "$423 – $1,245") and gains `aria-pressed="true"` (tonal Cobalt fill) | row scrolls horizontally inside `__scroll`; chips hug their label and never wrap or truncate | zero-filter (no chips) behavior not established — see findings; demo always ships a populated set |
| Chip leading icon | registry glyph fixed per filter type: `iconCalendar` (date), `iconEyeView` (Recently Viewed), `iconWheelchair` (ADA); price/Qty/Perks carry none; Perks carries the trailing `.vs-chip__chevron` | `shared/assets/icons/` — never varies with data | — | filters without a documented glyph render label-only |
| Clear link | the literal string "Clear All Filters" | rendered **only when ≥1 filter is applied** | `white-space: nowrap` | hidden when nothing is applied |
| Toggle + divider | never vary | static chrome | — | always present |

No performer imagery in this component.

## 8. Copy & voice

- **Filter names:** Title Case — "Qty", "Recently Viewed", "ADA Accessible", "Perks".
- **Clear link:** the exact string **"Clear All Filters"** (Title Case).
- **Applied values are data, rendered verbatim** in the shipped formats: date · time with a middle-dot separator ("Fri Aug 5 · 1:20 PM"); price range with a spaced en dash ("$423 – $1,245").
- **Toggle:** no visible text; `aria-label="Open filters"`.
- Voice (per `shared/brand-guidelines.md`, In-the-Know register): labels state the filter or its value plainly — utility copy, no urgency, no exclamation.

## 9. Reference markup & CSS

Icon comments below stand in for the **complete, unmodified** registry SVG contents (`shared/assets/icons/iconSliders.svg`, `iconCalendar.svg`, `iconEyeView.svg`, `iconWheelchair.svg`) — inline the whole asset at its native viewBox shown; the harness byte-matches inlined icons against the registry.

```html
<div class="vs-filter-row" role="group" aria-label="Filters">
  <button class="vs-filter-row__toggle" type="button" aria-label="Open filters">
    <svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><!-- iconSliders — inline full registry path --></svg>
  </button>
  <span class="vs-divider vs-divider--vertical" aria-hidden="true"></span>

  <!-- toggle + divider above stay FIXED; everything in __scroll scrolls horizontally -->
  <div class="vs-filter-row__scroll">
    <button class="vs-chip" type="button">
      <span class="vs-chip__leading"><svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><!-- iconCalendar — inline full registry path --></svg></span>Fri Aug 5 &middot; 1:20 PM
    </button>
    <button class="vs-chip" type="button">$423 &ndash; $1,245</button>
    <button class="vs-chip" type="button">Qty</button>
    <button class="vs-chip" type="button" aria-pressed="true">
      <span class="vs-chip__leading"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><!-- iconEyeView — inline full registry path --></svg></span>Recently Viewed
    </button>
    <button class="vs-chip" type="button">
      <span class="vs-chip__leading"><svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><!-- iconWheelchair — inline full registry path --></svg></span>ADA Accessible
    </button>
    <button class="vs-chip" type="button">Perks<svg class="vs-chip__chevron" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M5 7.5l5 5 5-5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
    <button class="vs-filter-row__clear" type="button">Clear All Filters</button>
  </div>
</div>
```

```css
.vs-filter-row {
  display: flex; align-items: center;
  gap: var(--vs-space-sm);                            /* 8 */
  padding: var(--vs-space-sm) var(--vs-space-lg);     /* 8 T/B · 16 L/R */
}
/* leading toggle + vertical divider stay FIXED; only the chips scroll horizontally */
.vs-filter-row__scroll {
  display: flex; align-items: center; gap: var(--vs-space-sm);
  flex: 1 1 auto; min-width: 0;
  margin-left: calc(-1 * var(--vs-space-sm));   /* cancel the row gap so the scroll clip-edge sits flush against the divider */
  padding-left: var(--vs-space-sm);             /* 8px rest gap before first chip; scrolls away → chips clip AT the bar, no dead zone */
  overflow-x: auto; -webkit-overflow-scrolling: touch; scrollbar-width: none;
}
.vs-filter-row__scroll::-webkit-scrollbar { display: none; }
.vs-filter-row .vs-chip { flex: none; color: var(--vs-color-primary); }   /* Cobalt labels + icons (source Indigo) */
/* applied filter chips inherit the base selected treatment (components-tags-chips.md Part B) — no extra border */
.vs-filter-row__toggle {                              /* leading filter pill button → opens Filters Panel */
  flex: none; display: inline-flex; align-items: center; justify-content: center;
  width: 44px; height: 34px;                          /* component-locked — matches chip height */
  background: var(--vs-color-surface);
  border: 1px solid var(--vs-color-outline);
  border-radius: var(--vs-radius-full);
  color: var(--vs-color-primary); cursor: pointer;
}
.vs-filter-row__toggle svg { width: 20px; height: 20px; }
.vs-filter-row .vs-divider--vertical { height: 34px; align-self: center; flex: none; }   /* match chip + toggle height (component-locked 34) */
.vs-filter-row__clear {                               /* trailing Clear All link */
  flex: none; margin-left: var(--vs-space-xs);
  font-family: var(--t-family);
  font-size: var(--t-minor-size); font-weight: var(--t-minor-w-bold); line-height: var(--t-minor-lh);
  color: var(--vs-color-primary);
  background: none; border: 0; padding: 0 var(--vs-space-xs); cursor: pointer;
  white-space: nowrap; text-decoration: none;
}
.vs-filter-row__clear:hover,
.vs-filter-row__clear:focus-visible { text-decoration: underline; }
```

## 10. Accessibility

Wrap in `role="group"` + `aria-label="Filters"`. The toggle is an icon-only `<button>` with an `aria-label` ("Open filters"). Applied chips use `aria-pressed="true"`; the visible fill + the value text reinforce state (color is never the only signal). Each control meets the 44px target via height + padding; leading icons are `aria-hidden` (the label carries meaning). Dark contrast is evaluated on `--vs-color-surface` `#101435`. Chip press/transition motion is owned by the base chip (Part B) and respects its reduced-motion behavior.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (which filters render, their value labels, applied state, Clear-All presence).
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions (44×34 toggle, 34px divider, 20px glyph), icon assets, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Superseded values (footnote — never build from this section)

| Dropped value | Where it stood | Date · reason |
|---|---|---|
| `.vs-filter-row .vs-divider--vertical { height: 24px; }` | old Reference CSS | 2026-07-06 · contradicted this spec's own anatomy (34px) and the shipped contact sheet (34px, component-locked to match chip + toggle height). |
| Reference CSS without the `__scroll` flush-clip pair (`margin-left: calc(-1 * var(--vs-space-sm)); padding-left: var(--vs-space-sm)`) | old Reference CSS | 2026-07-06 · the anatomy note and the shipped sheet both carry it; Reference CSS aligned to shipped. |
| Leading icon named `iconEye` | old anatomy table | 2026-07-06 · shipped demo + `icons.md` registry use `iconEyeView` (outlined "recently viewed" default); filled `iconEye` is reserved for high-emphasis live states. |
| Toggle glyph placeholder `viewBox="0 0 20 20"` | old reference markup | 2026-07-06 · `iconSliders.svg` is native `0 0 24 24` (rendered at 20px via CSS); assets inline as-is. |
| "Sits below the Seat Map and above the Section Header on the Production Page." | old Composition note | 2026-07-06 · shipped Production Page order is App Bar → Filters Row → Section Filters → seat map. |
