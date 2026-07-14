# START HERE — VS Design System

**The entry point for anyone — including AI / LLM tools — building with this package.** Read **Usage modes** and the **Non-Negotiables** first, then **How to build**, then use the platform `00-INDEX.md` + contact sheet. This file is shared — identical in every package.

---

## Usage modes (declare before building)

- **Product UI mode (default — strict).** Build ONLY with this package's platform components. **Zero drift:** copy each spec's Reference markup as-is; change only its §7 Dynamic data slots; obey its §11 Anti-drift contract. Platforms never cross-pollinate — if this package doesn't have what you need, say so and ask; don't borrow or invent.
- **Email / marketing mode (base + tailor).** Email and marketing assets use the product design system as their BASE — start from the closest existing component (email header ⇒ web navigation tailored; footer likewise) and change minimally, staying recognizably anchored to it. **Brand alignment is ELEVATED:** `brand-guidelines.md` (voice & tone, color roles, logo, type, photography) always applies. Expand on the base with brand + project goals — never away from it.
- **Landing pages are marketing assets (Vince, July 8–9 2026).** A landing-page-specific request is classified as marketing, not product, and gets marketing creative freedom on two axes: (a) decorative techniques (gradient strokes, custom framing, expressive type moments) get a lighter "does this belong?" scope check, and (b) bespoke one-off modules/layouts MAY be composed without pre-approval — the Reuse Rule becomes a **strong default, not a hard gate**, for landing pages only. Boundaries that do NOT loosen: every value still binds a `var(--vs-*)`/`var(--t-*)` token (no raw values), brand hard rules still apply in full (gradients accents/strokes-only, WCAG AA, GT Walsheim, approved colors only, assets as-is), and existing components remain the starting point wherever they fit. Product surfaces are untouched by this rule — Product UI mode stays strict.

---

## Non-Negotiables (read first — these are HARD RULES)

