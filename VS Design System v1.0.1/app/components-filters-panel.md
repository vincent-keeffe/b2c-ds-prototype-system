# Filters Panel (App)

**Platform:** APP · **Category:** Production-Page group · composed filter surface (sheet body)
**Status:** SOLIDIFIED — v1.0 (June 2026, Production Page) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Classes:** `.vs-filters-panel`, `__group`, `__heading`, `__tickets`, `__price`, `__row`, `__row-icon`, `__row-text`, `__row-title`, `__row-desc`
**Demo:** `vs-app-contact-sheet.html` → Screens → Production Page · Filters Panel
**Composes:** Chips — single-select group (`components-tags-chips.md` Part B) · Price lockup + Range Slider (`.vs-price-slider` / `.vs-slider--range`, `components-inputs.md` PART E) · Checkbox (`.vs-checkbox`, `components-inputs.md` PART B) · Seat Listing trust-glyph classes (`.vs-si-badge--instant`/`--seller`, `components-seat-listing.md`) · icons `iconTickets` · `iconInstantTicket` · `iconSuperSeller` · `iconEyeView` · `iconWheelchair` (`assets/icons/`)
**Composed by:** Bottom Sheet (`components-sheet.md`) — this panel is the sheet body; opened from the Filters Row (`components-filter-row.md`)

> The full filter control set for a Production Page, presented in a Bottom Sheet body. Opened by the Filters Row toggle. Three stacked groups separated by inset dividers. It is NOT the Filters Row (`components-filter-row.md`): the row's chips are quick shortcuts — this panel is the complete editor.

---

## 1. Purpose & where used

Use as the sheet body when the user opens "all filters" from the Filters Row. It collects every filter in one scrollable surface: ticket quantity, price range, and boolean "additional" filters. The Filters Row chips are quick shortcuts; this panel is the complete editor. Host it in `components-sheet.md` (half- or full-height; the matching header is Header System variant 5, `.vs-sheet__header--filter`).

## 2. Anatomy

```
Number of Tickets
[🎟 Any] [🎟 1] [🎟 2] … [🎟 7] [🎟 8+]      ← single-select ticket chips, Any…8+ (horizontal scroll)
──────────────────────────────────────────────
Price Per Ticket
●━━━━━━━━━━━━━━━━━━━━━━━●                          ← range slider (reused)
[ Minimum  $27 ] [ Maximum  $4,500+ ]              ← Min/Max inputs (reused lockup)
──────────────────────────────────────────────
Additional Filters
⚡ Instant Delivery        Available in minutes.        [ ]   ← icon + title + desc + checkbox
✔ Super Seller            Experienced, top-rated…        [ ]
👁 Recently Viewed         Pick up where you left off.    [ ]
♿ ADA Accessible          Wheelchair-accessible seating. [ ]
```

*Copy in this sketch is abbreviated for layout — authoritative slot copy is in §7 / §9.*

| Part | Class | Notes |
|---|---|---|
| Panel | `.vs-filters-panel` | vertical flex; the sheet body slot |
| Group | `.vs-filters-panel__group` | 16px vertical padding; `+ group` gets a 1px `--vs-color-outline` top divider (inset by group padding) |
| Group heading | `.vs-filters-panel__heading` | `--t-subhead-w-bold` (18/700), 16px side padding |
| Ticket chips | `.vs-filters-panel__tickets` + `.vs-chip` | **Single-Select Chip group** (`components-tags-chips.md` Part B): **Any · 1 · 2 · 3 · 4 · 5 · 6 · 7 · 8+** — horizontal **scroll** (only the first few fit a phone). Exactly one selected at a time (`aria-pressed="true"`), re-tapping the active one keeps it. Selected = base `--vs-color-primary-container` fill + `--vs-color-on-primary-container` ink (no checkmark); **unselected label + icon = `--vs-color-primary`** (Cobalt, matches Section Filters / Filter Row). **Every chip** carries a leading `iconTickets` (horizontal admission ticket — NOT the diagonal `iconTicket`). Wire single-select with `data-single-select` on the group. |
| Price | `.vs-filters-panel__price` | hosts the reused `.vs-price-slider` (range slider + Min/Max inputs) |
| Row | `.vs-filters-panel__row` (on a `.vs-checkbox` label) | icon + text block + trailing checkbox; 16px side / 12px vertical padding |
| Row icon | `.vs-filters-panel__row-icon` | 24px; color = on-surface by default, `--primary` modifier for Cobalt; `vs-si-badge--instant`/`--seller` for the green/blue trust glyphs |
| Row text | `__row-text` / `__row-title` / `__row-desc` | title `--t-body-w-bold`, description `--t-minor` at `--vs-color-on-surface-2` |
| Checkbox | `.vs-checkbox__chrome` (reused) | pinned right (`margin-left:auto`) |

