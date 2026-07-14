# VS Marketing Frame — parameterized framed-container ("highlight frame") recipe (SHARED)

**Platform:** SHARED — single source of truth for the framed-container recipe; web + app + email compose it, never restate it
**Status:** NEW — v1.0 (July 9 2026; direction Vince, July 8 2026)
**Demo:** `vs-web-contact-sheet.html` → Marketing & Trust tab → Marketing Highlight Frame panel (two paints rendered to prove parameterization)
**Composes:** `tokens/shape-tokens.md` (`--vs-radius-*` scale · `--vs-border-width-frame` · the **concentric-corner rule**) · `tokens/color-tokens.md` (paint + surface tokens; `--vs-gradient-highlight` §1.4.17 is the documented example paint) · whatever content sits inside (existing components/type — the frame owns none of it)
**Composed by:** marketing surfaces — campaign landing pages (`brand-guidelines.md` §7 Surface classification), marketing email, promo modules. Product use is exception-only (§6).

> A **marketing frame** is a decorative stroke — gradient or solid — drawn as a uniform ring around a container, with a solid inner surface and **concentric corners**. It is a *recipe with parameter slots*, not a fixed treatment: stroke width, outer radius, inner surface, and the paint itself are all swappable custom-property parameters bound to tokens. **The paint is stroke/frame-ONLY** — the brand hard rule that gradients are never fills, overlays, spotlights, or large backgrounds (`brand-guidelines.md` gradient rules) is load-bearing here.

---

## 1. Purpose & where used

Marketing surfaces need a sanctioned way to make one module "glow" — a featured offer on a landing page, a highlighted block in a campaign email, a promo card that must pop off the page without a fill or overlay. Before this recipe, surfaces improvised (a tested marketing email shipped a top-edge-only gradient strip with per-cell corner radii — an asymmetric stroke with inconsistent corners). This spec documents the one correct construction.

**Marketing-first scope (Vince, July 8 2026):** default homes are landing pages, marketing email, and campaign surfaces — exactly the surfaces `brand-guidelines.md` §7 classifies as marketing assets with lighter decorative scope checks. Applying a decorative gradient/solid frame to a **product** surface needs a genuinely good reason, not visual preference — raise it, don't assume (the one adjacent product treatment, the app Seat Listing `--highlight` selected state, is that component's own spec'd state, documented in `app/components-seat-listing.md`, not an instance of this recipe).

## 2. Anatomy

```
┌══════════════════════════════════════┐  ← paint ring (--vs-frame-paint), uniform
║ ┌──────────────────────────────────┐ ║     width --vs-frame-stroke, all 4 sides
║ │                                  │ ║
║ │   content (any composed          │ ║  ← inner surface (--vs-frame-surface),
║ │   components / type — not        │ ║     CONCENTRIC corners:
║ │   owned by this recipe)          │ ║     inner r = --vs-frame-radius − --vs-frame-stroke
║ │                                  │ ║
║ └──────────────────────────────────┘ ║
└══════════════════════════════════════┘  ← outer corners: --vs-frame-radius
```

| Part | Required? | Source |
|---|---|---|
| Paint ring | Required | `--vs-frame-paint` slot — any approved gradient or solid **token** (§4) |
| Inner surface | Required | `--vs-frame-surface` slot — a solid surface token; content contrast is judged against it |
| Content | Required | Composed from existing components + `--t-*` type; the frame specs none of it |

## 3. Dimensions & tokens — the parameter slots

The four parameters are **scoped per-instance custom properties** (like the Seat Listing's `--vs-seat-zone` or the List Item's `--vsli-tl-zone`) — declared on the frame element, **never minted as global tokens**. Every default and every override binds an existing token.

