# Rewards Stat (App)

**Platform:** APP · **Category:** Containment · compact stat tile (Rewards summary)
**Status:** SOLIDIFIED — v1.0 (July 1 2026, Profile screen) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Cards & Lists → Rewards Stat (also composed into Screens → Profile, "Your Rewards")
**Composes:** — (semantic tokens only; no sub-components) · **Composed by:** Profile screen (`screen-profile.md`) — 2-up "Your Rewards" grid

> A small **recessed tile** that presents one labelled value: an overline label + a bold value, with an optional inline sub (e.g. an expiry). Used in pairs in the Profile "Your Rewards" summary — **Current Level / Super Fan** and **Credit Earned / $100.23 · Exp 12/4/23**. It is **not** the notice Card (icon + title + body, `components-card.md`), the Checkout Card (tap-to-edit row, `components-checkout-card.md`), or the Order Card (tag header + thumbnail, `components-order-card.md`) — it is the simplest of the tiles: overline + value, no icon, no chevron.

---

## 1. Purpose & where used

Presents one labelled account stat at a glance. Ships in the Profile screen's "Your Rewards" summary (`screen-profile.md`), laid two side by side in a 2-column grid above the tier Progress Bar. Static, non-interactive display — the tile shows data, it doesn't act on it.

## 2. Anatomy

```
┌───────────────────────────┐  ← surface-container · radius-sm (8) · pad 12
│ CURRENT LEVEL             │    __overline — detail caps bold · on-surface-2
│ Super Fan                 │    __value — subhead bold · on-surface
└───────────────────────────┘
┌───────────────────────────┐
│ CREDIT EARNED             │
│ $100.23  Exp 12/4/23      │    __value + inline __sub (detail · on-surface-3)
└───────────────────────────┘
```

| Part | Class | Role |
|---|---|---|
| Tile | `.vs-rewards-stat` | Recessed `surface-container` tile, radius `--vs-radius-sm` (8), padding `--vs-space-md` (12). |
| Overline | `.vs-rewards-stat__overline` | Label — `--t-detail` bold + caps, `--vs-color-on-surface-2`. |
| Value row | `.vs-rewards-stat__value-row` | Baseline flex row holding the value + optional sub. |
| Value | `.vs-rewards-stat__value` | The stat — `--t-subhead` bold (18/700), `--vs-color-on-surface`. |
| Sub | `.vs-rewards-stat__sub` | Optional inline note (e.g. "Exp 12/4/23") — `--t-detail`, `--vs-color-on-surface-3`. |

## 3. Dimensions & tokens

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Fill | `--vs-color-surface-container` | `#EFEFF6` · `#242947` | source measured `#04092C @ 10%` (light) / `#242947` (dark) — light `#EFEFF6` ≈ the translucent tint; dark exact |
| Radius | `--vs-radius-sm` | 8 · 8 | measured rx **8** |
| Padding | `--vs-space-md` | 12 · 12 | measured ~12 |
| Tile column gap (internal) | `--vs-space-2xs` | 2 · 2 | overline → value-row |
| Value-row gap | `--vs-space-xs` | 4 · 4 | value → sub, baseline-aligned |
| Width | fluid — fills its grid column | — | measured ~**168 × 70** in the 2-up Profile grid (16px gutters, ~8px between tiles) |
| Overline type | `--t-detail-size` + `--t-detail-w-bold` + `--t-detail-caps-{ls,lh,tt}` | 12px · 700 · uppercase | measured cap ~8.4 ≈ 12px caps |
| Overline ink | `--vs-color-on-surface-2` | `#474B5E` · `white @ 70%` | measured `#474B5E` |
| Value type | `--t-subhead-size` + `--t-subhead-w-bold` + `--t-subhead-lh` | 18px · 700 | measured bold ≈ 18px |
| Value ink | `--vs-color-on-surface` | `#04092C` · `#FFFFFF` | measured `#04092C` / white |
| Sub type | `--t-detail-size` + `--t-detail-w` | 12px · 400 | measured ~12px |
| Sub ink | `--vs-color-on-surface-3` | `#717488` · `white @ 50%` | measured `#717488` |

**No new tokens.** Every value resolves to an existing semantic token; there are no component-locked exceptions.

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Value only (default) | `vs-rewards-stat` | — | the stat is self-explanatory (e.g. "Current Level / Super Fan") |
| Value + inline sub | `vs-rewards-stat` + `__sub` span | adds a muted inline note after the value | the value needs a qualifier (e.g. an expiry: "$100.23 · Exp 12/4/23") |

