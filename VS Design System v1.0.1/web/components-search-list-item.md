# Search List Item (Web)

**Platform:** WEB · **Category:** Search & Discovery · dropdown-row primitive (`.vs-sli`)
**Status:** SOLIDIFIED — v1.0 (July 2026; documented from the contact-sheet demo — previously undocumented) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-web-contact-sheet.html` → Inputs & Selection → Search Bar → "Geolocation dropdown — input + list" · "Current Location row — states" · "Search results — list-item types"
**Composes:** registry icons (`icons.md`) · performer/venue avatar imagery (`performer-images.md`) · **Composed by:** the Search Bar dropdown panel (`.vs-search__panel`) — the input + panel are the Search Bar's own spec (`components-navigation.md` → Search Bar); point there, never restate them here

> A compact, tappable row used **inside search / geolocation dropdown panels** (`.vs-search__panel`) to render a suggestion, match, or recent query. Not a general list row — for content lists use `components-list-items.md`. The Search List Item is deliberately lighter (smaller padding, hover-tint, no dividers) because it lives in a transient dropdown, not on the page.

> **Logic vs styling:** this is web styling for a search-dropdown row. The row's *content* (leading affordance + title + optional meta) mirrors the app search-suggestion pattern (`components-search-bar.md` (app package)); keep the two visually consistent.

---

## 1. Purpose & where used

- **Search / location dropdown suggestions** — city, ZIP, venue, performer, or "Current Location" rows under a `.vs-search__input`.
- **Recent searches** — with a trailing `__close` to dismiss an entry.

The row always renders inside a transient dropdown (`.vs-search__panel`) beneath a search input — never directly on the page canvas.

## 2. Anatomy

```
.vs-sli  (flex row · gap + padding --vs-space-md · radius --vs-radius-sm)
┌────────────────────────────────────────────────────────────────────┐
│ [__icon 24×24]  ┌ __body (flex:1, clips) ──────────┐  [__close 24] │
│   — or —        │ __title  --t-body (16), ellipsis │               │
│ [__avatar 40×40]│ __meta   --t-detail (12), ellipsis│              │
└─────────────────└───────────────────────────────────┘──────────────┘
```

| Part | Class | Notes |
|---|---|---|
| Row | `.vs-sli` | Flex row, `--vs-space-md` gap + padding, `--vs-radius-sm`, pointer cursor, hover tint. |
| Leading icon | `.vs-sli__icon` | 20×20 glyph in a fixed 24×24 box, `--vs-color-primary` (Cobalt) — signals a tappable/location affordance (e.g. `iconLocationDot`, `iconSearch`). |
| Avatar | `.vs-sli__avatar` (`--square`) | 40×40 round by default; `--square` for venue/logo thumbnails (rounded-rect + outline). Alternative to the icon for performer/venue rows. |
| Body | `.vs-sli__body` | Grows to fill; clips overflow. Holds title + optional meta. |
| Title | `.vs-sli__title` | `--t-body` (16). Truncates with ellipsis. |
| Meta | `.vs-sli__meta` | `--t-detail` (12), `--vs-color-on-surface-3`. Secondary line (e.g. the city under a ZIP). Truncates. |
| Clear | `.vs-sli__close` | 24×24 round icon button, `--vs-color-on-surface-3` → on-surface on hover. Recent-search dismissal only. |

A row uses **either** a `__icon` **or** an `__avatar` (or neither — a plain indented text row, indented `36px` to align under sibling rows that have an icon).

## 3. Dimensions & tokens

| Property | Token | Resolves | Note |
|---|---|---|---|
| Row gap + padding | `--vs-space-md` | `12px` | gap and both padding axes |
| Row radius | `--vs-radius-sm` | `8px` | |
| Row ink (rest) | `--vs-color-on-surface` | `#04092C` | inherited by children |
| Hover bg | `--vs-color-surface-container-low` | `#F8F8FB` | |
| Hover transition | `background 100ms` /* component-locked */ | — | raw duration in shipped CSS (flagged — candidate `--vs-duration-*`) |
| Leading icon box | `24px × 24px` /* component-locked */ | — | glyph inside is a 20×20 registry SVG |
| Leading icon ink | `--vs-color-primary` | `#1C6CDC` | Cobalt — tappable/location affordance |
| Avatar | `40px × 40px`, `border-radius: 50%` /* component-locked */ | — | round by default |
| Avatar bg / glyph ink | `--vs-color-surface-container` / `--vs-color-on-surface-3` | `#EFEFF6` / `#717488` | glyph fallback renders in the ink color |
| Avatar `--square` | `--vs-radius-sm` · bg `--vs-color-surface` · `1px` `--vs-color-outline-variant` | `8px` · `#FFFFFF` · `#EFEFF6` | venue/logo thumbnails |
| Title type | `--t-body-size/-w/-ls/-lh` | 16 / 400 | ink `--vs-color-on-surface` |
| Meta type | `--t-detail-size/-w/-ls/-lh` | 12 / 400 | ink `--vs-color-on-surface-3` |
| Close button | `24px × 24px`, `border-radius: 50%` /* component-locked */ | — | ink `--vs-color-on-surface-3` → hover `--vs-color-on-surface` + bg `--vs-color-surface-container` |
| Selected bg / ink | `--vs-color-info-container` / `--vs-color-on-info-container` | `#D6E6FD` / `#003B90` | title steps to `--t-body-w-med` |
| Pressed bg | `--vs-cobalt-200` | `#AFCEFB` (Tier-1 ramp) | see pressed-tint note in §9 |
| Ghost | `opacity: 0.45` (row) · `0.55` (icon) /* component-locked */ | — | non-interactive placeholder |
| Plain-row indent | `36px` /* component-locked */ | — | inline `padding-left` on `__body` = 24px icon + 12px gap |