| Parameter | Default (token-bound) | What it controls |
|---|---|---|
| `--vs-frame-stroke` | `var(--vs-border-width-frame)` (2px — `shape-tokens.md`) | Stroke width, uniform on all four sides |
| `--vs-frame-radius` | `var(--vs-radius-sm)` (8px) | **Outer** corner radius — any `--vs-radius-*` step; the inner radius is always derived concentrically, never set independently |
| `--vs-frame-surface` | `var(--vs-color-surface)` | Solid inner surface the content sits on |
| `--vs-frame-paint` | `var(--vs-gradient-highlight)` — **example default, not a hard binding** | The ring's paint: any approved gradient token or solid brand-color token (§4) |

**Derived, never a fifth parameter:** inner radius = `calc(var(--vs-frame-radius) - var(--vs-frame-stroke))` — the concentric-corner rule, owned by `tokens/shape-tokens.md`. The single-element CSS technique in §9 produces it automatically; nested-element implementations (email) must compute it.

Padding between ring and content is the consuming module's own spacing (8px grid, `--vs-space-*`) — the reference block uses `--vs-space-lg` (16) as a sensible default.

## 4. Variants & modifiers — paints

There are no modifier classes; **the paint slot IS the variant axis.** Set `--vs-frame-paint` per instance:

| Paint | Value | When |
|---|---|---|
| Highlight gradient (example default) | `var(--vs-gradient-highlight)` (`#374EF3 → #F33FC0`, `color-tokens.md` §1.4.17) | High-energy featured/selected moment. **One valid paint among others — never treat it as the recipe's only or mandatory paint** (Vince, July 8 2026). |
| Any brand gradient | A monochromatic or two-color gradient composed from brand-palette tokens per `brand-guidelines.md` gradient rules | Campaign-matched framing |
| Any solid brand color | e.g. `var(--vs-color-secondary)`, `var(--vs-color-accent)` — **wrapped as a flat gradient** (see below) | Quieter framing; single-color campaign surfaces |

**Solid paints:** keep the paint layer a CSS `<image>` so the two-layer background in §9 stays valid — wrap the color token as a flat gradient:

```css
--vs-frame-paint: linear-gradient(var(--vs-color-secondary), var(--vs-color-secondary));
```

All paints come from brand-palette tokens under the functional-pairing guidance in `brand-guidelines.md` — no raw hex, no off-palette gradients, no two-family gradient inventions.

## 5. States

The frame is **static and non-interactive** — no hover, focus, pressed, or selected states of its own. If the framed module is tappable, the interactive component *inside* it (or the composing surface) owns those states; the ring does not change with them. Never animate the paint (no gradient rotation/shimmer loops — motion belongs to `motion-tokens.md` recipes, and an ambient loop on a frame competes with content).

## 6. Rules — do / don't

| Do | Don't |
|---|---|
| Use on marketing surfaces: landing pages, marketing email, campaign/promo modules | Don't reach for it on product surfaces by default — product use needs a genuinely good reason, surfaced to Vince first |
| Keep the ring uniform: all four sides, one stroke width | Don't ship partial frames (top-edge-only strips) — that's the defect this recipe replaces |
| Derive the inner radius concentrically (`calc(outer − stroke)`) | Don't reuse the outer radius on the inner surface |
| Bind every slot to a token (`--vs-radius-*`, `--vs-border-width-frame`, `--vs-color-*` / gradient tokens) | Don't hardcode a paint, width, or radius — `--vs-gradient-highlight` included: it plugs in, it is never baked in |
| Judge content contrast (WCAG AA) against `--vs-frame-surface` | Don't set text on the paint ring — the ring never carries content |
| Pick paints per §4 from brand-palette tokens | Don't use the paint as a fill, overlay, spotlight, or large background — **stroke/frame-only** (brand hard rule) |

## 7. Dynamic data slots

