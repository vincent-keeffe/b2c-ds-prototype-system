# START HERE — VS Design System v1.0.1 (July 9 2026 · combined package: Web + App)

**Read this file before opening anything else.** This package carries BOTH Vivid Seats product design systems — `web/` and `app/` — plus the shared truth they build on (`tokens/`, `shared/`) and the scripts they run (`_scripts/`). Everything you need is inside this folder.

---

## 1. Declare your usage mode before building

### Product UI mode (default — strict)

You are prototyping or building product UI (screens, components, flows).

1. **Determine the platform from the task/codebase**: mobile app (React Native, iOS/Android screens) → use `app/` ONLY; website (desktop/responsive web) → use `web/` ONLY.
2. **Never cross-pollinate.** Web components never appear in App work and vice versa — even when one platform lacks an equivalent. If the platform you're on doesn't have what you need, say so and ask; don't borrow from the other platform and don't invent.
3. **Zero drift.** Use each spec's Reference markup as-is; change only the content in its §7 Dynamic data slots; bind only `var(--vs-*)` / `var(--t-*)` tokens; obey each spec's §11 Anti-drift contract. Adjustments happen only when the task input directly specifies them.

### Email / marketing mode (base + tailor)

You are prototyping an email or marketing asset (not bound to product UI, but anchored to it).

1. You MAY draw from both `web/` and `app/`. The product design system is always the **base**: start from the closest existing component and tailor it minimally — an email header starts from the web navigation bar; an email footer starts from the web footer. Stay recognizably anchored to the base; don't change much.
2. **Brand alignment is ELEVATED here.** `shared/brand-guidelines.md` (voice & tone, color roles, logo rules, type, photography) always applies and outranks convenience. Expand on the base with brand + project goals in mind — never away from it.
3. Icons, logos, type, and color tokens still come from this package — same assets, same tokens, minor layout tailoring only.
4. **Landing pages are marketing assets (Vince, July 8–9 2026).** A landing-page-specific request runs in this mode with extra creative freedom: decorative techniques (gradient strokes, custom framing, expressive type) get a lighter scope check, and bespoke one-off tokenized modules may be composed without pre-approval — the Reuse Rule is a strong default, not a hard gate, for landing pages. Tokenization, brand hard rules (gradients accents/strokes-only, WCAG AA, GT Walsheim, approved colors, assets as-is), and component-first composition still apply in full. Product UI mode is unaffected.

## 2. Reading order

1. This file → 2. `shared/00-START-HERE.md` (the non-negotiables + build workflow) → 3. your platform's `00-INDEX.md` (`web/00-INDEX.md` or `app/00-INDEX.md` — component catalog + selection guide) → 4. `tokens/` for any value → 5. the component spec(s) for your task.

## 3. Non-negotiables digest (full list in `shared/00-START-HERE.md`)

GT Walsheim only · every value a `var(--t-*)`/`var(--vs-*)` token · WCAG AA (dark contrast judged on the raised surface) · 8px grid · Cobalt `#1C6CDC` = primary/CTA, Magenta = brand/secondary · buttons 4px radius, solid, Title Case · gradients accents-only · assets as-is (never hand-typed, truncated, or recolored) · scores/tiers from `shared/deal-score.md`, never invented · real performer imagery via `shared/performer-images.md` (catalog-first) · **icons: registry SVGs from `shared/assets/icons/` only — always favor unfilled (Regular); registered filled icons in their documented use-cases are fine; check in with the user before building a NEW filled asset or using a filled icon in a new use-case** (`shared/icons.md`).

## 4. What's in this package

| Folder | Contents |
|---|---|
| `tokens/` | Color, type (`vs-type-tokens.css` = source of truth), fonts (`vs-fonts.css` — GT Walsheim @font-face), shape, spacing, elevation + z-index, motion, state, map colors (`--vs-map-*`, seating-map ONLY) |
| `shared/` | Cross-platform logic + brand: deal-score, icons, logos, brand-guidelines, performer-images, `assets.md` (assets index), `assets/` (icons · logos · **fonts** · images · lottie · performer catalog) |
| `web/` | 13 web component specs + `vs-web-contact-sheet.html` (live demos) + `00-INDEX.md` |
| `app/` | 34 app component specs + 5 assembled screens + `vs-app-contact-sheet.html` + `00-INDEX.md` |
| `_scripts/` | `performer_img.py` (real performer images: resolve/pick/build) · `harness.py` (self-verification) |

## 5. Self-verification (run before presenting)

From `_scripts/`: `python3 harness.py web` and/or `python3 harness.py app` — checks HTML well-formedness, token resolution, no raw values, icon byte-match against the registry, no side-by-side theming, no bespoke duplicates of base components. A clean harness is necessary, not sufficient — a human visual pass still decides.