## 3. Dimensions & tokens

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Group vertical padding | `--vs-space-lg` | 16px | `__group` padding: `16 0` |
| Side padding (heading · tickets · price · rows) | `--vs-space-lg` | 16px | shared horizontal inset — this is what insets the divider |
| Group divider | 1px solid `--vs-color-outline` | `#D3D3DC` · white @ 30% (`#FFFFFF4C`) | `__group + __group` top border only |
| Heading type | `--t-subhead-size` · `--t-subhead-w-bold` · `--t-subhead-lh` | 18/700 | ink `--vs-color-on-surface` |
| Heading margin-bottom | `--vs-space-sm` | 8px | |
| Ticket chip gap | `--vs-space-sm` | 8px | chips are `flex: none` — they scroll, never shrink |
| Ticket unselected ink | `--vs-color-primary` | `#1C6CDC` · `#277CF4` | label + leading icon (Cobalt) |
| Ticket selected | base `.vs-chip[aria-pressed="true"]` — `--vs-color-primary-container` bg · `--vs-color-on-primary-container` ink | `#D6E6FD` / `#003B90` (light) | inherited from the Chip base (`components-tags-chips.md` Part B, incl. its dark treatment) — **never restated here** |
| Row gap | `--vs-space-md` | 12px | icon ↔ text ↔ checkbox |
| Row padding | `--vs-space-md` / `--vs-space-lg` | 12px vertical · 16px side | |
| Title ↔ desc gap | `--vs-space-2xs` | 2px | |
| Row icon box | `24px` /* component-locked */ | — | box + nested svg; no icon-size token exists |
| Row title | `--t-body-size` · `--t-body-w-bold` · `--t-body-lh` | 16/700 | ink `--vs-color-on-surface` |
| Row description | `--t-minor-size` · `--t-minor-w` · `--t-minor-lh` | 14/400 | ink `--vs-color-on-surface-2` (`#474B5E` · white @ 70%) |
| Trust glyph — Instant | class `.vs-si-badge--instant` → `--vs-color-on-success-container` light · `--vs-green-400` dark | `#008442` · `#4AC76D` | color logic → `components-seat-listing.md` (trust badges) |
| Trust glyph — Seller | class `.vs-si-badge--seller` → `--vs-color-on-primary-container` light · `--vs-teal-400` dark | `#003B90` · `#13BDC3` | color logic → `components-seat-listing.md` (trust badges) |

Source note: selected ticket fill is Indigo `#D9D6FD` → `--vs-color-primary-container`; slider track/ring Indigo `#5D50CB` → Cobalt; Min/Max inputs are the reused outlined inputs (gray-500 border). Instant `#008442` and Super-Seller `#003B90` reuse the Seat Listing trust-badge colors (theme-flip to green-400 / teal-400 in dark).

No scoped `--vs-filters-panel-*` vars; no radius, elevation, or motion tokens of its own — every surface, corner, and animation belongs to the composed primitives or the hosting sheet.

## 4. Variants & modifiers

The panel itself has no size or layout variants — it fills the sheet body at fluid width. The only modifier axis is the **row-icon color treatment**:

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Row icon — default | `.vs-filters-panel__row-icon` | `--vs-color-on-surface` ink | neutral filters (e.g. ADA Accessible) |
| Row icon — primary | `.vs-filters-panel__row-icon--primary` | `--vs-color-primary` (Cobalt) ink | brand-ink filters (e.g. Recently Viewed) |
| Row icon — trust Instant | `.vs-filters-panel__row-icon.vs-si-badge--instant` | green trust color (see §3) | the Instant Delivery row only |
| Row icon — trust Seller | `.vs-filters-panel__row-icon.vs-si-badge--seller` | blue trust color (see §3) | the Super Seller row only |

Groups (`__group`) are repeatable — the inset top divider between consecutive groups comes from the `__group + __group` sibling selector automatically; never add divider markup.

## 5. States