No scoped `--vs-sli-*` vars; no elevation of its own (the panel owns the shadow); no motion tokens beyond the hover transition above.

## 4. Variants & modifiers

| Variant | Class / structure | What changes | When to choose it |
|---|---|---|---|
| Icon row (default) | `.vs-sli` + `.vs-sli__icon` | 24×24 Cobalt leading glyph | Location/action affordance rows — "Current Location", plain query suggestions |
| Plain indented row | `.vs-sli` + `__body` only, inline `padding-left: 36px` | no leading element; body indented to align under icon rows | City/ZIP match rows listed beneath an icon row |
| Performer row | `.vs-sli` + `.vs-sli__avatar` | 40×40 round image thumbnail | Performer suggestions |
| Venue row | `.vs-sli` + `.vs-sli__avatar vs-sli__avatar--square` | rounded-rect (`--vs-radius-sm`) + `1px` outline-variant border, surface bg | Venue/logo thumbnails |
| With meta | add `.vs-sli__meta` under the title | second truncating line | ZIP rows (city underneath), performer/venue rows ("Category • # Events") |
| With clear | append `.vs-sli__close` | trailing 24×24 dismiss button | Recent-search dismissal only |

Choosing: a row uses **either** a `__icon` **or** an `__avatar` (or neither). If the row needs a thumbnail image, a price, or a deal-score badge, it's a List Item (`components-list-items.md`), not a Search List Item.

## 5. States

| State | Class / trigger | Behavior |
|---|---|---|
| Rest | `.vs-sli` | Transparent; `:hover` → `--vs-color-surface-container-low`. |
| Selected | `.vs-sli--selected` — keyboard-highlighted / chosen | `--vs-color-info-container` (Cobalt tint) bg; title/meta/icon → `--vs-color-on-info-container`; title steps to `--t-body-w-med`. |
| Pressed | `.vs-sli--pressed` — active press on a selected row | Deeper Cobalt tint (see §9 note); same on-info-container ink. |
| Ghost | `.vs-sli--ghost` — disabled / loading placeholder | `opacity: 0.45`; icon Cobalt @ 55%. Non-interactive. |

