# Banner (App)

**Platform:** APP · **Category:** Messaging · numeric social-proof strip (Urgency Banner)
**Status:** SOLIDIFIED — v1.3 (July 7 2026 — Vince, round 2: **no pulsing eye on urgency banners, both platforms** — the `--live` eye keeps the filled `iconEye` glyph but renders static; pulse keyframes + reduced-motion block removed, see Superseded values) · v1.2 (June 17 2026 — urgency-only per Vince; static-validated, pending Vince eyeball) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → **Feedback** tab → **Banner** section
**Composes:** registry icons per `shared/icons.md` — `iconTrendingDown.svg` · `iconFlame.svg` · `iconEye.svg` · **Composed by:** Production Page screen (sheet header renders a full-width, square-corner instance via a screen-scoped override)
**Web parity:** `web/messaging.md` → **Part C — Urgency Banners** (web package). The app Banner mirrors the web Urgency Banners exactly — center-aligned, page-data social-proof, non-interactive. Built app-native from app tokens; markup is not copied from web.

> A small, single-line, **center-aligned**, **non-interactive** strip that surfaces a numeric social-proof signal (`[x]`) next to a product. It is NOT a notice or confirmation surface — for persistent inline page/section state use a **Card**; for transient confirmation use the **Snackbar** (see §6).

> **Reworked June 17 2026 (Vince):** the Banner is now **urgency-only**. The previous secondary "Informational / inline banner" section (left-aligned tinted notice strip with optional action/dismiss) was **removed** at Vince's request — for persistent inline page/section state use a **Card**; for transient confirmation use the **Snackbar**. **Banner == Urgency Banner.** No more primary/secondary split.

---

## 1. Purpose & where used

A small, single-line, **center-aligned** banner that surfaces a numeric social-proof signal next to a product (event, listing, ticket group). Three variants map to three distinct data sources. The visual language is intentionally restrained — these run alongside pricing and listings, where shouty treatments harm trust. This is the App equivalent of the web Design System's Urgency Banners (`web/messaging.md` → Part C — web package).

**Render an urgency banner when:**
- The page is a **listing detail** (event page, ticket group, performer page) and there is a meaningful, recent, real number to report.
- Showing the number would help a hesitant shopper feel social validation or scarcity.
- The signal can be refreshed during the session (live viewer count) **or** is recent enough to be honest (sales in the last hour).

**Do NOT use an urgency banner when:**
- The number is < 2 — a single-data-point urgency banner reads as fabricated.
- The signal is older than 24 hours.
- The page is a checkout, account, or system surface — never push urgency at users mid-task.

> **Compliance:** the `[x]` number is page-bound and must reflect a true count for that listing. Never hardcode a placeholder, decorative, or randomized number. If the data is unavailable, hide the banner — do not show a fallback. (Demo placeholder numbers are fine in the contact sheet only.)

## 2. Anatomy

```
┌──────────────────────────────────────────────────────────────────┐  ← strip fills parent
│                  [icon 16]  [x] fans recently purchased            │
└──────────────────────────────────────────────────────────────────┘
                     ↑ icon + count + message = ONE centered inline group
                       (display:flex; justify-content:center)

Variant phrasing (locked — do not paraphrase):
  Price Drop:           "Prices dropped [x]% in the last 24 hours"
  Recently Purchased:   "[x] fans recently purchased"
  Live (Viewing):       "[x] fans viewing this event"
```

**Centering rule:** the icon + count + message render as a single centered inline group within the banner — they do **not** flow to the left edge. The banner itself fills its parent width; the content sits centered horizontally. This matches the persuasion read: the banner is a unified statement, not a left-anchored label.

