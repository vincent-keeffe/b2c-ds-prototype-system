# Assets Index (SHARED)

**Platform:** SHARED · **Status:** v1.0 — July 6 2026 (Phase 2)
**Rule (Vince, July 6 2026):** every asset family under `assets/` is documented here — what it is and how to use it. A new asset family dropped into a package (e.g. more seatview images) gets an entry ON ARRIVAL; an undocumented asset is a defect. Assets are used **as-is** — never hand-typed, truncated, recolored, stretched, or partially inlined.

---

## `assets/icons/` — the icon registry (48 SVGs)

Single-color `currentColor` SVGs, named `icon{PascalCase}.svg`; filled (Solid) selected-state variants suffix `Filled`. **The ONLY icon path in every mode** — governing spec: `icons.md` (style & sourcing rules, tiers/viewBoxes, naming, registration procedure, Regular-over-Solid policy). Use by inlining the complete file contents; the harness byte-matches inlined paths against this folder. Note: `iconShieldCheck.svg` (July 9 2026) is the icon-scale Buyer Guarantee glyph — guarantee claims pair with the SHIELD family, never a checkmark (`logos.md` §1.4).

## `assets/logos/` — brand marks

Canonical SVGs (`logo-mark.svg`, `logo-wordmark.svg`, `buyer-guarantee-seal.svg`) + production raster/EPS variants in subfolders (Brandmark, Logo, Logo White, Monochromatic Dark/Light, Wordmark, Wordmark White) + partner marks (`mlb-logo.svg` — Marketplace sheet). Governing spec: `logos.md` (variant selection, minimum sizes, clear space, don'ts). Never re-typeset the wordmark or recolor the brandmark.

## `assets/images/` — illustrative + venue imagery

| File | What it is | How to use |
|---|---|---|
| `seatmap-stadium.svg` | Source stadium seating map | Embedded **as-is** on the Production Page screen (`screen-production-page.md` — app package); systematized zone colors stay `--vs-map-*` |
| `seatview-upperbox-322.jpg` · `UpperBox322_322.jpeg` | **Seatview photos** — the view from a section | Seat Listing 90×90 media slot (`components-seat-listing.md` — app package), `alt="View from {section}"`, `object-fit: cover`. Never substitute a performer image. New seatview drops: same naming intent (`seatview-{section}`), add a row here |
| `chicago-bears-big-tickets-4.jpg` | Sample event/performer photo (catalog-contract format) | Demo fills where a rail/list thumb needs a local file; production imagery resolves via `performer-images.md` |

## `assets/fonts/` — GT Walsheim webfonts (added July 7 2026, Vince)

The four role-bound system weights as woff2: `GT-Walsheim-{Regular,Medium,Bold,Black}.woff2` (400 · 500 · 700 · 900). Load via `tokens/vs-fonts.css` (`@font-face`, dual-src for both package layouts, `font-display: swap`); the contact sheets carry the same rules inline. No obliques/condensed cuts ship — product UI is GT Walsheim upright only, weight is role-bound (`typography.md`). Internal Vivid Seats collateral — do not redistribute outside VS projects.

## `assets/lottie/` — motion assets

`loading-maps-light.json` + `loading-maps-dark.json` — the branded map-loading animation (dark = one-fill swap). Consumed by the loading spec (`components-loading.md` — app package): Lottie in the RN app, CSS `.vs-triloader` fallback in the contact sheet.

## `assets/performer-catalog.json` — verified performer-image catalog

39 verified performers, every event type; Cloudinary URL contract (only `w_`/`h_` vary). Governing spec: `performer-images.md` (catalog-first, scrape-and-append on a miss, variety rule). Helper: `_scripts/performer_img.py` (`resolve` / `pick` / `build`). Never hardcode a Cloudinary URL outside this contract.

## `asset-examples/` — reference outputs

Real performer JPGs (e.g. `taylor-swift-tickets-12.jpg`) demonstrating the catalog contract's output format. Reference only — production slots resolve through the catalog, not these files.