Web is light-only (Vince, July 7 2026); dark theming is an APP concern. (The demo's state matrix forces `--selected`/`--pressed` statically for documentation; live rows derive them from keyboard/pointer interaction.)

## 6. Rules — do / don't

- Compose, don't restate: the search input and dropdown panel belong to the Search Bar (`components-navigation.md` → Search Bar). This file owns only the row.
- A row uses **either** a `__icon` **or** an `__avatar` — never both. Rows with neither take the `36px` body indent to align under icon rows.
- `__close` is for recent-search dismissal only — it must not appear on live suggestion rows.
- No dividers between rows — the lighter hover-tint spacing is the deliberate treatment (transient dropdown, not page content).
- The panel owns elevation and padding; the row never carries its own shadow.
- **When NOT to use this:** page content lists (→ `components-list-items.md`), nav menus (→ `components-overlays.md` dropdown menu), or filter chips (→ `chips-and-filter-row.md`). If the row needs a thumbnail image, a price, or a deal-score badge, it's a List Item, not a Search List Item.
- Platform boundary: this spec is web-only; the app search-suggestion equivalent is `components-search-bar.md` (app package) — keep the two visually consistent.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| `__title` | Suggestion / match / recent-query text (city, "City, ST", ZIP, performer or venue name, query string) | Search/geolocation results data; "Current Location" is a fixed label | Single line, ellipsis (`white-space: nowrap`) | Required — a row never renders without a title |
| `__meta` | Secondary line — the city under a ZIP; "Category • # Events" under a performer/venue | Results data | Single line, ellipsis | Optional — omit the element entirely when absent |
| `__icon` glyph | 20×20 registry SVG signalling the row's affordance kind (e.g. `iconLocationDot`, `iconSearch`) | `icons.md` registry — inline complete, unmodified paths only | Fixed 24×24 box — never scales | Omit icon → use the 36px-indent plain row |
| `__avatar` image | Performer photo (round) or venue logo (`--square`) | Performer imagery resolves through `performer-images.md` — catalog-first, varied sets on dense layouts, **never a hardcoded URL** | Clipped by the 40×40 container (`overflow: hidden`) | No image → glyph placeholder renders in `--vs-color-on-surface-3` on the container bg (as shipped in the demo's ghost rows) |
| `__close` presence | Trailing dismiss button | Recent-search rows only (§6); the shipped demo shows it across performer / venue / query rows in the history context | — | Absent on live suggestion rows |

Never varies: row geometry (padding, gap, radius), icon/avatar box sizes, state palette, slot order (leading → body → trailing).

## 8. Copy & voice

- **Title / meta are data echoes** — they render the result or the user's own query verbatim (proper nouns as-is, `City, ST` format, 5-digit ZIP). No promotional adjectives, no invented copy: suggestion rows are utilitarian wayfinding, not marketing surface.
- **Fixed labels are Title Case:** "Current Location".
- **Meta separator** is a bullet: `Category • # Events`.
- **`__close` aria-label** is an action phrase: `"Remove recent search"` (demo also ships the short form `"Remove"`).
- Voice & tone per `brand-guidelines.md` — for this component "In-the-Know" means fast, accurate matches; never celebratory copy inside the dropdown.

## 9. Reference markup & CSS

```html
<!-- Location suggestion with leading icon -->
<div class="vs-sli">
  <span class="vs-sli__icon"><svg viewBox="0 0 24 24" aria-hidden="true"><!-- iconLocationDot --></svg></span>
  <div class="vs-sli__body"><div class="vs-sli__title">Current Location</div></div>
</div>

<!-- Match row (indented to align under icon rows), title + meta -->
<div class="vs-sli">
  <div class="vs-sli__body" style="padding-left:36px;">
    <div class="vs-sli__title">60606</div>
    <div class="vs-sli__meta">Chicago, IL</div>
  </div>
</div>

<!-- Performer suggestion with avatar + selected state -->
<div class="vs-sli vs-sli--selected">
  <span class="vs-sli__avatar"><img src="…" alt=""></span>
  <div class="vs-sli__body"><div class="vs-sli__title">Billie Eilish</div><div class="vs-sli__meta">Performer</div></div>
</div>

<!-- Recent search with clear button -->
<div class="vs-sli">
  <span class="vs-sli__icon"><svg viewBox="0 0 20 20" aria-hidden="true"><!-- clock — FA vocabulary, UNREGISTERED (pending registration) --></svg></span>
  <div class="vs-sli__body"><div class="vs-sli__title">Dodgers vs Giants</div></div>
  <button class="vs-sli__close" type="button" aria-label="Remove recent search"><svg viewBox="0 0 16 16" aria-hidden="true"><!-- iconClose --></svg></button>
</div>
```

> **Recent-search clock glyph — unregistered.** The clock-history glyph comes from the **FA Classic vocabulary** (*clock*) but has **no registered VS art** — under the registry-only policy it needs a registration pass (source + normalize per `icons.md` §2.4) **before use**, same treatment as the mail/host vocabulary glyphs. The shipped demo's hand-inlined clock stands as an interim placeholder pending registration.

> The contact-sheet state matrix uses a hidden-icon spacer (`<span class="vs-sli__icon" style="visibility:hidden;"></span>`) as an alignment alternative to the `36px` body indent — both align the body under sibling icon rows.

```css
.vs-sli {
  display: flex; align-items: center; gap: var(--vs-space-md);
  padding: var(--vs-space-md) var(--vs-space-md);
  border-radius: var(--vs-radius-sm);
  cursor: pointer;
  transition: background 100ms;
  color: var(--vs-color-on-surface);
}
.vs-sli:hover { background: var(--vs-color-surface-container-low); }

.vs-sli__icon {
  width: 24px; height: 24px; flex-shrink: 0;
  display: inline-flex; align-items: center; justify-content: center;
  color: var(--vs-color-primary);              /* leading icon — Cobalt */
}
.vs-sli__avatar {
  width: 40px; height: 40px; border-radius: 50%;
  background: var(--vs-color-surface-container);
  flex-shrink: 0; overflow: hidden;
  display: inline-flex; align-items: center; justify-content: center;
  color: var(--vs-color-on-surface-3);
}
.vs-sli__avatar--square {
  border-radius: var(--vs-radius-sm);
  background: var(--vs-color-surface);
  border: 1px solid var(--vs-color-outline-variant);
}
.vs-sli__body { flex: 1; min-width: 0; }
.vs-sli__title {
  font-size: var(--t-body-size); font-weight: var(--t-body-w);
  letter-spacing: var(--t-body-ls); line-height: var(--t-body-lh);
  color: var(--vs-color-on-surface);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.vs-sli__meta {
  font-size: var(--t-detail-size); font-weight: var(--t-detail-w);
  letter-spacing: var(--t-detail-ls); line-height: var(--t-detail-lh);
  color: var(--vs-color-on-surface-3);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.vs-sli__close {
  width: 24px; height: 24px; flex-shrink: 0;
  border: none; background: transparent; padding: 0;
  color: var(--vs-color-on-surface-3);
  cursor: pointer; display: inline-flex; align-items: center; justify-content: center;
  border-radius: 50%;
}
.vs-sli__close:hover { color: var(--vs-color-on-surface); background: var(--vs-color-surface-container); }

/* States */
.vs-sli--selected { background: var(--vs-color-info-container); color: var(--vs-color-on-info-container); }
.vs-sli--selected .vs-sli__title { color: var(--vs-color-on-info-container); font-weight: var(--t-body-w-med); }
.vs-sli--selected .vs-sli__meta  { color: var(--vs-color-on-info-container); opacity: 0.78; }
.vs-sli--selected .vs-sli__icon  { color: var(--vs-color-on-info-container); }

.vs-sli--pressed { background: var(--vs-cobalt-200); color: var(--vs-color-on-info-container); }   /* pressed — deeper cobalt tint than the selected info-container */
.vs-sli--pressed .vs-sli__title,
.vs-sli--pressed .vs-sli__meta,
.vs-sli--pressed .vs-sli__icon { color: var(--vs-color-on-info-container); }

.vs-sli--ghost { opacity: 0.45; }
.vs-sli--ghost .vs-sli__icon { color: var(--vs-color-primary); opacity: 0.55; }
```

> **Pressed tint:** the pressed state is `--vs-cobalt-200` (`#AFCEFB`) — one palette step deeper than the selected-row tint `--vs-color-info-container` (cobalt-100 `#D6E6FD`). (Resolved July 2026: snapped the former off-palette `#A4C5F1` to the established cobalt-200 token.)

## 10. Accessibility

- The dropdown container is a `role="listbox"`; each `.vs-sli` is a `role="option"` with `aria-selected` mirroring `.vs-sli--selected`.
- Keyboard: ↑/↓ move the `--selected` highlight; Enter commits; Esc closes. The `--selected` tint must never be the *only* selection signal — it pairs with `aria-selected`.
- `__close` is a real `<button>` with an `aria-label`; it stops propagation so removing a recent search doesn't also commit it.
- Contrast: `--vs-color-on-info-container` on `--vs-color-info-container` meets AA; the `--ghost` 0.45 opacity is for non-interactive placeholders only (not real, selectable options).

## 11. Anti-drift contract

> **You may change:** content in the §7 slots, and variant selection from §4.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Superseded values (footnote — never build from this section)

| Dropped | Replaced by | Date / reason |
|---|---|---|
| Panel class written as `.vs-search-panel` | `.vs-search__panel` | 2026-07-06 — dead pre-BEM name from a superseded contact-sheet revision; the shipped sheet defines and uses `.vs-search__panel`. |
| Dark-theme resolution values in §3 + theme-resolution note in §5 | Light values only | 2026-07-07 — Dark-mode content removed — web is light-only (Vince, July 7 2026). |
