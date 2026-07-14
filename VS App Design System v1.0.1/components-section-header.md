# Section Header (App)

**Platform:** APP · **Category:** Screens — Production Page · titled-section row
**Status:** SOLIDIFIED — v1.0 (June 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Screens → Production Page · Section Header
**Composes:** — (tokens only; no nested components) · **Composed by:** Production Page (`screen-production-page.md`) — sits directly above the Seat Listing group (`components-seat-listing.md`)

> A lightweight title row that labels a group of listings and offers a single "Clear" action. Used on the Production Page above the Seat Listing group; reusable for any titled, clearable section. It is NOT a page title (that's the App Bar, `components-app-bar.md`), NOT a tab (`components-tabs.md`), and NOT the List-Items section header (`.vs-list-section__header`, `components-list-items.md` — title + See-All link, no divider).

---

## 1. Purpose & where used

Use to title a scrollable group of items the user has filtered into view, with an affordance to clear that scope. On the Production Page it reads "Viewing Club Box 19" (the selected map section) + **Clear** (resets the section filter). **Not** a page title (that's the App Bar), and **not** a tab — it's a static label + one action.

## 2. Anatomy

```
┌────────────────────────────────────────────────┐
│  Viewing Club Box 19                      Clear  │  44px row
└────────────────────────────────────────────────┘  ← 1px outline divider
   ↑ 16                                        16 ↑
```

| Part | Class | Notes |
|---|---|---|
| Row | `.vs-section-header` | 44px min-height (component-locked), 16px L/R padding, `--vs-color-surface` bg, 1px `--vs-color-outline` bottom divider |
| Title | `.vs-section-header__title` | `--t-body-w-bold` (16/700), `--vs-color-on-surface`. Truncates with ellipsis if long. |
| Clear | `.vs-section-header__clear` | `--t-body` (16/400), `--vs-color-primary` (Cobalt). Plain at rest; underline on hover/focus (chrome-link reveal). Omit when nothing is filtered. |

## 3. Dimensions & tokens

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Row bg | `--vs-color-surface` | `#FFFFFF` · `#101435` | theme-resolved via `[data-theme]` |
| Divider | `--vs-color-outline` (1px bottom) | `#D3D3DC` (gray-200) · white @ 30% (`#FFFFFF4C`) | flips in dark |
| Row height | `min-height: 44px` /* component-locked */ | — | source row is 44 |
| L/R padding | `--vs-space-lg` | `16px` | — |
| Title type | `--t-body-size` · `--t-body-w-bold` · `--t-body-lh` · `--t-body-ls` | 16 / 700 | body role, bold weight variant |
| Title ink | `--vs-color-on-surface` | `#04092C` (gray-700) · `#FFFFFF` | — |
| Clear type | `--t-body-size` · `--t-body-w` | 16 / 400 | — |
| Clear ink | `--vs-color-primary` | `#1C6CDC` (cobalt-450) · `#277CF4` (cobalt-400) | see rebrand note below |
| Font family | `--t-family` | GT Walsheim | — |

Source note: the source "Clear" is Indigo `#312784`; per the Indigo→Cobalt rebrand it renders `--vs-color-primary`. The bottom divider is source `#D3D3DC` = `--vs-color-outline` (flips in dark).

No scoped `--vs-section-header-*` vars; no radius, elevation, or motion tokens.

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Default (only variant) | `vs-section-header` | — | any titled, clearable group of listings |

Single-variant component — no size/treatment modifiers. Choosing this vs a sibling: a **page title** belongs in the App Bar (`components-app-bar.md`); **switching between views** is Tabs (`components-tabs.md`); a **titled stack of rows with a See-All link (no divider)** is the List Section header (`components-list-items.md` §4.4); a **clearable filtered scope above a listing group** is this component.

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| Default | — | As specced above. |
| Clear hover / focus-visible | pointer hover · keyboard focus | Clear gains `text-decoration: underline` (color unchanged) — chrome-link reveal. |
| No active filter | no section filter applied | Render the title only; omit the Clear button (don't disable it). |
| Dark | `[data-theme="dark"]` | Surface, on-surface, outline, and primary all theme-resolve via `[data-theme]` — no markup change. |

## 6. Rules — do / don't

- Title truncates with ellipsis on overflow; **never wrap to two lines**.
- Show **Clear** only while a section filter is applied — omit it, never disable it.
- The row width is fluid (fills its container, 375 on a phone).
- Reuses only tokens; no nested components. Clear is a plain text `<button>` — not a Button component.
- Sits directly above the Seat Listing group on the Production Page (see `components-seat-listing.md`).
- **When NOT to use:** page title → App Bar (`components-app-bar.md`); view switcher → Tabs (`components-tabs.md`); titled row stack with See-All → `.vs-list-section__header` (`components-list-items.md`).
- Platform boundary: this spec is app-only; no web counterpart is specced — do not port without a spec.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Title | "Viewing {section}" | page data — the selected seat-map section name (e.g. "Club Box 19") | truncates with ellipsis; never wraps to two lines | row renders only when a group is titled |
| Clear | fixed label "Clear" | rendered only while a section filter is applied | — | omitted entirely (not disabled) when nothing is filtered |

The row chrome (height, padding, divider) never varies with data. No imagery.

## 8. Copy & voice

- **Title:** pattern `Viewing {section}` — leading word capitalized, section name exactly as the seat-map data provides it (e.g. "Viewing Club Box 19"). No caps transform.
- **Clear:** the fixed single word "Clear" (Title Case) — never "Reset", "×", or an icon.
- Voice (`shared/brand-guidelines.md`): functional wayfinding — plain and In-the-Know; no celebratory or urgent connotation.

## 9. Reference markup & CSS

```html
<div class="vs-section-header">
  <span class="vs-section-header__title">Viewing Club Box 19</span>
  <button class="vs-section-header__clear" type="button">Clear</button>
</div>
```

```html
<!-- No active filter: title only — Clear is omitted, not disabled -->
<div class="vs-section-header">
  <span class="vs-section-header__title">Viewing Club Box 19</span>
</div>
```

```css
.vs-section-header {
  display: flex; align-items: center; justify-content: space-between;
  min-height: 44px;                                   /* component-locked row height */
  padding: 0 var(--vs-space-lg);                      /* 16 L/R */
  background: var(--vs-color-surface);
  border-bottom: 1px solid var(--vs-color-outline);
}
.vs-section-header__title {
  font-family: var(--t-family);
  font-size: var(--t-body-size); font-weight: var(--t-body-w-bold);
  line-height: var(--t-body-lh); letter-spacing: var(--t-body-ls);
  color: var(--vs-color-on-surface);
  overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
}
.vs-section-header__clear {
  font-family: var(--t-family);
  font-size: var(--t-body-size); font-weight: var(--t-body-w);
  line-height: var(--t-body-lh);
  color: var(--vs-color-primary);
  background: none; border: 0; padding: 0; cursor: pointer; text-decoration: none;
}
.vs-section-header__clear:hover,
.vs-section-header__clear:focus-visible { text-decoration: underline; }
```

## 10. Accessibility

The title is a `<span>` (decorative label, not a heading — the screen's heading hierarchy lives in the App Bar). **Clear** is a real `<button>` with a visible focus ring inherited from the global focus style; hit area meets the row's 44px height. Color is never the only signal — the underline-on-focus reinforces the link affordance. Dark contrast is evaluated on `--vs-color-surface` (`#101435`).

## 11. Anti-drift contract

> **You may change:** content in the §7 slots — the title's `{section}` text, and whether Clear renders (filter applied or not).
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions (44px row, 16 L/R padding), or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.
