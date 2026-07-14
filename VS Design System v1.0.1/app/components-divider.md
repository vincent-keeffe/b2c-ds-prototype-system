# Divider (App)

**Platform:** APP · **Category:** Components (primitive)
**Status:** SOLIDIFIED — v2.0 (June 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Cards & Lists → Divider *(canonical home may move to Foundations in a later tidy pass)*
**Composes:** — (primitive) · **Composed by:** List Items (all row variants), List Section, section breaks

> A 1px rule that separates content within a surface. It is NOT a border utility — component borders bind their own outline tokens; the Divider is a standalone separator element. Full-bleed only (no inset variant).

---

## 1. Purpose & where used

Separates stacked List Item rows (full-bleed, between every row), breaks content regions on a surface, and rules columns inside a flex row (`--vertical`, e.g. a date column). Built before List Items — the rows depend on it.

## 2. Anatomy

```
────────────────────────────────────   .vs-divider          horizontal (default), spans 100%
│
│   .vs-divider--vertical               1px wide, stretches to row height (align-self: stretch)
│
```

No label, no padding of its own — **the consuming layout owns all spacing around it.**

## 3. Dimensions & tokens

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Color | `--vs-color-outline` | `#D3D3DC` (gray-200) · `white @ 30%` (`#FFFFFF4C`) | theme-resolved (Approach A) |
| Thickness | `1px` /* component-locked */ | — | source line is `height: 1` |
| Width (horizontal) | `100%` | — | edge-to-edge |
| Margin | `0` | — | spacing is owned by the layout, never the divider |
| Flex behavior | `flex: 0 0 auto` | — | never grows/shrinks in a flex stack |

No spacing, radius, type, or motion tokens — no padding, no corner, no animation.

> **Dark color decision (Vince, June 3 2026).** The source drew the dark divider as solid `#474B5E` (gray-500). We bind to the semantic `--vs-color-outline` (→ white @ 30% dark) — the system's deliberate alpha-on-white dark-border treatment. One rule for every app divider; the source `#474B5E` is intentionally **not** matched.

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Horizontal (default) | `vs-divider` | — | between stacked rows / content regions |
| Vertical | `vs-divider--vertical` | `width:1px; height:auto; align-self:stretch` | 1px column separator inside a flex row |

Full-bleed only (Vince, June 3 2026) — the `--inset`/`--inset-media` variants were dropped; do not reintroduce.

## 5. States

Static — no interactive states, no hover/press, no theme-specific markup (color flips via `[data-theme]`).

## 6. Rules — do / don't

- Spacing around a divider belongs to the consuming layout — never add margin/padding to the divider itself.
- Between List Item rows: full-bleed, one per boundary, decorative (`aria-hidden="true"`).
- **When NOT to use:** a component's own edge/border (bind that component's outline token instead); or as the only signal of structure.

## 7. Dynamic data slots

Static component — no data slots.

## 8. Copy & voice

No text slots.

## 9. Reference markup & CSS

```html
<hr class="vs-divider">                                           <!-- full-bleed horizontal -->
<span class="vs-divider vs-divider--vertical" role="separator" aria-orientation="vertical"></span>
```

> Use `<hr>` for a semantic horizontal rule. Between flex children a `<span role="separator">` is acceptable; mark it `aria-hidden="true"` when decorative (e.g. between List Item rows).

```css
.vs-divider {
  border: 0; margin: 0;
  height: 1px; width: 100%;
  background: var(--vs-color-outline);   /* #D3D3DC light · white@30% dark */
  flex: 0 0 auto;
}
.vs-divider--vertical {
  width: 1px; height: auto;
  align-self: stretch;                   /* fills the flex row's cross height */
  margin: 0;
}
```

## 10. Accessibility

- Meaningful section break → `<hr>` (implicit `role="separator"`). Purely decorative dividers → `aria-hidden="true"`.
- A divider reinforces grouping; it is never the **only** signal of structure.

## 11. Anti-drift contract

> **You may change:** orientation (default vs `--vertical`) per §4.
> **You may NOT change:** color binding, thickness, class names, or add margins/inset variants — unless the task input directly specifies it.
> **Email/marketing use:** may serve as a tailored base per the package router's email/marketing mode.

---

## Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-06-03 | Built Divider **before** List Items | Vince directive — rows stack separated by full-bleed dividers; hard dependency. |
| 2026-06-03 | Dark divider binds `--vs-color-outline` (→ white@30%), **not** source `#474B5E` | System alpha-on-white dark-border treatment; one rule for all app dividers; don't bind to a text-role token. |
| 2026-06-03 | **Full-bleed only** — dropped `--inset-media` then `--inset` | Inset variants read as odd cut-offs. Only full-bleed (+ `--vertical`) remain. |