| Part | Class | Required |
|---|---|---|
| Container | `.vs-banner-urgency` (+ variant modifier) | Yes |
| Leading icon | `.vs-banner-urgency__icon` (16×16, `currentColor`) | Yes — variant-locked, no swapping |
| Number `[x]` | `.vs-banner-urgency__count` (inside the message span) | Yes — page-data driven |
| Message text | `.vs-banner-urgency__msg` | Yes — variant-locked phrasing |
| Trailing action | — | **Not allowed** — non-interactive |
| Dismiss `✕` | — | **Not allowed** — not user-acknowledged |

## 3. Dimensions & tokens

### Reuse note (HARD RULE)
- **Type:** `--t-minor` for the message line; count = `--t-minor-w-med` (500). No hardcoded sizes/weights.
- **Color:** token-only. Variant tints come from existing semantic / brand-container token pairs (one exception — Recently-Purchased ink, see §4 note).
- **Icons:** reuse the registry (`assets/icons/`) — `iconTrendingDown.svg`, `iconFlame.svg`, `iconEye.svg` (all present in the app + shared icon sets). Do not introduce new icons or recolor existing ones.
- **Radius:** `--vs-radius-sm` (8px), matching alerts/chips. Do **not** invent a new radius.
- **Motion:** none — the banner is fully static on every variant; the former live-pulse was removed (Vince, July 7 2026 — no pulsing eye on urgency banners; see Superseded values).

### Sizing & layout (8px grid)

| Property | Value |
|---|---|
| Height | **30px** /* component-locked */ (fixed; single line, content vertically centered) |
| Padding (vertical) | none — height fixed at 30px |
| Padding (horizontal) | `--vs-space-lg` (16px) |
| Border radius | `--vs-radius-sm` (8px) |
| Icon size | 16×16px /* component-locked */ |
| Icon-to-text gap | `--vs-space-sm` (8px) |
| Width | Fills the parent; content centered |
| Text wrapping | None — message fits on one line |

### Type map

| Element | Type token | Treatment |
|---|---|---|
| Number `[x]` | `--t-minor-size` (14), `--t-minor-w-med` (500), `--t-minor-ls-med` | Medium weight to draw the eye to the count |
| Message text | `--t-minor-size` (14), `--t-minor-w` (400) | Calm; reads as a second-person observation |

No color split between number and message — only weight differs. No `font:` shorthand; sub-props only.

### Token summary

- **Container fills:** `--vs-color-{success|info}-container`, `--vs-color-secondary-container` + on-container inks for Price Drop / Live; `--vs-magenta-500` / `--vs-magenta-200` for Recently-Purchased ink (§4 note).
- **Layout / shape / type:** `--vs-space-*`, `--t-*`, `--vs-radius-sm`.
- **Motion:** none (the live-pulse pair `--vs-duration-loop-pulse` / `--vs-ease-standard` retired July 7 2026 — see Superseded values).

## 4. Variants & modifiers

| Variant | Icon | Message (locked phrasing) | Tint family | Use when |
|---|---|---|---|---|
| **Price Drop** | `iconTrendingDown.svg` | "Prices dropped [x]% in the last 24 hours" | Success container (green) | Listing's lowest current ask is materially below 24h trailing average |
| **Recently Purchased** | `iconFlame.svg` | "[x] fans recently purchased" | Secondary / brand container (magenta tint) | Confirmed transactions for this listing in trailing window |
| **Live — Viewing** | `iconEye.svg` | "[x] fans viewing this event" | Info container (blue) | Real-time concurrent viewers right now |

> **Color logic (locked April 2026, per Vince):** green is reserved for **positive-outcome** semantics — repurposed here for **price drops** (genuinely good news for the user). The magenta/secondary variant carries the purchase-momentum signal, where its brand-warmth cleanly distinguishes "lots of activity" from "system success". The blue/info variant carries the cool, real-time "viewing" signal.

> The three variants are **not interchangeable** — each maps to a distinct underlying data source. Picking the wrong variant misrepresents what the number means.

> **Icon registry note:** the filled `iconEye` is the documented high-emphasis "live" glyph (`shared/icons.md`) — this banner is its sanctioned use-case. No new filled assets may be introduced here without a user check-in.