| State | Trigger | Behavior |
|---|---|---|
| Ticket default / selected | tap; `aria-pressed="true"` | Base chip / selected → primary-container fill. One selected at a time; re-tapping the active chip keeps it. Wired via `data-single-select` on the group. |
| Slider | drag / arrow keys | Full Range Slider behavior (drag both thumbs; two-way bound to Min/Max inputs) — see `components-inputs.md` PART E. |
| Checkbox row | tap anywhere on the row | Reuses Checkbox states (unchecked/checked + press state-layer halo). Whole row is the label (tap anywhere toggles). |
| Dark | `[data-theme="dark"]` on `<body>` | Surfaces, inks, primary-container, trust glyphs all theme-resolve; map colors n/a here. Never side-by-side markup. |

All interactive states belong to the composed primitives (Chip, Slider, Checkbox) — this panel adds **no** states of its own.

## 6. Rules — do / don't

- **Compose, never restate.** The ticket chips are the base `.vs-chip`; the selected state is the base `.vs-chip[aria-pressed]` (primary-container fill + on-primary-container ink) — do NOT restate it in panel CSS. The price block is the `components-inputs.md` PART E Price lockup verbatim. Each boolean row is a real `.vs-checkbox` label — never a hand-rolled toggle.
- **Every ticket chip carries a leading `iconTickets`** (horizontal admission ticket — NOT the diagonal `iconTicket`).
- Trust glyphs keep their Seat Listing colors via the **compound selector** `.vs-filters-panel__row-icon.vs-si-badge--*` — it must win over the row-icon on-surface default (equal specificity + later-in-file would otherwise render them on-surface).
- The whole additional-filter row is the checkbox `<label>` — icon, text, and box all toggle it.
- Dividers between groups come from `__group + __group`; the 16px group side padding is what makes them read inset. No divider elements.
- Wire single-select with `data-single-select` on the ticket group; exactly one `aria-pressed="true"` at a time.
- **When NOT to use this:** quick one-tap filter shortcuts on the page itself → Filters Row (`components-filter-row.md`); this panel is only ever a sheet body, never inline page content.
- Platform boundary: this spec is app-only (Production-Page group); no web equivalent is specified.

## 7. Dynamic data slots

Ticket counts, price bounds, and the additional-filter list are page-data. The ticket row scrolls horizontally; the panel scrolls vertically inside the sheet body while the sheet handle/header/footer pin. Descriptions wrap to multiple lines (the row aligns icon + text to the top). A sheet footer (outside this panel) typically carries a "Show N results" / "Apply" Contained button.

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Ticket chips | Canonical label set **Any · 1 · 2 · 3 · 4 · 5 · 6 · 7 · 8+**; which one is pre-selected | page data (selection state only — the label set does not vary) | horizontal scroll; chips `flex: none`, never wrap or shrink | not specified |
| Price bounds | Min/Max values (demo: `$27` / `$4,500+`) | page data — the production's listing bounds; slider two-way bound to the inputs | currency formatting + the `+` at the max bound are owned by the Price lockup (`components-inputs.md` PART E) | not specified |
| Additional-filter rows | Which boolean filters appear + each checked state | page data | descriptions wrap to multiple lines; icon + text top-aligned | not specified |
| Group headings | Fixed copy: "Number of Tickets" · "Price Per Ticket" · "Additional Filters" | static — never varies | — | — |

Never varies: group order (tickets → price → additional), the row anatomy, the `iconTickets` glyph on every chip, single-select behavior. No performer imagery in this component.

## 8. Copy & voice

| Text slot | Case rule | Canonical copy (shipped demo) |
|---|---|---|
| Group headings | Title Case | "Number of Tickets" · "Price Per Ticket" · "Additional Filters" |
| Ticket chip labels | Title Case single word / bare numerals | "Any", "1"–"7", "8+" |
| Row titles | Title Case | "Instant Delivery" · "Super Seller" · "Recently Viewed" · "ADA Accessible" |
| Row descriptions | Sentence case, terminal period | "Available in your account in minutes." · "Super sellers are experienced, highly rated sellers committed to providing exceptional tickets and service." · "Show your previously viewed tickets and pick up where you left off." · "Wheelchair & disability-accessible seating." (`&amp;` in markup) |
| Input labels | Title Case (owned by the Price lockup) | "Minimum" · "Maximum" |