1. **Reuse before invent; compose, don't restate.** If a component, token, pattern, or demo already exists, compose it — do not re-spec, restyle, or invent a local alternative. **Never hand-roll a control a base component provides** (a field is `.vs-input`; a filter is `.vs-chip`), and **never restate a base component's own states/styling — inherit them.** Choose the right primitive via the **component-selection guide** in `00-INDEX.md`. If nothing fits, stop and raise it (with options), don't silently diverge.
2. **Shared logic vs platform styling.** Cross-platform truth lives **once** in `tokens/` + `shared/*` (tokens, icons, logos, brand, **deal-score classification**, map colors). Platform component specs describe only how *this* platform renders it and **point back to the shared source — never restate or fork the logic.** A new cross-platform concept goes in `shared/` from the start.
3. **Consult the spec for data — never invent it.** Scores, tiers, labels, states, prices, fee rules come from the canonical spec, not a guess. Example: a ticket's Deal Score tier is fixed — `10.0` Fantastic (≈ one per production) · `9.0–9.9` Excellent · `8.0–8.9` Great · `7.0–7.9` Very Good · `<7.0` no badge — defined once in **`deal-score.md`**. Look it up; don't approximate ranges.
4. **Tokenize everything.** Every color/size/space/radius/elevation/motion value is a `var(--vs-*)` or `var(--t-*)` token — no raw hex or px, except a deliberate, commented, component-locked exception. Reference the highest-level token/recipe that exists so a system change is a one-place edit. (When a new token is added to `tokens/`, it must also be mirrored into the contact sheet's inline `:root` + `[data-theme="dark"]`.)
5. **Dynamic theming — never side-by-side.** One set of token names; light/dark resolve from `[data-theme]` on `<body>`. (Dark theming applies to the APP; web is light-only — Vince, July 7 2026.) Every demo renders **once** and flips with the global toggle — no paired light/dark markup, no "Light/Dark" sub-columns. (In PRODUCT UI, a subtree dark island — `data-theme="dark"` on one page region — is sanctioned; the no-side-by-side rule governs demos.) Judge dark-mode contrast against the raised surface, not the page canvas.
6. **Source-faithful — measure, don't eyeball.** Use PNGs to *see* a design and SVGs to *measure* it (exact px, at 1:1 scale anchored by a known element). Translate placement constraints into CSS math; document the geometry. Don't spec from a screenshot's approximate proportions.
7. **Spec + demo + contact sheet ship in lockstep.** Every component is a spec MD **and** a live demo in the contact sheet, kept in sync. Author in the source tree (`tokens/shared/web/app`); **never edit a bundle by hand** — bundles are generated. Re-sync after edits.
8. **Core brand constraints.** Typeface **GT Walsheim only** (weights are role-bound); type values only via `var(--t-*)`. Colors only from VS collateral (`--vs-color-*`); **Cobalt `#1C6CDC` is the primary/CTA role**, Magenta is brand/secondary. Buttons: 4px radius, solid fills, Title Case, padding in 8px steps. **WCAG AA** (text contrast ≥ 4.5:1). All spacing/sizing on the **8px grid**.
9. **Use assets as-is.** Never hand-author, truncate, recolor, or otherwise modify a real icon/logo — reference the whole asset file, or inline its **complete, unmodified** contents (every sub-path + child element like `<circle>`). Pick the glyph by **rendering the source**, not by name (e.g. `iconTicket` diagonal ≠ `iconTickets` horizontal; `iconEye` filled ≠ `iconEyeView` outlined). Inlined icons must byte-match a file in the `assets/icons/` registry. Every asset family is documented in `assets.md` — an undocumented asset is a defect.
10. **Icon style: always favor unfilled (Regular).** The glyph vocabulary follows Font Awesome Classic (registry SVGs only — no kit scripts or icon fonts). Filled (Solid) icons are reserved for the sanctioned use-cases in `icons.md` (e.g. filled selected tab states); registered filled icons in their documented use-cases need no check-in — **check in with the user before building a NEW filled asset or using a filled icon in a NEW use-case in prototypes.**

---

## How to build (workflow)

**Survey → contract → confirm → build → verify → present.**

- **Survey** the source faithfully (render PNGs, parse SVGs for exact geometry); map the element/region stack.
- **Inventory reuse-vs-new** against `00-INDEX.md`; for a multi-element build, write a short **build contract** (element list, BEM namespaces, shared-primitive interfaces, token set, spec-MD path + contact-sheet wiring point, hard rules) and confirm the plan before building.
- **Build** by composing existing primitives + the platform tokens; request new tokens centrally (never invent raw values).
- **Verify with the harness** (`_scripts/harness.py` — automated, not eyeballing), loop until clean: HTML well-formed · **no raw values** / tokens resolve to the source hexes · **inlined icons byte-match `shared/assets/`** · **no bespoke class family that duplicates a base component** · naming + namespace lint · **no side-by-side theming** · source-faithful diff.
- **Present** for a human visual pass — a passing harness is necessary, not sufficient; it can't see layout/cascade, so don't claim visual correctness.

---

## Where things live

- **`tokens/`** — design tokens: color, type (`--t-*` + `vs-type-tokens.css`), shape/radius, spacing, elevation, z-index, motion, state, and **map colors** (`--vs-map-*`, seating-map use only).
- **Shared logic + brand + assets** — **`deal-score.md`** (score→tier classification), `icons.md`, `logos.md`, `brand-guidelines.md`, **`performer-images.md`** (real performer imagery, catalog-first), **`assets.md`** (assets index), `assets/`.
- **`00-INDEX.md`** — the platform's component catalog + selection guide + composition/reuse map. Start here to find the right element.
- **The contact sheet** — `vs-web-contact-sheet.html` (web package) / `vs-app-contact-sheet.html` (app package) — every component rendered live; copy a component's **Markup** + **Reference CSS** blocks to use it.
- **`_scripts/`** — `performer_img.py` (resolve/pick/build real performer images) + `harness.py` (self-verification).

## Single sources of truth (never restate or fork)

| Concern | Source of truth |
|---|---|
| Design tokens (color/type/shape/space/elevation/motion/state) | `tokens/*` |
| Deal Score score→tier + frequency | `shared/deal-score.md` (platform styling: badge/tag specs) |
| Icons · logos · brand voice/color | `shared/icons.md` · `shared/logos.md` · `shared/brand-guidelines.md` |
| Performer imagery (catalog + URL contract + variety rule) | `shared/performer-images.md` + `assets/performer-catalog.json` |
| Asset inventory (what each assets/ family is, how to use it) | `shared/assets.md` |
| Seating-map colors | `tokens/map-colors.md` (`--vs-map-*`, map use only) |
