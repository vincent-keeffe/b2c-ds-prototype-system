# START HERE — Vivid Seats Design System v1.0.1 (distribution root · July 9 2026)

**Read this file before opening any folder below it.** This directory carries the Vivid Seats Design System packages. It is meant to sit inside a project folder (Claude Cowork, Claude Code, or similar), next to whatever project uses the design system.

You may find **all three** packages here, or **only one** — each package is fully self-contained. Nothing below requires a sibling folder to exist.

---

## 1. What's in this directory

```
<your project>/
└── (this directory)
    ├── 00-START-HERE.md                  ← you are here
    ├── VS Design System v1.0.1/            ← COMBINED package (Web + App + shared truth)
    │   ├── 00-START-HERE.md              ← package router: usage modes + platform rules
    │   ├── tokens/                       ← color, type, shape, spacing, elevation, motion, state, map colors
    │   ├── shared/                       ← brand, icons, logos, deal-score, performer imagery, assets/
    │   ├── web/                          ← 13 web component specs + 00-INDEX.md + vs-web-contact-sheet.html
    │   ├── app/                          ← 34 app component specs + 5 screens + 00-INDEX.md + vs-app-contact-sheet.html
    │   └── _scripts/                     ← harness.py (self-verification) · performer_img.py (real imagery)
    ├── VS Web Design System v1.0.1/        ← WEB-ONLY bundle (flat)
    │   ├── 00-START-HERE.md              ← non-negotiables + build workflow (read in full)
    │   ├── 00-INDEX.md                   ← component catalog + selection guide
    │   ├── *.md                          ← tokens + shared + 13 web component specs, all at root
    │   ├── vs-web-contact-sheet.html     ← every component rendered live (copy Markup + Reference CSS)
    │   ├── assets/ · asset-examples/     ← icons, logos, fonts, images, lottie, performer catalog
    │   └── _scripts/                     ← harness.py · performer_img.py
    └── VS App Design System v1.0.1/        ← APP-ONLY bundle (flat)
        ├── 00-START-HERE.md              ← non-negotiables + build workflow (read in full)
        ├── 00-INDEX.md                   ← component catalog + selection guide
        ├── *.md                          ← tokens + shared + 34 app specs + 5 screen specs, all at root
        ├── vs-app-contact-sheet.html     ← every component rendered live (copy Markup + Reference CSS)
        ├── assets/ · asset-examples/     ← icons, logos, fonts, images, lottie, performer catalog
        └── _scripts/                     ← harness.py · performer_img.py
```

The two platform bundles are **generated flat copies** of the combined package (`tokens/* + shared/* +` that platform's specs). The same file in two packages is byte-identical — there is one source of truth, published three ways.

## 2. Pick exactly ONE package per task

| Your task | Use |
|---|---|
| **Mobile app UI** (React Native, iOS/Android screens) | `VS App Design System v1.0.1/` — or `app/` inside the combined package |
| **Website UI** (desktop / responsive web) | `VS Web Design System v1.0.1/` — or `web/` inside the combined package |
| **Email / marketing asset**, or a task spanning both platforms | `VS Design System v1.0.1/` (combined) — its own `00-START-HERE.md` governs how the two platforms may be drawn on |

Rules that come with the choice (from the package routers — read them for the full statement):

- **Never cross-pollinate platforms.** Web components never appear in App work and vice versa — even when one platform lacks an equivalent. If your platform doesn't have what you need, say so and ask; don't borrow from the other platform and don't invent.
- **Read from one package only.** If multiple packages are present, don't mix files across them mid-task — the content is duplicated by design, and one consistent corpus is the point.
- **Declare your usage mode before building** (defined in each package's `00-START-HERE.md`): **Product UI mode** (default — strict, zero drift) or **Email / marketing mode** (base + tailor, brand alignment elevated).

## 3. Reading order inside your chosen package

1. The package's own `00-START-HERE.md` — usage modes, the ten Non-Negotiables, and the build workflow (survey → contract → confirm → build → verify → present). **This is the rulebook; nothing in this file replaces it.**
2. `00-INDEX.md` (in the bundle root, or `web/00-INDEX.md` / `app/00-INDEX.md` in the combined package) — component catalog + component-selection guide. Start here to find the right element.
3. Token files for any value — every color/size/space/radius/elevation/motion value is a `var(--vs-*)` or `var(--t-*)` token; `vs-type-tokens.css` is the source of truth for type.
4. The component spec(s) for your task, alongside the contact sheet (`vs-web-contact-sheet.html` / `vs-app-contact-sheet.html`) — copy a component's **Markup** and **Reference CSS** blocks to use it.

## 4. Usage rules — digest (the full ten live in each package's `00-START-HERE.md`)

GT Walsheim only · every value a `var(--t-*)`/`var(--vs-*)` token · WCAG AA (dark contrast judged on the raised surface) · 8px grid · Cobalt `#1C6CDC` = primary/CTA, Magenta = brand/secondary · buttons 4px radius, solid, Title Case · gradients accents-only · assets as-is (never hand-typed, truncated, or recolored) · scores/tiers from `deal-score.md`, never invented · real performer imagery via `performer-images.md` (catalog-first) · icons: registry SVGs only, always favor unfilled (Regular) — check in before building a new filled asset or using a filled icon in a new use-case · zero drift in Product UI mode: copy each spec's Reference markup as-is, change only its §7 Dynamic data slots, obey its §11 Anti-drift contract.

## 5. Self-verification (run before presenting)

From your package's `_scripts/`: `python3 harness.py web` or `python3 harness.py app`. It checks HTML well-formedness, token resolution, no raw values, icon byte-match against the registry, no side-by-side theming, and no bespoke duplicates of base components. **A clean harness is necessary, not sufficient — a human visual pass still decides.**

## 6. These packages are published snapshots — don't edit them

Specs and bundles are generated from a source-of-truth repo and published here. Never edit a package in place — hand-edits are overwritten on the next publish and drift from the system. Missing component, token that doesn't fit, or suspected defect → stop and raise it to the design system owner (Vince Keeffe, vincent.keeffe@vividseats.com) with options; don't silently diverge.