Generated copy follows `shared/brand-guidelines.md` Voice & Tone (Celebratory · Relatable · In-the-Know). Descriptions here are **In-the-Know**: one short, benefit-led sentence that explains what the filter does — informative and reassuring, never salesy or alarmist.

## 9. Reference markup & CSS

Copy-paste-ready sheet-body content, matching the shipped demo. Fill only the §7 slots.

```html
<div class="vs-filters-panel">

  <!-- Group 1 — Number of Tickets (single-select chip group; every chip leads with iconTickets) -->
  <div class="vs-filters-panel__group">
    <p class="vs-filters-panel__heading">Number of Tickets</p>
    <!-- iconTickets defined once as a symbol; every chip <use>s it (asset: assets/icons/iconTickets.svg, as-is) -->
    <svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="ic-tickets" viewBox="0 0 24 24"><path d="M5 6C3.89688 6 3 6.89688 3 8V9.87813C3 10.1969 3.2 10.4781 3.5 10.5844C4.08438 10.7906 4.5 11.3469 4.5 12C4.5 12.6531 4.08438 13.2094 3.5 13.4156C3.2 13.5219 3 13.8062 3 14.1219V16C3 17.1031 3.89688 18 5 18H19C20.1031 18 21 17.1031 21 16V14.1219C21 13.8031 20.8 13.5219 20.5 13.4156C19.9156 13.2094 19.5 12.6531 19.5 12C19.5 11.3469 19.9156 10.7906 20.5 10.5844C20.8 10.4781 21 10.1938 21 9.87813V8C21 6.89688 20.1031 6 19 6H5ZM4.5 8C4.5 7.725 4.725 7.5 5 7.5H19C19.275 7.5 19.5 7.725 19.5 8V9.40312C18.6031 9.92187 18 10.8906 18 12C18 13.1094 18.6031 14.0813 19.5 14.5969V16C19.5 16.275 19.275 16.5 19 16.5H5C4.725 16.5 4.5 16.275 4.5 16V14.5969C5.39687 14.0781 6 13.1094 6 12C6 10.8906 5.39687 9.91875 4.5 9.40312V8ZM15.5 13.5H8.5V10.5H15.5V13.5ZM7 10V14C7 14.5531 7.44688 15 8 15H16C16.5531 15 17 14.5531 17 14V10C17 9.44688 16.5531 9 16 9H8C7.44688 9 7 9.44688 7 10Z" fill="currentColor"/></symbol></svg>
    <div class="vs-filters-panel__tickets" role="group" aria-label="Number of tickets" data-single-select>
      <button class="vs-chip" type="button" aria-pressed="true"><span class="vs-chip__leading"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#ic-tickets"/></svg></span>Any</button>
      <button class="vs-chip" type="button"><span class="vs-chip__leading"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#ic-tickets"/></svg></span>1</button>
      <button class="vs-chip" type="button"><span class="vs-chip__leading"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#ic-tickets"/></svg></span>2</button>
      <button class="vs-chip" type="button"><span class="vs-chip__leading"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#ic-tickets"/></svg></span>3</button>
      <button class="vs-chip" type="button"><span class="vs-chip__leading"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#ic-tickets"/></svg></span>4</button>
      <button class="vs-chip" type="button"><span class="vs-chip__leading"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#ic-tickets"/></svg></span>5</button>
      <button class="vs-chip" type="button"><span class="vs-chip__leading"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#ic-tickets"/></svg></span>6</button>
      <button class="vs-chip" type="button"><span class="vs-chip__leading"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#ic-tickets"/></svg></span>7</button>
      <button class="vs-chip" type="button"><span class="vs-chip__leading"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#ic-tickets"/></svg></span>8+</button>
    </div>
  </div>

  <!-- Group 2 — Price Per Ticket (the components-inputs.md PART E Price lockup, verbatim) -->
  <div class="vs-filters-panel__group">
    <p class="vs-filters-panel__heading">Price Per Ticket</p>
    <div class="vs-filters-panel__price">
      <div class="vs-price-slider">
        <div class="vs-price-slider__track-row">
          <div class="vs-slider vs-slider--range" data-min="27" data-max="4500">
            <div class="vs-slider__track" aria-hidden="true"></div>
            <div class="vs-slider__fill" aria-hidden="true"></div>
            <div class="vs-slider__thumb" data-handle="low"  role="slider" tabindex="0" aria-valuemin="27" aria-valuemax="4500" aria-valuenow="27"   aria-label="Minimum price"></div>
            <div class="vs-slider__thumb" data-handle="high" role="slider" tabindex="0" aria-valuemin="27" aria-valuemax="4500" aria-valuenow="4500" aria-label="Maximum price"></div>
          </div>
        </div>
        <div class="vs-price-slider__inputs">
          <div class="vs-input vs-input--outlined vs-input--has-value" data-live>
            <div class="vs-input__field"><div class="vs-input__center">
              <span class="vs-input__label">Minimum</span>
              <input class="vs-input__value" data-price-input="low" value="$27" inputmode="numeric" aria-label="Minimum price">
            </div></div>
          </div>
          <div class="vs-input vs-input--outlined vs-input--has-value" data-live>
            <div class="vs-input__field"><div class="vs-input__center">
              <span class="vs-input__label">Maximum</span>
              <input class="vs-input__value" data-price-input="high" value="$4,500+" inputmode="numeric" aria-label="Maximum price">
            </div></div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- Group 3 — Additional Filters (each row = a .vs-checkbox label; icons: assets/icons/, inlined as-is) -->
  <div class="vs-filters-panel__group">
    <p class="vs-filters-panel__heading">Additional Filters</p>

    <!-- Instant Delivery — trust glyph iconInstantTicket, green via .vs-si-badge--instant -->
    <label class="vs-checkbox vs-filters-panel__row">
      <span class="vs-filters-panel__row-icon vs-si-badge--instant"><svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path fill-rule="evenodd" clip-rule="evenodd" d="M8 14C11.3137 14 14 11.3137 14 8C14 4.68629 11.3137 2 8 2C4.68629 2 2 4.68629 2 8C2 11.3137 4.68629 14 8 14ZM10.8002 6.9508C10.8655 6.95079 10.9255 6.98723 10.9555 7.04528C10.9857 7.10357 10.9807 7.17382 10.9426 7.22725L7.44314 12.1265C7.3948 12.1943 7.30531 12.2187 7.22924 12.1847C7.15317 12.1507 7.11163 12.0678 7.12994 11.9865L7.78224 9.05046H5.20105C5.13508 9.0508 5.07453 9.01401 5.04444 8.9553C5.01435 8.8966 5.01983 8.82596 5.05862 8.7726L8.55806 3.87339C8.60641 3.80553 8.69589 3.78117 8.77196 3.81517C8.84803 3.84917 8.88957 3.93209 8.87126 4.01337L8.21897 6.9508H10.8002Z" fill="currentColor"/></svg></span>
      <span class="vs-filters-panel__row-text">
        <span class="vs-filters-panel__row-title">Instant Delivery</span>
        <span class="vs-filters-panel__row-desc">Available in your account in minutes.</span>
      </span>
      <input type="checkbox" class="vs-checkbox__native">
      <span class="vs-checkbox__chrome"><span class="vs-checkbox__state-layer" aria-hidden="true"></span><span class="vs-checkbox__box"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5.5 12.5 L10 17 L18.5 7.5" stroke="var(--vs-color-on-primary)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span></span>
    </label>

    <!-- Super Seller — trust glyph iconSuperSeller, blue via .vs-si-badge--seller -->
    <label class="vs-checkbox vs-filters-panel__row">
      <span class="vs-filters-panel__row-icon vs-si-badge--seller"><svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path fill-rule="evenodd" clip-rule="evenodd" d="M12.634 6.36798L13.593 7.13918L13.592 7.14075C13.8499 7.34793 14 7.66093 14 7.99178C14 8.32263 13.8499 8.63563 13.592 8.84282L12.633 9.61402C12.4809 9.73581 12.4021 9.92714 12.4242 10.1207L12.5573 11.3448C12.5935 11.6739 12.4783 12.0017 12.2441 12.2358C12.0099 12.4698 11.6821 12.5849 11.353 12.5486L10.1294 12.4155C9.93598 12.3941 9.74497 12.4728 9.62276 12.6242L8.85156 13.5833C8.64437 13.8412 8.33137 13.9913 8.00052 13.9913C7.66967 13.9913 7.35668 13.8412 7.14949 13.5833L6.37724 12.6227C6.25509 12.4711 6.06403 12.3924 5.87058 12.4139L4.64647 12.547C4.31734 12.5832 3.98959 12.468 3.75551 12.2338C3.52143 11.9996 3.40636 11.6718 3.4427 11.3427L3.57576 10.1191C3.59769 9.92561 3.51891 9.73436 3.36704 9.61246L2.408 8.84125C2.15005 8.63406 2 8.32107 2 7.99022C2 7.65937 2.15005 7.34637 2.408 7.13918L3.36809 6.36746C3.52004 6.24561 3.59884 6.05432 3.5768 5.8608L3.44375 4.63721C3.40754 4.30808 3.52276 3.98032 3.75694 3.74624C3.99112 3.51216 4.31892 3.39709 4.64803 3.43344L5.87163 3.56493C6.06516 3.58707 6.2565 3.50825 6.37828 3.35622L7.14949 2.39769C7.36327 2.15067 7.67384 2.00873 8.00052 2.00873C8.32721 2.00873 8.63777 2.15067 8.85156 2.39769L9.62276 3.35622C9.74497 3.50768 9.93598 3.58637 10.1294 3.56493L11.3546 3.43344C11.6837 3.39724 12.0115 3.51245 12.2455 3.74663C12.4796 3.98081 12.5947 4.30862 12.5583 4.63773L12.4253 5.86132C12.4038 6.05477 12.4825 6.24583 12.634 6.36798ZM7.53676 9.95237C7.80233 9.93342 8.0471 9.80172 8.20924 9.59054L10.3313 6.76141C10.4432 6.61227 10.467 6.4148 10.3938 6.24336C10.3205 6.07193 10.1614 5.95259 9.97633 5.93029C9.79125 5.90799 9.60834 5.98613 9.49649 6.13526L7.45682 8.8543L6.28227 7.67975C6.15127 7.54411 5.95726 7.48971 5.77483 7.53746C5.5924 7.58521 5.44993 7.72769 5.40218 7.91012C5.35442 8.09255 5.40882 8.28655 5.54447 8.41756L6.81972 9.68968C7.0102 9.87571 7.27118 9.97132 7.53676 9.95237Z" fill="currentColor"/></svg></span>
      <span class="vs-filters-panel__row-text">
        <span class="vs-filters-panel__row-title">Super Seller</span>
        <span class="vs-filters-panel__row-desc">Super sellers are experienced, highly rated sellers committed to providing exceptional tickets and service.</span>
      </span>
      <input type="checkbox" class="vs-checkbox__native">
      <span class="vs-checkbox__chrome"><span class="vs-checkbox__state-layer" aria-hidden="true"></span><span class="vs-checkbox__box"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5.5 12.5 L10 17 L18.5 7.5" stroke="var(--vs-color-on-primary)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span></span>
    </label>

    <!-- Recently Viewed — iconEyeView, Cobalt via __row-icon--primary -->
    <label class="vs-checkbox vs-filters-panel__row">
      <span class="vs-filters-panel__row-icon vs-filters-panel__row-icon--primary"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M11.999 6.00103C14.906 5.95743 18.1335 7.74487 20.5195 10.3204C21.16 11.0185 21.1599 12.0792 20.5176 12.7793C18.2106 15.272 15.121 17.0351 12.2832 17.0987H11.7334C8.87625 17.0349 5.78703 15.2715 3.48046 12.7774C2.83998 12.0793 2.84012 11.0185 3.48241 10.3184C5.86321 7.74568 9.09163 5.95737 11.999 6.00103ZM11.9883 7.24224C9.4996 7.20102 6.57894 8.81713 4.41894 11.1514C4.21173 11.3773 4.21243 11.7204 4.41796 11.9444C6.57567 14.2776 9.47864 15.8998 12.0088 15.8584C14.5177 15.8999 17.4221 14.2781 19.5801 11.9463C19.787 11.7206 19.7869 11.3779 19.582 11.1543C17.4169 8.81723 14.4972 7.20102 12.0088 7.24224H11.9883ZM11.999 8.19048C12.9066 8.19035 13.7773 8.54468 14.4189 9.17485C15.0605 9.80508 15.4204 10.6598 15.4199 11.5508C15.4193 13.4059 13.8875 14.9096 11.998 14.9092C10.1087 14.9088 8.57723 13.4048 8.57714 11.5499C8.57731 9.69469 10.1097 8.19055 11.999 8.19048ZM11.999 9.43169C10.8078 9.43176 9.84189 10.3803 9.84179 11.5499C9.84188 12.7191 10.8071 13.6676 11.998 13.668C13.1891 13.6682 14.1556 12.7201 14.1562 11.5508C14.1565 10.9889 13.929 10.4491 13.5244 10.0518C13.1199 9.65473 12.5712 9.43161 11.999 9.43169Z" fill="currentColor"/></svg></span>
      <span class="vs-filters-panel__row-text">
        <span class="vs-filters-panel__row-title">Recently Viewed</span>
        <span class="vs-filters-panel__row-desc">Show your previously viewed tickets and pick up where you left off.</span>
      </span>
      <input type="checkbox" class="vs-checkbox__native">
      <span class="vs-checkbox__chrome"><span class="vs-checkbox__state-layer" aria-hidden="true"></span><span class="vs-checkbox__box"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5.5 12.5 L10 17 L18.5 7.5" stroke="var(--vs-color-on-primary)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span></span>
    </label>

    <!-- ADA Accessible — iconWheelchair, on-surface default ink -->
    <label class="vs-checkbox vs-filters-panel__row">
      <span class="vs-filters-panel__row-icon"><svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><g transform="translate(-579 -18)"><path d="M585.4 19.6001C585.718 19.6001 586.023 19.7265 586.249 19.9516C586.474 20.1766 586.6 20.4818 586.6 20.8001C586.6 21.1184 586.474 21.4236 586.249 21.6486C586.023 21.8737 585.718 22.0001 585.4 22.0001C585.082 22.0001 584.776 21.8737 584.551 21.6486C584.326 21.4236 584.2 21.1184 584.2 20.8001C584.2 20.4818 584.326 20.1766 584.551 19.9516C584.776 19.7265 585.082 19.6001 585.4 19.6001ZM583.612 25.7801C582.552 26.1801 581.8 27.2026 581.8 28.4001C581.8 29.9476 583.052 31.2001 584.6 31.2001C585.67 31.2001 586.6 30.6001 587.072 29.7176C587.227 29.4251 587.592 29.3151 587.885 29.4701C588.177 29.6251 588.287 29.9901 588.132 30.2826C587.457 31.5426 586.13 32.4001 584.6 32.4001C582.39 32.4001 580.6 30.6101 580.6 28.4001C580.6 26.6876 581.677 25.2276 583.187 24.6576C583.497 24.5401 583.842 24.6976 583.96 25.0076C584.077 25.3176 583.92 25.6626 583.61 25.7801H583.612ZM585.292 22.8101C585.617 22.7501 585.93 22.9676 585.99 23.2926L586.117 24.0001H589.2C589.532 24.0001 589.8 24.2676 589.8 24.6001C589.8 24.9326 589.532 25.2001 589.2 25.2001H586.337L586.672 27.0351C586.69 27.1301 586.772 27.2001 586.87 27.2001H589.937C590.335 27.2001 590.695 27.4351 590.852 27.8001L591.927 30.2576L592.607 30.0301C592.922 29.9251 593.262 30.0951 593.367 30.4101C593.472 30.7251 593.302 31.0651 592.987 31.1701L591.787 31.5701C591.492 31.6676 591.172 31.5251 591.047 31.2426L589.807 28.4001H586.867C586.19 28.4001 585.61 27.9151 585.49 27.2501L584.81 23.5076C584.75 23.1826 584.967 22.8701 585.292 22.8101Z" fill="currentColor"/></g></svg></span>
      <span class="vs-filters-panel__row-text">
        <span class="vs-filters-panel__row-title">ADA Accessible</span>
        <span class="vs-filters-panel__row-desc">Wheelchair &amp; disability-accessible seating.</span>
      </span>
      <input type="checkbox" class="vs-checkbox__native">
      <span class="vs-checkbox__chrome"><span class="vs-checkbox__state-layer" aria-hidden="true"></span><span class="vs-checkbox__box"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5.5 12.5 L10 17 L18.5 7.5" stroke="var(--vs-color-on-primary)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span></span>
    </label>

  </div>
</div>
```

