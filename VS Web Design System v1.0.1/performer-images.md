# Performer Images — shared logic (SHARED)

**Platform:** SHARED — single source of truth for web + app
**Status:** SOLIDIFIED — v1.0 (July 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Owns:** the Cloudinary URL contract · the verified performer catalog (`assets/performer-catalog.json`) · the scrape procedure · the placement sizes and variety rules. Helper: `_scripts/performer_img.py`.
**Consumed by:** every performer-image slot on both platforms — pointer table in §4.

> This file owns the LOGIC (image sourcing model, URL contract, catalog data, placement/variety rules). Platform specs own only styling and MUST point back here — a locally re-specified image contract in `web/` or `app/` is a defect.

> **Rule.** Any component that renders a performer — Marketing Card, Product Card, Performer/Production Card, Carousel, Popular-Performer / Production / Ticket-Listing List Items — prototypes with a **real** VS performer image, never a gray box or a stock placeholder. On layouts with many performer cards, pull a **varied** set (§3.2).

---

## 1. The logic (canonical) — Hybrid model: catalog-first, scrape-and-append

1. **Read the catalog first.** `performer-catalog.json` holds live-verified performers with their canonical image path. Building a card → look one up (or `pick` a varied set). Instant, no network.
2. **Miss → scrape once → append.** If the performer you need isn't listed, run the scrape procedure (§2.3), add the entry to the catalog, and it's instant forever after. The catalog grows itself. Known gaps to fill on first use are listed under `growOnDemand` in the JSON (e.g. Hip-Hop, Country, Latin, NBA, NHL — the JSON's `growOnDemand` block is the authoritative list).

Why hybrid: common prototypes cost zero network/tokens; any performer is still reachable; you pay the scrape cost only once each.

**Never invent or approximate a value from this file's data — consult the catalog, don't recall.** Asset paths, IDs, and slugs are per-performer and not guessable (§2.1).

## 2. Data contract

### 2.1 URL contract (Cloudinary)

```
https://media.vsstatic.com/image/upload/
  if_fc_gte_1/ g_auto,q_auto,c_fill,w_{W},h_{H} /   ← face detected → smart crop
  if_else/     g_center,q_auto,c_fill,w_{W},h_{H} /  ← else → center crop
  if_end/ dpr_auto,f_auto/
  {asset}                                            ← e.g. hero/event/sports/238-nfl-detroit-lions/detroit-lions-tickets-4.jpg
```

Only **`w_`/`h_`** change per placement — everything else is constant. `{asset}` is stored per performer in the catalog. So: extract the asset once, then request it at whatever size a slot needs. Rebuilding at a new size is safe (verified across sports/concert/festival). `dpr_auto` + `f_auto` handle retina and modern formats.

**`{asset}` shape:** `hero/event/{category}/{id}-{slug}/{slug}-tickets-{N}.jpg`. The `-{N}` version and exact `{slug}`/`{category}` are **per-performer and not guessable** — they must be read from the page (or the catalog). **Assets-as-is:** copy the path exactly, including quirks (`smashing-pumkins` typo, `-big-` team variants). Never hand-correct.

### 2.2 The catalog — `assets/performer-catalog.json`

Top-level keys: `version` · `updated` · `urlPattern` (the §2.1 template, machine-readable) · `placements` (the §2.4 presets) · `performers` (the verified entries) · `growOnDemand` (known gaps to append on first use).

Each performer entry is `{name, id, category, group, kind, resolve, asset}`. Sample entry (field values verbatim from the catalog; reformatted for readability):

```json
{ "name": "Detroit Lions", "id": "238", "category": "sports", "group": "NFL",
  "kind": "team", "resolve": "fetch",
  "asset": "hero/event/sports/238-nfl-detroit-lions/detroit-lions-tickets-4.jpg" }
```

Every `asset` in the catalog is live-verified at append time (§2.3 step 4) — trust it as-is; never hand-correct a stored path.

### 2.3 Scrape-and-append (on a catalog miss) — the three page types

| Type | Where the image lives | Method | Media `category` |
|---|---|---|---|
| **Sports** ("everything else") | Hero `<img data-testid="test-external-image">` in server HTML | `web_fetch` the page, copy the `src` | `sports` (incl. league: `238-nfl-detroit-lions`) |
| **Concert / Theater / Comedy** | Hero `<img>` in server HTML | `web_fetch` the page, copy the `src` | `concerts` / `theater` / `comedy` |
| **Festival** | **No hero** — page shows a headliner carousel; image is only in the DOM/data layer | Open in **Claude-in-Chrome**, grep `outerHTML` for `hero/event/…jpg` | `concerts` (festivals sit under concerts) |

Minimal-token procedure:

1. `WebSearch` **`"<name> tickets Vivid Seats"`** (`allowed_domains: vividseats.com`) → top hit is `…/<slug>/performer/<id>`.
2. **Sports / Concert / Theater / Comedy:** `web_fetch` that URL; take the hero `<img>` `src`, keep from `hero/event/…` to `.jpg`.
   **Festival:** open in Chrome and run
   `[...document.documentElement.outerHTML.matchAll(/hero\/event\/[a-z0-9\-\/]+?\.jpg/gi)]`.
3. Copy the asset path **exactly**. Append `{name,id,category,group,kind,resolve,asset}` to `performer-catalog.json`.
4. **Verify** it resolves (image-load at any size, e.g. 400×400) before relying on it.

Fallback: any page can be read in Chrome (renders JS) if a plain fetch comes back without the hero.

### 2.4 Placement sizes

Presets live in `performer-catalog.json → placements` (request size per component). Ratios drive the crop; exact px are sensible defaults — **confirm against the component spec** when wiring a specific component.

| Placement | Ratio | Component |
|---|---|---|
| `performer-hero` | 7:3 | Performer/Production page hero (wide) |
| `concert-hero` | 1:1 | Concert/artist page hero (square) |
| `carousel-hero` | 16:9 | Hero carousel slide |
| `marketing-5x4` / `marketing-4x5` | 5:4 / 4:5 | Marketing Card (landscape / portrait) |
| `product-card` | 1:1 | Product Card (confirm ratio per variant) |
| `card-large` / `card-standard` / `card-square` | 16:9 / 4:3 / 1:1 | Content / Production cards |
| `thumb` / `list-thumb` / `avatar` | 1:1 | Compact card / list photo / avatar |

### 2.5 Helper — `_scripts/performer_img.py` (offline, no network)

```
python performer_img.py resolve "taylor swift" --placement marketing-4x5   # name → URL(s)
python performer_img.py pick 8 --category sports                           # varied, no repeats
python performer_img.py pick 12 --placement thumb                          # mixed across all types
python performer_img.py build hero/event/… 800 1000                        # any asset at any size
python performer_img.py list [--category concerts] | placements
```

A `resolve` miss prints the scrape steps (§2.3); append the result and re-run.

## 3. Usage rules

### 3.1 Real images, always — via the catalog, never hardcoded

- The header **Rule** applies to every performer-rendering component on both platforms — including assembled screens and contact-sheet demos. Never a gray box or a stock placeholder.
- Keep token usage grep-able: components reference the catalog + placement names, never hardcoded Cloudinary URLs, so a system change is a one-place edit.
- Never hand-type, truncate, or "fix" an asset path — copy it exactly from the catalog (or the scraped page), quirks included (§2.1).

### 3.2 Variety (required on card-dense layouts)

When a layout renders **more than a couple** performer cards (carousels, grids, "Popular Performers", search results, a full contact-sheet demo), pull a **spread**, not near-duplicates:

- Mix **categories** and **groups** (leagues/genres) unless the context is scoped (e.g. an "NFL" rail → vary teams *within* NFL).
- **No repeats** within a single view.
- Match the prototype's intent: a music-festival mock leans concerts/festival; a sportsbook mock leans teams; a generic homepage mixes everything.

`pick` does this for you — it round-robins across variety keys so a dense page never clusters one team or genre.

## 4. Platform pointers

This concept has no styling of its own — consumers own the image slot's box, crop, and fallback styling and point back here for sourcing.

| Platform | Consuming spec (image slots) | Notes |
|---|---|---|
| Web | `components-cards.md` `(web package)` | Performer / Production card images — explicit pointer to this file |
| Web | `components-carousel.md` `(web package)` · `components-list-items.md` `(web package)` | Carousel slides · Popular-Performer / Production / Ticket-Listing rows |
| App | `components-performer-card.md` · `components-product-card.md` · `components-recent-card.md` `(app package)` | Explicit pointers — face-crop contract, only `w_`/`h_` vary per placement |
| App | `components-marketing-cards.md` · `components-list-items.md` `(app package)` | Marketing Card imagery · list photos |
| App | `screen-shop.md` · `screen-profile.md` `(app package)` | Assembled screens wire varied catalog sets |
| Both | Any new performer-image slot | Routes here from day one — never a locally forked image contract |

## 5. Anti-drift contract

> **You may change:** nothing here without Vince's explicit direction — this is the canonical source. The one sanctioned growth path is **appending** a new live-verified performer entry to `performer-catalog.json` via §2.3 (data growth, not a rule change).
> **You may NOT:** use a placeholder or stock image for a performer slot · hardcode a Cloudinary URL outside the catalog contract · hand-type, truncate, or hand-correct an `{asset}` path · vary anything but `w_`/`h_` in the URL · skip the variety rule on dense layouts.
> Platform specs restyle their image slots; they never re-specify sourcing. If a needed rule is missing, flag it — don't fork locally.
> **Email/marketing use:** performer imagery in email/marketing tailored bases resolves through this same contract (catalog + placements) per the package router's email/marketing mode — no forked image sourcing.
