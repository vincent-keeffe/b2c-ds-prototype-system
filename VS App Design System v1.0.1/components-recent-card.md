# Recently Viewed (App)

**Platform:** APP · **Category:** Containment + Layout composition — Shop homepage two-rail widget
**Status:** SOLIDIFIED — v1.0 (July 1 2026, Shop screen) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → **Cards & Lists** → Recently Viewed specimen + the assembled "Shop — Full Screen" (**Screens** tab)
**Composes:** `.vs-rail` scroll primitive, `--snap` modifier + the `[hidden]`-swap rule (`components-rail.md`) · List-Section large header + ‹ › nav buttons (`components-list-items.md`) · Deal Score tag `.vs-tag-deal*` (`components-tags-chips.md`) · real performer imagery (`performer-images.md`)
**Composed by:** Shop screen (`screen-shop.md`) — the Recently Viewed band
**Shared logic:** score→tier classification → `shared/deal-score.md` · performer-imagery sourcing → `shared/performer-images.md`; styling → this file
**Runtime:** React Native (iOS + Android) / mobile web (touch)

> A **coordinated two-rail carousel** that sits inside a recessed panel on the Shop homepage. It resurfaces the performer/events a user recently looked at, paired with the specific listings they viewed. The **top rail** cycles the recently-viewed **performers** (each a header card: event image + title + date·time + venue); the **bottom rail** shows the **production listings** for whichever performer is focused (each a footer card: ticket type + counts + a canonical **Deal Score** + fees + price). The two rails are **linked** — advancing the performer (via the ‹ › nav buttons or press-drag) swaps the listing rail to that performer's listings.
>
> It is **not** the Order Card (My Tickets, tag-header + thumbnail — `components-order-card.md`) nor the Seat Listing (Production Page, zone-rail + seatview — `components-seat-listing.md`). It is a **composition** of existing primitives — the List-Section header + nav buttons, the `.vs-rail` scroll primitive, the Deal Score tag — plus two small, widget-local sub-cards. It never restates any of the primitives it composes.

---

## 1. Purpose & where used

Resurfaces recent browsing on the Shop homepage so a user can jump straight back into a purchase: the performers they viewed (index, top rail) paired with the exact listings they opened (detail, bottom rail). One placement — the Recently Viewed band of the Shop screen (`screen-shop.md`), inside the screen's 16px gutter. It is the **one rail section with arrow chrome**: every other app rail is press-drag only (`components-rail.md` documents this as the Recently-Viewed exception). The most complex of the Shop widgets.

## 2. Anatomy

```
╔═══════════════════════════════════════════════════════════════╗  ← .vs-recently-viewed  (recessed PANEL)
║                                                                 ║     bg surface-container · radius-sm (8) · 16px screen inset
║  Recently Viewed                                    ‹ ›  ‹ ›    ║  ← .vs-list-section__header--lg + .vs-list-section__nav
║                                                       (40px)    ║     (title 20 bold · two 40px nav circles, NOT a See-All)
║                                                                 ║
║  ┌──────────────────────────────────────────────────┐ ┌────┐  ║  ← TOP RAIL  (.vs-rail, aria "Recently viewed performers")
║  │ ▓▓▓▓▓  Lupe Fiasco                                 │ │next│  ║     items = .vs-recent-perf  (drag + arrows cycle focus)
║  │ ▓img▓  Thu Jun 11 • 7:00 PM   ← date = Indigo      │ │perf│  ║       header card: 93px tall · surface · radius-sm
║  │ ▓▓▓▓▓  Salt Shed, Chicago, IL ← venue on-surface-2 │ │ …  │  ║       image = 93×93, rounded LEFT, flush left edge
║  └──────────────────────────────────────────────────┘ └────┘  ║       orphan peek of the next performer clips at right
║                                                                 ║
║  ┌──────────────────────────────────────────────────┐ ┌────┐  ║  ← BOTTOM RAIL (.vs-rail, aria "…listings")
║  │ General Admission            10.0 Fantastic ◄tag   │ │next│  ║     items = .vs-recent-listing  (drag)
║  │ 2 tickets                     Fees Incl.           │ │list│  ║       footer card: 77px tall · surface · radius-sm
║  │ Viewed  ← on-surface-3 dim    $113 ea  ◄price      │ │ …  │  ║       LEFT: type/count/Viewed · RIGHT: tag/fees/price
║  └──────────────────────────────────────────────────┘ └────┘  ║       listings are KEYED to the focused performer
╚═══════════════════════════════════════════════════════════════╝
   ↑ 12px gap between the two rails; the panel wraps both
```

| Part | Class | Role |
|---|---|---|
| **Panel** | `.vs-recently-viewed` | Recessed container. `--vs-color-surface-container` (`#EFEFF6` light / `#242947` dark), `--vs-radius-sm` (8). Holds the header + both rails; sits inside the screen's 16px inset. |
| **Header** | reuse `.vs-list-section__header--lg` | "Recently Viewed" (20px Title-Case bold, `on-surface`) + the nav-button group (right). **No See-All link** — this section navigates by arrows. |
| **Nav group** | reuse `.vs-list-section__nav` + two `.vs-list-section__navbtn` | Prev / Next 40px circles (‹ ›). On the recessed panel they get `.vs-list-section__navbtn--onpanel` (see the nav-button note, §5). They **programmatically scroll the top (performer) rail** and, in production, drive the linkage. |
| **Performer rail** | reuse `.vs-rail` | Top rail. Items = `.vs-recent-perf`. Press-drag + the nav buttons cycle it; orphan peek of the next performer shows at the right edge. |
| **Performer card** | `.vs-recent-perf` **(NEW)** | One recently-viewed event: event image (left) + title + date·time + venue. The **focused** card is what the listing rail keys to. |
| **Listing rail** | reuse `.vs-rail` | Bottom rail. Items = `.vs-recent-listing`. Press-drag. Swaps to the focused performer's listings. |
| **Listing card** | `.vs-recent-listing` **(NEW)** | One viewed listing for the focused performer: ticket type + count + "Viewed" (left) · Deal Score + fees + price (right). |