### Variant — Price Drop
```
Background: --vs-color-success-container        (light #E6FFED / dark #008442 @25%)
Ink:        --vs-color-on-success-container      (light #008442 / dark green-300)
Icon:       iconTrendingDown.svg, color = currentColor (inherits ink)
Message:    "Prices dropped [x]% in the last 24 hours"
Render rule: only render when drop ≥ 5% (anything smaller feels manufactured)
```

### Variant — Recently Purchased
```
Background: --vs-color-secondary-container       (light magenta-100 / dark magenta-600)
Ink:        --vs-magenta-500 (#8F1564) in light · --vs-magenta-200 (#F7B4DF) in dark
Icon:       iconFlame.svg, color = currentColor (inherits ink)
Message:    "[x] fans recently purchased"
Data:       confirmed transactions for this listing in trailing window (default 24h)
```
> **Recently-Purchased ink note (web parity).** The generic `--vs-color-on-secondary-container` resolves to magenta-600 `#440C36` in light — far too dark, and **off** compared with the web Urgency equivalent, whose intended ink is **magenta-500 `#8F1564`** (`web/messaging.md` → Part C → Recently Purchased: "renders #8F1564" — web package). To match web, this variant binds its **light ink directly to `--vs-magenta-500`**. For **dark**, it uses **`--vs-magenta-200` `#F7B4DF`** (= what `--vs-color-on-secondary-container` already resolves to in dark), which stays legible on the dark magenta-600 container. The flame icon is `currentColor`, so it follows the text color automatically. Background stays `--vs-color-secondary-container` (light magenta-100 / dark magenta-600). **Scoped fix.** A broader alternative — globally remapping `--vs-color-on-secondary-container` → magenta-500 (would also touch tags/etc. and align with the web token note) — is flagged for Vince in the **Open questions** section at the tail of this file.

### Variant — Live (Viewing)
```
Background: --vs-color-info-container             (light #D6E6FD / dark #277CF4 @25%)
Ink:        --vs-color-on-info-container           (light #003B90 / dark cobalt-200)
Icon:       iconEye.svg, color = currentColor (inherits ink)
Message:    "[x] fans viewing this event"
Data:       concurrent active viewers on this event page right now
```

## 5. States

Static, non-interactive component — no hover/press/focus states, never focusable. Theme resolves via `[data-theme]` (Approach A) — the only dark override is the Recently-Purchased ink (raw magenta step → `--vs-magenta-200`); Price Drop and Live re-resolve through their container/on-container token pairs automatically.

| State | Trigger | Behavior |
|---|---|---|
| Icon — static, always | any variant mounted | **no animation on any urgency-banner icon.** The `--live` eye glyph renders static (Vince, July 7 2026 — no pulsing eye on urgency banners, both platforms; the former breathe + its reduced-motion block → Superseded values) |
| Data unavailable / below threshold | see §7 render rules | **render nothing** — never a fallback number |

## 6. Rules — do / don't

### Placement guidance

| Surface | Recommended variant | Notes |
|---|---|---|
| Event detail — pricing area | Live or Recently Purchased | Highest-intent surface; one banner only — never stack |
| Performer page — top of listings | Recently Purchased | Generic page-level signal; live not appropriate (no single event) |
| Ticket group detail | Recently Purchased or Price Drop | If price dropped meaningfully, prefer Price Drop (good news) |
| Search results | None | Too noisy |
| Checkout / cart | None | Hard rule |

**Stacking:** at most one urgency banner per surface. Priority: **Price Drop > Live > Recently Purchased**.

### Banner vs. neighbours — when NOT to use this

| Pattern | Lives | Lifespan | Use |
|---|---|---|---|
| **Banner** (Urgency) | inline, center-aligned | persistent while data is valid | numeric social-proof (price drop / purchases / viewers) |
| **Snackbar** | floats over content | transient, auto-dismiss | action confirmation / brief feedback |
| **Card** (notice) | inline block | persistent | richer notice w/ title + body + footer action; also covers persistent page/section state |

