# Order Card (App)

**Platform:** APP · **Category:** Containment · order-summary card (My Tickets list)
**Status:** SOLIDIFIED — v1.0 (July 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → **Cards & Lists** tab → **Order Card** specimen + the assembled "Ticket Tab — Full Screen" (**Screens** tab)
**Composes:** Tags — Inverse / Success / Warning (`components-tags-chips.md`) · performer/event thumbnail (imagery logic → `shared/performer-images.md`) · type + color + shape + elevation tokens · **Composed by:** Ticket Tab screen (`screen-ticket-tab.md`)

> A tappable **order-summary card** for the My Tickets list. Each card surfaces one order: a header row of two neutral meta tags (ticket count · order number) + a right-aligned **status** tag (Delivered / Processing / Action Required), above a body of a 78×78 event thumbnail + event name / date·time / venue. The whole card taps through to the order detail. It is **not** the notice **Card** (`components-card.md`, icon-left, 4px radius) nor the **Checkout Card** (`components-checkout-card.md`, overline + tap-to-edit): different anatomy (tag header + thumbnail + event meta). It **composes** existing primitives — Tags (Inverse / Success / Warning), type + color tokens, a thumbnail — and never restates them.

---

## 1. Purpose & where used

Surfaces one order per card in the My Tickets list (Ticket Tab screen, `screen-ticket-tab.md`) — the whole card is the tap target through to the order detail. Cards stack on the `--vs-color-background` canvas with 12px gaps (the gap is set by the screen, not the card). The Ticket Tab "Upcoming" panel shows cards with a status tag; the "Past" panel shows the same card with the status tag omitted (§4).

## 2. Anatomy

```
┌──────────────────────────────────────────────────────────┐ ← surface-bright · radius-sm (8) · elev-1 · pad 8
│ [3 Tickets] [Order #717938747]            [Delivered]     │   __header: two --inverse tags · status tag (right)
│ ┌──────┐  Usher                                           │   __body: __media (78×78) · __content
│ │ img  │  Fri Jul 18 • 8:00 PM                            │     __title (minor bold) · __when (date+time) · __venue
│ └──────┘  Soldier Field, Chicago, IL                      │
└──────────────────────────────────────────────────────────┘
```

| Part | Class | Role |
|---|---|---|
| Container | `.vs-order-card` | `surface-bright` + `--vs-elev-1`, radius `--vs-radius-sm` (8), fluid `100%`. Renders as `<a>` → whole-card tap to the order detail. |
| Header | `.vs-order-card__header` | Flex row: two meta **Inverse** tags (left) · status tag (pushed right). |
| Meta tags | **reuse `.vs-tag.vs-tag--inverse`** | "N Tickets" + "Order #…". Neutral pill (bg `on-surface`@10% / `white`@10% dark). Not interactive. |
| Status tag | **reuse `.vs-tag.vs-tag--success` / `--warning`** | Order status — right-aligned. Family driven by status (§4 table). **Optional** — omitted for **Past / completed** orders (the Ticket Tab "Past" panel shows the card with only the two meta pills). |
| Body | `.vs-order-card__body` | Flex row: media · content (`flex:1`). |
| Media | `.vs-order-card__media` | 78×78 event thumbnail, radius `--vs-radius-sm` (8), `object-fit: cover`. Fallback = `surface-dim` block. |
| Content | `.vs-order-card__content` | Stacked text lines. |
| Title | `.vs-order-card__title` | Event name — `--t-minor` **bold**, `--vs-color-on-surface`, ≤2-line clamp. |
| When | `.vs-order-card__when` | `date • time` — date span `--t-detail` med, `--vs-color-tag-indigo-label`; time span `--t-detail`, `--vs-color-on-surface-2`. |
| Venue | `.vs-order-card__venue` | `--t-detail`, `--vs-color-on-surface-2`, single-line ellipsis. |

## 3. Dimensions & tokens

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Width | — | fluid `100%` | **Fluid `100%`** of the list column. |
| Corner radius | `--vs-radius-sm` | 8px | Source-faithful. |
| Card padding | `--vs-space-sm` | 8px | Source-tight. **Flag:** normalize to 12 (`--vs-space-md`) for parity with Checkout Card? (open) |
| Vertical gap between cards | `--vs-space-md` | 12px | Set by the screen, not the card. |
| Surface | `--vs-color-surface-bright` | `white` · `#242947` | Elevated card surface. |
| Elevation | `--vs-elev-1` | dy 1 / blur 2 navy-ink shadow | Canonical navy-ink raised-card shadow. |
| Pressed fill | `--vs-color-surface-container-low` | theme-resolved | `:active` swap — see §5. |
| Header tags | reuse `.vs-tag` | h 20 · pill | Component-locked 20 / `--vs-radius-full` — owned by `components-tags-chips.md`, never restated here. |
| Meta tag gap | `--vs-space-xs` | 4px | Inter-tag gap. |
| Header → body gap | `--vs-space-sm` | 8px | — |
| Media | `78px × 78px` /* component-locked */ · `--vs-radius-sm` | 78×78 · radius 8 | `object-fit: cover`. Fallback bg `--vs-color-surface-dim`. |
| Media → content gap | `--vs-space-md` | 12px | — |
| Title | `--t-minor` · `--t-minor-w-bold` · `--vs-color-on-surface` | 14px · 700 | 2-line clamp; bold. Matches Seat-Listing title size. |
| Date (day) | `--t-detail` · `--t-detail-w-med` · **`--vs-color-tag-indigo-label`** | 12px · `#312784` · `#9B83F7` | Event-date accent = Indigo — the established app convention (Product Card date uses this exact token) + exact source match. Not Cobalt, not Magenta. |
| Time (• H:MM) | `--t-detail` · `--vs-color-on-surface-2` | 12px · gray-500 · white@70% | Same size as date; on-surface-2 ink. |
| Venue | `--t-detail` · `--vs-color-on-surface-2` | 12px · gray-500 · white@70% | Single-line ellipsis. |
| Text line gaps (title → when → venue) | `--vs-space-2xs` | 2px | `margin-top` on `__when` / `__venue`. |
| Press transition | `--vs-duration-fast` · `--vs-ease-standard` | theme-independent | `background-color` only. |

> **Indigo date vs Cobalt tabs (flag).** The source paints the active **tab** and the **dates** the same indigo (`#312784`/`#9B83F7`). We render the **tab active = Cobalt** (interactive-control rebrand, per `components-tabs.md`) and the **date = Indigo** (`--vs-color-tag-indigo-label`, per the Product Card "dates stay Indigo" decision + this source). A deliberate, systematized split — noted for the visual pass.

> **Inverting-gray note (gotcha).** Time / venue source pair is `#474B5E` (light) ↔ `#D3D3DC` (dark, gray-200). `--vs-color-on-surface-2` resolves gray-500 → white-70 in dark — reads close but not identical to `#D3D3DC`. Left on the semantic token for v1.0; add a scoped `[data-theme="dark"]` override only if the visual pass flags drift.

## 4. Variants & modifiers

One card structure; variants swap only the **status tag** in the header.

| Variant | Class (status tag) | What changes | When to choose it |
|---|---|---|---|
| Delivered (default demo) | `.vs-tag--success.vs-order-card__status` | Green status tag, label "Delivered" | Order fulfilled. |
| Processing | `.vs-tag--success.vs-order-card__status` | Green status tag, label "Processing" | Order in flight. |
| Action Required | `.vs-tag--warning.vs-order-card__status` | Orange/yellow status tag | Order needs buyer action. |
| Cancelled / Refunded *(proposed)* | `.vs-tag--error.vs-order-card__status` | Error-family tag | *(proposed — confirm the full status vocabulary; see Open questions)* |
| Past / completed | — (status tag **omitted**) | Header shows only the two meta pills | Ticket Tab "Past" panel. |

### Data semantics — consult, never invent

The status tag's **family is data-driven** by the order state — never pick a color by eye. Canonical map (source shows Delivered / Processing = green, Action Required = orange/yellow):

| Order status | Tag family | Light | Dark |
|---|---|---|---|
| **Delivered** | `.vs-tag--success` | `#E6FFED` bg · `#008442` text | `#008442`@25% · `#85E8A1` |
| **Processing** | `.vs-tag--success` | ″ | ″ |
| **Action Required** | `.vs-tag--warning` | `#FFD5C0` bg · `#D54700` text | `#FCD72D`@25% · `#FFE75C` |
| **Cancelled / Refunded** | `.vs-tag--error` *(proposed — confirm the full status vocabulary)* | error container / text | error dark pair |

Status label text is **page data** (the actual order state), never fabricated. The ticket count and order number are likewise page data. **The Ticket Tab has no Deal Score** — do not place one.

> The status→family mapping above is documented here (not invented per-build) — same principle as `shared/deal-score.md`: consult the established rule. If a new status appears, extend this table; don't hand-pick a color.

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| Default | — | `surface-bright` + `--vs-elev-1`. |
| Pressed | `:active` (app press/release — no hover) | Background swaps to `--vs-color-surface-container-low`; **no scale**. Transition `--vs-duration-fast` / `--vs-ease-standard`. |
| Focus | `:focus-visible` | 2px solid `--vs-color-primary` outline, `outline-offset: 2px` (token-bound Cobalt). |

Renders once; light/dark resolve via `[data-theme]` (Approach A) — never side-by-side markup.

## 6. Rules — do / don't

- **Tags are reused, never hand-rolled.** Meta pills = `.vs-tag--inverse`; status = `.vs-tag--success` / `--warning` / `--error` (`components-tags-chips.md`). Never hand-roll a pill, and never restate tag styling here.
- **Status family is data-driven** (§4 canonical map) — never pick a color by eye.
- **The Ticket Tab has no Deal Score** — do not place one.
- **Type / color / shape / elevation** — semantic tokens only; no raw values. Date accent = `--vs-color-tag-indigo-label` (shared with Product Card).
- **Thumbnail** — **performer/event image** (the event hero, square-cropped to 78×78), unmodified; `surface-dim` fallback on load-fail. Resolve imagery through `shared/performer-images.md` (§7). (Not the seat-view image — that's for Seat Listing, `components-seat-listing.md`.)
- **Spacing between cards belongs to the screen** (`screen-ticket-tab.md`, 12px gaps on the `--vs-color-background` canvas), not the card.
- **When NOT to use:** a notice/message container → **Card** (`components-card.md`); a tap-to-edit checkout summary row → **Checkout Card** (`components-checkout-card.md`); a ticket listing with price/deal-score → **Seat Listing** (`components-seat-listing.md`).
- Platform boundary: this spec is app-only; there is no web Order Card equivalent.

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Ticket-count pill | "N Tickets" | Page data (order) — never fabricated | — (short, fixed format) | Always present. |
| Order-number pill | "Order #XXXXXXXXX" | Page data — never fabricated | — | Always present. |
| Status tag | Delivered / Processing / Action Required | Page data; family via the §4 canonical map — never by eye | — | **Omitted entirely** for Past / completed orders. |
| Thumbnail | Performer/event hero image, square crop | `shared/performer-images.md` — catalog-first, scrape-and-append on a miss; never a hand-picked hardcoded URL. Square placement 78×78 (request 2× = 156). | `object-fit: cover` | `--vs-color-surface-dim` block on image-fail. |
| Title | Event name | Page data | 2-line clamp; a wrapped title grows the card ~18px | — |
| Date | e.g. "Fri Jul 18" | Page data | Truncates with ellipsis (with time) — don't shrink type | — |
| Time | e.g. "• 8:00 PM" | Page data | ″ | — |
| Venue | "Venue, City, ST" | Page data | Single-line ellipsis — don't shrink type | — |

Never varies: DOM structure, 78×78 media size, tag placement, and the status→family map (§4). No Deal Score, ever, on this card.

## 8. Copy & voice

- **Status labels** are the canonical system vocabulary (§4): "Delivered", "Processing", "Action Required" — Title Case, page data, never reworded or fabricated.
- **Meta pills** follow the shipped formats exactly: `N Tickets` · `Order #XXXXXXXXX`.
- **Date · time** format (from the shipped demo): abbreviated weekday + month + day (`Fri Jul 18`), then a bullet-separated 12-hour time (`• 8:00 PM`).
- **Venue** renders `Venue Name, City, ST`.
- All text slots are factual order data — no generated marketing copy. Connotation (per `shared/brand-guidelines.md` Voice & Tone): In-the-Know — plain and informative; any urgency is carried by the warning tag family + its label, never by alarmist wording.

## 9. Reference markup & CSS

**Default (Upcoming — Delivered):**

```html
<a class="vs-order-card" href="#order-717938747">
  <div class="vs-order-card__header">
    <span class="vs-tag vs-tag--inverse">3 Tickets</span>
    <span class="vs-tag vs-tag--inverse">Order #717938747</span>
    <span class="vs-tag vs-tag--success vs-order-card__status">Delivered</span>
  </div>
  <div class="vs-order-card__body">
    <span class="vs-order-card__media">
      <!-- Performer/event image, square-cropped — resolve via shared/performer-images.md (§7):
           catalog performer + face-crop URL contract (only w_/h_ vary — w_156,h_156 for the 78×78 @2x thumb). -->
      <img src="https://media.vsstatic.com/image/upload/if_fc_gte_1/g_auto,q_auto,c_fill,w_156,h_156/if_else/g_center,q_auto,c_fill,w_156,h_156/if_end/dpr_auto,f_auto/hero/event/concerts/2654-usher/usher-tickets-9.jpg" alt="" width="78" height="78" loading="lazy">
    </span>
    <div class="vs-order-card__content">
      <p class="vs-order-card__title">Usher</p>
      <p class="vs-order-card__when">
        <span class="vs-order-card__date">Fri Jul 18</span>
        <span class="vs-order-card__time">• 8:00 PM</span>
      </p>
      <p class="vs-order-card__venue">Soldier Field, Chicago, IL</p>
    </div>
  </div>
</a>
```

Status variants swap only the status tag's family class: `vs-tag--warning` ("Action Required"), `vs-tag--success` ("Processing"). A 2-line title (e.g. a long festival name) wraps and clamps at 2 lines — the card grows ~18px.

**Past / completed (status tag omitted):**

```html
<a class="vs-order-card" href="#order-717930012">
  <div class="vs-order-card__header">
    <span class="vs-tag vs-tag--inverse">2 Tickets</span>
    <span class="vs-tag vs-tag--inverse">Order #717930012</span>
  </div>
  <div class="vs-order-card__body">
    <span class="vs-order-card__media">
      <img src="https://media.vsstatic.com/image/upload/if_fc_gte_1/g_auto,q_auto,c_fill,w_156,h_156/if_else/g_center,q_auto,c_fill,w_156,h_156/if_end/dpr_auto,f_auto/hero/event/concerts/30249-charli-xcx/charli-xcx-tickets-11.jpg" alt="" width="78" height="78" loading="lazy">
    </span>
    <div class="vs-order-card__content">
      <p class="vs-order-card__title">Charli XCX</p>
      <p class="vs-order-card__when">
        <span class="vs-order-card__date">Sat Nov 30</span>
        <span class="vs-order-card__time">• 8:00 PM</span>
      </p>
      <p class="vs-order-card__venue">Allegiant Stadium, Las Vegas, NV</p>
    </div>
  </div>
</a>
```

```css
/* ── Container — elevated surface-bright card ── */
.vs-order-card {
  display: block;
  box-sizing: border-box;
  width: 100%;                                   /* fluid */
  padding: var(--vs-space-sm);                   /* 8 — source-tight (flag: 12 for Checkout parity) */
  border-radius: var(--vs-radius-sm);            /* 8 */
  background: var(--vs-color-surface-bright);    /* white / #242947 */
  box-shadow: var(--vs-elev-1);
  color: var(--vs-color-on-surface);
  text-decoration: none;
  transition: background-color var(--vs-duration-fast) var(--vs-ease-standard);
}
.vs-order-card:active { background: var(--vs-color-surface-container-low); }
.vs-order-card:focus-visible { outline: 2px solid var(--vs-color-primary); outline-offset: 2px; }

/* ── Header — meta tags + status ── */
.vs-order-card__header {
  display: flex;
  align-items: center;
  gap: var(--vs-space-xs);                        /* 4 — between meta tags */
  margin-bottom: var(--vs-space-sm);              /* 8 — header → body */
}
.vs-order-card__status { margin-left: auto; }     /* push status tag to the right edge */

/* ── Body — media + content ── */
.vs-order-card__body {
  display: flex;
  align-items: flex-start;
  gap: var(--vs-space-md);                        /* 12 — media → content */
}
.vs-order-card__media {
  flex: none;
  width: 78px; height: 78px;                      /* component-locked — source thumbnail */
  border-radius: var(--vs-radius-sm);             /* 8 */
  overflow: hidden;
  background: var(--vs-color-surface-dim);        /* image-fail fallback */
}
.vs-order-card__media img { width: 100%; height: 100%; object-fit: cover; display: block; }

.vs-order-card__content { flex: 1 1 auto; min-width: 0; }

/* Title — event name, minor bold, 2-line clamp */
.vs-order-card__title {
  margin: 0;
  font-size: var(--t-minor-size);                 /* 14 */
  font-weight: var(--t-minor-w-bold);             /* 700 */
  line-height: var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls-bold);
  color: var(--vs-color-on-surface);
  display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 2; overflow: hidden;
}

/* When — date (indigo, med) + time (on-surface-2) */
.vs-order-card__when {
  margin: var(--vs-space-2xs) 0 0;                /* 2 */
  font-size: var(--t-detail-size);                /* 12 */
  line-height: var(--t-detail-lh);
  letter-spacing: var(--t-detail-ls);
}
.vs-order-card__date { font-weight: var(--t-detail-w-med); color: var(--vs-color-tag-indigo-label); }  /* #312784 / #9B83F7 */
.vs-order-card__time { font-weight: var(--t-detail-w); color: var(--vs-color-on-surface-2); }

/* Venue — detail, on-surface-2, single line */
.vs-order-card__venue {
  margin: var(--vs-space-2xs) 0 0;                /* 2 */
  font-size: var(--t-detail-size);                /* 12 */
  font-weight: var(--t-detail-w);
  line-height: var(--t-detail-lh);
  letter-spacing: var(--t-detail-ls);
  color: var(--vs-color-on-surface-2);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}

/* Dark values resolve via [data-theme="dark"] — no theme-specific color here. */
```

## 10. Accessibility

- **Whole-card tap.** The card is an `<a>` (RN `Pressable` in production) wrapping everything; the whole surface is the hit area → order detail. `:active` swaps to `--vs-color-surface-container-low` (no scale); `:focus-visible` shows a token-bound Cobalt outline.
- **Status is color-independent.** The status is carried by the tag **label text** (Delivered / Processing / Action Required) as well as the family color — not color alone.
- **Thumbnail is decorative** (`alt=""`) — the title carries the event name for assistive tech.
- **Text overflow.** Title clamps to 2 lines; date/time and venue truncate with ellipsis (don't shrink type).
- **Theme.** Renders once; light/dark resolve via `[data-theme]`. Dark contrast is judged against the raised card surface (`#242947`), not the page canvas (`#101435`).

## 11. Anti-drift contract

> **You may change:** content in the §7 slots, and the status-tag variant per the §4 data-driven map (including omitting it for Past orders).
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions (78×78 media, 8px padding), tag families outside the §4 map, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Open questions for Vince

1. **Card padding — 8 (source) or 12 (Checkout parity)?** Shipped at 8 (`--vs-space-sm`, source-faithful). Recommendation: confirm at visual pass; normalize to 12 if cross-card consistency is preferred.
2. **Full order-status vocabulary + family map.** Documented Delivered/Processing → Success, Action Required → Warning; proposed Cancelled/Refunded → Error. Confirm the complete status set so the table is authoritative.
3. **Dark time/venue ink** — on-surface-2 (white-70) vs a source-exact `#D3D3DC` override. Visual-pass call.