| Slot | Content | Source / contract | Overflow rule | Empty / fallback |
|---|---|---|---|---|
| Content interior | Any composed module (type, buttons, badges, imagery per their own specs) | The frame specs nothing inside itself; interior components keep their own §7/§11 contracts | Interior grows freely — the frame is height-agnostic | No content → render no frame (never an empty decorated box) |
| `--vs-frame-paint` | Gradient or flat-gradient-wrapped solid **token** | Consuming context (campaign/surface) chooses per §4 | — | Unset → example default `var(--vs-gradient-highlight)` |
| `--vs-frame-radius` / `--vs-frame-stroke` / `--vs-frame-surface` | Token references only | `--vs-radius-*` step · `--vs-border-width-frame` · a surface token | — | Unset → §3 defaults |

**Never varies with data:** the concentric inner radius (always derived), ring uniformity, the stroke-only role of the paint.

## 8. Copy & voice

The frame carries **no copy of its own**. Interior copy follows `brand-guidelines.md` voice & tone for the marketing surface it sits on (energetic, plugged-in — and claim-governed: guarantee/price/rewards copy only per the approved-claims rules). One guidance note: a frame already shouts — pair it with confident, short copy inside; don't stack a framed module with additional urgency decoration (badges, countdowns, emoji rows) unless the campaign genuinely calls for it.

## 9. Reference markup & CSS

### 9.1 Web — single element, uniform stroke, concentric corners

```html
<!-- Marketing frame — parameters set per instance via custom properties (tokens only).
     Default paint shown; see the second instance for a solid-paint override. -->
<div class="vs-frame">
  <!-- interior: any composed module -->
</div>

<!-- Alternate paint — solid brand color wrapped as a flat gradient (§4) -->
<div class="vs-frame" style="--vs-frame-paint: linear-gradient(var(--vs-color-secondary), var(--vs-color-secondary));">
  <!-- interior -->
</div>
```

```css
.vs-frame {
  /* ── Parameter slots — scoped per-instance custom properties, NOT global tokens.
        Every default + override binds an existing token. ─────────────────────── */
  --vs-frame-stroke:  var(--vs-border-width-frame);   /* 2px — shape-tokens.md */
  --vs-frame-radius:  var(--vs-radius-sm);            /* 8px outer — any --vs-radius-* step */
  --vs-frame-surface: var(--vs-color-surface);        /* solid inner surface */
  --vs-frame-paint:   var(--vs-gradient-highlight);   /* EXAMPLE default (color-tokens.md §1.4.17) —
                                                         one valid paint among others, never a hard binding */

  border: var(--vs-frame-stroke) solid transparent;
  border-radius: var(--vs-frame-radius);
  background:
    linear-gradient(var(--vs-frame-surface), var(--vs-frame-surface)) padding-box,  /* inner surface */
    var(--vs-frame-paint) border-box;                                               /* paint — visible ONLY in the ring */
  padding: var(--vs-space-lg);   /* 16 — consuming module may pick another --vs-space-* step */
}
```

**Why this construction:** the transparent border reserves the ring; the `padding-box` surface layer covers the interior, leaving the `border-box` paint visible only in the ring. CSS background-clip geometry makes the surface layer's corners **inherently concentric** (inner radius = outer − border width) — the shape-tokens rule for free, with no second radius to drift. One element, no pseudo-elements, works with any paint token.

(The app Seat Listing `--highlight` frame uses a mask-based variant of the same geometry for its own layering reasons — that construction lives in `app/components-seat-listing.md` and stays there.)

### 9.2 Email / marketing adaptation — nested tables

Email clients can't do multi-layer `background-clip`, so the frame becomes **two nested tables** (email mode consumes this note directly):