- No trailing action, no dismiss `✕` — the Banner is non-interactive by contract (§2).
- Icons are variant-locked — never swap a glyph across variants or recolor one.
- Platform boundary: this spec is **app-only**; the web equivalent is `web/messaging.md` → Part C (web package).

## 7. Dynamic data slots

The `[x]` token is populated server-side or via a hydration prop. The component never fetches its own data.

```ts
type UrgencyBannerData =
  | { variant: 'price-drop';          dropPercent: number; window: '24h' | '7d' }
  | { variant: 'recently-purchased';  count: number;       window: '24h' | '7d' }
  | { variant: 'live';                count: number };
```

Render rules:
1. **`recently-purchased` / `live`** — if `count < 2`, render nothing. Cap and render `400+`, `1,000+`, `999+` so values feel real.
2. **`price-drop`** — if `dropPercent < 5`, render nothing. Round to whole percent; cap display at `50%`.
3. Always pluralize to "fans".
4. The number / percent is the **only** dynamic part of the string.

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| `[x]` count / percent | integer count or whole percent | server-rendered / hydration prop; page-bound true data (§1 compliance) | caps: `400+` / `1,000+` / `999+`; percent capped at `50%` | below threshold or data unavailable → **render nothing** (never a fallback number) |
| Everything else | icon, phrasing, tint | **variant-locked — never varies** | — | — |

## 8. Copy & voice

Variant phrasing is **locked — do not paraphrase** (§2). Message lines are sentence case; the only styled span is the count (`--t-minor-w-med` weight — no color split). Always pluralize to "fans".

Connotation (`shared/brand-guidelines.md` Voice & Tone — In-the-Know): **informative, never alarmist.** The visual language is intentionally restrained — these run alongside pricing and listings, where shouty treatments harm trust. The message reads as a calm, second-person observation of market behavior; the banner does the urgency work via its presence and number, not via the verb.

## 9. Reference markup & CSS

### Reference markup

```html
<!-- Variant — Price Drop -->
<div class="vs-banner-urgency vs-banner-urgency--price-drop" role="status" aria-live="polite">
  <span class="vs-banner-urgency__icon"><svg aria-hidden="true"><!-- inline assets/icons/iconTrendingDown.svg — complete, unmodified --></svg></span>
  <span class="vs-banner-urgency__msg">Prices dropped <span class="vs-banner-urgency__count">22%</span> in the last 24 hours</span>
</div>

<!-- Variant — Recently Purchased -->
<div class="vs-banner-urgency vs-banner-urgency--recently-purchased" role="status" aria-live="polite">
  <span class="vs-banner-urgency__icon"><svg aria-hidden="true"><!-- inline assets/icons/iconFlame.svg — complete, unmodified --></svg></span>
  <span class="vs-banner-urgency__msg"><span class="vs-banner-urgency__count">400+</span> fans recently purchased</span>
</div>

<!-- Variant — Live (Viewing) -->
<div class="vs-banner-urgency vs-banner-urgency--live" role="status" aria-live="polite">
  <span class="vs-banner-urgency__icon"><svg aria-hidden="true"><!-- inline assets/icons/iconEye.svg — complete, unmodified --></svg></span>
  <span class="vs-banner-urgency__msg"><span class="vs-banner-urgency__count">1,000+</span> fans viewing this event</span>
</div>
```

### Reference CSS