No size, color, or state modifiers exist. The 2-up arrangement is a **consuming-layout** concern (a 2-column grid — see §9's `.vs-rewards-stat-grid` demo helper), not a variant of the tile.

## 5. States

Static, non-interactive tile — no tap, no hover/press, no disabled. Renders once; light/dark resolve via `[data-theme]` (Approach A) — no theme-specific markup. If a stat becomes a link (e.g. tapping "Credit Earned" opens detail), wrap it in an `<a>` and add a focus outline — not needed for the Profile summary.

## 6. Rules — do / don't

- Values (tier name, credit amount, expiry) are **page data** — never fabricated.
- Semantic tokens only — type / color / shape all resolve to `--t-*` / `--vs-*`; no raw values.
- The tier name renders in neutral `--vs-color-on-surface` — the tile is **never tier-colored**. Tier→color expression belongs to the App Bar rewards pill (`components-app-bar.md`) and the tier Progress Bar (`components-progress-bar.md`); this tile stays neutral next to them.
- The consuming layout owns the grid: two tiles side by side in a 2-column grid (the Profile "Your Rewards" summary).
- **When NOT to use this:** icon + title + body notice → Card (`components-card.md`); tap-to-edit summary row → Checkout Card (`components-checkout-card.md`); order status with tag header + thumbnail → Order Card (`components-order-card.md`); tier progress itself → Progress Bar (`components-progress-bar.md`).
- Platform boundary: this spec is app-only; no web equivalent exists.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Overline label | Short noun-phrase label ("Current Level", "Credit Earned") | Screen copy — fixed per placement | *(not established — see note)* | Required — never render a tile without its label |
| Value | Tier name or currency amount ("Super Fan", "$100.23") | Rewards account data, verbatim. Tier vocabulary + tier→color mapping owned by `components-progress-bar.md` ("The four tiers"); the App Bar rewards pill (`components-app-bar.md`) shares the same mapping. Rendered here in neutral on-surface ink, never tier-colored | *(not established — see note)* | Required — the value is the tile's reason to exist |
| Sub | Optional inline qualifier ("Exp 12/4/23") | Rewards account data, verbatim | *(not established — see note)* | Omit the `__sub` span entirely when there is no qualifier |

Everything else — tile shape, fill, type ramp, inks — NEVER varies with data. No imagery.

> Truncation/overflow behavior for long values is not established by the source spec or shipped demo (both show short strings) — flagged as an open finding, not invented here.

## 8. Copy & voice

- **Overline label:** authored in Title Case in markup ("Current Level"); rendered uppercase by CSS (`--t-detail-caps-tt`) — never hand-type caps.
- **Value / sub:** account data verbatim ("Super Fan", "$100.23", "Exp 12/4/23") — data display, not marketing copy; never rounded, embellished, or fabricated.
- Labels are plain, In-the-Know noun phrases per `shared/brand-guidelines.md` Voice & Tone — informative, zero salesmanship.

## 9. Reference markup & CSS

```html
<!-- Variant: value only (Current Level) -->
<div class="vs-rewards-stat">
  <span class="vs-rewards-stat__overline">Current Level</span>
  <span class="vs-rewards-stat__value-row">
    <span class="vs-rewards-stat__value">Super Fan</span>
  </span>
</div>

<!-- Variant: value + inline sub (Credit Earned) -->
<div class="vs-rewards-stat">
  <span class="vs-rewards-stat__overline">Credit Earned</span>
  <span class="vs-rewards-stat__value-row">
    <span class="vs-rewards-stat__value">$100.23</span>
    <span class="vs-rewards-stat__sub">Exp 12/4/23</span>
  </span>
</div>
```

Lay two side by side in a 2-column grid (the Profile "Your Rewards" summary). The contact-sheet demo helper:

```html
<div class="vs-rewards-stat-grid">
  <!-- two .vs-rewards-stat tiles -->
</div>
```

```css
.vs-rewards-stat {
  box-sizing: border-box;
  display: flex; flex-direction: column; gap: var(--vs-space-2xs);   /* 2 */
  padding: var(--vs-space-md);                    /* 12 */
  border-radius: var(--vs-radius-sm);             /* 8 */
  background: var(--vs-color-surface-container);  /* #EFEFF6 / #242947 */
}
.vs-rewards-stat__overline {
  font-size: var(--t-detail-size);                /* 12 */
  font-weight: var(--t-detail-w-bold);            /* 700 */
  letter-spacing: var(--t-detail-caps-ls);
  line-height: var(--t-detail-caps-lh);
  text-transform: var(--t-detail-caps-tt);        /* uppercase */
  color: var(--vs-color-on-surface-2);
}
.vs-rewards-stat__value-row { display: flex; align-items: baseline; gap: var(--vs-space-xs); }  /* 4 */
.vs-rewards-stat__value {
  font-size: var(--t-subhead-size);               /* 18 */
  font-weight: var(--t-subhead-w-bold);           /* 700 */
  line-height: var(--t-subhead-lh);
  color: var(--vs-color-on-surface);
}
.vs-rewards-stat__sub {
  font-size: var(--t-detail-size);                /* 12 */
  font-weight: var(--t-detail-w);
  color: var(--vs-color-on-surface-3);
}
/* Dark values resolve via [data-theme="dark"] — no theme-specific color here. */

/* Consuming-layout helper (contact-sheet demo) — two tiles side by side */
.vs-rewards-stat-grid { display: grid; grid-template-columns: 1fr 1fr; gap: var(--vs-space-sm); }  /* 8 */
```

## 10. Accessibility

- Non-interactive — no tap target requirements. If a stat becomes a link, wrap it in an `<a>` and add a focus outline (§5).
- Overline + value are read in order; the sub is supplementary.
- Theme: renders once; light/dark via `[data-theme]`. Dark contrast judged against the tile's own `#242947` fill (a raised container above `--vs-color-surface` `#101435`).

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (label, value, sub — real account data only), and variant selection from §4 (with or without `__sub`).
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.
