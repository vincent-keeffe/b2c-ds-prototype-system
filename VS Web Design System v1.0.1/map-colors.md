# Map Color Tokens (SHARED) — Seating Map Zone Palette

**Platform:** SHARED (web + app) · **Namespace:** `--vs-map-*` (closed sub-namespace — MAP USE ONLY)
**Status:** SOLIDIFIED — v1.0 (April 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Companion:** `color-tokens.md` (UI colors — distinct system, do not mix)

> **MAP USE ONLY.** These colors designate seating zones on stadium / venue maps and on map-derived chrome (e.g. the Ticket Listing seating-zone rail, which is always present and inherits its color from the seat's map zone). **They must not be used for UI** — backgrounds, text, controls, badges, alerts, or anywhere else outside of map rendering and direct map references. UI color decisions live in `color-tokens.md`. The two systems share zero tokens, in both directions: UI components never borrow map colors, and map zones never take UI colors.

---

## 1. Token table

### Naming grammar

All map colors use the `--vs-map-*` prefix. Naming is **hierarchical**:

```
--vs-map-{group}-{position}
```

- **`{group}`** — zone family: `vip`, `special`, `suite`, `ga`, `floor`, `tier1`, `tier2`, `tier3`, `tier4`, `tier5`, `alt`, `lawn`, `zone-highlight`
- **`{position}`** — close-to-far axis within the group: `primary` (close / hottest), `secondary` (mid), `tertiary` (far / coolest). Floor-row uses `ada` instead of `tertiary` for the third shade.

Lawn and Zone Highlight are single-value groups (no position suffix needed).

### Theming

**Theme-independent — one name, ONE value.** Unlike the semantic UI tokens (Approach A, theme-resolved via `[data-theme]`), map tokens do **not** flip in dark mode: neither contact sheet defines `[data-theme="dark"]` overrides for any `--vs-map-*` token, and shipped consumers (the app Seat Listing rail and Section Filters dot) document the same rule. A zone reads as the same color in both themes.

### VIP / Special / Suite tiers

Premium zones — high-saturation accents reserved for vip / suite / special seating.

| Token | Value (light = dark) | Group / Role |
|---|---|---|
| `--vs-map-vip-primary` | `#9F63FF` | VIP Tier · close |
| `--vs-map-vip-secondary` | `#8957F7` | VIP Tier · mid |
| `--vs-map-vip-tertiary` | `#A18FF2` | VIP Tier · far |
| `--vs-map-special-primary` | `#31DBEB` | Special Tier · close |
| `--vs-map-special-secondary` | `#40C3CF` | Special Tier · mid |
| `--vs-map-special-tertiary` | `#8FEAF2` | Special Tier · far |
| `--vs-map-suite-primary` | `#00DBD0` | Suite Tier · close |
| `--vs-map-suite-secondary` | `#27C2B5` | Suite Tier · mid |
| `--vs-map-suite-tertiary` | `#8FF2E6` | Suite Tier · far |

### GA / Standing

General admission and standing-room zones.

| Token | Value (light = dark) | Role |
|---|---|---|
| `--vs-map-ga-primary` | `#E09753` | close |
| `--vs-map-ga-secondary` | `#FA9C7D` | mid |
| `--vs-map-ga-tertiary` | `#FAB6A0` | far |

### Floor

Floor-level seats — third shade is reserved for ADA accessible seating (not a "far" position).

| Token | Value (light = dark) | Role |
|---|---|---|
| `--vs-map-floor-primary` | `#E08383` | close |
| `--vs-map-floor-secondary` | `#F29B9B` | mid |
| `--vs-map-floor-ada` | `#FC8383` | ADA |

### 1st Floor — Tiers 1 / 2 / 3

First-floor seating broken into three quality tiers; each tier carries a close / mid / far gradient.

| Token | Value (light = dark) | Role |
|---|---|---|
| `--vs-map-tier1-primary` | `#D95BA0` | Tier 1 · close |
| `--vs-map-tier1-secondary` | `#EB78A4` | Tier 1 · mid |
| `--vs-map-tier1-tertiary` | `#F29BBC` | Tier 1 · far |
| `--vs-map-tier2-primary` | `#D9C154` | Tier 2 · close |
| `--vs-map-tier2-secondary` | `#C1DC6B` | Tier 2 · mid |
| `--vs-map-tier2-tertiary` | `#E3D284` | Tier 2 · far |
| `--vs-map-tier3-primary` | `#5AAD58` | Tier 3 · close |
| `--vs-map-tier3-secondary` | `#37C7A0` | Tier 3 · mid |
| `--vs-map-tier3-tertiary` | `#80DAC2` | Tier 3 · far |

### Higher Floors — Tiers 4 / 5

Upper-deck seating.

| Token | Value (light = dark) | Role |
|---|---|---|
| `--vs-map-tier4-primary` | `#5690D6` | Tier 4 · close |
| `--vs-map-tier4-secondary` | `#55ADD4` | Tier 4 · mid |
| `--vs-map-tier4-tertiary` | `#82CBF4` | Tier 4 · far |
| `--vs-map-tier5-primary` | `#7082E5` | Tier 5 · close |
| `--vs-map-tier5-secondary` | `#8799FF` | Tier 5 · mid |
| `--vs-map-tier5-tertiary` | `#ABB6F4` | Tier 5 · far |

### Alt / Lawn / Zone Highlight

Outliers — outdoor and overlay treatments.

| Token | Value (light = dark) | Role |
|---|---|---|
| `--vs-map-alt-primary` | `#B99872` | Alt zone · close |
| `--vs-map-alt-secondary` | `#E0B87B` | Alt zone · mid |
| `--vs-map-alt-tertiary` | `#F3BA65` | Alt zone · far |
| `--vs-map-lawn` | `#98D36D` | Lawn / outdoor (single value) |
| `--vs-map-zone-highlight` | `#F7B4DF` | Selection / highlight overlay (single value) |

### Special cases — Zone Highlight & Lawn

- **`--vs-map-zone-highlight` (`#F7B4DF`)** — used as an overlay on top of any zone color to indicate selection or hover. Should sit at reduced opacity (e.g. 0.4) over the underlying fill so the zone's identity is still visible.
- **`--vs-map-lawn` (`#98D36D`)** — used for outdoor lawn / general-area zones (e.g. amphitheater grass). Single value — no close/mid/far gradient because lawn is a flat area without depth tiers.

---

## 2. Usage rules

### Why a separate system

Map colors are a closed set tuned for cartographic legibility — neighboring zones must remain distinguishable across hundreds of map renderings, with predictable behavior under selection, hover, and contrast variation. UI colors are a smaller semantic set tuned for component reuse and brand consistency. The two systems share zero tokens — with ONE blessed exception (Vince, July 7 2026): a map-derived slot's **no-data defensive fallback** (e.g. the seat-zone rail's `var(--vs-seat-zone, var(--vs-color-outline))`) may name a neutral UI token, because rendering without zone data is an error state, not a design state; listings always carry a zone color in practice. Mixing them anywhere else is treated as a contract violation: it dilutes the map palette's legibility budget and breaks the UI palette's semantic guarantees.

Linting rule (manual until automated): if you see `--vs-map-*` outside of map components or map-derived chrome, it's wrong.

### Permitted

- Map renders (SVG / Canvas) — fill colors for zone polygons.
- Map-derived chrome that **directly inherits** a row's seat-zone color — the Ticket Listing left rail is the canonical example. The rail is always present on every Ticket Listing row, and its color is the seat's map zone color, so it pulls from this palette. Wired via the `--vsli-tl-zone` row-level CSS custom property (default fallback: `--vs-map-tier3-secondary`) — spec: `components-list-items.md` (web package).
- Map legends, tooltips, and zone selectors that reference the rendered map.
- Documentation and reference visuals about the map system.

### Not permitted

- Any UI control (button, chip, badge, input, alert, banner, tab).
- Body text, headings, or icons not part of a map.
- Decorative backgrounds, gradients, illustrations.
- Brand expression or marketing collateral outside of map context.

If a UI need looks like it wants a map color (e.g. "I want this teal-green that matches Tier 3"), use the corresponding **UI** palette token (`--vs-color-success`, `--vs-color-accent-teal`, etc.). If no UI token covers the need, surface the gap to Vince — do not pull from the map palette.

### How shipped components wire a map color (data-driven, never hardcoded)

Every shipped consumer follows the same pattern: the component's CSS binds a **local custom property** with a neutral fallback, and the per-instance markup (production: seat-zone data) sets that property to a `--vs-map-*` token. Component CSS never names a specific zone.

| Consumer | Local custom property | Fallback (no zone data) | Spec |
|---|---|---|---|
| Ticket Listing zone rail (8px, always present) | `--vsli-tl-zone` (row-level) | `--vs-map-tier3-secondary` | `components-list-items.md` (web package) |
| Seat Listing zone rail (8px, always present) | `--vs-seat-zone` (per instance) | `--vs-color-outline` | `components-seat-listing.md` (app package) |
| Section Filters map-color dot (8×8 chip dot) | `--vs-dot-color` (per chip) | `currentColor` | `components-section-filters.md` (app package) |

```html
<!-- production data sets the property; the zone pairing is data-driven per listing -->
<a class="vs-seat-listing" style="--vs-seat-zone: var(--vs-map-tier3-primary);">…</a>
<a class="vsli vsli--tl vsli-frame" style="--vsli-tl-zone: var(--vs-map-tier1-primary);">…</a>
<span class="vs-dot" style="--vs-dot-color: var(--vs-map-tier4-primary);" aria-hidden="true"></span>
```

### New tokens & contact-sheet sync

- **Agents never mint tokens.** The map palette is a closed set — a new zone family or position is a system decision. Flag "I need X" to the parent/Vince; do not add a stop.
- **Contact-sheet sync is manual** (the bundle sync step does NOT do this): the web contact sheet mirrors the **full** palette in its inline `:root` and renders it as swatches on the Map tab; the app contact sheet mirrors a **documented subset** (`tier1/tier2/tier3/tier4/ga` primaries) for the Seat Listing rail + Section Filters dots. A new or changed token must be re-mirrored into both sheets' inline `:root`.

---

## 3. Anti-drift contract

> **Consume tokens by name only.** Never restate a resolved hex in a component spec except as a parenthetical comment.
> **MAP USE ONLY — both directions.** `--vs-map-*` outside map renders / map-derived chrome is a defect; UI components never borrow map colors, and map zones never take UI tokens. If a UI need resembles a map color, use the UI palette or surface the gap — never cross the namespace.
> **Closed set — never invent stops.** There is no `--vs-map-tier6-*`, no `--vs-map-lawn-secondary`, no `--vs-map-floor-tertiary` (the third floor shade is `ada`), and no positional variants of `zone-highlight`. Check the table; don't extrapolate.
> **Hexes and zone assignments are locked.** Changing a value or re-assigning a group is a system decision (Vince), never a build-time edit.
> **Email/marketing mode:** map tokens are excluded — they are never a tailored base; brand expression / marketing collateral outside of map context is on the Not-permitted list above.

---

## Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-04-27 | Map colors live in their own file (`map-colors.md`) and namespace (`--vs-map-*`), strictly separated from UI tokens | Vince directive: map colors are a closed cartographic system; mixing into UI dilutes both palettes |
| 2026-04-27 | Hierarchical naming `--vs-map-{group}-{position}` (Vince-confirmed) | Self-documenting; mirrors the source seating color key's group→position structure |
| 2026-04-27 | Floor row uses `ada` instead of `tertiary` for its third shade | The source seating color key labels this slot "ADA" — preserving the semantic name |
| 2026-04-27 | Lawn + Zone Highlight = single-value groups (no position suffix) | The source seating color key shows them as standalone single-value tiles — no gradient needed |
| 2026-04-27 | Ticket Listing seating-zone rail = always-present, color comes from any `--vs-map-*` token (data-driven by seat zone) | Vince clarified the rail is not a "deal" indicator — it's the seat's actual zone color from the interactive map. Wired via row-level `--vsli-tl-zone` custom property. Default fallback (when no zone is supplied) is `--vs-map-tier3-secondary`. |