```css
.vs-filters-panel { display: flex; flex-direction: column; }
.vs-filters-panel__group { padding: var(--vs-space-lg) 0; }
.vs-filters-panel__group + .vs-filters-panel__group { border-top: 1px solid var(--vs-color-outline); }
.vs-filters-panel__heading {
  margin: 0 0 var(--vs-space-sm); padding: 0 var(--vs-space-lg);
  font-family: var(--t-family);
  font-size: var(--t-subhead-size); font-weight: var(--t-subhead-w-bold);
  line-height: var(--t-subhead-lh); color: var(--vs-color-on-surface);
}
.vs-filters-panel__tickets {
  display: flex; gap: var(--vs-space-sm); padding: 0 var(--vs-space-lg);
  overflow-x: auto; -webkit-overflow-scrolling: touch; scrollbar-width: none;
}
.vs-filters-panel__tickets::-webkit-scrollbar { display: none; }
/* Unselected label + ticket icon = Cobalt; the SELECTED state is the base .vs-chip[aria-pressed]
   (primary-container fill + on-primary-container ink) — do NOT restate it here. */
.vs-filters-panel__tickets .vs-chip { flex: none; color: var(--vs-color-primary); }
.vs-filters-panel__price { padding: 0 var(--vs-space-lg); }
.vs-filters-panel__row {
  display: flex; align-items: flex-start; gap: var(--vs-space-md);
  padding: var(--vs-space-md) var(--vs-space-lg); cursor: pointer;
}
.vs-filters-panel__row-icon { flex: none; width: 24px; height: 24px; color: var(--vs-color-on-surface); }
.vs-filters-panel__row-icon svg { width: 24px; height: 24px; }
.vs-filters-panel__row-icon--primary { color: var(--vs-color-primary); }
/* Trust glyphs keep their color — COMPOUND selector so it wins over the on-surface default
   (equal specificity + later-in-file would otherwise render them on-surface). */
.vs-filters-panel__row-icon.vs-si-badge--instant { color: var(--vs-color-on-success-container); }   /* #008442 light / green-400 dark */
.vs-filters-panel__row-icon.vs-si-badge--seller  { color: var(--vs-color-on-primary-container); }   /* #003B90 light / teal-400 dark */
[data-theme="dark"] .vs-filters-panel__row-icon.vs-si-badge--instant { color: var(--vs-green-400); }
[data-theme="dark"] .vs-filters-panel__row-icon.vs-si-badge--seller  { color: var(--vs-teal-400); }
.vs-filters-panel__row-text { flex: 1 1 auto; display: flex; flex-direction: column; gap: var(--vs-space-2xs); }
.vs-filters-panel__row-title {
  font-family: var(--t-family); font-size: var(--t-body-size);
  font-weight: var(--t-body-w-bold); line-height: var(--t-body-lh); color: var(--vs-color-on-surface);
}
.vs-filters-panel__row-desc {
  font-family: var(--t-family); font-size: var(--t-minor-size);
  font-weight: var(--t-minor-w); line-height: var(--t-minor-lh); color: var(--vs-color-on-surface-2);
}
.vs-filters-panel__row .vs-checkbox__chrome { margin-left: auto; align-self: center; }
```

