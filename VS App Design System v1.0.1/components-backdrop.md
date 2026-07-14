# Backdrop / Scrim (App)

**Platform:** APP · **Category:** Overlays · structural primitive (dimming underlay)
**Status:** SOLIDIFIED — v1.0 (June 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Demo:** `vs-app-contact-sheet.html` → Overlays tab → Backdrop section
**Composes:** — (primitive) · **Composed by:** Dialog (`components-dialog.md`) · Bottom Sheet (`components-sheet.md`) · full-screen / nav Drawer · page-blocking spinner (`components-loading.md`)

> The Backdrop (Scrim) is the dimming layer placed **under** a modal-class overlay — Dialog, Bottom Sheet, full-screen Drawer, or a page-blocking spinner. It does two jobs: it visually separates the focused overlay from the inert page beneath, and it catches outside taps to dismiss the host overlay. It is a primitive — it never carries content, never gets focus, and never appears alone. It is NOT used under non-blocking overlays (Tooltip, Dropdown Menu, Toast/Snackbar) — those dismiss without dimming the page.

---

## 1. Purpose & where used

Dims and blocks the page beneath any modal-class overlay and catches the outside tap that dismisses it. First element of the Overlays panel; canonical home of the `vs-backdrop` primitive the Feedback Block flagged provisionally. Every modal-class host (Dialog, modal Bottom Sheet, Drawer, page-blocking spinner) renders one `.vs-backdrop` just before itself — see §6 for the required-pairing list.

## 2. Anatomy

```
┌───────────────────────────────────────────┐  position: fixed; inset: 0 (full viewport)
│  Page content (inert while scrim visible)  │
│   ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   │  ← Backdrop = --vs-color-scrim
│   ░░░░░  ┌───────────────────────────┐ ░   │     (rgba(4,9,44,.60) light /
│   ░░░░░  │   Host overlay (Dialog /  │ ░░   │      rgba(0,0,0,.70) dark)
│   ░░░░░  │   Sheet) — the focus      │ ░░   │
│   ░░░░░  └───────────────────────────┘ ░   │     fade in/out only — no content
│   ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   │
└───────────────────────────────────────────┘
```

| Part | Class | Notes |
|---|---|---|
| Scrim layer | `.vs-backdrop` | Single full-viewport element. No children, no text, no padding. `aria-hidden="true"`. |
| Visible state | `.vs-backdrop--visible` | `opacity: 1` — the only thing that animates. |
| Closing state | `.vs-backdrop--closing` | `opacity: 0` on the **exit** curve, before the node is removed. |

Production is one element per open overlay; only one modal-class surface is open at a time, so a single `.vs-backdrop` instance suffices.

## 3. Dimensions & tokens

| Property | Token | Resolves (light · dark) | Note |
|---|---|---|---|
| Color | `--vs-color-scrim` | `rgba(4,9,44,0.60)` Dark Navy @ 60% · `rgba(0,0,0,0.70)` black @ 70% | theme-resolved; dark is deeper because content beneath is already dark |
| Z-index | `--vs-z-backdrop` | `5000` (theme-invariant) | under the host overlay, over everything else — see stacking note below |
| Position | `fixed; inset: 0` /* component-locked */ | — | full viewport; structural, not tokenizable |
| Enter | `--vs-duration-base` · `--vs-ease-entrance` | `220ms` · `cubic-bezier(0,0,0,1)` | `opacity 0 → 1` — arrival decel |
| Exit | `--vs-duration-fast` · `--vs-ease-exit` | `130ms` · `cubic-bezier(0.3,0,1,1)` | `opacity 1 → 0` — crisp departure |

> The scrim token is **theme-resolved**: one name, two values. Authors never branch on theme — `[data-theme="dark"]` swaps the value.

**Stacking.** The backdrop sits **above all page content but below its host overlay**. A single `--vs-z-backdrop` (5000) serves every modal-class host because no two modal surfaces open at once; the host overlay raises its own z-index above the scrim, so the scrim dims everything except the focused surface. The full `--vs-z-*` scale and the backdrop-pairing rule (a scrim never takes its host's z-token) live in `tokens/elevation-tokens.md` — consult that file; never restate or extrapolate z values.

No spacing, radius, or type tokens — the scrim has no padding, no corner, no text.

## 4. Variants & modifiers

| Variant | Class | What changes | When to choose it |
|---|---|---|---|
| Standard (only app variant) | `vs-backdrop` | — | every modal-class host |

The app set ships exactly one scrim strength, opacity-only. No blur variant in the app set. (Web carries an optional brand-moment `.vs-backdrop--blur`; the app does not adopt it by default — flag to Vince if a checkout/reward moment wants it. See Open questions.) `--visible` / `--closing` are lifecycle states, not variants — see §5.

## 5. States

| State | Class / trigger | Behavior |
|---|---|---|
| Hidden (default) | `vs-backdrop` | `opacity: 0` — base class as rendered, before the visible state lands |
| Visible | `vs-backdrop--visible` | `opacity: 1` over `--vs-duration-base` on `--vs-ease-entrance` |
| Closing | `vs-backdrop--closing` | `opacity: 0` over `--vs-duration-fast` on `--vs-ease-exit`, before the node is removed |

**Motion.** The scrim only ever animates **opacity** — never color, blur, or transform.

- **Enter:** `opacity 0 → 1` over `--vs-duration-base` (220ms) on `--vs-ease-entrance`. Slightly slower than its host's body content so the dim lands first and the surface arrives on top of an already-settled scrim.
- **Exit:** `opacity 1 → 0` over `--vs-duration-fast` (130ms) on `--vs-ease-exit`. Dismissal stays crisp — the page should reappear quickly.
- **Reduced motion:** `@media (prefers-reduced-motion: reduce)` removes the transition; the scrim snaps in/out. The dim is a state cue, not an effect, so it must still appear — only the tween is dropped.

**Behavior while visible**

| Trigger | Result |
|---|---|
| Tap on backdrop | Dismiss the host overlay (unless the host opts out via `data-dismiss-on-backdrop="false"`). |
| `Escape` key | Same as a backdrop tap — keyboard equivalent for the outside-tap. |
| Page scroll | Locked while the scrim is visible (`overflow: hidden` on `<body>`). |
| Background interaction | Blocked — page beneath is `aria-hidden="true"` + `inert`. |

## 6. Rules — do / don't

**Pair a backdrop with (required unless noted):**

- Dialog / Modal (required)
- Bottom Sheet when modal (required; optional for non-blocking peek sheets)
- Full-screen / nav Drawer (required)
- Page-blocking spinner (required — communicates "wait")

**Do / don't:**

- Consumers (Dialog `components-dialog.md`, Sheet `components-sheet.md`) reuse `.vs-backdrop` verbatim — scrim tint, fade, and dismissal mechanics are owned here; never restyle the scrim locally.
- The scrim never carries content, never gets focus, and never appears alone.
- Animate opacity only — never color, blur, or transform.
- One `.vs-backdrop` instance at a time; a scrim never takes its host's z-token (pairing rule → `tokens/elevation-tokens.md`).
- **When NOT to use:** Tooltips, dropdown menus, popovers — non-blocking; an outside tap dismisses without dimming the page. Toasts / snackbars — transient and non-blocking.
- Platform boundary: this spec is app-only; the web equivalent is `components-overlays.md` → Part C "Backdrop (Scrim)" `(web package)`. Same token, same behavior, app-native.

## 7. Dynamic data slots

No content slots — the scrim never carries text, imagery, or data. One wiring attribute:

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| `data-host` | id of the host overlay this scrim serves | set by the opening script; read by the outside-tap dismisser (§9 JS) | — | may be omitted when a global close-top-overlay handler is used |

## 8. Copy & voice

No text slots.

## 9. Reference markup & CSS

```html
<!-- Scrim pairs with a dialog or sheet; rendered just before the host overlay -->
<div class="vs-backdrop vs-backdrop--visible" aria-hidden="true" data-host="dlg-1"></div>
```

```css
/* Production: full-viewport fixed layer beneath the host overlay.
   In the contact-sheet demo this is scoped to a static .vs-backdrop-stage
   (position: relative) so it renders inline instead of covering the sheet. */
.vs-backdrop {
  position: fixed;
  inset: 0;
  z-index: var(--vs-z-backdrop);          /* 5000 — under host overlay, over page */
  background-color: var(--vs-color-scrim); /* theme-resolved: navy@60 / black@70 */
  opacity: 0;
  transition: opacity var(--vs-duration-base) var(--vs-ease-entrance);
}
.vs-backdrop--visible { opacity: 1; }
.vs-backdrop--closing {
  opacity: 0;
  transition: opacity var(--vs-duration-fast) var(--vs-ease-exit);
}

@media (prefers-reduced-motion: reduce) {
  .vs-backdrop { transition: none; }
}
```

```js
// Outside-tap dismissal
backdropEl.addEventListener('click', (e) => {
  if (e.target === backdropEl) closeHostOverlay(backdropEl.dataset.host);
});
// Keyboard equivalent
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') closeTopOverlay();
});
```

## 10. Accessibility

- The backdrop is **not a focus target** — no `role`, not tabbable, `aria-hidden="true"`. Its only jobs are to dim and to catch the dismiss tap.
- The **host overlay** carries `role="dialog"` + `aria-modal="true"` and owns focus. Focus is trapped within the host while the scrim is up.
- On dismiss, **focus returns** to the control that opened the overlay.
- While the scrim is visible, all siblings of the host overlay are `aria-hidden="true"` + `inert` so screen readers and keyboard nav can't escape the modal context.
- The outside-tap dismissal **must** have a keyboard equivalent (`Escape`).
- Reduced motion: the dim still appears (state cue), only the tween is dropped — see §5.

## 11. Anti-drift contract

> **You may change:** the `data-host` wiring value (§7) and whether a host opts out of backdrop dismissal via `data-dismiss-on-backdrop="false"` (§5).
> **You may NOT change:** class names, DOM structure, token bindings (`--vs-color-scrim`, `--vs-z-backdrop`, motion tokens), the opacity-only animation rule, states, or the one-instance rule — unless the task input directly specifies the change.
> **Email/marketing use:** this component may serve as a *tailored base* per the package router's email/marketing mode — minor, brand-aligned adjustments only.

---

## Open questions for Vince

1. **Blur variant.** Web carries an optional `.vs-backdrop--blur` (4px) reserved for brand moments (checkout success, reward redemption). The app set ships no blur. Adopt it for app brand moments, or keep the app scrim opacity-only?
2. **Heavy / light scrim variants.** Web exposes `--vs-color-scrim-heavy` (.80) and `--vs-color-scrim-light` (.40). The app source shows only the standard scrim. Stay single-variant for app, or pre-wire heavy for full-screen seat-map overlays?