- **Outer table** carries the paint: the gradient as `background` **with a solid fallback color = the gradient's start stop** (for the example paint: `--vs-highlight-from`, `#374EF3`) for clients that drop gradients. Outer `border-radius` = the outer radius token's value.
- **2px cell padding** on the outer table's cell acts as the stroke (= `--vs-border-width-frame`'s value — keep them in lockstep).
- **Inner table** gets the solid surface (`--vs-frame-surface`'s resolved value) and the **concentric inner radius** = outer − 2 (e.g. 8px outer → 6px inner), written with a comment showing the math.

```html
<!-- Email marketing frame — nested-table adaptation (values resolved from the same tokens;
     comments carry the token lineage since email CSS can't use var()). -->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0"
       bgcolor="#374EF3"
       style="background: #374EF3; /* fallback = gradient start stop (--vs-highlight-from) */
              background: linear-gradient(90deg, #374EF3, #F33FC0); /* --vs-gradient-highlight (example paint) */
              border-radius: 8px; /* --vs-radius-sm */">
  <tr><td style="padding: 2px; /* stroke = --vs-border-width-frame */">
    <table role="presentation" width="100%" cellpadding="16" cellspacing="0"
           bgcolor="#FFFFFF"
           style="background: #FFFFFF; /* --vs-color-surface */
                  border-radius: 6px; /* CONCENTRIC: 8 − 2 (outer − stroke) */">
      <tr><td>
        <!-- interior -->
      </td></tr>
    </table>
  </td></tr>
</table>
```

Uniform ring here too — never a top-edge-only strip, never per-cell radii that break corner concentricity.

## 10. Accessibility

- The ring is **decorative** — it carries no semantics and no text; nothing to announce.
- Content contrast is judged against `--vs-frame-surface` (solid), never against the paint — WCAG AA ≥ 4.5:1 as everywhere.
- If the frame marks a *state* (e.g. "featured"), the state must also be conveyed in text/ARIA by the interior module — color/decoration is never the sole carrier.
- No motion on the ring (§5), so no reduced-motion handling is needed; keep it that way.

## 11. Anti-drift contract

> **You may change:** the four §3 parameter slots (paint, outer radius step, stroke token, surface token — token references only) and the interior content per its own specs.
> **You may NOT change:** the single-element construction (§9.1) or nested-table adaptation (§9.2) geometry, the derived concentric inner radius, ring uniformity (four sides, one width), or the class name — unless the task input directly specifies the change.
> **HARD RULE — the paint is stroke/frame-ONLY.** Never repurpose `--vs-frame-paint` (or `--vs-gradient-highlight`, or any frame paint) as a fill, overlay, spotlight, or large background — `brand-guidelines.md` gradient rules are non-negotiable on every surface, including landing pages (§7 Surface classification loosens scope checks, not this rule).
> **`--vs-gradient-highlight` is an example parameter, not the recipe.** Do not hardcode it (or any paint) into derived CSS as the only option; keep the slot.
> **Marketing-first.** Landing pages / email / campaign surfaces compose freely per `brand-guidelines.md` §7; a product-surface use is an exception that needs an explicit, genuinely good reason — raise it, don't ship it.

---

## Decisions log

| Date | Decision |
|---|---|
| July 8 2026 (Vince) | **Split the stroke mechanism from the stroke color.** The framed-container recipe is parameterized (stroke width · outer radius via the concentric-corner rule · inner surface · swappable paint slot); `--vs-gradient-highlight` is one example gradient, never the hardcoded default or only option. |
| July 8 2026 (Vince) | **Marketing-first scope.** Default to marketing surfaces (landing pages, email, campaign); product application needs a genuinely good reason. Paint remains stroke/frame-only per the brand hard rule. |
| July 9 2026 (Vince) | **Home = a new small shared spec** (`shared/marketing-frame.md`), not a `--framed` card modifier — web/app/email point here; the recipe is stated once. |

## Changelog

| Version | Date | Changes |
|---|---|---|
| 1.0 | July 9 2026 | Initial spec — parameterized recipe (4 token-bound slots), web single-element reference CSS, email nested-table adaptation, concentric-corner rule composed from `shape-tokens.md`, contact-sheet demo with two paints (gradient + solid) proving parameterization. |