> **Two-rail model (Vince).** The performer rail is the *index*; the listing rail is the *detail* for the focused index. The DS documents the structure + states + the coordinated interaction; the **contact-sheet demo renders ONE focused state** (one performer + its listings, plus an orphan peek of the next performer). We do not ship a full JS engine here — the behavior + data contract are documented as delegated JS (like the other Shop screens).

### Reuse map — what this composes (never restated)

| Need | Composes | Source spec |
|---|---|---|
| Section header ("Recently Viewed" 20px Title-Case) | `.vs-list-section__header--lg` + `.vs-list-section__title` | `components-list-items.md` → "List Section — large title variant" |
| Prev / Next ‹ › circle buttons (40px) | `.vs-list-section__nav` + `.vs-list-section__navbtn` | `components-list-items.md` → "List Section — nav-button trailing variant" |
| Horizontal press-drag scroll (both rails) | `.vs-rail` (viewport + snap + momentum + orphan peek) + the `.vs-rail[hidden]` swap rule | `components-rail.md` |
| Deal Score tag (tier + gradient Fantastic) | `.vs-tag-deal` / `.vs-tag-deal--{tier}` + `.vs-tag-deal__badge` | `components-tags-chips.md` → "Deal Score Tag" |
| Score → tier **logic** (never restate ranges) | *(read only — canonical)* | `shared/deal-score.md` |
| Event image (performer photo, unmodified) | real VS image, catalog-first | `shared/performer-images.md` |
| Type / color / shape / space tokens | semantic tokens only | `tokens/` |

**Widget-local (NEW) classes — the only things this spec authors:** the panel wrapper `.vs-recently-viewed`, and the two sub-cards `.vs-recent-perf` (performer header card) + `.vs-recent-listing` (production listing footer card), with their BEM children. Everything else is composed as-published.

### A. Performer header card — `.vs-recent-perf`

The recently-viewed **event**. The **focused** instance is what the listing rail keys to.

```
┌─────────┬──────────────────────────────────┐  93px tall · surface · radius-sm (8)
│▓▓▓▓▓▓▓▓▓│ Lupe Fiasco             (title)   │  image 93×93, rounded LEFT, flush edge
│▓ image ▓│ Thu Jun 11 • 7:00 PM    (when)    │  when: date=Indigo · time=on-surface-2
│▓▓▓▓▓▓▓▓▓│ Salt Shed, Chicago, IL  (venue)   │  venue: on-surface-2, 1-line ellipsis
└─────────┴──────────────────────────────────┘
```