```css
.vs-banner-urgency {
  display: flex; align-items: center; justify-content: center;
  gap: var(--vs-space-sm);
  width: 100%;
  height: 30px;                          /* fixed banner height */
  padding: 0 var(--vs-space-lg);
  border-radius: var(--vs-radius-sm);
  text-align: center;
  font-family: var(--t-family);
  font-size: var(--t-minor-size); font-weight: var(--t-minor-w);
  line-height: var(--t-minor-lh); letter-spacing: var(--t-minor-ls);
}
.vs-banner-urgency__icon { flex: 0 0 auto; width: 16px; height: 16px; display: inline-flex; }
.vs-banner-urgency__icon svg { width: 100%; height: 100%; display: block; }
.vs-banner-urgency__count { font-weight: var(--t-minor-w-med); letter-spacing: var(--t-minor-ls-med); }

.vs-banner-urgency--price-drop        { background: var(--vs-color-success-container);   color: var(--vs-color-on-success-container); }
/* Recently-Purchased ink bound to magenta-500 to match web (not on-secondary-container) */
.vs-banner-urgency--recently-purchased{ background: var(--vs-color-secondary-container); color: var(--vs-magenta-500); }
.vs-banner-urgency--live              { background: var(--vs-color-info-container);      color: var(--vs-color-on-info-container); }

/* dark: only Recently-Purchased ink needs an override (raw magenta step) */
[data-theme="dark"] .vs-banner-urgency--recently-purchased { color: var(--vs-magenta-200); }

/* The --live eye icon is STATIC — no pulse (Vince, July 7 2026: no pulsing eye on
   urgency banners, both platforms). The former vs-banner-urgency-pulse keyframes +
   their reduced-motion block → Superseded values. */
```

## 10. Accessibility

- `role="status"` + `aria-live="polite"` so screen readers announce updates without interrupting.
- Icon is `aria-hidden="true"` — meaning carried by the text.
- **Not focusable, not interactive.** Never wrap in a link or button.
- The icon is fully static on every variant — no animation, so no reduced-motion handling is needed (the pulse was removed July 7 2026; see Superseded values).
- Every variant uses an established container fill, pre-validated for WCAG AA at `--t-minor` size. The Recently-Purchased ink uses magenta-500 (light) / magenta-200 (dark) on the magenta container — both validated AA. Dark contrast judged on `--vs-color-surface` (#101435).

## 11. Anti-drift contract

> **You may change:** the `[x]` count/percent per the §7 data contract, and variant selection from §4 (driven by the underlying data source, never by color preference).
> **You may NOT change:** the locked variant phrasing, icon-to-variant bindings, class names, DOM structure, token bindings, states, dimensions, render-rule thresholds, placement rules, or copy-case rules — unless the task input directly specifies the change.
> **Icons:** registry SVGs from `assets/icons/` only, inlined complete and unmodified (harness byte-matched) — never hand-authored, truncated, or recolored glyphs.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only; the compliance rule (§1) still applies verbatim — never a fabricated number.

---

## Open questions

| # | Question | Status |
|---|---|---|
| 1 | **Magenta ink — scoped vs. global.** This build binds Recently-Purchased ink directly to `--vs-magenta-500` (light) / `--vs-magenta-200` (dark) — a **scoped** fix that matches web. The alternative is a **global remap** of `--vs-color-on-secondary-container` → magenta-500, which would also fix tags/etc. and align with the web token note, but is a broader change. Keep scoped, or go global? | Open — for Vince |

## Superseded values (footnote — never build from this section)

| Dropped value | Where it lived | Superseded by | Date / reason |
|---|---|---|---|
| Live-variant eye pulse — `@keyframes vs-banner-urgency-pulse` (opacity 1 → 0.55 → 1) on `.vs-banner-urgency--live .vs-banner-urgency__icon`, `--vs-duration-loop-pulse` (2400ms) + `--vs-ease-standard` infinite, plus its `prefers-reduced-motion` `animation: none` block | §3 Motion notes / §5 states / §9 Reference CSS / §10 + shipped contact-sheet demo | Static eye icon — no animation on any urgency banner, **both platforms** (web `messaging.md` Part C `--live` was corrected the same day) | July 7 2026 — Vince: no pulsing eye on urgency banners | (web package)
