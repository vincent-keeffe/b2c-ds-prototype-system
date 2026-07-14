# Tabs (In-Page) (App)

**Platform:** APP (React Native, iOS + Android) · **Category:** Navigation · in-page section switcher
**Status:** SOLIDIFIED — v1.0 (June 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Navigation → Tabs
**Composes:** design tokens only — no sub-components; shares the sliding-indicator mechanism with the Bottom Tab Bar pill (`components-bottom-tab-bar.md`) · **Composed by:** Bottom Sheet variant 4 sort header (`components-sheet.md`, adopts `.vs-tabs--equal`); Ticket Tab screen section switcher (`screen-ticket-tab.md`)

> In-page section switcher — distinct from the **Bottom Tab Bar** (`components-bottom-tab-bar.md`, app-level destination nav) and the **App Bar** (`components-app-bar.md`, chrome). Tabs swap parallel panels of content *within* a screen; the route/screen stays put.

---

## 1. Purpose & where used

Use Tabs for **section navigation within a screen** — swap between parallel panels at the same level of hierarchy (event detail Tickets / Parking / Venue Info; account Upcoming / Past / Listings; sort Best Price / Best Deal / Best Seats). Exactly **one tab is always active**. The component-selection guide (`00-INDEX.md` §1.5) covers when to pick Tabs over Chips or the Bottom Tab Bar — route there first.

Shipped consumers: the Bottom Sheet variant-4 sort header (`components-sheet.md` — equal-width strip) and the Ticket Tab screen (`screen-ticket-tab.md` — hug-width, functional panel switching).

## 2. Anatomy

```
[ Tickets ][ Parking ][ Venue Info ]
 ▔▔▔▔▔▔▔▔▔                            ← 2px Cobalt indicator = active
─────────────────────────────────────  ← 1px outline baseline (full strip width)
```

| Part | Class | Description |
|---|---|---|
| **Strip** | `.vs-tabs` | `role="tablist"`. Flex row, `gap: 0`, with a full-width 1px `--vs-color-outline` baseline drawn as an inset box-shadow. |
| **Tab item** | `.vs-tab-item` | `<button role="tab">` wrapping a `.vs-tab-item__label`. Hugs its label by default; height `48px` component-locked. |
| **Active indicator** | `.vs-tabs__indicator` | One shared 2px `--vs-color-primary` bar per strip. JS sets its `left` + `width` to the active tab, so it **slides** on selection change — same mechanism as the Bottom Tab Bar pill. |
| **Label width ghost** | `.vs-tab-item__label::after` | A visually-hidden bold copy of the label (`content: attr(data-label)`, `height: 0`) that reserves the bold width — so promoting a tab to active (regular→bold) never reflows the hug-width strip. |

## 3. Dimensions & tokens

This component composes existing tokens only — **no new tokens were minted.** Every color is a semantic token that theme-resolves, so light/dark render from one definition (no `[data-theme]`-specific rules). Token homes: `color-tokens.md` · `typography.md` (+ `vs-type-tokens.css`) · `spacing-tokens.md` · `shape-tokens.md` · `motion-tokens.md`.

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Tab height | `48px` /* component-locked */ | — | source cell; clears the 44px touch minimum |
| Horizontal padding | `--vs-space-lg` | 16 | hug width = label + 2 × 16 |
| Inter-tab gap | `0` | — | tabs flush; the indicator is the only separator |
| Label | `--t-minor-size` / `--t-minor-lh` / `--t-minor-ls` | 14 | typeface `--t-family` |
| Inactive label weight | `--t-w-regular` | 400 | |
| Active label weight | `--t-w-bold` | 700 | |
| Inactive label ink | `--vs-color-on-surface-3` | `#717488` (gray-400) · white-50 `#FFFFFF7F` | source resting fill `#717488` → this token |
| Hover label ink | `--vs-color-on-surface` | `#04092C` · `#FFFFFF` | desktop preview only — phone is touch |
| Active label ink + indicator | `--vs-color-primary` | `#1C6CDC` (cobalt-450) · `#277CF4` (cobalt-400) | source selected fill `#312784` (Indigo 500) → Cobalt per the **Indigo→Cobalt rebrand** |
| Disabled label ink | `--vs-color-on-surface-4` | `#A0A2B3` (gray-300) · white-30 `#FFFFFF4C` | |
| Indicator thickness | `2px` /* component-locked */ | — | spans the full tab width (no inset) — source-faithful |
| Indicator end radius | `--vs-radius-full` | 9999 | pill ends |
| Baseline hairline | 1px `--vs-color-outline` | `#D3D3DC` (gray-200) · white-30 `#FFFFFF4C` | inset box-shadow on the strip; source baseline `#D3D3DC` → this token |
| Focus ring | 2px `--vs-color-outline-focus`, radius `--vs-radius-xs` | `#1C6CDC` · `#75AAF6` (cobalt-300) | inset 2px so the baseline doesn't clip it |
| Indicator slide motion | `--vs-duration-base` + `--vs-ease-standard` | — | left + width transition |
| Ink change motion | `--vs-duration-fast` + `--vs-ease-standard` | — | |
| Hit target | full 48px height × ≥ 44px label width | — | |

The design source draws every combination as a static frame — 2-tab, 3-tab, and 4-tab strips with the active tab in each slot — all hug-width, left-aligned, gap 0. That is the single canonical pattern; **tab count and active position are the only variables.**

> **One size.** App ships a single tab size (48px / 14px) — a mobile-native blend of the web system's two sizes (web **Large** 48/16, **Small** 36/14). The 48px height clears the 44px touch minimum; the 14px label is the mobile density. See *Cross-platform alignment* + *Open questions* for the parity discussion.

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Hug-width (default) | `vs-tabs` | each tab `flex: 0 0 auto`, sizes to its label; strip aligns left | the source layout — labels are short and the natural row fits the phone width |
| Equal-width | `vs-tabs--equal` | each tab `flex: 1 1 0`; tabs divide the strip evenly | the strip should fill a fixed-width container — e.g. the **Bottom Sheet** sort header (Best Price / Best Deal / Best Seats), which adopts this primitive (`components-sheet.md`) |
| Scrollable | `vs-tabs--scrollable` | strip scrolls horizontally with momentum (`scroll-snap`), no chevrons (touch-native) | 4–5 labels can't fit the phone width without truncating |

**Tab count:** hold **2–5 tabs**. Below 2 there is nothing to switch; above 5 the labels get too dense to scan on a phone — split into two strips, move to a dropdown facet, or rethink the IA. At 4–5 short labels in a phone width, prefer the **scrollable** layout over cramming.

> Equal-width is reflow-free (cells don't resize when a label bolds). Hug-width relies on the label width-ghost to stay reflow-free.

## 5. States

| State | Label color | Label weight | Indicator |
|---|---|---|---|
| **Enabled** (inactive) | `--vs-color-on-surface-3` (#717488) | `--t-w-regular` (400) | none |
| **Hover** (inactive — desktop preview; phone is touch) | `--vs-color-on-surface` | `--t-w-regular` | none |
| **Active** (selected) | `--vs-color-primary` (Cobalt) | `--t-w-bold` (700) | 2px `--vs-color-primary` |
| **Disabled** | `--vs-color-on-surface-4` (#A0A2B3) | `--t-w-regular` | none |
| **Focus-visible** | inherits state color | inherits | (state indicator) + 2px `--vs-color-outline-focus` ring, inset 2px |

State theme behavior resolves via `[data-theme]` (Approach A) — the component renders once and the global theme toggle drives both modes; no dark-mode override block exists.

> **Active is colored ink + bold + the underline.** The app source paints the selected label Cobalt (source #312784 → rebrand) — unlike web, which keeps the active label on-surface navy and signals active by **weight + underline only**. App keeps the source's colored-ink treatment and *also* steps the weight up to bold (one step heavier than other selection treatments — the underline is short relative to phone chrome, so the bolder weight makes "active" readable at a glance). See *Cross-platform alignment*.

## 6. Rules — do / don't

- **Exactly one tab is always active** per strip — never zero, never two.
- Tabs sit **flush** (`gap: 0`); the sliding indicator + baseline are the only separators. Never add per-item borders or dividers between tabs.
- `data-label` on `.vs-tab-item__label` must duplicate the visible label text exactly — the bold width ghost depends on it.
- The Bottom Sheet sort header **composes this primitive** (`.vs-tabs.vs-tabs--equal` — `components-sheet.md` variant 4); never hand-roll an in-sheet tab strip. The sheet header wrapper suppresses the strip baseline (`box-shadow: none`) — that override lives in the sheet spec, not here.
- Render once; theme resolves via `[data-theme]` — no dark-specific rules, no side-by-side light/dark markup.
- No new tokens; the only raw values are the component-locked 48px cell and the 2px/1px line weights.
- **When NOT to use this:**
  - **App-level destination nav** → **Bottom Tab Bar** (`components-bottom-tab-bar.md`).
  - **Filtering a list in place** (the surface below is the same list, re-filtered) → **Chip / Filter Row** (`components-tags-chips.md` Part B, `components-filter-row.md`). Tabs imply a *panel swap*, not a filter.
  - **A binary/ternary view-treatment toggle of the same data** (List/Map, Tickets/Parking pricing) → consider a **Segmented Toggle** (`components-inputs.md`) when it lives inline; use Tabs when the strip is the screen's primary in-page nav.
- Platform boundary: this spec is app-only; the web equivalent lives in `components-navigation.md` `(web package)` — sizes and active-ink treatment intentionally differ (see *Cross-platform alignment*).

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Tab label | 1–2 word section noun (visible text of `.vs-tab-item__label`) | screen IA — names one parallel panel | none defined — the hug cell grows with the label; strip-level overflow is handled only by `--scrollable` (no per-label truncation rule exists; flagged, not invented) | a tab never renders without a label |
| `data-label` attribute | exact duplicate of the visible label | required by the bold width ghost | mirrors the label | required whenever the label renders |
| Tab count + order | 2–5 `.vs-tab-item` buttons | screen IA | > 5 → split into two strips / dropdown facet / rethink IA | < 2 → don't render a tab strip |
| Active position | exactly one `aria-selected="true"` | screen state | — | never zero-active |
| `disabled` | per-tab boolean | section availability | — | disabled tabs are skipped by keyboard nav |
| Panel content | outside the component (`role="tabpanel"` elements) | consuming screen | — | inactive panels carry `hidden` |

Never varies: geometry (48px cell, 2px indicator, 1px baseline, 16px padding), inks, weights, motion. The tab item is **text-only** — it has no icon, badge, or count slot. No performer imagery.

## 8. Copy & voice

- **Tab labels:** Title Case, 1–2 word plain section nouns (shipped examples: Tickets · Parking · Venue Info · Upcoming · Past · Best Price · Will Call). No punctuation, counts, or emoji — the tab item has no badge/count slot.
- **Strip `aria-label`:** short noun phrase naming the panel group, sentence case (e.g. "Event sections", "Sort listings").
- Tabs are wayfinding chrome — labels stay neutral and In-the-Know (`brand-guidelines.md` Voice & Tone); never promotional or urgent.

## 9. Reference markup & CSS

**Default · hug-width (with controlled panels — the full pattern):**

```html
<div class="vs-tabs" role="tablist" aria-label="Event sections">
  <button class="vs-tab-item" role="tab" aria-selected="true"  aria-controls="panel-tickets" id="tab-tickets">
    <span class="vs-tab-item__label" data-label="Tickets">Tickets</span>
  </button>
  <button class="vs-tab-item" role="tab" aria-selected="false" aria-controls="panel-parking" id="tab-parking">
    <span class="vs-tab-item__label" data-label="Parking">Parking</span>
  </button>
  <button class="vs-tab-item" role="tab" aria-selected="false" aria-controls="panel-venue" id="tab-venue">
    <span class="vs-tab-item__label" data-label="Venue Info">Venue Info</span>
  </button>
  <span class="vs-tabs__indicator" aria-hidden="true"></span>
</div>
<div role="tabpanel" id="panel-tickets" aria-labelledby="tab-tickets"> … </div>
<div role="tabpanel" id="panel-parking" aria-labelledby="tab-parking" hidden> … </div>
<div role="tabpanel" id="panel-venue"   aria-labelledby="tab-venue"   hidden> … </div>
```

`data-label` duplicates the visible text so the bold-width ghost can reserve space.

**Equal-width (`--equal`) — the Bottom Sheet sort strip:**

```html
<div class="vs-tabs vs-tabs--equal" role="tablist" aria-label="Sort listings">
  <button class="vs-tab-item" role="tab" aria-selected="true" ><span class="vs-tab-item__label" data-label="Best Price">Best Price</span></button>
  <button class="vs-tab-item" role="tab" aria-selected="false"><span class="vs-tab-item__label" data-label="Best Deal">Best Deal</span></button>
  <button class="vs-tab-item" role="tab" aria-selected="false"><span class="vs-tab-item__label" data-label="Best Seats">Best Seats</span></button>
  <span class="vs-tabs__indicator" aria-hidden="true"></span>
</div>
```

**Scrollable (`--scrollable`) — 4–5 labels that don't fit the phone width:**

```html
<div class="vs-tabs vs-tabs--scrollable" role="tablist" aria-label="Account sections">
  <button class="vs-tab-item" role="tab" aria-selected="true" ><span class="vs-tab-item__label" data-label="Upcoming">Upcoming</span></button>
  <button class="vs-tab-item" role="tab" aria-selected="false"><span class="vs-tab-item__label" data-label="Past">Past</span></button>
  <button class="vs-tab-item" role="tab" aria-selected="false"><span class="vs-tab-item__label" data-label="Listings">Listings</span></button>
  <button class="vs-tab-item" role="tab" aria-selected="false"><span class="vs-tab-item__label" data-label="Saved">Saved</span></button>
  <span class="vs-tabs__indicator" aria-hidden="true"></span>
</div>
```

**Disabled tab:**

```html
<div class="vs-tabs" role="tablist" aria-label="Delivery options">
  <button class="vs-tab-item" role="tab" aria-selected="true" ><span class="vs-tab-item__label" data-label="Mobile">Mobile</span></button>
  <button class="vs-tab-item" role="tab" aria-selected="false"><span class="vs-tab-item__label" data-label="Will Call">Will Call</span></button>
  <button class="vs-tab-item" role="tab" aria-selected="false" disabled><span class="vs-tab-item__label" data-label="Print at Home">Print at Home</span></button>
  <span class="vs-tabs__indicator" aria-hidden="true"></span>
</div>
```

**CSS (token-bound, theme-resolves — no dark block):**

```css
.vs-tabs {
  position: relative;
  display: flex;
  gap: 0;                                                /* flush — the underline is the only separator */
  box-shadow: inset 0 -1px 0 0 var(--vs-color-outline);  /* full-width baseline hairline (#D3D3DC light · white@30% dark) */
}
.vs-tabs--equal .vs-tab-item { flex: 1 1 0; }            /* fill-width: divide the strip equally (sheet sort strip) */
.vs-tabs--scrollable {
  overflow-x: auto; scrollbar-width: none;
  scroll-snap-type: x mandatory;
}
.vs-tabs--scrollable::-webkit-scrollbar { display: none; }

.vs-tab-item {
  position: relative;
  flex: 0 0 auto;                          /* default: hug the label */
  display: inline-flex; align-items: center; justify-content: center;
  height: 48px;                            /* component-locked — source cell (≥ 44 touch) */
  padding: 0 var(--vs-space-lg);           /* 16 */
  appearance: none; border: 0; background: transparent;
  font-family: var(--t-family);
  font-size: var(--t-minor-size);          /* 14 */
  font-weight: var(--t-w-regular);         /* 400 — inactive */
  line-height: var(--t-minor-lh);
  letter-spacing: var(--t-minor-ls);
  color: var(--vs-color-on-surface-3);     /* #717488 inactive */
  cursor: pointer; scroll-snap-align: start;
  transition: color var(--vs-duration-fast) var(--vs-ease-standard);
}
/* reserve the bold width so active never reflows the hug-width strip */
.vs-tab-item__label { display: inline-block; }
.vs-tab-item__label::after {
  content: attr(data-label);
  display: block; height: 0; overflow: hidden;
  visibility: hidden; font-weight: var(--t-w-bold);
}
.vs-tab-item:hover:not([aria-selected="true"]):not(:disabled) { color: var(--vs-color-on-surface); }
.vs-tab-item[aria-selected="true"] {
  color: var(--vs-color-primary);          /* Cobalt active ink */
  font-weight: var(--t-w-bold);            /* 700 */
}
.vs-tab-item:disabled { color: var(--vs-color-on-surface-4); cursor: not-allowed; }
.vs-tab-item:focus-visible {
  outline: 2px solid var(--vs-color-outline-focus);
  outline-offset: -2px;                    /* ring sits inside the cell so the baseline doesn't clip it */
  border-radius: var(--vs-radius-xs);
}
/* sliding indicator — one shared bar; JS sets left + width to the active tab */
.vs-tabs__indicator {
  position: absolute; bottom: 0; left: 0;
  height: 2px; width: 0;                   /* component-locked line weight */
  background: var(--vs-color-primary);
  border-radius: var(--vs-radius-full);
  transition: left var(--vs-duration-base) var(--vs-ease-standard),
              width var(--vs-duration-base) var(--vs-ease-standard);
  pointer-events: none;
}
```

The slide is driven by a single positioned element (not per-item `::after`) so the indicator travels *between* tabs — the same approach as the Bottom Tab Bar pill. On a platform without a positioned indicator, fall back to a per-item bottom border (no slide). When the in-flux motion system lands, the duration/easing tokens are the only edit point.

**Sliding-indicator JS (as shipped in the contact sheet):** `offsetLeft`/`offsetWidth` are 0 while the strip is inside a hidden panel, so positioning is **guarded** and must be re-run when the panel becomes visible, and on resize.

```js
// One shared 2px indicator per strip; slides on change (mirrors the Bottom Tab Bar pill).
function positionTabIndicator(strip) {
  const ind = strip.querySelector('.vs-tabs__indicator');
  const active = strip.querySelector('.vs-tab-item[aria-selected="true"]');
  if (!ind || !active || active.offsetWidth === 0) return;  // guard: skip while hidden
  ind.style.width = active.offsetWidth + 'px';
  ind.style.left  = active.offsetLeft + 'px';
}
function positionAllTabs(root) {
  (root || document).querySelectorAll('.vs-tabs').forEach(positionTabIndicator);
}
document.querySelectorAll('.vs-tabs').forEach(strip => {
  const tabs = Array.from(strip.querySelectorAll('.vs-tab-item'));
  function activate(tab) {
    if (!tab || tab.disabled) return;
    tabs.forEach(t => t.setAttribute('aria-selected', 'false'));
    tab.setAttribute('aria-selected', 'true');
    // Switch controlled tabpanels (only when the tabs declare aria-controls)
    tabs.forEach(t => {
      var pid = t.getAttribute('aria-controls');
      if (pid) { var p = document.getElementById(pid); if (p) p.hidden = (t !== tab); }
    });
    tab.focus();                            // panel follows focus (activate as you arrow)
    positionTabIndicator(strip);
  }
  tabs.forEach((tab, i) => {
    tab.addEventListener('click', () => { if (!tab.disabled) activate(tab); });
    tab.addEventListener('keydown', e => {
      let next = null;
      if (e.key === 'ArrowRight')     next = tabs.slice(i + 1).find(t => !t.disabled) || tabs.find(t => !t.disabled);
      else if (e.key === 'ArrowLeft') next = tabs.slice(0, i).reverse().find(t => !t.disabled) || [...tabs].reverse().find(t => !t.disabled);
      else if (e.key === 'Home')      next = tabs.find(t => !t.disabled);
      else if (e.key === 'End')       next = [...tabs].reverse().find(t => !t.disabled);
      if (next) { e.preventDefault(); activate(next); }
    });
  });
  positionTabIndicator(strip);              // initial position (no-op while hidden; re-run on reveal)
});
window.addEventListener('resize', () => positionAllTabs());
```

## 10. Accessibility

- `role="tablist"` on the strip; `role="tab"` per item; `role="tabpanel"` per content panel.
- Bidirectional linkage: tab `aria-controls="<panelId>"`; panel `aria-labelledby="<tabId>"`.
- Selected tab `aria-selected="true"`; the rest **explicitly** `aria-selected="false"` (don't omit).
- Inactive panels carry the `hidden` attribute (removed from the a11y tree) — not merely visually hidden.
- Keyboard: **Arrow Left / Right** move between enabled tabs and activate as they go (panel follows focus); **Home / End** jump to first / last; disabled tabs are skipped.
- Focus ring sits 2px **inside** the tab edge so the strip's bottom border doesn't clip it.
- Touch target is the full 48px height × ≥ 44px label width.
- Dark contrast is evaluated on `--vs-color-surface` `#101435` (the raised surface tabs sit on).
- No `prefers-reduced-motion` override is currently defined for the indicator slide (recorded as a finding — the motion tokens are the single edit point when the motion system lands).

## 11. Anti-drift contract

> **You may change:** content in the §7 slots (labels, count 2–5, active position, per-tab `disabled`), and variant selection from §4 (default / `--equal` / `--scrollable`).
> **You may NOT change:** class names, DOM structure, token bindings, states, dimensions (48px cell, 2px indicator, 1px baseline, 16px padding), the one-active invariant, or copy-case rules — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Cross-platform alignment (web ↔ app)

Web is the source of truth for **tokens**; both platforms draw from the same semantic set. Treatment differs where each platform's source does — flagged below, none silently. Web Tabs live in `components-navigation.md` `(web package)`.

| Aspect | Web Tabs | App Tabs | Why |
|---|---|---|---|
| Size | Large 48/16 + Small 36/14 | **one size 48/14** | App is single-viewport mobile; source draws one cell (48px) with a 14px label |
| Inactive label | `--vs-color-on-surface` (navy) | **`--vs-color-on-surface-3`** (gray #717488) | App source paints resting labels gray |
| Active label | navy + bold (color only on underline) | **Cobalt ink** + bold | App source paints the selected label Cobalt (#312784 → rebrand); task brief = active is Cobalt |
| Baseline | `--vs-color-outline-variant` (#EFEFF6) | **`--vs-color-outline`** (#D3D3DC) | App source baseline is the darker #D3D3DC |
| Active weight | bold (700) | bold (700) | shared convention — underline is short, bold makes active legible |
| Scroll affordance | chevron pagers | momentum scroll, no chevrons | touch-native |

## Open questions for Vince

1. **One size vs. parity with web.** App ships a single 48/14 tab. Want a denser **Small** (36/14) added for tabs nested in tight containers (cards, stacked sheets), to mirror web's two-size system? *Recommendation: ship one size now; add Small only when a real nested case appears.*
2. **Active label = Cobalt ink (app) vs. navy + bold (web).** App is source-faithful (Cobalt). Keep the platform divergence, or align app to web's navy-active-ink for cross-platform consistency? *Recommendation: keep Cobalt — it matches the app source and the rebrand.*
3. **Baseline hairline.** App uses `--vs-color-outline` (#D3D3DC, source); web uses the lighter `--vs-color-outline-variant`. Keep app on the heavier, source-faithful line, or soften to match web? *Recommendation: keep #D3D3DC — source-faithful.*
4. **Sheet sort strip, post-retarget.** Adopting the canonical primitive shifts the Bottom Sheet sort tabs from the prior interim treatment (medium weight both states, inactive ink #474B5E) to **bold active + gray #717488 inactive**. Confirm the canonical treatment is desired there (it resolves the earlier "no canonical Tabs yet" flag).

## Changelog

- **v1.0 (June 2026)** — Initial spec. Canonical in-page Tabs primitive (`.vs-tabs` / `.vs-tab-item` / `.vs-tabs__indicator`) built source-faithful from the app design source. Wired into the contact sheet Navigation panel. Bottom Sheet variant-4 header retargeted from the interim `.vs-sheet__tab` strip to this primitive (`.vs-tabs--equal`).
- **Phase-2 restructure (July 6 2026)** — poured into the component template (§1–§11); reference markup expanded per variant + shipped sliding-indicator JS added; zero value changes. 4 open questions remain open.