| Part | Class | Spec |
|---|---|---|
| Card | `.vs-recent-perf` | `<a>` → the performer/event page. `surface`, radius-sm (8), fluid width (rail slot), 93px min-height, `overflow:hidden` (so the image's flush edges clip cleanly). No elevation (the panel is the recessed frame; cards sit flat on it). |
| Media | `.vs-recent-perf__media` | 93×93, `flex:none`, rounded on the **left** corners only (`--vs-radius-sm`), flush to the card's left/top/bottom edges. `object-fit: cover`. Fallback = `surface-dim`. |
| Content | `.vs-recent-perf__content` | `flex:1`, padded, vertically centered. |
| Title | `.vs-recent-perf__title` | Event name — `--t-minor` **bold**, `on-surface`, ≤2-line clamp. |
| When | `.vs-recent-perf__when` | `date • time` — date span Indigo/med, time span on-surface-2. |
| Venue | `.vs-recent-perf__venue` | `--t-detail`, on-surface-2, 1-line ellipsis. |

**Focused vs. queued.** Only the panel's currently-focused performer's listings populate the bottom rail. The focused card carries `.vs-recent-perf--focused` (also `aria-current="true"`). In the source the focused performer sits inside the panel while the *next* performer peeks as an orphan at the right edge (illustrating the queue); state is a data flag, not a color change on the card itself.

### B. Production listing footer card — `.vs-recent-listing`

One listing the user viewed for the focused performer. Two-column: descriptive (left) vs. commercial (right).

```
┌────────────────────────────────────────────────┐  77px tall · surface · radius-sm (8)
│ General Admission          [10.0 Fantastic] ◄tag │  type: minor bold on-surface
│ 2 tickets                   Fees Incl.           │  count: detail on-surface-2
│ Viewed                      $113 ea              │  Viewed: detail on-surface-3 (dim)
└────────────────────────────────────────────────┘  right: tag(top) · fees · price(minor bold + "ea")
```

| Part | Class | Spec |
|---|---|---|
| Card | `.vs-recent-listing` | `<a>` → the listing / checkout. `surface`, radius-sm (8), fluid width, 77px min-height. Flat on the panel. Flex row: `__main` (left, flex:1) + `__trailing` (right). |
| Main (left) | `.vs-recent-listing__main` | Stacked: type · count · "Viewed". |
| Type | `.vs-recent-listing__type` | `--t-minor` **bold**, `on-surface`. e.g. "General Admission". |
| Count | `.vs-recent-listing__count` | `--t-detail`, on-surface-2. e.g. "2 tickets". |
| Viewed | `.vs-recent-listing__viewed` | `--t-detail`, **on-surface-3** (dim). Static label — the recently-viewed marker. |
| Trailing (right) | `.vs-recent-listing__trailing` | Right-aligned column: Deal Score (top) · fees · price. |
| Deal Score | reuse `.vs-tag-deal .vs-tag-deal--{tier}` | Canonical — see the Deal Score box below. `--fantastic` = single gradient pill (no `__badge`); all others = `__badge` + label. |
| Fees | `.vs-recent-listing__fees` | `--t-detail`, on-surface-2. "Fees Incl." |
| Price | `.vs-recent-listing__price` | `--t-minor` **bold**, on-surface; holds `$113` + a `--t-detail`/med **"ea"** unit span. |

> ### ⚠️ Deal Score — score → tier is CANONICAL. Never invent ranges.
> The tier + label are **data-driven** from the fixed, cross-platform classification in **`shared/deal-score.md`** (single source of truth). **Look it up before placing any score.** Quick reference (do **not** restate/expand here): `10.0 → Fantastic` (rare, ~one per production) · `9.0–9.9 → Excellent` · `8.0–8.9 → Great` · `7.0–7.9 → Very Good` · `<7.0 → no tag`. App styling → `components-tags-chips.md` → "Deal Score Tag". Compose `.vs-tag-deal--{tier}` **exactly as published** — the demo mixes tiers (one Fantastic max, the rest Excellent/Great/Very Good) per the frequency rule.

## 3. Dimensions & tokens

All px/hex source-measured 1:1 (the panel spans the 343px screen content width = 375 − 2×16 gutter); text-line hexes cross-checked light vs dark.

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Panel fill | `--vs-color-surface-container` | `#EFEFF6` · `#242947` | Resolves **exactly** in both themes. (Brief's `#E5E6E9` light estimate was ~1 step off; the light source paints `#EFEFF6`.) |
| Panel radius | `--vs-radius-sm` | 8 | Source-measured **8** — **not 16/`lg`**. |
| Panel inset | `--vs-space-lg` | 16 | Set by the Shop screen, not the panel. The panel is full-width within that gutter. |
| Header padding | (inherited) | 12/16 | From `.vs-list-section__header--lg`. |
| Nav button | reuse `.vs-list-section__navbtn` (component-locked 40 / `--vs-radius-full`) | 40×40, rx 20 | Source paints `#04092C @ 50%` dark; fill on the recessed panel needs the `--onpanel` treatment (§5 note). |
| Nav gap (‹ to ›) | `--vs-space-sm` | 8 | Inherited from list-section `__nav`. |
| **Performer card** frame | — | source w **293** × h **93** | Fluid `100%` of a rail slot; **93px tall**. Radius `--vs-radius-sm` (8). |
| Event image | `--vs-radius-sm` on left corners; `object-fit: cover` | **93×93** | Rounded LEFT only, **flush to the card's left edge** — image bleeds to the card's left/top/bottom edges; right side square (butts the text column). |
| Image → text gap | `--vs-space-md` | 12 | Source-measured 12. |
| Perf title | `--t-minor` · `--t-minor-w-bold` (700) · `--vs-color-on-surface` | ≈14 · `#04092C` · `#FFFFFF` | ≤2-line clamp; bold. Matches Order Card / Seat Listing title. |
| Perf date (day) | `--t-detail` · `--t-detail-w-med` · **`--vs-color-tag-indigo-label`** | ≈12 · `#312784` · `#9B83F7` | **Indigo**, not Cobalt — see the date-accent note below. |
| Perf time (• H:MM) | `--t-detail` · `--vs-color-on-surface-2` | ≈12 · `#474B5E` · `#D3D3DC` | Same size as date; secondary ink. |
| Perf venue | `--t-detail` · `--vs-color-on-surface-2` | ≈12 · `#474B5E` · `#D3D3DC` | Single-line ellipsis. |
| Rail → rail gap | `--vs-space-md` | 12 | Vertical gap inside the panel between the two rails. |
| **Listing card** frame | — | source w **307** × h **77** | Fluid `100%` of a rail slot; **77px tall**. Radius `--vs-radius-sm` (8). |
| Listing card padding | `--vs-space-md` (12) | source ≈ **16** side/top | *(flag: source ≈ 16 side, 12 chosen for parity — see Open questions #2)* |
| Ticket type | `--t-minor` · `--t-minor-w-bold` · `--vs-color-on-surface` | ≈14 · `#04092C` · `#FFFFFF` | "General Admission" — bold. |
| "N tickets" | `--t-detail` · `--vs-color-on-surface-2` | ≈12 · `#474B5E` · `#D3D3DC` | Secondary ink. |
| "Viewed" (dim) | `--t-detail` · `--vs-color-on-surface-3` | ≈12 · `#717488` (light) · `#A0A2B3` (dark source) | **Dimmer** than "N tickets" — tertiary. (Dark `#A0A2B3` = on-surface-4/gray-300; light `#717488` = on-surface-3. See the dim-line note below.) |
| Deal tag | reuse `.vs-tag-deal` (component-locked 18 / `--vs-radius-xs`) | source w 84 × h **18**, rx ~4 | Top-right of the listing card. |
| "Fees Incl." | `--t-detail` · `--vs-color-on-surface-2` | ≈12 · `#474B5E` · `#D3D3DC` | Right column, above price. |
| Price "$113" | `--t-minor` · `--t-minor-w-bold` · `--vs-color-on-surface` | ≈14 bold · `#04092C` · `#FFFFFF` | — |
| Unit "ea" | `--t-detail` · `--t-detail-w-med` · `--vs-color-on-surface-2` | ≈12 · `#474B5E` · `#D3D3DC` | Split from the price number, like Seat Listing. |
| Press transition | `--vs-duration-fast` · `--vs-ease-standard` | — | `background-color` only, both sub-cards. |

**Tokens requested (NONE minted here — see Open questions):** the widget resolves entirely to existing base tokens. The one thing that needs a decision is the **nav-button-on-recessed-panel** treatment (a scoped modifier vs. a new alpha token) — flagged in §5, not minted. Scoped custom props `--rv-perf-w` / `--rv-listing-w` are declared on the sub-cards (§4), never as global tokens.

> **Date accent = Indigo, not Cobalt (reconciliation — read this).** The build brief suggested `--vs-color-primary` (Cobalt) for the date. **The source measures Indigo** — `#312784` (indigo-500) light / `#9B83F7` (indigo-325) dark — which is **exactly `--vs-color-tag-indigo-label`**. This is also the established app **event-date** convention (Order Card, Product Card both paint dates with `--vs-color-tag-indigo-label`). We follow measurement + precedent: **date = `--vs-color-tag-indigo-label` (Indigo).** Flagged for the visual pass (Open questions #1). Cobalt is reserved for interactive controls; a *date* is not a control.

> **The "Viewed" dim line (gotcha).** The source paints "Viewed" at `#A0A2B3` in dark — visibly dimmer than the `#D3D3DC` "N tickets" line above it. In dark theme, `--vs-color-on-surface-3` resolves to `white-50` (a hair different from `#A0A2B3` = gray-300 = on-surface-4). We use **`--vs-color-on-surface-3`** (the semantic "tertiary/helper" step, correct in *both* themes: `#717488` light / `white-50` dark) so the line reads as one rung below "N tickets" without a raw hex. If the visual pass wants an exact `#A0A2B3` dark match, add a scoped `[data-theme="dark"]` override — noted, not applied (Open questions #4).

## 4. Variants & modifiers

The widget ships **one form** — no size, color, or layout variants. Its modifiers are state/context hooks:

| Modifier | Class / prop | What changes | When to choose it |
|---|---|---|---|
| Focused performer | `.vs-recent-perf--focused` (+ `aria-current="true"`) | Data/semantic flag only — **no visual change** on the card. Drives which listing rail is visible. | Applied by the delegated JS to the performer snapped at the gutter; never hand-toggle styling. |
| Nav button on panel | `.vs-list-section__navbtn--onpanel` | Resting fill → `--vs-color-surface` in both themes (card-colored circle lifts off the recessed panel). | Always, on this widget's ‹ › buttons — they sit on `surface-container`, not `surface` (§5 note; Option A shipped). |
| Performer slot width | `--rv-perf-w` (default `293px`) | Overrides the performer card's rail-slot width per instance. | Keep the default to reproduce the source orphan peek (Open questions #5). |
| Listing slot width | `--rv-listing-w` (default `307px`) | Overrides the listing card's rail-slot width per instance. | Same as above. |
| Rail snap | `.vs-rail--snap` on the **performer rail only** | Mandatory snap — a drag always settles on exactly one performer. | Required on the top rail; listing rails stay proximity-snap (`components-rail.md`). |

Choosing between the two sub-cards is structural, not stylistic: performers go in the top rail as `.vs-recent-perf`, listings in the bottom rails as `.vs-recent-listing` — never mix, never place either outside this panel.

## 5. States

| Target | State | Treatment |
|---|---|---|
| Performer / listing card | `:active` | `background: --vs-color-surface-container-low` (light) — a hair below `surface`; no scale. On the recessed panel this reads as a gentle press. |
| Performer / listing card | `:focus-visible` | 2px `--vs-color-primary` outline, `offset 2`. |
| Performer card | `.vs-recent-perf--focused` / `aria-current="true"` | Data/semantic flag (drives the listing rail). **No color change** on the card — the source distinguishes focus by *position* (snapped to gutter), not styling. |
| Nav button | `:hover / :active / :focus-visible / [disabled]` | Inherited from `.vs-list-section__navbtn` (hover surface-dim, active surface-container, focus outline, disabled = `disabled-content` + `not-allowed`). See the on-panel note for the resting fill. |
| Rail | scroll | Performer rail = `.vs-rail--snap` (mandatory — settles on one performer); listing rails = proximity + orphan peek (inherited). |
| Image | load-fail | `--vs-color-surface-dim` block (media fallback). |
| Theme | light ↔ dark | Renders **once**; `[data-theme]` re-resolves panel + cards. Panel `#EFEFF6 ↔ #242947`; cards `#FFFFFF ↔ #101435`; date `#312784 ↔ #9B83F7`. **No side-by-side markup.** |

App is press/release — no hover on the cards themselves; the nav-button hover rules apply on pointer devices only, inherited from the base.

> **Nav-button-on-recessed-panel note (flag, not minted).** The base `.vs-list-section__navbtn` rests on `--vs-color-surface` (white / `#101435`). In this widget the buttons sit on the **recessed panel** (`surface-container`), and the source paints them **`#04092C @ 50%`** (a translucent dark navy) in dark. Two clean options — I recommend **A**:
> - **A (recommended):** a widget-scoped modifier `.vs-list-section__navbtn--onpanel` that sets the resting fill to `--vs-color-surface` in *both* themes (a card-colored circle lifts off the `surface-container` panel — the same figure/ground the header cards use). Zero new tokens; matches the "cards lift off the recessed band" system logic. The source's translucent-navy is closely approximated by `#101435` (dark surface) over `#242947` (panel).
> - **B:** mint a `--vs-dark-50`-style resting fill token for an exact `#04092C @ 50%` match. `--vs-dark-50` (`#04092C7F`) already exists (Marketing-card scrim) — reuse it dark-only via `[data-theme="dark"] .vs-list-section__navbtn--onpanel`. Exact source match, but couples a nav button to a scrim token.
> **Do not mint** — Vince picks A or B (Open questions #3). The demo uses **A**.

### Coordinated interaction + data contract (delegated JS)

The two rails are **linked**. This is documented behavior + a data contract, not a shipped engine — production wires it in RN; the contact-sheet demo ships the same behavior as delegated JS.

**Data model.** The widget is fed a `performers[]` list; each performer carries its own `listings[]`:

```
performers: [
  { id, name, imageUrl, dateLabel, timeLabel, venueLabel, href,
    listings: [ { id, type, count, viewed:true, dealScore, feesLabel, price, unit:"ea", href }, … ] },
  …
]
focusedIndex: 0            // which performer's listings the bottom rail shows
```

**Behavior (IMPLEMENTED — delegated JS ships in the contact sheet, July 2026).**
1. **Nav buttons ‹ ›** (`[data-rv-prev]` / `[data-rv-next]`) cycle `focusedIndex`: they smooth-scroll the **top (performer) rail** so that performer snaps to the gutter, mark that card `.vs-recent-perf--focused` / `aria-current="true"`, and **swap the visible listing rail** underneath. Prev at index 0 and Next at the last index are `disabled` (composes `.vs-list-section__navbtn[disabled]`).
2. **Press-drag on the performer rail** is the co-equal touch interaction. The performer rail is `.vs-rail--snap` (**mandatory** snap — a drag always settles on exactly one performer); on settle, the nearest-to-gutter performer becomes `focusedIndex` (same handler as the buttons), so drag and arrows stay in sync. Settle detection debounces `scroll` and **captures `scrollLeft` by value at settle time** (mutating state is copied to a local before any async callback reads it); programmatic arrow scrolls suppress the settle handler for their own smooth-scroll window.
3. **DOM contract (declarative, no templating):** the widget keeps **one listing `.vs-rail` per performer** in the DOM — `[data-rv-listings="{id}"]` matching each performer's `[data-rv-id]` — and swaps them via the `hidden` attribute (the `.vs-rail[hidden]{display:none}` rule ships with the rail — `components-rail.md`). Focusing a performer hides every listing rail but its own. Each listing rail is an independent press-drag `.vs-rail` (proximity snap + orphan peek).
4. **Both rails** keep the `.vs-rail` orphan-peek affordance — the next performer / next listing clips at the right edge as the "more →" cue (never padded flush).

**Contact-sheet demo scope.** Both instances (Cards & Lists demo + the Shop screen) ship the full coordinated widget: 2–3 performers with per-performer listing rails (varied canonical tiers), wired by the shared delegated JS (`.vs-recently-viewed` initializer at the foot of the sheet).

## 6. Rules — do / don't

- **Compose, never restate.** `.vs-rail`, the List-Section header/nav buttons, and `.vs-tag-deal*` are used exactly as published (Reuse map, §2) — no local re-styling, no forked copies. The rail's swap rule (`.vs-rail[hidden]`) ships with the rail, not here.
- **Deal Score is canonical data** — tier from `shared/deal-score.md`, styling from `components-tags-chips.md`. Never invent a score, a range, or an extra Fantastic (~one per production).
- **Performer imagery is real** — catalog-first via `shared/performer-images.md`, varied set on the multi-performer rail, never a hardcoded URL, never a modified asset.
- **Spacing ownership:** the screen owns the 16px inset; the panel owns only its `padding-block` (12); the rails carry their own 16px `padding-inline` gutter so the first card aligns; the panel adds **no** inline padding.
- **Arrows belong to the performer rail only** — listings are drag-only (Open questions #6). No See-All link in the header.
- Never pad the orphan peek flush — the clipped next card is the intended "more →" cue (rail rule, inherited).
- Focused state is a data flag — never add focused-card styling the source doesn't have.
- **When NOT to use:** an order the user already bought (My Tickets) → Order Card (`components-order-card.md`); listings on the Production Page → Seat Listing (`components-seat-listing.md`); a plain one-rail section → `.vs-rail` + a List Section header directly (`components-rail.md`, `components-list-items.md`).
- Platform boundary: this spec is app-only; no web equivalent is registered (the nearest web pattern is the paged `components-carousel.md` `(web package)` — a different taxonomy).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| `__media` img | Performer/event photo | `shared/performer-images.md` — catalog-first, **varied** set across the rail (`_scripts/performer_img.py pick`); never a hardcoded URL | Fixed 93×93, `object-fit:cover` | `--vs-color-surface-dim` block on load-fail |
| `__title` | Event/performer name | Page data, verbatim | ≤2-line clamp (`-webkit-line-clamp:2`) | — (a performer always has a name) |
| `__date` + `__time` | "Thu Jun 11" + "• 7:00 PM" | Page data — day-of-week + short month + day; bullet + 12-hour time | Single line (shares `__when`) | — |
| `__venue` | "Venue, City, ST" | Page data, verbatim | 1-line ellipsis | — |
| `__type` | Ticket type ("General Admission", "Mezzanine 204") | Page data, verbatim | *(no truncation rule established — see findings)* | — |
| `__count` | "N tickets" | Page data — integer + the word "tickets" | *(no truncation rule established)* | — |
| Deal Score tag | Tier class + score + label | **Data-driven** from `shared/deal-score.md` — never invented | Fixed tag (component-locked 18h) | Score `<7.0` → **no tag rendered** |
| `__fees` | "Fees Incl." | Fixed label (source copy) | Single line | — |
| `__price` + `__unit` | "$113" + "ea" | Page data price; unit span always "ea" | Single line | — |
| `href` (both cards) | Performer/event page · listing/checkout | Page routing | — | — |
| `data-rv-id` / `data-rv-listings` | Linkage keys | One id per performer; each listing rail carries its performer's id | — | — |
| `.vs-recent-perf--focused` / `focusedIndex` | Which performer is focused | Delegated JS (§5) — exactly one at a time | — | Defaults to index 0 |

**Never varies:** the "Viewed" label (static marker), class structure, the two-rail order (performers above listings), the header title "Recently Viewed", the no-See-All rule, chevron glyphs in the nav buttons.

## 8. Copy & voice

- **Header:** "Recently Viewed" — Title Case, fixed (inherits the List-Section title treatment, 20px bold).
- **Event / venue / ticket-type lines:** verbatim page data — no case transformation, no editorializing.
- **Date · time:** short pattern "Thu Jun 11 • 7:00 PM" — abbreviated day + month, bullet separator, 12-hour clock.
- **"N tickets" / "Fees Incl." / "Viewed" / "ea":** fixed label patterns exactly as shipped — "Viewed" is a quiet, factual marker (deliberately dim, on-surface-3); never replace it with urgency copy.
- **Deal tier labels** ("Fantastic", "Excellent", "Great", "Very Good"): exactly the canonical strings from `shared/deal-score.md` — never rephrased.
- **Voice:** In-the-Know and factual (`brand-guidelines.md` Voice & Tone) — this widget recalls the user's own browsing; it informs, it never pressures.
- **A11y strings:** nav buttons "Previous performer" / "Next performer"; rail labels name their content (§10).

## 9. Reference markup & CSS

```html
<section class="vs-recently-viewed" aria-labelledby="rv-heading">
  <!-- Header: reuse the large list-section header + nav buttons (NO See-All) -->
  <div class="vs-list-section__header vs-list-section__header--lg">
    <h2 class="vs-list-section__title" id="rv-heading">Recently Viewed</h2>
    <span class="vs-list-section__nav">
      <button class="vs-list-section__navbtn vs-list-section__navbtn--onpanel" type="button"
              data-rv-prev aria-label="Previous performer" aria-controls="rv-perf-rail" disabled>
        <svg viewBox="0 0 20 20"><path d="M12 5l-5 5 5 5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </button>
      <button class="vs-list-section__navbtn vs-list-section__navbtn--onpanel" type="button"
              data-rv-next aria-label="Next performer" aria-controls="rv-perf-rail">
        <svg viewBox="0 0 20 20"><path d="M8 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </button>
    </span>
  </div>

  <!-- TOP RAIL — recently-viewed performers (arrows + drag cycle focus) -->
  <div class="vs-rail vs-rail--snap" id="rv-perf-rail" role="list" aria-label="Recently viewed performers" data-rv-performers>
    <a class="vs-recent-perf vs-recent-perf--focused" role="listitem" aria-current="true" data-rv-id="lupe-fiasco" href="#lupe-fiasco">
      <span class="vs-recent-perf__media">
        <img src="PERFORMER_IMG" alt="" width="93" height="93" loading="lazy"><!-- parent wires real catalog image -->
      </span>
      <div class="vs-recent-perf__content">
        <p class="vs-recent-perf__title">Lupe Fiasco</p>
        <p class="vs-recent-perf__when">
          <span class="vs-recent-perf__date">Thu Jun 11</span>
          <span class="vs-recent-perf__time">• 7:00 PM</span>
        </p>
        <p class="vs-recent-perf__venue">Salt Shed, Chicago, IL</p>
      </div>
    </a>
    <!-- orphan peek: the NEXT performer clips at the right edge (queue affordance) -->
    <a class="vs-recent-perf" role="listitem" data-rv-id="chiefs-bears" href="#chiefs-bears">
      <span class="vs-recent-perf__media"><img src="PERFORMER_IMG" alt="" width="93" height="93" loading="lazy"></span>
      <div class="vs-recent-perf__content">
        <p class="vs-recent-perf__title">Kansas City Chiefs at Chicago Bears</p>
        <p class="vs-recent-perf__when"><span class="vs-recent-perf__date">Sun Sep 14</span><span class="vs-recent-perf__time">• 12:00 PM</span></p>
        <p class="vs-recent-perf__venue">Soldier Field, Chicago, IL</p>
      </div>
    </a>
  </div>

  <!-- BOTTOM RAILS — one per performer, matched by data-rv-listings ↔ data-rv-id; only the focused one is visible.
       (A second rail for the peeking performer would follow this one, carrying the `hidden` attribute.) -->
  <div class="vs-rail" id="rv-listing-rail" role="list" aria-label="Listings you viewed for Lupe Fiasco" data-rv-listings="lupe-fiasco">
    <!-- Fantastic (rare — one per production max) -->
    <a class="vs-recent-listing" role="listitem" href="#listing-ga">
      <div class="vs-recent-listing__main">
        <p class="vs-recent-listing__type">General Admission</p>
        <p class="vs-recent-listing__count">2 tickets</p>
        <p class="vs-recent-listing__viewed">Viewed</p>
      </div>
      <div class="vs-recent-listing__trailing">
        <span class="vs-tag-deal vs-tag-deal--fantastic">10.0 Fantastic</span>
        <p class="vs-recent-listing__fees">Fees Incl.</p>
        <p class="vs-recent-listing__price">$113 <span class="vs-recent-listing__unit">ea</span></p>
      </div>
    </a>
    <!-- Excellent -->
    <a class="vs-recent-listing" role="listitem" href="#listing-mezz">
      <div class="vs-recent-listing__main">
        <p class="vs-recent-listing__type">Mezzanine 204</p>
        <p class="vs-recent-listing__count">4 tickets</p>
        <p class="vs-recent-listing__viewed">Viewed</p>
      </div>
      <div class="vs-recent-listing__trailing">
        <span class="vs-tag-deal vs-tag-deal--excellent"><span class="vs-tag-deal__badge">9.4</span>Excellent</span>
        <p class="vs-recent-listing__fees">Fees Incl.</p>
        <p class="vs-recent-listing__price">$168 <span class="vs-recent-listing__unit">ea</span></p>
      </div>
    </a>
    <!-- Very Good — orphan peek clips at the right edge -->
    <a class="vs-recent-listing" role="listitem" href="#listing-floor">
      <div class="vs-recent-listing__main">
        <p class="vs-recent-listing__type">Floor GA Standing</p>
        <p class="vs-recent-listing__count">6 tickets</p>
        <p class="vs-recent-listing__viewed">Viewed</p>
      </div>
      <div class="vs-recent-listing__trailing">
        <span class="vs-tag-deal vs-tag-deal--very-good"><span class="vs-tag-deal__badge">7.6</span>Very Good</span>
        <p class="vs-recent-listing__fees">Fees Incl.</p>
        <p class="vs-recent-listing__price">$92 <span class="vs-recent-listing__unit">ea</span></p>
      </div>
    </a>
  </div>
</section>
```

> Image `src="PERFORMER_IMG"` are **placeholders** — the parent wires real, **varied** VS catalog images via `shared/performer-images.md` (`_scripts/performer_img.py pick` for a varied set). Never a hardcoded Cloudinary URL in the spec.

```css
/* ── PANEL — recessed container holding the header + both rails ── */
.vs-recently-viewed {
  box-sizing: border-box;
  background: var(--vs-color-surface-container);       /* #EFEFF6 / #242947 */
  border-radius: var(--vs-radius-sm);                  /* 8 — source-measured (not 16) */
  padding-block: var(--vs-space-md);                   /* 12 top/bottom inside the panel */
  /* horizontal inset is the screen's 16px gutter, applied by the Shop screen;
     the two .vs-rail children carry their own 16px padding-inline so the first
     card aligns to that gutter. Panel adds no inline padding. */
}
/* both rails inside the panel: 12px vertical rhythm (header → perf → listing) */
.vs-recently-viewed > .vs-rail + .vs-rail { margin-top: var(--vs-space-md); }   /* 12 rail→rail */
.vs-recently-viewed > .vs-list-section__header--lg + .vs-rail { margin-top: 0; } /* header pad already spaces it */

/* Nav buttons resting fill on the recessed panel — card-colored circle lifts off surface-container.
   (Option A — recommended; see the nav-button note. Swap to B if Vince prefers the exact source navy.) */
.vs-list-section__navbtn--onpanel { background: var(--vs-color-surface); }       /* white / #101435 */

/* ── A. PERFORMER HEADER CARD ── */
.vs-recent-perf {
  --rv-perf-w: 293px;                     /* default rail-slot width; overridable per instance */
  display: flex;
  align-items: stretch;
  box-sizing: border-box;
  width: var(--rv-perf-w, 293px);        /* rail slot; component-locked source width, overridable */
  min-height: 93px;                       /* source-measured */
  border-radius: var(--vs-radius-sm);     /* 8 */
  overflow: hidden;                       /* clip the flush image edges */
  background: var(--vs-color-surface);    /* white / #101435 */
  color: var(--vs-color-on-surface);
  text-decoration: none;
  transition: background-color var(--vs-duration-fast) var(--vs-ease-standard);
}
.vs-recent-perf:active { background: var(--vs-color-surface-container-low); }
.vs-recent-perf:focus-visible { outline: 2px solid var(--vs-color-primary); outline-offset: 2px; }

.vs-recent-perf__media {
  flex: none;
  width: 93px; height: 93px;              /* component-locked — source square */
  /* rounded on the LEFT only; flush to the card's left/top/bottom edges */
  border-top-left-radius: var(--vs-radius-sm);
  border-bottom-left-radius: var(--vs-radius-sm);
  overflow: hidden;
  background: var(--vs-color-surface-dim);/* image-fail fallback */
}
.vs-recent-perf__media img { width: 100%; height: 100%; object-fit: cover; display: block; }

.vs-recent-perf__content {
  flex: 1 1 auto; min-width: 0;
  display: flex; flex-direction: column; justify-content: center;
  padding: var(--vs-space-sm) var(--vs-space-md);   /* 8 / 12 — image→text gap = 12 */
}
.vs-recent-perf__title {
  margin: 0;
  font-size: var(--t-minor-size); font-weight: var(--t-minor-w-bold);
  line-height: var(--t-minor-lh); letter-spacing: var(--t-minor-ls-bold);
  color: var(--vs-color-on-surface);
  display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 2; overflow: hidden;
}
.vs-recent-perf__when {
  margin: var(--vs-space-2xs) 0 0;        /* 2 */
  font-size: var(--t-detail-size); line-height: var(--t-detail-lh); letter-spacing: var(--t-detail-ls);
}
.vs-recent-perf__date { font-weight: var(--t-detail-w-med); color: var(--vs-color-tag-indigo-label); } /* Indigo — #312784 / #9B83F7 */
.vs-recent-perf__time { font-weight: var(--t-detail-w); color: var(--vs-color-on-surface-2); }
.vs-recent-perf__venue {
  margin: var(--vs-space-2xs) 0 0;        /* 2 */
  font-size: var(--t-detail-size); font-weight: var(--t-detail-w);
  line-height: var(--t-detail-lh); letter-spacing: var(--t-detail-ls);
  color: var(--vs-color-on-surface-2);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}

/* ── B. PRODUCTION LISTING FOOTER CARD ── */
.vs-recent-listing {
  --rv-listing-w: 307px;                  /* default rail-slot width; overridable per instance */
  display: flex;
  align-items: flex-start;
  gap: var(--vs-space-md);                /* 12 — main → trailing */
  box-sizing: border-box;
  width: var(--rv-listing-w, 307px);      /* rail slot; source width, overridable */
  min-height: 77px;                        /* source-measured */
  padding: var(--vs-space-md);             /* 12 (flag: source ≈16 side — Open questions #2) */
  border-radius: var(--vs-radius-sm);     /* 8 */
  background: var(--vs-color-surface);    /* white / #101435 */
  color: var(--vs-color-on-surface);
  text-decoration: none;
  transition: background-color var(--vs-duration-fast) var(--vs-ease-standard);
}
.vs-recent-listing:active { background: var(--vs-color-surface-container-low); }
.vs-recent-listing:focus-visible { outline: 2px solid var(--vs-color-primary); outline-offset: 2px; }

.vs-recent-listing__main { flex: 1 1 auto; min-width: 0; }
.vs-recent-listing__type {
  margin: 0;
  font-size: var(--t-minor-size); font-weight: var(--t-minor-w-bold);
  line-height: var(--t-minor-lh); letter-spacing: var(--t-minor-ls-bold);
  color: var(--vs-color-on-surface);
}
.vs-recent-listing__count {
  margin: var(--vs-space-2xs) 0 0;        /* 2 */
  font-size: var(--t-detail-size); font-weight: var(--t-detail-w);
  line-height: var(--t-detail-lh); letter-spacing: var(--t-detail-ls);
  color: var(--vs-color-on-surface-2);
}
.vs-recent-listing__viewed {
  margin: var(--vs-space-2xs) 0 0;        /* 2 */
  font-size: var(--t-detail-size); font-weight: var(--t-detail-w);
  line-height: var(--t-detail-lh); letter-spacing: var(--t-detail-ls);
  color: var(--vs-color-on-surface-3);    /* dim — one rung below the count */
}

.vs-recent-listing__trailing {
  flex: 0 0 auto;
  display: flex; flex-direction: column; align-items: flex-end;
  gap: var(--vs-space-2xs);               /* 2 */
  text-align: right;
}
.vs-recent-listing__fees {
  margin: 0;
  font-size: var(--t-detail-size); font-weight: var(--t-detail-w);
  line-height: var(--t-detail-lh); letter-spacing: var(--t-detail-ls);
  color: var(--vs-color-on-surface-2);
}
.vs-recent-listing__price {
  margin: 0;
  font-size: var(--t-minor-size); font-weight: var(--t-minor-w-bold);
  line-height: var(--t-minor-lh); letter-spacing: var(--t-minor-ls-bold);
  color: var(--vs-color-on-surface);
}
.vs-recent-listing__unit {
  font-size: var(--t-detail-size); font-weight: var(--t-detail-w-med);
  color: var(--vs-color-on-surface-2);
}

/* Dark values resolve via [data-theme="dark"] — NO theme-specific color here.
   Panel #EFEFF6→#242947 · cards #FFFFFF→#101435 · date #312784→#9B83F7 · all via semantic tokens. */
```

> `.vs-rail` (incl. `--snap` and the `[hidden]` swap rule), `.vs-list-section__header--lg` / `__title` / `__nav` / `__navbtn`, and `.vs-tag-deal*` CSS are **NOT restated here** — they ship from `components-rail.md`, `components-list-items.md`, and `components-tags-chips.md`. This file adds only the panel + two sub-cards + the one `--onpanel` nav modifier.

## 10. Accessibility

- **Semantics.** The panel is a `<section aria-labelledby>` pointing at the "Recently Viewed" heading. Each rail is `role="list"` with `role="listitem"` cards; each card is an `<a>` (RN `Pressable`) with an accessible name composing performer / listing + price + **deal tier in words** (never color alone — the tier label text carries it; `deal-score.md` a11y rule).
- **Nav buttons** have explicit `aria-label` ("Previous / Next performer") and `aria-controls` the performer rail; `disabled` at the ends. They are focusable, keyboard-activatable, and 40px (meets the 40px+ tap target).
- **Focused performer** is announced via `aria-current="true"` on `.vs-recent-perf--focused`; the listing rail's `aria-label` names the focused performer so SR users know which listings they're in.
- **Focus visibility.** Cards + nav buttons show a token-bound Cobalt `:focus-visible` outline (unlike Seat Listing's bg-only focus — these cards sit on a busy panel, so an outline is clearer).
- **Reduced motion.** Rail smooth-scroll + arrow-scroll fall back to instant (`.vs-rail` reduced-motion rule).
- **Dark contrast** is judged against the raised **card** surface (`#101435`), not the panel (`#242947`) or canvas.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (performers, listings, images via `performer-images.md`, scores via `deal-score.md`, prices, hrefs, `data-rv-*` ids), the number of performers/listings, and the slot-width custom props from §4.
> **You may NOT change:** class names, DOM structure (two-rail order, one listing rail per performer, `hidden` swap), token bindings, states, dimensions (93 / 77 / 93×93 / radius 8), the Indigo date binding, the "Viewed"/"Fees Incl."/"ea" label patterns, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Open questions for Vince

1. **Date accent — Indigo (as measured + shipped) or Cobalt (as the brief suggested)?** Shipped **Indigo** (`--vs-color-tag-indigo-label`, `#312784`/`#9B83F7`) — exact source match + the established event-date convention (Order Card, Product Card). Recommendation: keep Indigo (Cobalt is for interactive controls; a date is not a control). Confirm at visual pass.
2. **Listing card padding — 12 (`--vs-space-md`, shipped) or 16 (source ≈ 16 side)?** Source measures ~16px side padding; shipped 12 for grid parity with the other Shop cards. Recommendation: confirm at visual pass; bump to 16 if the source-tight look is preferred.
3. **Nav-button-on-panel fill — Option A (card-colored circle, recommended, 0 new tokens) or B (exact `#04092C @ 50%` via existing `--vs-dark-50`, dark-only)?** Demo uses A. No token minted either way — your call.
4. **"Viewed" dim line dark ink — semantic `on-surface-3` (white-50, shipped) or an exact `#A0A2B3` (gray-300) `[data-theme="dark"]` override?** Shipped the semantic token (theme-correct both ways). Add the override only if the visual pass flags drift.
5. **Card widths in the rail — fixed source widths (perf 293 / listing 307, shipped as overridable defaults) or fluid to ~90% of viewport?** Source shows fixed-ish widths with an orphan peek; shipped fixed defaults (`--rv-perf-w` / `--rv-listing-w`) so the orphan peek reproduces. Confirm the peek behavior on the assembled screen.
6. **Listing count per performer + whether the listing rail itself gets nav arrows.** Source shows the *performer* rail driven by arrows; the *listing* rail as drag-only. Shipped that way (arrows scroll performers; listings drag). Confirm listings never need arrows.

---

## Changelog

- **v1.0 (July 1 2026)** — Initial. Coordinated two-rail Recently Viewed widget for the Shop homepage. NEW panel `.vs-recently-viewed` + two sub-cards (`.vs-recent-perf`, `.vs-recent-listing`) + one nav modifier (`.vs-list-section__navbtn--onpanel`). Composes `.vs-rail`, `.vs-list-section__header--lg`/`__nav`/`__navbtn`, and `.vs-tag-deal*`; reads Deal Score tiers from `shared/deal-score.md`. All geometry measured 1:1 (panel radius 8 — corrected from the 16 estimate; perf card 93 tall; listing card 77 tall; event image 93×93 rounded-left flush). Date accent reconciled to **Indigo** (`--vs-color-tag-indigo-label`) per measurement + Order/Product-card precedent (brief suggested Cobalt). No tokens minted; nav-on-panel fill flagged (A recommended). Six open items for Vince.
- **Phase-2 restructure (July 6 2026)** — poured into the component template; layout only, zero value changes. Reference-markup prev button gained its `data-rv-prev` hook (mechanical — the spec's own behavior contract and the shipped demo both define it).