Single-select wiring (sample — the demo binds this once, globally):

```html
<script>
// Single-select chip groups ([data-single-select]) — tapping a chip selects it (aria-pressed=true)
// and deselects its siblings; exactly one active at a time (radio-like). Re-tapping the active
// chip leaves it selected.
document.querySelectorAll('[data-single-select]').forEach(group => {
  group.addEventListener('click', e => {
    const chip = e.target.closest('.vs-chip');
    if (!chip || !group.contains(chip)) return;
    group.querySelectorAll('.vs-chip').forEach(c => c.setAttribute('aria-pressed', c === chip ? 'true' : 'false'));
  });
});
</script>
```

## 10. Accessibility

- Each group heading is a `<p>` styled as a label (not an `<h*>` — the sheet provides the heading context).
- Ticket chips form a single-select `role="group"` (with an `aria-label`); the active chip carries `aria-pressed="true"`.
- Each additional-filter row is a `<label>` wrapping a real checkbox, so tapping the icon, text, or box toggles it; leading icons are `aria-hidden`.
- Touch targets meet 44px via row padding.
- Slider thumbs are keyboard-operable `role="slider"` handles with `aria-valuemin/max/now` (behavior owned by `components-inputs.md` PART E).
- Dark contrast is evaluated on `--vs-color-surface` `#101435`; all inks here are semantic tokens that theme-resolve.

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (which additional-filter rows appear, price bounds, the pre-selected ticket chip) and row-icon variant selection per §4.
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions, group order, the `iconTickets` glyph choice, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.
